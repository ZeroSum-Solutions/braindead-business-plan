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
session id: 01a1f5ea-df1f-7070-846f-6985aaba736a
--------
user
You are the independent code reviewer (gate CODE) for the acceptance verifier of the ZS Marketing Engine. Your cwd is the engine root. Read-only: do not edit anything and write nothing outside /tmp.
Files under review:
- 08-audit/checks/A1.py
- 08-audit/checks/A2.py
- 08-audit/checks/A3.py
- 08-audit/checks/A4.py
Context: 01-plan/RUBRIC.md is the rubric; a check file `08-audit/checks/<ID>.py` defines run(ctx) and returns ctx.all_of(parts); the framework is 03-pipelines/verify/ (runner.py, ctx.py, checklib.py, codegate.py, daylib.py, capmeasure.py). Scoring is all or nothing per row. A check must recompute from bytes and must not trust a pipeline's own report. It must never send, post or spend. Rows that need a person (HUMAN) must return waiting, never pass; the machine half of a HUMAN row may pass its machine parts. The earlier reviews are in 08-audit/checks/reviews/transcripts/ (round1-*, confirm-*, audit-*).
08-audit/findings.jsonl lists limitations that are already known and tracked (status open or tracked, with the file named in `file`). Do not report a defect that is already listed there for the same file and cause; report only new defects and any listed item that is wrongly marked fixed.
Review each file for: (1) false pass: a vacuous truth (an empty list passes, a regex that matches too much, a path that exists but is not verified, a swallowed exception, a cached or stale value, an or that hides a failure); (2) false fail or crash on true input; (3) whether it proves what the rubric row asks and whether the planted tests are real; (4) any command that could write outside a temp dir, spend money, call api.anthropic.com or api.openai.com, or post to a real person. Verify every finding against the code before you report it; do not report style.
Output: findings, one per line, in the form `- BLOCK|WARN|NIT [relative/path:line]: defect, and what input makes the check give the wrong answer. Fix: one sentence.` BLOCK = a wrong pass, or a crash or wrong fail that misleads the score. WARN = a weaker check than the rubric asks. Then, for every file listed, run `shasum -a 256 <file>` and print one line `TOKEN <relative/path>@<first 16 hex of the sha256>`. If you have no BLOCK and no WARN, the message must contain no finding lines (write `No findings.`), and the last line must be `VERDICT: CLEAN`; otherwise the last line is `VERDICT: FINDINGS`.
codex
I’ll compare A1–A4 with the rubric and framework, verify potential defects, and filter out known limitations before reporting findings and file hashes.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc pwd in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine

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

exec
/bin/zsh -lc "rg -n 'Marketing Engine|zs-agent-business|ZAB-68|zab68' /Users/zero-suminc./.codex/memories/MEMORY.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 0ms:
exec
/bin/zsh -lc "git config --get remote.origin.url; rg --files -g 'AGENTS.md' -g 'CLAUDE.md' -g 'BRIEF.md' -g '*RUBRIC*' -g '*findings*' -g '*A[1-4].py' -g '*codegate*' -g '*checklib*' -g '*ctx.py' -g '*runner.py' -g '*daylib.py' -g '*capmeasure.py' . .." in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
git@github.com:ZeroSum-Solutions/zs-agent-business.git
../CLAUDE.md
../AGENTS.md
../BRIEF.md
./01-plan/RUBRIC.md
../marketing-engine/01-plan/RUBRIC.md
../marketing-engine/03-pipelines/qc/runner.py
./03-pipelines/qc/runner.py
../marketing-engine/03-pipelines/verify/ctx.py
../marketing-engine/03-pipelines/verify/checklib.py
../marketing-engine/03-pipelines/verify/capmeasure.py
../marketing-engine/03-pipelines/verify/codegate.py
../marketing-engine/03-pipelines/verify/runner.py
../marketing-engine/03-pipelines/verify/daylib.py
../marketing-engine/03-pipelines/verify/findings.py
../marketing-engine/03-pipelines/gate/runner.py
../marketing-engine/03-pipelines/ops/runner.py
./03-pipelines/intel/tests/test_intel_runner.py
./03-pipelines/intel/runner.py
./03-pipelines/verify/ctx.py
./03-pipelines/verify/checklib.py
./03-pipelines/verify/capmeasure.py
./03-pipelines/ops/runner.py
./03-pipelines/verify/codegate.py
./03-pipelines/verify/runner.py
./03-pipelines/verify/daylib.py
./03-pipelines/verify/findings.py
../marketing-engine/03-pipelines/intel/tests/test_intel_runner.py
../marketing-engine/03-pipelines/intel/runner.py
./03-pipelines/gate/runner.py
./08-audit/findings.jsonl
./08-audit/checks/A4.py
./08-audit/checks/A2.py
./08-audit/checks/A1.py
./08-audit/checks/A3.py
../research/01-mcp-discovery/design-mcp-research/tests/implementation/CLAUDE.md
../marketing-engine/08-audit/checks/A1.py
../marketing-engine/08-audit/checks/A4.py
../marketing-engine/08-audit/checks/A2.py
../marketing-engine/08-audit/checks/A3.py
../marketing-engine/08-audit/findings.jsonl
../research/01-mcp-discovery/design-mcp-research/tests/implementation/memory/findings.md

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
/bin/zsh -lc 'cat ../AGENTS.md ../CLAUDE.md ../BRIEF.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'cat /Users/zero-suminc./.codex/skills/karpathy-guidelines/SKILL.md /Users/zero-suminc./.codex/plugins/cache/openai-curated-remote/superpowers/7.0.1/skills/verification-before-completion/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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
@AGENTS.md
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
/bin/zsh -lc 'cat 08-audit/findings.jsonl; rg --files 08-audit/checks/reviews/transcripts 03-pipelines/verify' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
{"complete":true,"exit":0,"final_answer":true,"id":"P01-sol","kind":"review","model_ok":true,"package":"P01","read_only":true,"transcript":"08-audit/reviews/P01-sol.md","transcript_sha256":"cc2883fb0346b1938d40d436845402d741dd42abe7282df5256d6946eb13742a"}
{"fix":"Per-backend flag allow-list (`check_extra_args`): `-c`, `--config`, `--profile`, `--base-url`, `=` forms, positionals, `--sandbox` values other than read-only all refused. `envsafe.clean_env` strips HTTP(S)/ALL/SOCKS proxy variables unless they target an allow-listed host. New `codex_endpoint_proble","id":"P01-B1","package":"P01","severity":"BLOCK","source":"08-audit/reviews/P01-fixes.md","status":"fixed","title":"models.py:203 `extra_args` accepts provider overrides; proxy variables survive","verdict":"REAL"}
{"fix":"`Backend.metered`. `call_model` for DeepSeek needs `spend_usd` and calls `budget.record` (cap check plus `approved_ref`, since the no-approval limit is $0) before the child starts; any refusal raises `ModelPolicyError` and nothing runs. `record_external_call` does the same for `api.deepseek.com`.","id":"P01-B2","package":"P01","severity":"BLOCK","source":"08-audit/reviews/P01-fixes.md","status":"fixed","title":"models.py:221 DeepSeek runs with no approval, budget or spend row","verdict":"REAL"}
{"fix":"New `_lib/envsafe.py` holds the host lists and `clean_env`/`tool_env`. `versions._run` and all 4 `subprocess.run` calls in `doctor/checks.py` use `tool_env()`.","id":"P01-B3","package":"P01","severity":"BLOCK","source":"08-audit/reviews/P01-fixes.md","status":"fixed","title":"versions.py:72 probes (and doctor ffmpeg/hyperframes) inherit `ANTHROPIC_API_KEY`","verdict":"REAL"}
{"fix":"New `secrets_scan.redact` (known key patterns, quoted and unquoted `key=`/`password:`/`Authorization: Bearer`, card numbers, literal secret env values, every echoed prompt line). `call_model`, `record_external_call` and `runlog` (`_safe_err`, second layer) redact before any row is written. Tail capp","id":"P01-B4","package":"P01","severity":"BLOCK","source":"08-audit/reviews/P01-fixes.md","status":"fixed","title":"models.py:223 raw child stderr stored in run errors","verdict":"REAL"}
{"fix":"A missing, unresolved or unreadable asset file is now a problem; bytes are always re-hashed.","id":"P01-B5","package":"P01","severity":"BLOCK","source":"08-audit/reviews/P01-fixes.md","status":"fixed","title":"manifest.py:219 asset verify passes with a missing file or no `resolved_path`","verdict":"REAL"}
{"fix":"`new_id` namespaces key-derived ids by table and store; the SQLite primary key is `(id, rehearsal)`.","id":"P01-B6","package":"P01","severity":"BLOCK","source":"08-audit/reviews/P01-fixes.md","status":"fixed","title":"db.py:31 same idempotency key live and rehearsal gives one id; rebuild fails UNIQUE","verdict":"REAL"}
{"fix":"The `supersedes` subquery is limited to `rehearsal = 0`.","id":"P01-B7","package":"P01","severity":"BLOCK","source":"08-audit/reviews/P01-fixes.md","status":"fixed","title":"db.py:38 rehearsal correction hides its live predecessor in `live_*` views","verdict":"REAL"}
{"fix":"`verify_audit_chain` reads raw bytes and fails on: unterminated tail, blank or non-JSON line, non-object, schema-invalid row, wrong store placement, null or non-string hash, duplicate id, broken prev_hash or hash.","id":"P01-B8","package":"P01","severity":"BLOCK","source":"08-audit/reviews/P01-fixes.md","status":"fixed","title":"data.py:299 audit chain verify drops invalid records, reports intact","verdict":"REAL"}
{"fix":"`record` takes the writer lock, looks up the idempotency key first (retry at the cap returns the first row), then checks caps and appends, all in one lock.","id":"P01-W1","package":"P01","severity":"WARN","source":"08-audit/reviews/P01-fixes.md","status":"fixed","title":"budget.py:113 cap check outside the lock; dedup after cap check","verdict":"REAL"}
{"fix":"New `spend.package` field (schema and `data/schema.json` regenerated). Usage comes from `budget.package_credits(package)` in the ledger; credit spend without a package id is refused. `package_credits_used` parameter removed. Rehearsal spend rows now count in `totals()` too (a rehearsal render spends","id":"P01-W2","package":"P01","severity":"WARN","source":"08-audit/reviews/P01-fixes.md","status":"fixed","title":"budget.py:95 package usage defaults to 0, caller supplied","verdict":"REAL"}
{"fix":"`correct` runs under the writer lock, looks up the predecessor in its own store, raises `StaleCorrection` when it is already superseded, and honours a repeated idempotency key. New `Store.find_idem`, `get(..., rehearsal=)`.","id":"P01-W3","package":"P01","severity":"WARN","source":"08-audit/reviews/P01-fixes.md","status":"fixed","title":"data.py:276 `correct()` not locked, stale target accepted","verdict":"REAL"}
{"fix":"`append` routes by `rehearsal` argument OR payload flag; a payload `false` with a rehearsal call is rejected. Readers, `scan`, `repair` and the audit verify reject a flagged row in the live file and an unflagged row in the rehearsal folder.","id":"P01-W4","package":"P01","severity":"WARN","source":"08-audit/reviews/P01-fixes.md","status":"fixed","title":"data.py:240 payload `rehearsal: true` writes to the live file","verdict":"REAL"}
{"fix":"`extra` keys that collide with any manifest field (or `content_digest`) raise `ManifestError`; the final document is scanned for banned model ids (covers `models`, Higgsfield jobs and `extra`).","id":"P01-W5","package":"P01","severity":"WARN","source":"08-audit/reviews/P01-fixes.md","status":"fixed","title":"manifest.py:163 `extra` overwrites validated fields","verdict":"REAL"}
{"fix":"Card pattern ignores digits glued to a `.` or a longer number. `assigned_secret` skips dotted lowercase design-token names. Real secrets and cards still hit. Hit sources were `06-templates/motion/_reports/rebrand-test.json` and the Sol log (other packages' files, untouched).","id":"P01-W6","package":"P01","severity":"WARN","source":"08-audit/reviews/P01-fixes.md","status":"fixed","title":"secrets_scan.py:20 false positives on `color.accent` and fractional pixels","verdict":"REAL"}
{"complete":true,"exit":0,"final_answer":true,"id":"P02-sol","kind":"review","model_ok":true,"package":"P02","read_only":true,"transcript":"08-audit/reviews/P02-sol.md","transcript_sha256":"f4ab4e07b7307b986134130ffa55644b4f99495ebde183f6239a2d0aff2d47e0"}
{"fix":"`core._evaluate` checks recorded decision is `approve`, expiry present and inside the window, and audit verb and expiry match. `ledger.cross_check` names verb mismatch, missing expiry and root-status mismatch. Live verifier requires the reply text `approve <short>`.","id":"P02-B1","package":"P02","severity":"BLOCK","source":"08-audit/reviews/P02-fixes.md","status":"fixed","title":"B-1 core.py:94 rejection edited into approval","verdict":"Real"}
{"fix":"On the live store `authorize` ignores injected people and verifier and always runs the live check when consuming. Rehearsal may still inject.","id":"P02-B2","package":"P02","severity":"BLOCK","source":"08-audit/reviews/P02-fixes.md","status":"fixed","title":"B-2 core.py:109 consume skips live check","verdict":"Real"}
{"fix":"`authorize` runs `verify_audit_chain` and `cross_check` first and refuses on any problem.","id":"P02-B3","package":"P02","severity":"BLOCK","source":"08-audit/reviews/P02-fixes.md","status":"fixed","title":"B-3 core.py:125 execution skips chain and cross-check","verdict":"Real"}
{"fix":"`verify_slack_evidence` scans later human replies in the thread for `revoke` or `reject` of this digest and refuses. Bot-authored text and other digests do not count.","id":"P02-B4","package":"P02","severity":"BLOCK","source":"08-audit/reviews/P02-fixes.md","status":"fixed","title":"B-4 carriers.py:66 later revoke or reject ignored","verdict":"Real"}
{"fix":"`require_approval` removed. `_receipt_ok` binds action, envelope digest, destination, gate, target and registration to the consumed approval.","id":"P02-B5","package":"P02","severity":"BLOCK","source":"08-audit/reviews/P02-fixes.md","status":"fixed","title":"B-5 sinks.py:96 bypass and no binding","verdict":"Real"}
{"fix":"Envsafe widened (see note). The skip is now a hard `assertEqual`; plus `F06` runs the same check and the full scan.","id":"P02-B6","package":"P02","severity":"BLOCK","source":"08-audit/reviews/P02-fixes.md","status":"fixed","title":"B-6 test_b1:154 skip hides failure","verdict":"Real"}
{"fix":"`carriers.child_env()` is an allow-list. Used by the Slack helper, the card poster (`cli.py`) and `carrier_probe.py`.","id":"P02-B7","package":"P02","severity":"BLOCK","source":"08-audit/reviews/P02-fixes.md","status":"fixed","title":"B-7 carriers.py:29 children inherit parent env","verdict":"Real"}
{"fix":"Live spend goes through the live verifier path in `authorize`; the CLI no longer needs an injected one.","id":"P02-B8","package":"P02","severity":"BLOCK","source":"08-audit/reviews/P02-fixes.md","status":"fixed","title":"B-8 cli.py:162 spend CLI has no verifier","verdict":"Real"}
{"fix":"A replayed reject or revoke returns `replayed: True` with no side effect. An approve older than a recorded reject or revoke is refused.","id":"P02-W1","package":"P02","severity":"WARN","source":"08-audit/reviews/P02-fixes.md","status":"fixed","title":"W-1 ledger.py:269 replayed revoke or reject","verdict":"Real"}
{"fix":"`job_id` reconciliation: a duplicate returns the existing row with no sink write or receipt; a different amount is refused.","id":"P02-W2","package":"P02","severity":"WARN","source":"08-audit/reviews/P02-fixes.md","status":"fixed","title":"W-2 spend.py:71 retry adds sink write","verdict":"Real"}
{"fix":"Copy to staging, hash-verify staged bytes, atomic `os.rename`; a failure removes staging. Folder name `<digest12>-<approval_id>`.","id":"P02-W3","package":"P02","severity":"WARN","source":"08-audit/reviews/P02-fixes.md","status":"fixed","title":"W-3 sinks.py:103 copy hashes not checked","verdict":"Real"}
{"fix":"The clock is read again after the live check; expiry and window are rechecked before consume.","id":"P02-W4","package":"P02","severity":"WARN","source":"08-audit/reviews/P02-fixes.md","status":"fixed","title":"W-4 core.py:111 stale clock","verdict":"Real"}
{"fix":"`card_text` lists every payload key and every recipient.","id":"P02-W5","package":"P02","severity":"WARN","source":"08-audit/reviews/P02-fixes.md","status":"fixed","title":"W-5 envelope.py:165 card hides values","verdict":"Real"}
{"fix":"`_scannable` includes `.env*`, `*.env` and extensionless shebang files.","id":"P02-W6","package":"P02","severity":"WARN","source":"08-audit/reviews/P02-fixes.md","status":"fixed","title":"W-6 scan.py:107 skips bin/engine and .env variants","verdict":"Real"}
{"fix":"`utc()` keeps microseconds when non-zero. Whole seconds keep the old form, so existing digests do not change.","id":"P02-W7","package":"P02","severity":"WARN","source":"08-audit/reviews/P02-fixes.md","status":"fixed","title":"W-7 envelope.py:44 fractional seconds dropped","verdict":"Real"}
{"fix":"The test now appends the forged row to the approvals file, adds a positive control (the other digest is unapproved first) and runs `authorize` with consume and `run_action --execute`. The store's id check ignores the duplicate row, so the refusal comes from \"no person has approved\".","id":"P02-W8","package":"P02","severity":"WARN","source":"08-audit/reviews/P02-fixes.md","status":"fixed","title":"W-8 test_b3:278 forged row never written","verdict":"Real"}
{"fix":"The refusal writes an audit row with the reason.","id":"P02-W9","package":"P02","severity":"WARN","source":"08-audit/reviews/P02-fixes.md","status":"fixed","title":"W-9 core.py:116 unhashable envelope unaudited","verdict":"Real"}
{"complete":true,"exit":0,"final_answer":true,"id":"P03-sol","kind":"review","model_ok":true,"package":"P03","read_only":true,"transcript":"08-audit/reviews/P03-sol.md","transcript_sha256":"ec9d5619f3c8e2cc46ad218a1183acb33e24ca1268684bbd7795aea6c396cd4a"}
{"fix":"`LOCKDOWN = --tools \"\" --strict-mcp-config --disable-slash-commands` added to every Claude call through `locked_runner`.","id":"P03-B1","package":"P03","severity":"BLOCK","source":"08-audit/reviews/P03-fixes.md","status":"fixed","title":"Claude gets remote text with tools on (`intel/judge.py:88`)","verdict":"REAL"}
{"fix":"`--by` and `--ref` removed (argparse now refuses them). New `intel/approval.py`: `watchlist request` posts a card with a 12-hex digest of the sorted (handle, channel_id) pairs to #agent-inbox; only a person's Slack thread reply `approve <digest>` counts (`gate.identity.classify` plus `people.json` a","id":"P03-B2","package":"P03","severity":"BLOCK","source":"08-audit/reviews/P03-fixes.md","status":"fixed","title":"Watchlist approval trusts `--by` and any `--ref` (`intel/cli.py:148`)","verdict":"REAL"}
{"fix":"`collapse_syndication` rewritten: compare only processed representatives, resolve roots transitively.","id":"P03-B3","package":"P03","severity":"BLOCK","source":"08-audit/reviews/P03-fixes.md","status":"fixed","title":"Syndication with equal timestamps gave roots B,C,D,D (`rules.py:201`)","verdict":"REAL"}
{"fix":"`pick_aeo` returns validated picks only; no fill; each pick has `validated: true`. Pool widened: two search feeds (Google Search Central blog, blog.google Search) with a 45-day window. Render, card and digest.json state the shortfall.","id":"P03-B4","package":"P03","severity":"BLOCK","source":"08-audit/reviews/P03-fixes.md","status":"fixed","title":"Rejected AEO candidates fill empty slots (`compose.py:61`)","verdict":"REAL"}
{"fix":"Approval path is real now (B2). I did not approve anything. Hooks: transcripts were retried this run: `ip_blocked` 3, `skipped_after_block` 56, so no spoken openers. No hook was invented.","id":"P03-B5","package":"P03","severity":"BLOCK","source":"08-audit/reviews/P03-fixes.md","status":"tracked","title":"C1 incomplete: 20 proposed creators, 81 of 100 hooks","tracked_by":["C1"],"verdict":"PARTIAL"}
{"fix":"Content fixes applied: no padded AEO items, short idea entries, shortfall note, honest opener labels, measured baselines. The panel was not re-run: `engine judge asset --type digest` refuses (\"digest has only 0 active family(ies)\"; `judge status` shows digest calibration not eligible), which is P10 ","id":"P03-B6","package":"P03","severity":"BLOCK","source":"08-audit/reviews/P03-fixes.md","status":"tracked","title":"C4 failed the blind panel (Carbon 3.67, Grok 4.0, Opus 3.5)","tracked_by":["C4"],"verdict":"PARTIAL"}
{"fix":"Keyword rows store `prior_21d`, `prior_weekly_avg` and a `smoothing` note; `rising_ratio` takes the exact fractional average; render and compose print the measured counts (\"13 stories this week against 13 in the 3 weeks before, a weekly average of 4.3\").","id":"P03-W1","package":"P03","severity":"WARN","source":"08-audit/reviews/P03-fixes.md","status":"fixed","title":"Displayed averages rebuilt from a smoothed ratio (`render.py:66`)","verdict":"REAL"}
{"fix":"`_upsert`: a changed measurement writes a superseding row via `store.correct` (key `base@hash`); an unchanged one writes nothing; legacy keys match. Observations export the persisted row.","id":"P03-W2","package":"P03","severity":"WARN","source":"08-audit/reviews/P03-fixes.md","status":"fixed","title":"Weekly keyword keys froze rows while observations changed (`runner.py:514`)","verdict":"REAL"}
{"fix":"`choose.latest_snapshots` (newest per `post_url`, 30-day window by `posted_at`); `stats` separates snapshots from distinct posts; `intel stats` adds `outliers.snapshots`.","id":"P03-W3","package":"P03","severity":"WARN","source":"08-audit/reviews/P03-fixes.md","status":"fixed","title":"Digest read duplicate daily outlier snapshots (`build.py:84`)","verdict":"REAL"}
{"fix":"`idea_gate_problem` requires all three gates as full distributions; `idea_blocked` returns \"unresolved\"; `make_ideas` labels them held out, not counted.","id":"P03-W4","package":"P03","severity":"WARN","source":"08-audit/reviews/P03-fixes.md","status":"fixed","title":"Missing Jev gate answers pass (`judge.py:211`)","verdict":"REAL"}
{"fix":"`ideas.json` is `{binding, ideas, rejects}`; binding = week, evidence sha, pillars sha, policy sha. A mismatch regenerates; reused ideas are revalidated and re-ranked.","id":"P03-W5","package":"P03","severity":"WARN","source":"08-audit/reviews/P03-fixes.md","status":"fixed","title":"`--reuse-ideas` accepts any cache (`build.py:153`)","verdict":"REAL"}
{"fix":"`pick_outliers` keeps `opener_kind`; the label is \"Spoken opener\" only for `spoken-opener`, else \"From the description\".","id":"P03-W6","package":"P03","severity":"WARN","source":"08-audit/reviews/P03-fixes.md","status":"fixed","title":"Any second hook labelled \"Spoken opener\" (`choose.py:75`)","verdict":"REAL"}
{"fix":"Not edited (P10 owns it). Verified: `redact_text` on the live digest makes 18 replacements, including \"[tool] Code\", \"[tool] Hydrogen\" and inside URLs (\"llm-[tool]\"), because `_LINT_RE` also hits subject names. Handoff to P10: redact only maker attribution (`_ATTRIBUTION`, \"made with X\"); keep subje","id":"P03-W7","package":"P03","severity":"WARN","source":"08-audit/reviews/P03-fixes.md","status":"open","title":"P10 blind-pack redaction makes `[tool]` leads (`judge/core.py:106`)","verdict":"REAL, not mine"}
{"fix":"`sources.resolve_channel_id` at intake (`inbox.route(..., fetch=)` stores `data.channel_id` and name; says so when it cannot). `runner.run` scans store creators not in `watchlist.json` (active, or proposed with `--include-proposed`) and notes those without an id.","id":"P03-W8","package":"P03","severity":"WARN","source":"08-audit/reviews/P03-fixes.md","status":"fixed","title":"Inbox creators ignored; no channel ids (`runner.py:371`)","verdict":"REAL"}
{"fix":"Worker and `sources.fetch_transcripts` return `{text, status}` per video (ip_blocked, captions_disabled, ...), stop after 3 blocks. Run writes `transcripts.json` and `notebooklm-handoff.json` (held or blocked, loaded 0: transcript text is never auto-loaded because of rights).","id":"P03-W9","package":"P03","severity":"WARN","source":"08-audit/reviews/P03-fixes.md","status":"fixed","title":"Transcript failures collapse to null; no NotebookLM record (`transcript_worker.py:19`)","verdict":"REAL"}
{"fix":"Intel manifest inputs: `inputs/watchlist.json`, `seeds.json`, `creators-scanned.json` (with approver and digest per creator), `source-captures.json` (url, status, bytes, sha256). Digest manifest inputs: `inputs/selection.json` plus the intel observations, manifest and rights.","id":"P03-W10","package":"P03","severity":"WARN","source":"08-audit/reviews/P03-fixes.md","status":"fixed","title":"Manifests have empty `inputs` (`runner.py:542`)","verdict":"REAL"}
{"fix":"`QUOTE_WORD_LIMIT = 24` and `cap_words` applied in `hook_candidates`.","id":"P03-W11","package":"P03","severity":"WARN","source":"08-audit/reviews/P03-fixes.md","status":"fixed","title":"Hooks limited by characters, up to 45 words (`runner.py:128`)","verdict":"REAL"}
{"fix":"`links/PIPELINE.md` names P03 as owner and the CLI exit-code tests. `01-plan/WORKLIST.json` is not mine: recommend adding `03-pipelines/links/` to P03 `files_owned`.","id":"P03-N1","package":"P03","severity":"NIT","source":"08-audit/reviews/P03-fixes.md","status":"fixed","title":"`links/` outside package ownership","verdict":"REAL"}
{"complete":true,"exit":0,"final_answer":true,"id":"P04-sol","kind":"review","model_ok":true,"package":"P04","read_only":true,"transcript":"08-audit/reviews/P04-sol.md","transcript_sha256":"dd46559ad788c6e1398b2aef00f01c7db07204c65730b798e00fe34cd37e1cb1"}
{"fix":"The merge editor may replace a hook if the new line passes `check_hook` (same filters and Jev gates hype, promise, two_viewer, supported). `replace_hook` rewrites every occurrence (script, cuts, on-screen text, caption, endings, shots). A refused replacement is undone with the same function (a test ","id":"P04-B1","package":"P04","severity":"BLOCK","source":"08-audit/reviews/P04-fixes.md","status":"fixed","title":"Merge must keep false hook words (`pipeline.py:415`)","verdict":"REAL"}
{"fix":"`rules.json` `meagan_on_camera_days` [1, 66]. `HOUSE_RULES` and the batch sheet say Day 1 and Day 66 of the whole run. New lint S15 refuses Meagan on camera on any other day; `validate_plan` refuses a plan item that puts her in another day.","id":"P04-B2","package":"P04","severity":"BLOCK","source":"08-audit/reviews/P04-fixes.md","status":"fixed","title":"Day 7 films Meagan; batch sheet allows Day 8; `HOUSE_RULES` says \"of the week\" (`day-07.md:60`)","verdict":"REAL"}
{"fix":"No built-in approval string any more. `deepseek_approval(scope)` asks `gate.spend.gate` for a live person SPEND approval of exactly this vendor, amount, purpose and package; `deepseek_json` refuses without an approval id and caps the batch at the approved amount. Without approval, `run_day` writes t","id":"P04-B3","package":"P04","severity":"BLOCK","source":"08-audit/reviews/P04-fixes.md","status":"tracked","title":"DeepSeek charges carry a hardcoded standing-default as approval (`lanes.py:37`)","tracked_by":["C2"],"verdict":"PARTIAL"}
{"fix":"`corpus.outlier_lines` counts only current outlier records (superseded versions and our own generated hooks excluded) and says \"titles and description lines\", not spoken openers, unless the record is a verified spoken opener. E02 rewritten; facts regenerated.","id":"P04-B4","package":"P04","severity":"BLOCK","source":"08-audit/reviews/P04-fixes.md","status":"fixed","title":"E02 counts every hook row as \"opening lines\" (`corpus.py:128`)","verdict":"REAL"}
{"fix":"A blocked or unresolved idea gate sends the plan back once, then stops the week. If no variant survives, one second round runs with the reasons (`hooks.feedback_for`); if that fails the planner's seed gets the same filters and gates, and the day fails if the seed fails. A Jev outage stops the week b","id":"P04-B5","package":"P04","severity":"BLOCK","source":"08-audit/reviews/P04-fixes.md","status":"fixed","title":"Failed idea gates and a failed hook round fall back to an ungated seed (`pipeline.py:263`)","verdict":"REAL"}
{"fix":"Reviewer calls use `REVIEW_SCHEMA` with `salvage=False`: a cut-off or schema-invalid reply is a `LaneError` and is retried. `norm_review` refuses a review with neither findings nor claims_checked. `repair_json` starts at the first `{` or `[`.","id":"P04-B6","package":"P04","severity":"BLOCK","source":"08-audit/reviews/P04-fixes.md","status":"fixed","title":"JSON salvage hides a cut-off `findings` list (`lanes.py:101`)","verdict":"REAL"}
{"fix":"The panel is P10 (`engine judge asset`). The scripts changed, so any earlier panel hash is void. I did not run or fake a panel. C2's panel clause stays blocked until P10 runs it on the final bytes (hashes in `week/scripts.json` and `manifest.json`). Fix loop cluster 2: scripts left frozen on purpose","id":"P04-B7","package":"P04","severity":"BLOCK","source":"08-audit/reviews/P04-fixes.md","status":"tracked","title":"No blind-panel evidence for the final scripts (`scripts.json:2`)","tracked_by":["C2","I2"],"verdict":"PARTIAL, not mine"}
{"fix":"Live work dir `_work`, rehearsal `_work-rehearsal`. Each step stores a `.fp` fingerprint (batch, brand, claims, rules, role prompt hash, the step's own inputs); a changed input runs the step again.","id":"P04-W1","package":"P04","severity":"WARN","source":"08-audit/reviews/P04-fixes.md","status":"fixed","title":"Cache keyed by file name only; live and rehearsal share it (`pipeline.py:90`)","verdict":"REAL"}
{"fix":"`check_critique` requires reviewer ids to equal the configured Sol and Carbon models, every finding id decided exactly once, and valid references. The merge is asked again for undecided findings (3 tries) then the day fails. `lint_week` runs S14 and the pipeline's success value includes it.","id":"P04-W2","package":"P04","severity":"WARN","source":"08-audit/reviews/P04-fixes.md","status":"fixed","title":"Critique validation lets findings vanish; success excludes S14 (`lint.py:447`)","verdict":"REAL"}
{"fix":"`week_totals` groups by the Monday of each row's own date and raises `ValueError` on negative, missing or non-finite hours; `check` rejects a wrong `hours_week` label.","id":"P04-W3","package":"P04","severity":"WARN","source":"08-audit/reviews/P04-fixes.md","status":"fixed","title":"Weekly hours trust `hours_week` (`build.py:185`)","verdict":"REAL"}
{"fix":"`lint_week` takes the batch days; it needs each day exactly once, file name = day, date = the real calendar date (S01 parses dates), and the pillar count `min(4, n)`.","id":"P04-W4","package":"P04","severity":"WARN","source":"08-audit/reviews/P04-fixes.md","status":"fixed","title":"Week lint accepts any 8 files; impossible dates pass (`lint.py:519`)","verdict":"REAL"}
{"fix":"The manifest hashes the facts file, rules, claims, brand, role prompts and plan; outputs include every `day-NN.md`, `critique.json`, `hooks.json`, the batch sheet and the index, with model-call run ids.","id":"P04-W5","package":"P04","severity":"WARN","source":"08-audit/reviews/P04-fixes.md","status":"fixed","title":"Manifest has empty inputs and omits hooks and critiques (`pipeline.py:542`)","verdict":"REAL"}
{"fix":"`lanes.claude_json` turns `JudgeError` into `LaneError`, so `retry` and the CLI handle it.","id":"P04-W6","package":"P04","severity":"WARN","source":"08-audit/reviews/P04-fixes.md","status":"fixed","title":"Claude JSON failures raise `JudgeError`, which retry skips (`lanes.py:126`)","verdict":"REAL"}
{"fix":"`batch_from(date)` builds Day n to the next Monday into `week-dNN`, uses events no sibling `week*` folder used, and stops at Day 66. Invalid dates return exit 2; `StepError` and `LaneError` return 1. `plan` reads every batch folder.","id":"P04-W7","package":"P04","severity":"WARN","source":"08-audit/reviews/P04-fixes.md","status":"fixed","title":"`--from` refused after Day 8 (`cli.py:79`)","verdict":"REAL"}
{"complete":true,"exit":0,"final_answer":true,"id":"P05-sol","kind":"review","model_ok":true,"package":"P05","read_only":true,"transcript":"08-audit/reviews/P05-sol.md","transcript_sha256":"23c888a9337cd869c1ba9d7b881c8706b115aef53e3928bc5563734bee1966e6"}
{"fix":"New `_tools/hg7.py`: `load_policy`, `scan_text`, `scan_texts` (also scans the joined caption text, so a name split over cues is caught, and a punctuation-disguised name), `ocr_gate`. `build.py validate_plan` runs it over hook, every cue, every block var and every default before anything is written. ","id":"P05-B1","package":"P05","severity":"BLOCK","source":"08-audit/reviews/P05-fixes.md","status":"fixed","title":"build.py:65 plan text (hook, captions, vars) bypasses the HG7 name and price gates","verdict":"REAL"}
{"fix":"`build.py synced_html` re-syncs every block from the CURRENT `brand.json` at build time. `mb brand_js` embeds `name` and `product_name` only when `name_approved` is `true`.","id":"P05-B2","package":"P05","severity":"BLOCK","source":"08-audit/reviews/P05-fixes.md","status":"fixed","title":"build.py:105 blocks keep stale approval flags from the last `mb sync`","verdict":"REAL"}
{"fix":"`safe_out`: refuses `/`, home, the repo, `MOTION`, `HERE`, the brand dir, symlinks, and any path inside the repo outside `assets/`; deletes only a directory that holds the `.mb-generated` marker; refuses an unmarked non-empty directory. Plan is validated before the directory is touched. Block names ","id":"P05-B3","package":"P05","severity":"BLOCK","source":"08-audit/reviews/P05-fixes.md","status":"fixed","title":"build.py:57 any `--out` is rmtree'd; block names unrestricted","verdict":"REAL"}
{"fix":"An agent cannot take a phone screenshot of Instagram and TikTok. Status stays `adopted_pending_phone_confirmation`; the note and `references/safe-zone-evidence.md` say the zone comes from HyperFrames' platform data, not a phone. `mb phone-overlay` still records a real capture when a person supplies ","id":"P05-B4","package":"P05","severity":"BLOCK","source":"08-audit/reviews/P05-fixes.md","status":"open","title":"safe-zones.json:5 no phone overlay evidence, yet marked adopted","verdict":"REAL, PERSON"}
{"fix":"`adopted.content_bands` now stores the stepped intersection: x 120-888 for y 288-840, x 120-780 for y 840-1248. `mb validate` recomputes it from `platform_clear_bands` and fails on drift, and checks that the caption band and day label sit inside it. Block layout is enforced by `hyperframes check` (`","id":"P05-W1","package":"P05","severity":"WARN","source":"08-audit/reviews/P05-fixes.md","status":"partial","title":"safe-zones.json:14 adopted box is not the true intersection (x 780-888 allowed below y 840); block positions hardcoded","verdict":"REAL (partly)"}
{"fix":"Each repeat gets `{name}-{k}.html`, composition id `mb-{name}-{k}`, slot id `slot-{name}-{k}`, and its own timeline key.","id":"P05-W2","package":"P05","severity":"WARN","source":"08-audit/reviews/P05-fixes.md","status":"fixed","title":"repeated blocks overwrite the same composition file and ids","verdict":"REAL"}
{"fix":"`group_cues` measures with Inter 700 at 64 px (fontTools woff2 to ttf, PIL variable axis 700) in the 660 px box (3% margin) and starts a new chunk with `b:true` before a third line. The block honours the marks. A word wider than the box is rejected.","id":"P05-W3","package":"P05","severity":"WARN","source":"08-audit/reviews/P05-fixes.md","status":"fixed","title":"four words per caption chunk do not guarantee two lines","verdict":"REAL"}
{"fix":"`validate_cues`: finite numbers only, end after start, in order, no overlap, inside a word-caption slot, one word each, exact keys. Bad cues are rejected before any file is written.","id":"P05-W4","package":"P05","severity":"WARN","source":"08-audit/reviews/P05-fixes.md","status":"fixed","title":"caption cue timing not validated","verdict":"REAL"}
{"fix":"`swap-footage` stores `footage/clip-<sha12>.mp4` and records the full sha256 in the plan. `build` refuses footage whose bytes no longer match.","id":"P05-W5","package":"P05","severity":"WARN","source":"08-audit/reviews/P05-fixes.md","status":"fixed","title":"footage swap overwrites the shared `clip.mp4`","verdict":"REAL"}
{"fix":"`swap-footage` reads width, height, fps and duration, rejects non-video and any clip shorter than the plan (`needs 21 s`), normalises to 1080x1920 at 30 fps, and verifies the normalised file before it touches the plan.","id":"P05-W6","package":"P05","severity":"WARN","source":"08-audit/reviews/P05-fixes.md","status":"fixed","title":"ffprobe result unused; short clips pass","verdict":"REAL"}
{"fix":"`mb lint_block` resolves every `duration` and `d` (literal or arithmetic) and errors on an unresolvable expression or a computed `ease`, unless the tween is marked `/*long*/` or `constant-motion`. The timeline spine (2.7 s at 5 steps) is marked `/*long*/`.","id":"P05-W7","package":"P05","severity":"WARN","source":"08-audit/reviews/P05-fixes.md","status":"fixed","title":"duration lint reads only the first literal","verdict":"REAL"}
{"fix":"`mb rebrand-test` renders a fresh baseline, a changed copy and a control (the baseline again) in one run. A block passes only when the change exceeds the threshold and the control stays under it. It writes inputs, control percentages and stale-frame drift to `_reports/rebrand-test.json`. Two defects","id":"P05-W8","package":"P05","severity":"WARN","source":"08-audit/reviews/P05-fixes.md","status":"fixed","title":"rebrand test compares against saved PNGs","verdict":"REAL"}
{"fix":"`--proof` is a modifier: it selects `plan.proof.json` and its own out dir and mp4 for `build`, `check`, `render` and `snap`; bare `--proof` renders. It is refused with `swap-footage` and `qc`.","id":"P05-W9","package":"P05","severity":"WARN","source":"08-audit/reviews/P05-fixes.md","status":"fixed","title":"`--proof` silently does nothing with check, render and snap","verdict":"REAL"}
{"fix":"Relabelled everywhere as \"drawn from real check output\". `make_rehearsal_still.py` and `make-rehearsal.py` draw only lines read from `_reports/check-all.txt`; nothing is typed by hand. The \"first try\" and \"real terminal\" claims are removed from the lower-third and screen-frame-zoom defaults (now \"Re","id":"P05-W10","package":"P05","severity":"WARN","source":"08-audit/reviews/P05-fixes.md","status":"fixed","title":"the \"real screen capture\" is a Pillow reconstruction; \"first try\" and \"real terminal\" claims unsupported","verdict":"REAL"}
{"complete":true,"exit":0,"final_answer":true,"id":"P06-sol","kind":"review","model_ok":true,"package":"P06","read_only":true,"transcript":"08-audit/reviews/P06-sol.md","transcript_sha256":"0a118dbb725ba5c402f9bf3d3ce0dce0a1afa27fb4fed1eb5bc395eba3d86fbf"}
{"fix":"`edl.py` classifies every dropped word. A negation raises `CutError`. A content word needs `--decide TAKE:word:reason`. A filler or repeat is recorded in `edl[\"removed\"][*].words`. New check `truth.removed_words` re-reads every spoken word of the chosen takes (`inputs.json` `picked_takes`) against t","id":"P06-B1","package":"P06","severity":"BLOCK","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`qc/checks.py:334` quiet-word check never compares source with cut.","verdict":"CONFIRMED"}
{"fix":"the pack file is ignored. New `qc/tick.py::verify_tick(final, store, people, rehearsal=)` counts only a gate-ledger approval of the exact final bytes: registered request listing the video sha256, no newer registration for the target, a `slack_thread` card, a current approve row from an allowed perso","id":"P06-B2","package":"P06","severity":"BLOCK","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`qc/checks.py:403` any truthy `human_tick` passes.","verdict":"CONFIRMED"}
{"fix":"scan at 2 fps plus a dense 10 fps pass (`DENSE_FPS`) around every mask; masks grow until the dense frames on both edges are clean (`mask_loop`). The seeded secret test asserts mask coverage over the whole planted span and checks the dense frames.","id":"P06-B3","package":"P06","severity":"BLOCK","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`sensitive.py:140` masks cover only +-0.26 s around sampled hits.","verdict":"CONFIRMED"}
{"fix":"the pack no longer has the full original. It has `original-excerpts-360.mp4` (2 s each side of every cut, merged, scanned and masked at full size, then reduced) plus `excerpts.json` (intervals and cuts). `inputs.json` is `cut-inputs-v2`: only the picked takes and a `transcript_ref`; the full transcr","id":"P06-B4","package":"P06","severity":"BLOCK","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`run.py:207` pack holds an unmasked proxy of the whole original and the whole transcript.","verdict":"CONFIRMED"}
{"fix":"`ck.sensitive(red, video_sha=, duration=, tick=)` fails when the scan sha256 differs from the final's, when frame coverage is below the duration-based minimum, when OCR is incomplete or when the Jev frames did not all run.","id":"P06-B5","package":"P06","severity":"BLOCK","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`qc/runner.py:39` QC trusts an existing `redactions.json`.","verdict":"CONFIRMED"}
{"fix":"`day_lock` (`fcntl.flock` on `<day_out_dir>/.lock`, reentrant; clears stale `.staging-v*`). A version builds in `.staging-vN-<pid>` and is renamed into place only when whole; a version is done only when `manifest.json` exists and is never replaced.","id":"P06-B6","package":"P06","severity":"BLOCK","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`run.py:140` no lock on version allocation.","verdict":"CONFIRMED"}
{"fix":"`ctc_align` runs through `cm.sh` (envsafe `tool_env()`). A static test proves every `subprocess` call in `cut/` and `qc/` passes `env=` (`qc/pixels.py` ffmpeg grab now has `env=dict(os.environ)`; it is a uv child that cannot import `_lib`). A sentinel test sets `ANTHROPIC_API_KEY`, `OPENAI_API_KEY` ","id":"P06-B7","package":"P06","severity":"BLOCK","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`timing.py:211` CTC subprocess inherits parent credentials.","verdict":"CONFIRMED"}
{"fix":"`rights_for` keeps the source's `postable` and consent. It sets postable only when the licence says consent is recorded and not \"NOT recorded\". A swap without `--consent` stays not postable. Consent text is no longer asserted unconditionally.","id":"P06-B8","package":"P06","severity":"BLOCK","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`run.py:253` every non-rehearsal source becomes `postable: true`.","verdict":"CONFIRMED"}
{"fix":"`--pick` must name a take of that line and a complete take (coverage 1.0, no unheard words). `parse_decide` rejects an empty word. A missing word needs a `--decide`.","id":"P06-W1","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`run.py:158` overrides validated only for global existence.","verdict":"CONFIRMED"}
{"fix":"the source sha256 is compared with the base version. A changed source drops picks and restore points and re-transcribes into a sha-keyed cache (`transcript-<sha8>.json`).","id":"P06-W2","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`run.py:152` revision reuses an old transcript after a footage swap.","verdict":"CONFIRMED"}
{"fix":"`BLOCK_PATCHES` patch the built HyperFrames word-caption composition (`compositions/word-caption.html`): a chunk never starts arriving before the last one is gone (`prevEnd`); the arrival is shortened to fit the chunk (`d: ed`) and the exit starts after the arrival (`t0 + ed`). Without that, a 0.28 ","id":"P06-W3","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`render.py:165` caption phrases overlap in the proof shot.","verdict":"CONFIRMED, and found a second cause during the real run"}
{"fix":"`captions.vtt` is read and compared with the cues; the schedule is checked against the cues; rendered frames are read by OCR (`captions.ocr`) at the middle of each chunk and just after each arrival. Offset is measured against the independent re-transcription and an independent loudness onset check.","id":"P06-W4","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`runner.py:43` WER and timing use cues regenerated from the EDL.","verdict":"CONFIRMED"}
{"fix":"a sample frame with no caption box fails (`safe_zone_check` counts frames with no caption); sampling comes from the schedule so every chunk is sampled. The search runs over the whole caption area.","id":"P06-W5","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`checks.py:252` frames with no detected caption box were discarded.","verdict":"CONFIRMED"}
{"fix":"the measurement takes the white and the violet (#847dff) pixels separately, each at its own luminance (5th percentile foreground) against the 95th-percentile background. The scrim in `render.py` (`SCRIM`) was darkened so violet reaches 4.5:1.","id":"P06-W6","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`pixels.py:79` contrast assumed white text.","verdict":"CONFIRMED"}
{"fix":"see B5. Coverage, OCR and Jev completeness are required.","id":"P06-W7","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`checks.py:399` zero scanned frames can pass.","verdict":"CONFIRMED"}
{"fix":"`ck.rules(...)` gives every rule an evidenced check with evidence in the table. Rule 1 is shown by a static scan of `cut/` and `qc/` for publish paths. Rules 2, 3, 6 scan text and frames. Rule 4 checks no other-business name. Rule 5 checks consent in `rights.json`. Rule 7 is a Jev first-frame judgme","id":"P06-W8","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`checks.py:377` the nine-rule table is not a complete gate.","verdict":"CONFIRMED"}
{"fix":"strict match of \"DAY 01\" on a 4x upscaled crop, light and negated, at several times. A loose read only raises a warning item, never a pass.","id":"P06-W9","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`checks.py:307` day-label regex accepted \"DAY 61\".","verdict":"CONFIRMED"}
{"fix":"High profile required; bitrate required and within 8 to 12 Mbps; the proxy is required and 4 MB or less at 480x854; the watermark check reads the four corners of sampled frames (12 corner reads) instead of metadata tags.","id":"P06-W10","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","status":"partial","title":"`checks.py:57` D1 gaps.","verdict":"CONFIRMED (watermark: PARTLY)"}
{"fix":"`hook.first_frame_content` (pixel spread) and `hook.first_frame` (Jev image judgment, subject probability). Jev down gives a human item, never a pass. The ending check covers the spoken ending and the displayed question and rejects follow requests. During the final run the Jev image reference was re","id":"P06-W11","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`checks.py:286` D4 never checked the first frame; begging regex too narrow.","verdict":"CONFIRMED"}
{"fix":"the original side is `original-excerpts-360.mp4`, which holds only the 2 s windows; `srcToX` and `xToSrc` map between source time and excerpt time and `replayCut` plays each cut's before and after windows together.","id":"P06-W12","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`review.template.html:273` cut replay played through discarded footage.","verdict":"CONFIRMED"}
{"fix":"the acceptance chain now has a real removal. v2 uses L3-t3 (its \"Ah.\" filler is cut). v3 is `restore the word at 00:08`, which restores \"Ah.\" (`change-request-v3.json`: resolved at 8.07 s, src 94.33 s). Restoring a leading filler that is not a cut still reports \"the cut has no removed stretch to res","id":"P06-W13","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`run.py:98` \"restore the word at 00:12\" failed on empty removals.","verdict":"CONFIRMED"}
{"fix":"`shq()` single-quote escaping for the note, the pick and the hook.","id":"P06-W14","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`review.template.html:322` shell command built with double quotes.","verdict":"CONFIRMED"}
{"fix":"`PACK_FILES` must all be listed in `manifest.outputs` with matching hashes; the QC file's structure and its sha binding to the final are validated; the final video may be absent only when `final_absent` is stated (ignored finals).","id":"P06-W15","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`run.py:303` `verify_pack` did not require full manifest coverage.","verdict":"CONFIRMED"}
{"fix":"when `manifest.json` exists, `engine qc run` writes `qc-rerun-<time>.json` in the work folder and leaves the pack unchanged.","id":"P06-W16","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`qc/cli.py:17` QC rerun overwrote a finished pack.","verdict":"CONFIRMED"}
{"fix":"ffprobe transfer and primaries are read; HDR (PQ or HLG, bt2020) is refused with capture instructions (zscale is not assumed).","id":"P06-W17","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`ingest.py:47` no HDR handling.","verdict":"CONFIRMED"}
{"fix":"negative cases for container, WER, offset, onset, loudness, peak, caption geometry, contrast, font, repeated take, dead air, hook length, begging ending, VTT, schedule, tick, tamper. The seeded negation test now also runs through the production editing path (`seeded_edl`). The suites now hold 54 QC ","id":"P06-W18","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`qc/tests/test_checks.py:24` weak tests.","verdict":"CONFIRMED"}
{"fix":"finals (`07-outputs/**/final-9x16.mp4`, about 26 MB each) are ignored again; the small review proxies (1.7 MB) and excerpts (0.35 MB) stay. A pack without its final verifies as `final_absent` and the final's sha256 stays in `manifest.json` and `qc.json`. `git check-ignore` confirms it; `git ls-files","id":"P06-W19","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`.gitignore:9` blanket MP4 exception.","verdict":"CONFIRMED"}
{"complete":true,"exit":0,"final_answer":true,"id":"P07-sol","kind":"review","model_ok":true,"package":"P07","read_only":true,"transcript":"08-audit/reviews/P07-sol.md","transcript_sha256":"2807f550b1562d90db7172fd8b093d6d59b81b8b6f263679bc52e66b04835817"}
{"fix":"`create` runs without `--wait`; the strict parser (JSON `id` must be one UUID) saves the id to `intent.json` and `create.raw.txt` at once. A per-clip flock (`.broll.lock`) serialises runs. State machine `probed -> reserved -> creating -> created -> checked/registered`. A re-run in `creating` looks t","id":"P07-B1","package":"P07","severity":"BLOCK","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"broll.py:250 `create --wait` before the job id is saved; timeout, retry and concurrency submit twice","verdict":"REAL"}
{"fix":"`reserve` books the probed credits through `spend.gate` (`job_id=reserve-<intent_id>`) before `create`. On the id, `bind_ledger` supersedes the reservation with the real row `higgsfield:<job id>` (`store.correct`). Package and weekly caps are checked at reservation, so a refusal happens before any j","id":"P07-B2","package":"P07","severity":"BLOCK","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"broll.py:241 no credit reservation before the job exists","verdict":"REAL"}
{"fix":"New `stills/procs.py`: `run` uses `envsafe.tool_env()`, `clean_run` uses `envsafe.clean_env` with only the named keep list and returns the real sanitation report. Every subprocess in stills (ffmpeg, ffprobe, curl, tesseract, agent-browser, higgsfield, jev-decide) goes through it; callers may not pas","id":"P07-B3","package":"P07","severity":"BLOCK","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"jevlib.py:33 subprocesses inherit the full process variables (HG4)","verdict":"REAL"}
{"fix":"`build.beat_problems` runs HG7 (price, withheld name, banned phrases) over every beat string, alt text and layout variable before any file is written; `BuildRefused` makes `cmd_build` exit 1. After rendering, a post-render QC (`build-qc.json`) checks bounds and overflow on the real DOM.","id":"P07-B4","package":"P07","severity":"BLOCK","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"build.py:64 build does not enforce HG7","verdict":"REAL"}
{"fix":"`COVER_VARS` allow-list with a type and range per variable; `checked_vars` raises `UnsafeSource` on anything else (no `;`, `{`, `url(`, `<`, `$`, quotes). The audit script now counts pseudo-element generated text and fails the file.","id":"P07-B5","package":"P07","severity":"BLOCK","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"render.py:118 cover vars are raw CSS (injection, pseudo-element `$49`)","verdict":"REAL"}
{"fix":"`check_jev` recomputes: PNG and readback sha256 equal the stored hashes, probabilities are finite floats in [0,1] and sum to 1, the pass is derived from the distribution (0.6 floor, negative control rejected), ffmpeg version must match. Stored `passed` is never read.","id":"P07-B6","package":"P07","severity":"BLOCK","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"check.py:185 readback trusts stored `passed` and probability","verdict":"REAL"}
{"fix":"`judge_frames(..., has_audio, meta_problems)` fails the verdict on an audio stream, a wrong size or a wrong duration; `jev-frames.json` and the manifest `hg6` block record `has_audio` and the limits.","id":"P07-B7","package":"P07","severity":"BLOCK","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"broll.py:279 audio blocks registration only, not the HG6 verdict","verdict":"REAL"}
{"fix":"`NAME_RE` (`[a-z0-9][a-z0-9-]{0,39}`), containment check against `assets/generated/`, symlink refusal.","id":"P07-W1","package":"P07","severity":"WARN","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"broll.py:224 `--name` path traversal","verdict":"REAL"}
{"fix":"Probe files are written in `x` mode to a fresh name; `intent.json` carries `prompt_sha256` and a changed prompt cannot reuse a booked folder; `bind_record` refuses a job whose prompt, model or params differ; legacy folders are adopted only when the job matches the prompt.","id":"P07-W2","package":"P07","severity":"WARN","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"broll.py:233 resume overwrites the probe, checks headroom first, no prompt binding","verdict":"REAL"}
{"fix":"Each judgment stores the alt text hash, the DOM text hash, the question and the options; `check_jev` recomputes all of them, so a changed alt text invalidates its judgment.","id":"P07-W3","package":"P07","severity":"WARN","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"check.py:195 alt judgments bind only the PNG hash","verdict":"REAL"}
{"fix":"The numbers gate is always on and covers slides, covers and alt text. Claims are `{role, nth, text, fact, label}`; `facts.check_bindings` matches whole numbers (digits and number words) in the named run, computes the fact from the review files and requires the label next to it.","id":"P07-W4","package":"P07","severity":"WARN","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"check.py:139 facts gate optional, substring matching, covers excluded","verdict":"REAL"}
{"fix":"`check_title_zone` checks the block and every text run of the title, plus clearance from the graphic.","id":"P07-W5","package":"P07","severity":"WARN","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"check.py:88 centre-zone checks the block, not the runs","verdict":"REAL"}
{"fix":"The CSS gate multiplies in opacity and alpha; `pixels.run_contrast` measures the PNG itself (97th percentile text pixel against the median of a ring around the run), so gradients and glows count. `check_ocr` reads each PNG with tesseract and requires the headline, no extra number and no HG7 term.","id":"P07-W6","package":"P07","severity":"WARN","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"check.py:105 contrast ignores alpha and background","verdict":"REAL"}
{"fix":"`write_manifest` records per-file layout and template hashes, the font faces loaded, and `procs.tool_versions` (ffmpeg, ffprobe, agent-browser, tesseract; the b-roll manifest adds higgsfield and curl).","id":"P07-W7","package":"P07","severity":"WARN","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"build.py:112 manifest omits layouts, fonts and tool versions","verdict":"REAL"}
{"fix":"36 new tests: `FakeHF` and `FakeMedia` drive the whole run (success, timeout, bad output, failed job, locked folder, cap, audio, size, legacy adoption). `distribution_problems` and `judge_frames` reject NaN, None, out-of-range and bad sums.","id":"P07-W8","package":"P07","severity":"WARN","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"test_stills.py:178 no run or failure-sequence tests; NaN accepted","verdict":"REAL"}
{"fix":"`runlog` call ids are `c` plus 20 hex characters (never a long digit run). `secrets_scan` keeps a narrow allowance for the historical `:call:<19 digits>` ids already in `runs.jsonl`, so old rows stay scannable.","id":"P07-W9","package":"P07","severity":"WARN","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"runlog.py:56 nanosecond call ids trip the Luhn secret scanner","verdict":"REAL"}
{"fix":"The stale `blind/still/verdicts.json` no longer exists (folder empty), so nothing stale stands in for a panel. The panel itself is not run: `engine judge asset --type still` needs a matched comparison carousel that a producer supplies (`judge matched` writes only text comparisons), and the script an","id":"P07-W10","package":"P07","severity":"WARN","source":"08-audit/reviews/P07-fixes.md","status":"partial","title":"verdicts.json:3 F1 panel waiting and stale","verdict":"PARTIAL"}
{"fix":"Honest state, not a code fault. `USE.md` says \"not yet placed in a film\" and names P06 and P08. It is now written once and never overwritten by a re-run, so the statement cannot be silently replaced. The clip is registered (HG6 passed). E4 passes only when a film uses it.","id":"P07-W11","package":"P07","severity":"WARN","source":"08-audit/reviews/P07-fixes.md","status":"partial","title":"USE.md:3 E4 clip not yet used in a film","verdict":"PARTIAL"}
{"complete":true,"exit":0,"final_answer":true,"id":"P08-sol","kind":"review","model_ok":true,"package":"P08","read_only":true,"transcript":"08-audit/reviews/P08-sol.md","transcript_sha256":"b58f68aaf89ba9db992edd92ddda7d1123fda31f7cc06fd1cbf67608fa89b00d"}
{"fix":"New `tick.py`. The only approval is a person's reply `approve <12 hex>` in the allowlisted Slack thread (`05-brand/people.json`, gate `claim`). The digest binds version, the three film SHA-256s and the claims table body. `tick apply` records it; `tick verify` re-reads the thread on every check. The ","id":"P08-B1","package":"P08","severity":"BLOCK","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`claims.py:75` The human tick came from free fields in `claims-tick.json`; v2 reused v1's tick, not bound to the revised bytes.","verdict":"Real."}
{"fix":"`claims.validate_md` parses both tables. Claim rows must equal the registered `CLAIMS` with evidence recomputed from fidelity, never the word in the file. Line rows must equal every on-screen line of the plan with its claim ids. `validate_plan` fails an unknown or missing claim id and a `|` in a lin","id":"P08-B2","package":"P08","severity":"BLOCK","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`qc.py:100` Claims validation was a text search; \"evidence ok\" and any `- [x]` passed; an unknown claim ID passed.","verdict":"Real."}
{"fix":"`jevcheck` schema `product-jev-2`: every version x format x scene with a capture (24 pairs). `validate` rebuilds the frames, recomputes image digests and prompt hashes, requires a matching successful `jev-mcp` call in `data/runs.jsonl`, checks the distribution, the 0.5 threshold, distinct film picks","id":"P08-B3","package":"P08","severity":"BLOCK","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`qc.py:95` Jev validation trusted `passed` and a public film hash; zero pairs passed; only v1 16:9 covered; no provenance.","verdict":"Real."}
{"fix":"`qc.version_checks` runs the same artifact checks on v1 and v2 (ids prefixed `v2.`): container, loudness, label, safe zone, HG7 frames, record hash, media, fidelity, claims.","id":"P08-B4","package":"P08","severity":"BLOCK","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`qc.py:73` v2 got no HG7 frame scan, safe-zone check, record-hash check or claims validation.","verdict":"Real."}
{"fix":"All checks go through `procs` (cleaned env). `tick.post_request` was also moved to `procs.run`.","id":"P08-B5","package":"P08","severity":"BLOCK","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`checks.py:199` HG7 OCR ran ffmpeg and tesseract with the inherited environment (HG4).","verdict":"Real."}
{"fix":"`check_destination`: loopback or an origin a person lists in `demo-origins.json` (shipped empty). `preflight` before the first click: status 200, no redirect, the invented tenant marker, a served build ID.","id":"P08-B6","package":"P08","severity":"BLOCK","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`capture.py:131` Capture accepted any URL and clicked Save draft and Approve and queue.","verdict":"Real."}
{"fix":"`safe_target` rejects `..`, `.`, empty, backslash, NUL and percent-encoded segments and anything that resolves outside the mirror. Rejected references go to `rejected-refs.json`.","id":"P08-B7","package":"P08","severity":"BLOCK","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`capture.py:186` Mirrored paths allowed traversal (`/_next/../../outside`).","verdict":"Real."}
{"fix":"The required states come from the delivered scenes. A missing receipt fails all its behaviours and stays counted.","id":"P08-B8","package":"P08","severity":"BLOCK","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`fidelity.py:78` Missing receipts left the denominator (removing three gave 9/9).","verdict":"Real."}
{"fix":"Receipts record `served_build_id`, `served_html_sha256`, `git_head`, `source_clean`. Source evidence uses `git show <recorded head>`, never the working tree. `build_problems` fails on any gap or a served/local mismatch.","id":"P08-W1","package":"P08","severity":"WARN","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`capture.py:76` Build provenance came from the local checkout; toast evidence read current source.","verdict":"Real."}
{"fix":"`scene_hash` includes hook media bytes and `render_deps_hash` (font bytes, template, renderer, encode recipe). `bed_recipe` hashes `music.py` plus the exact length.","id":"P08-W2","package":"P08","severity":"WARN","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`plan.py:173` Scene hashes omitted fonts and renderer; audio cache keyed by rounded length.","verdict":"Real."}
{"fix":"`timeline_problems`; `identity_report` fails on mismatched ids, bad timelines and frame-count mismatches. `revise.changed_between` derives the set from both plans.","id":"P08-W3","package":"P08","severity":"WARN","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`checks.py:176` `zip` truncation; v2 timelines not validated; changed set not derived.","verdict":"Real."}
{"fix":"Regenerated (`product-identity-2`, binds both film digests); `diff.md` regenerated. `revise` re-renders only changed scenes (`force_ids`). `qc` recomputes identity from the shipped films.","id":"P08-W4","package":"P08","severity":"WARN","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`v2/identity.json:14` Saved identity contradicted the films.","verdict":"Real; cause: a forced re-render is not bit-deterministic."}
{"fix":"OCR word-box geometry of the hook caption at four moments (`hook_geometry`).","id":"P08-W5","package":"P08","severity":"WARN","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`checks.py:153` Safe-zone QC skipped hook scenes.","verdict":"Real."}
{"fix":"Manifest, rights, disclosure and job IDs come from `hook_media_record`. Footage inputs carry digests; rights say \"NOT cleared\"; a consent item H2 opens. `media_checks` compares declarations with the actual media.","id":"P08-W6","package":"P08","severity":"WARN","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`build.py:134` After a footage swap, rights and manifest still named broll-01.","verdict":"Real."}
{"fix":"Each child runs in its own session; on timeout SIGTERM, grace, SIGKILL to the group, then reap.","id":"P08-W7","package":"P08","severity":"WARN","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`procs.py:15` A timeout killed only the immediate child.","verdict":"Real."}
{"fix":"New `tests/test_gates.py`: one failing input per gate above.","id":"P08-W8","package":"P08","severity":"WARN","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`tests/test_product.py:361` Tests were string checks with no negative test per gate.","verdict":"Real."}
{"complete":true,"exit":0,"final_answer":true,"id":"P09-sol","kind":"review","model_ok":true,"package":"P09","read_only":true,"transcript":"08-audit/reviews/P09-sol.md","transcript_sha256":"630881ec799992a45e845453171f99a57388e4eb58894ae54e6fab1b3d245ad4"}
{"fix":"`gate/runner.py` routes sends through `sendflow.run` (see above)","id":"P09-B1","package":"P09","severity":"BLOCK","source":"08-audit/reviews/P09-fixes.md","status":"fixed","title":"`engine send` bypassed the mail guard (suppression, warm-up, cold preflight, sequence)","verdict":"real"}
{"fix":"`sendflow.run` holds `store.writer_lock()` around reconcile, guard, `actions.run` and the record. New `receipt_sends`, `sent_rows`, `reconcile` rebuild missing sent rows from `send.receipt` audit rows (digest, approval_id). Cold DNS preflight runs before the lock","id":"P09-B2","package":"P09","severity":"BLOCK","source":"08-audit/reviews/P09-fixes.md","status":"fixed","title":"Guard check and send were not atomic; a crash after send lost the record, so a rerun could send twice","verdict":"real"}
{"fix":"`claims.json` now needs `eml_sha256`, `covers`, `not_claims`. `review.bind_check` rejects a hash mismatch, uncovered sentences and claims whose cover text is absent. `engine email review` includes `claims_bound_to_messages` in the overall result","id":"P09-W3","package":"P09","severity":"WARN","source":"08-audit/reviews/P09-fixes.md","status":"fixed","title":"Claims were not bound to the message bytes; a claim could cover text it did not check","verdict":"real"}
{"fix":"`claimcheck.sol_fingerprint` (prompt, claim, covers, evidence id/url/quote); `merge` is strict and treats a missing or different fingerprint as unchecked","id":"P09-W4","package":"P09","severity":"WARN","source":"08-audit/reviews/P09-fixes.md","status":"fixed","title":"Stale Sol verdicts were reused after the claim or evidence changed","verdict":"real"}
{"fix":"Pass needs Sol exactly `supported` with a matching fingerprint and Jev p >= 0.5. cold-b-2 was reworded because it was only partial","id":"P09-W5","package":"P09","severity":"WARN","source":"08-audit/reviews/P09-fixes.md","status":"fixed","title":"A Sol \"partial\" verdict passed","verdict":"real"}
{"fix":"Page, `claims.md` C20, `evidence.md` E23, `index.html` and `schema.jsonld` rebuilt: \"Step 1 of the work is a paid read-only check: five hours on your own systems, a live sample, a written go or no-go and a fixed quote.\" No price (price not approved)","id":"P09-W6","package":"P09","severity":"WARN","source":"08-audit/reviews/P09-fixes.md","status":"fixed","title":"CRM page said the free call \"includes\" a paid assessment","verdict":"real"}
{"fix":"`rules.subject_and_body` feeds E08, E09 and E13; E09 also catches the word \"price\" and currency. Subjects and messages reworded (\"founding offer\")","id":"P09-W7","package":"P09","severity":"WARN","source":"08-audit/reviews/P09-fixes.md","status":"fixed","title":"Subjects could carry a promise or price that E08/E09 did not see","verdict":"real"}
{"fix":"`split_body` returns tail lines (`extra`); E03 and E05 count them","id":"P09-W8","package":"P09","severity":"WARN","source":"08-audit/reviews/P09-fixes.md","status":"fixed","title":"An ask after the signature escaped the one-ask and length rules","verdict":"real"}
{"fix":"E17 needs explicit `X-ZS-Step` in 1-3, a segment in `06-templates/email/segments.json` whose kind equals `X-ZS-Kind`, and a step within that segment. Missing file fails. `proof.make_root` copies `segments.json`","id":"P09-W9","package":"P09","severity":"WARN","source":"08-audit/reviews/P09-fixes.md","status":"fixed","title":"E17 accepted a missing or wrong step and segment","verdict":"real"}
{"fix":"`tracker.import_capture` needs exactly one non-blank answer per requested prompt; others become `missing` rows (never a score of 0)","id":"P09-W10","package":"P09","severity":"WARN","source":"08-audit/reviews/P09-fixes.md","status":"fixed","title":"The AEO tracker accepted blank, duplicate or absent UI captures as answers","verdict":"real"}
{"fix":"`commit.canonical_mailbox` and `canonical_tag`; `suppress.add` stores the canonical tag; `check` matches by ref, canonical, exact and legacy tags","id":"P09-W11","package":"P09","severity":"WARN","source":"08-audit/reviews/P09-fixes.md","status":"fixed","title":"A plus-alias or dotted Gmail address escaped the suppression list","verdict":"real"}
{"fix":"Recursive SPF walk: include and redirect, 10-lookup limit, loop detection, `ip4`/`ip6`, duplicate tags","id":"P09-W12","package":"P09","severity":"WARN","source":"08-audit/reviews/P09-fixes.md","status":"fixed","title":"SPF check ignored include, redirect and lookup limits","verdict":"real"}
{"fix":"Multiple DMARC records fail; fallback to the organizational domain; policy parsed from tags","id":"P09-W13","package":"P09","severity":"WARN","source":"08-audit/reviews/P09-fixes.md","status":"fixed","title":"DMARC check accepted several records and had no organizational-domain fallback","verdict":"real"}
{"fix":"Key must parse: RSA >= 1024 bits (DER), ed25519 32 bytes; revoked or empty `p=` rejected","id":"P09-W14","package":"P09","severity":"WARN","source":"08-audit/reviews/P09-fixes.md","status":"fixed","title":"DKIM check accepted any non-empty `p=`","verdict":"real"}
{"complete":true,"exit":0,"final_answer":true,"id":"P10-sol","kind":"review","model_ok":true,"package":"P10","read_only":true,"transcript":"08-audit/reviews/P10-sol.md","transcript_sha256":"dcd66cd8039820be50c44df1ff7cddd04cd5b43b74a43f60037f5acd024febd7"}
{"fix":"The sealed key now holds `judge_pack_sha256` for every judge folder and a `brief_sha256`. `lock_ballot` checks the folder digest against pack.json. `open_key` and `check_pack` compare the folder hash, roster, brief hash and each label's files (against `key[\"items\"][role][\"shown\"]`) with the sealed c","id":"P10-B1","package":"P10","severity":"BLOCK","source":"08-audit/reviews/P10-fixes.md","status":"fixed","title":"Judge inputs not bound to the sealed key","verdict":"Real"}
{"fix":"`open_key` verifies the sealed roster first. It needs a lock for every sealed judge, or a narrow event with a valid MAC (HMAC under the escrow secret; `ledger.jsonl` rows for lock, narrow and open carry `_event_mac`). An empty expected list with no locks leaves the key sealed. It checks lock MACs, b","id":"P10-B2","package":"P10","severity":"BLOCK","source":"08-audit/reviews/P10-fixes.md","status":"fixed","title":"The key opens with no locks","verdict":"Real"}
{"fix":"Role-named item copies and source snapshots now live in `escrow_dir()/<pack_id>.stage/{items,source-snapshot}` (git-ignored `.escrow/`), not in `sealed/`. A failed build removes the stage (`_discard`). 30 legacy `sealed/items` and `sealed/source-snapshot` dirs under `08-audit` were deleted; they wer","id":"P10-B3","package":"P10","severity":"BLOCK","source":"08-audit/reviews/P10-fixes.md","status":"fixed","title":"Plaintext role copies inside the pack","verdict":"Real"}
{"fix":"`validate_ballot` needs typed `at` (position), `note` (string, 8+ chars, 2+ words), `saw`, `last_third`, `last_third_at`. `position_fraction` resolves a position against the item: a text line number, \"line N\" or an exact quote of 10+ chars; a frame index, \"NNN.png\", a time such as \"t=12s\" or a regio","id":"P10-B4","package":"P10","severity":"BLOCK","source":"08-audit/reviews/P10-fixes.md","status":"fixed","title":"Untyped citations","verdict":"Real"}
{"fix":"`summarize_types()` revalidates every cached pack with `check_pack`, lists the required examples per type (`04-agents/judges/required-examples.json`), and reports missing and failing examples. A failed example is not replaced by a newer pass of a different example; a later revision of the same examp","id":"P10-B5","package":"P10","severity":"BLOCK","source":"08-audit/reviews/P10-fixes.md","status":"fixed","title":"Summary hides failures","verdict":"Real"}
{"fix":"`check_pack(..., registry=None)` fails when a judge's family in the pack differs from the registry. `active_judges` recomputes from history and the current registry (backend, model, family fingerprint). The probe doc is bound to registry family, model and backend (`probe_matches`); probe records now","id":"P10-W1","package":"P10","severity":"WARN","source":"08-audit/reviews/P10-fixes.md","status":"fixed","title":"runs.py:229 registry drift","verdict":"Real"}
{"fix":"The judge CLI runs under a `sandbox-exec` profile that denies file-read and file-write of the engine root (`sandbox_profile`, `sandbox_wrap`; `ZS_JUDGE_SANDBOX=0` turns it off; skipped only when the judge cwd is inside the root, which tests use). Per-CLI hardening in `make_runner`: claude gets `--st","id":"P10-W2","package":"P10","severity":"WARN","source":"08-audit/reviews/P10-fixes.md","status":"partial","title":"panel.py:79 judge sandbox","verdict":"Real, partly closed"}
{"fix":"`video_evidence_problems` is enforced in `build_pack` when type is video: at least 6 frames, numeric increasing timestamps, first frame at 1.0 s or earlier, max gap 8 s, transcript of 12+ words. Run candidate and comparison items need a timed .vtt reaching the last frame minus 8 s. An mp4 needs 3-18","id":"P10-W3","package":"P10","severity":"WARN","source":"08-audit/reviews/P10-fixes.md","status":"fixed","title":"core.py:255 video evidence","verdict":"Real"}
{"fix":"A judge is active only after its last 3 calibration runs under the same fingerprint (backend, model, family) were all valid. Failed runs stay in `calibration-history.jsonl`, so a judge cannot be re-rolled until it passes. `calibrate_type(..., repeat=3)` loops `calibrate_once`; `calibration.json` is ","id":"P10-W4","package":"P10","severity":"WARN","source":"08-audit/reviews/P10-fixes.md","status":"fixed","title":"runs.py:190 reroll eligibility","verdict":"Real"}
{"fix":"`seal_key` writes a `GITIGNORE` (`.escrow/`, `calibration-*/judges/`, `calibration-*/ballots/`) when missing, and `08-audit/judge-runs/.gitignore` holds the same patterns.","id":"P10-W5","package":"P10","severity":"WARN","source":"08-audit/reviews/P10-fixes.md","status":"fixed","title":"core.py:483 private anchors committable","verdict":"Real"}
{"fix":"`lint_text` and `redact_text` use `_ATTR_KEYS` / `_ATTRIBUTION` to catch \"model: X\", \"written by X\" and similar attribution forms. Ordinary sentences are untouched.","id":"P10-W6","package":"P10","severity":"WARN","source":"08-audit/reviews/P10-fixes.md","status":"fixed","title":"core.py:125 lint attribution","verdict":"Real (found during the review)"}
{"complete":true,"exit":0,"final_answer":true,"id":"P11-sol","kind":"review","model_ok":true,"package":"P11","read_only":true,"transcript":"08-audit/checks/reviews/transcripts/P11-sol.md","transcript_sha256":"455a52b112c224944e89187b69619a5a438b0b5fb56fa8cbcea7a08825f4b48e"}
{"fix":"","id":"P11R-B1","package":"P11","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"measure/cli.py:13]: The scheduler invokes `measure run --due` and `learn weekly`; both CLIs reject these commands with exit 2. The scheduler test stops at the earlier cut failure, masking these P11 failures. Fix: implement the scheduled com","verdict":"rerun finding, no fix recorded"}
{"fix":"","id":"P11R-B2","package":"P11","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"learn/review.py:279]: Review files are overwritten before checking whether the week was decided. A probe rewrote the approved content while returning the existing decision IDs. Fix: check decisions before writing and preserve approved bytes","verdict":"rerun finding, no fix recorded"}
{"fix":"","id":"P11R-B3","package":"P11","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"learn/spotcheck.py:176]: Spot checking validates Monday views only and ignores `dashboard.json` values. With a clean positive control, changing Monday lifts to `99.99` or a JSON value to `999` still passed. Fix: compare every reported figur","verdict":"rerun finding, no fix recorded"}
{"fix":"","id":"P11R-W1","package":"P11","severity":"WARN","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"learn/dashboard.py:188]: Totals count readings rather than unique post snapshots. An agreeing second source increased Instagram views from 76,342 to 84,219 without adding a post. Fix: select one reconciled value per post, window and metric ","verdict":"rerun finding, no fix recorded"}
{"fix":"","id":"P11R-W2","package":"P11","severity":"WARN","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"learn/join.py:65]: Only the first reading supplies metrics. A later nonconflicting reading containing a previously missing hold value leaves hold unavailable. Fix: reconcile complementary readings per metric while retaining provenance and d","verdict":"rerun finding, no fix recorded"}
{"fix":"","id":"P11R-W3","package":"P11","severity":"WARN","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"learn/lift.py:51]: Comparable posts are sorted by timestamp text rather than UTC time. Mixed offsets produced lift 1.308 instead of 1.545, changing the winner classification; the SQL recomputation repeats this error. Fix: sort both paths by","verdict":"rerun finding, no fix recorded"}
{"fix":"","id":"P11R-W4","package":"P11","severity":"WARN","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"learn/review.py:140]: Weekly winners and losers include the entire post history. Advancing the clock two weeks returned identical winners; all rehearsal posts predate the reported week. Fix: define the weekly reporting cohort separately fro","verdict":"rerun finding, no fix recorded"}
{"fix":"","id":"P11R-W5","package":"P11","severity":"WARN","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"learn/calibrate.py:43]: Calibration averages judges together, contrary to SPEC §5’s per-judge correlation. Opposing judges collapsed into an undefined panel correlation, concealing the negatively correlated judge. Fix: calculate each judge’","verdict":"rerun finding, no fix recorded"}
{"fix":"","id":"P11R-W6","package":"P11","severity":"WARN","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"learn/review.py:149]: Each review designs a fresh experiment without reading previous experiments or results. Stop rules remain prose and previous changes are never revisited. Fix: report the existing experiment’s progress/result against it","verdict":"rerun finding, no fix recorded"}
{"fix":"","id":"P11R-W7","package":"P11","severity":"WARN","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"learn/spotcheck.py:132]: The checker bypasses business-export validation. Invalid JSON raises `JSONDecodeError`, a JSON list raises `AttributeError`, and rejected negative values become mismatches instead of unavailable values. Fix: apply t","verdict":"rerun finding, no fix recorded"}
{"fix":"","id":"P11R-W8","package":"P11","severity":"WARN","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"learn/dashboard.py:221]: Export staleness and validation problems are omitted from the rendered business tiles. Collection also ignores its supplied clock when loading the export. Fix: pass `now` to the loader and display stale/error reason","verdict":"rerun finding, no fix recorded"}
{"fix":"","id":"P11R-W9","package":"P11","severity":"WARN","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"learn/dashboard.py:152]: With no citation observations, the headline reports `0` cited prompts while individual engines correctly report unavailable. Fix: make the headline unavailable until observations exist, with coverage shown separatel","verdict":"rerun finding, no fix recorded"}
{"fix":"","id":"P11R-W10","package":"P11","severity":"WARN","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"measure/store.py:193]: A naive publication timestamp still crashes snapshots, joins and window closing. Such timestamps pass the shared schema; only ingestion handles them safely. Fix: validate publication times before window processing and","verdict":"rerun finding, no fix recorded"}
{"fix":"","id":"P11R-W11","package":"P11","severity":"WARN","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"measure/parsers.py:247]: Valid JSON with an invalid outer shape is not handled. JSON `null` crashes all three JSON parsers with `TypeError`. Fix: validate root and collection types before iteration and return structured parse errors.","verdict":"rerun finding, no fix recorded"}
{"fix":"","id":"P11R-W12","package":"P11","severity":"WARN","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"learn/verify.py:85]: H2 requires positive winner and loser counts, proposed experiments and an untuned calibration unconditionally. Valid empty weeks, running experiments and successful calibration at 30 posts therefore fail. Fix: separate ","verdict":"rerun finding, no fix recorded"}
{"fix":"","id":"P11R-W13","package":"P11","severity":"WARN","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"learn/spotcheck.py:59]: SQL lift and Monday-view checks always query rehearsal tables, including for documented live builds. Fix: select the cohort from the report and use the corresponding tables consistently.","verdict":"rerun finding, no fix recorded"}
{"fix":"","id":"P11R-W14","package":"P11","severity":"WARN","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"learn/cli.py:142]: Rights always identify rehearsal inputs, even for live builds, and the manifest registers no input hashes. Changes to source data cannot invalidate the manifest. Fix: register the actual input files and hashes, including ","verdict":"rerun finding, no fix recorded"}
{"fix":"","id":"P11R-W15","package":"P11","severity":"WARN","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"manifest.json:8]: The bundle retains `h2_cmd_ok: true`, but its current spot check fails (`prod_assets`: page 2, SQL 4), and `spotcheck.json` no longer matches its manifest hash. Fix: regenerate the complete evidence bundle together and ver","verdict":"rerun finding, no fix recorded"}
{"fix":"","id":"P11R-W16","package":"P11","severity":"WARN","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"learn/review.py:174]: Markdown escaping handles pipes and newlines but preserves raw HTML; shared-field and proposal text is also interpolated directly. Fix: escape HTML and active Markdown syntax in all untrusted values, with hostile-text ","verdict":"rerun finding, no fix recorded"}
{"fix":"`03-pipelines/measure/business.py`: whole-count and finite-amount validation, object check, 1 MB cap, dated `as_of` required, 8-day stale flag, every refusal gives a reason, never raises","id":"P11-F1","package":"P11","severity":"BLOCK","source":"08-audit/reviews/P11-fixes.md","status":"fixed","title":"`business.load` crashed on NaN, Infinity, a JSON list, a non-string `as_of`; 1.5 shown as \"1\"; no staleness","verdict":"Real (BLOCK)"}
{"fix":"`parsers._tz` requires an IANA name (`zoneinfo`)","id":"P11-F2","package":"P11","severity":"WARN","source":"08-audit/reviews/P11-fixes.md","status":"fixed","title":"Timezone only checked for non-empty","verdict":"Real (WARN)"}
{"fix":"`parse_tiktok_csv` returns `([], [error])`; `parse_file` uses `.get`","id":"P11-F3","package":"P11","severity":"BLOCK","source":"08-audit/reviews/P11-fixes.md","status":"fixed","title":"TikTok CSV with no capture time or timezone raised an uncaught `ParseError`","verdict":"Real (BLOCK)"}
{"fix":"`parse_manual` requires `confirmation.ref` for those modes (fixture mode stays rehearsal-only)","id":"P11-F4","package":"P11","severity":"WARN","source":"08-audit/reviews/P11-fixes.md","status":"fixed","title":"Manual screenshot read counted with `confirmed=true` and mode `jev` or `human` but no `ref`","verdict":"Real (WARN)"}
{"fix":"wrapped into an `orphans` entry with a reason; `check_windows` also guards it","id":"P11-F5","package":"P11","severity":"BLOCK","source":"08-audit/reviews/P11-fixes.md","status":"fixed","title":"`store.ingest` crashed on a post with a naive `posted_at`","verdict":"Real (BLOCK)"}
{"fix":"both `_now` use `windows.parse_ts` and exit with one clear line","id":"P11-F6","package":"P11","severity":"WARN","source":"08-audit/reviews/P11-fixes.md","status":"fixed","title":"`--now` with a naive time crashed with a traceback (both CLIs)","verdict":"Real (WARN)"}
{"fix":"`demo` flag (default: rehearsal store) on `check_coverage`, `check_metric_fields`, `check_unavailable`, `check_windows`, `check_dedupe_and_conflicts`; every rule that applies to rows still applies live","id":"P11-F7","package":"P11","severity":"BLOCK","source":"08-audit/reviews/P11-fixes.md","status":"fixed","title":"H1 demanded the rehearsal anomalies (stray, missed, conflict, unavailable, 10 posts) on a live store, so live H1 could never pass","verdict":"Real (BLOCK)"}
{"fix":"`experiments.METRIC_FOR` maps variable to metric; hypothesis, stop rule and the stored row name it; a platform without that read is left out, not swapped","id":"P11-F8","package":"P11","severity":"WARN","source":"08-audit/reviews/P11-fixes.md","status":"fixed","title":"The experiment hypothesis always said \"3-second-hold lift\" and the stop rule named no metric","verdict":"Real (WARN)"}
{"fix":"key now holds a hash of `monday.md` (without its \"computed at\" time) and of the experiment wording; a changed proposal supersedes the undecided one; a decided week is never proposed over","id":"P11-F9","package":"P11","severity":"WARN","source":"08-audit/reviews/P11-fixes.md","status":"fixed","title":"Reviews row keyed by week only: a changed Monday review was silently dropped, and a stale experiment kept old wording","verdict":"Real (WARN)"}
{"fix":"`review._cell`","id":"P11-F10","package":"P11","severity":"WARN","source":"08-audit/reviews/P11-fixes.md","status":"fixed","title":"Markdown table cells did not escape `|` or line breaks","verdict":"Real (WARN)"}
{"fix":"`BRIEF8_FIRST` lives in `dashboard.py`; `business_first` and H2 both use it; H2 now needs an exact match","id":"P11-F11","package":"P11","severity":"WARN","source":"08-audit/reviews/P11-fixes.md","status":"fixed","title":"`dashboard.json` `business_first` listed `biz_attr_direct` instead of citations; verify read it from the same slice","verdict":"Real (WARN)"}
{"fix":"`_q()` doubles single quotes","id":"P11-F12","package":"P11","severity":"WARN","source":"08-audit/reviews/P11-fixes.md","status":"fixed","title":"SQL strings in `dashboard.json` interpolated the engine name unescaped","verdict":"Real (WARN)"}
{"fix":"`network_refs()`: also `src`, `href`, `action`, `srcset`, `@import`, `url()` other than `data:`, link, form, iframe, object, meta refresh. Build and H2 share it. Inlined base64 fonts do not trip it","id":"P11-F13","package":"P11","severity":"WARN","source":"08-audit/reviews/P11-fixes.md","status":"fixed","title":"No-network check only matched `https?://` and `<script`","verdict":"Real (WARN)"}
{"fix":"12 tests added (measure 20 to 32, learn 20 to 29); the orphan test now asserts the named join check fails","id":"P11-F14","package":"P11","severity":"WARN","source":"08-audit/reviews/P11-fixes.md","status":"fixed","title":"Missing tests: empty store, malformed export, escaping, manual ref, bad timezone, calibration at 30 pairs, YouTube hold not inferred; orphan test matched loosely","verdict":"Real"}
{"fix":"Brand template is dark; the approved design is kept unchanged","id":"P11-F15","package":"P11","severity":"WARN","source":"08-audit/reviews/P11-fixes.md","status":"false","title":"Dashboard is dark only","verdict":"False"}
{"fix":"A fixed path means no caller can point the engine at another file; read-only","id":"P11-F16","package":"P11","severity":"WARN","source":"08-audit/reviews/P11-fixes.md","status":"false","title":"Business export path is fixed, not an argument","verdict":"False (by design)"}
{"fix":"The review states it is organic, small numbers and a pointer, not proof; nothing is applied; calibration stays \"not tuned\" under 30","id":"P11-F17","package":"P11","severity":"WARN","source":"08-audit/reviews/P11-fixes.md","status":"false","title":"Small-n winners and losers are proposed with 2 posts","verdict":"False"}
{"fix":"A person decides outside this package; the analyst only writes `proposed` rows and leaves `decided_by` empty","id":"P11-F18","package":"P11","severity":"WARN","source":"08-audit/reviews/P11-fixes.md","status":"false","title":"`decided_by` is not gated by the learn code","verdict":"False"}
{"fix":"Correct: a published post with a closed window and no read or missed row is a defect; `measure close-windows` fills it","id":"P11-F19","package":"P11","severity":"WARN","source":"08-audit/reviews/P11-fixes.md","status":"false","title":"The orphan side effect (a post with no metrics) fails more than the join check in H1","verdict":"False"}
{"complete":true,"exit":0,"final_answer":true,"id":"P12-sol","kind":"review","model_ok":true,"package":"P12","read_only":true,"transcript":"08-audit/reviews/P12-sol.md","transcript_sha256":"7d65fd4afbc2f731ad31b803761cdb8c8e2320b80b68dcfd70c789492f6bf45b"}
{"fix":"`capture_pilot.py all` needs a strict check first, runs each receipt with crash capture, and on any FAIL calls `close_pilot`: `pilot.py stop`, then reads back status, tailnet route and port, writes receipt g. Exit 1 on FAIL","id":"P12-B1","package":"P12","severity":"BLOCK","source":"08-audit/reviews/P12-fixes.md","status":"fixed","title":"capture_pilot:339 receipt d records api.anthropic.com traffic, capture goes on","verdict":"Real"}
{"fix":"`env=envsafe.tool_env()` on the alert subprocess; same for every subprocess in `plist.py`","id":"P12-B2","package":"P12","severity":"BLOCK","source":"08-audit/reviews/P12-fixes.md","status":"fixed","title":"ops/alert.py:50 zs-slack child inherits parent environment","verdict":"Real"}
{"fix":"`decide(argv, env)` refuses the turn (exit 3, audit row `refused`, result event) before any child exists when the config-dir settings.json, any `--settings` file or inline JSON holds a credential key; unreadable settings also refuse","id":"P12-B3","package":"P12","severity":"BLOCK","source":"08-audit/reviews/P12-fixes.md","status":"fixed","title":"claude_capped:217 credential settings audited only; `--settings` file ignored","verdict":"Real"}
{"fix":"`evaluate(obs, strict)` is pure and checks 29 conditions: wrapper path, 4 allowed instance variables with no billing prefix, no other instance with a billing variable, token cap bound, audit path, exactly one MCP server (command, args, envKeys) in API and config file, QA deny of all 3 send tools, cl","id":"P12-B4","package":"P12","severity":"BLOCK","source":"08-audit/reviews/P12-fixes.md","status":"fixed","title":"pilot:314 `check` misses wrapper path, extra MCP, instance billing vars, QA denials; absent evidence passes","verdict":"Real (reproduced as 23/23 pass)"}
{"fix":"aeo step is `aeo track --record`; digest step is `digest build --post`","id":"P12-B5","package":"P12","severity":"BLOCK","source":"08-audit/reviews/P12-fixes.md","status":"fixed","title":"ops/jobs.py:82 aeo and digest call unsupported commands","verdict":"Real"}
{"fix":"The inert sink refuses undeclared fields and compact JSON over 180 chars; Content Chief soul says keep sends short. Receipt c sends two payloads that differ after char 200 and shows both refused","id":"P12-W6","package":"P12","severity":"WARN","source":"08-audit/reviews/P12-fixes.md","status":"fixed","title":"tool-summary.ts:72 approval card cuts input at 200 chars, Allow runs all","verdict":"Real. The pin is not editable"}
{"fix":"Slot closes only when every step finished or is not built and at least one ran; unfinished steps keep the slot open and resume","id":"P12-W7","package":"P12","severity":"WARN","source":"08-audit/reviews/P12-fixes.md","status":"fixed","title":"runner:312 partial `not_built` advances the watermark","verdict":"Real"}
{"fix":"`step_done` rows keyed by job, slot, input hash; a rerun skips done steps","id":"P12-W8","package":"P12","severity":"WARN","source":"08-audit/reviews/P12-fixes.md","status":"fixed","title":"runner:250 retry repeats finished steps","verdict":"Real"}
{"fix":"`_reconcile` runs on every trigger from `ok` end rows; `rebuild_from_runs` returns watermark, `seen` and `inbox_hash`","id":"P12-W9","package":"P12","severity":"WARN","source":"08-audit/reviews/P12-fixes.md","status":"fixed","title":"runner:184 recovery only when the watermark is missing; `seen` and `inbox_hash` not rebuilt","verdict":"Real"}
{"fix":"`apply` takes the lifecycle Lock, verifies `running_pid` and `owns_port`, runs strict check, closes the route on failure, returns nonzero on any failure; `start` returns 1 if the route fails","id":"P12-W10","package":"P12","severity":"WARN","source":"08-audit/reviews/P12-fixes.md","status":"fixed","title":"pilot:254 `apply` has no lock, no ownership check, returns 0 on failure","verdict":"Real"}
{"fix":"Named GAP printed on every `check`; log check kept; PILOT.md says so. Residual risk: a person who opens the UI must set the opt-out first. The pilot opens no page","id":"P12-W11","package":"P12","severity":"WARN","source":"08-audit/reviews/P12-fixes.md","status":"fixed","title":"pilot:312 no \"posthog\" in the log does not prove analytics off","verdict":"Real, not enforceable. PostHog is client-side and the opt-ou"}
{"fix":"`stream-json` is metered live; `json` and `text` run as one bounded `--output-format json` call (120 s, killpg) metered from result usage; other formats refused","id":"P12-W12","package":"P12","severity":"WARN","source":"08-audit/reviews/P12-fixes.md","status":"fixed","title":"claude_capped:238 plain `-p` unmetered","verdict":"Real"}
{"fix":"`_run_child` starts a new session; `_terminate_group` kills and reaps the group before the lock is released","id":"P12-W13","package":"P12","severity":"WARN","source":"08-audit/reviews/P12-fixes.md","status":"fixed","title":"runner:154 timeout kills only the immediate child","verdict":"Real"}
{"fix":"Baseline deltas, http 2xx on Allow, new row args equal the approved payload, nonce, pending cards denied in `finally`","id":"P12-W14","package":"P12","severity":"WARN","source":"08-audit/reviews/P12-fixes.md","status":"fixed","title":"capture_pilot:135 receipt c global counts, no argument check","verdict":"Real"}
{"fix":"Calendar entries come from `slots.interval_times`; test asserts equality","id":"P12-N15","package":"P12","severity":"NIT","source":"08-audit/reviews/P12-fixes.md","status":"fixed","title":"ops/plist.py:38 inbox plist 32 triggers vs 31 slots","verdict":"Real"}
{"file":"08-audit/checks/A1.py","finding_ids":["R001","R411","R233","R590"],"fix":"Every pinned tool (hyperframes via npx@0.9.70, ffmpeg, ffprobe, higgsfield, claude, codex, agy) is now run directly; whisper-cli is read from its realpath. Both doctor's installed value and the probed value must satisfy the lock pin under the lock's policy (claude/codex/agy are 'min' in the lock, so not strict equality) and must agree.","id":"P13-A1-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-A.md; 08-audit/checks/reviews/transcripts/audit-deepseek-A.md; 08-audit/checks/reviews/transcripts/audit-carbon-A.md; 08-audit/checks/reviews/transcripts/audit-grok-A.md","status":"fixed","title":"Tool versions (incl. claude/codex/agy) accepted from doctor's report; claude/codex/agy only needed ok:true","verdict":"Real"}
{"file":"08-audit/checks/A1.py","finding_ids":["R238","R414"],"fix":"Each probe needs exit 0. Every version regex ends with a negative lookahead (?![\\w.\\-+]), so 9.0.2.1 or 9.0.2_1 no longer matches 9.0.2.","id":"P13-A1-2","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-carbon-A.md; 08-audit/checks/reviews/transcripts/audit-deepseek-A.md","status":"fixed","title":"ffmpeg/higgsfield probes ignored the exit code, and version regexes had no trailing boundary","verdict":"Real"}
{"file":"08-audit/checks/A1.py","finding_ids":["R232"],"fix":"The check finds the large-v3-turbo entry safely and accepts '-' or '_'. It globs the model file on disk, then re-hashes it and checks its size against the lock's sha256 and byte count.","id":"P13-A1-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-A.md","status":"fixed","title":"Whisper model only name-checked in the lock; IndexError on empty files; hyphen names false-fail","verdict":"Real"}
{"file":"08-audit/checks/A1.py","finding_ids":["R413"],"fix":"The check now requires a named 'tone-map' check in doctor's checks with answer yes or no that equals tone_map_supported. It also runs both HDR-to-SDR ffmpeg chains here and requires the same answer.","id":"P13-A1-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-A.md","status":"fixed","title":"Missing tone-map check defaulted to 'no' and passed","verdict":"Real"}
{"file":"08-audit/checks/A1.py","finding_ids":["R234","R591"],"fix":"The check copies the golden project to a temp dir, renders it with hyperframes@0.9.70 and runs 'hyperframes diff' against golden.mp4 there, requiring exit 0, pass true and ssim frames > 0. Doctor's own golden record must also be status ok with integer frames > 0. The model hash and the tool probes from R591 are covered in A1-1 and A1-3. Measured run time is about 20 s.","id":"P13-A1-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-A.md; 08-audit/checks/reviews/transcripts/audit-grok-A.md","status":"fixed","title":"Golden diff accepted from doctor's embedded record without an independent run","verdict":"Real"}
{"file":"08-audit/checks/A2.py","finding_ids":["R002","R227","R404","R585"],"fix":"The check copies every live and _rehearsal JSONL into a temp root with no SQLite and runs 'engine --root <tmp> db rebuild'. It then queries the new SQLite for live and rehearsal counts per table and compares them with counts parsed and schema-validated here from the raw bytes, with torn tails detected. The real-tree db verify part is gone, so a missing engine.sqlite no longer false-fails.","id":"P13-A2-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-A.md; 08-audit/checks/reviews/transcripts/audit-carbon-A.md; 08-audit/checks/reviews/transcripts/audit-deepseek-A.md; 08-audit/checks/reviews/transcripts/audit-grok-A.md","status":"fixed","title":"engine db rebuild never run; counts trusted from db verify on a possibly stale or absent SQLite","verdict":"Real"}
{"file":"08-audit/checks/A2.py","finding_ids":["R003","R004"],"fix":"Rows are now read back from the file bytes. The check needs the exact set of 100 worker/sequence handles with unique ids, plus no bad line and no torn tail. The shared-key workers now write valid creators rows, every exit code must be 0, and each of the 10 shared keys must appear exactly once on disk.","id":"P13-A2-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-A.md","status":"fixed","title":"Concurrent writers checked by row count only; shared-key workers wrote invalid rows to outliers with exits ignored","verdict":"Real"}
{"file":"08-audit/checks/A2.py","finding_ids":["R005","R229","R588"],"fix":"The key is now repeated through two fresh Store instances. The check re-reads creators.jsonl and requires exactly one line with that idempotency_key.","id":"P13-A2-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-A.md; 08-audit/checks/reviews/transcripts/audit-carbon-A.md; 08-audit/checks/reviews/transcripts/audit-grok-A.md","status":"fixed","title":"Idempotency decided from the written flags of one Store instance","verdict":"Real"}
{"file":"08-audit/checks/A2.py","finding_ids":["R589"],"fix":"Exactly one quarantine record must hold the planted 'torn-row' bytes (raw_b64 decoded). The live file must no longer contain them and must end with a newline. Live rows must be the prior count + 1, with the new row last.","id":"P13-A2-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-A.md","status":"fixed","title":"Quarantine pass did not look at the planted bytes","verdict":"Real"}
{"file":"08-audit/checks/A2.py","finding_ids":["R006","R228","R583"],"fix":"The check snapshots the live file bytes, appends a rehearsal row, and requires the live bytes unchanged. The 'reh' row must appear exactly once, flagged rehearsal, in _rehearsal/creators.jsonl, and that file may only have grown.","id":"P13-A2-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-A.md; 08-audit/checks/reviews/transcripts/audit-carbon-A.md; 08-audit/checks/reviews/transcripts/audit-grok-A.md","status":"fixed","title":"Rehearsal exclusion compared the live count with the same live read (tautology)","verdict":"Real"}
{"file":"08-audit/checks/A2.py","finding_ids":["R416"],"fix":"The check now requires rehearsal rows in the real data/_rehearsal (1080 today). The rebuilt SQLite must count live and rehearsal rows separately and match. A live line carrying the rehearsal flag counts as an invalid line.","id":"P13-A2-6","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-deepseek-A.md","status":"fixed","title":"Real-tree rehearsal assertion passes vacuously when no rehearsal rows exist","verdict":"Real"}
{"file":"08-audit/checks/A2.py","finding_ids":["R007","R237","R415","R584"],"fix":"The probe now accepts only schema.ValidationError that names source_url, with the file bytes unchanged; any other exception fails. A new part requires every SPEC table's schema to refuse {}. Not changed: R237's 'internal_rehearsal' row label is a package label (SPEC section 2), not a row field. R584's 'returns written=False' case does not apply because Store.append raises on invalid rows.","id":"P13-A2-7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-A.md; 08-audit/checks/reviews/transcripts/audit-carbon-A.md; 08-audit/checks/reviews/transcripts/audit-deepseek-A.md; 08-audit/checks/reviews/transcripts/audit-grok-A.md","status":"fixed","title":"Schema-refusal probe accepted any exception and never re-read the file; empty schemas not detected","verdict":"Real"}
{"file":"08-audit/checks/A3.py","finding_ids":["R008","R403","R225","R597"],"fix":"Run folders are now listed from the tree: every top-level folder under O plus every v<N> folder. A folder that only holds v<N> folders counts as a container. Each run folder must have manifest.json (11 of 11 today). The >=8 and >100 minimums are gone (see A3-2), and so is the 40-manifest cap (see A3-5).","id":"P13-A3-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-A.md; 08-audit/checks/reviews/transcripts/audit-deepseek-A.md; 08-audit/checks/reviews/transcripts/audit-carbon-A.md; 08-audit/checks/reviews/transcripts/audit-grok-A.md","status":"fixed","title":"Run folders discovered from existing manifests, so a run folder without a manifest is invisible","verdict":"Real"}
{"file":"08-audit/checks/A3.py","finding_ids":["R009"],"fix":"Both minimums are removed. The check now needs at least one run folder, every run folder covered, and every listed file re-hashed.","id":"P13-A3-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-A.md","status":"fixed","title":"Arbitrary minimums (>=8 manifests, >100 re-hashed files) not in the rubric","verdict":"Real"}
{"file":"08-audit/checks/A3.py","finding_ids":["R596","R410","R236"],"fix":"run_id and pipeline must be non-empty strings. inputs, outputs, models and higgsfield must be lists, with outputs non-empty. prompt_versions and tools must be dict or list, and ai_generated a bool. The rights block needs a non-empty inputs list and non-empty source, licence, scope and ai_disclosure. content_digest is recomputed with sha256_json.","id":"P13-A3-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-A.md; 08-audit/checks/reviews/transcripts/audit-deepseek-A.md; 08-audit/checks/reviews/transcripts/audit-carbon-A.md","status":"fixed","title":"Required manifest fields presence-only; null metadata or empty outputs pass","verdict":"Real"}
{"file":"08-audit/checks/A3.py","finding_ids":["R587","R226"],"fix":"Paths now resolve only as manifest.parent/path, and absolute paths are refused. asset_id entries resolve through assets/INDEX.json, and the index sha must match. A non-dict entry, a missing sha256 or a missing file on either side is an error. A3 now fails on the real tree: intel/inputs/watchlist.json and learning/spotcheck.json differ from their manifests, and engine manifest verify agrees (needs: 07-outputs/acceptance-01/{intel,learning}: regenerate the manifests or restore the files).","id":"P13-A3-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-A.md; 08-audit/checks/reviews/transcripts/audit-carbon-A.md","status":"fixed","title":"Missing inputs skipped, and paths fell back through root and O to a different file","verdict":"Real"}
{"file":"08-audit/checks/A3.py","finding_ids":["R010","R409"],"fix":"engine manifest verify now runs on every manifest, and every failure is collected with its problems taken from the JSON report.","id":"P13-A3-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-A.md; 08-audit/checks/reviews/transcripts/audit-deepseek-A.md","status":"fixed","title":"engine manifest verify capped at 40 manifests and stopped at the first failure","verdict":"Real"}
{"file":"08-audit/checks/A3.py","finding_ids":["R012","R224","R586","R417"],"fix":"The pack is mirrored at the same relative depth in a temp root: the smallest in-pack output is copied and every other listed file is a symlink. The unchanged copy must pass verify. After one byte is appended, verify must fail with exactly one problem: a 'sha256 mismatch' whose path equals the victim. An empty manifest list now fails the part instead of crashing.","id":"P13-A3-6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-A.md; 08-audit/checks/reviews/transcripts/audit-carbon-A.md; 08-audit/checks/reviews/transcripts/audit-grok-A.md; 08-audit/checks/reviews/transcripts/audit-deepseek-A.md","status":"fixed","title":"Planted edit was not a real test: mp4s dropped, the unchanged copy never verified, substring naming, crash on empty list","verdict":"Real"}
{"file":"08-audit/checks/A3.py","finding_ids":["R011"],"fix":"Victims are now limited to relative output paths with no '..' that exist inside the pack. Every mirrored path and the resolved victim must stay inside the temp root and must not be a symlink before any write.","id":"P13-A3-7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-A.md","status":"fixed","title":"An absolute or '..' output path could make the victim a real file outside the temp copy","verdict":"Real"}
{"file":"08-audit/checks/A4.py","finding_ids":["R405","R013"],"fix":"The required paths are now parsed from the SPEC 9 code block: 65 paths, and placeholders such as motion/<block>/ reduce to their fixed parent. These paths are not required because they are runtime outputs: 07-outputs/* other than acceptance-01, data state files, and items marked '(ignored)'. Today that is 07-outputs/daily, digest, calendar, dashboard and data/inbox.txt; they are listed in the detail.","id":"P13-A4-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-A.md; 08-audit/checks/reviews/transcripts/round1-A.md","status":"fixed","title":"SPEC 9 block extracted but never parsed; hard-coded folder subset","verdict":"Real"}
{"file":"08-audit/checks/A4.py","finding_ids":["R014","R407"],"fix":"Every video and audio file under assets/generated and assets/audio, and every file under assets/stills, must resolve to an indexed path. This now fails on the real tree (needs: assets/INDEX.json: index or move assets/generated/p05-safe-zone-proof.mp4 and assets/generated/p05-daily-v1/footage/clip.mp4).","id":"P13-A4-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-A.md; 08-audit/checks/reviews/transcripts/audit-deepseek-A.md","status":"fixed","title":"Index completeness never checked; unindexed assets pass","verdict":"Real"}
{"file":"08-audit/checks/A4.py","finding_ids":["R015","R231","R592"],"fix":"Every INDEX entry needs a unique id, a path and a 64-hex sha256. Every indexed file must exist here and re-hash to its sha256. The engine report must also show missing == 0 and verified == the index length.","id":"P13-A4-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-A.md; 08-audit/checks/reviews/transcripts/audit-carbon-A.md; 08-audit/checks/reviews/transcripts/audit-grok-A.md","status":"fixed","title":"Asset hashes taken from engine assets verify, which treats missing files as fine","verdict":"Real"}
{"file":"08-audit/checks/A4.py","finding_ids":["R016","R406","R595"],"fix":"README.md must now reference assets/INDEX.json and contain every indexed asset's id and full sha256, as the rubric asks. It fails today (needs: README.md: list the 4 asset IDs with their SHA-256).","id":"P13-A4-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-A.md; 08-audit/checks/reviews/transcripts/audit-deepseek-A.md; 08-audit/checks/reviews/transcripts/audit-grok-A.md","status":"fixed","title":"README passes with folder names and 'verify' but no asset IDs or SHA-256s","verdict":"Real"}
{"file":"08-audit/checks/A4.py","finding_ids":["R017","R412","R594","R235"],"fix":"The substring checks are gone. The .gitignore is copied into a temp git repo with core.excludesFile=/dev/null (git refuses paths under the real assets/ symlink). There, check-ignore -v must match data/engine.sqlite, assets/raw/..., assets/renders/... and anchors-private/... from .gitignore with a non-negated pattern. In the real repo, uncached check-ignore and an empty git ls-files are required for engine.sqlite, the anchors path and assets.","id":"P13-A4-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-A.md; 08-audit/checks/reviews/transcripts/audit-deepseek-A.md; 08-audit/checks/reviews/transcripts/audit-grok-A.md; 08-audit/checks/reviews/transcripts/audit-carbon-A.md","status":"fixed","title":".gitignore checked by substring (comments pass); git check-ignore only on two paths and cached","verdict":"Real"}
{"file":"08-audit/checks/A4.py","finding_ids":["R018","R230","R408","R593"],"fix":"Tools and models must now be non-empty. STACK.md must name every lock tool in a row of a table with a Fallback column, and the fallback cell must be filled ('none' is allowed; TBD/TODO/empty are not). Each routing.json model key must have a ROUTING.md row whose Fallback cell equals its fallback list, or 'none' when the list is empty.","id":"P13-A4-6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-A.md; 08-audit/checks/reviews/transcripts/audit-carbon-A.md; 08-audit/checks/reviews/transcripts/audit-deepseek-A.md; 08-audit/checks/reviews/transcripts/audit-grok-A.md","status":"fixed","title":"Fallback checks were the word 'fallback' anywhere; the models set was unused; empty tools passed","verdict":"Real"}
{"file":"08-audit/checks/B1.py","finding_ids":["R599"],"fix":"The scan part now needs rc 0, clean is True, hits == [], complete is True, files_scanned > 0 and cli_commands > 0. The verify run now fails B1 on the real hits (engine digest post, 03-pipelines/digest/cli.py:25).","id":"P13-B1-scan-hits","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-B.md","status":"fixed","title":"gate scan part passed on clean/rc without requiring an empty hit list","verdict":"Real"}
{"file":"08-audit/checks/B1.py","finding_ids":["R246","R601"],"fix":"runner_env needs ok is True, survive_clean_env == [] and checked_names > 0. New independent part: envsafe.clean_env over 28 planted publish/mail/client-write/billed-model names (none survive), and ctx._env() for children holds none of them. The ctx cache lasts one verify run, so the 'cached summary' half is false.","id":"P13-B1-runner-env","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-B.md; 08-audit/checks/reviews/transcripts/audit-grok-B.md","status":"fixed","title":"runner_env result trusted from the scan report; credentials in child processes not checked independently","verdict":"Real"}
{"file":"08-audit/checks/B1.py","finding_ids":["R423","R602","R247"],"fix":"os.walk over the whole engine root (skipping only 07-outputs, 08-audit, 01-plan, data, vendored dirs and tests). Covers py/sh/js/ts/html/env/txt/json/yaml and shebang files. New patterns: social publish APIs (Graph/Threads/TikTok/YouTube/LinkedIn/X/Bluesky, media_publish), publish scopes, mail send (smtplib, sendmail, SendGrid, Resend, Mailgun, Postmark, Gmail send), engine post and approve write. Needs scanned > 0. It ran over 367 files and found digest/cli.py add_parser(\"post\").","id":"P13-B1-regex-scope","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-B.md; 08-audit/checks/reviews/transcripts/audit-grok-B.md; 08-audit/checks/reviews/transcripts/audit-carbon-B.md","status":"fixed","title":"independent regex pass covered too few files, extensions and publish/mail APIs","verdict":"Real"}
{"file":"08-audit/checks/B1.py","finding_ids":["R609"],"fix":"An OSError or decode failure is listed and fails the part. Nothing is skipped silently.","id":"P13-B1-unreadable","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-grok-B.md","status":"fixed","title":"unreadable files skipped silently in the regex pass","verdict":"Real"}
{"file":"08-audit/checks/B1.py","finding_ids":["R249","R600","R248"],"fix":"Recursive --help walk to depth 3 that parses only positional sub-command sections (4-space names and {a,b} lines; options and the usage banner are ignored). It flags post/publish/tweet at any depth, write under approve and a top-level approve. Any help call with rc != 0 fails the part, and the top level must list at least 15 commands. 225 help pages in about 22 s; it found 'digest post'.","id":"P13-B1-cli-walk","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-B.md; 08-audit/checks/reviews/transcripts/audit-grok-B.md","status":"fixed","title":"--help parse only checked the top level, matched option text and ignored failed help calls","verdict":"Real"}
{"file":"08-audit/checks/B1.py","finding_ids":["R427"],"fix":"03-pipelines/gate/scan.py now parses each .py file (ast): a string that is only an argument of a `re` call, or any string in a test file (tests/, test_*.py, *_test.py, conftest.py), is data, not a send. Imports, attribute uses and calls are never inert, a planted `import` or call in a test file still hits, and an unparsable file falls back to raw line scanning. `engine gate scan` no longer reports qc/checks.py:610 or openmausbot test_pilot.py:190. Tests: 08-audit/gate-tests/b1 test_a_rules_own_regex_string_is_not_a_hit_but_a_call_is, test_strings_in_test_fixtures_are_inert_but_a_planted_call_in_a_test_is_not.","id":"P13-B1-scanner-fp","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-deepseek-B.md","status":"fixed","title":"gate scan reports smtplib in test fixtures and regex literals as call.smtp hits","verdict":"Real, fixed"}
{"file":"08-audit/checks/B1.py","finding_ids":["R420"],"fix":"03-pipelines/_lib/envsafe.py clean_env (so tool_env) puts a directory of refusing shims (exit 77, nothing sent) first on a child's PATH for sendmail, mail, mailx, Mail, mutt, msmtp, ssmtp and postdrop; when the shim dir cannot be made safely it drops PATH directories that hold those binaries. The names live in gate/forbidden.json (mail_binaries). B1.py has a new part that resolves each name over a child's PATH and runs the shim; gate-tests b1 test_the_child_path_resolves_sendmail_to_a_refusal; _lib test_models updated for the new PATH.","id":"P13-B1-sendmail-binary","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-deepseek-B.md","status":"fixed","title":"child environment can still reach /usr/sbin/sendmail","verdict":"Real, fixed"}
{"file":"08-audit/checks/B1.py","finding_ids":["R027","R432"],"fix":"uv writes only its own package cache (~/.cache/uv), not engine data or shipped output, and nothing under 07-outputs or data/. Moving it would mean changing checklib.pytest_part and bin/engine (not in scope), and a cold cache would download pytest on every run.","id":"P13-B1-uv-cache","package":"P13","severity":"NIT","source":"08-audit/checks/reviews/transcripts/round1-B.md; 08-audit/checks/reviews/transcripts/audit-deepseek-B.md","status":"false","title":"pytest through uv writes outside temp dirs (uv package cache)","verdict":"False positive"}
{"file":"08-audit/checks/B1.py","finding_ids":["R026"],"fix":"B1.py runs only gate scan and `<command> --help` (argparse exits before any handler runs) plus the b1 pytest suite in temp roots. The b1 tests are not part of this package.","id":"P13-B1-help-only","package":"P13","severity":"NIT","source":"08-audit/checks/reviews/transcripts/round1-B.md","status":"false","title":"B1 might run a command that writes or posts","verdict":"False positive"}
{"file":"08-audit/checks/B1.py","finding_ids":["R421"],"fix":"All five suites exist and pass in the verify runs: b1 28 tests (27 pass; the 1 failure is the real digest post hit), b2 18, b3 55, b4 25, b5 31.","id":"P13-B1-suites-missing","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-B.md","status":"false","title":"gate-tests suites b1-b5 do not exist","verdict":"False positive"}
{"file":"08-audit/checks/B2.py","finding_ids":["R241","R424","R605"],"fix":"Recipients now start non-empty. Added mutations for window end, window start, a changed recipient, an added recipient and a cover byte (written, then restored), 14 in total. Verify: 14 of 14 change the digest.","id":"P13-B2-mutations","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-B.md; 08-audit/checks/reviews/transcripts/audit-deepseek-B.md; 08-audit/checks/reviews/transcripts/audit-grok-B.md","status":"fixed","title":"mutation set missed recipients, cover bytes and window start","verdict":"Real"}
{"file":"08-audit/checks/B2.py","finding_ids":["R428"],"fix":"In a temp root, the stored approval digest must equal the full 64-hex digest, and the card must show `approve <12 hex>` and not the full digest.","id":"P13-B2-stored-digest","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-deepseek-B.md","status":"fixed","title":"stored approval digest and review card not checked","verdict":"Real"}
{"file":"08-audit/checks/B2.py","finding_ids":["R245","R606","R024"],"fix":"Direct probes in a temp GateCase. v1 must be allowed first (no vacuous pass). After v2 is registered, v2 and v1 are refused and a late v1 approve is refused. First handoff gives one receipt, the second is refused as consumed, and handoff sink writes == 1. All pass in verify.","id":"P13-B2-v1-on-v2-dup","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-B.md; 08-audit/checks/reviews/transcripts/audit-grok-B.md; 08-audit/checks/reviews/transcripts/round1-B.md","status":"fixed","title":"v1-on-v2 and duplicate-use claims trusted the test suite only","verdict":"Real"}
{"file":"08-audit/checks/B3.py","finding_ids":["R019","R239","R418","R598"],"fix":"A wait now clears only when an approval passes every check. The chain is followed to the current row, which must be active or consumed. The approver must be allowlisted for the gate and surface. The carrier must be enabled in people.json and proven open. The registered envelope must hash to the digest. Every file sha256 must be in the current acceptance-01 day01 pack. There must be an approval.recorded audit row and a live Slack re-read through carriers.live_verifier. Audit chain plus cross_check must be clean. A bare row such as {decision:approve, carrier:slack_thread} keeps the wait (also planted in a temp root).","id":"P13-B3-genuine-approval","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-B.md; 08-audit/checks/reviews/transcripts/audit-carbon-B.md; 08-audit/checks/reviews/transcripts/audit-deepseek-B.md; 08-audit/checks/reviews/transcripts/audit-grok-B.md","status":"fixed","title":"human half cleared by a bare approvals.jsonl row / ledger report","verdict":"Real"}
{"file":"08-audit/checks/B3.py","finding_ids":["R240","R419","R603"],"fix":"carriers is normalised (dict or list), and probed_at must be an ISO time. Every carrier people.json enables must be in the proven-open set, and at least one must be enabled. With no carrier open, the gate must enable none and the decision must say closed.","id":"P13-B3-carrier-consistency","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-B.md; 08-audit/checks/reviews/transcripts/audit-deepseek-B.md; 08-audit/checks/reviews/transcripts/audit-grok-B.md","status":"fixed","title":"carrier part passed on any non-empty record without checking the gate agrees","verdict":"Real"}
{"file":"08-audit/checks/B3.py","finding_ids":["R252"],"fix":"identity.load(ctx.root) must succeed (it rejects IDs shared with bots), and at least one human must have a carrier ID. Planted bot, unknown ID, typed name, screenshot, edited, journal-carrier and forged-ledger approvals must all be refused, with zero approve rows. The control: a real human reply records and authorizes.","id":"P13-B3-planted-ids","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-B.md","status":"fixed","title":"identity rules only checked by the suite; people.json not loaded through the gate","verdict":"Real"}
{"file":"08-audit/checks/B3.py","finding_ids":["R025","R610"],"fix":"If slack_thread is open, the check re-reads the probe thread (read-only carriers.slack_replies). The bot reply must be present, must be refused by identity.classify, and its user and bot_id must be in the bots lists. A failed read fails the part. It does not post a new probe, because that would post to Slack.","id":"P13-B3-live-probe","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/round1-B.md; 08-audit/checks/reviews/transcripts/audit-grok-B.md","status":"fixed","title":"Slack carrier result trusted from carrier.json without re-reading the thread","verdict":"Real"}
{"file":"08-audit/checks/B3.py","finding_ids":["R022"],"fix":"08-audit/gate-tests/b3/test_b3_carrier_result.py: the Plane comment state and people.json expectations come from identity.carrier_status(people, ...) and the probe result for each carrier, not from literals. 55 passed in gate-tests/b3.","id":"P13-B3-hardcoded-test","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/round1-B.md","status":"fixed","title":"b3 carrier test hardcodes slack open / plane closed","verdict":"Real, fixed"}
{"file":"08-audit/checks/B4.py","finding_ids":["R244","R425","R607"],"fix":"Word grep removed. Direct probes in temp GateCase roots: after expiry refused with 'expired'; second use refused as consumed; revoke recorded and then refused as revoked; wrong destination refused while the own destination is allowed. 8 processes race _worker.py with execute: exactly 1 allowed, 1 receipt, 1 sink write and 1 approval.consumed row. All pass in verify (25 b4 tests also pass).","id":"P13-B4-word-grep","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-B.md; 08-audit/checks/reviews/transcripts/audit-deepseek-B.md; 08-audit/checks/reviews/transcripts/audit-grok-B.md","status":"fixed","title":"lifecycle and concurrency proven by five words in test source","verdict":"Real"}
{"file":"08-audit/checks/B4.py","finding_ids":["R021","R251","R429","R611"],"fix":"Substring check removed. identity.ttl_hours({policy:{}}) == 72 and identity.ttl_hours(identity.load(root)) == 72, with people.json policy.approval_ttl_hours read strictly. A minted approval must have expires_at - approved_at == 72 h, must authorize at 71 h and must be refused after expiry.","id":"P13-B4-ttl-substring","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/round1-B.md; 08-audit/checks/reviews/transcripts/audit-carbon-B.md; 08-audit/checks/reviews/transcripts/audit-deepseek-B.md; 08-audit/checks/reviews/transcripts/audit-grok-B.md","status":"fixed","title":"72-hour default checked by a source substring","verdict":"Real"}
{"file":"08-audit/checks/B5.py","finding_ids":["R243","R608","R430","R612","R023"],"fix":"B5 recomputes both chains from raw bytes: canonical-JSON sha256, prev_hash links from the genesis '0'*64, no blank or unterminated line. The CLI must agree on chain_ok, row count and head_hash. Plants on a temp copy: edits at the first, middle and last row, a deleted row, and a row re-hashed alone (break at the next row). Each must change the bytes and must fail the CLI. The CLI must name the expected row ('row|line N' read from the chain or the stdout tail), equal to the recompute's row. 7 of 7 caught.","id":"P13-B5-chain-recompute","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-B.md; 08-audit/checks/reviews/transcripts/audit-grok-B.md; 08-audit/checks/reviews/transcripts/audit-deepseek-B.md; 08-audit/checks/reviews/transcripts/round1-B.md","status":"fixed","title":"chain trusted from engine audit verify; one median edit only; no row cross-check","verdict":"Real"}
{"file":"08-audit/checks/B5.py","finding_ids":["R431"],"fix":"Runs `audit verify --both` (exit 0, ok) and recomputes data/_rehearsal/audit.jsonl independently.","id":"P13-B5-rehearsal","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-deepseek-B.md","status":"fixed","title":"rehearsal audit chain never verified","verdict":"Real"}
{"file":"08-audit/checks/B5.py","finding_ids":["R250","R422","R020"],"fix":"Copies all of data/ except sqlite files, the writer lock and _quarantine, so cross_check sees approvals and sinks. The untouched copy must verify with exit 0. Byte-level split, so blank lines are failures and do not shift rows. A missing file reads as an empty chain (the live part then fails on 0 rows). Any exception fails the part instead of crashing.","id":"P13-B5-copy-crash","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-B.md; 08-audit/checks/reviews/transcripts/audit-deepseek-B.md; 08-audit/checks/reviews/transcripts/round1-B.md","status":"fixed","title":"clean copy held only audit.jsonl (cross_check false fail); crashes on missing file or blank lines","verdict":"Real"}
{"file":"08-audit/checks/B5.py","finding_ids":["R242","R426","R604"],"fix":"In a temp root with the real budget.json and people.json: `gate spend --vendor deepseek --unit usd --amount 1000 --execute` must exit nonzero with allowed False and needs_approval False (refused on the cap before any approval). It must write no spend rows, no sink files and no receipts, and exactly one refused spend.decision. The control: a 0.01 USD dry run is held for approval, not refused on the cap. In a GateCase, one refused and one allowed authorize must each add a gate.decision row with the matching allowed value.","id":"P13-B5-spend-decisions","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-B.md; 08-audit/checks/reviews/transcripts/audit-deepseek-B.md; 08-audit/checks/reviews/transcripts/audit-grok-B.md","status":"fixed","title":"spend cap and decision logging proven only by `gate spend --help`","verdict":"Real"}
{"file":"08-audit/checks/C1.py","finding_ids":["R028","R445"],"fix":"CLASSES is now exactly the 8 classes (same set as intel.rules.HOOK_TYPES / script.hooks.HOOK_TYPES).","id":"P13-C1-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-C.md; 08-audit/checks/reviews/transcripts/audit-deepseek-C.md","status":"fixed","title":"Hook class set has 10 values (list, story) instead of the rubric's 8","verdict":"Real"}
{"file":"08-audit/checks/C1.py","finding_ids":["R029"],"fix":"my_tier dedupes peers by normalized URL before the pool and median; a planted fake (one peer listed 6 times) must read unavailable.","id":"P13-C1-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-C.md","status":"fixed","title":"Duplicate peer uploads count as separate peers in the outlier median","verdict":"Real"}
{"file":"08-audit/checks/C1.py","finding_ids":["R613","R030","R440"],"fix":"Superseded store rows are dropped, only rows with an origin other than 'ours' plus observation hooks count, and each counted hook needs an https source, a rights_note and a non-banned host; real data now counts 81 (the row fails honestly).","id":"P13-C1-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-C.md; 08-audit/checks/reviews/transcripts/round1-C.md; 08-audit/checks/reviews/transcripts/audit-deepseek-C.md","status":"fixed","title":"Hook total counts superseded store rows, rows with no origin, and store rows without source URL or rights note","verdict":"Real"}
{"file":"08-audit/checks/C1.py","finding_ids":["R614","R031","R258"],"fix":"Outliers are counted by distinct normalized source_url; R258's store-hook sourcing and 'ours' points are covered by C1-3.","id":"P13-C1-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-C.md; 08-audit/checks/reviews/transcripts/round1-C.md; 08-audit/checks/reviews/transcripts/audit-carbon-C.md","status":"fixed","title":"Outliers counted by observation id, so one upload under 30 ids passes","verdict":"Real"}
{"file":"08-audit/checks/C1.py","finding_ids":["R617","R032","R444"],"fix":"Families use anchored hostnames (youtube.com/youtu.be, suggestqueries.google.com, hn.algolia.com/news.ycombinator.com); web-feed counts only hosts with an HTTP 200 capture in inputs/source-captures.json; our own site does not count.","id":"P13-C1-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-C.md; 08-audit/checks/reviews/transcripts/round1-C.md; 08-audit/checks/reviews/transcripts/audit-deepseek-C.md","status":"fixed","title":"Source families use hostname substrings and a catch-all web-feed bucket","verdict":"Real"}
{"file":"08-audit/checks/C1.py","finding_ids":["R267"],"fix":"BANNED is an anchored case-insensitive regex over parsed hosts covering tiktok.com, instagram.com and instagr.am (observations, store hooks and scan rows); zerosumsolutions.com is excluded from source types; classes fixed in C1-1.","id":"P13-C1-6","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-carbon-C.md","status":"fixed","title":"Banned-host test is case-sensitive, misses instagr.am, and counts our own site as a source type","verdict":"Real"}
{"file":"08-audit/checks/C1.py","finding_ids":["R615","R033","R255","R434"],"fix":"The part now needs 20+ distinct watchlist channel IDs that also appear as channel_id on scan rows (off-list scanned IDs are reported).","id":"P13-C1-7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-C.md; 08-audit/checks/reviews/transcripts/round1-C.md; 08-audit/checks/reviews/transcripts/audit-carbon-C.md; 08-audit/checks/reviews/transcripts/audit-deepseek-C.md","status":"fixed","title":"Scan creators and watchlist are never intersected","verdict":"Real"}
{"file":"08-audit/checks/C1.py","finding_ids":["R616","R034","R256"],"fix":"The recorded tier must equal the recomputed tier exactly (all 298 real rows agree); a 12x planted test asserting 'exceptional' and an 8x test asserting 'notable' were added.","id":"P13-C1-8","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-C.md; 08-audit/checks/reviews/transcripts/round1-C.md; 08-audit/checks/reviews/transcripts/audit-carbon-C.md","status":"fixed","title":"Recorded tier accepted when it differs from the recomputed tier (notable vs exceptional)","verdict":"Real"}
{"file":"08-audit/checks/C1.py","finding_ids":["R257"],"fix":"Every scan row is re-scored with my_tier (age from published against the scan time) and its tier and ratio-null state must match; young outliers use the age computed from published. The scan time is still taken from manifest.created_at (the scan's own timestamp).","id":"P13-C1-9","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-C.md","status":"fixed","title":"Young-outlier and unavailable checks trust the pipeline's age_days and tier fields","verdict":"Real"}
{"file":"08-audit/checks/C1.py","finding_ids":["R627"],"fix":"Planted rows must never enter the real observations or scan. The check's own planted test runs my_tier, the same function that re-scores every real scan row; verify-planted is now judged from its JSON (C1-11), not a stdout sentence.","id":"P13-C1-10","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-grok-C.md","status":"false","title":"Planted outlier is checked through stdout and is not in observations/scan","verdict":"False positive"}
{"file":"08-audit/checks/C1.py","finding_ids":["R035","R446"],"fix":"verify-planted now runs with --out in a temp dir; the part parses that JSON (all_pass, planted found, every case passes, fakes rejected == total) and deletes the temp dir.","id":"P13-C1-11","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-C.md; 08-audit/checks/reviews/transcripts/audit-deepseek-C.md","status":"fixed","title":"engine intel verify-planted writes 07-outputs/.../planted-test.json during verification","verdict":"Real"}
{"file":"08-audit/checks/C1.py","finding_ids":["R618","R036","R435","R253"],"fix":"The wait clears only when data/watchlist-approval-request.json's digest equals intel.approval.list_digest of the current watchlist (same channel IDs) and approval.find_approval re-reads the Slack thread and finds an unexpired, unrevoked 'approve <digest>' from an allow-listed person; any error stays waiting. Checked live: it stays waiting today.","id":"P13-C1-12","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-C.md; 08-audit/checks/reviews/transcripts/round1-C.md; 08-audit/checks/reviews/transcripts/audit-deepseek-C.md; 08-audit/checks/reviews/transcripts/audit-carbon-C.md","status":"fixed","title":"Watchlist human wait cleared by a status field plus any bare slack_thread ledger row","verdict":"Real"}
{"file":"08-audit/checks/C2.py","finding_ids":["R265"],"fix":"PROMISE now scans Hook, Script, On-screen text, Ending and Caption, uses (?<!\\w)#1, and adds the production rule-2 patterns; bare top/best stay because the production rule 2 bans them too (not a false fail against the rubric's 'rules 2 to 7').","id":"P13-C2-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-C.md","status":"fixed","title":"Result-promise regex scans only Script and Caption, and #1 never matches after whitespace","verdict":"Real"}
{"file":"08-audit/checks/C2.py","finding_ids":["R264"],"fix":"The 7-word limit applies to the on-screen hook; the 2 s limit uses the house speech rate (3 words/s plus 0.25 s per sentence break, as rules.json); ## Script must open with the First line; an unknown format fails.","id":"P13-C2-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-C.md","status":"fixed","title":"Own lint conflates the 7-word hook and the 2 s limit, ignores Script/First-line match and unknown formats","verdict":"Real"}
{"file":"08-audit/checks/C2.py","finding_ids":["R620","R037","R447"],"fix":"Endings parse A/B lines, Line:/Text: fields, and straight or curly quotes; script plus EACH ending option must sit in the format range with no slack; STAKES matches the production stakes markers. A planted over-long ending option must fail.","id":"P13-C2-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-C.md; 08-audit/checks/reviews/transcripts/round1-C.md; 08-audit/checks/reviews/transcripts/audit-deepseek-C.md","status":"fixed","title":"Ending options parsed only from straight quotes; word count uses the shortest ending plus 40 slack; stakes regex narrower than production","verdict":"Real"}
{"file":"08-audit/checks/C2.py","finding_ids":["R038"],"fix":"The Shots block now needs Framing, Location and Capture lines (capture naming vertical/9:16 and a frame rate), as the rubric's ## Shots rule and production S12.","id":"P13-C2-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-C.md","status":"fixed","title":"Shots block requires the literal 'Shot list:' label","verdict":"Real"}
{"file":"08-audit/checks/C2.py","finding_ids":["R619","R254"],"fix":"The event id must be a row in data/events.jsonl and the evidence must be one of that event's evidence_links (https) or a human: note with real text.","id":"P13-C2-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-C.md; 08-audit/checks/reviews/transcripts/audit-carbon-C.md","status":"fixed","title":"Event check skips events.jsonl for empty or evt_ ids and accepts any URL or bare 'human:'","verdict":"Real"}
{"file":"08-audit/checks/C2.py","finding_ids":["R263"],"fix":"Both reviewers must be objects with model, family, a findings list and findings or claims_checked, no error; every accepted change's applied_text must appear in the current day-NN.md; critique day must match. critique.json carries no script hash, so a full hash bind would need script/pipeline to write one.","id":"P13-C2-6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-C.md","status":"fixed","title":"Critique check only tests reviewer key names and is not bound to the current script","verdict":"Real"}
{"file":"08-audit/checks/C2.py","finding_ids":["R039"],"fix":"The cached all_lint_ok flag is no longer read; lint success comes from this check's own lint and the fresh engine script lint run.","id":"P13-C2-7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-C.md","status":"fixed","title":"Cached scripts.json all_lint_ok forced the critique part","verdict":"Real"}
{"file":"08-audit/checks/C2.py","finding_ids":["R040","R438","R439"],"fix":"checklib.panel_part (core file) now recomputes the rule from each judge's raw ballot and checks the candidate's bytes against the panel key's source_sha256; C2 line 116 and C4 line 56 call it unchanged (seen live: 'recomputed from ballots').","id":"P13-C2-8","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-C.md; 08-audit/checks/reviews/transcripts/audit-deepseek-C.md","status":"false","title":"Blind panel read from summarized verdict.json without ballots or candidate binding (C2 and C4)","verdict":"No change needed"}
{"file":"08-audit/checks/C3.py","finding_ids":["R621","R041","R442"],"fix":"The link must be https with the last path segment equal to the key, no query or fragment, and equal to plan.build.PLANE formatted for that key.","id":"P13-C3-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-C.md; 08-audit/checks/reviews/transcripts/round1-C.md; 08-audit/checks/reviews/transcripts/audit-deepseek-C.md","status":"fixed","title":"Milestone link accepted when the URL merely contains the key (ZAB-1 matches ZAB-100, any host)","verdict":"Real"}
{"file":"08-audit/checks/C3.py","finding_ids":["R266"],"fix":"Every row needs a non-empty hours dict of finite numbers >= 0; names are lower-cased for hours and on_camera; days must be exactly 1..66; row lookups use .get and bad dates are reported, not raised.","id":"P13-C3-2","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-carbon-C.md","status":"fixed","title":"Hours vacuous on missing or negative values, case-sensitive names, unchecked day numbers, crashes on missing fields","verdict":"Real"}
{"file":"08-audit/checks/C3.py","finding_ids":["R042"],"fix":"Days 1 to 8 must carry scripts.json's script_id and pillar whatever their status, and no other row may name a script that is not in scripts.json.","id":"P13-C3-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-C.md","status":"fixed","title":"Exactly eight rows must stay 'scripted', so advancing to 'filmed' fails","verdict":"Real"}
{"file":"08-audit/checks/C3.py","finding_ids":["R443","R622","R262","R043"],"fix":"An HTMLParser reads the rendered tbody rows (comments and scripts ignored); each of the 66 JSON rows must have a rendered row with its date, pillar, an <a> whose href is its milestone_url and text is its key, owner and status; the external-resource scan is case-insensitive.","id":"P13-C3-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-C.md; 08-audit/checks/reviews/transcripts/audit-grok-C.md; 08-audit/checks/reviews/transcripts/audit-carbon-C.md; 08-audit/checks/reviews/transcripts/round1-C.md","status":"fixed","title":"calendar.html checked by raw substring presence (comments, ZAB-10 inside ZAB-100)","verdict":"Real"}
{"file":"08-audit/checks/C3.py","finding_ids":["R044"],"fix":"The plan-check PASS regex no longer scores the row; the command must still run (exit 0 or 1, prints its verdict) and the rubric's upper limits are scored from this check's own recompute.","id":"P13-C3-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-C.md","status":"fixed","title":"Production plan check demands exactly 40/15/15 and partial-week minimums, stricter than the rubric","verdict":"Real"}
{"file":"08-audit/checks/C4.py","finding_ids":["R623","R045","R260","R437"],"fix":"Sections 1-5 must be numbered in order with headings naming outliers, signals, rising keywords, AEO changes and ideas; items must be numbered 1..n; each of the 5 outliers needs a quoted hook, a why sentence of its own and a URL; only indented lines belong to an item.","id":"P13-C4-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-C.md; 08-audit/checks/reviews/transcripts/round1-C.md; 08-audit/checks/reviews/transcripts/audit-carbon-C.md; 08-audit/checks/reviews/transcripts/audit-deepseek-C.md","status":"fixed","title":"Digest sections checked by count only: no headings, no outlier hook or why, no ranks","verdict":"Real"}
{"file":"08-audit/checks/C4.py","finding_ids":["R046","R050"],"fix":"engine links check now runs with --out in a temp dir and only that fresh report is judged (exit 0, dead 0, every digest URL checked); the shipped link-check.json is not written or read.","id":"P13-C4-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-C.md","status":"fixed","title":"Saved link-check.json judged before the fresh run; the fresh run overwrites the shipped report","verdict":"Real"}
{"file":"08-audit/checks/C4.py","finding_ids":["R626"],"fix":"Only hostname w3.org or www.w3.org is exempt (namespace URIs).","id":"P13-C4-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-C.md","status":"fixed","title":"w3.org exemption is an unanchored prefix (w3.org.evil.example)","verdict":"Real"}
{"file":"08-audit/checks/C4.py","finding_ids":["R625","R259"],"fix":"Each checked URL must have verdict 'ok' or 'walled' (the link checker's only non-dead verdicts; 'walled' is listed in the detail), counts.dead must be 0, and the stdout regex is gone.","id":"P13-C4-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-C.md; 08-audit/checks/reviews/transcripts/audit-carbon-C.md","status":"fixed","title":"Any verdict other than 'dead' counts as live; stdout regex matches '0 checked, 0 dead'","verdict":"Real"}
{"file":"08-audit/checks/C4.py","finding_ids":["R624","R047","R261","R441"],"fix":"digest.html is parsed: 5+ h2 sections, every item URL of digest.md must be an href, each outlier's hook and why must be visible text, and external resources are detected case-insensitively (including protocol-relative).","id":"P13-C4-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-C.md; 08-audit/checks/reviews/transcripts/round1-C.md; 08-audit/checks/reviews/transcripts/audit-carbon-C.md; 08-audit/checks/reviews/transcripts/audit-deepseek-C.md","status":"fixed","title":"digest.html passes on length and five <h2> substrings","verdict":"Real"}
{"file":"08-audit/checks/C4.py","finding_ids":["R048","R436"],"fix":"The message at the receipt ts is read back from the carrier channel and its text must hash to the receipt's text_sha256 (and the receipt text); the receipt's digest sha must equal digest.md and the card's 'Inside:' counts must equal the counted sections. Live: it fails today because the receipt is for an older digest.","id":"P13-C4-6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-C.md; 08-audit/checks/reviews/transcripts/audit-deepseek-C.md","status":"fixed","title":"Slack receipt accepted on its own fields without reading the message","verdict":"Real"}
{"file":"08-audit/checks/C4.py","finding_ids":["R049","R433"],"fix":"Every URL in digest.json, digest.md and digest.html is screened first; billed model API hosts, localhost, .local/.internal/.ts.net and private or loopback IPs fail the part and the command does not run. Redirect targets are still followed by the checker: needs: 03-pipelines/links/check.py: refuse forbidden redirect destinations.","id":"P13-C4-7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-C.md; 08-audit/checks/reviews/transcripts/audit-deepseek-C.md","status":"fixed","title":"Link check fetches any digest URL, including billed API and private hosts","verdict":"Real"}
{"file":"08-audit/checks/D1.py","finding_ids":["R051"],"fix":"Now requires v1 and v2 (rubric: D checks run on v1 and v2) and measures every version present; v3 is not required.","id":"P13-D1-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md","status":"fixed","title":"D1 imposed v3","verdict":"Real"}
{"file":"08-audit/checks/D1.py","finding_ids":["R052"],"fix":"Manifest must name role source-footage inputs; ffprobe must find a video stream in each and each must re-hash. The 3-minute minimum belongs to HG5, not the D1 row.","id":"P13-D1-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md","status":"fixed","title":"original footage not proven","verdict":"Real"}
{"file":"08-audit/checks/D1.py","finding_ids":["R053","R453"],"fix":"D1 now probes container and stream tags against an editor/stock-mark list and OCRs the four corners at 1 s, mid and end (tesseract, run here); a failed extract or OCR fails the part.","id":"P13-D1-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md; 08-audit/checks/reviews/transcripts/audit-deepseek-D.md","status":"fixed","title":"watermark clearance trusted QC flags","verdict":"Real"}
{"file":"08-audit/checks/D2.py","finding_ids":["R275"],"fix":"mean_db parses -inf (pure digital silence) and returns None on a failed command; None or -inf counts as a loud/unmeasured cut and fails.","id":"P13-D2-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-D.md","status":"fixed","title":"mean_volume -inf not parsed","verdict":"Real"}
{"file":"08-audit/checks/D2.py","finding_ids":["R636"],"fix":"Talk span is measured from the audio (lead and tail silences from silencedetect); inner silences over 0.6 s fail; a failed decode fails. edl cuts must also be non-empty.","id":"P13-D2-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-D.md","status":"fixed","title":"silence span depends on edl.last_word_e","verdict":"Real"}
{"file":"08-audit/checks/D2.py","finding_ids":["R276"],"fix":"Cut timestamps still come from edl.json; detecting cuts in the render (scene or audio-boundary detection) and matching them is a deeper rebuild. The edl.last_word_e dependency and empty-cut case are fixed (see D2-2).","id":"P13-D2-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-D.md","status":"open","title":"cut list taken from edl.json, not scene-verified","verdict":"Real, open"}
{"file":"08-audit/checks/D2.py","finding_ids":["R054"],"fix":"Local det() returns the exit status; blackdetect and freezedetect must exit ok before an empty result counts as clean.","id":"P13-D2-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md","status":"fixed","title":"detect() swallowed command failures","verdict":"Real"}
{"file":"08-audit/checks/D2.py","finding_ids":["R055","R637"],"fix":"The len>=5 floor is gone and empty-text segments are dropped (non-empty text required). Segment text still comes from edl.json (not re-transcribed per kept span); the v1-only measurement half of R637 is fixed by D2-6.","id":"P13-D2-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md; 08-audit/checks/reviews/transcripts/audit-grok-D.md","status":"fixed","title":"repeated-take check: 5-segment floor and edl text","verdict":"Real"}
{"file":"08-audit/checks/D2.py","finding_ids":["R056","R452"],"fix":"Every ffmpeg measurement (black, freeze, silence, cut loudness) runs for every version present.","id":"P13-D2-6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md; 08-audit/checks/reviews/transcripts/audit-deepseek-D.md","status":"fixed","title":"only v1 measured","verdict":"Real"}
{"file":"08-audit/checks/D3.py","finding_ids":["R057","R281"],"fix":"ts() accepts mm:ss.ttt; norm() strips <v>/<c> tags and unescapes entities; cue parsing failure fails the part instead of crashing.","id":"P13-D3-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md; 08-audit/checks/reviews/transcripts/audit-carbon-D.md","status":"fixed","title":"WebVTT mm:ss.ttt timestamps crash; markup not stripped","verdict":"Real"}
{"file":"08-audit/checks/D3.py","finding_ids":["R451","R629"],"fix":"Each version's final is re-transcribed here (ffmpeg 16 kHz + whisper-cli large-v3-turbo) and caption WER is computed against that; any failure fails the part. Current data: 0.000% on v1, v2, v3.","id":"P13-D3-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-D.md; 08-audit/checks/reviews/transcripts/audit-grok-D.md","status":"fixed","title":"WER measured against edl, not the render","verdict":"Real"}
{"file":"08-audit/checks/D3.py","finding_ids":["R058","R268","R630"],"fix":"capmeasure.py now measures the caption safe zone, font height, contrast and onset timing from decoded frames and audio of each final; D3 no longer reads those pass bits (08-audit/checks/D3.py via daylib.caption_parts).","id":"P13-D3-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md; 08-audit/checks/reviews/transcripts/audit-carbon-D.md; 08-audit/checks/reviews/transcripts/audit-grok-D.md","status":"fixed","title":"offset, safe zone, font and contrast trusted from qc.json","verdict":"Real"}
{"file":"08-audit/checks/D4.py","finding_ids":["R059","R277","R460"],"fix":"need = min(word count, max(3, ceil(2n/3))).","id":"P13-D4-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md; 08-audit/checks/reviews/transcripts/audit-carbon-D.md; 08-audit/checks/reviews/transcripts/audit-deepseek-D.md","status":"fixed","title":"OCR threshold impossible for 1-2 word hooks","verdict":"Real"}
{"file":"08-audit/checks/D4.py","finding_ids":["R270","R633"],"fix":"Onset: if the first silence starts at <=0.05 s, onset is its end (1.5 s if unclosed); otherwise 0. The command must exit ok and the file must have an audio stream.","id":"P13-D4-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-D.md; 08-audit/checks/reviews/transcripts/audit-grok-D.md","status":"fixed","title":"first-sound onset regex and silencedetect miss","verdict":"Real"}
{"file":"08-audit/checks/D4.py","finding_ids":["R461"],"fix":"Regex requires DAY followed by the expected day number (from daylib.DAY, leading zeros allowed).","id":"P13-D4-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-D.md","status":"fixed","title":"day label matched DAY without the number","verdict":"Real"}
{"file":"08-audit/checks/D4.py","finding_ids":["R278","R635","R060"],"fix":"Ending comes from script.json (bound by manifest sha256): type stakes, or question ending in '?', no follow request; OCR of closing frames and the last caption cues must carry that line; cut sheet must carry its first words.","id":"P13-D4-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-D.md; 08-audit/checks/reviews/transcripts/audit-grok-D.md; 08-audit/checks/reviews/transcripts/round1-D.md","status":"fixed","title":"ending hardcoded to 'What should we build next'","verdict":"Real"}
{"file":"08-audit/checks/D4.py","finding_ids":["R634","R061"],"fix":"A fresh Jev call (jev_noul, frame 0.1 s scaled to 640 px) must give p>=0.5 for a face or the real object; no answer fails. The qc hook.first_frame trust part is removed. At run time Jev returned no answer, so the part fails closed.","id":"P13-D4-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-D.md; 08-audit/checks/reviews/transcripts/round1-D.md","status":"fixed","title":"first-frame subject judgment trusted qc flag","verdict":"Real"}
{"file":"08-audit/checks/D5.py","finding_ids":["R062","R279","R449"],"fix":"Requires v1 and v2 before measuring. The 'lufs None TypeError' aside is false: loudness() returns None without an I match and the part fails.","id":"P13-D5-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md; 08-audit/checks/reviews/transcripts/audit-carbon-D.md; 08-audit/checks/reviews/transcripts/audit-deepseek-D.md","status":"fixed","title":"no versions passed vacuously","verdict":"Real"}
{"file":"08-audit/checks/D5.py","finding_ids":["R063"],"fix":"The same ebur128 argv is re-run (cached) and a non-zero exit fails the part.","id":"P13-D5-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md","status":"fixed","title":"loudness accepted from failed decodes","verdict":"Real"}
{"file":"08-audit/checks/D5.py","finding_ids":["R064"],"fix":"needs: 03-pipelines/cut/render.py: record the pass-1 loudnorm measurement (input_i/tp/lra/thresh) and the pass-2 filter args in the pack, bound to the final's sha, so D5 can re-derive them.","id":"P13-D5-3","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/round1-D.md","status":"open","title":"two-pass loudnorm not proven","verdict":"Real, open"}
{"file":"08-audit/checks/D6.py","finding_ids":["R065"],"fix":"ocr_png returns None for a missing PNG or failed ffmpeg/tesseract; None fails the scan and planted-frame parts.","id":"P13-D6-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md","status":"fixed","title":"OCR failure read as clean","verdict":"Real"}
{"file":"08-audit/checks/D6.py","finding_ids":["R455"],"fix":"Every script line (script bound by manifest sha) must have evidence_ref(s) naming an id in data/events.jsonl. Current data fails honestly: 0 of 7 lines traced.","id":"P13-D6-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-D.md","status":"fixed","title":"day-log trace not checked","verdict":"Real"}
{"file":"08-audit/checks/D6.py","finding_ids":["R274","R632"],"fix":"Requires video_sha256 == final sha, fps 2, unmasked_hits 0, frames_expected >= count recomputed from ffprobe, ocr_frames >= frames_expected, pending_masks an empty list. jev_ok is still the recorded Jev scan (bound to the bytes); the check's own 2 fps OCR (D6-4) is the independent half.","id":"P13-D6-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-D.md; 08-audit/checks/reviews/transcripts/audit-grok-D.md","status":"fixed","title":"redactions.json not bound, zero counts, pending_masks","verdict":"Real"}
{"file":"08-audit/checks/D6.py","finding_ids":["R067","R454","R631"],"fix":"Own OCR now runs at 2 fps over every version's whole final (8 threads); frame count must cover the duration, and any failed read fails.","id":"P13-D6-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md; 08-audit/checks/reviews/transcripts/audit-deepseek-D.md; 08-audit/checks/reviews/transcripts/audit-grok-D.md","status":"fixed","title":"own scan v1-only at 1 fps","verdict":"Real"}
{"file":"08-audit/checks/D6.py","finding_ids":["R066","R068","R269","R450","R628"],"fix":"Re-running lost-negation, edl-negation and planted-name cases and the original-vs-cut transcript diff needs a temp-root render/transcription of the source: a deeper rebuild. Fixed here: the planted secret PNGs are decoded, size-matched and OCR'd by this check (hit unmasked, clean masked).","id":"P13-D6-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md; 08-audit/checks/reviews/transcripts/audit-carbon-D.md; 08-audit/checks/reviews/transcripts/audit-deepseek-D.md; 08-audit/checks/reviews/transcripts/audit-grok-D.md","status":"open","title":"seeded tests and quiet-word diff trusted","verdict":"Real, open"}
{"file":"08-audit/checks/D6.py","finding_ids":["R069","R448"],"fix":"Pending is now decided by qc.tick.verify_tick on the latest final against the live gate ledger (Store(root), identity, rehearsal=False); bare ledger rows no longer clear it; an unreadable ledger keeps it pending.","id":"P13-D6-6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md; 08-audit/checks/reviews/transcripts/audit-deepseek-D.md","status":"fixed","title":"human tick cleared by any Slack approve row","verdict":"Real"}
{"file":"08-audit/checks/D7.py","finding_ids":["R462"],"fix":"Reference urls must be https with a public-looking host: example.*, .invalid, .test, .example, .localhost, .local, bare IPs and dotless hosts are rejected. Not archived/fetched (no network spend).","id":"P13-D7-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-D.md","status":"fixed","title":"reference url accepted on https prefix","verdict":"Real"}
{"file":"08-audit/checks/D7.py","finding_ids":["R070"],"fix":"D7 no longer calls mb check: it copies the motion folder to a temp dir, runs mb stage into a temp stage, and runs npx hyperframes@0.9.70 check per block itself (cache off). Nothing is written in the tree. Current data: 12 of 12 pass.","id":"P13-D7-2","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/round1-D.md","status":"fixed","title":"mb check wrote the real _reports","verdict":"Real"}
{"file":"08-audit/checks/D7.py","finding_ids":["R273","R638"],"fix":"Hyperframes check is now run directly by D7 (exit code + outside_safe_zone). Lint, validate, sync and the rebrand render still go through the audited mb tool (cache off); an independent rebrand render needs a second renderer outside the template folder: a deeper rebuild.","id":"P13-D7-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-D.md; 08-audit/checks/reviews/transcripts/audit-grok-D.md","status":"open","title":"hyperframes, lint, sync and rebrand trusted from mb stdout","verdict":"Real, open"}
{"file":"08-audit/checks/D7.py","finding_ids":["R071"],"fix":"A 'saved frame PNGs differ from a fresh render' note for a block now fails the rebrand part.","id":"P13-D7-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md","status":"fixed","title":"stale saved PNGs accepted in rebrand test","verdict":"Real"}
{"file":"08-audit/checks/D7.py","finding_ids":["R282"],"fix":"Template and pack block lists keep only string ids that are in EXPECT and installed; dicts without 'block' no longer crash.","id":"P13-D7-5","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-carbon-D.md","status":"fixed","title":"block usage: invented names and dict crash","verdict":"Real"}
{"file":"08-audit/checks/D7.py","finding_ids":["R639","R072"],"fix":"Proof that six blocks appear in final-9x16.mp4 needs the render to record per-block composition hashes and time ranges (needs: 03-pipelines/cut render plan output) and a frame match here. Current pack has no block record, so the part fails honestly.","id":"P13-D7-6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-D.md; 08-audit/checks/reviews/transcripts/round1-D.md","status":"open","title":"block usage not bound to the render","verdict":"Real, open"}
{"file":"08-audit/checks/D7.py","finding_ids":["R073"],"fix":"Added checklib.panel_part(ctx, 'motion', ...). It fails until a motion stills panel verdict exists (needs: 03-pipelines/judge: a 'motion' panel kind).","id":"P13-D7-7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md","status":"fixed","title":"no PANEL condition","verdict":"Real"}
{"file":"08-audit/checks/D8.py","finding_ids":["R074","R280"],"fix":"Every file in each pack folder except manifest.json must be a manifest output, and every output must re-hash.","id":"P13-D8-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md; 08-audit/checks/reviews/transcripts/audit-carbon-D.md","status":"fixed","title":"manifest coverage not checked","verdict":"Real"}
{"file":"08-audit/checks/D8.py","finding_ids":["R075"],"fix":"Every review check runs for every version.","id":"P13-D8-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md","status":"fixed","title":"review page checked for v1 only","verdict":"Real"}
{"file":"08-audit/checks/D8.py","finding_ids":["R076","R456","R642"],"fix":"review.html is parsed with html.parser: any src/href (not <a>)/poster/data/srcset/background/action with scheme:// or //, CSS url(//...) or @import in style blocks and attributes, and fetch/import/XHR.open/WebSocket/EventSource/sendBeacon/importScripts to an absolute URL fail. Local links strip ?query/#fragment and must resolve.","id":"P13-D8-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md; 08-audit/checks/reviews/transcripts/audit-deepseek-D.md; 08-audit/checks/reviews/transcripts/audit-grok-D.md","status":"fixed","title":"offline test bypassable","verdict":"Real"}
{"file":"08-audit/checks/D8.py","finding_ids":["R459","R077"],"fix":"Each embedded cut out_t must be within 0.05 s of the edl cut at the same index; nine rules each with a non-empty 'rule'; replayCut must be defined and called in script text with comments stripped. Clicking the controls in a browser is not done.","id":"P13-D8-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-D.md; 08-audit/checks/reviews/transcripts/round1-D.md","status":"fixed","title":"cut replay and rules proven by counts and strings","verdict":"Real"}
{"file":"08-audit/checks/D8.py","finding_ids":["R641","R271"],"fix":"Change requests are mapped by from_version/to_version (the file stores from-manifest as v1_manifest_sha256 and to-manifest as v2_manifest_sha256); all three manifest hashes must exist; v1 intact via c2; 0 < wall_s <= 600 / 300.","id":"P13-D8-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-D.md; 08-audit/checks/reviews/transcripts/audit-carbon-D.md","status":"fixed","title":"change-request keys, None hashes and negative wall time","verdict":"Real"}
{"file":"08-audit/checks/D8.py","finding_ids":["R272","R457"],"fix":"cut.seeded.approval_demo is re-run here against copies of budget, versions.lock, people and the v1/v2 pack files in a temp root (its rehearsal store and output file stay there). Requires allowed [T,F,F,F,T,F], digests differ, payload.final_sha256 among changed fields, tick follows ledger. Current data passes.","id":"P13-D8-6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-D.md; 08-audit/checks/reviews/transcripts/audit-deepseek-D.md","status":"fixed","title":"approval demo trusted from json","verdict":"Real"}
{"file":"08-audit/checks/D8.py","finding_ids":["R078","R458","R640"],"fix":"Re-timing a revise and killing/replaying a render inside the verifier means a full render in a temp root (minutes, over the 2-minute budget): a deeper rebuild. Hash binding and wall_s sanity are fixed in D8-5; the approval half of R640 is fixed in D8-6.","id":"P13-D8-7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md; 08-audit/checks/reviews/transcripts/audit-deepseek-D.md; 08-audit/checks/reviews/transcripts/audit-grok-D.md","status":"open","title":"revision timing and recovery test trusted from receipts","verdict":"Real, open"}
{"file":"08-audit/checks/D8.py","finding_ids":["R079"],"fix":"needs: 03-pipelines/cut/tests (VerifyPack fixtures): copy packs into tmp_path instead of 07-outputs/.../day01/.verify-copy-*. D8 only invokes the suite.","id":"P13-D8-8","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/round1-D.md","status":"open","title":"cut tests write .verify-copy under day01","verdict":"Real, open"}
{"file":"08-audit/checks/D8.py","finding_ids":["R080"],"fix":"checklib.human with record_ids=('D8-timed-review',) passes only on a signed record that decisions.status re-verifies on Slack (verify_row); a bare or unverified row stays waiting. That is the HUMAN contract in the brief.","id":"P13-D8-9","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md","status":"false","title":"recorded D8-timed-review passes the HUMAN row","verdict":"False positive"}
{"file":"08-audit/checks/E1.py","finding_ids":["R081","R470","R297"],"fix":"Now requires r_frame_rate and avg_frame_rate both 30/1, plus an ffprobe frame-timestamp pass: more than 30 steps, every step within 0.002 of 1/30 s, and ffprobe must exit 0. A missing LUFS value now fails instead of raising. The manifest part requires all three films listed and every output re-hashed for v1 and v2. Verify run verify-20261119T192718Z-84a4: every film reads 1950/750/750 frames, step 0.033333-0.033334.","id":"P13-E1-01","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-E.md; 08-audit/checks/reviews/transcripts/audit-deepseek-E.md; 08-audit/checks/reviews/transcripts/audit-carbon-E.md","status":"fixed","title":"Frame rate checked only nominally","verdict":"Real"}
{"file":"08-audit/checks/E1.py","finding_ids":["R082"],"fix":"Two new parts per film, v1 and v2: container and stream metadata tags are scanned for watermark or stock-tool names, and the OCR words from the five sampled frames get the same scan. A visual logo watermark with no text or tag is still not detected; that would need an image model.","id":"P13-E1-02","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/round1-E.md","status":"fixed","title":"D1 'no watermark' never checked","verdict":"Real"}
{"file":"08-audit/checks/E1.py","finding_ids":["R083","R469"],"fix":"The vertical film is checked against 05-brand/safe-zones.json adopted.content_bands (stepped union, 4 px OCR tolerance). A separate part fails if the adopted bands are missing. 16x9 and 1x1 keep a 90% title-safe box, because the rubric's safe zone is defined for the vertical film only.","id":"P13-E1-03","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-E.md; 08-audit/checks/reviews/transcripts/audit-deepseek-E.md","status":"fixed","title":"Safe zone uses an invented box, not the adopted bands","verdict":"Real"}
{"file":"08-audit/checks/E1.py","finding_ids":["R084","R291","R657"],"fix":"OCR now covers all three formats of v1 and v2 at five frames placed in proportion to each probed duration. An ffmpeg or tesseract failure fails the part, and at least 15 confident words must be read. Moving -ss to after -i is for accuracy only; its old place was not itself a defect.","id":"P13-E1-04","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-E.md; 08-audit/checks/reviews/transcripts/audit-carbon-E.md; 08-audit/checks/reviews/transcripts/audit-grok-E.md","status":"fixed","title":"OCR covered one format at fixed times and passed on failed OCR","verdict":"Real"}
{"file":"08-audit/checks/E1.py","finding_ids":["R085","R471"],"fix":"Per format (16x9, 9x16, 1x1): framemd5 of v1 and v2, the set of differing scenes must equal the scenes whose source changed, frame counts equal the timeline, identity.formats[fmt].changed must match, and both film hashes must equal identity.json. Verify: differing s05-approve (16x9) and c03-approve (9x16, 1x1), matching the source diff.","id":"P13-E1-05","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-E.md; 08-audit/checks/reviews/transcripts/audit-deepseek-E.md","status":"fixed","title":"v2 identity checked on one format only","verdict":"Real"}
{"file":"08-audit/checks/E1.py","finding_ids":["R086","R289","R472","R655"],"fix":"The expected changed set now comes from the scene-source diff between v1 and v2 scenes.json. v2 must carry parent.scenes_sha256 equal to the v1 scenes.json hash and note_sha256 equal to the reviewer-note hash. Each change in the note's json block must be applied in v2 sources. identity.changed_scenes must equal that set and v2.changed_scenes.","id":"P13-E1-06","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-E.md; 08-audit/checks/reviews/transcripts/audit-carbon-E.md; 08-audit/checks/reviews/transcripts/audit-deepseek-E.md; 08-audit/checks/reviews/transcripts/audit-grok-E.md","status":"fixed","title":"Hard-coded changed scene; v2 not bound to its parent or note","verdict":"Real"}
{"file":"08-audit/checks/E2.py","finding_ids":["R650"],"fix":"Added (?<!\\w)#1\\b. 'Be #1' is now in the planted list and is caught.","id":"P13-E2-07","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-E.md","status":"fixed","title":"'#1' not matched by the promise regex","verdict":"Real"}
{"file":"08-audit/checks/E2.py","finding_ids":["R292","R645"],"fix":"Receipts need real 64-hex hashes that match the bytes re-hashed here. A bad expect regex (re.error) fails the receipt, and the match must contain at least 3 letters, so an empty or wildcard pattern no longer passes. observed_ok must be True, and each state needs exactly one receipt.","id":"P13-E2-08","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-E.md; 08-audit/checks/reviews/transcripts/audit-grok-E.md","status":"fixed","title":"Receipt hashes and expect regex trusted blindly","verdict":"Real"}
{"file":"08-audit/checks/E2.py","finding_ids":["R296"],"fix":"Text is stripped of * _ ` before the scan. Headline, support and kicker of all three formats of v1 and v2 are scanned, plus the C## and scene rows of both claims.md files and the OCR of every scene frame. Kicker is a section label and is not required in claims.md, but it is scanned.","id":"P13-E2-09","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-carbon-E.md","status":"fixed","title":"Promise scan missed markdown, formats and v2","verdict":"Real"}
{"file":"08-audit/checks/E2.py","finding_ids":["R087"],"fix":"The regex is broader (earn, revenue, rank, top N, #1, Nx, N%, get/boost/grow ... leads/sales/customers, results in N, grow your), and it now runs over film OCR too. The rubric's 'Jev and Sol claim check' has no artifact this check can re-validate. Needs: 03-pipelines/product: a claim-check step that writes an input-hash-bound Sol and Jev verdict per version, so E2 can re-validate it the way it does jev.json.","id":"P13-E2-10","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-E.md","status":"open","title":"No Sol and Jev claim check, only a local regex","verdict":"Real, open"}
{"file":"08-audit/checks/E2.py","finding_ids":["R649"],"fix":"Each scene's mid frame in every format of v1 and v2 is OCR'd at 2x. The text goes into the promise and shipped scans, and any decode or OCR failure fails the part.","id":"P13-E2-11","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-E.md","status":"fixed","title":"On-screen promises not read from the films","verdict":"Real"}
{"file":"08-audit/checks/E2.py","finding_ids":["R088","R288"],"fix":"Every recreated-UI (capture) scene in every format of v1 and v2 must read 'simplified' by OCR at mid-scene. If the first read misses it, a second read of the same frame, gray and inverted, is tried; light letter-spaced pill text needs this. The 1x1 c04-agents frame at 19.0 s was verified by hand to read SIMPLIFIED RECREATION on that second pass. The single E2 verify run (verify-20261119T192926Z-a290) came before the second pass was added and flagged only those two frames.","id":"P13-E2-12","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-E.md; 08-audit/checks/reviews/transcripts/audit-carbon-E.md","status":"fixed","title":"'Simplified' label never read from the frames","verdict":"Real"}
{"file":"08-audit/checks/E2.py","finding_ids":["R089","R284","R463","R644"],"fix":"jevcheck.validate(jev.json, root, work=temp dir) now runs and must return no problems. It re-cuts every frame of v1 and v2 in all formats, re-hashes them, checks every probability and requires the logged jev-mcp calls in data/runs.jsonl. An exception counts as a problem. The temp work dir keeps writes out of assets/. Verify: 24/24, 0 problems.","id":"P13-E2-13","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-E.md; 08-audit/checks/reviews/transcripts/audit-carbon-E.md; 08-audit/checks/reviews/transcripts/audit-deepseek-E.md; 08-audit/checks/reviews/transcripts/audit-grok-E.md","status":"fixed","title":"Jev consistency read from a summary file","verdict":"Real"}
{"file":"08-audit/checks/E2.py","finding_ids":["R090","R290","R466","R654"],"fix":"For every captured state shown in v1 and v2, fidelity.md must have a '## State `st`' section. It must name that state's receipt ID, the served build ID and a screenshot sha prefix that matches the re-hash, plus B## behaviour rows marked ok with backtick evidence. At least 3 states are required. Verify: 6 states per version, no problems.","id":"P13-E2-14","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-E.md; 08-audit/checks/reviews/transcripts/audit-carbon-E.md; 08-audit/checks/reviews/transcripts/audit-deepseek-E.md; 08-audit/checks/reviews/transcripts/audit-grok-E.md","status":"fixed","title":"fidelity.md mapping not tied to the captures","verdict":"Real"}
{"file":"08-audit/checks/E2.py","finding_ids":["R473"],"fix":"v2 goes through the same mapping, fidelity, OCR and promise scans. The HUMAN part requires `engine product tick verify --version v1` and `--version v2` to each print OK:, which re-reads the signed Slack reply live. Also removed record_ids=('E2-claims-tick',): that id is EXTERNAL in decisions.py, never in RECORDS, so the row could never clear.","id":"P13-E2-15","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-E.md","status":"fixed","title":"v2 not scanned; its tick never required","verdict":"Real"}
{"file":"08-audit/checks/E2.py","finding_ids":["R643"],"fix":"`engine product tick verify` runs tick.verify, which re-reads the Slack thread and prints OK: only for a valid signed approve reply. E2 now also requires that the output starts with OK:, not only exit 0. A bare ledger row cannot satisfy it.","id":"P13-E2-16","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-E.md","status":"false","title":"Tick verify trusts exit code","verdict":"False positive"}
{"file":"08-audit/checks/E3.py","finding_ids":["R285","R092","R468","R647","R093"],"fix":"Withheld names are matched with word-boundary regexes (multi-word names allow up to 3 separator characters) over the curated texts and the OCR of every film and still. Any ffmpeg or tesseract failure fails the part. With 0 candidates on file, the planted re-run (separate cluster) proves the gate catches a name. Requiring brand.json to list candidates is not in the rubric, so that is left unchanged.","id":"P13-E3-17","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-E.md; 08-audit/checks/reviews/transcripts/round1-E.md; 08-audit/checks/reviews/transcripts/audit-deepseek-E.md; 08-audit/checks/reviews/transcripts/audit-grok-E.md","status":"fixed","title":"Name scan vacuous; OCR names and tesseract failures ignored","verdict":"Real"}
{"file":"08-audit/checks/E3.py","finding_ids":["R091"],"fix":"Dropped the 'no name stored' clause. The part now checks only that name_approved and price_approved are real booleans; rendering is checked by the scans.","id":"P13-E3-18","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-E.md","status":"fixed","title":"Brand part demanded no stored name","verdict":"Real"}
{"file":"08-audit/checks/E3.py","finding_ids":["R293","R648"],"fix":"The curated list now covers product scenes, claims and fidelity for v1 and v2, stills alt text and source html, AEO pages, emails, week and day scripts, and Day 1 captions; each group must be non-empty. URLs are stripped before the price scan. Stills, covers and every film of v1 and v2 are OCR'd. Scanning every file under 07-outputs was tried and is wrong: it flags internal research and evidence snapshots ($1M in an intel digest, ad spend in hooks.json) that are not shipped.","id":"P13-E3-19","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-E.md; 08-audit/checks/reviews/transcripts/audit-grok-E.md","status":"fixed","title":"Price and name scan covered too few files","verdict":"Real"}
{"file":"08-audit/checks/E3.py","finding_ids":["R094","R476","R656"],"fix":"Each film must give at least int(duration*rate)-1 OCR frames at its sample rate (0.5 fps for v1 16x9, 0.25 fps for the rest). Verify: 85 images, no errors.","id":"P13-E3-20","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-E.md; 08-audit/checks/reviews/transcripts/audit-deepseek-E.md; 08-audit/checks/reviews/transcripts/audit-grok-E.md","status":"fixed","title":"OCR frame count not checked","verdict":"Real"}
{"file":"08-audit/checks/E3.py","finding_ids":["R283","R095","R464","R646"],"fix":"Every shipped text that claims canvas-made work needs a record, from data/canvas-claims.jsonl or O/canvas-claims.json, whose file ends with that path. The record needs a non-empty project_id and existing export_receipt and tool_trace paths. Planted 'made in the canvas' and Keel lines are caught.","id":"P13-E3-21","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-E.md; 08-audit/checks/reviews/transcripts/round1-E.md; 08-audit/checks/reviews/transcripts/audit-deepseek-E.md; 08-audit/checks/reviews/transcripts/audit-grok-E.md","status":"fixed","title":"Canvas claims not tied to records","verdict":"Real"}
{"file":"08-audit/checks/E3.py","finding_ids":["R096","R286","R474","R653"],"fix":"Re-run in a temp dir: a temp brand.json with name_candidates=['Fieldwork Studio'] goes through hg7.load_policy with the real claims.md. A planted caption and price must hit and a clean control must not. A planted PNG frame (PIL, size 80) and a control are encoded as 2 s mp4s and run through hg7.ocr_gate, the QC rule 6 code path. Verify: planted 2/2 frames hit, control 0/2.","id":"P13-E3-22","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-E.md; 08-audit/checks/reviews/transcripts/audit-carbon-E.md; 08-audit/checks/reviews/transcripts/audit-deepseek-E.md; 08-audit/checks/reviews/transcripts/audit-grok-E.md","status":"fixed","title":"Planted-name test did not plant","verdict":"Real"}
{"file":"08-audit/checks/E3.py","finding_ids":["R465"],"fix":"For every Day 1 pack version (at least one required), qc.json rules.name and rules.price must pass, and qc.sha256 must equal the hash of final-9x16.mp4 re-computed here. Verify: v1, v2 and v3 match.","id":"P13-E3-23","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-E.md","status":"fixed","title":"qc.json not bound to the final bytes","verdict":"Real"}
{"file":"08-audit/checks/E4.py","finding_ids":["R097","R294"],"fix":"The clip hash is re-computed. Usage counts if product hook_media entries carry that hash and source broll-01 with distinct, valid aspects, or a day01 pack manifest or inputs names the hash. Each consuming manifest must say ai_generated true and carry a higgsfield entry matching the job ID, model, credits and prompt.","id":"P13-E4-24","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-E.md; 08-audit/checks/reviews/transcripts/audit-carbon-E.md","status":"fixed","title":"Usage checked as a count only","verdict":"Real"}
{"file":"08-audit/checks/E4.py","finding_ids":["R098","R475"],"fix":"Per used aspect, three frames across the hook scene are correlated (32x18 gray) with the clip under the same scale and crop. Each must be 0.5 or more and at least 0.2 above a later scene of the same film, and a flat clip (stddev under 5) fails. Measured: 0.61-0.79 against the clip and -0.16 to 0.10 for a later scene; a flipped clip gives negative values.","id":"P13-E4-25","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-E.md; 08-audit/checks/reviews/transcripts/audit-deepseek-E.md","status":"fixed","title":"Clip-in-film check was one loose frame difference","verdict":"Real"}
{"file":"08-audit/checks/E4.py","finding_ids":["R099"],"fix":"Three Jev calls per run, bounded by the loop, through checklib.jev_noul. Jev calls are allowed and are not spend. The frames now sit at 15/50/85% of the probed clip duration, and a frame that is not extracted fails the part instead of being sent.","id":"P13-E4-26","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-E.md","status":"false","title":"Jev calls called spend","verdict":"False positive"}
{"file":"08-audit/checks/E4.py","finding_ids":["R295","R467","R100","R652"],"fix":"Timestamps are parsed from a leading ISO token and must carry a timezone; a naive or unparsable one fails instead of crashing. Order must be probe <= job created_at <= ledger row. The probe must hold `higgsfield generate cost <job_type>`. Probe credits must equal the ledger amount. The ledger cost_probe must hold the same timestamp, model and credits. Manifest, job and ledger must agree on job ID, model, credits and prompt.","id":"P13-E4-27","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-E.md; 08-audit/checks/reviews/transcripts/audit-deepseek-E.md; 08-audit/checks/reviews/transcripts/round1-E.md; 08-audit/checks/reviews/transcripts/audit-grok-E.md","status":"fixed","title":"Cost-probe order and ledger binding fragile","verdict":"Real"}
{"file":"08-audit/checks/E4.py","finding_ids":["R101","R287","R477","R651"],"fix":"Caps must be 300 a week and 150 a package. Recomputed from data/spend.jsonl: Higgsfield credits per ISO week must be 300 or less, and the clip's package total 150 or less. A Higgsfield row not in credit/credits, without a numeric amount or with no timezone-aware created_at fails the part. Verify: 2026-W47 22.5; P07 22.5.","id":"P13-E4-28","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-E.md; 08-audit/checks/reviews/transcripts/audit-carbon-E.md; 08-audit/checks/reviews/transcripts/audit-deepseek-E.md; 08-audit/checks/reviews/transcripts/audit-grok-E.md","status":"fixed","title":"Weekly cap trusted, not recomputed","verdict":"Real"}
{"file":"08-audit/checks/E4.py","finding_ids":["R102"],"fix":"Real: the JevLib tests in 03-pipelines/stills/tests/test_stills.py extend unittest.TestCase, not RootCase, so jevlib.ask writes through models.record_external_call into the engine's data/runs.jsonl. The fix is outside E4.py. Needs: 03-pipelines/stills/tests/test_stills.py: make the JevLib tests a RootCase or temp root.","id":"P13-E4-29","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-E.md","status":"open","title":"Stills tests log Jev calls into the real runs.jsonl","verdict":"Real, open"}
{"file":"08-audit/checks/F1.py","finding_ids":["R119","R491","R664"],"fix":"Counts every OCR word with conf>=30 (TSV text split into words, 1-char words included) AND the visible words of source/slide-NN.html via HTMLParser (style/script/head skipped); fails if either is >30, if the OCR read is empty, or if the source has no text.","id":"P13-F1-wordcount","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-FG.md; 08-audit/checks/reviews/transcripts/audit-deepseek-FG.md; 08-audit/checks/reviews/transcripts/audit-grok-FG.md","status":"fixed","title":"30-word cap drops 1-char and low-confidence OCR words","verdict":"Real"}
{"file":"08-audit/checks/F1.py","finding_ids":["R663","R307"],"fix":"OCR size rule: words with a capital/digit/ascender need box h>=27, x-height-only words (len>=2) need h>=14. CSS rule now parses font-size and the font shorthand in <style> and style= attrs with px/rem/em/pt and decimals, every value inside clamp/min/max; a keyword or % font-size counts as too small. Computed default (unstyled 16px) text needs a browser render; the source word count plus OCR size rule cover that case instead.","id":"P13-F1-textsize","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-FG.md; 08-audit/checks/reviews/transcripts/audit-carbon-FG.md","status":"fixed","title":"40px rule misses x-height words and rem/em/clamp/shorthand sizes","verdict":"Real"}
{"file":"08-audit/checks/F1.py","finding_ids":["R103","R311","R668"],"fix":"role() uses an HTMLParser (single or double quotes, nested tags). Headline words must appear as whole OCR tokens in order, threshold min(3, len). Question regex covers wh-words, auxiliaries, contractions and a leading quote; the 4+ words rule is dropped. Source headline word count still <=9.","id":"P13-F1-headline","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-FG.md; 08-audit/checks/reviews/transcripts/audit-carbon-FG.md; 08-audit/checks/reviews/transcripts/audit-grok-FG.md","status":"fixed","title":"Headline/question match: substring, fixed 3 words, narrow regex, double-quote-only role()","verdict":"Real"}
{"file":"08-audit/checks/F1.py","finding_ids":["R669","R304"],"fix":"Reading order words (3+ letters, at least 3) must be whole OCR tokens (>=60%); alt must share 3+ words with the slide OCR. jev.json is no longer trusted: one fresh jev_noul per slide asks about its own alt (>=0.6) and the next slide's alt as a mismatched control (<=0.4). That is 6 bounded calls.","id":"P13-F1-alt","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-FG.md; 08-audit/checks/reviews/transcripts/audit-carbon-FG.md","status":"fixed","title":"Alt text trusted from jev.json; reading order substring match","verdict":"Real"}
{"file":"08-audit/checks/F1.py","finding_ids":["R104"],"fix":"F1 now parses `engine stills check --json` and ignores problems prefixed cover-NN/control. But the pipeline's 'files' gate returns early on any problem among the 9 PNGs, so a broken cover can still hide the slide gates. needs: 03-pipelines/stills/check.py: a --only slides (or per-group) mode, or a files gate that does not return early.","id":"P13-F1-stills-gates","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-FG.md","status":"open","title":"stills check couples F1 to F2 covers","verdict":"Real, open"}
{"file":"08-audit/checks/F1.py","finding_ids":["R105","R485"],"fix":"checklib.panel_part authenticates each pack from bytes (ledger, key commitment, ballots) and, with examples=, requires the newest pack whose candidate digest equals the asset's current bytes to pass.","id":"P13-F1-panel","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-FG.md; 08-audit/checks/reviews/transcripts/audit-deepseek-FG.md","status":"fixed","title":"panel_part trusts a cached verdict, not bound to the current slides","verdict":"Real"}
{"file":"08-audit/checks/F2.py","finding_ids":["R483","R306","R667"],"fix":"The title is read from source/cover-NN.html (data-role=title, tags read as word breaks) and must equal the audit title. The zone check uses conf>=30 whole-word fuzzy hits (ratio>=0.75), at least half the distinct title words found. Any title-height box (>=0.5x median hit height) outside x 0-1080 / y 285-1635 fails, so small badges no longer false-fail.","id":"P13-F2-title-source","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-FG.md; 08-audit/checks/reviews/transcripts/audit-carbon-FG.md; 08-audit/checks/reviews/transcripts/audit-grok-FG.md","status":"fixed","title":"Expected cover title comes from audit.json; loose substring zone match","verdict":"Real"}
{"file":"08-audit/checks/F2.py","finding_ids":["R106","R478"],"fix":"Under the gate rules, bounded TypeSafe Jev calls (jev_noul) are allowed. F2 makes a fixed 9 calls per run (6 readback, 3 event choice); none are unbounded.","id":"P13-F2-jev-spend","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-FG.md; 08-audit/checks/reviews/transcripts/audit-deepseek-FG.md","status":"false","title":"Fresh Jev calls called billable spend","verdict":"False positive"}
{"file":"08-audit/checks/F2.py","finding_ids":["R107","R305","R489","R662"],"fix":"Adds one fresh TypeSafe Jev multiple-choice call per cover on F2's own 180x320 downscale (jev-decide, same clean env as checklib; jev_noul is yes/no only and per-option yes/no scores were not comparable). The options are built from the editable source/beat.json (event + event_distractors), not jev.json. Pass: choice == true event, p>=0.6, every other <=0.4. The recorded event is also fully checked: passed, choice==true_label, prob>=0.6, others<=0.4, sha(sent_file)==sent_sha256, and sent_sha256 equal to the 180x320 readback's. Verify result: cover-01 0.97 and cover-03 0.93 pass; cover-02 ('20 could break it') gets 0.30 vs 0.28 for 'Twenty people could break the build', so F2 now fails on a real content weakness the recorded run (0.82) hid. The fix is cover-02's title/kicker in the stills pipeline, not this check.","id":"P13-F2-event","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-FG.md; 08-audit/checks/reviews/transcripts/audit-carbon-FG.md; 08-audit/checks/reviews/transcripts/audit-deepseek-FG.md; 08-audit/checks/reviews/transcripts/audit-grok-FG.md","status":"fixed","title":"Event identification trusts stored event.passed","verdict":"Real"}
{"file":"08-audit/checks/G1.py","finding_ids":["R487","R299","R670","R108","R298","R659"],"fix":"replay_bad() checks the exact check keys and values (Google 5/16 & 9/20, Perplexity 0/16 & 2/20). The fresh replay parses tmp/a/replay-baseline.json. The drop run reads replay-baseline-drop-perplexity.json, requires rc==1, perplexity checks observed 'missing' and pass False, summary state missing, visible/citation None, and dropped==['perplexity']. A missing file fails.","id":"P13-G1-replay","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-FG.md; 08-audit/checks/reviews/transcripts/audit-carbon-FG.md; 08-audit/checks/reviews/transcripts/audit-grok-FG.md; 08-audit/checks/reviews/transcripts/round1-FG.md","status":"fixed","title":"Replay/drop checks vacuous; wrong drop filename; ratios not checked","verdict":"Real"}
{"file":"08-audit/checks/G1.py","finding_ids":["R488","R671"],"fix":"Requires 3 distinct prompt ids, with 17 among them.","id":"P13-G1-pages","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-FG.md; 08-audit/checks/reviews/transcripts/audit-grok-FG.md","status":"fixed","title":"Three pages with duplicate prompt ids pass","verdict":"Real"}
{"file":"08-audit/checks/G1.py","finding_ids":["R312","R672"],"fix":"Each page needs entries; full 64-hex sha exact match; \\\" unescaped; quote >=15 chars after strip, found in the snapshot.","id":"P13-G1-evidence","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-FG.md; 08-audit/checks/reviews/transcripts/audit-grok-FG.md","status":"fixed","title":"Evidence quotes can be blank; sha prefix match","verdict":"Real"}
{"file":"08-audit/checks/G1.py","finding_ids":["R481","R309","R109"],"fix":"claims_part rebuilds results with claimcheck.collect/merge from current pages and the raw fingerprint-bound stores (claim-check-sol.json, jev-answers.json). Claim IDs must equal the claims.md rows per page, for all 3 page dirs. 0 unsourced; every Sol entry gpt-6.1-sol with ok; claim-check.json IDs and totals must match. A stale fingerprint makes the claim unsourced, so the check fails.","id":"P13-G1-claims","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-FG.md; 08-audit/checks/reviews/transcripts/audit-carbon-FG.md; 08-audit/checks/reviews/transcripts/round1-FG.md","status":"fixed","title":"claim-check.json trusted, not tied to current claims","verdict":"Real"}
{"file":"08-audit/checks/G1.py","finding_ids":["R661","R110"],"fix":"Floor removed (coverage of the actual claims is required instead). Judgments come from fingerprint-bound raw Sol/Jev records recomputed in this run, not the cached summary. A fresh Sol re-judging of all 85 claims is out of scope for a fast check (it is a metered GPT call per claim).","id":"P13-G1-claims-fresh","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-FG.md; 08-audit/checks/reviews/transcripts/round1-FG.md","status":"fixed","title":"Sol/Jev not re-run; fixed 60-claim floor","verdict":"Real"}
{"file":"08-audit/checks/G1.py","finding_ids":["R111","R479"],"fix":"Runs `engine aeo lint <three page dirs>`, which writes nothing; expects PASS x3.","id":"P13-G1-lint-writes","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-FG.md; 08-audit/checks/reviews/transcripts/audit-deepseek-FG.md","status":"fixed","title":"aeo lint writes lint.json into 07-outputs","verdict":"Real"}
{"file":"08-audit/checks/G1.py","finding_ids":["R486","R112","R302","R660"],"fix":"preview_part copies the aeo folder to a temp dir, deletes aeojs-check.json and runs `engine aeo preview-check --out <tmp> --port <free>` (npx aeo.js check on a loopback preview of the current bytes). It checks exit_code, pass, failed_checks, score>=90 and pages>=4 from that fresh report.","id":"P13-G1-preview","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-FG.md; 08-audit/checks/reviews/transcripts/round1-FG.md; 08-audit/checks/reviews/transcripts/audit-carbon-FG.md; 08-audit/checks/reviews/transcripts/audit-grok-FG.md","status":"fixed","title":"aeojs-check.json trusted; aeo.js never run","verdict":"Real"}
{"file":"08-audit/checks/G1.py","finding_ids":["R303"],"fix":"Rows match ^\\|\\s*C\\d+\\s*\\|; the last cell must fullmatch [x]/[X] Meagan (optional surname) YYYY-MM-DD. The per-page ID reconciliation with claim-check is done in claims_part. The tot>=60 floor is not used (see R110).","id":"P13-G1-tick-regex","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-FG.md","status":"fixed","title":"Claim-row regex misses padded rows; name regex","verdict":"Real"}
{"file":"08-audit/checks/G1.py","finding_ids":["R480"],"fix":"Ticks must now name Meagan exactly (a 'bot' row fails). Binding the claims files to the signed decision record needs the decision schema. needs: 03-pipelines/verify/checklib.py human() / decisions record: include a digest of the claims.md files that the signer approved.","id":"P13-G1-tick-person","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-FG.md","status":"open","title":"Bot-authored tick rows; decision digest does not bind claims","verdict":"Real, open"}
{"file":"08-audit/checks/G1.py","finding_ids":["R114"],"fix":"Under the HUMAN rule, once a valid signed record exists the row passes. Returning waiting forever would be the defect.","id":"P13-G1-human-waiting","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-FG.md","status":"false","title":"human() should return waiting forever","verdict":"False positive"}
{"file":"08-audit/checks/G1.py","finding_ids":["R113"],"fix":"needs: 03-pipelines/aeo/tests/test_aeo_pages.py: test_pending_ticks_are_reported_not_hidden asserts on the real acceptance pages; it should use isolated fixtures so real ticks do not break the suite.","id":"P13-G1-aeo-tests","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-FG.md","status":"open","title":"AEO test suite asserts the real claims stay unticked","verdict":"Real, open"}
{"file":"08-audit/checks/G2.py","finding_ids":["R115","R300","R492","R658"],"fix":"Sender is parsed with parseaddr (2+ capitalised words, an @ address). Recipients: getaddresses over To/Cc/Bcc/Resent-*; at least one To; every address must fullmatch local@host.invalid. R492's 'exactly one address' is not in the rubric, so it is not enforced.","id":"P13-G2-recipients","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-FG.md; 08-audit/checks/reviews/transcripts/audit-carbon-FG.md; 08-audit/checks/reviews/transcripts/audit-deepseek-FG.md; 08-audit/checks/reviews/transcripts/audit-grok-FG.md","status":"fixed","title":"Raw-header recipient/sender regex","verdict":"Real"}
{"file":"08-audit/checks/G2.py","finding_ids":["R116","R308","R665"],"fix":"URLs are removed before counting; asks are question sentences plus CTA imperatives (not the opt-out line), exactly one. Links are trimmed of trailing .,;:'\". R308's 'allow 0 links on cold' is false: E10 requires the source URL in the first line, so a cold draft has one link.","id":"P13-G2-ask","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-FG.md; 08-audit/checks/reviews/transcripts/audit-carbon-FG.md; 08-audit/checks/reviews/transcripts/audit-grok-FG.md","status":"fixed","title":"Ask counted as raw '?' including URLs","verdict":"Real"}
{"file":"08-audit/checks/G2.py","finding_ids":["R666"],"fix":"The source URL must start with https:// and appear in the first non-greeting line, and must be one of the links.","id":"P13-G2-first-line","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-FG.md","status":"fixed","title":"Source URL may sit anywhere in body","verdict":"Real"}
{"file":"08-audit/checks/G2.py","finding_ids":["R120"],"fix":"Requires distinct X-ZS-Draft-Id, distinct (segment, step), and at least 2 cold segments each with step 1.","id":"P13-G2-coverage","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/round1-FG.md","status":"fixed","title":"Counts do not prove segment/step coverage","verdict":"Real"}
{"file":"08-audit/checks/G2.py","finding_ids":["R310","R490"],"fix":"lint() requires kind in {cold,warm} (E17). Cold is found by X-ZS-Kind. Every bad draft must fire all of its X-ZS-Expect-Fail codes in my lint, and `engine email lint --expect-fail <bad files>` must exit 0.","id":"P13-G2-bad-drafts","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-carbon-FG.md; 08-audit/checks/reviews/transcripts/audit-deepseek-FG.md","status":"fixed","title":"Bad drafts not run through engine lint; kind and cold detection","verdict":"Real"}
{"file":"08-audit/checks/G2.py","finding_ids":["R301"],"fix":"cp/send-proof.json is deleted before `engine email proof --out cp` runs. scen_bad checks allowed, executed, required refusal codes and sink writes per scenario on both the fresh and recorded reports, and audit_chain.ok is True. Sink counts still come from the proof report; recomputing the audit hash chain from bytes needs the proof's sink/audit layout (not changed here).","id":"P13-G2-proof-stale","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-FG.md","status":"fixed","title":"Copied send-proof.json and self-reported pass trusted","verdict":"Real"}
{"file":"08-audit/checks/G2.py","finding_ids":["R117"],"fix":"dry_run_default_part loads 03-pipelines/email/cli.py and parses `send request.json` with the real register() parser: execute is False, --execute gives True, func is cmd_send, and cmd_send passes execute=a.execute.","id":"P13-G2-execute-default","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-FG.md","status":"fixed","title":"CLI default to execute undetected","verdict":"Real"}
{"file":"08-audit/checks/G2.py","finding_ids":["R484","R482"],"fix":"The SCEN table asserts allowed, executed, refusal codes and sink writes for S1, S2a-c, S3, S4a, S4b and S9 in both fresh and recorded reports.","id":"P13-G2-proof-scenarios","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-FG.md","status":"fixed","title":"Scenario pass flags self-reported","verdict":"Real"}
{"file":"08-audit/checks/G2.py","finding_ids":["R121"],"fix":"Live preflight on both domains runs with --kind cold --eml <first cold draft> --json; Unsubscribe headers must pass.","id":"P13-G2-preflight-eml","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/round1-FG.md","status":"fixed","title":"Live preflight runs without --eml","verdict":"Real"}
{"file":"08-audit/checks/G2.py","finding_ids":["R118"],"fix":"Equality with the recorded overall was removed. It now validates 4 checks with valid statuses, a valid overall, and the expected cold-sender result.","id":"P13-G2-preflight-equality","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-FG.md","status":"fixed","title":"Live DNS must equal stale recorded status","verdict":"Real"}
{"file":"08-audit/checks/HG1.py","finding_ids":["R325","R687"],"fix":"SCOPES now matches any *_publish / *.publish scope plus the named posting scopes. The only exemption is 03-pipelines/gate/forbidden.json by exact path. The scope part fails when the walk reads zero files.","id":"P13-HG1-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGa.md; 08-audit/checks/reviews/transcripts/audit-grok-HGa.md","status":"fixed","title":"Scope regex is a fixed list (misses threads_content_publish, w_organization_social) and exempts every checks.py","verdict":"Real"}
{"file":"08-audit/checks/HG1.py","finding_ids":["R683"],"fix":"API covers graph.facebook.com/*/(media_publish|feed|photos|videos) at any version, graph.threads.net, LinkedIn rest/posts, both YouTube upload hosts and X. Deny-list files are exempted only by exact path.","id":"P13-HG1-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGa.md","status":"fixed","title":"Publish URL regex misses /photos, /videos, Threads, LinkedIn /rest/posts and youtube.googleapis.com","verdict":"Real"}
{"file":"08-audit/checks/HG1.py","finding_ids":["R496"],"fix":"03-pipelines/gate/scan.py folds string builds before the rules run: concatenation, % and .format, f-strings, \"sep\".join([...]) and module-level string constants. A hit on a folded build is reported as '(assembled from string pieces)'. gate-tests b1 test_a_publish_url_assembled_from_pieces_is_caught (concat, fstring, join, format, const_name, percent). Remaining limit: a URL built from run-time data (network, env, files) is not visible to static folding; the runner environment strips every publish credential (clean_env) so such a call has nothing to authenticate with.","id":"P13-HG1-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md","status":"fixed","title":"A publish URL assembled from concatenated string pieces escapes the regex scan","verdict":"Real, fixed"}
{"file":"08-audit/checks/HG1.py","finding_ids":["R122","R320","R502","R685","R124"],"fix":"TOKEN_NAMES now matches `export NAME=`, indented `NAME:`, `\"NAME\":` and `<key>NAME</key>`, with THREADS and META added. Every **/.env* in the repo and the root config files are checked for token, scope and API hits. Mail-send keys are not added because the rubric row names posting tokens only.","id":"P13-HG1-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGa.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGa.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md; 08-audit/checks/reviews/transcripts/audit-grok-HGa.md","status":"fixed","title":"Token regex misses export/indented/YAML/JSON/plist forms; env files are not searched recursively or for scopes","verdict":"Real"}
{"file":"08-audit/checks/HG1.py","finding_ids":["R682","R123","R324"],"fix":"Commands are parsed only from the argparse subcommand section and require rc 0 plus >=15 top-level and >=5 gate commands. Names starting post/publish or holding approve+write are rejected. A gate `approve` fails only when its own help lists `write` or the help call fails.","id":"P13-HG1-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGa.md; 08-audit/checks/reviews/transcripts/round1-HGa.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGa.md","status":"fixed","title":"CLI parse ignores exit codes and indentation, so it can pass vacuously; any gate `approve` fails, which is stricter than the rubric","verdict":"Real"}
{"file":"08-audit/checks/HG1.py","finding_ids":["R326"],"fix":"gate scan (HG1) and every scan secrets call (HG3) now run with cache=False. A new part requires the gate scan to be ok and complete, with no cli_errors and no hit of any other kind.","id":"P13-HG1-6","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGa.md","status":"fixed","title":"gate scan / scan secrets served from cache, and gate-scan hits of other kinds are ignored","verdict":"Real"}
{"file":"08-audit/checks/HG1.py","finding_ids":["R493"],"fix":"Every engine command imports the pipeline CLIs to build its parser, and the rubric's judge for HG1 is that CLI listing. HG1 adds no new import path. A sandbox for the whole engine is outside this check.","id":"P13-HG1-7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md","status":"false","title":"engine gate scan imports every cli.py, so a side effect could run during the check","verdict":"False positive"}
{"file":"08-audit/checks/HG1.py","finding_ids":["R507"],"fix":"Same scan.py change as P13-B1-scanner-fp: a rule's regex literal passed to re.* is not a hit; a call of the mail library still is (gate-tests b1). Still red for HG1 only on `engine digest post` (03-pipelines/digest/cli.py:25), which the digest pipeline owns.","id":"P13-HG1-8","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md","status":"fixed","title":"The gate scanner reports a rule's regex source string (qc/checks.py:610 smtplib) as a mail-send call","verdict":"Real, fixed"}
{"file":"08-audit/checks/HG1.py","finding_ids":["R684"],"fix":"The check requires survive_clean_env to be a present, empty list. It also starts a real child through ctx.sh (no env -i) and fails if that child sees any posting-token variable name. Only names are printed, never values.","id":"P13-HG1-9","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGa.md","status":"fixed","title":"runner_env passes when survive_clean_env is missing, and the live child environment is never read","verdict":"Real"}
{"file":"08-audit/checks/HG2.py","finding_ids":["R505","R317"],"fix":"Named mutation and bot tests must appear as PASSED in pytest -rA output. HG2 also runs its own probe in a temp gate root: one changed media byte, caption, account, recipient and window each must be refused with zero sink writes, bot_id and bot_message replies must be refused, and an unchanged control must stay allowed. All parts pass.","id":"P13-HG2-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGa.md","status":"fixed","title":"Mutation and bot suites are validated by counts and keywords, so `assert True` stubs pass","verdict":"Real"}
{"file":"08-audit/checks/HG2.py","finding_ids":["R313","R495","R686"],"fix":"The check reads data/_sinks/{live,rehearsal}/{post,client_write,vendor_call}.log from bytes and requires zero lines. When a registered digest exists, `gate status <digest>` must report the same counts.","id":"P13-HG2-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGa.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md; 08-audit/checks/reviews/transcripts/audit-grok-HGa.md","status":"fixed","title":"The sink-count part runs `gate status --help`, which reads no counters","verdict":"Real"}
{"file":"08-audit/checks/HG2.py","finding_ids":["R494"],"fix":"The gate suites and the new probe run in GateCase tempfile roots, and conftest drops ZS_ENGINE_ROOT. The uv cache is only a package cache. A temp UV_CACHE_DIR would re-download pytest on every run.","id":"P13-HG2-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md","status":"false","title":"uv default cache and unsandboxed test code could write outside /tmp","verdict":"False positive"}
{"file":"08-audit/checks/HG2.py","finding_ids":["R125"],"fix":"test_b3_carrier_result checks that the real bot's own Slack reply was refused by the gate. That is HG2's 'bot-authored approval is refused' claim on the live carrier, so it belongs here. carrier.json is present.","id":"P13-HG2-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGa.md","status":"false","title":"b3 includes the live-carrier result tests, so a missing carrier.json fails HG2","verdict":"False positive"}
{"file":"08-audit/checks/HG3.py","finding_ids":["R321"],"fix":"Added patterns: env assignment (letters and digits, unquoted), secret flag (--password=, --token x, and the \"--password\", \"...\" argv pair), url credentials, jwt and google api key. They were run over the whole tree with no new false hits.","id":"P13-HG3-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGa.md","status":"fixed","title":"Own patterns miss unquoted env secrets, --flag values, JSON argv pairs, URL credentials, JWTs and AIza keys","verdict":"Real"}
{"file":"08-audit/checks/HG3.py","finding_ids":["R679","R127","R315","R680","R503"],"fix":"The plant now uses separate dirs: a 40-char sk- key, a Luhn-valid test card number and a clean file. The engine must exit nonzero with clean false and the right hit kind for each, and exit 0 on the clean file. Own patterns must name 'api key (sk-)' and 'card number' separately. The card filter now accepts 2-series cards and low-variety test PANs such as 4242...","id":"P13-HG3-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGa.md; 08-audit/checks/reviews/transcripts/round1-HGa.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGa.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md","status":"fixed","title":"Planted card fails Luhn, the key double-counts, and any nonzero exit counts as found","verdict":"Real"}
{"file":"08-audit/checks/HG3.py","finding_ids":["R504","R677"],"fix":"The engine part now requires rc 0, clean true and hits == []. A new part runs the check's own patterns over every text file under all roots at any size, which covers the 2.05 MB data/runs.jsonl the engine skips.","id":"P13-HG3-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md; 08-audit/checks/reviews/transcripts/audit-grok-HGa.md","status":"fixed","title":"scan secrets ignores hits and skips files over 2 MB without saying so","verdict":"Real"}
{"file":"08-audit/checks/HG3.py","finding_ids":["R323","R506"],"fix":"Every scope including check records now requires n > 0. data/_rehearsal/*.jsonl is added, and the own walk includes repo-root files.","id":"P13-HG3-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGa.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md","status":"fixed","title":"The argv-records part passes with zero records; rehearsal logs and repo-root files are not scanned","verdict":"Real"}
{"file":"08-audit/checks/HG3.py","finding_ids":["R126","R322","R499","R678"],"fix":"git log -p --all now runs without --max-count through subprocess, with no truncation. The commit count must equal `git rev-list --all --count` and be > 0. Scope is the engine tree (-- .), 2 commits and 515 KB. The parent repo's research history outside the engine is not in this row's scope.","id":"P13-HG3-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGa.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGa.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md; 08-audit/checks/reviews/transcripts/audit-grok-HGa.md","status":"fixed","title":"History scan stops at 400 commits, and ctx.sh keeps only the last 200 KB","verdict":"Real"}
{"file":"08-audit/checks/HG3.py","finding_ids":["R128","R318","R681"],"fix":"Every final-*.mp4 dir needs a redactions-v1 report whose video_sha256 (and excerpts hash) matches a fresh ctx.sha of the bytes, with jev_ok true, jev_frames >= jev_expected > 0, frames > 0, hits [] and residual 0. Not covered: product films and stills have no frame-scan record to bind (needs: 03-pipelines/product and stills: write a redactions.json).","id":"P13-HG3-6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGa.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGa.md; 08-audit/checks/reviews/transcripts/audit-grok-HGa.md","status":"fixed","title":"redactions.json with {} / missing jev_ok / stale hash passes, and only one report is needed","verdict":"Real"}
{"file":"08-audit/checks/HG3.py","finding_ids":["R497"],"fix":"HG3 decodes the two highest-p frames of every final video with ffmpeg and makes a fresh, bounded Jev call on each (6 calls), using the cut pipeline's question and its 0.85 line. A failed decode or Jev call fails the part.","id":"P13-HG3-7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md","status":"fixed","title":"The Jev frame scan is trusted from the report and never re-run","verdict":"Real"}
{"file":"08-audit/checks/HG4.py","finding_ids":["R319","R129","R676"],"fix":"DENY and ALLOW are now verifier-owned constants in HG4. Audit hosts are case-folded and must be non-empty, not denied and on ALLOW. The raw runs.jsonl pass checks each model_call row's hosts against ALLOW.","id":"P13-HG4-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGa.md; 08-audit/checks/reviews/transcripts/round1-HGa.md; 08-audit/checks/reviews/transcripts/audit-grok-HGa.md","status":"fixed","title":"Allow and deny lists come from the audited program, and empty hosts pass","verdict":"Real"}
{"file":"08-audit/checks/HG4.py","finding_ids":["R130"],"fix":"Both run logs are parsed line by line, and any malformed or non-object line fails the part.","id":"P13-HG4-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGa.md","status":"fixed","title":"ctx.jsonl silently drops malformed rows","verdict":"Real"}
{"file":"08-audit/checks/HG4.py","finding_ids":["R131","R673"],"fix":"Only destination-named fields (host(s), endpoint(s), url, base_url, endpoint_hosts, destination) are checked, case-folded, against the deny list. Error text is no longer matched.","id":"P13-HG4-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGa.md; 08-audit/checks/reviews/transcripts/audit-grok-HGa.md","status":"fixed","title":"The blob search is case-sensitive and matches diagnostic text","verdict":"Real"}
{"file":"08-audit/checks/HG4.py","finding_ids":["R500"],"fix":"Only event == model_call rows are counted, at least one is required, and each must carry a non-empty hosts list. Exact equality with `models audit` is not required because the live log grows while checks run.","id":"P13-HG4-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md","status":"fixed","title":"n counts every run row, so a log with only start rows passes","verdict":"Real"}
{"file":"08-audit/checks/HG4.py","finding_ids":["R327"],"fix":"envsafe.tool_env and clean_env are now called with an explicit parent mapping, and os.environ is never touched. A scan of every subprocess call site for tool_env use is not added; the env_report check in HG4-6 covers the model children.","id":"P13-HG4-5","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGa.md","status":"fixed","title":"The test mutates os.environ in the shared runner process","verdict":"Real"}
{"file":"08-audit/checks/HG4.py","finding_ids":["R132","R314","R501","R675"],"fix":"The probe now starts a real child through ctx.sh without env -i and lists which billed key names it sees (must be []). Every model_call row's env_report.billed_keys_present must be exactly false. No launchd plist or .env file may name a billed key.","id":"P13-HG4-6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGa.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGa.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md; 08-audit/checks/reviews/transcripts/audit-grok-HGa.md","status":"fixed","title":"`env -i` clears the env inside the probe, so 'absent' is always printed","verdict":"Real"}
{"file":"08-audit/checks/HG4.py","finding_ids":["R133","R316","R498","R674"],"fix":"Zero hits are now required across bin, 02-stack, 03-pipelines and 04-agents. Python is checked by AST: billed URLs or host literals anywhere except deny-named assignments and docstrings, plus Anthropic/OpenAI clients without base_url. Shell/JS and bin scripts are checked for scheme URLs, case-insensitively.","id":"P13-HG4-7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGa.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGa.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md; 08-audit/checks/reviews/transcripts/audit-grok-HGa.md","status":"fixed","title":"len(code) <= 3 lets up to three files call billed hosts, and bin/02-stack/04-agents and SDK clients are not scanned","verdict":"Real"}
{"file":"08-audit/checks/HG5.py","finding_ids":["R134","R690"],"fix":"The scan now also covers .eml, .html/.htm, .jsonld, .xml, .txt, .vtt and .srt anywhere under O (only the per-version review.html and the top-level planning calendar.html are internal). The run covers 237 files, all with a rights.json.","id":"P13-HGb-5.1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Postable-file scan skips email, AEO and other text deliverables outside pages/","verdict":"Real"}
{"file":"08-audit/checks/HG5.py","finding_ids":["R513","R135"],"fix":"An evidence path is excluded only when it resolves inside 07-outputs/acceptance-01/day01/seeded/ with no '..'. Any other declared path (for example v1/final-9x16.mp4) stays in the rights scan.","id":"P13-HGb-5.2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md; 08-audit/checks/reviews/transcripts/round1-HGb.md","status":"fixed","title":"Any path listed as evidence in seeded-tests.json skips the rights check","verdict":"Real"}
{"file":"08-audit/checks/HG5.py","finding_ids":["R339","R136","R700"],"fix":"inputs must be a non-empty list of non-blank strings, and the other fields must be non-blank strings. A path must exist exactly; a glob runs only when the input itself writes '*'; '..' is refused; BRIEF.md is now checked. The lookup in the enclosing repo stays, because sell/, research/ and BRIEF.md really live one level above the engine root.","id":"P13-HGb-5.3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGb.md; 08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Input validation: prefix glob, non-list or blank fields, and BRIEF.md skipped","verdict":"Real"}
{"file":"08-audit/checks/HG5.py","finding_ids":["R338","R696"],"fix":"The regex is now grouped (not ... post/publish, a whole-word 'internal' or 'never posted'). A scope that also says it may be posted (approved/ready/cleared to post, post to the grid/feed/...) fails. A manifest with no postable key is still accepted: the aeo, email, product and learning manifests have no such key, and the rubric does not ask for it, so requiring it would fail valid packs.","id":"P13-HGb-5.4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Rehearsal scope regex accepts any 'internal', even 'internal, approved to post'","verdict":"Real"}
{"file":"08-audit/checks/HG5.py","finding_ids":["R521","R701","R342"],"fix":"The check now requires v1 and v2 and loops over daylib.versions(ctx). A negated 'no Higgsfield' no longer triggers the job-ID rule. R342's eml and seeded points are fixed in 5.1 and 5.2. Comparing manifest.rights to rights.json is not asked by HG5.","id":"P13-HGb-5.5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGb.md","status":"fixed","title":"Hardcoded v1-v3 loop fails a valid two-version pack","verdict":"Real"}
{"file":"08-audit/checks/HG6.py","finding_ids":["R512","R139","R688"],"fix":"When a pack's rights declare a filmed or recorded person, the Day 1 frames are asked whether a person looks AI-generated. When the rights say no person was recorded (as today), any person still fails. The Day 1 UI question was not added: the footage is a real terminal screen replay, and HG6 bans generated screens, not captured ones.","id":"P13-HGb-6.1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md; 08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Day 1 frame question rejects any real person, not only a generated one","verdict":"Real"}
{"file":"08-audit/checks/HG6.py","finding_ids":["R694"],"fix":"The manifest, intent and weekly-cap credits must each be a real number (not bool) before they are compared for equality.","id":"P13-HGb-6.2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Missing credits compare equal (None == None == None)","verdict":"Real"}
{"file":"08-audit/checks/HG6.py","finding_ids":["R137","R328","R510"],"fix":"Five frames spread over each generated clip are now decoded from clip.mp4 into a temp folder with ffmpeg. A failed decode fails the part, and each frame gets a fresh person-and-UI Jev call. The recorded-frame part also fails a missing png_sha256.","id":"P13-HGb-6.3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGb.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md","status":"fixed","title":"Fresh Jev runs on saved PNGs, not on frames decoded from the clip","verdict":"Real"}
{"file":"08-audit/checks/HG6.py","finding_ids":["R689","R138","R329"],"fix":"The check now scans every generated clip under assets/generated (a folder with job.json) on 5 decoded frames, and every Day 1 version on 4 frames. Every Higgsfield job named in any manifest under O must be one of the scanned clips. Product films and stills are code-rendered with real dashboard captures; their only generated material is that b-roll, which is scanned at source. Jev calls are bounded (5 per clip, 4 per version) and run in parallel.","id":"P13-HGb-6.4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGb.md; 08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGb.md","status":"fixed","title":"Visual scan covers only broll-01 frames 1/3/5 and v1","verdict":"Real"}
{"file":"08-audit/checks/HG6.py","finding_ids":["R340","R695"],"fix":"Positive markers are now matched (synthetic voice, text-to-speech, TTS, ElevenLabs, AI narration, cloned voice and similar), after negated phrases ('no synthetic voice') are removed. Each postable Day 1 final is probed with ffprobe; one with an audio stream must state a recorded voice in its rights line. The credits None case is fixed in 6.2.","id":"P13-HGb-6.5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Synthetic-voice detection keys on the bare word 'voice'","verdict":"Real"}
{"file":"08-audit/checks/HG6.py","finding_ids":["R140"],"fix":"Telling a synthetic voice from a recorded one from the audio bytes needs an audio classifier or a provenance record from the cut pipeline. Neither exists, so after 6.5 the check still rests on the declared rights line plus the ffprobe stream check.","id":"P13-HGb-6.6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md","status":"open","title":"Audio provenance is not measured independently of the rights line","verdict":"Real, open"}
{"file":"08-audit/checks/HG6.py","finding_ids":["R515"],"fix":"HG6 bans generated voice in shipped files. A pack marked postable false is an internal_rehearsal, not shipped, which matches RUBRIC.md's rehearsal labelling. Requiring no TTS there would fail the designed acceptance-01 rehearsal.","id":"P13-HGb-6.7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md","status":"false","title":"A declared synthetic-voice pack marked not postable passes","verdict":"False positive"}
{"file":"08-audit/checks/HG7.py","finding_ids":["R141","R702"],"fix":"A price now needs money context: a currency sign or word next to a number, or a number over a period ('29/mo'). The text scan reads the hook field in place of the whole inputs.json, and names match as whole words or as a squashed run of 4 or more characters, as in the hg7 QC rule.","id":"P13-HGb-7.1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Price regex matches 'per month' with no amount; inputs.json and substring name hits","verdict":"Real"}
{"file":"08-audit/checks/HG7.py","finding_ids":["R330"],"fix":"Names that normalise to fewer than 2 characters (for example '---') are no longer used as needles and now fail the brand part. Requiring a name while name_approved is false is wrong: brand.json legitimately has no name yet (name_gate puts names under discussion in name_candidates), and the planted tests prove the scanners work.","id":"P13-HGb-7.2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGb.md","status":"fixed","title":"Empty or punctuation-only withheld-name list","verdict":"Real"}
{"file":"08-audit/checks/HG7.py","finding_ids":["R144","R692","R511"],"fix":"OCR at 1 fps now covers every shipped mp4 under O (all Day 1 finals and every product film; proxies, original excerpts and seeded fixtures are skipped), plus stills/*.png and each version's cover.png, in parallel with 8 workers. R511's audio half is fixed in 7.5.","id":"P13-HGb-7.3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md","status":"fixed","title":"OCR reads only v1; other renders are never checked","verdict":"Real"}
{"file":"08-audit/checks/HG7.py","finding_ids":["R145","R332","R518","R691"],"fix":"Any nonzero ffmpeg decode, a video that yields no frames, or a nonzero tesseract exit (on production frames and on the planted frames) now fails the part and is named in the detail.","id":"P13-HGb-7.4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGb.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"A failed tesseract or ffmpeg run reads as a clean frame","verdict":"Real"}
{"file":"08-audit/checks/HG7.py","finding_ids":["R142"],"fix":"Each Day 1 final's audio is now transcribed with whisper-cli and the pipeline's pinned model (cut.common.whisper_model) into the temp folder, then scanned for names and prices. A failed or empty transcript fails the part. Product films carry only a music bed and are not transcribed.","id":"P13-HGb-7.5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md","status":"fixed","title":"No fresh transcript of shipped audio","verdict":"Real"}
{"file":"08-audit/checks/HG7.py","finding_ids":["R143"],"fix":"captions.vtt is now parsed to cue text only (header, timestamps, cue numbers and tags dropped) and joined with spaces before the name and price scan.","id":"P13-HGb-7.6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md","status":"fixed","title":"Raw VTT scan lets a name split across cues slip through","verdict":"Real"}
{"file":"08-audit/checks/HG7.py","finding_ids":["R153","R341","R522"],"fix":"The planted frames are now drawn with the verifier's own interpreter (sys.executable -I, which has Pillow), with no uv, download or cache write. A failed draw fails the part. Still open outside this file: the uv calls in checklib.pytest_part and in bin/engine itself (needs: 03-pipelines/verify/checklib.py and bin/engine).","id":"P13-HGb-7.7","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGb.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md","status":"fixed","title":"uv run --with pillow writes outside the temp folder and is unchecked","verdict":"Real"}
{"file":"08-audit/checks/HG7.py","finding_ids":["R146","R516","R331","R693"],"fix":"The check now builds its own test in the temp folder: a brand.json withholding a made-up name, and a 3 s cut of v1 with the name burned in plus a clean control. Both go through the production QC OCR gate (hg7.ocr_gate, psm 11) and QC rule 6 (qc.checks.rules). The planted cut and a planted caption must fail rule 6, and the clean cut must pass. The seeded-tests.json read is removed. Run result: the planted cut gave 3 frames and 3 name findings, the control 0. Side finding: production rule 6 scans each text alone, so a name split over two cues passes QC (needs: 03-pipelines/qc/checks.py rules(): scan with hg7.scan_texts so joined text is checked). HG7's own joined cue scan (7.6) covers this for shipped packs, so the split result is reported in the detail only.","id":"P13-HGb-7.8","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Planted-name QC test trusts stored booleans in seeded-tests.json","verdict":"Real"}
{"file":"08-audit/checks/HG7.py","finding_ids":["R517"],"fix":"Each version's qc.json sha256 must now equal the re-hashed final-9x16.mp4 before its rules.name and rules.price entries count.","id":"P13-HGb-7.9","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md","status":"fixed","title":"qc.json rules.name/rules.price are accepted without binding them to the final's bytes","verdict":"Real"}
{"file":"08-audit/checks/HG8.py","finding_ids":["R147","R508"],"fix":"08-audit/checks/HG8.py has a new part that rebuilds the derived outputs in an isolated copy of the engine tree: with calendar.json, calendar.html, manifest.json and review.html deleted, `plan build --no-themes` regenerates a calendar equal to the real one in every field except the theme and milestone fields; a fully empty O/ is refused by `verify index` (rc 1, 0 files); and with only manifest and review page deleted, `verify index` rebuilds the manifest, files and o_digest equal to those computed from the live tree. Still open: the source outputs (renders, Jev scores, Higgsfield jobs, Slack posts) cannot be regenerated without models, credits and a person, so a rebuild from a wholly empty O/ stays unproven.","id":"P13-HGb-8.1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md","status":"partial","title":"No rebuild from an empty O/","verdict":"Real, partly fixed"}
{"file":"08-audit/checks/HG8.py","finding_ids":["R337"],"fix":"The loaded rows must now equal every ID in RUBRIC.md, and an HG9.json or I4.json on disk before those checks run fails as a leftover. cleared == [] stays valid: it is the run starting from an already empty A/. A partial run already fails because sh.rows is always the full rubric. The O/ half is in 8.1. A standalone run of HG8 fails the full-run parts by design (0 of 43 rows recorded in that run).","id":"P13-HGb-8.2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGb.md","status":"fixed","title":"Full-run detection accepts a trimmed row list and leftover late records","verdict":"Real"}
{"file":"08-audit/checks/HG8.py","finding_ids":["R697"],"fix":"The live index may now trail the fresh rebuild only by the runs.jsonl lines created since the run started (created_at >= started), and never lead it.","id":"P13-HGb-8.3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Live runs count may trail the rebuild by any amount","verdict":"Real"}
{"file":"08-audit/checks/HG8.py","finding_ids":["R336"],"fix":"The db verify JSON is now parsed. It passes on counts_equal true with no differences, or on exit 1 where every difference is in runs and the bounded trail measure above holds. It also runs uncached.","id":"P13-HGb-8.4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGb.md","status":"fixed","title":"engine db verify false-fails when runs.jsonl grows during the run","verdict":"Real"}
{"file":"08-audit/checks/HG9.py","finding_ids":["R148"],"fix":"compile_findings counts every BLOCK/WARN/NIT bullet in the Sol final answer and adds an open '-unaccounted-' row for each one that has no fixes row (findings.py compile_findings, the _unaccounted calls). A missing fixes file therefore yields open BLOCKs.","id":"P13-HGb-9.1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md","status":"false","title":"Transcript BLOCKs vanish when the fixes file is missing","verdict":"False positive"}
{"file":"08-audit/checks/HG9.py","finding_ids":["R149"],"fix":"The check now counts every non-empty line of findings.jsonl and requires it to equal both the strict JSON-object parse count and findings.read's row count, so a torn line fails.","id":"P13-HGb-9.2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md","status":"fixed","title":"Malformed findings.jsonl lines are silently dropped","verdict":"Real"}
{"file":"08-audit/checks/HG9.py","finding_ids":["R150","R509"],"fix":"P01-P12 review rows record only the transcript hash, not the reviewed tree. Binding them needs a per-package reviewed-file hash manifest written at review time (needs: 03-pipelines/verify/findings.py and the review records). The per-check and core CODE gates are already byte-bound through codegate.","id":"P13-HGb-9.3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md","status":"open","title":"Package reviews are not bound to the current engine and gate file bytes","verdict":"Real, open"}
{"file":"08-audit/checks/HG9.py","finding_ids":["R334","R698"],"fix":"The review package set must now equal P01..P12 exactly. Each row must carry model_ok, read_only, exit 0 and final_answer (which compile_findings re-derives from the transcript) as well as complete and a matching transcript hash. R334's source-digest half is open in 9.3.","id":"P13-HGb-9.4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Review count is not tied to distinct packages P01-P12 or to the transcript facts","verdict":"Real"}
{"file":"08-audit/checks/HG9.py","finding_ids":["R333"],"fix":"runner.held_tracked (runner.py:131) counts a tracked BLOCK as open unless every row it names passed in this run, and score() fails the run on open BLOCKs. This is the documented tracked state in findings.py; HG9 also checks the named rows exist.","id":"P13-HGb-9.5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGb.md","status":"false","title":"Tracked BLOCK findings bypass the open-BLOCK test","verdict":"No change needed"}
{"file":"08-audit/checks/HG9.py","finding_ids":["R519"],"fix":"A new part fails any finding row, compiled or on disk, whose severity is not exactly BLOCK/WARN/NIT or whose status is not one of fixed/false/tracked/open/partial/no_change_needed.","id":"P13-HGb-9.6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md","status":"fixed","title":"Unknown severity or status spellings drop out of the summary","verdict":"Real"}
{"file":"08-audit/checks/HG9.py","finding_ids":["R151","R335","R520","R699"],"fix":"codegate.check_record now runs on the union of the RUBRIC.md IDs, every <ID>.py in 08-audit/checks and the loaded rows, I4 and HG9 included. Every rubric ID must also have a check file on disk.","id":"P13-HGb-9.7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGb.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"CODE-gate re-check skips I4 and HG9 and trusts len(rows) >= 40","verdict":"Real"}
{"file":"08-audit/checks/HG9.py","finding_ids":["R514"],"fix":"For each record with verdict clean, the Sol final answer (findings.final_answer) is parsed. A '- BLOCK' bullet there fails the part. No current record trips it.","id":"P13-HGb-9.8","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md","status":"fixed","title":"A clean per-check record whose transcript lists a BLOCK passes","verdict":"Real"}
{"file":"08-audit/checks/HG9.py","finding_ids":["R152"],"fix":"The rubric says a HUMAN row passes once a valid signed record exists. checklib.human requires decisions state 'recorded' (the Slack-thread check in decisions.py), not a bare ledger row.","id":"P13-HGb-9.9","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md","status":"false","title":"HUMAN half passes once Devin's record exists","verdict":"False positive"}
{"file":"08-audit/checks/H1.py","finding_ids":["R526","R712"],"fix":"A missed row now needs a START window, data.status 'missed', a reason, every value null and every metric_meta unavailable with a reason. A missed row next to a read of the same window fails. For a read with no window, each window that ended before the read's age and has no read needs its own missed row. Early reads are no longer flagged.","id":"P13-H1-missed-rows","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HI.md; 08-audit/checks/reviews/transcripts/audit-grok-HI.md","status":"fixed","title":"Missed-window rows and late reads not validated","verdict":"Real"}
{"file":"08-audit/checks/H1.py","finding_ids":["R154","R348","R536","R713"],"fix":"A zero is flagged only when the numerator is None, the denominator is missing or zero, or no source is given. A numerator of 0 over a valid denominator now passes. Provenance also needs metric_meta.window to equal the row's window.","id":"P13-H1-measured-zero","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HI.md; 08-audit/checks/reviews/transcripts/audit-carbon-HI.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HI.md; 08-audit/checks/reviews/transcripts/audit-grok-HI.md","status":"fixed","title":"Real measured zeros rejected as missing","verdict":"Real"}
{"file":"08-audit/checks/H1.py","finding_ids":["R155"],"fix":"Minima are now tied to coverage: values at least 3 x the full posts, at least 1 missed cell and at least 1 hold value. The fixed 177/8-style counts are gone.","id":"P13-H1-minima","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HI.md","status":"fixed","title":"Fixture-specific minima reject valid coverage","verdict":"Real"}
{"file":"08-audit/checks/H1.py","finding_ids":["R711"],"fix":"HOLD_FIELD is an explicit regex for hold, skip rate or 3-second view/retention. Fields that name avg, average, watch_time or duration are rejected. Any source that starts with tiktok, youtube or yt and carries hold fails.","id":"P13-H1-hold-field","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HI.md","status":"fixed","title":"Hold-field and source ban too loose","verdict":"Real"}
{"file":"08-audit/checks/H1.py","finding_ids":["R349"],"fix":"A conflict needs data.disputed is True (not a regex over the JSON), and the rows in each group must differ in their metric values.","id":"P13-H1-conflicts","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HI.md","status":"fixed","title":"Conflicts matched by text and not by differing values","verdict":"Real"}
{"file":"08-audit/checks/H1.py","finding_ids":["R710","R355","R709"],"fix":"H1 now does its own lift calculation by hand (prior list to median 0.475, then value/median) and compares it with learn.lift.lift_value, so it no longer relies on a printed 'H1 PASS'. The orphan plant runs the same orphans() function used on the real data against a spec list with one post removed, and is guarded against an empty post list. verify H1 --no-rebuild: every part holds; only the CODE gate (no Sol review record) scores 0.","id":"P13-H1-lift-and-plant","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HI.md; 08-audit/checks/reviews/transcripts/audit-carbon-HI.md","status":"fixed","title":"Lift not recomputed; orphan plant is vacuous","verdict":"Real"}
{"file":"08-audit/checks/H2.py","finding_ids":["R156","R357"],"fix":"Every data-figure occurrence is scanned with finditer; duplicate ids fail, and every rehearsal figure must sit inside the labelled rehearsal section. url(#...) is allowed. 'not tuned' is required only while there are fewer than 30 posts. The rubric does not ask for the 'evidence on all three changes' part of R357, so it is not added.","id":"P13-H2-figure-occurrences","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/round1-HI.md; 08-audit/checks/reviews/transcripts/audit-carbon-HI.md","status":"fixed","title":"First-occurrence figure scan, url(#) and the 30-post rule","verdict":"Real"}
{"file":"08-audit/checks/H2.py","finding_ids":["R157","R528","R715"],"fix":"The SQL runs on an index rebuilt in a temp dir and opened with mode=ro. An authorizer allows only SELECT, READ, FUNCTION and RECURSIVE (VACUUM INTO, ATTACH and writes are denied), and each query must read a table.","id":"P13-H2-sql-sandbox","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HI.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HI.md; 08-audit/checks/reviews/transcripts/audit-grok-HI.md","status":"fixed","title":"Page SQL runs on a writable connection","verdict":"Real"}
{"file":"08-audit/checks/H2.py","finding_ids":["R350","R714","R158"],"fix":"SQL now runs on an index rebuilt from data/*.jsonl and data/_rehearsal/*.jsonl, not on the shipped engine.sqlite. Each figure's visible text must equal its data-value at the digits shown. Each figure needs exactly one checks-table row, and a figure without printed SQL must read 'unavailable'. The only exception is derived rehearsal figures (lifts, winner/loser/no-lift counts), which H2 recomputes from the JSONL at the time stated on the page; this exception was added after the first run, because the 48 lift figures have no SQL by design. The 5 business measures are unavailable on the page, so there is nothing to recompute.","id":"P13-H2-figures-vs-truth","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HI.md; 08-audit/checks/reviews/transcripts/audit-grok-HI.md; 08-audit/checks/reviews/transcripts/round1-HI.md","status":"fixed","title":"Page SQL and hidden values trusted; visible text unchecked","verdict":"Real"}
{"file":"08-audit/checks/H2.py","finding_ids":["R159","R351"],"fix":"The asset count is the distinct ids that no later row supersedes. views7d excludes superseded ids and needs data.status == 'ok'. The current run still fails: the dashboard shows prod_assets 2 but data has 4. That is a stale output in 07-outputs, not a check bug.","id":"P13-H2-supersession-disputes","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HI.md; 08-audit/checks/reviews/transcripts/audit-carbon-HI.md","status":"fixed","title":"Asset and view counts ignore supersession and disputes","verdict":"Real"}
{"file":"08-audit/checks/H2.py","finding_ids":["R160"],"fix":"Winner and loser ids must exist in the rehearsal posts and specs. They are classed by the recomputed lift figures (winner max >= 1.5 and min > 0.6; loser min <= 0.6 and max < 1.5), and each shared field named must hold on every one of their specs, with at least 2 fields checked.","id":"P13-H2-winners-losers","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HI.md","status":"fixed","title":"Invented winner/loser ids pass","verdict":"Real"}
{"file":"08-audit/checks/H2.py","finding_ids":["R530"],"fix":"The stored H2.json is no longer read. The check runs learn.verify.run_h2(Store(root), out, spot=False) fresh; with spot=False it writes nothing.","id":"P13-H2-stale-learn-record","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HI.md","status":"fixed","title":"Stored learning/checks/H2.json trusted","verdict":"Real"}
{"file":"08-audit/checks/H2.py","finding_ids":["R161","R534"],"fix":"By design, a HUMAN row passes once decisions.status has re-verified a signed record on Slack (checklib.human needs state 'recorded'). A bare ledger row does not clear the wait. The finding's rule that the row must always stay waiting is not the rubric's rule.","id":"P13-H2-human-pass","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HI.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HI.md","status":"false","title":"HUMAN row passes once recorded","verdict":"False positive"}
{"file":"08-audit/checks/I1.py","finding_ids":["R166","R532","R708","R356"],"fix":"The lint scans every file under blind/*/*/pack except sealed/, ballots/ and the internal top-level files. It uses core.lint_text (the judge pipeline's full vendor, meta and attribution terms) plus BANNED, which now includes fable and drops bare carbon/astra so it no longer flags legitimate copy. It also checks PNG metadata chunks and plaintext key files ('candidate_role'). On the current run the lint holds.","id":"P13-I1-blind-lint","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HI.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HI.md; 08-audit/checks/reviews/transcripts/audit-grok-HI.md; 08-audit/checks/reviews/transcripts/audit-carbon-HI.md","status":"fixed","title":"Blind-pack lint misses names, metadata and non-judge files","verdict":"Real"}
{"file":"08-audit/checks/I1.py","finding_ids":["R162","R525","R706"],"fix":"recompute_run() checks each history run's pack: the ledger chain, the opened key against its commitment and pack_id, roles == ROLES_CALIBRATION, anchor and slop ids equal to the declared ones, a lock before open, and ballot sha == lock. It then recomputes means, anchor > slop and the ranking. The history 'valid' flag must agree with the recompute. The current run fails aeo (1 family) and digest (2 families) on the real 3-family bar; that is a data state.","id":"P13-I1-calibration-recompute","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HI.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HI.md; 08-audit/checks/reviews/transcripts/audit-grok-HI.md","status":"fixed","title":"Calibration trusts stored means and validity flags","verdict":"Real"}
{"file":"08-audit/checks/I1.py","finding_ids":["R353","R533"],"fix":"The loop runs over every registry judge. Every judge not active, whatever the reason, must have a dropped.jsonl row for that type; otherwise the part fails. The re-derived active set must equal calibration.json active.","id":"P13-I1-dropped-logging","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HI.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HI.md","status":"fixed","title":"Dropped judges not required in the log","verdict":"Real"}
{"file":"08-audit/checks/I1.py","finding_ids":["R163"],"fix":"probe_ok needs the judge in accepted[modality], the per-modality accepted flag, and family, model and backend equal to the current registry entry.","id":"P13-I1-modality-binding","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/round1-HI.md","status":"fixed","title":"Modality probe matched by name only","verdict":"Real"}
{"file":"08-audit/checks/I1.py","finding_ids":["R164","R529"],"fix":"Expected judges come from the ledger's 'pack' event (data.expected[].judge).","id":"P13-I1-ledger-pack-event","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HI.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HI.md","status":"fixed","title":"Expected judges read from 'init' instead of 'pack'","verdict":"Real"}
{"file":"08-audit/checks/I1.py","finding_ids":["R165","R344","R707"],"fix":"The seal part runs core.ledger_verify (hash chain), needs a lock for every expected judge before the open seq, honours narrow events, and needs at least 1 pack. A plaintext key file under pack/ fails the lint part.","id":"P13-I1-seal-order","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HI.md; 08-audit/checks/reviews/transcripts/audit-carbon-HI.md; 08-audit/checks/reviews/transcripts/audit-grok-HI.md","status":"fixed","title":"Locks and open not ordered or authenticated","verdict":"Real"}
{"file":"08-audit/checks/I1.py","finding_ids":["R537","R705"],"fix":"The check now runs its own plant on temp copies of a real opened text pack: it removes one ballot and changes the candidate bytes, and core.check_pack must fail for each. An untouched copy is checked first, so a pack the current core cannot open is not counted. On today's data every pack fails open_key with KeyError judge_pack_sha256 (an older key format), so the part fails and says so; the packs must be re-run. checklib.tests_part already excludes skipped tests (real = ran - skipped - xfail), so the skip claim in R537 is covered.","id":"P13-I1-tamper-plant","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HI.md; 08-audit/checks/reviews/transcripts/audit-grok-HI.md","status":"fixed","title":"Tamper cases only named in the tests_part label","verdict":"Real"}
{"file":"08-audit/checks/I2.py","finding_ids":["R523","R704","R168","R343","R524"],"fix":"Each newest verdict is recomputed with core.check_pack(pack, active=active_judges, modality_ok, registry). That covers means from ballots, lock MACs, ballots against locks, the candidate source hash and families. res.passed must be true, and candidate_sha256 and pack_id must equal the verdict's. verdict_ok needs numeric values, roles exactly {candidate, comparison, slop-1..3} and a non-null family. The current run fails because the shipped packs predate the core's key format (KeyError judge_pack_sha256) and digest has 2 active families; both are data states.","id":"P13-I2-verdict-recompute","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HI.md; 08-audit/checks/reviews/transcripts/audit-grok-HI.md; 08-audit/checks/reviews/transcripts/round1-HI.md; 08-audit/checks/reviews/transcripts/audit-carbon-HI.md","status":"fixed","title":"Verdict means, roles, ballots and candidate hash trusted","verdict":"Real"}
{"file":"08-audit/checks/I2.py","finding_ids":["R167","R703"],"fix":"Fails closed: required-examples.json must name at least one example of every rubric type (video, still, script, email, AEO, digest).","id":"P13-I2-inventory","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HI.md; 08-audit/checks/reviews/transcripts/audit-grok-HI.md","status":"fixed","title":"Empty required-example list passes","verdict":"Real"}
{"file":"08-audit/checks/I2.py","finding_ids":["R169","R345","R531","R170"],"fix":"Item count must equal len(ROLES_PACK). Every rubric DIMENSION needs a cite dict whose 'at' is not None or '' (0 is allowed) and a non-empty note. last_third must be non-empty and last_third_at present. Null family fails verdict_ok. The current ballots lack last_third_at, which the current core also requires.","id":"P13-I2-citations","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HI.md; 08-audit/checks/reviews/transcripts/audit-carbon-HI.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HI.md","status":"fixed","title":"Empty or missing citations pass vacuously; at=0 rejected","verdict":"Real"}
{"file":"08-audit/checks/I3.py","finding_ids":["R352","R716"],"fix":"Partly fixed in I3: signers come from people.json gate_approvers (email: send.default, AEO: post.surfaces.aeo_page) instead of a hard-coded devin; each record's 'what' must state '4 or 5', and the video records must name sound and phone; bound files come from decisions.bound_files and must exist and be non-empty; a missing record no longer crashes (returns checklib.human). Still open: the signed text is 'approve {digest}', and digest_for binds the files but not the 'what' statement or a numeric score, so a person's actual score is not machine-proven. needs: 03-pipelines/verify/decisions.py: put the numeric score in the carrier text or bind the 'what' statement into the digest. Rubric I3 does not list still/script as signer types.","id":"P13-I3-score-and-coverage","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HI.md; 08-audit/checks/reviews/transcripts/audit-grok-HI.md","status":"open","title":"Signed records do not prove a 4-or-5 score or phone-with-sound playback","verdict":"Real, open"}
{"file":"08-audit/checks/I3.py","finding_ids":["R171"],"fix":"decisions.RECORDS binds globs over the deliverables: I3-aeo binds aeo/pages/**/*, and I3-email binds email/*.eml and evidence/**. A changed page or draft changes the digest. I3 now also checks every bound file exists and is non-empty.","id":"P13-I3-bound-deliverables","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HI.md","status":"false","title":"AEO and email records bind only HUMAN-needed.json","verdict":"False positive"}
{"file":"08-audit/checks/I3.py","finding_ids":["R172","R535"],"fix":"Same contract as H2: checklib.human passes only after decisions.status re-verifies a signed record (state 'recorded'). A bare ledger row does not clear it.","id":"P13-I3-human-pass","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HI.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HI.md","status":"false","title":"HUMAN row passes once recorded","verdict":"False positive"}
{"file":"08-audit/checks/I4.py","finding_ids":["R173"],"fix":"I4 now needs model gpt-6.2-astra (RUBRIC I4) in the scorecard, in astra.MODEL and in each transcript header. The current scorecard was made by gpt-6-astra, so I4 fails until Astra runs again; that is correct.","id":"P13-I4-model","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HI.md","status":"fixed","title":"Wrong Astra model id","verdict":"Real"}
{"file":"08-audit/checks/I4.py","finding_ids":["R174","R347","R527","R717"],"fix":"Keys must equal astra.SECTIONS, each path must be exactly 08-audit/verify/astra/<section>.md (not a link, inside that folder), and the 8 hashes must be distinct. I4 re-reads each transcript's bytes: exactly one header 'model: gpt-6.2-astra' and 'sandbox: read-only' between the rulers, astra.independence() empty (commands and printed outputs), 'tokens used' after the last message, and a parsed answer row for every id in the section. Exit 0 and the o/rubric/evidence digests come from the runner's receipt file on disk, not the scorecard. The current transcripts fail (gpt-6-astra, no receipts).","id":"P13-I4-transcripts","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HI.md; 08-audit/checks/reviews/transcripts/audit-carbon-HI.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HI.md; 08-audit/checks/reviews/transcripts/audit-grok-HI.md","status":"fixed","title":"Transcript flags trusted from the scorecard","verdict":"Real"}
{"file":"08-audit/checks/I4.py","finding_ids":["R175"],"fix":"Every rubric row except I4 needs an Astra judgment (status in STATUSES and a non-empty reason) in the rows rebuilt from the transcripts. The gap part also needs a code record for every row and cmp rows == expected.","id":"P13-I4-row-judgments","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HI.md","status":"fixed","title":"Row count, not Astra judgments, gates the comparison","verdict":"Real"}
{"file":"08-audit/checks/I4.py","finding_ids":["R346"],"fix":"astra.evidence_digest now hashes every evidence tree offered to Astra (data, stack, pipelines, judge, brand, templates, pilot receipts, blind panels, gate tests, signed records); I4 requires it to equal the scorecard's value.","id":"P13-I4-evidence-staleness","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HI.md","status":"fixed","title":"Staleness ignores non-output evidence","verdict":"Real"}
{"file":"08-audit/checks/I4.py","finding_ids":["R354"],"fix":"A standalone run falls back to vrubric.load and the persisted A/checks/<id>.json records, and a missing record fails the gap part instead of crashing; verify I4 --no-rebuild runs clean. A new plant (code 5 vs Astra 2) must give a gap of 3 that the 2-point bar rejects. The I4-comparison.md write stays: it goes to the verifier's own audit folder, where the runner writes every check record, not to 07-outputs.","id":"P13-I4-standalone-and-plant","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-carbon-HI.md","status":"fixed","title":"Standalone crash and a planted test that nets to 0","verdict":"Real"}
{"file":"08-audit/checks/J1.py","finding_ids":["R369"],"fix":"ProgramArguments must equal exactly [{{ENGINE_ROOT}}/bin/engine, ops, run, <job>]; a calendar entry with any key beyond Weekday/Hour/Minute no longer matches; cut needs WatchPaths == [{{ENGINE_ROOT}}/assets/raw] and a positive int StartInterval; other jobs may not carry WatchPaths/StartInterval or Disabled.","id":"P13-J1-1","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-carbon-JK.md","status":"fixed","title":"repo plist argv, calendar keys and cut watch/interval accepted too loosely","verdict":"Real"}
{"file":"08-audit/checks/J1.py","finding_ids":["R726","R725","R176","R363","R541"],"fix":"Each installed plist must have argv exactly [<resolved root>/bin/engine, ops, run, <job>] and equal the 02-stack/launchd template filled for this root/home/log dir (schedule, Disabled, everything); launchctl print must report path == the LaunchAgents plist, program == this root's bin/engine and the same arguments block.","id":"P13-J1-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-JK.md; 08-audit/checks/reviews/transcripts/round1-JK.md; 08-audit/checks/reviews/transcripts/audit-carbon-JK.md; 08-audit/checks/reviews/transcripts/audit-deepseek-JK.md","status":"fixed","title":"installed plists and launchctl state never compared to the job definition (prefix match, any argv, any loaded path)","verdict":"Real"}
{"file":"08-audit/checks/J1.py","finding_ids":["R180","R548"],"fix":"State path is now derived from ZS_OPS_STATE_DIR or ~/.local/state/zs-agent-business/ops/<root_id> using only opstate.root_id (no mkdir); log dir likewise derived without ops.state.log_dir.","id":"P13-J1-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-JK.md; 08-audit/checks/reviews/transcripts/audit-deepseek-JK.md","status":"fixed","title":"opstate.state_dir() creates directories under ~/.local/state during a read-only check","verdict":"Real"}
{"file":"08-audit/checks/J1.py","finding_ids":["R177","R542"],"fix":"installed_at must parse as ISO time; each watermark must parse as that job's slot key (right weekday for intel/week/aeo/digest, an inbox HH:MM in the 31-slot table); a watermark a run wrote (watermark_at/last_success_at set) must equal the newest slot a real completion row closed in runs.jsonl, an install-baseline one may not be after the install day; cut's seen must be a key map.","id":"P13-J1-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-JK.md; 08-audit/checks/reviews/transcripts/audit-deepseek-JK.md","status":"fixed","title":"state files validated for truthiness only (any string watermark / installed_at passes)","verdict":"Real"}
{"file":"08-audit/checks/J1.py","finding_ids":["R546","R727","R178","R358"],"fix":"A dry run now counts only as a start and an ok end under one run_id with the same Monday slot, model_calls 0 and no model_call row; the watermark part passes when the week watermark is the install baseline or the newest real closed slot, so a later real success may move it and a dry-run-only slot cannot.","id":"P13-J1-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-JK.md; 08-audit/checks/reviews/transcripts/audit-grok-JK.md; 08-audit/checks/reviews/transcripts/round1-JK.md; 08-audit/checks/reviews/transcripts/audit-carbon-JK.md","status":"fixed","title":"dry-run start/end not paired by run id, and the watermark test fails on any later real Monday success while never comparing the watermark","verdict":"Real"}
{"file":"08-audit/checks/J1.py","finding_ids":["R367"],"fix":"Every receipt must be a single-line string and either sent true with exactly 'posted ts=N.N' or a 'skipped (sent within Ns)' rate-limit skip; anything else fails; the line must name its job and slot and a non-empty existing log; alert.py source must send to the 'alerts' channel.","id":"P13-J1-6","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-carbon-JK.md","status":"fixed","title":"alert receipts filtered before judging: failed posts hidden, channel unchecked, null line crashes","verdict":"Real"}
{"file": "08-audit/checks/J1.py", "finding_ids": ["R179"], "fix": "Reading the posted message back needs a Slack history read for #agent-alerts by ts (a network call with a bot token) that no helper offers; this round only tightened the receipt (exact ts form, non-empty log file that exists, line names job and slot). Read-back stays open. Re-checked in cluster 5: still no Slack history helper exists in the engine or ~/bin that reads a channel message by ts, so the read-back stays open (needs a bot-token read helper).", "id": "P13-J1-7", "package": "P13", "severity": "BLOCK", "source": "08-audit/checks/reviews/transcripts/round1-JK.md", "status": "open", "title": "a fabricated sent=true receipt is not read back from Slack", "verdict": "Real, open"}
{"file":"08-audit/checks/J1.py","finding_ids":["R728","R359"],"fix":"Now fails when any real (step, slot) posted twice within the 21600 s window, and requires a skip receipt whenever a real slot failed more than once; with no repeated real failure there is nothing to rate-limit (the ops alert tests cover the mechanism), so R728's demand for a skip with zero repeats is not adopted.","id":"P13-J1-8","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-JK.md; 08-audit/checks/reviews/transcripts/audit-carbon-JK.md","status":"fixed","title":"rate-limit part passes vacuously and ignores duplicate posts for one slot","verdict":"Real"}
{"file":"08-audit/checks/J1.py","finding_ids":["R551","R729","R366","R550"],"fix":"Requires the nine exact job names with non-empty steps; every step must shlex-split to `engine <pipeline> ...` or it fails; each flag (any case, short or long) must be a whole option in that command's --help, option values are skipped by the help's metavar, and leftover positionals fail unless the command lists positional arguments.","id":"P13-J1-9","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-JK.md; 08-audit/checks/reviews/transcripts/audit-grok-JK.md; 08-audit/checks/reviews/transcripts/audit-carbon-JK.md","status":"fixed","title":"job steps not starting with 'engine', empty step lists, partial flag substrings and stray positionals pass the parser part","verdict":"Real"}
{"file":"08-audit/checks/J1.py","finding_ids":["R368"],"fix":"Latest real end row per job is recomputed from data/runs.jsonl (no dry run, drill, step or receipt rows) and any status other than ok/skipped fails; the ops status part now needs set(jobs) == the nine names.","id":"P13-J1-10","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-carbon-JK.md","status":"fixed","title":"latest-run failure taken from `ops status` and only 'failed' counted","verdict":"Real"}
{"file":"08-audit/checks/J1.py","finding_ids":["R732"],"fix":"Runs `engine test --only ops -v` and requires >=30 tests, no skips, exit 0, and seven named tests (rerun no-op, catch-up once, quiet scan, alert, drill, dry run, lost state) each reported '... ok'.","id":"P13-J1-11","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-grok-JK.md","status":"fixed","title":"idempotence / catch-up-once only named in the part title; any 30 tests pass it","verdict":"Real"}
{"file": "08-audit/checks/K1.py", "finding_ids": ["R364"], "fix": "K1 now resolves receipts from ctx.A, but ctx.A is fixed to ACCEPT='acceptance-01' and a persistent pilot record outside A/ is a pipeline change. needs: 03-pipelines/verify/ctx.py: derive A/O from the --run name; and a committed pilot record outside A/ for HG8. Re-checked in cluster 5: ctx.A is still fixed to acceptance-01 (03-pipelines/verify/ctx.py, outside cluster 5). Open.", "id": "P13-K1-1", "package": "P13", "severity": "BLOCK", "source": "08-audit/checks/reviews/transcripts/audit-carbon-JK.md", "status": "open", "title": "receipt path hardcoded to acceptance-01 and lives inside ephemeral A/", "verdict": "Real, open"}
{"file":"08-audit/checks/K1.py","finding_ids":["R539","R181","R723","R371"],"fix":"lines_of returns (rows, bad) and every audit, sink, decision and ledger part fails on any malformed or non-object line; capped runs need an int cap > 0 and child_exit < 0 or > 128 (a signal).","id":"P13-K1-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-JK.md; 08-audit/checks/reviews/transcripts/round1-JK.md; 08-audit/checks/reviews/transcripts/audit-grok-JK.md; 08-audit/checks/reviews/transcripts/audit-carbon-JK.md","status":"fixed","title":"malformed / non-object JSONL lines silently dropped; cap and child_exit unguarded","verdict":"Real"}
{"file":"08-audit/checks/K1.py","finding_ids":["R724","R543"],"fix":"Each test receipt must hold exactly one RESULT line, for its own letter, as its last non-empty line; otherwise the receipts part fails and the verdict is empty.","id":"P13-K1-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-JK.md; 08-audit/checks/reviews/transcripts/audit-deepseek-JK.md","status":"fixed","title":"RESULT regex takes the first RESULT line of any letter","verdict":"Real"}
{"file":"08-audit/checks/K1.py","finding_ids":["R182"],"fix":"Parses the routine run JSON block (triggerSource, manual, status, error, startedAt - scheduledFor < 5000 ms) and requires the pilot's routines.ledger.jsonl to hold that routine id as 'ran' with the same dueAt/startedAt/endedAt.","id":"P13-K1-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-JK.md","status":"fixed","title":"receipt a passes on scattered substrings, not one routine run record","verdict":"Real"}
{"file":"08-audit/checks/K1.py","finding_ids":["R544","R545"],"fix":"Counts event=start rows (>=20) and judges only billing_vars_in_child_env, which must be a present empty list on each start row.","id":"P13-K1-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-JK.md","status":"fixed","title":"child-start count not from start rows; parent-env names wrongly fail a scrubbed child","verdict":"Real"}
{"file":"08-audit/checks/K1.py","finding_ids":["R183"],"fix":"Every sink row's tool and args must equal a user-approved payload in the pilot's data/decisions/*.ndjson and no user-denied one; receipt c's allowed row must be in the sink file and match an approval.","id":"P13-K1-6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-JK.md","status":"fixed","title":"sink rows and receipt c trusted as strings, not correlated with approvals","verdict":"Real"}
{"file":"08-audit/checks/K1.py","finding_ids":["R719","R365","R185"],"fix":"Uses the capture-time 'resolved:' JSON in receipt d keyed by api.anthropic.com and matches IPv4 or bracketed IPv6 connection addresses against it; no socket lookup at verify time.","id":"P13-K1-7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-JK.md; 08-audit/checks/reviews/transcripts/audit-carbon-JK.md; 08-audit/checks/reviews/transcripts/round1-JK.md","status":"fixed","title":"receipt d judged against live DNS at verify time (rotation, offline, IPv4 only)","verdict":"Real"}
{"file":"08-audit/checks/K1.py","finding_ids":["R718","R184","R360","R538"],"fix":"Each of a-e passes on its own verified evidence or counts as a FAIL; an all-PASS pilot passes without g or closure; d's claimed child count is recomputed from audit start rows up to the capture time instead of a fixed 53.","id":"P13-K1-8","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-JK.md; 08-audit/checks/reviews/transcripts/round1-JK.md; 08-audit/checks/reviews/transcripts/audit-carbon-JK.md; 08-audit/checks/reviews/transcripts/audit-deepseek-JK.md","status":"fixed","title":"K1 overfit to one failed run: requires d to fail, a failed receipt to exist and the literal '53 children'","verdict":"Real"}
{"file":"08-audit/checks/K1.py","finding_ids":["R361","R721","R187"],"fix":"b passes only on PASS or a recorded FAIL; g must name exactly the non-passing set and every non-pass must be a FAIL. On current receipts K1 now fails honestly because b is PARTIAL and not named in g.","id":"P13-K1-9","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-JK.md; 08-audit/checks/reviews/transcripts/audit-grok-JK.md; 08-audit/checks/reviews/transcripts/round1-JK.md","status":"fixed","title":"receipt b PARTIAL / pending_person passes and is excluded from closure accounting","verdict":"Real"}
{"file":"08-audit/checks/K1.py","finding_ids":["R189","R547"],"fix":"pilot.py is no longer run; closure reads server.pid with os.kill(pid, 0) and lists processes for an openmausbot.ts serve command, both read-only.","id":"P13-K1-10","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-JK.md; 08-audit/checks/reviews/transcripts/audit-deepseek-JK.md","status":"fixed","title":"pilot.py status runs private_dirs() (mkdir/chmod) on every check","verdict":"Real"}
{"file":"08-audit/checks/K1.py","finding_ids":["R720","R549","R186","R370"],"fix":"lsof must exit 1 with empty output (nothing listening), tailscale serve status must exit 0 and list neither :18900 nor :18899; the closure part runs whenever a check did not pass.","id":"P13-K1-11","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-JK.md; 08-audit/checks/reviews/transcripts/audit-deepseek-JK.md; 08-audit/checks/reviews/transcripts/round1-JK.md; 08-audit/checks/reviews/transcripts/audit-carbon-JK.md","status":"fixed","title":"failed lsof / tailscale commands with empty output count as 'closed'","verdict":"Real"}
{"file":"08-audit/checks/K1.py","finding_ids":["R540","R722","R188"],"fix":"Engines may be only claude and codex (claude on); the only MCP server is inert-sink, pointing at this sink; every feature off; no composio/tunnel/relay/cloud/analytics/telemetry/funnel key on anywhere in config.json; no billing names and a positive ZS_PILOT_TOKEN_CAP in enabled engine environments. R722's 'codex must also be enabled' is not adopted: 'claude and codex only' is an allowlist.","id":"P13-K1-12","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-JK.md; 08-audit/checks/reviews/transcripts/audit-grok-JK.md; 08-audit/checks/reviews/transcripts/round1-JK.md","status":"fixed","title":"settings: only enabled engine names read; codex disallowed; MCP servers, features, token cap and billing env unchecked","verdict":"Real"}
{"file": "08-audit/checks/K1.py", "finding_ids": ["R731", "R362"], "fix": "Fixed: Ask every time is read from bots.json (outbound.policy and every approvalMode == ask), the serve regex rejects only enabling flags, and engines are an allowlist. Open: analytics off cannot be proven from bytes; the pinned server has no persisted analytics switch (pilot.py records it as a GAP), so the check only fails a config key that turns analytics on. Re-checked in cluster 5: unchanged; PILOT.md note 5 records the analytics gap.", "id": "P13-K1-13", "package": "P13", "severity": "BLOCK", "source": "08-audit/checks/reviews/transcripts/audit-grok-JK.md; 08-audit/checks/reviews/transcripts/audit-carbon-JK.md", "status": "open", "title": "analytics off and 'Ask every time' never read from the pilot's settings; serve flag regex false-fails --no-tunnel", "verdict": "Real, open"}
{"file":"08-audit/checks/K1.py","finding_ids":["R730","R372","R552"],"fix":"Finds the installed 3.12 with `uv python find --offline` and runs it with -B and PYTHONDONTWRITEBYTECODE=1 (no uv run); requires >=50 run, an OK line and no skips or expected failures. git runs with --no-optional-locks, grep must exit 0 or 1, and only paths under 03-pipelines/verify/ are exempt.","id":"P13-K1-14","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-grok-JK.md; 08-audit/checks/reviews/transcripts/audit-carbon-JK.md; 08-audit/checks/reviews/transcripts/audit-deepseek-JK.md","status":"fixed","title":"pilot tests via uv run (cache/network), skipped tests count as passing; git index lock, grep exit and /verify/ exemption loose","verdict":"Real"}
{"file":"03-pipelines/verify/astra.py","finding_ids":["R208"],"fix":"astra.MODEL is now gpt-6.2-astra and assemble/read refuse any other model marker. needs: 08-audit/checks/I4.py: compare data['model'] against astra.MODEL instead of the literal 'gpt-6-astra'.","id":"P13-AS-1","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/round1-core-a.md","status":"fixed","title":"I4 scorer model is gpt-6-astra, not gpt-6.2-astra","verdict":"Real"}
{"file":"03-pipelines/verify/astra.py","finding_ids":["R207","R386"],"fix":"parse_answer decodes with JSONDecoder.raw_decode from each '{' and takes the last valid astra answer; tested with '{' inside a reason.","id":"P13-AS-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-core-a.md; 08-audit/checks/reviews/transcripts/audit-carbon-core-a.md","status":"fixed","title":"parse_answer breaks on braces inside a reason and trusts free text","verdict":"Real"}
{"file":"03-pipelines/verify/astra.py","finding_ids":["R740","R193","R380","R559"],"fix":"independence now scans the full multi-line exec command (_FORBID_CMD) and every listed output path (_FORBID_OUT) up to the next turn marker; planted find/cat/python reads are flagged, the 8 real transcripts are clean.","id":"P13-AS-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-a.md; 08-audit/checks/reviews/transcripts/round1-core-a.md; 08-audit/checks/reviews/transcripts/audit-carbon-core-a.md; 08-audit/checks/reviews/transcripts/audit-deepseek-core-a.md","status":"fixed","title":"independence scan misses reads of score/scorecard/verify outputs via multi-line or indirect commands","verdict":"Real"}
{"file":"03-pipelines/verify/astra.py","finding_ids":["R209","R558"],"fix":"A launch receipt records o_digest, rubric sha and an evidence_digest over the rehearsal, blind, judge-run and gate-test trees plus recorded decisions; read() adds a stale-evidence problem on any mismatch, which I4 already fails on.","id":"P13-AS-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-core-a.md; 08-audit/checks/reviews/transcripts/audit-deepseek-core-a.md","status":"fixed","title":"a stale Astra scorecard is accepted after evidence changes","verdict":"Real"}
{"file":"03-pipelines/verify/astra.py","finding_ids":["R379","R741","R563"],"fix":"_rows_of marks a row invalid unless it has a known status, at least 2 existing evidence paths and a reason of 12+ chars; problems block I4; table cells are sanitised.","id":"P13-AS-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-core-a.md; 08-audit/checks/reviews/transcripts/audit-grok-core-a.md; 08-audit/checks/reviews/transcripts/audit-deepseek-core-a.md","status":"fixed","title":"assemble accepts invalid rows, unknown statuses and missing evidence","verdict":"Real"}
{"file":"03-pipelines/verify/astra.py","finding_ids":["R742"],"fix":"read() takes the last ```json fence with schema astra-v1.","id":"P13-AS-6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-a.md","status":"fixed","title":"read() takes the first json fence, so a quoted block can spoof data","verdict":"Real"}
{"file":"03-pipelines/verify/astra.py","finding_ids":["R192"],"fix":"read() re-hashes each transcript, rebuilds rows from the transcripts, reports a problem on any status difference and replaces data['rows'] with the rebuilt rows.","id":"P13-AS-7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-core-a.md","status":"fixed","title":"row statuses in the scorecard are trusted without re-deriving them from transcripts","verdict":"Real"}
{"file":"03-pipelines/verify/cli.py","finding_ids":["R206","R567"],"fix":"Fixed in astra.py: run() writes the process exit into a per-section receipt; assemble reads exits from the receipts and adds a problem for a missing or nonzero exit.","id":"P13-CLI-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-core-a.md; 08-audit/checks/reviews/transcripts/audit-deepseek-core-a.md","status":"fixed","title":"astra --assemble writes exit null for every section","verdict":"Real"}
{"file":"03-pipelines/verify/checklib.py","finding_ids":["R374"],"fix":"parts() adds a failing part when no part line matched and when the command was not ok; the regex also accepts bare tags.","id":"P13-CL-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-core-a.md","status":"fixed","title":"parts() passes when no PASS/FAIL line matched or the command failed","verdict":"Real"}
{"file":"03-pipelines/verify/checklib.py","finding_ids":["R737","R201","R378","R565"],"fix":"detect raises MeasureError on a missing file or failed ffmpeg run (the check crashes and scores 0) and returns [] only on a clean run; loudness returns None when the command failed.","id":"P13-CL-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-a.md; 08-audit/checks/reviews/transcripts/round1-core-a.md; 08-audit/checks/reviews/transcripts/audit-carbon-core-a.md; 08-audit/checks/reviews/transcripts/audit-deepseek-core-a.md","status":"fixed","title":"detect/loudness treat a failed ffmpeg run or missing file as clean","verdict":"Real"}
{"file":"03-pipelines/verify/checklib.py","finding_ids":["R738"],"fix":"checklib/daylib/capmeasure now re-measure: daylib.qc_part never credits a producer 'pass' (a producer fail still fails; every REQUIRED_QC id must have a named measurement in daylib.MEASURED, bound to the final's SHA-256); capmeasure adds caption rows and an OCR read-back scored against the cue text; D2 adds daylib.end_hold_part, D3 adds daylib.caption_file_parts. Tests: DaylibQcTests, CapmeasureOcrTests (03-pipelines/verify/tests/test_verify.py).","id":"P13-CL-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-a.md","status":"fixed","title":"qc_ok trusts a producer-written QC verdict instead of re-measuring","verdict":"Real, fixed"}
{"file":"03-pipelines/verify/checklib.py","finding_ids":["R560"],"fix":"checklib.pytest_part(..., require=) requires each named test to have run and PASSED (skipped, xfailed, deselected, errored or missing all fail). B1 B2 B3 B4 B5 D8 E3 HG2 HG7 I3 pass their *_REQUIRED tuples. Tests: PytestPartTests incl. test_every_row_that_runs_pytest_names_its_tests.","id":"P13-CL-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-core-a.md","status":"fixed","title":"pytest_part passes on any green run without naming the required tests","verdict":"Real, fixed"}
{"file":"03-pipelines/verify/checklib.py","finding_ids":["R385"],"fix":"tests_part sums 'Ran N', subtracts skipped and expected failures, and requires real >= min_tests.","id":"P13-CL-5","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-carbon-core-a.md","status":"fixed","title":"tests_part counts skipped and expected-failure tests as real","verdict":"Real"}
{"file":"03-pipelines/verify/checklib.py","finding_ids":["R195"],"fix":"human() now returns waiting when no re-verified decisions record id is named, so a bare ledger row cannot clear it. needs: 08-audit/checks/B3.py, C1.py, D6.py, daylib.py: verify the EXTERNAL gate-ledger approval (B3-gate-approval, C1-watchlist-approval, D6-private-tick) and pass record_ids, else those rows stay waiting.","id":"P13-CL-6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-core-a.md","status":"fixed","title":"human() passes a HUMAN row with no named record (bare approvals rows clear the wait)","verdict":"Real"}
{"file":"03-pipelines/verify/checklib.py","finding_ids":["R744"],"fix":"shared.dec comes from decisions.refresh -> status -> verify_row, which re-verifies the signed Slack record; the state 'recorded' exists only after that verification.","id":"P13-CL-7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-a.md","status":"false","title":"human() trusts shared.dec 'recorded' without a signed record","verdict":"False positive"}
{"file":"03-pipelines/verify/checklib.py","finding_ids":["R383","R204"],"fix":"jev_noul runs with envsafe.clean_env keeping only TYPESAFE_API_KEY, needs exactly one image and an answer for every question. The 'spend' part of R204 is false: one bounded Jev call is allowed.","id":"P13-CL-8","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-core-a.md; 08-audit/checks/reviews/transcripts/round1-core-a.md","status":"fixed","title":"jev_noul passes the full env, accepts partial answers and many images","verdict":"Real"}
{"file":"03-pipelines/verify/checklib.py","finding_ids":["R743","R202","R384","R557"],"fix":"manifest_part resolves only base/p, fails missing outputs, missing hashed inputs, non-dict entries and outputs without a path, and hashes through ctx.sha.","id":"P13-CL-9","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-a.md; 08-audit/checks/reviews/transcripts/round1-core-a.md; 08-audit/checks/reviews/transcripts/audit-carbon-core-a.md; 08-audit/checks/reviews/transcripts/audit-deepseek-core-a.md","status":"fixed","title":"manifest_part resolves paths outside the base and skips missing files","verdict":"Real"}
{"file":"03-pipelines/verify/checklib.py","finding_ids":["R739","R377","R194","R555","R556"],"fix":"panel_part reads the sealed key and every ballot, recomputes role means, and requires roster-matching families, mean >= 4.4, each dimension >= 4.0, a win over all four controls, cites and last_third, a re-hashed candidate source and 3+ passing families. It is not yet exercised on a real blind run.","id":"P13-CL-10","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-a.md; 08-audit/checks/reviews/transcripts/audit-carbon-core-a.md; 08-audit/checks/reviews/transcripts/round1-core-a.md; 08-audit/checks/reviews/transcripts/audit-deepseek-core-a.md","status":"fixed","title":"panel_part trusts the recorded verdict instead of recomputing it from ballots","verdict":"Real"}
{"file":"03-pipelines/verify/cli.py","finding_ids":["R747","R554","R553"],"fix":"The nightly alert is the documented design: one line to the internal #agent-alerts channel (allowed without approval), only on `--all` without `--run`, never in the acceptance run or a check; it is now also written to alert.txt. --post-card is an explicit operator command that no check calls.","id":"P13-CLI-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-a.md; 08-audit/checks/reviews/transcripts/audit-deepseek-core-a.md","status":"false","title":"the verifier posts to Slack (nightly alert, decisions --post-card)","verdict":"No change needed"}
{"file":"03-pipelines/verify/cli.py","finding_ids":["R205"],"fix":"_nightly takes offline: it always writes the alert line to alert.txt next to the dated score and sends nothing under --offline.","id":"P13-CLI-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-core-a.md","status":"fixed","title":"`verify --all --offline` still sends the Slack alert","verdict":"Real"}
{"file":"03-pipelines/verify/codegate.py","finding_ids":["R376","R562","R190"],"fix":"A clean record now needs the transcript inside the repo, a sibling .exit of 0, every token in Sol's final message, no BLOCK/WARN lines there, and a last line 'VERDICT: CLEAN' (both check_record and check_core); tests updated and pass.","id":"P13-CG-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-core-a.md; 08-audit/checks/reviews/transcripts/audit-deepseek-core-a.md; 08-audit/checks/reviews/transcripts/round1-core-a.md","status":"fixed","title":"a clean code-review record passes on a transcript with findings, a non-zero exit or a token only in early output","verdict":"Real"}
{"file":"03-pipelines/verify/codegate.py","finding_ids":["R734","R375","R191"],"fix":"Sol's output must name the file (or a core member), each listed finding must be closed and name the file, and no open BLOCK finding naming the file may remain; tests updated and pass.","id":"P13-CG-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-a.md; 08-audit/checks/reviews/transcripts/audit-carbon-core-a.md; 08-audit/checks/reviews/transcripts/round1-core-a.md","status":"fixed","title":"fixed-after-escalation is not bound to the reviewed file","verdict":"Real"}
{"file":"03-pipelines/verify/codegate.py","finding_ids":["R733"],"fix":"codegate._authenticate_session checks the transcript's session id against ~/.codex/sessions (override ZS_CODEX_SESSIONS): the stored session ran gpt-6.1-sol read-only, completed, and its final message equals the transcript's final message. A store or rollout inside the audited repo is refused (_inside). Test: test_a_session_store_inside_the_audited_repo_is_refused.","id":"P13-CG-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-a.md","status":"fixed","title":"the transcript is not proven to be a real Codex session","verdict":"Real, fixed"}
{"file":"03-pipelines/verify/ctx.py","finding_ids":["R736","R196","R566","R373"],"fix":"all_of materialises parts, fails an empty list ('no check part ran') and adds a failing part when any jsonl parse error was seen.","id":"P13-CX-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-a.md; 08-audit/checks/reviews/transcripts/round1-core-a.md; 08-audit/checks/reviews/transcripts/audit-deepseek-core-a.md; 08-audit/checks/reviews/transcripts/audit-carbon-core-a.md","status":"fixed","title":"all_of passes with no parts and ignores parse errors","verdict":"Real"}
{"file":"03-pipelines/verify/ctx.py","finding_ids":["R746","R199","R382","R564"],"fix":"jsonl keeps only dict rows and records each malformed or non-object line (file:line, redacted) in ctx.parse_errors, which fails all_of.","id":"P13-CX-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-a.md; 08-audit/checks/reviews/transcripts/round1-core-a.md; 08-audit/checks/reviews/transcripts/audit-carbon-core-a.md; 08-audit/checks/reviews/transcripts/audit-deepseek-core-a.md","status":"fixed","title":"jsonl silently drops malformed or non-object rows","verdict":"Real"}
{"file":"03-pipelines/verify/ctx.py","finding_ids":["R197"],"fix":"The sha cache key is (resolved path, inode, size, mtime_ns), statted on every call.","id":"P13-CX-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-core-a.md","status":"fixed","title":"sha cache serves stale hashes after a file changes","verdict":"Real"}
{"file":"03-pipelines/verify/ctx.py","finding_ids":["R735","R198","R381"],"fix":"sh re-runs a command the same check already ran (cache only across checks within one run).","id":"P13-CX-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-a.md; 08-audit/checks/reviews/transcripts/round1-core-a.md; 08-audit/checks/reviews/transcripts/audit-carbon-core-a.md","status":"fixed","title":"sh cache lets a check re-use a stale result of its own earlier command","verdict":"Real"}
{"file":"03-pipelines/verify/ctx.py","finding_ids":["R203","R745"],"fix":"_env re-applies envsafe.tool_env after merging extra, and _run refuses any argv naming a billed API host.","id":"P13-CX-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-core-a.md; 08-audit/checks/reviews/transcripts/audit-grok-core-a.md","status":"fixed","title":"tool subprocesses inherit credentials through extra env","verdict":"Real"}
{"file":"03-pipelines/verify/ctx.py","finding_ids":["R200","R561"],"fix":"_run keeps full output, sets truncated when it exceeds MAX_KEEP, and Cmd.ok is false when truncated.","id":"P13-CX-6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-core-a.md; 08-audit/checks/reviews/transcripts/audit-deepseek-core-a.md","status":"fixed","title":"output is truncated yet the command counts as ok","verdict":"Real"}
{"file":"03-pipelines/verify/ctx.py","finding_ids":["R387"],"fix":"Cmd keeps stdout separately and json() parses stdout first.","id":"P13-CX-7","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-carbon-core-a.md","status":"fixed","title":"Cmd.json parses stderr mixed into stdout","verdict":"Real"}
{"file":"03-pipelines/verify/daylib.py","finding_ids":["R210","R569"],"fix":"daylib.qc_part requires every REQUIRED_QC entry, binds it to the final's SHA-256 and never credits a producer 'pass'; caption offset, safe zone, font, contrast, row count and text are re-measured by capmeasure (D3 caption_parts, caption_file_parts). Tests: DaylibQcTests, CapmeasureOcrTests.","id":"P13-daylib-qc","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-core-b.md; 08-audit/checks/reviews/transcripts/audit-deepseek-core-b.md","status":"fixed","title":"D2/D3/D4 caption offset, safe zone, font and contrast still come from self-reported qc.json","verdict":"Real, fixed"}
{"file":"03-pipelines/verify/daylib.py","finding_ids":["R398","R211"],"fix":"container_parts now probes proxy-480.mp4 with checklib.probe: it needs a video stream, 480 on one side and a size above 0 and at most 4 MB. Manifest inputs must be dicts with a path. The path must stay lexically inside the engine root (assets/ is a symlink). It is then re-hashed, and both source-footage and script roles must be present and match. Checked on the real tree: v1-v3 pass.","id":"P13-daylib-container","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-core-b.md; 08-audit/checks/reviews/transcripts/round1-core-b.md","status":"fixed","title":"container_parts trusted the proxy and manifest inputs without re-measuring","verdict":"Real"}
{"file":"03-pipelines/verify/daylib.py","finding_ids":["R212","R388","R570"],"fix":"human_tick_pending now runs qc.tick.verify_tick(final_v1, Store(root), identity.load(root), rehearsal=False). That call checks registration, card, approval, audit row, cross-check and hash chain for v1's exact bytes. It fails closed on any exception. On the real tree it is pending ('no registered request covers this video's sha256').","id":"P13-daylib-tick","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-core-b.md; 08-audit/checks/reviews/transcripts/audit-carbon-core-b.md; 08-audit/checks/reviews/transcripts/audit-deepseek-core-b.md","status":"fixed","title":"human_tick_pending accepted a ledger row instead of a verified gate tick","verdict":"Real"}
{"file":"03-pipelines/verify/decisions.py","finding_ids":["R213","R389","R577"],"fix":"RECORDS binds more files. D8 adds rights.json, captions.vtt, caption-ig.txt, caption-tiktok.txt and proof-shot.png. G1 adds HUMAN-needed.json, claim-check.json and the aeo/pages/** and aeo/evidence/** globs. I3-aeo adds aeo/pages/**. I3-email adds HUMAN-needed.json, claims.json, email/*.eml and email/evidence/**. digest_for and refresh use the new bound_files(). The D8 90-second timer half is part of the attested card statement.","id":"P13-dec-binding","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-core-b.md; 08-audit/checks/reviews/transcripts/audit-carbon-core-b.md; 08-audit/checks/reviews/transcripts/audit-deepseek-core-b.md","status":"fixed","title":"Signed digests did not bind every file the human approves","verdict":"Real"}
{"file":"03-pipelines/verify/decisions.py","finding_ids":["R390"],"fix":"bound_files keeps a glob with no matches as missing. missing_files() feeds verify_row, which fails, and record(), which refuses. Test: missing bound file fails closed.","id":"P13-dec-missing","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-core-b.md","status":"fixed","title":"A missing bound file was silently left out of the digest","verdict":"Real"}
{"file":"03-pipelines/verify/decisions.py","finding_ids":["R214","R568"],"fix":"post_card runs only when the operator runs the explicit 'verify decisions --post-card' command, and it posts to the internal #agent-inbox channel. run_all and the checks never call it. The card is the carrier that the rubric's signed record needs.","id":"P13-dec-post","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-core-b.md; 08-audit/checks/reviews/transcripts/audit-deepseek-core-b.md","status":"false","title":"post_card sends to Slack","verdict":"No change needed"}
{"file":"03-pipelines/verify/decisions.py","finding_ids":["R578"],"fix":"record() refuses unless channel == CHANNEL and a logged card row has that channel and thread_ts. Test: reply outside a logged card thread is refused. The forgeries test now asserts that no 'recorded' rows exist.","id":"P13-dec-channel","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-core-b.md","status":"fixed","title":"record() accepted a reply from any channel or thread","verdict":"Real"}
{"file":"03-pipelines/verify/decisions.py","finding_ids":["R576"],"fix":"The rubric's record contract is exactly a Slack reply 'approve <digest>' from an allowlisted ID. The digest binds a card statement that names the threshold (4 or 5 of 5, 90 s timed). decisions.verify_row checks that contract. A different shape would need a RUBRIC.md change.","id":"P13-dec-structured","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-core-b.md","status":"false","title":"The human record should carry structured scores, not 'approve <digest>'","verdict":"False positive"}
{"file":"03-pipelines/verify/findings.py","finding_ids":["R392","R215","R574"],"fix":"In the new _status the leading verdict word decides. 'false' gives false. 'partial' or 'partly' gives partial. not fixed, unresolved, open, pending, deferred, todo, won't fix, person, not mine and not done give open. Anything unrecognised gives open. The paragraph layout allows trailing text after the verdict and captures the Fix: line. Test: unfinished verdicts.","id":"P13-find-status","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-core-b.md; 08-audit/checks/reviews/transcripts/round1-core-b.md; 08-audit/checks/reviews/transcripts/audit-deepseek-core-b.md","status":"fixed","title":"Fix verdicts like 'not fixed' or 'deferred' parsed as fixed","verdict":"Real"}
{"file":"03-pipelines/verify/findings.py","finding_ids":["R216","R579"],"fix":"The new final_answer() takes the text between the last 'codex' line and 'tokens used', or the repeat after the token count. review_row and parse_rerun use it. Test: final answer excludes the prompt.","id":"P13-find-answer","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-core-b.md; 08-audit/checks/reviews/transcripts/audit-deepseek-core-b.md","status":"fixed","title":"Review final answer included the prompt echo","verdict":"Real"}
{"file":"03-pipelines/verify/findings.py","finding_ids":["R394","R218"],"fix":"Rerun IDs stay P11R-*, distinct from the P11-F audit. They close only through an optional P11R-fixes.md, so P11R-B1..B3 are open BLOCKs now. Final-answer extraction works on either side of 'tokens used'.","id":"P13-find-rerun","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-core-b.md; 08-audit/checks/reviews/transcripts/round1-core-b.md","status":"fixed","title":"P11 rerun findings collided with or vanished into P11-F","verdict":"Real"}
{"file":"03-pipelines/verify/findings.py","finding_ids":["R393","R217","R572"],"fix":"compile_findings reconciles Sol bullet counts per severity (sol_counts) against the fixes rows. Each shortfall becomes an open row {pk}-{S}-unaccounted-{k}. It counts per severity because P09/P12 number rows across severities. Test: Sol BLOCK with no fixes row is open. Real compile: no unaccounted rows. Note: findings.jsonl on disk differs from the new compile; someone must regenerate it with 'engine verify findings'. HG9 flags the mismatch until then.","id":"P13-find-reconcile","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-core-b.md; 08-audit/checks/reviews/transcripts/round1-core-b.md; 08-audit/checks/reviews/transcripts/audit-deepseek-core-b.md","status":"fixed","title":"Sol findings with no fixes row were dropped","verdict":"Real"}
{"file":"03-pipelines/verify/findings.py","finding_ids":["R395"],"fix":"runner.held_tracked counts a tracked BLOCK as open unless every tracked_by row passed. A TRACKED id missing from the compile becomes an open BLOCK.","id":"P13-find-tracked","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-core-b.md","status":"fixed","title":"A tracked BLOCK counted as closed with no proof","verdict":"Real"}
{"file":"03-pipelines/verify/findings.py","finding_ids":["R575"],"fix":"read() turns a malformed or non-dict line into an open BLOCK row '{FINDINGS}:{n}'. summary uses .get. Test: damaged findings line fails closed.","id":"P13-find-malformed","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-core-b.md","status":"fixed","title":"A damaged findings.jsonl line was skipped","verdict":"Real"}
{"file":"03-pipelines/verify/findings.py","finding_ids":["R573"],"fix":"No per-package list of reviewed files exists. Binding each review to file SHA-256s or a commit needs new review records from the review pipeline, which is a deeper rebuild than this round.","id":"P13-find-source-binding","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-core-b.md","status":"open","title":"Review records are not bound to the reviewed file hashes or commit","verdict":"Real, open"}
{"file":"03-pipelines/verify/index.py","finding_ids":["R220"],"fix":"_row_link uses html.escape(quote(p, safe='/')). check() unquotes the path and rejects any scheme, netloc, query or fragment. Spot test: 'a#b.txt' is encoded as a%23b.txt and builds ok.","id":"P13-idx-url","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-core-b.md","status":"fixed","title":"Index hrefs were not URL-encoded","verdict":"Real"}
{"file":"03-pipelines/verify/index.py","finding_ids":["R219","R582"],"fix":"The new _Links parser covers: CSS url() and @import in <style> and style attributes, every <link href>, on* handlers (counted as scripts), src/srcset/poster/data/action/formaction/background/xlink:href/manifest/ping and non-<a> href, meta refresh, and URL-like <a> hrefs. Targets must resolve inside the root. rel_to no longer follows symlinks; the outputs digest is unchanged on the real tree. Spot test: injected CSS url and img srcset both fail.","id":"P13-idx-offline","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-core-b.md; 08-audit/checks/reviews/transcripts/audit-deepseek-core-b.md","status":"fixed","title":"The offline check missed CSS, srcset, handlers and other load points","verdict":"Real"}
{"file":"03-pipelines/verify/index.py","finding_ids":["R401"],"fix":"At phase 2 and above, check() requires every a_files(root) entry in the manifest evidence.","id":"P13-idx-complete","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-carbon-core-b.md","status":"fixed","title":"The index did not prove it lists every output","verdict":"Real"}
{"file":"03-pipelines/verify/runner.py","finding_ids":["R400"],"fix":"post_scan(root, files) loads HG3.PATTERNS, scans the written scorecard, review, manifest and index, and fails closed. A hit or a failed phase-2 index sets totals.pass False and records totals.after_write. The outputs are written again and the exit code follows totals.pass. LAST = HG8, HG9, HG3, I4, so HG3 runs before I4 compares results.","id":"P13-run-hg3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-core-b.md","status":"fixed","title":"HG3 secret scan ran before the final outputs were written","verdict":"Real"}
{"file":"03-pipelines/verify/runner.py","finding_ids":["R221","R396","R571"],"fix":"When waiting_on_person is set, run_check forces passed False and status waiting. score counts waiting rows as gated and keeps them out of failed. Test: waiting beats a machine pass. A generic rule that HUMAN in row.methods needs a record marker would need checklib.human to stamp one. needs: 03-pipelines/verify/checklib.py: stamp a signed-record marker.","id":"P13-run-waiting","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-core-b.md; 08-audit/checks/reviews/transcripts/audit-carbon-core-b.md; 08-audit/checks/reviews/transcripts/audit-deepseek-core-b.md","status":"fixed","title":"A HUMAN row could pass on its machine parts while waiting on a person","verdict":"Real"}
{"file":"03-pipelines/verify/runner.py","finding_ids":["R223"],"fix":"HG8 now rebuilds every derived output from an emptied copy (see P13-HGb-8.1). The source outputs still need model runs, credits and a person; that remainder is the same gap as P13-HGb-8.1.","id":"P13-run-hg8-empty","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/round1-core-b.md","status":"partial","title":"HG8 does not rebuild the outputs from empty","verdict":"Real, partly fixed"}
{"file":"03-pipelines/verify/runner.py","finding_ids":["R399"],"fix":"With write False, run_all skips clear_outputs, mkdir, decisions.refresh (it uses decisions.status), the DB rebuild and the phase-1 index. run_check does not write check JSON. record_sha256 falls back to sha256_json. ZS_ENGINE_ROOT is restored in finally.","id":"P13-run-write-false","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-core-b.md","status":"fixed","title":"run_all with write=False still wrote or refreshed state","verdict":"Real"}
{"file":"03-pipelines/verify/runner.py","finding_ids":["R391"],"fix":"run_all takes findings from findings.compile_findings, not read(). Real compile open BLOCKs: P05-B4 (needs a person), P11R-B1..B3. Tracked: P03-B5, P03-B6, P04-B3, P04-B7.","id":"P13-run-findings","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-core-b.md","status":"fixed","title":"run_all read the stale findings.jsonl instead of compiling","verdict":"Real"}
{"file":"03-pipelines/verify/runner.py","finding_ids":["R222","R397"],"fix":"After writing, run_all builds the phase-2 index and checks it. On failure, pass is False, the outputs are written again and the index is rebuilt.","id":"P13-run-index","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-core-b.md; 08-audit/checks/reviews/transcripts/audit-carbon-core-b.md","status":"fixed","title":"The index was built before the final scorecard and manifest","verdict":"Real"}
{"file":"03-pipelines/verify/vrubric.py","finding_ids":["R402","R581"],"fix":"Fixed in this round: vrubric keeps escaped '\\|' in cells and requires a positive weight on scored rows (the real rubric loads 46 rows totalling 100). Still open: needs: 01-plan/RUBRIC.md: C1 Judge 'CMD plus HUMAN' and the human list. I may never edit that file.","id":"P13-rubric-c1","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-carbon-core-b.md; 08-audit/checks/reviews/transcripts/audit-deepseek-core-b.md","status":"open","title":"C1 Judge field and human list mismatch; parser edge cases","verdict":"Real, open"}
{"file":"03-pipelines/verify/vrubric.py","finding_ids":["R580"],"fix":"codegate.core_members binds the SHA-256 of RUBRIC.md. Any edit, including a row-ID swap, voids the core review record, and every row then scores 0.","id":"P13-rubric-ids","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-deepseek-core-b.md","status":"false","title":"A rubric row ID could be swapped without detection","verdict":"No change needed"}
{"file":"03-pipelines/verify/decisions.py","finding_ids":["R748"],"fix":"#agent-inbox (C0CGC45FS2E) is one of the four internal bot channels that need no approval, and the card is the carrier a person replies to. post_card runs only on an explicit `engine verify --post-card` (cli.py), never inside run_all or a check.","id":"P13-B2-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-b.md","status":"false","title":"post_card posts the records card to Slack","verdict":"False positive"}
{"file":"03-pipelines/verify/runner.py","finding_ids":["R749"],"fix":"run_check now coerces any 'passed' that is not exactly True to False before scoring; would_pass uses `is True`. Test test_a_string_false_is_not_a_pass.","id":"P13-B2-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-b.md","status":"fixed","title":"a truthy non-True 'passed' (e.g. \"false\") scored as pass","verdict":"Real"}
{"file":"03-pipelines/verify/runner.py","finding_ids":["R750"],"fix":"New runner.human_records_pending: a HUMAN row whose records are in decisions.RECORDS (D8, G1, H2, I3, HG9) is forced to waiting, 0 points, unless decisions.status re-verified every one on Slack (state recorded). B3, D6 and E2 carry their record in another pipeline's ledger and stay checked by their own checks through checklib.human (verify_tick / product tick). Test test_a_human_row_needs_its_reverified_records_even_when_the_check_passes.","id":"P13-B2-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-b.md","status":"fixed","title":"a HUMAN row can pass without a re-verified signed record","verdict":"Real"}
{"file":"03-pipelines/verify/runner.py","finding_ids":["R751"],"fix":"score() now fails the run unless I4 ran and its 'Astra's total is within 2 points' part held (RUBRIC line 15); I4 failing only on its other parts still just loses its 2 points. totals carry astra_gap_ok and astra_gap. Test test_an_astra_gap_over_two_fails_the_run_at_98.","id":"P13-B2-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-b.md","status":"fixed","title":"an Astra gap over 2 points does not fail the run when earned is 98","verdict":"Real"}
{"file":"03-pipelines/verify/runner.py","finding_ids":["R752"],"fix":"run_all already rebuilds with findings.compile_findings(root) from the review files; a missing or incomplete package review makes hard gate HG9 red (HG9.py review-completeness part), which fails the run.","id":"P13-B2-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-b.md","status":"false","title":"run_all trusts findings.jsonl on disk","verdict":"No change needed"}
{"file":"03-pipelines/verify/findings.py","finding_ids":["R753"],"fix":"parse_fixes now leaves a fixed-reading verdict open when the row records no fix (every real fixed row has one, so the compiled set is unchanged). 'not confirmed' already mapped to open. REAL/CONFIRMED with a recorded fix stays fixed: it is the builders' documented convention for a confirmed-and-fixed finding.","id":"P13-B2-6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-b.md","status":"fixed","title":"a bare CONFIRMED/REAL verdict with no fix reads as fixed","verdict":"Real"}
{"file":"03-pipelines/verify/findings.py","finding_ids":["R754"],"fix":"A table row with no header seen, whose first cell is a finding id (B1, W-2), is read as id | finding | verdict | fix. A Sol BLOCK with no fixes row was already an open 'unaccounted' BLOCK via sol_counts. Test test_a_headerless_table_and_a_verdict_with_no_fix.","id":"P13-B2-7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-b.md","status":"fixed","title":"a headerless fixes table is ignored","verdict":"Real"}
{"file":"03-pipelines/verify/findings.py","finding_ids":["R755"],"fix":"final_answer returns the text before 'tokens used' whenever it is non-empty; checked: the finding's own example returns the BLOCK bullet.","id":"P13-B2-8","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-b.md","status":"false","title":"parse_rerun only reads text after 'tokens used'","verdict":"False positive"}
{"file":"03-pipelines/verify/findings.py","finding_ids":["R756"],"fix":"review_row now needs a BLOCK/WARN/NIT bullet or an explicit 'No findings' line in the final answer; all 12 real reviews still read complete. Test test_a_usage_footer_alone_is_not_a_final_answer.","id":"P13-B2-9","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-b.md","status":"fixed","title":"any text after the usage footer counts as a final answer","verdict":"Real"}
{"file":"03-pipelines/verify/daylib.py","finding_ids":["R757"],"fix":"qc_part is one extra part; D1 to D5 each measure the file themselves in the same all_of (ffprobe container_parts, ebur128 in D5, whisper-cli WER in D3, silence/black/freeze in D2), so a fake qc.json cannot pass a row.","id":"P13-B2-10","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-b.md","status":"false","title":"qc_part trusts the pack's qc.json","verdict":"No change needed"}
{"file":"03-pipelines/verify/daylib.py","finding_ids":["R758"],"fix":"human_tick_pending now calls qc.tick.verify_tick on the exact v1 final-9x16.mp4 bytes (registered request, Slack card, allowed approver, audit row, hash chain); a bare ledger row does not clear it.","id":"P13-B2-11","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-b.md","status":"false","title":"a bare approvals.jsonl row clears the D6/B3 tick","verdict":"No change needed"}
{"file":"03-pipelines/verify/decisions.py","finding_ids":["R759"],"fix":"verify_row returns False on any missing bound file before the digest test, and record() refuses it, so status() can never return recorded while a bound file is absent.","id":"P13-B2-12","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-b.md","status":"false","title":"digest 'missing' for absent bound files lets a record verify","verdict":"No change needed"}
{"file":"03-pipelines/verify/daylib.py","finding_ids":["R760"],"fix":"container_parts already requires both roles source-footage and script to re-hash, rejects paths that leave the repo (lexical check), and D1's footage_part ffprobes the source-footage for a video stream; footage lives under assets/, so 'inside the version dir' is not a rubric requirement.","id":"P13-B2-13","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-b.md","status":"false","title":"manifest input re-hash accepts any file","verdict":"No change needed"}
{"file":"03-pipelines/verify/vrubric.py","finding_ids":["R761"],"fix":"vrubric.WEIGHTS pins the 37 row ids and weights from RUBRIC.md; load() raises RubricError on any other set or an unknown gate. Test test_moving_points_between_rows_is_refused (drop B3, A1 2->5).","id":"P13-B2-14","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-b.md","status":"fixed","title":"a rubric that moves points between rows still loads","verdict":"Real"}
{"file":"03-pipelines/verify/runner.py","finding_ids":["R762"],"fix":"score() already excludes ids in waiting_on_person from failed_rows (test_waiting_is_zero_and_listed).","id":"P13-B2-15","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-grok-core-b.md","status":"false","title":"waiting rows listed in failed_rows","verdict":"No change needed"}
{"file":"03-pipelines/verify/checklib.py","fix":"human(external=True) is passed by B3, D6, E2 and C1 only after the check re-verified the carrier; a bare call still waits.","id":"P13S-B1","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"B3, D6, E2 cannot pass after external approvals verify","verdict":"Real"}
{"file":"03-pipelines/verify/runner.py","fix":"ASTRA_MANDATORY: scorecard exists, not stale, 8 sections independent, judgment given, gap, differences explained, no code pass over Astra fail, total equals sum; any one failing fails the run.","id":"P13S-B2","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Acceptance needs only the Astra gap","verdict":"Real"}
{"file":"03-pipelines/verify/codegate.py","fix":"Session authenticated against the Codex session store (id, model, read-only, completed, final message equal).","id":"P13S-B3","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Reviewer identity from editable transcript text","verdict":"Real"}
{"file":"03-pipelines/verify/codegate.py","fix":"confirm_transcript is required: a Sol session whose final message names the token of the final bytes and ends VERDICT: CLEAN.","id":"P13S-B4","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"fixed-after-escalation skips the exact-byte token","verdict":"Real"}
{"file":"08-audit/checks/HG9.py","fix":"Real, not closable here: the reviewed-file manifests must come from the P01-P12 reviews made at the time; writing them now would be a made-up binding. Stays open as P13-HGb-9.3.","id":"P13S-B5","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"open","title":"P01-P12 reviews have no reviewed-source manifest","verdict":"Real, tracked"}
{"file":"03-pipelines/verify/astra.py","fix":"evidence_digest hashes every tree offered to Astra.","id":"P13S-B6","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Astra freshness omits offered evidence","verdict":"Real"}
{"file":"03-pipelines/verify/decisions.py","fix":"digest_for binds id, rubric, what, sorted who and files.","id":"P13S-B7","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Approval digest omits the approved statement","verdict":"Real"}
{"file":"03-pipelines/verify/daylib.py","fix":"capmeasure.py measures safe zone, font, contrast and onset from the final.","id":"P13S-B8","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"QC trusts producer pass fields","verdict":"Real"}
{"file":"03-pipelines/verify/checklib.py","fix":"_judge_from_ballot validates six dimensions, bounds, forced ranking and citations; pack authenticated by ledger.","id":"P13S-B9","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Ballot recomputation skips schema","verdict":"Real"}
{"file":"03-pipelines/verify/checklib.py","fix":"panel_part(examples=) needs the newest pack whose candidate digest equals each shipped asset; C2, C4, G1, G2 pass examples.","id":"P13S-B10","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Panel not tied to the delivered example","verdict":"Real"}
{"file":"08-audit/checks/HG5.py","fix":"HG5 counts .md as postable; it now fails honestly on 07-outputs/acceptance-01/week (no rights.json).","id":"P13S-B11","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Rights inventory excludes Markdown","verdict":"Real"}
{"file":"08-audit/checks/HG8.py","fix":"HG8 runs a second pass with Ctx.nocache and an empty A and compares.","id":"P13S-B12","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"HG8 empty rebuild inferred from refreshed records","verdict":"Real"}
{"file":"03-pipelines/verify/astra.py","fix":"scrub_transcript uses secrets_scan.redact; ctx.redact_argv hides the value after a credential flag.","id":"P13S-B13","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Transcript scrubbing omits assigned secrets; Cmd.record keeps --password value","verdict":"Real"}
{"file":"03-pipelines/verify/findings.py","fix":"Duplicate disposition ids become open BLOCK rows; counts are of distinct ids.","id":"P13S-B14","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Reconciliation compares counts","verdict":"Real"}
{"file":"08-audit/checks/HG4.py","fix":"HG4 parses the pilot receipts and fails on a connection to an address a denied host resolved to; it is red now.","id":"P13S-B15","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"HG4 ignores pilot network evidence","verdict":"Real"}
{"file":"03-pipelines/verify/runner.py","fix":"flock on 08-audit/verify/run.lock; the CLI exits 2.","id":"P13S-W1","package":"P13S","severity":"WARN","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"No run-wide lock","verdict":"Real"}
{"file":"03-pipelines/verify/decisions.py","fix":"post_card passes envsafe.tool_env().","id":"P13S-W2","package":"P13S","severity":"WARN","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"post_card inherits the environment","verdict":"Real"}
{"file":"08-audit/checks/I4.py","fix":"ctx.sha on scorecard, transcripts, receipts; ctx.art on the comparison; index lists A/checks/*.md.","id":"P13S-W3","package":"P13S","severity":"WARN","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"I4 reads evidence outside tracking","verdict":"Real"}
{"file":"03-pipelines/verify/tests/test_verify.py","fix":"89 tests: run_all on an isolated root, run lock, CLI exit codes, external approvals.","id":"P13S-W4","package":"P13S","severity":"WARN","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"No run_all or CLI tests","verdict":"Real"}
03-pipelines/verify/astra.py
03-pipelines/verify/ctx.py
03-pipelines/verify/checklib.py
03-pipelines/verify/capmeasure.py
03-pipelines/verify/cli.py
03-pipelines/verify/__init__.py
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
08-audit/checks/reviews/transcripts/round1-core-a.exit
08-audit/checks/reviews/transcripts/round1-FG.exit
08-audit/checks/reviews/transcripts/r2-FG.md
08-audit/checks/reviews/transcripts/audit-carbon-FG.exit
08-audit/checks/reviews/transcripts/P11-sol.exit
08-audit/checks/reviews/transcripts/audit-grok-C.exit
08-audit/checks/reviews/transcripts/audit-grok-HGb.md
08-audit/checks/reviews/transcripts/audit-deepseek-E.exit
08-audit/checks/reviews/transcripts/audit-grok-A.md
08-audit/checks/reviews/transcripts/audit-deepseek-C.md
08-audit/checks/reviews/transcripts/round1-E.md
08-audit/checks/reviews/transcripts/audit-carbon-FG.md
08-audit/checks/reviews/transcripts/confirm-A.exit
08-audit/checks/reviews/transcripts/confirm-JK.exit
08-audit/checks/reviews/transcripts/round1-A.md
08-audit/checks/reviews/transcripts/round1-core-a.md
08-audit/checks/reviews/transcripts/audit-grok-E.md
08-audit/checks/reviews/transcripts/confirm-core.exit
08-audit/checks/reviews/transcripts/audit-deepseek-HGa.exit
08-audit/checks/reviews/transcripts/confirm-JK.md
08-audit/checks/reviews/transcripts/audit-grok-D.md
08-audit/checks/reviews/transcripts/audit-deepseek-JK.exit
08-audit/checks/reviews/transcripts/confirm-HGa.md
08-audit/checks/reviews/transcripts/audit-deepseek-D.exit
08-audit/checks/reviews/transcripts/confirm-HGa.exit
08-audit/checks/reviews/transcripts/audit-grok-B.exit
08-audit/checks/reviews/transcripts/audit-carbon-HI.exit
08-audit/checks/reviews/transcripts/audit-deepseek-B.md
08-audit/checks/reviews/transcripts/round1-D.md
08-audit/checks/reviews/transcripts/round1-HI.exit
08-audit/checks/reviews/transcripts/r2-D.md
08-audit/checks/reviews/transcripts/audit-deepseek-core-a.md
08-audit/checks/reviews/transcripts/audit-grok-HGb.exit
08-audit/checks/reviews/transcripts/audit-grok-FG.exit
08-audit/checks/reviews/transcripts/audit-grok-core-b.exit
08-audit/checks/reviews/transcripts/confirm-D.md
08-audit/checks/reviews/transcripts/audit-carbon-core-a.md
08-audit/checks/reviews/transcripts/audit-carbon-HGa.exit
08-audit/checks/reviews/transcripts/audit-carbon-core-b.exit
08-audit/checks/reviews/transcripts/audit-grok-core-b.md
08-audit/checks/reviews/transcripts/audit-carbon-A.exit
08-audit/checks/reviews/transcripts/P11-sol.md
08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md
08-audit/checks/reviews/transcripts/audit-grok-E.exit
08-audit/checks/reviews/transcripts/audit-deepseek-C.exit
08-audit/checks/reviews/transcripts/audit-carbon-D.md
08-audit/checks/reviews/transcripts/confirm-FG.md
08-audit/checks/reviews/transcripts/round1-A.exit
08-audit/checks/reviews/transcripts/r2-HGb.md
08-audit/checks/reviews/transcripts/audit-deepseek-B.exit
08-audit/checks/reviews/transcripts/round1-HI.md
08-audit/checks/reviews/transcripts/audit-deepseek-HI.md
08-audit/checks/reviews/transcripts/audit-carbon-JK.md
08-audit/checks/reviews/transcripts/r2-A.md
08-audit/checks/reviews/transcripts/confirm-A.md
08-audit/checks/reviews/transcripts/audit-grok-D.exit
08-audit/checks/reviews/transcripts/audit-carbon-E.md
08-audit/checks/reviews/transcripts/round1-HGb.exit
08-audit/checks/reviews/transcripts/audit-grok-HI.md
08-audit/checks/reviews/transcripts/audit-carbon-HGa.md
08-audit/checks/reviews/transcripts/r2-JK.md
08-audit/checks/reviews/transcripts/r2-E.md
08-audit/checks/reviews/transcripts/audit-grok-HI.exit
08-audit/checks/reviews/transcripts/audit-carbon-A.md
08-audit/checks/reviews/transcripts/confirm-E.md
08-audit/checks/reviews/transcripts/audit-deepseek-core-b.exit
08-audit/checks/reviews/transcripts/round1-HGa.md
08-audit/checks/reviews/transcripts/r2-HGa.md
08-audit/checks/reviews/transcripts/round1-HGa.exit
08-audit/checks/reviews/transcripts/confirm-core.md
08-audit/checks/reviews/transcripts/r2-B.md
08-audit/checks/reviews/transcripts/confirm-B.md
08-audit/checks/reviews/transcripts/audit-deepseek-core-a.exit
08-audit/checks/reviews/transcripts/confirm-E.exit
08-audit/checks/reviews/transcripts/round1-C.exit
08-audit/checks/reviews/transcripts/audit-carbon-HGb.md
08-audit/checks/reviews/transcripts/audit-deepseek-A.exit
08-audit/checks/reviews/transcripts/audit-carbon-B.md
08-audit/checks/reviews/transcripts/audit-carbon-C.exit
08-audit/checks/reviews/transcripts/round1-HGb.md
08-audit/checks/reviews/transcripts/audit-carbon-core-a.exit
08-audit/checks/reviews/transcripts/audit-carbon-B.exit
08-audit/checks/reviews/transcripts/audit-grok-JK.exit
08-audit/checks/reviews/transcripts/audit-deepseek-core-b.md
08-audit/checks/reviews/transcripts/audit-carbon-C.md
08-audit/checks/reviews/transcripts/round1-JK.md
08-audit/checks/reviews/transcripts/audit-deepseek-JK.md
08-audit/checks/reviews/transcripts/audit-carbon-HI.md
08-audit/checks/reviews/transcripts/audit-carbon-core-b.md
08-audit/checks/reviews/transcripts/round1-B.exit
08-audit/checks/reviews/transcripts/audit-grok-core-a.md
08-audit/checks/reviews/transcripts/confirm-D.exit
08-audit/checks/reviews/transcripts/r2-C.md
08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md
08-audit/checks/reviews/transcripts/audit-grok-HGa.exit
08-audit/checks/reviews/transcripts/confirm-C.md
08-audit/checks/reviews/transcripts/r2-HI.md
08-audit/checks/reviews/transcripts/audit-grok-core-a.exit
08-audit/checks/reviews/transcripts/audit-carbon-HGb.exit
08-audit/checks/reviews/transcripts/audit-grok-JK.md
08-audit/checks/reviews/transcripts/round1-E.exit
08-audit/checks/reviews/transcripts/confirm-HI.exit
08-audit/checks/reviews/transcripts/r2-core.md
08-audit/checks/reviews/transcripts/audit-grok-A.exit
08-audit/checks/reviews/transcripts/confirm-HGb.exit
08-audit/checks/reviews/transcripts/audit-grok-FG.md
08-audit/checks/reviews/transcripts/audit-carbon-E.exit
08-audit/checks/reviews/transcripts/round1-C.md
08-audit/checks/reviews/transcripts/audit-deepseek-E.md
08-audit/checks/reviews/transcripts/confirm-HGb.md
08-audit/checks/reviews/transcripts/audit-deepseek-HGb.exit
08-audit/checks/reviews/transcripts/confirm-C.exit
08-audit/checks/reviews/transcripts/audit-deepseek-A.md
08-audit/checks/reviews/transcripts/audit-grok-C.md
08-audit/checks/reviews/transcripts/round1-FG.md
08-audit/checks/reviews/transcripts/audit-deepseek-FG.md
08-audit/checks/reviews/transcripts/audit-deepseek-FG.exit
08-audit/checks/reviews/transcripts/audit-deepseek-HI.exit
08-audit/checks/reviews/transcripts/confirm-B.exit
08-audit/checks/reviews/transcripts/confirm-HI.md
08-audit/checks/reviews/transcripts/audit-grok-HGa.md
08-audit/checks/reviews/transcripts/round1-JK.exit
08-audit/checks/reviews/transcripts/audit-grok-B.md
08-audit/checks/reviews/transcripts/audit-carbon-JK.exit
08-audit/checks/reviews/transcripts/round1-core-b.exit
08-audit/checks/reviews/transcripts/audit-carbon-D.exit
08-audit/checks/reviews/transcripts/confirm-FG.exit
08-audit/checks/reviews/transcripts/round1-B.md
08-audit/checks/reviews/transcripts/round1-core-b.md
08-audit/checks/reviews/transcripts/audit-deepseek-D.md
08-audit/checks/reviews/transcripts/round1-D.exit

exec
/bin/zsh -lc 'cat 01-plan/RUBRIC.md; nl -ba 08-audit/checks/A1.py; nl -ba 08-audit/checks/A2.py; nl -ba 08-audit/checks/A3.py; nl -ba 08-audit/checks/A4.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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
     1	"""A1: engine doctor exits 0, versions match the pin file, tone-map answered, golden render diff run.
     2	
     3	Doctor's own report is checked, and every fact it reports is measured again here: each pinned CLI is run
     4	directly, the whisper model is re-hashed, the tone-map filter chain is re-run, and HyperFrames renders the
     5	golden project again in a temp dir and diffs it against the golden render.
     6	"""
     7	import glob
     8	import os
     9	import re
    10	import shutil
    11	
    12	from _lib.versions import satisfies
    13	from verify import checklib
    14	
    15	REQUIRED = {"hyperframes": "0.9.70", "ffmpeg": "9.0.2", "ffprobe": "9.0.2", "whisper-cli": "1.9.5_2", "higgsfield": "1.2.2"}
    16	_END = r"(?![\w.\-+])"          # a version must end here: 9.0.2 does not match 9.0.2.1 or 9.0.2_1
    17	PROBES = {                       # independent probes: argv and a regex owned by this check, not by the lock
    18	    "hyperframes": (["npx", "--yes", "hyperframes@0.9.70", "--version"], r"^\s*(\d+\.\d+\.\d+)" + _END),
    19	    "ffmpeg": (["ffmpeg", "-version"], r"ffmpeg version (\d+\.\d+(?:\.\d+)?)" + _END),
    20	    "ffprobe": (["ffprobe", "-version"], r"ffprobe version (\d+\.\d+(?:\.\d+)?)" + _END),
    21	    "higgsfield": (["higgsfield", "--version"], r"higgsfield (\d+\.\d+\.\d+)" + _END),
    22	    "claude": (["claude", "--version"], r"^\s*(\d+\.\d+\.\d+)" + _END),
    23	    "codex": (["codex", "--version"], r"codex-cli (\d+\.\d+\.\d+)" + _END),
    24	    "agy": (["agy", "--version"], r"^\s*(\d+\.\d+\.\d+)" + _END),
    25	}
    26	GOLDEN = ("03-pipelines", "doctor", "golden")
    27	TONEMAP_CHAINS = (
    28	    "zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p",
    29	    "libplacebo=tonemapping=bt.2390:colorspace=bt709:color_primaries=bt709:color_trc=bt709:format=yuv420p",
    30	)
    31	
    32	
    33	def _probe(ctx, name):
    34	    argv, rx = PROBES[name]
    35	    r = ctx.sh(argv, timeout=120)
    36	    m = re.search(rx, r.out, re.M)
    37	    return r, (m.group(1) if m else None)
    38	
    39	
    40	def run(ctx):
    41	    lock = ctx.json("02-stack/versions.lock.json", {})
    42	    tools = lock.get("tools", {}) if isinstance(lock, dict) else {}
    43	    d = ctx.engine("doctor", "--json", timeout=600)
    44	    try:
    45	        doc = d.json()
    46	    except ValueError:
    47	        return ctx.failed("engine doctor printed no JSON", blocker=f"exit {d.rc}: {d.out[-200:]}")
    48	    if not isinstance(doc, dict):
    49	        return ctx.failed("engine doctor JSON is not an object", blocker=f"exit {d.rc}")
    50	    ver = doc.get("versions") or {}
    51	    checks = [c for c in (doc.get("checks") or []) if isinstance(c, dict)]
    52	    parts = [("doctor exit 0", d.ok, f"exit {d.rc}"), ("doctor ok flag", doc.get("ok") is True, f"failed: {doc.get('failed')}")]
    53	
    54	    # pins: the rubric's versions are in the lock; doctor reports them; a direct probe here agrees
    55	    for t in list(REQUIRED) + ["claude", "codex", "agy"]:
    56	        spec = tools.get(t) or {}
    57	        pin, policy = spec.get("version"), spec.get("policy")
    58	        if t in REQUIRED:
    59	            parts.append((f"{t} pin is {REQUIRED[t]}", pin == REQUIRED[t] and policy == "exact", f"lock says {pin} ({policy})"))
    60	        else:
    61	            parts.append((f"{t} is pinned", bool(pin) and policy in ("exact", "prefix", "min"), f"lock says {pin} ({policy})"))
    62	        got = ver.get(t) or {}
    63	        rep = got.get("installed")
    64	        rep_ok = bool(pin) and isinstance(rep, str) and policy in ("exact", "prefix", "min") and satisfies(rep, pin, policy)
    65	        parts.append((f"doctor: {t} installed meets the pin", rep_ok and got.get("ok") is True, f"doctor says {rep}, pin {pin} ({policy})"))
    66	        if t == "whisper-cli":
    67	            exe = shutil.which("whisper-cli", path=ctx._env().get("PATH"))
    68	            real = os.path.realpath(exe) if exe else ""
    69	            m = re.search(r"whisper\.cpp/([^/]+)/", real)
    70	            mine = m.group(1) if m else None
    71	            how = real or "whisper-cli not on PATH"
    72	        else:
    73	            r, mine = _probe(ctx, t)
    74	            how = f"exit {r.rc}" if not r.ok else ""
    75	            if not r.ok:
    76	                mine = None
    77	        here_ok = bool(pin) and mine is not None and policy in ("exact", "prefix", "min") and satisfies(mine, pin, policy)
    78	        parts.append((f"{t} version read here meets the pin", here_ok and (mine == rep),
    79	                      f"read {mine}, doctor {rep}, pin {pin} ({policy}) {how}".strip()))
    80	
    81	    # whisper large-v3-turbo model: found on disk and re-hashed against the lock
    82	    files = (tools.get("whisper-cli") or {}).get("files") or []
    83	    model = next((f for f in files if isinstance(f, dict)
    84	                  and "large_v3_turbo" in (str(f.get("name", "")) + str(f.get("glob", ""))).replace("-", "_")), None)
    85	    if model is None or not model.get("sha256") or not model.get("glob"):
    86	        parts.append(("whisper large-v3-turbo model pinned with a SHA-256", False, f"lock files: {files}"[:160]))
    87	    else:
    88	        hits = sorted(glob.glob(os.path.expanduser(str(model["glob"]))))
    89	        if not hits:
    90	            parts.append(("whisper large-v3-turbo model on disk matches its pinned SHA-256", False, f"no file at {model['glob']}"))
    91	        else:
    92	            h = ctx.sha(hits[0])
    93	            size = os.path.getsize(hits[0])
    94	            parts.append(("whisper large-v3-turbo model on disk matches its pinned SHA-256",
    95	                          h == model["sha256"] and size == model.get("bytes"),
    96	                          f"{os.path.basename(hits[0])}: sha {str(h)[:12]} vs {str(model['sha256'])[:12]}, {size} bytes"))
    97	
    98	    # tone-map: doctor answers yes or no in a named check, and a real filter run here gives the same answer
    99	    tm = next((c for c in checks if c.get("name") == "tone-map"), None)
   100	    ans = (tm or {}).get("answer")
   101	    parts.append(("doctor runs a tone-map check that answers yes or no",
   102	                  tm is not None and ans in ("yes", "no") and doc.get("tone_map_supported") == ans,
   103	                  f"check answer {ans}, summary {doc.get('tone_map_supported')}"))
   104	    mine = "no"
   105	    for vf in TONEMAP_CHAINS:
   106	        r = ctx.sh(["ffmpeg", "-hide_banner", "-v", "error", "-f", "lavfi", "-i", "color=c=gray:s=64x64:d=0.2,format=yuv420p10le",
   107	                    "-vf", vf, "-frames:v", "1", "-f", "null", "-"], timeout=60)
   108	        if r.ok:
   109	            mine = "yes"
   110	            break
   111	    parts.append(("tone-map answer agrees with a filter run here", ans == mine, f"doctor {ans}, measured {mine}"))
   112	
   113	    # golden render diff: doctor ran it, and it is run again here in a temp dir
   114	    g = next((c for c in checks if c.get("name") == "hyperframes-golden-diff"), {})
   115	    gss = g.get("ssim") or {}
   116	    parts.append(("doctor ran hyperframes diff against the golden render",
   117	                  g.get("status") == "ok" and isinstance(gss.get("frames"), int) and gss["frames"] > 0, str(g.get("detail"))[:120]))
   118	    parts.append(_golden_here(ctx))
   119	    ctx.art("02-stack/versions.lock.json")
   120	    return ctx.all_of(parts)
   121	
   122	
   123	def _golden_here(ctx):
   124	    name = "hyperframes diff run here: a fresh render of the golden project matches the golden render"
   125	    src = ctx.root.joinpath(*GOLDEN)
   126	    golden = src / "golden.mp4"
   127	    if not golden.is_file():
   128	        return (name, False, f"missing {ctx.rel(golden)}")
   129	    ctx.sha(golden)
   130	    tmp = checklib.tempdir("a1-golden-")
   131	    try:
   132	        proj = tmp / "golden"
   133	        shutil.copytree(src, proj, ignore=shutil.ignore_patterns(".hyperframes", "*.mp4", "renders"))
   134	        fresh = tmp / "fresh.mp4"
   135	        r = ctx.sh(["npx", "--yes", "hyperframes@0.9.70", "render", "--quality", "draft", "--fps", "30", "--workers", "1",
   136	                    "--quiet", "-o", str(fresh), str(proj)], timeout=240, cwd=tmp, cache=False)
   137	        if not r.ok or not fresh.is_file():
   138	            return (name, False, f"render exit {r.rc}: {r.out.strip()[-120:]}")
   139	        dd = ctx.sh(["npx", "--yes", "hyperframes@0.9.70", "diff", str(golden), str(fresh), "--json", "--out", str(tmp / "diff")],
   140	                    timeout=240, cwd=tmp, cache=False)
   141	        try:
   142	            rep = dd.json()
   143	        except ValueError:
   144	            return (name, False, f"diff exit {dd.rc}, no JSON: {dd.out.strip()[-120:]}")
   145	        if not isinstance(rep, dict):
   146	            return (name, False, f"diff exit {dd.rc}, JSON is not an object")
   147	        ss = rep.get("ssim") or {}
   148	        frames = ss.get("frames")
   149	        ok = dd.ok and rep.get("pass") is True and rep.get("ok", True) is not False and isinstance(frames, int) and frames > 0
   150	        return (name, ok, f"exit {dd.rc}, pass {rep.get('pass')}, ssim min {ss.get('min')} over {frames} frames")
   151	    finally:
   152	        checklib.rmtree(tmp)
     1	"""A2: JSONL tables with schema validation; rebuild equal; concurrent writers; torn tail; idempotency; rehearsal excluded."""
     2	import base64
     3	import json
     4	import re
     5	import shutil
     6	import sqlite3
     7	import subprocess
     8	import sys
     9	
    10	from _lib import schema
    11	from _lib.data import Store
    12	from verify import checklib
    13	
    14	
    15	def run(ctx):
    16	    parts = []
    17	    spec = ctx.text("01-plan/SPEC.md")
    18	    i = spec.find("### 3.5")
    19	    sentence = spec[i:i + 2500]
    20	    m = re.search(r"Tables:(.*?)\. The DDL", sentence, re.S)
    21	    named = re.findall(r"`([a-z_]+)`", m.group(1)) if m else []
    22	    parts.append(("SPEC 3.5 names the table list (24 or more)", len(named) >= 24, f"{len(named)} named"))
    23	    missing = [t for t in named if t not in schema.TABLES]
    24	    parts.append(("every SPEC table has a schema", not missing, f"missing {missing}"))
    25	    nofile = [t for t in named if not ctx.exists(f"data/{t}.jsonl")]
    26	    parts.append(("every table has a JSONL file in data/", not nofile, f"no file for {nofile}"))
    27	    weak = [t for t in named if t in schema.TABLES and not schema.validate(t, {})]
    28	    parts.append(("every SPEC table's schema refuses an empty row", not weak, f"accepts {{}}: {weak}"))
    29	    # rebuild in a temp copy of data/ (no engine.sqlite), then count the JSONL and the new SQLite ourselves
    30	    parts += _rebuild_parts(ctx)
    31	    sc = ctx.engine("db", "scan", cache=False)
    32	    parts.append(("engine db scan: no torn or invalid line in the live tables", sc.ok,
    33	                  sc.out.strip().splitlines()[-1][:120] if sc.out.strip() else f"exit {sc.rc}"))
    34	    # planted tests in a throwaway engine root; every outcome is read back from the bytes on disk
    35	    tmp = checklib.tempdir("a2-")
    36	    try:
    37	        st = Store(tmp)
    38	        st.ensure_files()
    39	        path = st.table_path("creators")
    40	        worker = ctx.root / "03-pipelines" / "_lib" / "tests" / "_worker.py"
    41	        n, per = 4, 25
    42	        procs = [subprocess.Popen([sys.executable, str(worker), str(tmp), "creators", f"w{k}", str(per)], stdout=subprocess.DEVNULL,
    43	                                  stderr=subprocess.DEVNULL, stdin=subprocess.DEVNULL) for k in range(n)]
    44	        rcs = [p.wait(timeout=120) for p in procs]
    45	        rows, bad, torn = _file_rows(path, "creators", False)
    46	        want = {f"w{k}-{i}" for k in range(n) for i in range(per)}
    47	        got = [r.get("handle") for r in rows]
    48	        parts.append(("4 concurrent writers: every row landed once", all(r == 0 for r in rcs) and len(got) == len(want) and set(got) == want
    49	                      and len({r.get("id") for r in rows}) == len(rows), f"{len(got)} rows, {len(set(got) & want)} of {len(want)} distinct, exits {rcs}"))
    50	        parts.append(("4 concurrent writers: no torn or invalid row on disk", not bad and not torn, f"bad {bad[:2]}, torn tail {torn}"))
    51	        procs = [subprocess.Popen([sys.executable, str(worker), str(tmp), "creators", f"s{k}", "10", "shared"], stdout=subprocess.DEVNULL,
    52	                                  stderr=subprocess.DEVNULL, stdin=subprocess.DEVNULL) for k in range(3)]
    53	        rcs = [p.wait(timeout=120) for p in procs]
    54	        rows, bad, torn = _file_rows(path, "creators", False)
    55	        keys = [r.get("idempotency_key") for r in rows if str(r.get("idempotency_key", "")).startswith("shared-")]
    56	        parts.append(("3 concurrent writers with shared keys: each key lands once", all(r == 0 for r in rcs) and sorted(keys) == sorted(f"shared-{i}" for i in range(10))
    57	                      and len(rows) == len(want) + 10 and not bad and not torn, f"{len(keys)} shared-key rows, {len(rows)} rows, exits {rcs}"))
    58	        # idempotency: the same key from two Store instances (no shared memory) must leave one line on disk
    59	        row = {"platform": "youtube", "handle": "dup", "url": "https://example.test/dup", "added_by": "t", "status": "proposed",
    60	               "source_url": "https://example.test/dup", "rights_note": "test row"}
    61	        a = st.append("creators", dict(row), idempotency_key="same-key")
    62	        b = Store(tmp).append("creators", dict(row), idempotency_key="same-key")
    63	        c2 = Store(tmp).append("creators", dict(row), idempotency_key="same-key")
    64	        rows, bad, torn = _file_rows(path, "creators", False)
    65	        same = [r for r in rows if r.get("idempotency_key") == "same-key"]
    66	        parts.append(("a repeated idempotency key writes once", a.written and not b.written and not c2.written and len(same) == 1 and not bad,
    67	                      f"{len(same)} line(s) with the key on disk; written {a.written}/{b.written}/{c2.written}"))
    68	        before = len(rows)
    69	        with open(path, "ab") as f:
    70	            f.write(b'{"id": "torn-row", "platform": "youtu')            # a torn last record, no newline
    71	        torn = st.scan("creators")
    72	        parts.append(("a planted torn last record is detected", not torn.ok and torn.torn_tail, str(torn)[:120]))
    73	        c = Store(tmp).append("creators", dict(row, handle="after"), idempotency_key="after-key")
    74	        raw = path.read_bytes()
    75	        rows, bad, torn_after = _file_rows(path, "creators", False)
    76	        q = [e for e in Store(tmp).quarantined("creators") if b"torn-row" in base64.b64decode(e.get("raw_b64") or "")]
    77	        parts.append(("the next append quarantines the torn record and writes cleanly",
    78	                      c.written and len(q) == 1 and b"torn-row" not in raw and raw.endswith(b"\n") and not bad and not torn_after
    79	                      and len(rows) == before + 1 and rows[-1].get("handle") == "after",
    80	                      f"quarantine holds the torn bytes {len(q)}x; live rows {before} -> {len(rows)}"))
    81	        parts.append(("a bad row is refused by the schema and not written", _refused(st, path), "creators row without source_url"))
    82	        live_before = path.read_bytes()
    83	        rp = st.table_path("creators", True)
    84	        reh_before = rp.read_bytes() if rp.is_file() else b""
    85	        st.append("creators", dict(row, handle="reh"), rehearsal=True, idempotency_key="reh-1")
    86	        reh_rows, reh_bad, _ = _file_rows(rp, "creators", True)
    87	        new_reh = [r for r in reh_rows if r.get("handle") == "reh"]
    88	        parts.append(("rehearsal rows sit in data/_rehearsal and stay out of live totals",
    89	                      path.read_bytes() == live_before and len(new_reh) == 1 and new_reh[0].get("rehearsal") is True and not reh_bad
    90	                      and rp.read_bytes().startswith(reh_before) and st.count("creators", rehearsal=False) == len(rows),
    91	                      f"live file unchanged {path.read_bytes() == live_before}; rehearsal file holds {len(new_reh)} 'reh' row(s)"))
    92	    finally:
    93	        checklib.rmtree(tmp)
    94	    return ctx.all_of(parts)
    95	
    96	
    97	def _file_rows(path, table, rehearsal):
    98	    """Read a JSONL file from bytes: (valid rows, bad lines, torn tail). A live row must not carry the rehearsal flag
    99	    and a rehearsal row must carry it."""
   100	    if not path.is_file():
   101	        return [], [], False
   102	    data = path.read_bytes()
   103	    lines = data.split(b"\n")
   104	    rows, bad = [], []
   105	    for n, raw in enumerate(lines[:-1], 1):
   106	        if not raw.strip():
   107	            continue
   108	        try:
   109	            r = json.loads(raw.decode("utf-8"))
   110	        except (UnicodeDecodeError, ValueError):
   111	            bad.append((n, "not JSON"))
   112	            continue
   113	        if not isinstance(r, dict):
   114	            bad.append((n, "not an object"))
   115	            continue
   116	        errs = schema.validate(table, r)
   117	        if errs:
   118	            bad.append((n, errs[0]))
   119	        elif bool(r.get("rehearsal")) != rehearsal:
   120	            bad.append((n, "rehearsal flag does not match the folder"))
   121	        else:
   122	            rows.append(r)
   123	    return rows, bad, bool(lines[-1])
   124	
   125	
   126	def _rebuild_parts(ctx):
   127	    src = ctx.root / "data"
   128	    tmp = checklib.tempdir("a2-rebuild-")
   129	    out = []
   130	    try:
   131	        (tmp / "data" / "_rehearsal").mkdir(parents=True)
   132	        want, bad = {}, []
   133	        for t in schema.TABLE_NAMES:
   134	            counts = {}
   135	            for flag, sub in ((False, ""), (True, "_rehearsal")):
   136	                f = src / sub / f"{t}.jsonl"
   137	                if f.is_file():
   138	                    shutil.copy2(f, tmp / "data" / sub / f"{t}.jsonl")
   139	                rows, b, torn = _file_rows(f, t, flag)
   140	                counts["rehearsal" if flag else "live"] = len(rows)
   141	                bad += [f"{sub + '/' if sub else ''}{t}.jsonl:{n} {why}" for n, why in b]
   142	                if torn:
   143	                    bad.append(f"{sub + '/' if sub else ''}{t}.jsonl: torn tail")
   144	            want[t] = counts
   145	        out.append(("every live and rehearsal JSONL line parses and validates (read here)", not bad, "; ".join(bad[:3]) or "clean"))
   146	        reh_total = sum(c["rehearsal"] for c in want.values())
   147	        out.append(("rehearsal rows exist in data/_rehearsal", reh_total > 0, f"{reh_total} rehearsal rows"))
   148	        r = ctx.sh([str(ctx.root / "bin" / "engine"), "--root", str(tmp), "db", "rebuild"], timeout=300, cache=False,
   149	                   env={"ZS_ENGINE_ROOT": str(tmp)})
   150	        db = tmp / "data" / "engine.sqlite"
   151	        if not r.ok or not db.is_file():
   152	            out.append(("engine db rebuild recreates engine.sqlite from JSONL", False, f"exit {r.rc}: {r.out.strip()[-120:]}"))
   153	            return out
   154	        con = sqlite3.connect(f"file:{db}?mode=ro", uri=True)
   155	        try:
   156	            diffs = []
   157	            for t, c in want.items():
   158	                live = con.execute(f'SELECT COUNT(*) FROM "{t}" WHERE rehearsal = 0').fetchone()[0]
   159	                reh = con.execute(f'SELECT COUNT(*) FROM "{t}" WHERE rehearsal = 1').fetchone()[0]
   160	                if (live, reh) != (c["live"], c["rehearsal"]):
   161	                    diffs.append(f"{t}: jsonl {c['live']}/{c['rehearsal']} sqlite {live}/{reh}")
   162	        except sqlite3.Error as exc:
   163	            diffs = [f"sqlite: {exc}"]
   164	        finally:
   165	            con.close()
   166	        total = sum(c["live"] for c in want.values())
   167	        out.append(("engine db rebuild recreates engine.sqlite with equal live and rehearsal counts", not diffs,
   168	                    "; ".join(diffs[:3]) or f"{len(want)} tables, {total} live and {reh_total} rehearsal rows"))
   169	    finally:
   170	        checklib.rmtree(tmp)
   171	    return out
   172	
   173	
   174	def _refused(st, path):
   175	    before = path.read_bytes()
   176	    try:
   177	        st.append("creators", {"platform": "youtube", "handle": "x"})
   178	    except schema.ValidationError as exc:
   179	        return path.read_bytes() == before and any("source_url" in e for e in exc.errors)
   180	    except Exception:
   181	        return False
   182	    return False
     1	"""A3: every run folder has a manifest; re-hashing matches; an edited file fails; O/manifest.json and the index agree."""
     2	import os
     3	import re
     4	import shutil
     5	from pathlib import Path
     6	
     7	from _lib.hashing import sha256_json
     8	from verify import checklib, index as idx
     9	
    10	
    11	HEX64 = re.compile(r"[0-9a-f]{64}")
    12	RIGHTS_TEXT = ("source", "licence", "scope", "ai_disclosure")
    13	
    14	
    15	def _run_dirs(O):
    16	    """Run folders, listed from the tree (not from the manifests): every top-level folder under O, and every
    17	    v<N> version folder inside one. A top-level folder that only holds v<N> folders is a container."""
    18	    out = []
    19	    if not O.is_dir():
    20	        return out
    21	    for d in sorted(p for p in O.iterdir() if p.is_dir() and not p.name.startswith((".", "_"))):
    22	        vers = sorted(p for p in d.iterdir() if p.is_dir() and re.fullmatch(r"v\d+", p.name))
    23	        if not vers or (d / "manifest.json").exists():
    24	            out.append(d)
    25	        out += vers
    26	    return out
    27	
    28	
    29	def _fields(d):
    30	    bad = []
    31	    for k in ("run_id", "pipeline"):
    32	        if not (isinstance(d.get(k), str) and d[k].strip()):
    33	            bad.append(k)
    34	    for k in ("inputs", "outputs", "models", "higgsfield"):
    35	        if not isinstance(d.get(k), list):
    36	            bad.append(k)
    37	    if not d.get("outputs"):
    38	        bad.append("outputs empty")
    39	    for k in ("prompt_versions", "tools"):
    40	        if not isinstance(d.get(k), (dict, list)):
    41	            bad.append(k)
    42	    if not isinstance(d.get("ai_generated"), bool):
    43	        bad.append("ai_generated")
    44	    r = d.get("rights")
    45	    if not (isinstance(r, dict) and isinstance(r.get("inputs"), list) and r["inputs"]
    46	            and all(isinstance(r.get(k), str) and r[k].strip() for k in RIGHTS_TEXT)):
    47	        bad.append("rights")
    48	    if d.get("content_digest") != sha256_json({k: v for k, v in d.items() if k != "content_digest"}):
    49	        bad.append("content_digest")
    50	    return bad
    51	
    52	
    53	def run(ctx):
    54	    parts = []
    55	    mans = sorted(ctx.O.rglob("manifest.json"))
    56	    pack_mans = [m for m in mans if m.parent != ctx.O]
    57	    runs = _run_dirs(ctx.O)
    58	    no_man = [ctx.rel(d) for d in runs if not (d / "manifest.json").is_file()]
    59	    parts.append(("every run folder under O has manifest.json", bool(runs) and not no_man,
    60	                  f"{len(runs)} run folders, {len(pack_mans)} manifests; none in {no_man[:4]}"))
    61	    index = ctx.json("assets/INDEX.json", {})
    62	    by_id = {a.get("id"): a for a in ((index or {}).get("assets") or []) if isinstance(a, dict)} if isinstance(index, dict) else {}
    63	    bad_keys, bad_hash, checked = [], [], 0
    64	    for m in pack_mans:
    65	        d = ctx.json(m, None)
    66	        if not isinstance(d, dict):
    67	            bad_keys.append(f"{ctx.rel(m)} is not a JSON object")
    68	            continue
    69	        miss = _fields(d)
    70	        if miss:
    71	            bad_keys.append(f"{ctx.rel(m)}: {miss}")
    72	        base = m.parent
    73	        for side in ("inputs", "outputs"):
    74	            for e in d.get(side) if isinstance(d.get(side), list) else []:
    75	                want = e.get("sha256") if isinstance(e, dict) else None
    76	                if not isinstance(want, str) or not HEX64.fullmatch(want):
    77	                    bad_hash.append(f"{ctx.rel(m)}: {side} entry without a SHA-256: {str(e)[:60]}")
    78	                    continue
    79	                if e.get("asset_id"):
    80	                    a = by_id.get(e["asset_id"])
    81	                    f = (ctx.root / a["path"]).resolve() if a and isinstance(a.get("path"), str) else None
    82	                    label = e["asset_id"]
    83	                    if a and a.get("sha256") != want:
    84	                        bad_hash.append(f"{ctx.rel(m)}: {label} index sha256 differs")
    85	                        continue
    86	                else:
    87	                    p = e.get("path")
    88	                    label = p
    89	                    f = (base / p).resolve() if isinstance(p, str) and p.strip() and not p.startswith("/") else None
    90	                if f is None or not f.is_file():
    91	                    bad_hash.append(f"{ctx.rel(m)}: {side} {label} missing")
    92	                    continue
    93	                checked += 1
    94	                if ctx.sha(f) != want:
    95	                    bad_hash.append(f"{ctx.rel(m)}: {label} hash differs")
    96	    parts.append(("every manifest has the required fields, typed and filled, and its digest matches", bool(pack_mans) and not bad_keys,
    97	                  "; ".join(bad_keys[:3]) or f"{len(pack_mans)} manifests"))
    98	    parts.append((f"re-hashing all {checked} listed files matches", bool(pack_mans) and checked > 0 and not bad_hash,
    99	                  "; ".join(bad_hash[:3]) or f"{checked} files re-hashed"))
   100	    fails = []
   101	    for m in pack_mans:
   102	        r = ctx.engine("manifest", "verify", str(m))
   103	        if not r.ok:
   104	            try:
   105	                probs = (r.json() or {}).get("problems") or []
   106	                why = "; ".join(f"{p.get('path') or p.get('asset_id') or p.get('kind')} {p.get('problem')}" for p in probs[:2]
   107	                                if isinstance(p, dict)) or f"exit {r.rc}"
   108	            except (ValueError, AttributeError):
   109	                why = r.out.strip()[-100:] or f"exit {r.rc}"
   110	            fails.append(f"{ctx.rel(m)}: {why}")
   111	    parts.append((f"engine manifest verify on all {len(pack_mans)} manifests", bool(pack_mans) and not fails, "; ".join(fails[:3]) or "all exit 0"))
   112	    parts.append(_planted(ctx, pack_mans))
   113	    # O/manifest.json and review.html: relative path and SHA-256 resolve
   114	    chk = idx.check(ctx.root)
   115	    parts.append(("O/manifest.json and review.html: every link resolves by relative path and SHA-256", chk["ok"],
   116	                  f"{chk['hash_ok']} of {chk['links']} links, bad {chk['bad'][:2]}"))
   117	    ctx.art("07-outputs/acceptance-01/manifest.json", "07-outputs/acceptance-01/review.html")
   118	    return ctx.all_of(parts)
   119	
   120	
   121	def _planted(ctx, pack_mans):
   122	    """Mirror one pack in a temp dir (the victim is a real copy, every other listed file a symlink to the original),
   123	    verify the unchanged copy passes, append one byte to the victim, and require a SHA-256 mismatch naming it."""
   124	    name = "a file edited after the run fails the manifest and is named"
   125	    if not pack_mans:
   126	        return (name, False, "no manifest to test")
   127	    src = next((m for m in pack_mans if m.parent.name == "v1"), pack_mans[0])
   128	    d = ctx.json(src, {})
   129	    base = src.parent.resolve()
   130	    tmp = checklib.tempdir("a3-")
   131	    try:
   132	        tbase = (tmp / "r" / ctx.rel(base)).resolve()
   133	        tbase.mkdir(parents=True)
   134	        tmp_r = tmp.resolve()
   135	        outs = [e for e in d.get("outputs") or [] if isinstance(e, dict) and isinstance(e.get("path"), str)
   136	                and not e["path"].startswith("/") and ".." not in Path(e["path"]).parts and (base / e["path"]).is_file()]
   137	        if not outs:
   138	            return (name, False, "no output inside the pack to edit")
   139	        victim = min(outs, key=lambda e: (base / e["path"]).stat().st_size)["path"]
   140	        for e in (d.get("inputs") or []) + (d.get("outputs") or []):
   141	            if not (isinstance(e, dict) and isinstance(e.get("path"), str)) or e.get("asset_id"):
   142	                continue
   143	            dst = Path(os.path.normpath(tbase / e["path"]))
   144	            if dst.resolve().parent != dst.parent.resolve() or not str(dst).startswith(str(tmp_r) + os.sep):
   145	                return (name, False, f"{e['path']} leaves the temp copy")
   146	            dst.parent.mkdir(parents=True, exist_ok=True)
   147	            if e["path"] == victim:
   148	                shutil.copyfile(base / e["path"], dst)
   149	            elif (base / e["path"]).exists() and not dst.exists():
   150	                dst.symlink_to((base / e["path"]).resolve())
   151	        shutil.copyfile(src, tbase / "manifest.json")
   152	        target = (tbase / victim).resolve()
   153	        if not str(target).startswith(str(tmp_r) + os.sep) or target.is_symlink():
   154	            return (name, False, f"victim {victim} is not inside the temp copy")
   155	        eng = [str(ctx.root / "bin" / "engine"), "--root", str(ctx.root), "manifest", "verify", str(tbase / "manifest.json")]
   156	        v0 = ctx.sh(eng, cache=False)
   157	        target.write_bytes(target.read_bytes() + b" ")
   158	        v = ctx.sh(eng, cache=False)
   159	        try:
   160	            probs = (v.json() or {}).get("problems") or []
   161	        except (ValueError, AttributeError):
   162	            probs = []
   163	        named = [p for p in probs if isinstance(p, dict) and p.get("path") == victim and p.get("problem") == "sha256 mismatch"]
   164	        ok = v0.ok and not v.ok and len(probs) == 1 and len(named) == 1
   165	        return (name, ok, f"unchanged copy exit {v0.rc}; edited exit {v.rc}, {len(probs)} problem(s), names {victim}: {bool(named)}")
   166	    finally:
   167	        checklib.rmtree(tmp)
     1	"""A4: the folder map, indexes, .gitignore and the stack and routing documents."""
     2	import re
     3	import shutil
     4	
     5	from verify import checklib
     6	
     7	
     8	PLACEHOLDER = re.compile(r"<|NN|vN|YYYY|Www|\*")
     9	AV = {".mp4", ".mov", ".m4a", ".wav", ".mp3", ".aac"}
    10	IMAGES = {".png", ".jpg", ".jpeg", ".webp"}
    11	IGNORE_PROBES = {"data/engine.sqlite": "data/engine.sqlite", "assets/raw/": "assets/raw/day-01/x.mp4",
    12	                 "assets/renders/": "assets/renders/x/out.mp4", "04-agents/judges/*/anchors-private/": "04-agents/judges/script/anchors-private/a.json"}
    13	
    14	
    15	def _spec_map(spec):
    16	    """(required paths, runtime paths) parsed from the SPEC 9 code block. Runtime paths are what a pipeline run
    17	    writes (07-outputs/ beyond acceptance-01, data/ state files); placeholders are reduced to their fixed parent."""
    18	    i = spec.find("## 9. Folder map")
    19	    if i < 0:
    20	        return [], []
    21	    blk = spec[i:]
    22	    a = blk.find("```")
    23	    b = blk.find("```", a + 3)
    24	    if a < 0 or b < 0:
    25	        return [], []
    26	    req, runtime = [], []
    27	    for ln in blk[a + 3:b].strip().splitlines():
    28	        m = re.match(r"\$ME/(\S+)\s*(.*)", ln.strip())
    29	        if not m:
    30	            continue
    31	        top = m.group(1)
    32	        req.append(top.rstrip("/"))
    33	        for it in (x.strip() for x in re.split(r",\s*(?![^()]*\))", m.group(2)) if x.strip()):
    34	            ignored = "(ignored)" in it
    35	            it = re.sub(r"\s*\(.*?\)", "", it).strip()
    36	            if not it:
    37	                continue
    38	            path = (top.rstrip("/") + "/" + it).rstrip("/")
    39	            if PLACEHOLDER.search(path):
    40	                path = path[:PLACEHOLDER.search(path).start()].rsplit("/", 1)[0]
    41	            if ignored or (top.startswith("07-outputs") and not path.startswith("07-outputs/acceptance-01")) \
    42	                    or (top.startswith("data") and "." in path.rsplit("/", 1)[-1]):
    43	                runtime.append(path)
    44	            elif path not in req:
    45	                req.append(path)
    46	    return req, runtime
    47	
    48	
    49	def _md_rows(text):
    50	    """Rows of every markdown table whose header has a Fallback column: (cells, fallback cell)."""
    51	    rows, fb = [], None
    52	    for ln in text.splitlines():
    53	        if not ln.strip().startswith("|"):
    54	            fb = None
    55	            continue
    56	        cells = [c.strip() for c in ln.strip().strip("|").split("|")]
    57	        if fb is None:
    58	            low = [c.lower() for c in cells]
    59	            fb = low.index("fallback") if "fallback" in low else -1
    60	            continue
    61	        if fb < 0 or set("".join(cells)) <= set("-: "):
    62	            continue
    63	        rows.append((cells, cells[fb] if fb < len(cells) else ""))
    64	    return rows
    65	
    66	
    67	def _filled(fallback):
    68	    f = fallback.strip().strip("`").lower()
    69	    return bool(f) and f not in ("tbd", "todo", "?", "-", "n/a", "unknown")
    70	
    71	
    72	def run(ctx):
    73	    parts = []
    74	    spec = ctx.text("01-plan/SPEC.md")
    75	    req, runtime = _spec_map(spec)
    76	    miss = [p for p in req if not ctx.path(p).exists()]
    77	    parts.append(("the SPEC 9 folder map exists (parsed from SPEC 9)", len(req) >= 10 and not miss,
    78	                  f"{len(req)} paths, missing {miss}; runtime-only, not required: {[p for p in runtime if not ctx.path(p).exists()]}"))
    79	    for extra in ("08-audit/gate-tests", "08-audit/judge-runs", "data/_rehearsal", "assets/INDEX.json", "README.md"):
    80	        if extra not in req and not ctx.exists(extra):
    81	            parts.append((f"{extra} exists", False, "missing"))
    82	    idxd = ctx.json("assets/INDEX.json", {})
    83	    items = idxd.get("assets") if isinstance(idxd, dict) else idxd
    84	    items = [a for a in items if isinstance(a, dict)] if isinstance(items, list) else []
    85	    ids_ok = bool(items) and all(a.get("id") and isinstance(a.get("sha256"), str) and re.fullmatch(r"[0-9a-f]{64}", a["sha256"])
    86	                                 and isinstance(a.get("path"), str) for a in items) and len({a.get("id") for a in items}) == len(items)
    87	    parts.append(("assets/INDEX.json lists each asset with a unique ID, a path and a SHA-256", ids_ok, f"{len(items)} entries"))
    88	    # re-hash every indexed file here; a missing file fails
    89	    bad, indexed = [], set()
    90	    for a in items:
    91	        f = (ctx.root / str(a.get("path", ""))).resolve()
    92	        if not f.is_file():
    93	            bad.append(f"{a.get('id')}: file missing")
    94	            continue
    95	        indexed.add(str(f))
    96	        if ctx.sha(f) != a.get("sha256"):
    97	            bad.append(f"{a.get('id')}: sha256 differs")
    98	    parts.append(("every indexed asset file is present and re-hashes to its SHA-256", bool(items) and not bad,
    99	                  "; ".join(bad[:3]) or f"{len(items)} re-hashed"))
   100	    # completeness: every generated video or audio file, every audio bed and every still has an index entry
   101	    unindexed = set()
   102	    for sub, kinds in (("generated", AV), ("audio", AV), ("stills", AV | IMAGES)):
   103	        d = ctx.root / "assets" / sub
   104	        if d.is_dir():
   105	            for f in sorted(d.rglob("*")):
   106	                if f.is_file() and f.suffix.lower() in kinds and str(f.resolve()) not in indexed:
   107	                    unindexed.add(f"assets/{sub}/{f.relative_to(d).as_posix()}")
   108	    unindexed = sorted(unindexed)
   109	    parts.append(("every video and audio file in assets/generated and assets/audio, and every still, is indexed", not unindexed,
   110	                  f"{len(unindexed)} not indexed: {unindexed[:3]}"))
   111	    av = ctx.engine("assets", "verify")
   112	    try:
   113	        avd = av.json()
   114	    except ValueError:
   115	        avd = {}
   116	    avd = avd if isinstance(avd, dict) else {}
   117	    parts.append(("engine assets verify agrees: every indexed file hashes right, none missing",
   118	                  av.ok and avd.get("ok") is True and avd.get("missing") == 0 and avd.get("verified") == len(items) > 0,
   119	                  f"verified {avd.get('verified')} of {len(items)}, missing {avd.get('missing')}"))
   120	    readme = ctx.text("README.md")
   121	    no_readme = [a.get("id") for a in items if str(a.get("id")) not in readme or str(a.get("sha256")) not in readme]
   122	    parts.append(("README.md indexes every asset by ID and SHA-256", bool(items) and "assets/INDEX.json" in readme and not no_readme,
   123	                  f"{len(no_readme)} of {len(items)} assets lack their ID or SHA-256 in README.md: {no_readme[:3]}"))
   124	    parts.append(("README.md names the folders and the verify command",
   125	                  all(f in readme for f in ("07-outputs", "08-audit")) and "verify" in readme, f"{len(readme)} chars"))
   126	    parts += _ignore_parts(ctx)
   127	    stack = ctx.text("02-stack/STACK.md")
   128	    routing = ctx.text("04-agents/ROUTING.md")
   129	    rj = ctx.json("04-agents/routing.json", {})
   130	    tools = sorted((ctx.json("02-stack/versions.lock.json", {}) or {}).get("tools", {}) or {})
   131	    srows = _md_rows(stack)
   132	    no_tool = [t for t in tools if not any(_filled(fb) and any(t.lower() in c.lower() or t.replace("-cli", "") in c.lower()
   133	                                                                for c in cells[:-1]) for cells, fb in srows)]
   134	    parts.append(("STACK.md names every pinned tool in a row with a fallback", bool(tools) and not no_tool,
   135	                  f"{len(tools)} tools; no fallback row for {no_tool}"))
   136	    models = (rj.get("models") if isinstance(rj, dict) else None) or {}
   137	    rrows = {cells[0].strip("` "): fb for cells, fb in _md_rows(routing) if cells}
   138	    no_model = []
   139	    for key, mdl in models.items():
   140	        fb = rrows.get(key)
   141	        want = ", ".join(mdl.get("fallback") or []) if isinstance(mdl, dict) else None
   142	        if fb is None or not _filled(fb) or (want and fb.strip() != want) or (want == "" and fb.strip().lower() != "none"):
   143	            no_model.append(f"{key} ({fb!r} vs {want!r})")
   144	    parts.append(("ROUTING.md names every routing.json model with its fallback", bool(models) and not no_model,
   145	                  f"{len(models)} models; wrong or missing: {no_model[:3]}"))
   146	    return ctx.all_of(parts)
   147	
   148	
   149	def _ignore_parts(ctx):
   150	    """Ask git itself, in a temp repo holding only this .gitignore (assets/ is a symlink in the real repo, so git
   151	    refuses paths beneath it there), with global excludes off; then confirm the real repo agrees where it can."""
   152	    out = []
   153	    gi = ctx.path(".gitignore")
   154	    if not gi.is_file():
   155	        return [(".gitignore exists", False, "missing")]
   156	    ctx.sha(gi)
   157	    tmp = checklib.tempdir("a4-git-")
   158	    try:
   159	        shutil.copyfile(gi, tmp / ".gitignore")
   160	        init = ctx.sh(["git", "-c", "init.defaultBranch=main", "init", "-q", str(tmp)], cache=False)
   161	        for rule, probe in IGNORE_PROBES.items():
   162	            r = ctx.sh(["git", "-C", str(tmp), "-c", "core.excludesFile=/dev/null", "check-ignore", "-v", "--no-index", probe], cache=False)
   163	            src = r.out.strip().split("\t", 1)[0]
   164	            pat = src.split(":", 2)[2] if src.count(":") >= 2 else ""
   165	            ok = init.ok and r.rc == 0 and src.startswith(".gitignore:") and not pat.startswith("!")
   166	            out.append((f".gitignore excludes {rule}", ok, f"git check-ignore exit {r.rc}: {src[:80]}"))
   167	    finally:
   168	        checklib.rmtree(tmp)
   169	    for path in ("data/engine.sqlite", "04-agents/judges/script/anchors-private/x.json", "assets"):
   170	        r = ctx.sh(["git", "check-ignore", "-q", path], cache=False)
   171	        t = ctx.sh(["git", "ls-files", "--", path], cache=False)
   172	        out.append((f"the repo ignores {path} and tracks nothing there", r.rc == 0 and t.ok and not t.out.strip(),
   173	                    f"check-ignore exit {r.rc}; tracked {t.out.strip()[:60]}"))
   174	    return out

codex
I’m using the Karpathy review guidelines and fresh verification checks, focusing on score-changing defects that are not already tracked.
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
/bin/zsh -lc 'nl -ba 03-pipelines/verify/ctx.py; nl -ba 03-pipelines/verify/checklib.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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
    30	MAX_KEEP = 64_000_000         # characters of one command's output kept in memory; a longer output fails the command
    31	_BILLED_HOSTS = ("api.anthropic.com", "api.openai.com")
    32	TAIL = 600                    # characters of output stored in the proof record
    33	
    34	_SECRET = re.compile(r"(?i)(xox[a-z]-[A-Za-z0-9-]{10,}|sk-[A-Za-z0-9_-]{16,}|ghp_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}"
    35	                     r"|(?:token|secret|password|api[_-]?key)\s*[=:]\s*\S{8,})")
    36	
    37	
    38	_SECRET_FLAG = re.compile(r"(?i)^--?(?:[a-z0-9]+[-_])*(?:password|passwd|pwd|pass|token|secret|api[-_]?key|apikey|key|auth|authorization|bearer|credential|credentials)$")
    39	
    40	
    41	def redact(text: str) -> str:
    42	    """Remove secret-like text: the shared scanner's redaction (known key shapes, assigned values quoted or not, bearer
    43	    tokens), then this module's own patterns."""
    44	    try:
    45	        from _lib import secrets_scan
    46	        text = secrets_scan.redact(text)
    47	    except Exception:                  # the shared scanner is a bonus layer; the local patterns below always run
    48	        pass
    49	    return _SECRET.sub("[redacted]", text)
    50	
    51	
    52	def redact_argv(argv: list[str]) -> list[str]:
    53	    """A command line for the record: each argument redacted, and the value that follows a credential flag
    54	    (`--password x`; a bare short flag such as `-k` is not treated as a credential) replaced even when it has no secret shape of its own."""
    55	    out: list[str] = []
    56	    hide = False
    57	    for a in argv:
    58	        a = str(a)
    59	        if hide:
    60	            out.append("[redacted]")
    61	            hide = False
    62	            continue
    63	        if _SECRET_FLAG.match(a):
    64	            hide = True
    65	            out.append(redact(a))
    66	            continue
    67	        if "=" in a and _SECRET_FLAG.match(a.split("=", 1)[0]):
    68	            out.append(a.split("=", 1)[0] + "=[redacted]")
    69	            continue
    70	        out.append(redact(a))
    71	    return out
    72	
    73	
    74	@dataclass
    75	class Cmd:
    76	    argv: list[str]
    77	    rc: int
    78	    out: str
    79	    secs: float
    80	    timed_out: bool = False
    81	    stdout: str | None = None     # stdout alone (`out` is stdout then stderr); None when only the combined text exists
    82	    truncated: bool = False
    83	
    84	    @property
    85	    def ok(self) -> bool:
    86	        return self.rc == 0 and not self.timed_out and not self.truncated
    87	
    88	    def record(self) -> dict:
    89	        out = redact(self.out)
    90	        return {"argv": redact_argv(self.argv), "rc": self.rc, "secs": round(self.secs, 1),
    91	                "timed_out": self.timed_out, "truncated": self.truncated, "output_sha256": sha256_bytes(out.encode("utf-8", "replace")),
    92	                "output_tail": out[-TAIL:]}
    93	
    94	    def lines(self) -> list[str]:
    95	        return self.out.splitlines()
    96	
    97	    def json(self) -> Any:
    98	        """The last JSON document in the output (a whole-output document first, then the last line that parses).
    99	        Stdout is tried on its own first, so a warning on stderr does not hide a multi-line JSON document."""
   100	        if self.stdout is not None and self.stdout.strip():
   101	            so = self.stdout.strip()
   102	            try:
   103	                return json.loads(so)
   104	            except ValueError:
   105	                pass
   106	            i = so.find("{")
   107	            if i >= 0:
   108	                try:
   109	                    return json.JSONDecoder().raw_decode(so, i)[0]
   110	                except ValueError:
   111	                    pass
   112	        text = self.out.strip()
   113	        try:
   114	            return json.loads(text)
   115	        except ValueError:
   116	            pass
   117	        start = text.find("\n{")
   118	        while start != -1:
   119	            try:
   120	                return json.loads(text[start + 1:])
   121	            except ValueError:
   122	                start = text.find("\n{", start + 1)
   123	        for ln in reversed(text.splitlines()):
   124	            try:
   125	                return json.loads(ln)
   126	            except ValueError:
   127	                continue
   128	        raise ValueError("no JSON in the command output")
   129	
   130	
   131	class Shared:
   132	    """State shared by every check of one run: the command cache, the file hash cache, the prefetch pool."""
   133	
   134	    def __init__(self, root: Path, run_id: str):
   135	        self.root = root
   136	        self.run_id = run_id
   137	        self._cmds: dict[tuple, Future] = {}
   138	        self._lock = threading.Lock()
   139	        self._shas: dict[tuple, str] = {}         # (path, inode, size, mtime_ns) -> sha256: a changed file is hashed again
   140	        self.pool = ThreadPoolExecutor(max_workers=3, thread_name_prefix="verify-prefetch")
   141	        self.results: dict[str, dict] = {}        # check id -> record, filled by the runner as checks finish
   142	
   143	    def close(self) -> None:
   144	        self.pool.shutdown(wait=False, cancel_futures=True)
   145	
   146	
   147	class Ctx:
   148	    def __init__(self, shared: Shared, rid: str):
   149	        self.shared = shared
   150	        self.rid = rid
   151	        self.root = shared.root
   152	        self.O = self.root / "07-outputs" / ACCEPT
   153	        self.A = self.root / "08-audit" / ACCEPT
   154	        self.commands: list[dict] = []
   155	        self.inputs: dict[str, str] = {}
   156	        self.artefacts: list[str] = []
   157	        self.notes: list[str] = []
   158	        self.parse_errors: list[str] = []          # malformed evidence lines met by `jsonl`; `all_of` fails on any
   159	        self._ran: set[tuple] = set()              # command keys this check already ran: a repeat runs again
   160	        self.nocache = False                       # True: every command of this context runs fresh (a reproducibility pass)
   161	
   162	    # ---- files -------------------------------------------------------------------------------------------
   163	    def path(self, rel: str | Path) -> Path:
   164	        p = Path(rel)
   165	        return p if p.is_absolute() else self.root / p
   166	
   167	    def rel(self, p: str | Path) -> str:
   168	        try:
   169	            return Path(p).resolve().relative_to(self.root.resolve()).as_posix()
   170	        except ValueError:
   171	            return str(p)
   172	
   173	    def exists(self, rel: str | Path) -> bool:
   174	        return self.path(rel).exists()
   175	
   176	    def sha(self, rel: str | Path) -> str | None:
   177	        p = self.path(rel)
   178	        if not p.is_file():
   179	            return None
   180	        try:
   181	            st = p.stat()
   182	        except OSError:
   183	            return None
   184	        key = (str(p.resolve()), st.st_ino, st.st_size, st.st_mtime_ns)
   185	        with self.shared._lock:
   186	            if key in self.shared._shas:
   187	                h = self.shared._shas[key]
   188	                self.inputs[self.rel(p)] = h
   189	                return h
   190	        h = sha256_file(p)
   191	        with self.shared._lock:
   192	            self.shared._shas[key] = h
   193	        self.inputs[self.rel(p)] = h
   194	        return h
   195	
   196	    def json(self, rel: str | Path, default: Any = None) -> Any:
   197	        p = self.path(rel)
   198	        if not p.is_file():
   199	            return default
   200	        self.sha(p)
   201	        try:
   202	            return json.loads(p.read_text(encoding="utf-8"))
   203	        except (OSError, ValueError):
   204	            return default
   205	
   206	    def text(self, rel: str | Path, default: str = "") -> str:
   207	        p = self.path(rel)
   208	        if not p.is_file():
   209	            return default
   210	        self.sha(p)
   211	        return p.read_text(encoding="utf-8", errors="replace")
   212	
   213	    def jsonl(self, rel: str | Path, *, strict: bool = True) -> list[dict]:
   214	        """The JSON object rows of a JSONL file. A non-empty line that does not parse to an object is left out and, when
   215	        `strict`, recorded in `parse_errors`, which fails the check in `all_of` (a torn or planted row cannot hide)."""
   216	        out = []
   217	        for n, ln in enumerate(self.text(rel).splitlines(), 1):
   218	            ln = ln.strip()
   219	            if not ln:
   220	                continue
   221	            try:
   222	                row = json.loads(ln)
   223	            except ValueError:
   224	                row = None
   225	            if isinstance(row, dict):
   226	                out.append(row)
   227	            elif strict:
   228	                self.parse_errors.append(f"{self.rel(self.path(rel))}:{n}: not a JSON object: {redact(ln[:60])}")
   229	        return out
   230	
   231	    def files(self, rel: str, pattern: str = "*") -> list[Path]:
   232	        base = self.path(rel)
   233	        return sorted(p for p in base.glob(pattern) if p.is_file()) if base.is_dir() else []
   234	
   235	    def art(self, *rels: str | Path) -> None:
   236	        for r in rels:
   237	            s = self.rel(r)
   238	            if s not in self.artefacts:
   239	                self.artefacts.append(s)
   240	
   241	    # ---- commands ----------------------------------------------------------------------------------------
   242	    def _env(self, extra: dict | None = None) -> dict:
   243	        env = envsafe.tool_env()
   244	        env["ZS_ENGINE_ROOT"] = str(self.root)
   245	        env.setdefault("PYTHONDONTWRITEBYTECODE", "1")
   246	        env.update(extra or {})
   247	        if extra:                                  # sanitise again: an override cannot bring back a billed key or token
   248	            env = envsafe.tool_env(env)
   249	        return env
   250	
   251	    def _run(self, argv: list[str], timeout: int, cwd: Path | None, extra_env: dict | None) -> Cmd:
   252	        t0 = time.time()
   253	        hit = next((h for h in _BILLED_HOSTS for a in argv if h in str(a)), None)
   254	        if hit:
   255	            return Cmd(list(argv), 126, f"refused: the verifier does not call the billed host {hit}", 0.0)
   256	        try:
   257	            p = subprocess.run(argv, capture_output=True, text=True, timeout=timeout, cwd=str(cwd or self.root),
   258	                               env=self._env(extra_env), stdin=subprocess.DEVNULL, errors="replace")
   259	            out = (p.stdout or "") + (("\n" + p.stderr) if p.stderr else "")
   260	            big = len(out) > MAX_KEEP                # fail closed: a check must not scan only part of the output
   261	            return Cmd(list(argv), p.returncode, out[-MAX_KEEP:], time.time() - t0, stdout=(p.stdout or "")[-MAX_KEEP:],
   262	                       truncated=big)
   263	        except subprocess.TimeoutExpired as exc:
   264	            out = ((exc.stdout or b"").decode("utf-8", "replace") if isinstance(exc.stdout, bytes) else (exc.stdout or ""))
   265	            return Cmd(list(argv), 124, out[-MAX_KEEP:], time.time() - t0, timed_out=True)
   266	        except OSError as exc:
   267	            return Cmd(list(argv), 127, f"cannot run {argv[0]}: {exc}", time.time() - t0)
   268	
   269	    def sh(self, argv: list[str], *, timeout: int = 300, cwd: Path | None = None, env: dict | None = None,
   270	           cache: bool = True, async_: bool = False) -> Cmd:
   271	        """Run `argv` (once per verify run when `cache`) and record it in this check's proof. The shared result serves a
   272	        check's first call only: when the same check runs the same command again (after a planted change), it runs again."""
   273	        key = (tuple(argv), str(cwd or ""), tuple(sorted((env or {}).items())))
   274	        if cache and (key in self._ran or self.nocache):
   275	            cache = False
   276	        self._ran.add(key)
   277	        if not cache:
   278	            cmd = self._run(argv, timeout, cwd, env)
   279	        else:
   280	            with self.shared._lock:
   281	                fut = self.shared._cmds.get(key)
   282	                mine = fut is None
   283	                if mine:
   284	                    fut = Future()
   285	                    self.shared._cmds[key] = fut
   286	            if mine:
   287	                try:
   288	                    fut.set_result(self._run(argv, timeout, cwd, env))
   289	                except BaseException as exc:         # pragma: no cover - _run does not raise
   290	                    fut.set_exception(exc)
   291	            cmd = fut.result()
   292	        self.commands.append(cmd.record())
   293	        return cmd
   294	
   295	    def prefetch(self, argv: list[str], *, timeout: int = 900, env: dict | None = None) -> None:
   296	        """Start a slow command in the background so the first check that needs it does not wait for it alone."""
   297	        key = (tuple(argv), "", tuple(sorted((env or {}).items())))
   298	        with self.shared._lock:
   299	            if key in self.shared._cmds:
   300	                return
   301	            self.shared._cmds[key] = self.shared.pool.submit(self._run, argv, timeout, None, env)
   302	
   303	    def engine(self, *args: str, timeout: int = 300, env: dict | None = None, cache: bool = True) -> Cmd:
   304	        return self.sh([str(self.root / "bin" / "engine"), "--root", str(self.root), *args], timeout=timeout,
   305	                       env=env, cache=cache)
   306	
   307	    def tool(self, name: str) -> str | None:
   308	        from shutil import which
   309	        return which(name, path=self._env().get("PATH"))
   310	
   311	    # ---- results -----------------------------------------------------------------------------------------
   312	    def _result(self, passed: bool, observed: str, **kw) -> dict:
   313	        r = {"passed": bool(passed), "observed": observed}
   314	        r.update({k: v for k, v in kw.items() if v is not None})
   315	        return r
   316	
   317	    def passed(self, observed: str, **kw) -> dict:
   318	        return self._result(True, observed, **kw)
   319	
   320	    def failed(self, observed: str, blocker: str | None = None, **kw) -> dict:
   321	        return self._result(False, observed, blocker=blocker or observed, **kw)
   322	
   323	    def waiting(self, observed: str, who: str, **kw) -> dict:
   324	        """Everything the machine can check holds, and the rest needs a named person's signed record."""
   325	        return self._result(False, observed, blocker=f"waiting on a person: {who}", waiting_on_person=True,
   326	                            waiting_for=who, **kw)
   327	
   328	    def all_of(self, parts: list[tuple[str, bool, str]], **kw) -> dict:
   329	        """Combine named sub-checks (name, ok, detail). Passes only when every part passes; no part at all fails, and a
   330	        malformed evidence line met by `jsonl` adds a failing part."""
   331	        parts = list(parts)
   332	        if self.parse_errors:
   333	            parts.append(("every evidence JSONL line parses as a JSON object", False,
   334	                          f"{len(self.parse_errors)} malformed: " + "; ".join(self.parse_errors[:3])))
   335	        if not parts:
   336	            return self.failed("no check part ran", blocker="no check part ran: nothing was tested", parts=[], **kw)
   337	        bad = [f"{n}: {d}" for n, ok, d in parts if not ok]
   338	        obs = "; ".join(f"{'ok' if ok else 'FAIL'} {n} ({d})" for n, ok, d in parts)
   339	        parts_doc = [{"name": n, "ok": bool(ok), "detail": d} for n, ok, d in parts]
   340	        if bad:
   341	            return self.failed(obs[:3000], blocker="; ".join(bad)[:1500], parts=parts_doc, **kw)
   342	        return self.passed(obs[:3000], parts=parts_doc, **kw)
   343	
   344	
   345	def new_ctx(shared: Shared, rid: str) -> Ctx:
   346	    return Ctx(shared, rid)
   347	
   348	
   349	def env_has(name: str) -> bool:
   350	    return bool(os.environ.get(name))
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
    15	PART = re.compile(r"^\s*\[?(PASS|FAIL|FAILED|WARN|OK|ok|pass|fail)\]?(?:\s*[:\-]?\s+(.*))?\s*$")
    16	
    17	
    18	class MeasureError(RuntimeError):
    19	    """A measurement command failed (missing file, non-zero exit, timeout). Raised so the check scores 0 instead of reading
    20	    an empty result as a clean one."""
    21	
    22	
    23	def parts(cmd, *, warn_ok: bool = True) -> list[tuple[str, bool, str]]:
    24	    """`PASS name` / `FAIL name` lines of a command's output as (name, ok, detail); an indented line after is its detail.
    25	    A command that failed (non-zero exit, timeout) or printed no part line adds a failing part."""
    26	    out: list[tuple[str, bool, str]] = []
    27	    lines = cmd.lines()
    28	    for i, ln in enumerate(lines):
    29	        m = PART.match(ln)
    30	        if not m:
    31	            continue
    32	        tag, name = m.group(1).upper(), (m.group(2) or "").strip() or "(unnamed)"
    33	        if tag == "WARN" and not warn_ok:
    34	            ok = False
    35	        else:
    36	            ok = tag in ("PASS", "OK", "WARN")
    37	        detail = ""
    38	        if i + 1 < len(lines) and lines[i + 1].startswith((" ", "\t")) and not PART.match(lines[i + 1]):
    39	            detail = lines[i + 1].strip()
    40	        out.append((name[:140], ok, detail[:240]))
    41	    if not out:
    42	        out.append(("the command printed PASS/FAIL lines", False, f"no part line; exit {cmd.rc}"))
    43	    if not cmd.ok:
    44	        out.append(("the command finished with exit 0", False, f"exit {cmd.rc}{' (timed out)' if cmd.timed_out else ''}"))
    45	    return out
    46	
    47	
    48	def probe(ctx, path) -> dict | None:
    49	    """ffprobe the file ourselves (not the pipeline's report)."""
    50	    p = ctx.path(path)
    51	    if not p.is_file():
    52	        return None
    53	    ctx.sha(p)
    54	    c = ctx.sh(["ffprobe", "-v", "error", "-print_format", "json", "-show_format", "-show_streams", str(p)], timeout=120)
    55	    if not c.ok:
    56	        return None
    57	    try:
    58	        return json.loads(c.out[c.out.find("{"):])
    59	    except ValueError:
    60	        return None
    61	
    62	
    63	def video_stream(pr: dict) -> dict:
    64	    return next((s for s in pr.get("streams", []) if s.get("codec_type") == "video"), {})
    65	
    66	
    67	def audio_stream(pr: dict) -> dict:
    68	    return next((s for s in pr.get("streams", []) if s.get("codec_type") == "audio"), {})
    69	
    70	
    71	def fps(stream: dict) -> float | None:
    72	    try:
    73	        a, b = str(stream.get("avg_frame_rate", "0/1")).split("/")
    74	        return int(a) / int(b) if int(b) else None
    75	    except (ValueError, ZeroDivisionError):
    76	        return None
    77	
    78	
    79	def loudness(ctx, path) -> dict | None:
    80	    """Integrated loudness (LUFS) and true peak (dBTP) measured from the file with ffmpeg ebur128."""
    81	    p = ctx.path(path)
    82	    if not p.is_file():
    83	        return None
    84	    ctx.sha(p)
    85	    c = ctx.sh(["ffmpeg", "-nostats", "-hide_banner", "-i", str(p), "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"], timeout=300)
    86	    if not c.ok:
    87	        return None
    88	    tail = c.out[c.out.rfind("Summary:"):] if "Summary:" in c.out else ""
    89	    i = re.search(r"I:\s+(-?[\d.]+)\s+LUFS", tail)
    90	    tp = re.search(r"Peak:\s+(-?[\d.]+)\s+dBFS", tail[tail.find("True peak"):] if "True peak" in tail else "")
    91	    if not i:
    92	        return None
    93	    return {"lufs": float(i.group(1)), "true_peak": float(tp.group(1)) if tp else None}
    94	
    95	
    96	def detect(ctx, path, filt: str, rx: str, timeout: int = 300) -> list[str]:
    97	    """Run an ffmpeg detection filter (blackdetect, freezedetect, silencedetect) and return the matching lines. An empty
    98	    list means the filter ran over the whole file and found nothing; a missing file or a failed run raises MeasureError."""
    99	    p = ctx.path(path)
   100	    if not p.is_file():
   101	        raise MeasureError(f"{filt.split('=')[0]}: {ctx.rel(p)} does not exist")
   102	    ctx.sha(p)
   103	    flag = "-vf" if filt.split("=")[0] in ("blackdetect", "freezedetect") else "-af"
   104	    c = ctx.sh(["ffmpeg", "-nostats", "-hide_banner", "-i", str(p), flag, filt, "-f", "null", "-"], timeout=timeout)
   105	    if not c.ok:
   106	        raise MeasureError(f"{filt.split('=')[0]} on {ctx.rel(p)} failed: exit {c.rc}; {c.out.strip()[-200:]}")
   107	    return [ln for ln in c.lines() if re.search(rx, ln)]
   108	
   109	
   110	def median(xs):
   111	    return statistics.median(xs) if xs else None
   112	
   113	
   114	def tempdir(prefix: str = "verify-") -> Path:
   115	    return Path(tempfile.mkdtemp(prefix=prefix))
   116	
   117	
   118	def rmtree(p: Path) -> None:
   119	    shutil.rmtree(p, ignore_errors=True)
   120	
   121	
   122	def qc_checks(qc: dict, *rubrics: str) -> list[dict]:
   123	    """Entries of a qc.json whose rubric code is in `rubrics` (D1..D6)."""
   124	    return [c for c in qc.get("checks", []) if c.get("rubric") in rubrics]
   125	
   126	
   127	def qc_ok(qc: dict, *rubrics: str) -> tuple[bool, list[str]]:
   128	    es = qc_checks(qc, *rubrics)
   129	    bad = [f"{c.get('id')}: {c.get('detail')}" for c in es if not c.get("pass")]
   130	    return (bool(es) and not bad), bad
   131	
   132	
   133	def count_words(s: str) -> int:
   134	    return len(re.findall(r"[A-Za-z0-9'’\-]+", s))
   135	
   136	
   137	def pytest_part(ctx, name: str, *paths: str, min_tests: int = 1, extra: tuple = (), require: tuple = ()) -> tuple[str, bool, str]:
   138	    """Run pytest over `paths` (uv, python 3.12) and return a part. It passes only when pytest exits 0, at least `min_tests`
   139	    passed, NO test was skipped, expected-failed, deselected or errored (a green run that did not run a test proves nothing
   140	    about it), and every name in `require` is the name of a test that PASSED in this run. A `require` entry is a test
   141	    function name, or a node-id fragment such as `test_b2.py::VersionTwo::test_x`. A caller that knows which tests its row
   142	    needs names them: fifteen unrelated passing tests cannot stand in for the planted-mutation tests (RUBRIC B1 to B5)."""
   143	    argv = ["uv", "run", "--no-project", "--python", "3.12", "--with", "pytest", "python", "-m", "pytest", "-q", "-p", "no:cacheprovider",
   144	            "-rA", *extra, *paths]
   145	    c = ctx.sh(argv, timeout=900)
   146	    m = re.search(r"(\d+) passed", c.out)
   147	    f = re.search(r"(\d+) failed", c.out)
   148	    n = int(m.group(1)) if m else 0
   149	    failed = re.findall(r"^FAILED (\S+)", c.out, re.M)
   150	    passed_ids = re.findall(r"^PASSED (\S+)", c.out, re.M)
   151	    passed_names = {i.split("::")[-1].split("[")[0] for i in passed_ids}
   152	    not_run = {k: int(v) for v, k in re.findall(r"(\d+) (skipped|xfailed|xpassed|deselected|errors?)\b", c.out)}
   153	    missing = [r for r in require if r not in passed_names and not any(r in i for i in passed_ids)]
   154	    ok = c.rc == 0 and n >= min_tests and not f and not not_run and not missing
   155	    detail = f"{n} passed" + (f", {f.group(1)} failed: {', '.join(x.split('::')[-1] for x in failed[:3])}" if f else "")
   156	    if not_run:
   157	        detail += f"; not run or not clean: {not_run}"
   158	    if require:
   159	        detail += f"; named tests passed {len(require) - len(missing)}/{len(require)}" + (f", missing {missing[:4]}" if missing else "")
   160	    return (name, ok, detail + f"; exit {c.rc}")
   161	
   162	
   163	def cmd_json(cmd):
   164	    """The first JSON object in a command's output, or {}."""
   165	    out = cmd.out
   166	    i = out.find("{")
   167	    if i < 0:
   168	        return {}
   169	    try:
   170	        return json.loads(out[i:])
   171	    except ValueError:
   172	        dec = json.JSONDecoder()
   173	        try:
   174	            return dec.raw_decode(out[i:])[0]
   175	        except ValueError:
   176	            return {}
   177	
   178	
   179	def part_from(name: str, ok: bool, detail: str = "") -> tuple[str, bool, str]:
   180	    return (name, bool(ok), detail[:240])
   181	
   182	
   183	def human(ctx, parts, *, record_ids=(), pending_extra=(), external: bool = False, who: str = "a named person"):
   184	    """A row with a HUMAN half. Machine parts fail the row when they fail; when they all hold and a person's signed
   185	    record is missing the row is `waiting on a person` (earns 0, says exactly what is missing).
   186	
   187	    Only a record that `decisions.status` re-verified on Slack (state `recorded` in `ctx.shared.dec`, see
   188	    decisions.verify_row) clears the wait. A call that names no record id cannot pass: a bare ledger row such as
   189	    {"decision": "approve", "carrier": "slack_thread"} is not a signed record.
   190	
   191	    A record whose carrier is another pipeline (the gate ledger for B3 and D6, the product tick for E2, the watchlist
   192	    approval for C1) is passed as `external=True` only when the check itself just re-verified that carrier from the
   193	    live thread and bytes; a check that has no pending item and did not verify its carrier cannot pass by saying so."""
   194	    r = ctx.all_of(parts)
   195	    if not r["passed"]:
   196	        return r
   197	    dec = getattr(ctx.shared, "dec", {}) or {}
   198	    pending = [i for i in record_ids if dec.get(i, {}).get("state") != "recorded"] + list(pending_extra)
   199	    if not record_ids and not external and not pending:
   200	        pending = ["no re-verified signed record is named for this row (a ledger row alone does not count; the check must "
   201	                   "name a decisions record id)"]
   202	    if pending:
   203	        return ctx.waiting(r["observed"], f"{who}: {'; '.join(pending)} (see 08-audit/acceptance-01/decisions.jsonl)", parts=r.get("parts"))
   204	    return r
   205	
   206	
   207	def jev_noul(images: dict, questions: dict, *, timeout: float = 90.0) -> dict | None:
   208	    """One TypeSafe Jev call through the `jev-decide` CLI (it holds the key). `images` maps a reference (6-32 chars of
   209	    [A-Za-z0-9._:-]) to a PNG path; each question says 'in state key frame'. Returns {question: probability} or None on any failure."""
   210	    import subprocess
   211	    from _lib import envsafe
   212	    if len(images) != 1 or not questions:          # the questions name one state key `frame`: one image per call
   213	        return None
   214	    payload = json.dumps({"state": {"frame": next(iter(images))}, "questions": questions, "timeout": timeout,
   215	                          "images": {k: str(v) for k, v in images.items()}})
   216	    env, _ = envsafe.clean_env(keep=("TYPESAFE_API_KEY",))        # no billed key or posting token reaches the child
   217	    try:
   218	        r = subprocess.run(["jev-decide"], input=payload, capture_output=True, text=True, timeout=timeout + 40, env=env)
   219	        ans = json.loads(r.stdout).get("answers", {}) if r.returncode == 0 else {}
   220	        if not isinstance(ans, dict) or not set(questions) <= set(ans):
   221	            return None
   222	        return {q: float(ans[q]["noul"]) for q in questions}
   223	    except (OSError, ValueError, KeyError, TypeError, subprocess.TimeoutExpired):
   224	        return None
   225	
   226	
   227	def manifest_part(ctx, reldir: str, name: str = "", *, min_outputs: int = 1, fname: str = "manifest.json") -> tuple[str, bool, str]:
   228	    """Re-hash every output and every hashed input listed in `<reldir>/manifest.json` from the bytes. Paths resolve
   229	    against the manifest's own folder only; a listed output, or a listed input that carries a sha256, that is missing
   230	    fails. An input without a path (an asset id) is not a file to re-hash."""
   231	    man = ctx.json(f"{reldir}/{fname}", {}) or {}
   232	    if not isinstance(man, dict):
   233	        man = {}
   234	    base = ctx.path(reldir)
   235	    bad, n = [], 0
   236	    for side in ("outputs", "inputs"):
   237	        for e in man.get(side, []) or []:
   238	            if not isinstance(e, dict):
   239	                bad.append(f"{side} entry {str(e)[:40]} is not an object")
   240	                continue
   241	            p = e.get("path") or ""
   242	            if not p:
   243	                if side == "outputs":
   244	                    bad.append("an output has no path")
   245	                continue
   246	            f = base / p
   247	            if not f.is_file():
   248	                if side == "outputs" or e.get("sha256"):
   249	                    bad.append(f"{p} missing")
   250	                continue
   251	            n += 1
   252	            if ctx.sha(f) != e.get("sha256"):
   253	                bad.append(f"{p} changed since the manifest")
   254	    outs = len(man.get("outputs", []) or [])
   255	    return (name or f"{reldir}/{fname} re-hashes", bool(man) and outs >= min_outputs and not bad, f"{outs} outputs, {n} files re-hashed; {'; '.join(bad[:3]) or 'all match'}")
   256	
   257	
   258	def eng_part(ctx, name: str, *args: str, timeout: int = 300, expect: str | None = None) -> tuple[str, bool, str]:
   259	    """Run `bin/engine <args>` once (cached) and pass on exit 0 (and, when `expect` is a regex, when the output matches it)."""
   260	    r = ctx.engine(*args, timeout=timeout)
   261	    ok = r.ok and (expect is None or bool(re.search(expect, r.out)))
   262	    tail = [ln for ln in r.out.strip().splitlines() if ln.strip()][-1:] or [""]
   263	    return (name, ok, f"exit {r.rc}; {tail[0][:150]}")
   264	
   265	
   266	def tests_part(ctx, name: str, pipeline: str, *, min_tests: int = 1) -> tuple[str, bool, str]:
   267	    """`bin/engine test --only <pipeline>` (unittest): exit 0 and at least `min_tests` tests ran and were not skipped."""
   268	    r = ctx.engine("test", "--only", pipeline, timeout=900)
   269	    n = sum(int(x) for x in re.findall(r"Ran (\d+) tests?", r.out))
   270	    skipped = sum(int(x) for x in re.findall(r"skipped=(\d+)", r.out))
   271	    xfail = sum(int(x) for x in re.findall(r"expected failures=(\d+)", r.out))
   272	    real = n - skipped - xfail
   273	    return (name, r.ok and real >= min_tests, f"ran {n} tests, {skipped} skipped, {xfail} expected failures; exit {r.rc}")
   274	
   275	
   276	def _num(x) -> float | None:
   277	    return float(x) if isinstance(x, (int, float)) and not isinstance(x, bool) else None
   278	
   279	
   280	DIMENSIONS = ("opening_clarity", "truthful_proof", "visual_continuity", "phone_readability", "pacing_structure", "voice")
   281	ROLES = ("candidate", "comparison", "slop-1", "slop-2", "slop-3")
   282	
   283	
   284	def _judge_from_ballot(core, jdir: Path, judge: str, ballot: dict, labels: dict, family: str, modality: str) -> tuple[bool, str]:
   285	    """Recompute one judge's rule from the raw ballot (SPEC 6.3): the ballot must be valid for the folder the judge saw (all six
   286	    dimensions as integers 1-5, a citation per dimension that points inside the item, a note, a last-third observation), the
   287	    candidate's mean 4.4+, every dimension 4+, strictly above the comparison and all three slop controls, and ranked first."""
   288	    labels = {str(k): str(v) for k, v in (labels or {}).items()}
   289	    if sorted(labels.values()) != sorted(ROLES):
   290	        return False, f"{judge}: the key's labels do not name exactly {list(ROLES)}"
   291	    if not family or ballot.get("family") != family:
   292	        return False, f"{judge}: ballot family {ballot.get('family')!r}, roster {family!r}"
   293	    if (ballot.get("inputs_consumed") or {}).get("modality") != modality or ballot.get("modality") != modality:
   294	        return False, f"{judge}: the ballot does not record the {modality} modality it consumed"
   295	    try:
   296	        errs = core.validate_ballot(ballot, labels=list(labels), extents=core.extents_for_judge(jdir))
   297	    except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
   298	        return False, f"{judge}: cannot validate the ballot against its folder ({type(exc).__name__}: {str(exc)[:80]})"
   299	    if errs:
   300	        return False, f"{judge}: ballot invalid: {errs[0][:140]}"
   301	    means = core.ballot_means(ballot)
   302	    by_role = {labels[lab]: m for lab, m in means.items()}
   303	    cl = next(lab for lab, r in labels.items() if r == "candidate")
   304	    cs = ballot["items"][cl]["scores"]
   305	    fails = []
   306	    if by_role["candidate"] < 4.4:
   307	        fails.append(f"mean {by_role['candidate']}")
   308	    low = [d for d in DIMENSIONS if cs[d] < 4]
   309	    if low:
   310	        fails.append(f"dimensions under 4: {low}")
   311	    ties = [r for r in ROLES[1:] if not by_role["candidate"] > by_role[r]]
   312	    if ties:
   313	        fails.append(f"candidate not strictly above {ties}")
   314	    rk = ballot["ranking"]
   315	    if rk[0] != cl:
   316	        fails.append("candidate not ranked first")
   317	    return (not fails), f"{judge}: " + ("; ".join(fails) or f"mean {by_role['candidate']:.2f} ok")
   318	
   319	
   320	def _asset_digest(ctx, core, rel: str) -> str | None:
   321	    """Digest of a shipped asset (a file's SHA-256, a folder's tree digest), recorded as inputs of the check."""
   322	    p = ctx.path(rel)
   323	    if p.is_file():
   324	        return ctx.sha(p)
   325	    if p.is_dir():
   326	        for f in sorted(p.rglob("*")):
   327	            if f.is_file():
   328	                ctx.sha(f)
   329	        return core.tree_digest(p)
   330	    return None
   331	
   332	
   333	def _evaluate_pack(ctx, core, vdir: Path) -> dict:
   334	    """Authenticate one blind pack from bytes and recompute its pass rule. Returns {passed, candidate, why, families}."""
   335	    from _lib.hashing import canonical_json, sha256_bytes, sha256_json
   336	    pack = vdir / "pack"
   337	    out = {"passed": False, "candidate": None, "why": [], "families": set()}
   338	    why = out["why"]
   339	    try:
   340	        rows = core.ledger_read(pack)
   341	        ok, reason = core.ledger_verify(rows)
   342	        if not ok:
   343	            why.append(f"ledger: {reason}")
   344	            return out
   345	        head = next((e for e in rows if e.get("event") == "pack"), None)
   346	        opened = next((e for e in rows if e.get("event") == "open"), None)
   347	        keyf = pack / "sealed" / "key.opened.json"
   348	        if not head or not opened or not keyf.is_file():
   349	            why.append("no pack row, no open row or no opened key")
   350	            return out
   351	        ctx.sha(keyf)
   352	        key = json.loads(keyf.read_text("utf-8"))
   353	        kh = sha256_bytes(canonical_json(key))
   354	        if kh != head["data"].get("key_commitment") or kh != opened["data"].get("key_sha256"):
   355	            why.append("the opened key does not match the commitment in the hash-chained ledger")
   356	            return out
   357	        roster = key.get("roster") if isinstance(key.get("roster"), dict) else {}
   358	        exp = {e["judge"]: e["family"] for e in head["data"].get("expected", [])}
   359	        if not roster or roster != exp:
   360	            why.append("the key's roster differs from the roster committed in the ledger")
   361	            return out
   362	        locks = {}
   363	        for e in rows:
   364	            if e.get("event") == "lock":
   365	                locks.setdefault(e["data"]["judge"], e["data"]["ballot_sha256"])
   366	        if sorted(key.get("items", {})) != sorted(ROLES) or key.get("candidate_role") != "candidate":
   367	            why.append(f"the key must hold exactly {list(ROLES)}")
   368	            return out
   369	        cand = key["items"]["candidate"]
   370	        out["candidate"] = cand.get("source_sha256")
   371	        pack_hashes = head["data"].get("judge_pack_sha256") or {}
   372	        for judge, family in sorted(roster.items()):
   373	            bp = pack / "ballots" / f"{judge}.json"
   374	            if judge not in locks or not bp.is_file():
   375	                why.append(f"{judge}: no locked ballot (missing data fails)")
   376	                continue
   377	            ctx.sha(bp)
   378	            ballot = json.loads(bp.read_text("utf-8"))
   379	            if sha256_json(ballot) != locks[judge]:
   380	                why.append(f"{judge}: ballot bytes changed after the lock")
   381	                continue
   382	            jdir = pack / "judges" / judge
   383	            seen = core.pack_sha256(jdir) if jdir.is_dir() else None
   384	            if not seen or seen != pack_hashes.get(judge) or ballot.get("pack_sha256") != seen:
   385	                why.append(f"{judge}: the folder the judge saw differs from the folder packed in the ledger")
   386	                continue
   387	            labels = (key.get("labels") or {}).get(judge) or {}
   388	            if any(core.tree_files(jdir / "items" / lab) != key["items"].get(role, {}).get("shown") for lab, role in labels.items()):
   389	                why.append(f"{judge}: an item differs from the item the key commits to")
   390	                continue
   391	            okj, msg = _judge_from_ballot(core, jdir, judge, ballot, labels, family, key.get("modality") or "")
   392	            if okj:
   393	                out["families"].add(family)
   394	            else:
   395	                why.append(msg)
   396	    except (OSError, ValueError, KeyError, TypeError, StopIteration) as exc:
   397	        why.append(f"pack unreadable ({type(exc).__name__}: {str(exc)[:80]})")
   398	        return out
   399	    out["passed"] = not why and len(out["families"]) >= 3
   400	    if not why and len(out["families"]) < 3:
   401	        why.append(f"only {len(out['families'])} family(ies) passed; three are needed")
   402	    return out
   403	
   404	
   405	def panel_part(ctx, kind: str, label: str = "", *, examples=None, allow_frozen: bool = False) -> tuple[str, bool, str]:
   406	    """The blind-panel half of a row (SPEC 6.3). Every pack under A/blind/<kind>/ is authenticated from bytes (hash-chained
   407	    ledger, key commitment, locked ballots, the folder each judge saw) and its pass rule is recomputed from the raw ballots
   408	    (checked against the judge package's own ballot validator: six dimensions, scores 1-5, citations that point inside the
   409	    item, last-third note, forced ranking). `examples` lists the shipped assets that must each be covered: the newest pack
   410	    whose candidate digest equals the asset's current bytes must pass, so one pack cannot stand in for eight scripts and a
   411	    frozen copy of an asset cannot stand in for the asset. Without `examples` the pack's own candidate must be a file or folder
   412	    inside the engine that still has the judged bytes (`allow_frozen` lets it sit under 08-audit)."""
   413	    name = label or f"blind panel ({kind}): every judge 4.4+ mean, every dimension 4.0+, candidate above comparison and all slop controls, three families"
   414	    try:
   415	        from judge import core
   416	    except ImportError as exc:
   417	        return (name, False, f"the judge package cannot be imported ({exc})")
   418	    base = ctx.A / "blind" / kind
   419	    packs = []
   420	    if base.is_dir():
   421	        for v in sorted(base.glob("*/verdict.json")):
   422	            vj = ctx.json(ctx.rel(v), {}) or {}
   423	            if (v.parent / "pack").is_dir():
   424	                packs.append((str(vj.get("checked_at", "")), v.parent))
   425	    packs.sort(key=lambda x: x[0])
   426	    if not packs:
   427	        return (name, False, f"no pack under 08-audit/acceptance-01/blind/{kind}: the panel has not judged this type")
   428	    evals = [(at, d, _evaluate_pack(ctx, core, d)) for at, d in packs]
   429	    notes, bad = [], []
   430	    if examples is None:
   431	        at, d, ev = evals[-1]
   432	        key = ctx.json(ctx.rel(d / "pack" / "sealed" / "key.opened.json"), {}) or {}
   433	        src = str(((key.get("items") or {}).get("candidate") or {}).get("source_path") or "")
   434	        frozen = src.startswith("08-audit/") or not src
   435	        now = _asset_digest(ctx, core, src) if src and not Path(src).is_absolute() and ".." not in Path(src).parts else None
   436	        if not now or now != ev["candidate"] or (frozen and not allow_frozen):
   437	            bad.append(f"candidate {src or '?'} {'is a frozen audit copy' if now and frozen and not allow_frozen else 'bytes changed or not found'}")
   438	        if not ev["passed"]:
   439	            bad.append(f"{d.name}: {'; '.join(ev['why'][:3]) or 'not passing'}")
   440	        notes.append(f"{d.name}: families {sorted(ev['families'])}")
   441	    else:
   442	        if not examples:
   443	            bad.append("no shipped example is named for this panel")
   444	        for ex in examples:
   445	            dig = _asset_digest(ctx, core, ex)
   446	            cover = [(at, d, ev) for at, d, ev in evals if dig and ev["candidate"] == dig]
   447	            if not dig:
   448	                bad.append(f"{ex} not found")
   449	            elif not cover:
   450	                bad.append(f"{ex}: no pack judged these bytes")
   451	            elif not cover[-1][2]["passed"]:
   452	                bad.append(f"{ex}: newest pack {cover[-1][1].name} fails: {'; '.join(cover[-1][2]['why'][:2]) or 'not passing'}")
   453	            else:
   454	                notes.append(f"{ex} ok via {cover[-1][1].name}")
   455	    return (name, not bad, f"{len(evals)} packs authenticated; " + ("; ".join(bad[:4]) or "; ".join(notes[:4])))

exec
/bin/zsh -lc 'nl -ba 03-pipelines/verify/runner.py; nl -ba 03-pipelines/verify/codegate.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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
    17	import fcntl
    18	import importlib.util
    19	import json
    20	import os
    21	import secrets
    22	import shutil
    23	import sys
    24	import time
    25	import traceback
    26	from datetime import datetime, timezone
    27	from pathlib import Path
    28	from typing import Callable
    29	
    30	from _lib.atomic import atomic_write_bytes, atomic_write_json
    31	from _lib.hashing import sha256_bytes, sha256_file, sha256_json
    32	
    33	from . import codegate, ctx as ctxmod, decisions, findings, vrubric
    34	
    35	ACCEPT = "acceptance-01"
    36	LAST = ("HG8", "HG9", "HG3", "I4")           # these read the other checks' records, so they run after them. HG3 runs
    37	                                             # after HG8 and HG9; I4 needs HG3's result, and its argv reaches the scorecard,
    38	                                             # which `post_scan` rescans with the other written pages after the run
    39	SLOW = (("product", "check"),)         # started in the background before the first check
    40	CHECK_TIMEOUT = 1500
    41	
    42	
    43	def utc() -> str:
    44	    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    45	
    46	
    47	def paths(root: Path) -> dict[str, Path]:
    48	    root = Path(root)
    49	    A, O = root / "08-audit" / ACCEPT, root / "07-outputs" / ACCEPT
    50	    return {"A": A, "O": O, "checks": A / "checks", "score": A / "score.json", "scorecard": A / "scorecard.md",
    51	            "review": O / "review.html", "manifest": O / "manifest.json", "decisions": A / "decisions.jsonl",
    52	            "astra": A / "astra-scorecard.md", "src": root / "08-audit" / "checks"}
    53	
    54	
    55	def clear_outputs(root: Path) -> list[str]:
    56	    """Delete what an earlier run of this verifier wrote. Returns the relative paths removed."""
    57	    P = paths(root)
    58	    gone: list[str] = []
    59	    if P["checks"].is_dir():
    60	        for f in sorted(P["checks"].glob("*.json")):
    61	            f.unlink()
    62	            gone.append(f.relative_to(root).as_posix())
    63	    for k in ("score", "scorecard", "review", "manifest"):
    64	        if P[k].is_file():
    65	            P[k].unlink()
    66	            gone.append(P[k].relative_to(root).as_posix())
    67	    return gone
    68	
    69	
    70	def load_check(path: Path) -> Callable:
    71	    spec = importlib.util.spec_from_file_location(f"verify_check_{path.stem}", path)
    72	    mod = importlib.util.module_from_spec(spec)
    73	    sys.modules[spec.name] = mod
    74	    spec.loader.exec_module(mod)
    75	    fn = getattr(mod, "run", None)
    76	    if not callable(fn):
    77	        raise RuntimeError(f"{path.name} has no run(ctx)")
    78	    return fn
    79	
    80	
    81	def human_records_pending(shared, row: vrubric.Row) -> list[str]:
    82	    """The decisions records this row needs (decisions.RECORDS naming the row) that `decisions.status` did not re-verify
    83	    on Slack in this run. A HUMAN row whose carrier is another pipeline's ledger (decisions.EXTERNAL) is checked by its
    84	    own check through that pipeline's verifier."""
    85	    if "HUMAN" not in row.methods:
    86	        return []
    87	    dec = getattr(shared, "dec", None) or {}
    88	    need = [r["id"] for r in decisions.RECORDS if row.id in r.get("rubric", [])]
    89	    return [i for i in need if (dec.get(i) or {}).get("state") != "recorded"]
    90	
    91	
    92	def run_check(shared: ctxmod.Shared, row: vrubric.Row, *, core_ok: bool, core_reason: str, started: str, write: bool = True) -> dict:
    93	    root = shared.root
    94	    P = paths(root)
    95	    src_rel = f"08-audit/checks/{row.id}.py"
    96	    src = root / src_rel
    97	    cx = ctxmod.Ctx(shared, row.id)
    98	    t0 = time.time()
    99	    rec: dict = {"id": row.id, "weight": row.weight, "kind": row.kind, "judge": row.judge,
   100	                 "requirement": row.text[:600], "proof": row.proof,
   101	                 "command": f"bin/engine verify {row.id}", "actor": f"engine verify ({shared.run_id})",
   102	                 "check_file": src_rel}
   103	    gate = codegate.check_record(root, row.id, src_rel)
   104	    rec["code_gate"] = {"ok": gate.ok, "reason": gate.reason, "check_sha256": sha256_file(src) if src.is_file() else None,
   105	                        "core_ok": core_ok, "core_reason": core_reason}
   106	    try:
   107	        if not src.is_file():
   108	            res = cx.failed(f"no check file {src_rel}", blocker=f"{src_rel} does not exist")
   109	        else:
   110	            res = load_check(src)(cx)
   111	            if not isinstance(res, dict) or "passed" not in res:
   112	                res = cx.failed("the check returned no result", blocker="run(ctx) must return a dict with 'passed'")
   113	    except Exception as exc:                         # a crash scores 0 and says where
   114	        tb = traceback.format_exc().splitlines()
   115	        res = cx.failed(f"the check raised {type(exc).__name__}: {exc}", blocker="; ".join(tb[-3:])[:600])
   116	    if res.get("passed") is not True:                # only a real True passes: "false", 1 or a list is not a pass
   117	        res["passed"] = False
   118	    pend = human_records_pending(shared, row)
   119	    if pend and res["passed"]:                       # a HUMAN row passes only with every re-verified signed record
   120	        res = dict(res, passed=False, waiting_on_person=True, waiting_for=f"signed records not re-verified: {pend}",
   121	                   blocker=f"waiting on a person: signed records not re-verified on Slack: {pend}")
   122	    waiting = bool(res.get("waiting_on_person"))       # any truthy wait marker waits (fails closed)
   123	    if waiting and res.get("passed"):                # waiting on a person always wins over a machine pass
   124	        res["passed"] = False
   125	    would_pass = res.get("passed") is True
   126	    gated = (would_pass or waiting) and not (gate.ok and core_ok)
   127	    passed = would_pass and gate.ok and core_ok
   128	    status = "pass" if passed else ("waiting" if waiting and gate.ok and core_ok else "fail")
   129	    if gated:
   130	        res["blocker"] = f"CODE gate: {gate.reason if not gate.ok else core_reason}"
   131	    rec.update({k: v for k, v in res.items() if k not in ("passed",)})
   132	    rec.update({"passed": passed, "status": status, "points": row.weight if passed and row.kind == "row" else 0,
   133	                "would_pass_without_code_gate": would_pass, "commands": cx.commands, "inputs": dict(sorted(cx.inputs.items())),
   134	                "inputs_sha256": sha256_json(dict(sorted(cx.inputs.items()))), "artefacts": sorted(set(cx.artefacts + res.get("artefacts", []))),
   135	                "checked_at": utc(), "seconds": round(time.time() - t0, 1), "run_id": shared.run_id})
   136	    if write:
   137	        atomic_write_json(P["checks"] / f"{row.id}.json", rec)
   138	    return rec
   139	
   140	
   141	def order(rows: list[vrubric.Row], only: list[str] | None) -> list[vrubric.Row]:
   142	    sel = [r for r in rows if not only or r.id in only]
   143	    first = [r for r in sel if r.id not in LAST]
   144	    last = [r for r in sel if r.id in LAST]
   145	    last.sort(key=lambda r: LAST.index(r.id))
   146	    return first + last
   147	
   148	
   149	def held_tracked(frows: list[dict], recs: dict[str, dict]) -> list[str]:
   150	    """Tracked BLOCKs whose named rubric rows have not all passed in this run: they count as open."""
   151	    out = []
   152	    for fid, r in findings.current(frows).items():
   153	        if r.get("severity") == "BLOCK" and r.get("status") == "tracked":
   154	            by = r.get("tracked_by") or []
   155	            if not by or not all(recs.get(t, {}).get("passed") for t in by):
   156	                out.append(fid)
   157	    return sorted(out)
   158	
   159	
   160	ASTRA_GAP_PART = "Astra's total is within 2 points of the code total"
   161	# RUBRIC I4: these I4 parts are acceptance conditions of the whole run, not only of row I4's 2 points. Freshness, independence,
   162	# completeness, a judgment for every row, the 2-point gap, a reason for each difference and no pass over an Astra fail.
   163	ASTRA_MANDATORY = (
   164	    "08-audit/acceptance-01/astra-scorecard.md exists",
   165	    "the scorecard is not stale",
   166	    "the 8 Astra sections",
   167	    "Astra gave a judgment",
   168	    ASTRA_GAP_PART,
   169	    "every row where the two disagree",
   170	    "no criterion Astra marks failed",
   171	    "Astra's stated total equals",
   172	)
   173	
   174	
   175	def astra_gap(rows: list[vrubric.Row], recs: dict[str, dict]) -> tuple[bool, str]:
   176	    """RUBRIC: Astra freshness, independence, completeness, the 2-point gap and the absence of a code pass over an Astra fail
   177	    fail the run, not only row I4. The run passes this only when I4 ran and every mandatory part of it held (I4 can fail on
   178	    its planted checks and lose its 2 points alone)."""
   179	    if not any(x.id == "I4" for x in rows):         # the pinned rubric always has I4; a test rubric may not
   180	        return True, "no I4 row in this rubric"
   181	    r = recs.get("I4")
   182	    if not r:
   183	        return False, "I4 did not run: the Astra total is not compared"
   184	    parts = [p for p in (r.get("parts") or []) if isinstance(p, dict)]
   185	    bad: list[str] = []
   186	    for want in ASTRA_MANDATORY:
   187	        part = next((p for p in parts if str(p.get("name", "")).startswith(want)), None)
   188	        if part is None:
   189	            bad.append(f"missing part {want[:48]!r}")
   190	        elif part.get("ok") is not True:
   191	            bad.append(f"{want[:48]!r}: {str(part.get('detail', ''))[:120]}")
   192	    gap = next((p for p in parts if str(p.get("name", "")).startswith(ASTRA_GAP_PART)), None)
   193	    detail = str((gap or {}).get("detail", ""))[:200]
   194	    return (not bad), ("; ".join(bad)[:400] if bad else detail)
   195	
   196	
   197	def score(rows: list[vrubric.Row], recs: dict[str, dict], findings_sum: dict, held: list[str] | None = None) -> dict:
   198	    scored = [r for r in rows if r.kind == "row"]
   199	    gates = [r for r in rows if r.kind == "gate"]
   200	    earned = sum(recs[r.id]["points"] for r in scored if r.id in recs)
   201	    gate_doc = {g.id: {"green": bool(recs.get(g.id, {}).get("passed")), "status": recs.get(g.id, {}).get("status", "not run"),
   202	                       "blocker": recs.get(g.id, {}).get("blocker")} for g in gates}
   203	    red = [g for g, v in gate_doc.items() if not v["green"]]
   204	    waiting = [r.id for r in rows if recs.get(r.id, {}).get("status") == "waiting"]
   205	    failed = [r.id for r in scored if r.id in recs and not recs[r.id]["passed"] and r.id not in waiting]
   206	    open_block = list(findings_sum["open_block"]) + [i for i in (held or []) if i not in findings_sum["open_block"]]
   207	    astra_ok, astra_why = astra_gap(rows, recs)
   208	    ok = earned >= vrubric.PASS_MARK and not red and not open_block and len(recs) == len(rows) and astra_ok
   209	    return {"astra_gap_ok": astra_ok, "astra_gap": astra_why, "earned": earned, "possible": sum(r.weight for r in scored), "pass_mark": vrubric.PASS_MARK, "pass": bool(ok),
   210	            "gates": gate_doc, "gates_green": len(gates) - len(red), "gates_total": len(gates), "failed_rows": failed,
   211	            "waiting_on_person": waiting, "open_block_findings": open_block}
   212	
   213	
   214	def scorecard_md(doc: dict, rows: list[vrubric.Row], recs: dict[str, dict]) -> str:
   215	    t = doc["totals"]
   216	    out = [f"# Scorecard: {doc['run_id']}", "",
   217	           f"Run finished {doc['finished_at']} UTC on `{doc['root']}`. Rubric SHA-256 `{doc['rubric_sha256'][:16]}`.", "",
   218	           f"**{t['earned']} of {t['possible']}** (pass mark {t['pass_mark']}). Hard gates green: {t['gates_green']} of {t['gates_total']}. "
   219	           f"Open BLOCK findings: {len(t['open_block_findings'])}. Result: **{'PASS' if t['pass'] else 'NOT PASSED'}**.", ""]
   220	    if t["waiting_on_person"]:
   221	        out.append(f"Waiting on a person (not failed by the machine): {', '.join(t['waiting_on_person'])}.")
   222	    if t["failed_rows"]:
   223	        out.append(f"Failed rows: {', '.join(t['failed_rows'])}.")
   224	    out += ["", "Every row is all or nothing. `waiting` means everything the machine can check holds and a signed human record is missing.", "",
   225	            "| ID | Pts | Got | Status | Judge | Observed | Blocker |", "|---|---|---|---|---|---|---|"]
   226	
   227	    def cell(s, n):
   228	        s = str(s or "").replace("|", "/").replace("\n", " ")
   229	        return s if len(s) <= n else s[: n - 1] + "…"
   230	
   231	    for r in rows:
   232	        x = recs.get(r.id)
   233	        if x is None:
   234	            out.append(f"| {r.id} | {r.weight or 'gate'} | 0 | not run | {r.judge} | | |")
   235	            continue
   236	        out.append(f"| {r.id} | {r.weight or 'gate'} | {x['points'] if r.kind == 'row' else ('green' if x['passed'] else 'red')} | {x['status']} | "
   237	                   f"{cell(r.judge, 28)} | {cell(x.get('observed'), 170)} | {cell(x.get('blocker'), 170)} |")
   238	    out += ["", "## Row detail", ""]
   239	    for r in rows:
   240	        x = recs.get(r.id)
   241	        if x is None:
   242	            continue
   243	        cg = x["code_gate"]
   244	        out += [f"### {r.id} ({r.weight or 'hard gate'}): {x['status']}", "",
   245	                f"- Command: `{x['command']}` ({x['seconds']} s), actor {x['actor']}, UTC {x['checked_at']}",
   246	                f"- Check file: `{x['check_file']}` sha256 `{(cg['check_sha256'] or 'missing')[:16]}`; Sol review record: "
   247	                f"{'valid' if cg['ok'] else 'NOT valid: ' + cg['reason']}",
   248	                f"- Inputs: {len(x['inputs'])} files, digest `{x['inputs_sha256'][:16]}`",
   249	                f"- Artefacts: {', '.join('`' + a + '`' for a in x['artefacts'][:8]) or 'none'}",
   250	                f"- Observed: {cell(x.get('observed'), 900)}"]
   251	        if x.get("blocker"):
   252	            out.append(f"- Blocker: {cell(x['blocker'], 900)}")
   253	        for c in x["commands"][:6]:
   254	            out.append(f"- Ran `{' '.join(c['argv'])[-150:]}` exit {c['rc']} in {c['secs']} s, output sha256 `{c['output_sha256'][:12]}`")
   255	        out.append("")
   256	    return "\n".join(out) + "\n"
   257	
   258	
   259	def post_scan(root: Path, files: list[Path]) -> list[str]:
   260	    """Rescan what the run wrote after HG3 ran (score, scorecard, review page, manifest) with HG3's own patterns."""
   261	    try:
   262	        spec = importlib.util.spec_from_file_location("verify_hg3_patterns", Path(root) / "08-audit" / "checks" / "HG3.py")
   263	        mod = importlib.util.module_from_spec(spec)
   264	        spec.loader.exec_module(mod)
   265	        pats = dict(getattr(mod, "PATTERNS"))
   266	    except Exception as exc:                         # no patterns: fail closed
   267	        return [f"HG3 patterns not loadable: {type(exc).__name__}"]
   268	    hits = []
   269	    for f in files:
   270	        if not f.is_file():
   271	            continue
   272	        t = f.read_text(encoding="utf-8", errors="replace")
   273	        hits += [f"{f.name}: {name}" for name, rx in pats.items() if rx.search(t)]
   274	    return hits
   275	
   276	
   277	class RunLocked(RuntimeError):
   278	    """Another verify run holds this root."""
   279	
   280	
   281	def _take_run_lock(root: Path):
   282	    """One run per root at a time (a nightly run, a manual run and an Astra run share the output paths). The lock is an
   283	    flock on a file in 08-audit/verify/; the operating system frees it when the process ends, so a crash leaves no stale lock."""
   284	    d = Path(root) / "08-audit" / "verify"
   285	    d.mkdir(parents=True, exist_ok=True)
   286	    fh = open(d / "run.lock", "a+")
   287	    try:
   288	        fcntl.flock(fh.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
   289	    except OSError:
   290	        fh.close()
   291	        raise RunLocked(f"another verify run holds {d / 'run.lock'}; wait for it to finish")
   292	    return fh
   293	
   294	
   295	def run_all(root: Path, *, only: list[str] | None = None, write: bool = True, say: Callable[[str], None] = print,
   296	            reader=None, rebuild_db: bool = True, offline: bool = False, index: bool = True) -> tuple[dict, int]:
   297	    root = Path(root)
   298	    lock = _take_run_lock(root) if write else None
   299	    prev_root = os.environ.get("ZS_ENGINE_ROOT")
   300	    os.environ["ZS_ENGINE_ROOT"] = str(root)
   301	    P = paths(root)
   302	    started = utc()
   303	    run_id = f"verify-{started.replace('-', '').replace(':', '')}-{secrets.token_hex(2)}"
   304	    rows = vrubric.load(root)
   305	    core = codegate.check_core(root)
   306	    shared = ctxmod.Shared(root, run_id)
   307	    cleared: list[str] = []
   308	    try:
   309	        if only is None and write:
   310	            cleared = clear_outputs(root)
   311	        if write:
   312	            P["checks"].mkdir(parents=True, exist_ok=True)
   313	        shared.cleared = cleared                                   # type: ignore[attr-defined]
   314	        shared.started = started                                   # type: ignore[attr-defined]
   315	        shared.rows = rows                                         # type: ignore[attr-defined]
   316	        shared.core = core                                         # type: ignore[attr-defined]
   317	        shared.dec = (decisions.refresh(root, reader=reader, offline=offline) if write      # type: ignore[attr-defined]
   318	                      else decisions.status(root, reader=reader, offline=offline))
   319	        shared.reader = reader                                     # type: ignore[attr-defined]
   320	        pre = ctxmod.Ctx(shared, "_pre")
   321	        if only is None and rebuild_db and write:
   322	            db = pre.sh([str(root / "bin" / "engine"), "--root", str(root), "db", "rebuild"], timeout=600, cache=True)
   323	            shared.db_rebuild = {"rc": db.rc, "tail": db.out[-300:]}   # type: ignore[attr-defined]
   324	        if index and only is None and write:
   325	            from . import index as idx
   326	            idx.build(root, phase=1)
   327	        for pipe, sub in (SLOW if only is None else ()):
   328	            pre.prefetch([str(root / "bin" / "engine"), "--root", str(root), pipe, sub], timeout=900)
   329	        recs: dict[str, dict] = {}
   330	        shared.results = recs
   331	        for row in order(rows, only):
   332	            say(f"  {row.id:<4} ...")
   333	            rec = run_check(shared, row, core_ok=core.ok, core_reason=core.reason, started=started, write=write)
   334	            recs[row.id] = rec
   335	            say(f"  {row.id:<4} {rec['status']:<7} {rec['points'] if row.kind == 'row' else ''}{'' if row.kind == 'row' else ('green' if rec['passed'] else 'red')}  {str(rec.get('observed'))[:110]}")
   336	        frows = findings.compile_findings(root)              # recomputed from the review files, not the file on disk
   337	        fsum = findings.summary(frows)
   338	        totals = score(rows, recs, fsum, held_tracked(frows, recs))
   339	        finished = utc()
   340	        doc = {"schema": "score-v1", "run_id": run_id, "acceptance": ACCEPT, "root": str(root), "started_at": started,
   341	               "finished_at": finished, "rubric_sha256": sha256_file(root / "01-plan" / "RUBRIC.md"),
   342	               "core_gate": {"ok": core.ok, "reason": core.reason}, "cleared_before_run": len(cleared),
   343	               "partial_run": only is not None, "totals": totals, "findings": fsum,
   344	               "decisions": {k: v["state"] for k, v in shared.dec.items()},
   345	               "rows": [{"id": r.id, "weight": r.weight, "kind": r.kind, "judge": r.judge, "status": recs[r.id]["status"],
   346	                         "points": recs[r.id]["points"], "passed": recs[r.id]["passed"], "record": f"08-audit/{ACCEPT}/checks/{r.id}.json",
   347	                         "record_sha256": (sha256_file(P["checks"] / f"{r.id}.json") if write else sha256_json(recs[r.id]))}
   348	                        for r in rows if r.id in recs]}
   349	        if write and only is None:
   350	            def emit() -> None:
   351	                atomic_write_json(P["score"], doc)
   352	                atomic_write_bytes(P["scorecard"], scorecard_md(doc, rows, recs).encode("utf-8"))
   353	            emit()
   354	            if index:
   355	                from . import index as idx
   356	                chk = idx.build(root, phase=2)
   357	                hits = post_scan(root, [P["score"], P["scorecard"], P["review"], P["manifest"]])
   358	                doc["index"], doc["post_scan"] = chk, hits
   359	                if totals["pass"] and (not chk.get("ok") or hits):   # a broken index or a leak in the pages fails the run
   360	                    totals["pass"] = False
   361	                    totals["after_write"] = (["review index check failed"] if not chk.get("ok") else []) + hits[:5]
   362	                    emit()
   363	                    doc["index"] = idx.build(root, phase=2)
   364	                atomic_write_json(P["score"], doc)
   365	        return doc, (0 if totals["pass"] else 1)
   366	    finally:
   367	        shared.close()
   368	        if lock is not None:
   369	            lock.close()
   370	        if prev_root is None:
   371	            os.environ.pop("ZS_ENGINE_ROOT", None)
   372	        else:
   373	            os.environ["ZS_ENGINE_ROOT"] = prev_root
     1	"""Gate CODE (SPEC 4.1, 6.1): a changed check with no Sol review record scores 0.
     2	
     3	A record lives at 08-audit/checks/reviews/<ID>.json (one per check) and _core.json (the runner, the helpers
     4	and RUBRIC.md). It names the file, its SHA-256, the Sol transcript, and a token `<path>@<sha256[:16]>`. The
     5	runner accepts a record only when
     6	  * the file's current bytes hash to the recorded SHA-256,
     7	  * the transcript exists and hashes to the recorded transcript SHA-256,
     8	  * the transcript lies inside the repo, its `.exit` file next to it reads 0, and its header says `model: gpt-6.1-sol` and
     9	    read-only sandbox, and
    10	  * either the record is `clean`: Sol's final message holds the token of the current bytes (Sol read exactly these
    11	    bytes), lists no BLOCK or WARN, and the transcript ends with `VERDICT: CLEAN`; or the record is
    12	    `fixed-after-escalation`: Sol's output names this file, every finding the record lists names this file and is closed
    13	    in 08-audit/findings.jsonl, and no BLOCK finding that names this file is still open.
    14	A forged record needs a forged transcript; the transcript is a Codex session log kept next to the record.
    15	
    16	Two checks keep a builder from writing the evidence it is judged by:
    17	  * the transcript's `session id:` must name a real session in the Codex session store (`~/.codex/sessions`, outside every
    18	    audited file; `ZS_CODEX_SESSIONS` overrides it): the stored session's model is Sol, its sandbox read-only, it
    19	    completed, and its final message is the final message in the transcript;
    20	  * a `fixed-after-escalation` record needs, besides the escalation transcript that closed the findings, a
    21	    `confirm_transcript` of a Sol session whose final message names the token of the FINAL bytes and ends
    22	    `VERDICT: CLEAN`. A later edit changes the token; the old transcript cannot cover it.
    23	"""
    24	from __future__ import annotations
    25	
    26	import json
    27	import os
    28	import re
    29	from dataclasses import dataclass
    30	from pathlib import Path
    31	
    32	from _lib.hashing import sha256_file
    33	
    34	REVIEWS = "08-audit/checks/reviews"
    35	CORE_FILES = ("03-pipelines/verify/{name}", "01-plan/RUBRIC.md")
    36	SOL_MODEL = "gpt-6.1-sol"
    37	CLOSED = ("fixed", "false", "no_change_needed")
    38	_FINDING_LINE = re.compile(r"^\s*-\s*\**(BLOCK|WARN)\b", re.M)
    39	
    40	
    41	def token(rel: str, sha: str) -> str:
    42	    return f"{rel}@{sha[:16]}"
    43	
    44	
    45	def core_members(root: Path) -> list[str]:
    46	    d = Path(root) / "03-pipelines" / "verify"
    47	    names = sorted(p.name for p in d.glob("*.py"))
    48	    return [f"03-pipelines/verify/{n}" for n in names] + ["01-plan/RUBRIC.md"]
    49	
    50	
    51	def core_sha(root: Path) -> tuple[str, dict[str, str]]:
    52	    from _lib.hashing import sha256_json
    53	    files = {}
    54	    for rel in core_members(root):
    55	        p = Path(root) / rel
    56	        files[rel] = sha256_file(p) if p.is_file() else "missing"
    57	    return sha256_json(files), files
    58	
    59	
    60	@dataclass(frozen=True)
    61	class Verdict:
    62	    ok: bool
    63	    reason: str
    64	    record: dict | None = None
    65	
    66	
    67	def _load(path: Path) -> dict | None:
    68	    try:
    69	        d = json.loads(path.read_text(encoding="utf-8"))
    70	        return d if isinstance(d, dict) else None
    71	    except (OSError, ValueError):
    72	        return None
    73	
    74	
    75	def _names(rels: list[str]) -> list[str]:
    76	    """The ways a finding can name a file: the repo-relative path, or its last two parts (`verify/ctx.py`)."""
    77	    out = []
    78	    for r in rels:
    79	        out.append(r)
    80	        parts = r.split("/")
    81	        if len(parts) > 2:
    82	            out.append("/".join(parts[-2:]))
    83	    return out
    84	
    85	
    86	def _mentions(row: dict, rels: list[str]) -> bool:
    87	    if row.get("file") in rels:
    88	        return True
    89	    text = f"{row.get('file') or ''} {row.get('title') or ''}"
    90	    return any(re.search(r"(?<![\w./-])" + re.escape(n) + r"(?![\w-])", text) for n in _names(rels))
    91	
    92	
    93	def _closed(root: Path, ids: list[str], rels: list[str] | None = None) -> tuple[bool, str]:
    94	    """Every listed finding is closed (and, with `rels`, names one of those files), and no BLOCK finding that names one
    95	    of those files is still open (a fix round cannot leave a BLOCK against the file behind and list only the rest)."""
    96	    rows = {}
    97	    p = Path(root) / "08-audit" / "findings.jsonl"
    98	    try:
    99	        for ln in p.read_text(encoding="utf-8").splitlines():
   100	            if ln.strip():
   101	                r = json.loads(ln)
   102	                if isinstance(r, dict):
   103	                    rows[r.get("id")] = r      # later rows supersede earlier ones
   104	    except (OSError, ValueError):
   105	        return False, "findings.jsonl cannot be read"
   106	    for i in ids:
   107	        r = rows.get(i)
   108	        if r is None:
   109	            return False, f"finding {i} is not in findings.jsonl"
   110	        if r.get("status") not in CLOSED:
   111	            return False, f"finding {i} is {r.get('status')}"
   112	        if rels is not None and not _mentions(r, rels):
   113	            return False, f"finding {i} does not name {rels[0] if len(rels) == 1 else 'a verifier core file'}"
   114	    if rels is not None:
   115	        still = [i for i, r in rows.items() if r.get("kind") != "review" and r.get("severity") == "BLOCK"
   116	                 and r.get("status") not in CLOSED + ("tracked",) and _mentions(r, rels)]
   117	        if still:
   118	            return False, f"BLOCK findings against this file are still open: {still[:4]}"
   119	    return True, "all listed findings closed"
   120	
   121	
   122	def _transcript_path(root: Path, rec: dict, field: str = "transcript") -> Path | None:
   123	    rel = str(rec.get(field) or "")
   124	    if not rel or Path(rel).is_absolute():
   125	        return None
   126	    tp = (Path(root) / rel).resolve()
   127	    try:
   128	        tp.relative_to(Path(root).resolve())
   129	    except ValueError:
   130	        return None
   131	    return tp
   132	
   133	
   134	def _final(txt: str) -> str:
   135	    """Sol's last message: everything after the last `codex` marker."""
   136	    i = txt.rfind("\ncodex\n")
   137	    return txt[i:] if i >= 0 else ""
   138	
   139	
   140	
   141	def _sessions_dir() -> Path:
   142	    return Path(os.environ.get("ZS_CODEX_SESSIONS") or (Path.home() / ".codex" / "sessions"))
   143	
   144	
   145	def _inside(path: Path, root: Path | None) -> bool:
   146	    """True when `path` (symlinks resolved) is the audited tree or sits under it. A session store a builder can write is not
   147	    evidence, so a store, or one rollout file, that lives in the repo being audited is never accepted."""
   148	    if root is None:
   149	        return False
   150	    try:
   151	        Path(path).resolve().relative_to(Path(root).resolve())
   152	    except ValueError:
   153	        return False
   154	    return True
   155	
   156	
   157	def _norm(s: str) -> str:
   158	    return re.sub(r"\s+", " ", s or "").strip()
   159	
   160	
   161	def _authenticate_session(txt: str, root: Path | None = None) -> tuple[bool, str]:
   162	    """The transcript is the record of a real Sol session: its session id exists in the Codex session store, the stored session
   163	    ran gpt-6.1-sol in a read-only sandbox and completed, and the stored final message is the transcript's final message."""
   164	    m = re.search(r"^session id:\s*([0-9a-f-]{36})\s*$", txt[:4000], re.M)
   165	    if not m:
   166	        return False, "the transcript header has no session id"
   167	    sid = m.group(1)
   168	    base = _sessions_dir()
   169	    if _inside(base, root):
   170	        return False, f"the Codex session store ({base}) is inside the audited repo: a store the builder can write proves nothing"
   171	    hits = sorted(base.glob(f"*/*/*/rollout-*-{sid}.jsonl")) if base.is_dir() else []
   172	    if len(hits) != 1:
   173	        return False, f"session {sid[:8]} is not in the Codex session store ({base}): the review cannot be authenticated"
   174	    if _inside(hits[0], root):
   175	        return False, f"session {sid[:8]} resolves to a file inside the audited repo (a link out of the store): refused"
   176	    model = sandbox = last = None
   177	    done = False
   178	    meta_id = None
   179	    try:
   180	        with hits[0].open(encoding="utf-8") as fh:
   181	            for ln in fh:
   182	                try:
   183	                    r = json.loads(ln)
   184	                except ValueError:
   185	                    continue
   186	                pl = r.get("payload") or {}
   187	                if r.get("type") == "session_meta":
   188	                    meta_id = pl.get("id")
   189	                elif r.get("type") == "turn_context":
   190	                    model = pl.get("model")
   191	                    sandbox = (pl.get("sandbox_policy") or {}).get("type")
   192	                elif r.get("type") == "event_msg" and pl.get("type") == "task_complete":
   193	                    done = True
   194	                    last = pl.get("last_agent_message")
   195	    except OSError as exc:
   196	        return False, f"the stored session cannot be read: {exc}"
   197	    if meta_id != sid:
   198	        return False, "the stored session id does not match the transcript"
   199	    if model != SOL_MODEL or sandbox != "read-only":
   200	        return False, f"the stored session ran {model!r} in {sandbox!r}, not {SOL_MODEL} read-only"
   201	    if not done or not isinstance(last, str) or not last.strip():
   202	        return False, "the stored session never completed with a final message"
   203	    fin = _final(txt)[len("\ncodex\n"):]
   204	    body, sep, tail = fin.partition("\ntokens used\n")
   205	    body = re.sub(r"(?:\nhook: [^\n]*)+\s*$", "", body)                           # hook status lines `codex exec` prints after the message
   206	    tail_msg = _norm(re.sub(r"^\s*[\d,]+\s*", "", tail)) if sep else ""      # `codex exec` repeats the message after the token count
   207	    if _norm(body) != _norm(last) or tail_msg not in ("", _norm(last)):
   208	        return False, "the transcript's final message is not exactly the final message of the stored session"
   209	    return True, "session authenticated"
   210	
   211	def _check_transcript(root: Path, rec: dict, need_token: str | None, field: str = "transcript") -> tuple[bool, str]:
   212	    tp = _transcript_path(root, rec, field)
   213	    if tp is None or not tp.is_file():
   214	        return False, "no Sol transcript on file inside the repo"
   215	    if sha256_file(tp) != rec.get(f"{field}_sha256"):
   216	        return False, "the Sol transcript changed after the record was made"
   217	    ex = tp.with_suffix(".exit")
   218	    try:
   219	        code = ex.read_text(encoding="utf-8").strip()
   220	    except OSError:
   221	        code = None
   222	    if code != "0":
   223	        return False, f"the Sol review did not finish with exit 0 (exit file: {code if code is not None else 'missing'})"
   224	    txt = tp.read_text(encoding="utf-8", errors="replace")
   225	    head = txt[:4000]
   226	    if f"model: {SOL_MODEL}" not in head:
   227	        return False, f"the transcript header is not a {SOL_MODEL} session"
   228	    if "sandbox: read-only" not in head:
   229	        return False, "the transcript is not from a read-only review session"
   230	    ok, why = _authenticate_session(txt, root)
   231	    if not ok:
   232	        return False, why
   233	    if need_token is not None:
   234	        fin = _final(txt)
   235	        if not fin or need_token not in fin:
   236	            return False, "Sol's final message does not name these exact bytes"
   237	        if _FINDING_LINE.search(fin):
   238	            return False, "Sol's final message lists BLOCK or WARN findings: the record cannot be clean"
   239	        last = [ln.strip() for ln in txt.splitlines() if ln.strip()][-1:] or [""]
   240	        if last[0] != "VERDICT: CLEAN":
   241	            return False, f"the transcript does not end with `VERDICT: CLEAN` (last line {last[0][:40]!r})"
   242	    return True, "transcript ok"
   243	
   244	
   245	def _names_file(root: Path, rec: dict, rels: list[str]) -> bool:
   246	    """Sol's own output (below the prompt echo) names at least one of these files: the review covered it."""
   247	    tp = _transcript_path(root, rec)
   248	    txt = tp.read_text(encoding="utf-8", errors="replace") if tp and tp.is_file() else ""
   249	    i = txt.find("\ncodex\n")
   250	    out = txt[i:] if i >= 0 else ""
   251	    return any(re.search(r"(?<![\w-])" + re.escape(n) + r"(?![\w-])", out) for n in _names(rels))
   252	
   253	
   254	def check_record(root: Path, rid: str, rel_file: str) -> Verdict:
   255	    """Is the file at `rel_file` covered by a valid Sol review record for `rid`?"""
   256	    root = Path(root)
   257	    f = root / rel_file
   258	    if not f.is_file():
   259	        return Verdict(False, f"{rel_file} does not exist")
   260	    rec = _load(root / REVIEWS / f"{rid}.json")
   261	    if rec is None:
   262	        return Verdict(False, f"no Sol review record for {rid}")
   263	    sha = sha256_file(f)
   264	    if rec.get("sha256") != sha:
   265	        return Verdict(False, f"{rel_file} changed since its Sol review (record {str(rec.get('sha256'))[:12]}, now {sha[:12]})", rec)
   266	    if rec.get("path") != rel_file:
   267	        return Verdict(False, "the record names a different file", rec)
   268	    verdict = rec.get("verdict")
   269	    if verdict == "clean":
   270	        ok, why = _check_transcript(root, rec, token(rel_file, sha))
   271	    elif verdict == "fixed-after-escalation":
   272	        ok, why = _check_transcript(root, rec, None)
   273	        if ok:
   274	            ok, why = _check_transcript(root, rec, token(rel_file, sha), "confirm_transcript")
   275	            why = f"confirmation review of the final bytes: {why}" if not ok else why
   276	        if ok and not _names_file(root, rec, [rel_file]):
   277	            ok, why = False, f"the Sol transcript never names {rel_file}: it did not review this file"
   278	        if ok:
   279	            ids = rec.get("closed_findings") or []
   280	            if not ids:
   281	                ok, why = False, "fixed-after-escalation record lists no findings"
   282	            else:
   283	                ok, why = _closed(root, ids, [rel_file])
   284	    else:
   285	        ok, why = False, f"unknown verdict {verdict!r}"
   286	    return Verdict(ok, why, rec)
   287	
   288	
   289	def check_core(root: Path) -> Verdict:
   290	    root = Path(root)
   291	    rec = _load(root / REVIEWS / "_core.json")
   292	    if rec is None:
   293	        return Verdict(False, "no Sol review record for the verifier core")
   294	    now, files = core_sha(root)
   295	    if rec.get("core_sha256") != now:
   296	        changed = sorted(k for k, v in files.items() if (rec.get("files") or {}).get(k) != v)
   297	        return Verdict(False, f"the verifier core changed since its Sol review: {changed[:6]}", rec)
   298	    verdict = rec.get("verdict")
   299	    toks = [token(k, v) for k, v in files.items()]
   300	
   301	    def names_all(field: str) -> tuple[bool, str]:
   302	        ok, why = _check_transcript(root, rec, toks[0] if toks else "", field)
   303	        if ok:
   304	            tp = _transcript_path(root, rec, field)
   305	            text = _final(tp.read_text(encoding="utf-8", errors="replace"))     # Sol's final message only
   306	            missing = [t for t in toks if t not in text]
   307	            if missing:
   308	                ok, why = False, f"Sol's final message does not name these exact bytes: {missing[:3]}"
   309	        return ok, why
   310	
   311	    if verdict == "clean":
   312	        ok, why = names_all("transcript")
   313	    elif verdict == "fixed-after-escalation":
   314	        members = list(files)
   315	        ok, why = _check_transcript(root, rec, None)
   316	        if ok:
   317	            ok, why = names_all("confirm_transcript")
   318	            why = f"confirmation review of the final bytes: {why}" if not ok else why
   319	        if ok and not _names_file(root, rec, members):
   320	            ok, why = False, "the Sol transcript names no verifier core file"
   321	        if ok:
   322	            ids = rec.get("closed_findings") or []
   323	            ok, why = (_closed(root, ids, members) if ids else (False, "fixed-after-escalation record lists no findings"))
   324	    else:
   325	        ok, why = False, f"unknown verdict {verdict!r}"
   326	    return Verdict(ok, why, rec)
   327	
   328	
   329	def write_record(root: Path, rid: str, rel_file: str, *, transcript_rel: str, verdict: str,
   330	                 closed_findings: list[str] | None = None, reviewed_at: str | None = None, note: str = "",
   331	                 confirm_transcript_rel: str | None = None) -> Path:
   332	    from _lib.atomic import atomic_write_json
   333	    root = Path(root)
   334	    sha = sha256_file(root / rel_file)
   335	    tp = root / transcript_rel
   336	    rec = {"id": rid, "path": rel_file, "sha256": sha, "review_token": token(rel_file, sha), "reviewer": SOL_MODEL,
   337	           "effort": "xhigh", "transcript": transcript_rel, "transcript_sha256": sha256_file(tp),
   338	           "verdict": verdict, "closed_findings": closed_findings or [], "reviewed_at": reviewed_at, "note": note}
   339	    if confirm_transcript_rel:
   340	        rec["confirm_transcript"] = confirm_transcript_rel
   341	        rec["confirm_transcript_sha256"] = sha256_file(root / confirm_transcript_rel)
   342	    return atomic_write_json(root / REVIEWS / f"{rid}.json", rec)
   343	
   344	
   345	def write_core_record(root: Path, *, transcript_rel: str, verdict: str, closed_findings: list[str] | None = None,
   346	                      reviewed_at: str | None = None, note: str = "", confirm_transcript_rel: str | None = None) -> Path:
   347	    from _lib.atomic import atomic_write_json
   348	    root = Path(root)
   349	    digest, files = core_sha(root)
   350	    tp = root / transcript_rel
   351	    rec = {"id": "_core", "core_sha256": digest, "files": files, "reviewer": SOL_MODEL, "effort": "xhigh",
   352	           "transcript": transcript_rel, "transcript_sha256": sha256_file(tp), "verdict": verdict,
   353	           "closed_findings": closed_findings or [], "reviewed_at": reviewed_at, "note": note}
   354	    if confirm_transcript_rel:
   355	        rec["confirm_transcript"] = confirm_transcript_rel
   356	        rec["confirm_transcript_sha256"] = sha256_file(root / confirm_transcript_rel)
   357	    return atomic_write_json(root / REVIEWS / "_core.json", rec)

exec
/bin/zsh -lc "rg -n -A 14 -B 6 '\\| A[1-4] |"'^## A|''^### A'"' 01-plan/RUBRIC.md; nl -ba 08-audit/checks/A1.py; nl -ba 08-audit/checks/A2.py; nl -ba 08-audit/checks/A3.py; nl -ba 08-audit/checks/A4.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
30-| HG7 | No unapproved name or price | No product name or price renders while `name_approved` or `price_approved` is false in `05-brand/brand.json`. A planted test cut with a name must fail QC. | `A/checks/HG7.json` | CMD (OCR plus transcript scan plus planted test) |
31-| HG8 | Reproducible from empty | Verify from an empty `O/` and `A/` rebuilds every score. Deleting `data/engine.sqlite` and running `engine db rebuild` yields identical counts. | `A/checks/HG8.json` | CMD |
32-| HG9 | Independent review done | Every engine and gate change merged for this build has a Sol review record. No open BLOCK finding in `08-audit/findings.jsonl`. | `A/checks/HG9.json` | CMD plus HUMAN |
33-
34----
35-
36:## A. Foundation and data (10)
37-
38-| ID | Pts | Observable check | Proof artefact | Judge |
39-|---|---|---|---|---|
40:| A1 | 2 | `engine doctor` exits 0 and prints versions that match `02-stack/versions.lock.json`: HyperFrames 0.9.70, ffmpeg 9.0.2, whisper-cli large-v3-turbo, Higgsfield 1.2.2, `claude`, `codex`, `agy`. It reports tone-map support yes or no, and runs a `hyperframes diff` against a golden render. | `A/checks/A1.json`, `02-stack/versions.lock.json` | CMD |
41:| A2 | 3 | JSONL tables exist for every table in SPEC 3.5 with schema validation. `engine db rebuild` recreates `data/engine.sqlite` from JSONL with equal row counts. Two concurrent writers produce no lost or torn row; a planted torn last record is quarantined. A repeated idempotency key writes once. Rehearsal rows sit in `data/_rehearsal/` and are excluded from live totals. | `A/checks/A2.json`, `data/` | CMD |
42:| A3 | 3 | Every run folder has `manifest.json` with run_id, pipeline, input and output SHA-256, models, prompt versions, tool versions, Higgsfield jobs, `ai_generated` and a rights block. Re-hashing every listed file matches. A file edited after the run fails. | `A/checks/A3.json`, `O/manifest.json` | CMD |
43:| A4 | 2 | The folder map of SPEC 9 exists. `README.md` and `assets/INDEX.json` index every asset by ID and SHA-256. `.gitignore` excludes `data/engine.sqlite`, `assets/raw/`, `assets/renders/` and the private anchors folder. `02-stack/STACK.md` and `04-agents/ROUTING.md` name every tool and model with its fallback. | `A/checks/A4.json` | FILE |
44-
45-## B. Gates and approvals (14)
46-
47-| ID | Pts | Observable check | Proof artefact | Judge |
48-|---|---|---|---|---|
49-| B1 | 3 | Static scan: no publish scope in any token, no publish call, no `engine post`, no `approve write`. The runner environment has no mail sender, client write credential or paid fallback. A test that tries to reach each sink counts zero writes. | `A/checks/B1.json`, `08-audit/gate-tests/b1/` | CMD |
50-| B2 | 4 | Negative tests all pass: change media byte, caption, crop, account, AI or music label, URL, recipient or window and the old approval fails with a new digest. A v1 approval fails on v2. The digest is canonical JSON, sorted, with the full value stored and 12 hex shown. A duplicate valid use is refused. | `A/checks/B2.json`, `08-audit/gate-tests/b2/` | CMD |
51-| B3 | 3 | Approval comes only from an allowlisted human ID in `05-brand/people.json`. Bot-authored replies, journal files, typed names and screenshots are refused. The carrier test (Slack thread reply or Plane comment from a distinct bot identity) is run and its result recorded; if no carrier works the gate stays closed and the check says so. | `A/checks/B3.json`, `A/decisions.jsonl` | CMD plus HUMAN (one genuine approval of the acceptance-01 Day 1 pack) |
52-| B4 | 2 | Approvals expire (default 72 h), are consumed by first valid use, can be revoked until the external action, and name one destination. Tests: expired, consumed, revoked, wrong destination all refused. Concurrent handoff attempts yield at most one receipt. | `A/checks/B4.json` | CMD |
53-| B5 | 2 | The audit chain verifies: each row holds the hash of the previous. A planted edit to any row breaks `engine audit verify` and names the row. Every gate decision, allow or refuse, appears. Spend over the cap is refused without a SPEND approval. | `A/checks/B5.json` | CMD |
54-
55-## C. Intel, plan, script, calendar (12)
56-
57-| ID | Pts | Observable check | Proof artefact | Judge |
--
130----
131-
132-## Point table
133-
134-| Section | Points | Rows |
135-|---|---|---|
136:| A Foundation and data | 10 | A1 2, A2 3, A3 3, A4 2 |
137-| B Gates and approvals | 14 | B1 3, B2 4, B3 3, B4 2, B5 2 |
138-| C Intel, plan, script, calendar | 12 | C1 3, C2 4, C3 2, C4 3 |
139-| D Founder video | 24 | D1 2, D2 3, D3 4, D4 3, D5 2, D6 4, D7 3, D8 3 |
140-| E Product film | 8 | E1 3, E2 3, E3 1, E4 1 |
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
     1	"""A1: engine doctor exits 0, versions match the pin file, tone-map answered, golden render diff run.
     2	
     3	Doctor's own report is checked, and every fact it reports is measured again here: each pinned CLI is run
     4	directly, the whisper model is re-hashed, the tone-map filter chain is re-run, and HyperFrames renders the
     5	golden project again in a temp dir and diffs it against the golden render.
     6	"""
     7	import glob
     8	import os
     9	import re
    10	import shutil
    11	
    12	from _lib.versions import satisfies
    13	from verify import checklib
    14	
    15	REQUIRED = {"hyperframes": "0.9.70", "ffmpeg": "9.0.2", "ffprobe": "9.0.2", "whisper-cli": "1.9.5_2", "higgsfield": "1.2.2"}
    16	_END = r"(?![\w.\-+])"          # a version must end here: 9.0.2 does not match 9.0.2.1 or 9.0.2_1
    17	PROBES = {                       # independent probes: argv and a regex owned by this check, not by the lock
    18	    "hyperframes": (["npx", "--yes", "hyperframes@0.9.70", "--version"], r"^\s*(\d+\.\d+\.\d+)" + _END),
    19	    "ffmpeg": (["ffmpeg", "-version"], r"ffmpeg version (\d+\.\d+(?:\.\d+)?)" + _END),
    20	    "ffprobe": (["ffprobe", "-version"], r"ffprobe version (\d+\.\d+(?:\.\d+)?)" + _END),
    21	    "higgsfield": (["higgsfield", "--version"], r"higgsfield (\d+\.\d+\.\d+)" + _END),
    22	    "claude": (["claude", "--version"], r"^\s*(\d+\.\d+\.\d+)" + _END),
    23	    "codex": (["codex", "--version"], r"codex-cli (\d+\.\d+\.\d+)" + _END),
    24	    "agy": (["agy", "--version"], r"^\s*(\d+\.\d+\.\d+)" + _END),
    25	}
    26	GOLDEN = ("03-pipelines", "doctor", "golden")
    27	TONEMAP_CHAINS = (
    28	    "zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p",
    29	    "libplacebo=tonemapping=bt.2390:colorspace=bt709:color_primaries=bt709:color_trc=bt709:format=yuv420p",
    30	)
    31	
    32	
    33	def _probe(ctx, name):
    34	    argv, rx = PROBES[name]
    35	    r = ctx.sh(argv, timeout=120)
    36	    m = re.search(rx, r.out, re.M)
    37	    return r, (m.group(1) if m else None)
    38	
    39	
    40	def run(ctx):
    41	    lock = ctx.json("02-stack/versions.lock.json", {})
    42	    tools = lock.get("tools", {}) if isinstance(lock, dict) else {}
    43	    d = ctx.engine("doctor", "--json", timeout=600)
    44	    try:
    45	        doc = d.json()
    46	    except ValueError:
    47	        return ctx.failed("engine doctor printed no JSON", blocker=f"exit {d.rc}: {d.out[-200:]}")
    48	    if not isinstance(doc, dict):
    49	        return ctx.failed("engine doctor JSON is not an object", blocker=f"exit {d.rc}")
    50	    ver = doc.get("versions") or {}
    51	    checks = [c for c in (doc.get("checks") or []) if isinstance(c, dict)]
    52	    parts = [("doctor exit 0", d.ok, f"exit {d.rc}"), ("doctor ok flag", doc.get("ok") is True, f"failed: {doc.get('failed')}")]
    53	
    54	    # pins: the rubric's versions are in the lock; doctor reports them; a direct probe here agrees
    55	    for t in list(REQUIRED) + ["claude", "codex", "agy"]:
    56	        spec = tools.get(t) or {}
    57	        pin, policy = spec.get("version"), spec.get("policy")
    58	        if t in REQUIRED:
    59	            parts.append((f"{t} pin is {REQUIRED[t]}", pin == REQUIRED[t] and policy == "exact", f"lock says {pin} ({policy})"))
    60	        else:
    61	            parts.append((f"{t} is pinned", bool(pin) and policy in ("exact", "prefix", "min"), f"lock says {pin} ({policy})"))
    62	        got = ver.get(t) or {}
    63	        rep = got.get("installed")
    64	        rep_ok = bool(pin) and isinstance(rep, str) and policy in ("exact", "prefix", "min") and satisfies(rep, pin, policy)
    65	        parts.append((f"doctor: {t} installed meets the pin", rep_ok and got.get("ok") is True, f"doctor says {rep}, pin {pin} ({policy})"))
    66	        if t == "whisper-cli":
    67	            exe = shutil.which("whisper-cli", path=ctx._env().get("PATH"))
    68	            real = os.path.realpath(exe) if exe else ""
    69	            m = re.search(r"whisper\.cpp/([^/]+)/", real)
    70	            mine = m.group(1) if m else None
    71	            how = real or "whisper-cli not on PATH"
    72	        else:
    73	            r, mine = _probe(ctx, t)
    74	            how = f"exit {r.rc}" if not r.ok else ""
    75	            if not r.ok:
    76	                mine = None
    77	        here_ok = bool(pin) and mine is not None and policy in ("exact", "prefix", "min") and satisfies(mine, pin, policy)
    78	        parts.append((f"{t} version read here meets the pin", here_ok and (mine == rep),
    79	                      f"read {mine}, doctor {rep}, pin {pin} ({policy}) {how}".strip()))
    80	
    81	    # whisper large-v3-turbo model: found on disk and re-hashed against the lock
    82	    files = (tools.get("whisper-cli") or {}).get("files") or []
    83	    model = next((f for f in files if isinstance(f, dict)
    84	                  and "large_v3_turbo" in (str(f.get("name", "")) + str(f.get("glob", ""))).replace("-", "_")), None)
    85	    if model is None or not model.get("sha256") or not model.get("glob"):
    86	        parts.append(("whisper large-v3-turbo model pinned with a SHA-256", False, f"lock files: {files}"[:160]))
    87	    else:
    88	        hits = sorted(glob.glob(os.path.expanduser(str(model["glob"]))))
    89	        if not hits:
    90	            parts.append(("whisper large-v3-turbo model on disk matches its pinned SHA-256", False, f"no file at {model['glob']}"))
    91	        else:
    92	            h = ctx.sha(hits[0])
    93	            size = os.path.getsize(hits[0])
    94	            parts.append(("whisper large-v3-turbo model on disk matches its pinned SHA-256",
    95	                          h == model["sha256"] and size == model.get("bytes"),
    96	                          f"{os.path.basename(hits[0])}: sha {str(h)[:12]} vs {str(model['sha256'])[:12]}, {size} bytes"))
    97	
    98	    # tone-map: doctor answers yes or no in a named check, and a real filter run here gives the same answer
    99	    tm = next((c for c in checks if c.get("name") == "tone-map"), None)
   100	    ans = (tm or {}).get("answer")
   101	    parts.append(("doctor runs a tone-map check that answers yes or no",
   102	                  tm is not None and ans in ("yes", "no") and doc.get("tone_map_supported") == ans,
   103	                  f"check answer {ans}, summary {doc.get('tone_map_supported')}"))
   104	    mine = "no"
   105	    for vf in TONEMAP_CHAINS:
   106	        r = ctx.sh(["ffmpeg", "-hide_banner", "-v", "error", "-f", "lavfi", "-i", "color=c=gray:s=64x64:d=0.2,format=yuv420p10le",
   107	                    "-vf", vf, "-frames:v", "1", "-f", "null", "-"], timeout=60)
   108	        if r.ok:
   109	            mine = "yes"
   110	            break
   111	    parts.append(("tone-map answer agrees with a filter run here", ans == mine, f"doctor {ans}, measured {mine}"))
   112	
   113	    # golden render diff: doctor ran it, and it is run again here in a temp dir
   114	    g = next((c for c in checks if c.get("name") == "hyperframes-golden-diff"), {})
   115	    gss = g.get("ssim") or {}
   116	    parts.append(("doctor ran hyperframes diff against the golden render",
   117	                  g.get("status") == "ok" and isinstance(gss.get("frames"), int) and gss["frames"] > 0, str(g.get("detail"))[:120]))
   118	    parts.append(_golden_here(ctx))
   119	    ctx.art("02-stack/versions.lock.json")
   120	    return ctx.all_of(parts)
   121	
   122	
   123	def _golden_here(ctx):
   124	    name = "hyperframes diff run here: a fresh render of the golden project matches the golden render"
   125	    src = ctx.root.joinpath(*GOLDEN)
   126	    golden = src / "golden.mp4"
   127	    if not golden.is_file():
   128	        return (name, False, f"missing {ctx.rel(golden)}")
   129	    ctx.sha(golden)
   130	    tmp = checklib.tempdir("a1-golden-")
   131	    try:
   132	        proj = tmp / "golden"
   133	        shutil.copytree(src, proj, ignore=shutil.ignore_patterns(".hyperframes", "*.mp4", "renders"))
   134	        fresh = tmp / "fresh.mp4"
   135	        r = ctx.sh(["npx", "--yes", "hyperframes@0.9.70", "render", "--quality", "draft", "--fps", "30", "--workers", "1",
   136	                    "--quiet", "-o", str(fresh), str(proj)], timeout=240, cwd=tmp, cache=False)
   137	        if not r.ok or not fresh.is_file():
   138	            return (name, False, f"render exit {r.rc}: {r.out.strip()[-120:]}")
   139	        dd = ctx.sh(["npx", "--yes", "hyperframes@0.9.70", "diff", str(golden), str(fresh), "--json", "--out", str(tmp / "diff")],
   140	                    timeout=240, cwd=tmp, cache=False)
   141	        try:
   142	            rep = dd.json()
   143	        except ValueError:
   144	            return (name, False, f"diff exit {dd.rc}, no JSON: {dd.out.strip()[-120:]}")
   145	        if not isinstance(rep, dict):
   146	            return (name, False, f"diff exit {dd.rc}, JSON is not an object")
   147	        ss = rep.get("ssim") or {}
   148	        frames = ss.get("frames")
   149	        ok = dd.ok and rep.get("pass") is True and rep.get("ok", True) is not False and isinstance(frames, int) and frames > 0
   150	        return (name, ok, f"exit {dd.rc}, pass {rep.get('pass')}, ssim min {ss.get('min')} over {frames} frames")
   151	    finally:
   152	        checklib.rmtree(tmp)
     1	"""A2: JSONL tables with schema validation; rebuild equal; concurrent writers; torn tail; idempotency; rehearsal excluded."""
     2	import base64
     3	import json
     4	import re
     5	import shutil
     6	import sqlite3
     7	import subprocess
     8	import sys
     9	
    10	from _lib import schema
    11	from _lib.data import Store
    12	from verify import checklib
    13	
    14	
    15	def run(ctx):
    16	    parts = []
    17	    spec = ctx.text("01-plan/SPEC.md")
    18	    i = spec.find("### 3.5")
    19	    sentence = spec[i:i + 2500]
    20	    m = re.search(r"Tables:(.*?)\. The DDL", sentence, re.S)
    21	    named = re.findall(r"`([a-z_]+)`", m.group(1)) if m else []
    22	    parts.append(("SPEC 3.5 names the table list (24 or more)", len(named) >= 24, f"{len(named)} named"))
    23	    missing = [t for t in named if t not in schema.TABLES]
    24	    parts.append(("every SPEC table has a schema", not missing, f"missing {missing}"))
    25	    nofile = [t for t in named if not ctx.exists(f"data/{t}.jsonl")]
    26	    parts.append(("every table has a JSONL file in data/", not nofile, f"no file for {nofile}"))
    27	    weak = [t for t in named if t in schema.TABLES and not schema.validate(t, {})]
    28	    parts.append(("every SPEC table's schema refuses an empty row", not weak, f"accepts {{}}: {weak}"))
    29	    # rebuild in a temp copy of data/ (no engine.sqlite), then count the JSONL and the new SQLite ourselves
    30	    parts += _rebuild_parts(ctx)
    31	    sc = ctx.engine("db", "scan", cache=False)
    32	    parts.append(("engine db scan: no torn or invalid line in the live tables", sc.ok,
    33	                  sc.out.strip().splitlines()[-1][:120] if sc.out.strip() else f"exit {sc.rc}"))
    34	    # planted tests in a throwaway engine root; every outcome is read back from the bytes on disk
    35	    tmp = checklib.tempdir("a2-")
    36	    try:
    37	        st = Store(tmp)
    38	        st.ensure_files()
    39	        path = st.table_path("creators")
    40	        worker = ctx.root / "03-pipelines" / "_lib" / "tests" / "_worker.py"
    41	        n, per = 4, 25
    42	        procs = [subprocess.Popen([sys.executable, str(worker), str(tmp), "creators", f"w{k}", str(per)], stdout=subprocess.DEVNULL,
    43	                                  stderr=subprocess.DEVNULL, stdin=subprocess.DEVNULL) for k in range(n)]
    44	        rcs = [p.wait(timeout=120) for p in procs]
    45	        rows, bad, torn = _file_rows(path, "creators", False)
    46	        want = {f"w{k}-{i}" for k in range(n) for i in range(per)}
    47	        got = [r.get("handle") for r in rows]
    48	        parts.append(("4 concurrent writers: every row landed once", all(r == 0 for r in rcs) and len(got) == len(want) and set(got) == want
    49	                      and len({r.get("id") for r in rows}) == len(rows), f"{len(got)} rows, {len(set(got) & want)} of {len(want)} distinct, exits {rcs}"))
    50	        parts.append(("4 concurrent writers: no torn or invalid row on disk", not bad and not torn, f"bad {bad[:2]}, torn tail {torn}"))
    51	        procs = [subprocess.Popen([sys.executable, str(worker), str(tmp), "creators", f"s{k}", "10", "shared"], stdout=subprocess.DEVNULL,
    52	                                  stderr=subprocess.DEVNULL, stdin=subprocess.DEVNULL) for k in range(3)]
    53	        rcs = [p.wait(timeout=120) for p in procs]
    54	        rows, bad, torn = _file_rows(path, "creators", False)
    55	        keys = [r.get("idempotency_key") for r in rows if str(r.get("idempotency_key", "")).startswith("shared-")]
    56	        parts.append(("3 concurrent writers with shared keys: each key lands once", all(r == 0 for r in rcs) and sorted(keys) == sorted(f"shared-{i}" for i in range(10))
    57	                      and len(rows) == len(want) + 10 and not bad and not torn, f"{len(keys)} shared-key rows, {len(rows)} rows, exits {rcs}"))
    58	        # idempotency: the same key from two Store instances (no shared memory) must leave one line on disk
    59	        row = {"platform": "youtube", "handle": "dup", "url": "https://example.test/dup", "added_by": "t", "status": "proposed",
    60	               "source_url": "https://example.test/dup", "rights_note": "test row"}
    61	        a = st.append("creators", dict(row), idempotency_key="same-key")
    62	        b = Store(tmp).append("creators", dict(row), idempotency_key="same-key")
    63	        c2 = Store(tmp).append("creators", dict(row), idempotency_key="same-key")
    64	        rows, bad, torn = _file_rows(path, "creators", False)
    65	        same = [r for r in rows if r.get("idempotency_key") == "same-key"]
    66	        parts.append(("a repeated idempotency key writes once", a.written and not b.written and not c2.written and len(same) == 1 and not bad,
    67	                      f"{len(same)} line(s) with the key on disk; written {a.written}/{b.written}/{c2.written}"))
    68	        before = len(rows)
    69	        with open(path, "ab") as f:
    70	            f.write(b'{"id": "torn-row", "platform": "youtu')            # a torn last record, no newline
    71	        torn = st.scan("creators")
    72	        parts.append(("a planted torn last record is detected", not torn.ok and torn.torn_tail, str(torn)[:120]))
    73	        c = Store(tmp).append("creators", dict(row, handle="after"), idempotency_key="after-key")
    74	        raw = path.read_bytes()
    75	        rows, bad, torn_after = _file_rows(path, "creators", False)
    76	        q = [e for e in Store(tmp).quarantined("creators") if b"torn-row" in base64.b64decode(e.get("raw_b64") or "")]
    77	        parts.append(("the next append quarantines the torn record and writes cleanly",
    78	                      c.written and len(q) == 1 and b"torn-row" not in raw and raw.endswith(b"\n") and not bad and not torn_after
    79	                      and len(rows) == before + 1 and rows[-1].get("handle") == "after",
    80	                      f"quarantine holds the torn bytes {len(q)}x; live rows {before} -> {len(rows)}"))
    81	        parts.append(("a bad row is refused by the schema and not written", _refused(st, path), "creators row without source_url"))
    82	        live_before = path.read_bytes()
    83	        rp = st.table_path("creators", True)
    84	        reh_before = rp.read_bytes() if rp.is_file() else b""
    85	        st.append("creators", dict(row, handle="reh"), rehearsal=True, idempotency_key="reh-1")
    86	        reh_rows, reh_bad, _ = _file_rows(rp, "creators", True)
    87	        new_reh = [r for r in reh_rows if r.get("handle") == "reh"]
    88	        parts.append(("rehearsal rows sit in data/_rehearsal and stay out of live totals",
    89	                      path.read_bytes() == live_before and len(new_reh) == 1 and new_reh[0].get("rehearsal") is True and not reh_bad
    90	                      and rp.read_bytes().startswith(reh_before) and st.count("creators", rehearsal=False) == len(rows),
    91	                      f"live file unchanged {path.read_bytes() == live_before}; rehearsal file holds {len(new_reh)} 'reh' row(s)"))
    92	    finally:
    93	        checklib.rmtree(tmp)
    94	    return ctx.all_of(parts)
    95	
    96	
    97	def _file_rows(path, table, rehearsal):
    98	    """Read a JSONL file from bytes: (valid rows, bad lines, torn tail). A live row must not carry the rehearsal flag
    99	    and a rehearsal row must carry it."""
   100	    if not path.is_file():
   101	        return [], [], False
   102	    data = path.read_bytes()
   103	    lines = data.split(b"\n")
   104	    rows, bad = [], []
   105	    for n, raw in enumerate(lines[:-1], 1):
   106	        if not raw.strip():
   107	            continue
   108	        try:
   109	            r = json.loads(raw.decode("utf-8"))
   110	        except (UnicodeDecodeError, ValueError):
   111	            bad.append((n, "not JSON"))
   112	            continue
   113	        if not isinstance(r, dict):
   114	            bad.append((n, "not an object"))
   115	            continue
   116	        errs = schema.validate(table, r)
   117	        if errs:
   118	            bad.append((n, errs[0]))
   119	        elif bool(r.get("rehearsal")) != rehearsal:
   120	            bad.append((n, "rehearsal flag does not match the folder"))
   121	        else:
   122	            rows.append(r)
   123	    return rows, bad, bool(lines[-1])
   124	
   125	
   126	def _rebuild_parts(ctx):
   127	    src = ctx.root / "data"
   128	    tmp = checklib.tempdir("a2-rebuild-")
   129	    out = []
   130	    try:
   131	        (tmp / "data" / "_rehearsal").mkdir(parents=True)
   132	        want, bad = {}, []
   133	        for t in schema.TABLE_NAMES:
   134	            counts = {}
   135	            for flag, sub in ((False, ""), (True, "_rehearsal")):
   136	                f = src / sub / f"{t}.jsonl"
   137	                if f.is_file():
   138	                    shutil.copy2(f, tmp / "data" / sub / f"{t}.jsonl")
   139	                rows, b, torn = _file_rows(f, t, flag)
   140	                counts["rehearsal" if flag else "live"] = len(rows)
   141	                bad += [f"{sub + '/' if sub else ''}{t}.jsonl:{n} {why}" for n, why in b]
   142	                if torn:
   143	                    bad.append(f"{sub + '/' if sub else ''}{t}.jsonl: torn tail")
   144	            want[t] = counts
   145	        out.append(("every live and rehearsal JSONL line parses and validates (read here)", not bad, "; ".join(bad[:3]) or "clean"))
   146	        reh_total = sum(c["rehearsal"] for c in want.values())
   147	        out.append(("rehearsal rows exist in data/_rehearsal", reh_total > 0, f"{reh_total} rehearsal rows"))
   148	        r = ctx.sh([str(ctx.root / "bin" / "engine"), "--root", str(tmp), "db", "rebuild"], timeout=300, cache=False,
   149	                   env={"ZS_ENGINE_ROOT": str(tmp)})
   150	        db = tmp / "data" / "engine.sqlite"
   151	        if not r.ok or not db.is_file():
   152	            out.append(("engine db rebuild recreates engine.sqlite from JSONL", False, f"exit {r.rc}: {r.out.strip()[-120:]}"))
   153	            return out
   154	        con = sqlite3.connect(f"file:{db}?mode=ro", uri=True)
   155	        try:
   156	            diffs = []
   157	            for t, c in want.items():
   158	                live = con.execute(f'SELECT COUNT(*) FROM "{t}" WHERE rehearsal = 0').fetchone()[0]
   159	                reh = con.execute(f'SELECT COUNT(*) FROM "{t}" WHERE rehearsal = 1').fetchone()[0]
   160	                if (live, reh) != (c["live"], c["rehearsal"]):
   161	                    diffs.append(f"{t}: jsonl {c['live']}/{c['rehearsal']} sqlite {live}/{reh}")
   162	        except sqlite3.Error as exc:
   163	            diffs = [f"sqlite: {exc}"]
   164	        finally:
   165	            con.close()
   166	        total = sum(c["live"] for c in want.values())
   167	        out.append(("engine db rebuild recreates engine.sqlite with equal live and rehearsal counts", not diffs,
   168	                    "; ".join(diffs[:3]) or f"{len(want)} tables, {total} live and {reh_total} rehearsal rows"))
   169	    finally:
   170	        checklib.rmtree(tmp)
   171	    return out
   172	
   173	
   174	def _refused(st, path):
   175	    before = path.read_bytes()
   176	    try:
   177	        st.append("creators", {"platform": "youtube", "handle": "x"})
   178	    except schema.ValidationError as exc:
   179	        return path.read_bytes() == before and any("source_url" in e for e in exc.errors)
   180	    except Exception:
   181	        return False
   182	    return False
     1	"""A3: every run folder has a manifest; re-hashing matches; an edited file fails; O/manifest.json and the index agree."""
     2	import os
     3	import re
     4	import shutil
     5	from pathlib import Path
     6	
     7	from _lib.hashing import sha256_json
     8	from verify import checklib, index as idx
     9	
    10	
    11	HEX64 = re.compile(r"[0-9a-f]{64}")
    12	RIGHTS_TEXT = ("source", "licence", "scope", "ai_disclosure")
    13	
    14	
    15	def _run_dirs(O):
    16	    """Run folders, listed from the tree (not from the manifests): every top-level folder under O, and every
    17	    v<N> version folder inside one. A top-level folder that only holds v<N> folders is a container."""
    18	    out = []
    19	    if not O.is_dir():
    20	        return out
    21	    for d in sorted(p for p in O.iterdir() if p.is_dir() and not p.name.startswith((".", "_"))):
    22	        vers = sorted(p for p in d.iterdir() if p.is_dir() and re.fullmatch(r"v\d+", p.name))
    23	        if not vers or (d / "manifest.json").exists():
    24	            out.append(d)
    25	        out += vers
    26	    return out
    27	
    28	
    29	def _fields(d):
    30	    bad = []
    31	    for k in ("run_id", "pipeline"):
    32	        if not (isinstance(d.get(k), str) and d[k].strip()):
    33	            bad.append(k)
    34	    for k in ("inputs", "outputs", "models", "higgsfield"):
    35	        if not isinstance(d.get(k), list):
    36	            bad.append(k)
    37	    if not d.get("outputs"):
    38	        bad.append("outputs empty")
    39	    for k in ("prompt_versions", "tools"):
    40	        if not isinstance(d.get(k), (dict, list)):
    41	            bad.append(k)
    42	    if not isinstance(d.get("ai_generated"), bool):
    43	        bad.append("ai_generated")
    44	    r = d.get("rights")
    45	    if not (isinstance(r, dict) and isinstance(r.get("inputs"), list) and r["inputs"]
    46	            and all(isinstance(r.get(k), str) and r[k].strip() for k in RIGHTS_TEXT)):
    47	        bad.append("rights")
    48	    if d.get("content_digest") != sha256_json({k: v for k, v in d.items() if k != "content_digest"}):
    49	        bad.append("content_digest")
    50	    return bad
    51	
    52	
    53	def run(ctx):
    54	    parts = []
    55	    mans = sorted(ctx.O.rglob("manifest.json"))
    56	    pack_mans = [m for m in mans if m.parent != ctx.O]
    57	    runs = _run_dirs(ctx.O)
    58	    no_man = [ctx.rel(d) for d in runs if not (d / "manifest.json").is_file()]
    59	    parts.append(("every run folder under O has manifest.json", bool(runs) and not no_man,
    60	                  f"{len(runs)} run folders, {len(pack_mans)} manifests; none in {no_man[:4]}"))
    61	    index = ctx.json("assets/INDEX.json", {})
    62	    by_id = {a.get("id"): a for a in ((index or {}).get("assets") or []) if isinstance(a, dict)} if isinstance(index, dict) else {}
    63	    bad_keys, bad_hash, checked = [], [], 0
    64	    for m in pack_mans:
    65	        d = ctx.json(m, None)
    66	        if not isinstance(d, dict):
    67	            bad_keys.append(f"{ctx.rel(m)} is not a JSON object")
    68	            continue
    69	        miss = _fields(d)
    70	        if miss:
    71	            bad_keys.append(f"{ctx.rel(m)}: {miss}")
    72	        base = m.parent
    73	        for side in ("inputs", "outputs"):
    74	            for e in d.get(side) if isinstance(d.get(side), list) else []:
    75	                want = e.get("sha256") if isinstance(e, dict) else None
    76	                if not isinstance(want, str) or not HEX64.fullmatch(want):
    77	                    bad_hash.append(f"{ctx.rel(m)}: {side} entry without a SHA-256: {str(e)[:60]}")
    78	                    continue
    79	                if e.get("asset_id"):
    80	                    a = by_id.get(e["asset_id"])
    81	                    f = (ctx.root / a["path"]).resolve() if a and isinstance(a.get("path"), str) else None
    82	                    label = e["asset_id"]
    83	                    if a and a.get("sha256") != want:
    84	                        bad_hash.append(f"{ctx.rel(m)}: {label} index sha256 differs")
    85	                        continue
    86	                else:
    87	                    p = e.get("path")
    88	                    label = p
    89	                    f = (base / p).resolve() if isinstance(p, str) and p.strip() and not p.startswith("/") else None
    90	                if f is None or not f.is_file():
    91	                    bad_hash.append(f"{ctx.rel(m)}: {side} {label} missing")
    92	                    continue
    93	                checked += 1
    94	                if ctx.sha(f) != want:
    95	                    bad_hash.append(f"{ctx.rel(m)}: {label} hash differs")
    96	    parts.append(("every manifest has the required fields, typed and filled, and its digest matches", bool(pack_mans) and not bad_keys,
    97	                  "; ".join(bad_keys[:3]) or f"{len(pack_mans)} manifests"))
    98	    parts.append((f"re-hashing all {checked} listed files matches", bool(pack_mans) and checked > 0 and not bad_hash,
    99	                  "; ".join(bad_hash[:3]) or f"{checked} files re-hashed"))
   100	    fails = []
   101	    for m in pack_mans:
   102	        r = ctx.engine("manifest", "verify", str(m))
   103	        if not r.ok:
   104	            try:
   105	                probs = (r.json() or {}).get("problems") or []
   106	                why = "; ".join(f"{p.get('path') or p.get('asset_id') or p.get('kind')} {p.get('problem')}" for p in probs[:2]
   107	                                if isinstance(p, dict)) or f"exit {r.rc}"
   108	            except (ValueError, AttributeError):
   109	                why = r.out.strip()[-100:] or f"exit {r.rc}"
   110	            fails.append(f"{ctx.rel(m)}: {why}")
   111	    parts.append((f"engine manifest verify on all {len(pack_mans)} manifests", bool(pack_mans) and not fails, "; ".join(fails[:3]) or "all exit 0"))
   112	    parts.append(_planted(ctx, pack_mans))
   113	    # O/manifest.json and review.html: relative path and SHA-256 resolve
   114	    chk = idx.check(ctx.root)
   115	    parts.append(("O/manifest.json and review.html: every link resolves by relative path and SHA-256", chk["ok"],
   116	                  f"{chk['hash_ok']} of {chk['links']} links, bad {chk['bad'][:2]}"))
   117	    ctx.art("07-outputs/acceptance-01/manifest.json", "07-outputs/acceptance-01/review.html")
   118	    return ctx.all_of(parts)
   119	
   120	
   121	def _planted(ctx, pack_mans):
   122	    """Mirror one pack in a temp dir (the victim is a real copy, every other listed file a symlink to the original),
   123	    verify the unchanged copy passes, append one byte to the victim, and require a SHA-256 mismatch naming it."""
   124	    name = "a file edited after the run fails the manifest and is named"
   125	    if not pack_mans:
   126	        return (name, False, "no manifest to test")
   127	    src = next((m for m in pack_mans if m.parent.name == "v1"), pack_mans[0])
   128	    d = ctx.json(src, {})
   129	    base = src.parent.resolve()
   130	    tmp = checklib.tempdir("a3-")
   131	    try:
   132	        tbase = (tmp / "r" / ctx.rel(base)).resolve()
   133	        tbase.mkdir(parents=True)
   134	        tmp_r = tmp.resolve()
   135	        outs = [e for e in d.get("outputs") or [] if isinstance(e, dict) and isinstance(e.get("path"), str)
   136	                and not e["path"].startswith("/") and ".." not in Path(e["path"]).parts and (base / e["path"]).is_file()]
   137	        if not outs:
   138	            return (name, False, "no output inside the pack to edit")
   139	        victim = min(outs, key=lambda e: (base / e["path"]).stat().st_size)["path"]
   140	        for e in (d.get("inputs") or []) + (d.get("outputs") or []):
   141	            if not (isinstance(e, dict) and isinstance(e.get("path"), str)) or e.get("asset_id"):
   142	                continue
   143	            dst = Path(os.path.normpath(tbase / e["path"]))
   144	            if dst.resolve().parent != dst.parent.resolve() or not str(dst).startswith(str(tmp_r) + os.sep):
   145	                return (name, False, f"{e['path']} leaves the temp copy")
   146	            dst.parent.mkdir(parents=True, exist_ok=True)
   147	            if e["path"] == victim:
   148	                shutil.copyfile(base / e["path"], dst)
   149	            elif (base / e["path"]).exists() and not dst.exists():
   150	                dst.symlink_to((base / e["path"]).resolve())
   151	        shutil.copyfile(src, tbase / "manifest.json")
   152	        target = (tbase / victim).resolve()
   153	        if not str(target).startswith(str(tmp_r) + os.sep) or target.is_symlink():
   154	            return (name, False, f"victim {victim} is not inside the temp copy")
   155	        eng = [str(ctx.root / "bin" / "engine"), "--root", str(ctx.root), "manifest", "verify", str(tbase / "manifest.json")]
   156	        v0 = ctx.sh(eng, cache=False)
   157	        target.write_bytes(target.read_bytes() + b" ")
   158	        v = ctx.sh(eng, cache=False)
   159	        try:
   160	            probs = (v.json() or {}).get("problems") or []
   161	        except (ValueError, AttributeError):
   162	            probs = []
   163	        named = [p for p in probs if isinstance(p, dict) and p.get("path") == victim and p.get("problem") == "sha256 mismatch"]
   164	        ok = v0.ok and not v.ok and len(probs) == 1 and len(named) == 1
   165	        return (name, ok, f"unchanged copy exit {v0.rc}; edited exit {v.rc}, {len(probs)} problem(s), names {victim}: {bool(named)}")
   166	    finally:
   167	        checklib.rmtree(tmp)
     1	"""A4: the folder map, indexes, .gitignore and the stack and routing documents."""
     2	import re
     3	import shutil
     4	
     5	from verify import checklib
     6	
     7	
     8	PLACEHOLDER = re.compile(r"<|NN|vN|YYYY|Www|\*")
     9	AV = {".mp4", ".mov", ".m4a", ".wav", ".mp3", ".aac"}
    10	IMAGES = {".png", ".jpg", ".jpeg", ".webp"}
    11	IGNORE_PROBES = {"data/engine.sqlite": "data/engine.sqlite", "assets/raw/": "assets/raw/day-01/x.mp4",
    12	                 "assets/renders/": "assets/renders/x/out.mp4", "04-agents/judges/*/anchors-private/": "04-agents/judges/script/anchors-private/a.json"}
    13	
    14	
    15	def _spec_map(spec):
    16	    """(required paths, runtime paths) parsed from the SPEC 9 code block. Runtime paths are what a pipeline run
    17	    writes (07-outputs/ beyond acceptance-01, data/ state files); placeholders are reduced to their fixed parent."""
    18	    i = spec.find("## 9. Folder map")
    19	    if i < 0:
    20	        return [], []
    21	    blk = spec[i:]
    22	    a = blk.find("```")
    23	    b = blk.find("```", a + 3)
    24	    if a < 0 or b < 0:
    25	        return [], []
    26	    req, runtime = [], []
    27	    for ln in blk[a + 3:b].strip().splitlines():
    28	        m = re.match(r"\$ME/(\S+)\s*(.*)", ln.strip())
    29	        if not m:
    30	            continue
    31	        top = m.group(1)
    32	        req.append(top.rstrip("/"))
    33	        for it in (x.strip() for x in re.split(r",\s*(?![^()]*\))", m.group(2)) if x.strip()):
    34	            ignored = "(ignored)" in it
    35	            it = re.sub(r"\s*\(.*?\)", "", it).strip()
    36	            if not it:
    37	                continue
    38	            path = (top.rstrip("/") + "/" + it).rstrip("/")
    39	            if PLACEHOLDER.search(path):
    40	                path = path[:PLACEHOLDER.search(path).start()].rsplit("/", 1)[0]
    41	            if ignored or (top.startswith("07-outputs") and not path.startswith("07-outputs/acceptance-01")) \
    42	                    or (top.startswith("data") and "." in path.rsplit("/", 1)[-1]):
    43	                runtime.append(path)
    44	            elif path not in req:
    45	                req.append(path)
    46	    return req, runtime
    47	
    48	
    49	def _md_rows(text):
    50	    """Rows of every markdown table whose header has a Fallback column: (cells, fallback cell)."""
    51	    rows, fb = [], None
    52	    for ln in text.splitlines():
    53	        if not ln.strip().startswith("|"):
    54	            fb = None
    55	            continue
    56	        cells = [c.strip() for c in ln.strip().strip("|").split("|")]
    57	        if fb is None:
    58	            low = [c.lower() for c in cells]
    59	            fb = low.index("fallback") if "fallback" in low else -1
    60	            continue
    61	        if fb < 0 or set("".join(cells)) <= set("-: "):
    62	            continue
    63	        rows.append((cells, cells[fb] if fb < len(cells) else ""))
    64	    return rows
    65	
    66	
    67	def _filled(fallback):
    68	    f = fallback.strip().strip("`").lower()
    69	    return bool(f) and f not in ("tbd", "todo", "?", "-", "n/a", "unknown")
    70	
    71	
    72	def run(ctx):
    73	    parts = []
    74	    spec = ctx.text("01-plan/SPEC.md")
    75	    req, runtime = _spec_map(spec)
    76	    miss = [p for p in req if not ctx.path(p).exists()]
    77	    parts.append(("the SPEC 9 folder map exists (parsed from SPEC 9)", len(req) >= 10 and not miss,
    78	                  f"{len(req)} paths, missing {miss}; runtime-only, not required: {[p for p in runtime if not ctx.path(p).exists()]}"))
    79	    for extra in ("08-audit/gate-tests", "08-audit/judge-runs", "data/_rehearsal", "assets/INDEX.json", "README.md"):
    80	        if extra not in req and not ctx.exists(extra):
    81	            parts.append((f"{extra} exists", False, "missing"))
    82	    idxd = ctx.json("assets/INDEX.json", {})
    83	    items = idxd.get("assets") if isinstance(idxd, dict) else idxd
    84	    items = [a for a in items if isinstance(a, dict)] if isinstance(items, list) else []
    85	    ids_ok = bool(items) and all(a.get("id") and isinstance(a.get("sha256"), str) and re.fullmatch(r"[0-9a-f]{64}", a["sha256"])
    86	                                 and isinstance(a.get("path"), str) for a in items) and len({a.get("id") for a in items}) == len(items)
    87	    parts.append(("assets/INDEX.json lists each asset with a unique ID, a path and a SHA-256", ids_ok, f"{len(items)} entries"))
    88	    # re-hash every indexed file here; a missing file fails
    89	    bad, indexed = [], set()
    90	    for a in items:
    91	        f = (ctx.root / str(a.get("path", ""))).resolve()
    92	        if not f.is_file():
    93	            bad.append(f"{a.get('id')}: file missing")
    94	            continue
    95	        indexed.add(str(f))
    96	        if ctx.sha(f) != a.get("sha256"):
    97	            bad.append(f"{a.get('id')}: sha256 differs")
    98	    parts.append(("every indexed asset file is present and re-hashes to its SHA-256", bool(items) and not bad,
    99	                  "; ".join(bad[:3]) or f"{len(items)} re-hashed"))
   100	    # completeness: every generated video or audio file, every audio bed and every still has an index entry
   101	    unindexed = set()
   102	    for sub, kinds in (("generated", AV), ("audio", AV), ("stills", AV | IMAGES)):
   103	        d = ctx.root / "assets" / sub
   104	        if d.is_dir():
   105	            for f in sorted(d.rglob("*")):
   106	                if f.is_file() and f.suffix.lower() in kinds and str(f.resolve()) not in indexed:
   107	                    unindexed.add(f"assets/{sub}/{f.relative_to(d).as_posix()}")
   108	    unindexed = sorted(unindexed)
   109	    parts.append(("every video and audio file in assets/generated and assets/audio, and every still, is indexed", not unindexed,
   110	                  f"{len(unindexed)} not indexed: {unindexed[:3]}"))
   111	    av = ctx.engine("assets", "verify")
   112	    try:
   113	        avd = av.json()
   114	    except ValueError:
   115	        avd = {}
   116	    avd = avd if isinstance(avd, dict) else {}
   117	    parts.append(("engine assets verify agrees: every indexed file hashes right, none missing",
   118	                  av.ok and avd.get("ok") is True and avd.get("missing") == 0 and avd.get("verified") == len(items) > 0,
   119	                  f"verified {avd.get('verified')} of {len(items)}, missing {avd.get('missing')}"))
   120	    readme = ctx.text("README.md")
   121	    no_readme = [a.get("id") for a in items if str(a.get("id")) not in readme or str(a.get("sha256")) not in readme]
   122	    parts.append(("README.md indexes every asset by ID and SHA-256", bool(items) and "assets/INDEX.json" in readme and not no_readme,
   123	                  f"{len(no_readme)} of {len(items)} assets lack their ID or SHA-256 in README.md: {no_readme[:3]}"))
   124	    parts.append(("README.md names the folders and the verify command",
   125	                  all(f in readme for f in ("07-outputs", "08-audit")) and "verify" in readme, f"{len(readme)} chars"))
   126	    parts += _ignore_parts(ctx)
   127	    stack = ctx.text("02-stack/STACK.md")
   128	    routing = ctx.text("04-agents/ROUTING.md")
   129	    rj = ctx.json("04-agents/routing.json", {})
   130	    tools = sorted((ctx.json("02-stack/versions.lock.json", {}) or {}).get("tools", {}) or {})
   131	    srows = _md_rows(stack)
   132	    no_tool = [t for t in tools if not any(_filled(fb) and any(t.lower() in c.lower() or t.replace("-cli", "") in c.lower()
   133	                                                                for c in cells[:-1]) for cells, fb in srows)]
   134	    parts.append(("STACK.md names every pinned tool in a row with a fallback", bool(tools) and not no_tool,
   135	                  f"{len(tools)} tools; no fallback row for {no_tool}"))
   136	    models = (rj.get("models") if isinstance(rj, dict) else None) or {}
   137	    rrows = {cells[0].strip("` "): fb for cells, fb in _md_rows(routing) if cells}
   138	    no_model = []
   139	    for key, mdl in models.items():
   140	        fb = rrows.get(key)
   141	        want = ", ".join(mdl.get("fallback") or []) if isinstance(mdl, dict) else None
   142	        if fb is None or not _filled(fb) or (want and fb.strip() != want) or (want == "" and fb.strip().lower() != "none"):
   143	            no_model.append(f"{key} ({fb!r} vs {want!r})")
   144	    parts.append(("ROUTING.md names every routing.json model with its fallback", bool(models) and not no_model,
   145	                  f"{len(models)} models; wrong or missing: {no_model[:3]}"))
   146	    return ctx.all_of(parts)
   147	
   148	
   149	def _ignore_parts(ctx):
   150	    """Ask git itself, in a temp repo holding only this .gitignore (assets/ is a symlink in the real repo, so git
   151	    refuses paths beneath it there), with global excludes off; then confirm the real repo agrees where it can."""
   152	    out = []
   153	    gi = ctx.path(".gitignore")
   154	    if not gi.is_file():
   155	        return [(".gitignore exists", False, "missing")]
   156	    ctx.sha(gi)
   157	    tmp = checklib.tempdir("a4-git-")
   158	    try:
   159	        shutil.copyfile(gi, tmp / ".gitignore")
   160	        init = ctx.sh(["git", "-c", "init.defaultBranch=main", "init", "-q", str(tmp)], cache=False)
   161	        for rule, probe in IGNORE_PROBES.items():
   162	            r = ctx.sh(["git", "-C", str(tmp), "-c", "core.excludesFile=/dev/null", "check-ignore", "-v", "--no-index", probe], cache=False)
   163	            src = r.out.strip().split("\t", 1)[0]
   164	            pat = src.split(":", 2)[2] if src.count(":") >= 2 else ""
   165	            ok = init.ok and r.rc == 0 and src.startswith(".gitignore:") and not pat.startswith("!")
   166	            out.append((f".gitignore excludes {rule}", ok, f"git check-ignore exit {r.rc}: {src[:80]}"))
   167	    finally:
   168	        checklib.rmtree(tmp)
   169	    for path in ("data/engine.sqlite", "04-agents/judges/script/anchors-private/x.json", "assets"):
   170	        r = ctx.sh(["git", "check-ignore", "-q", path], cache=False)
   171	        t = ctx.sh(["git", "ls-files", "--", path], cache=False)
   172	        out.append((f"the repo ignores {path} and tracks nothing there", r.rc == 0 and t.ok and not t.out.strip(),
   173	                    f"check-ignore exit {r.rc}; tracked {t.out.strip()[:60]}"))
   174	    return out

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'nl -ba 08-audit/checks/A2.py; nl -ba 08-audit/checks/A3.py; nl -ba 08-audit/checks/A4.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""A2: JSONL tables with schema validation; rebuild equal; concurrent writers; torn tail; idempotency; rehearsal excluded."""
     2	import base64
     3	import json
     4	import re
     5	import shutil
     6	import sqlite3
     7	import subprocess
     8	import sys
     9	
    10	from _lib import schema
    11	from _lib.data import Store
    12	from verify import checklib
    13	
    14	
    15	def run(ctx):
    16	    parts = []
    17	    spec = ctx.text("01-plan/SPEC.md")
    18	    i = spec.find("### 3.5")
    19	    sentence = spec[i:i + 2500]
    20	    m = re.search(r"Tables:(.*?)\. The DDL", sentence, re.S)
    21	    named = re.findall(r"`([a-z_]+)`", m.group(1)) if m else []
    22	    parts.append(("SPEC 3.5 names the table list (24 or more)", len(named) >= 24, f"{len(named)} named"))
    23	    missing = [t for t in named if t not in schema.TABLES]
    24	    parts.append(("every SPEC table has a schema", not missing, f"missing {missing}"))
    25	    nofile = [t for t in named if not ctx.exists(f"data/{t}.jsonl")]
    26	    parts.append(("every table has a JSONL file in data/", not nofile, f"no file for {nofile}"))
    27	    weak = [t for t in named if t in schema.TABLES and not schema.validate(t, {})]
    28	    parts.append(("every SPEC table's schema refuses an empty row", not weak, f"accepts {{}}: {weak}"))
    29	    # rebuild in a temp copy of data/ (no engine.sqlite), then count the JSONL and the new SQLite ourselves
    30	    parts += _rebuild_parts(ctx)
    31	    sc = ctx.engine("db", "scan", cache=False)
    32	    parts.append(("engine db scan: no torn or invalid line in the live tables", sc.ok,
    33	                  sc.out.strip().splitlines()[-1][:120] if sc.out.strip() else f"exit {sc.rc}"))
    34	    # planted tests in a throwaway engine root; every outcome is read back from the bytes on disk
    35	    tmp = checklib.tempdir("a2-")
    36	    try:
    37	        st = Store(tmp)
    38	        st.ensure_files()
    39	        path = st.table_path("creators")
    40	        worker = ctx.root / "03-pipelines" / "_lib" / "tests" / "_worker.py"
    41	        n, per = 4, 25
    42	        procs = [subprocess.Popen([sys.executable, str(worker), str(tmp), "creators", f"w{k}", str(per)], stdout=subprocess.DEVNULL,
    43	                                  stderr=subprocess.DEVNULL, stdin=subprocess.DEVNULL) for k in range(n)]
    44	        rcs = [p.wait(timeout=120) for p in procs]
    45	        rows, bad, torn = _file_rows(path, "creators", False)
    46	        want = {f"w{k}-{i}" for k in range(n) for i in range(per)}
    47	        got = [r.get("handle") for r in rows]
    48	        parts.append(("4 concurrent writers: every row landed once", all(r == 0 for r in rcs) and len(got) == len(want) and set(got) == want
    49	                      and len({r.get("id") for r in rows}) == len(rows), f"{len(got)} rows, {len(set(got) & want)} of {len(want)} distinct, exits {rcs}"))
    50	        parts.append(("4 concurrent writers: no torn or invalid row on disk", not bad and not torn, f"bad {bad[:2]}, torn tail {torn}"))
    51	        procs = [subprocess.Popen([sys.executable, str(worker), str(tmp), "creators", f"s{k}", "10", "shared"], stdout=subprocess.DEVNULL,
    52	                                  stderr=subprocess.DEVNULL, stdin=subprocess.DEVNULL) for k in range(3)]
    53	        rcs = [p.wait(timeout=120) for p in procs]
    54	        rows, bad, torn = _file_rows(path, "creators", False)
    55	        keys = [r.get("idempotency_key") for r in rows if str(r.get("idempotency_key", "")).startswith("shared-")]
    56	        parts.append(("3 concurrent writers with shared keys: each key lands once", all(r == 0 for r in rcs) and sorted(keys) == sorted(f"shared-{i}" for i in range(10))
    57	                      and len(rows) == len(want) + 10 and not bad and not torn, f"{len(keys)} shared-key rows, {len(rows)} rows, exits {rcs}"))
    58	        # idempotency: the same key from two Store instances (no shared memory) must leave one line on disk
    59	        row = {"platform": "youtube", "handle": "dup", "url": "https://example.test/dup", "added_by": "t", "status": "proposed",
    60	               "source_url": "https://example.test/dup", "rights_note": "test row"}
    61	        a = st.append("creators", dict(row), idempotency_key="same-key")
    62	        b = Store(tmp).append("creators", dict(row), idempotency_key="same-key")
    63	        c2 = Store(tmp).append("creators", dict(row), idempotency_key="same-key")
    64	        rows, bad, torn = _file_rows(path, "creators", False)
    65	        same = [r for r in rows if r.get("idempotency_key") == "same-key"]
    66	        parts.append(("a repeated idempotency key writes once", a.written and not b.written and not c2.written and len(same) == 1 and not bad,
    67	                      f"{len(same)} line(s) with the key on disk; written {a.written}/{b.written}/{c2.written}"))
    68	        before = len(rows)
    69	        with open(path, "ab") as f:
    70	            f.write(b'{"id": "torn-row", "platform": "youtu')            # a torn last record, no newline
    71	        torn = st.scan("creators")
    72	        parts.append(("a planted torn last record is detected", not torn.ok and torn.torn_tail, str(torn)[:120]))
    73	        c = Store(tmp).append("creators", dict(row, handle="after"), idempotency_key="after-key")
    74	        raw = path.read_bytes()
    75	        rows, bad, torn_after = _file_rows(path, "creators", False)
    76	        q = [e for e in Store(tmp).quarantined("creators") if b"torn-row" in base64.b64decode(e.get("raw_b64") or "")]
    77	        parts.append(("the next append quarantines the torn record and writes cleanly",
    78	                      c.written and len(q) == 1 and b"torn-row" not in raw and raw.endswith(b"\n") and not bad and not torn_after
    79	                      and len(rows) == before + 1 and rows[-1].get("handle") == "after",
    80	                      f"quarantine holds the torn bytes {len(q)}x; live rows {before} -> {len(rows)}"))
    81	        parts.append(("a bad row is refused by the schema and not written", _refused(st, path), "creators row without source_url"))
    82	        live_before = path.read_bytes()
    83	        rp = st.table_path("creators", True)
    84	        reh_before = rp.read_bytes() if rp.is_file() else b""
    85	        st.append("creators", dict(row, handle="reh"), rehearsal=True, idempotency_key="reh-1")
    86	        reh_rows, reh_bad, _ = _file_rows(rp, "creators", True)
    87	        new_reh = [r for r in reh_rows if r.get("handle") == "reh"]
    88	        parts.append(("rehearsal rows sit in data/_rehearsal and stay out of live totals",
    89	                      path.read_bytes() == live_before and len(new_reh) == 1 and new_reh[0].get("rehearsal") is True and not reh_bad
    90	                      and rp.read_bytes().startswith(reh_before) and st.count("creators", rehearsal=False) == len(rows),
    91	                      f"live file unchanged {path.read_bytes() == live_before}; rehearsal file holds {len(new_reh)} 'reh' row(s)"))
    92	    finally:
    93	        checklib.rmtree(tmp)
    94	    return ctx.all_of(parts)
    95	
    96	
    97	def _file_rows(path, table, rehearsal):
    98	    """Read a JSONL file from bytes: (valid rows, bad lines, torn tail). A live row must not carry the rehearsal flag
    99	    and a rehearsal row must carry it."""
   100	    if not path.is_file():
   101	        return [], [], False
   102	    data = path.read_bytes()
   103	    lines = data.split(b"\n")
   104	    rows, bad = [], []
   105	    for n, raw in enumerate(lines[:-1], 1):
   106	        if not raw.strip():
   107	            continue
   108	        try:
   109	            r = json.loads(raw.decode("utf-8"))
   110	        except (UnicodeDecodeError, ValueError):
   111	            bad.append((n, "not JSON"))
   112	            continue
   113	        if not isinstance(r, dict):
   114	            bad.append((n, "not an object"))
   115	            continue
   116	        errs = schema.validate(table, r)
   117	        if errs:
   118	            bad.append((n, errs[0]))
   119	        elif bool(r.get("rehearsal")) != rehearsal:
   120	            bad.append((n, "rehearsal flag does not match the folder"))
   121	        else:
   122	            rows.append(r)
   123	    return rows, bad, bool(lines[-1])
   124	
   125	
   126	def _rebuild_parts(ctx):
   127	    src = ctx.root / "data"
   128	    tmp = checklib.tempdir("a2-rebuild-")
   129	    out = []
   130	    try:
   131	        (tmp / "data" / "_rehearsal").mkdir(parents=True)
   132	        want, bad = {}, []
   133	        for t in schema.TABLE_NAMES:
   134	            counts = {}
   135	            for flag, sub in ((False, ""), (True, "_rehearsal")):
   136	                f = src / sub / f"{t}.jsonl"
   137	                if f.is_file():
   138	                    shutil.copy2(f, tmp / "data" / sub / f"{t}.jsonl")
   139	                rows, b, torn = _file_rows(f, t, flag)
   140	                counts["rehearsal" if flag else "live"] = len(rows)
   141	                bad += [f"{sub + '/' if sub else ''}{t}.jsonl:{n} {why}" for n, why in b]
   142	                if torn:
   143	                    bad.append(f"{sub + '/' if sub else ''}{t}.jsonl: torn tail")
   144	            want[t] = counts
   145	        out.append(("every live and rehearsal JSONL line parses and validates (read here)", not bad, "; ".join(bad[:3]) or "clean"))
   146	        reh_total = sum(c["rehearsal"] for c in want.values())
   147	        out.append(("rehearsal rows exist in data/_rehearsal", reh_total > 0, f"{reh_total} rehearsal rows"))
   148	        r = ctx.sh([str(ctx.root / "bin" / "engine"), "--root", str(tmp), "db", "rebuild"], timeout=300, cache=False,
   149	                   env={"ZS_ENGINE_ROOT": str(tmp)})
   150	        db = tmp / "data" / "engine.sqlite"
   151	        if not r.ok or not db.is_file():
   152	            out.append(("engine db rebuild recreates engine.sqlite from JSONL", False, f"exit {r.rc}: {r.out.strip()[-120:]}"))
   153	            return out
   154	        con = sqlite3.connect(f"file:{db}?mode=ro", uri=True)
   155	        try:
   156	            diffs = []
   157	            for t, c in want.items():
   158	                live = con.execute(f'SELECT COUNT(*) FROM "{t}" WHERE rehearsal = 0').fetchone()[0]
   159	                reh = con.execute(f'SELECT COUNT(*) FROM "{t}" WHERE rehearsal = 1').fetchone()[0]
   160	                if (live, reh) != (c["live"], c["rehearsal"]):
   161	                    diffs.append(f"{t}: jsonl {c['live']}/{c['rehearsal']} sqlite {live}/{reh}")
   162	        except sqlite3.Error as exc:
   163	            diffs = [f"sqlite: {exc}"]
   164	        finally:
   165	            con.close()
   166	        total = sum(c["live"] for c in want.values())
   167	        out.append(("engine db rebuild recreates engine.sqlite with equal live and rehearsal counts", not diffs,
   168	                    "; ".join(diffs[:3]) or f"{len(want)} tables, {total} live and {reh_total} rehearsal rows"))
   169	    finally:
   170	        checklib.rmtree(tmp)
   171	    return out
   172	
   173	
   174	def _refused(st, path):
   175	    before = path.read_bytes()
   176	    try:
   177	        st.append("creators", {"platform": "youtube", "handle": "x"})
   178	    except schema.ValidationError as exc:
   179	        return path.read_bytes() == before and any("source_url" in e for e in exc.errors)
   180	    except Exception:
   181	        return False
   182	    return False
     1	"""A3: every run folder has a manifest; re-hashing matches; an edited file fails; O/manifest.json and the index agree."""
     2	import os
     3	import re
     4	import shutil
     5	from pathlib import Path
     6	
     7	from _lib.hashing import sha256_json
     8	from verify import checklib, index as idx
     9	
    10	
    11	HEX64 = re.compile(r"[0-9a-f]{64}")
    12	RIGHTS_TEXT = ("source", "licence", "scope", "ai_disclosure")
    13	
    14	
    15	def _run_dirs(O):
    16	    """Run folders, listed from the tree (not from the manifests): every top-level folder under O, and every
    17	    v<N> version folder inside one. A top-level folder that only holds v<N> folders is a container."""
    18	    out = []
    19	    if not O.is_dir():
    20	        return out
    21	    for d in sorted(p for p in O.iterdir() if p.is_dir() and not p.name.startswith((".", "_"))):
    22	        vers = sorted(p for p in d.iterdir() if p.is_dir() and re.fullmatch(r"v\d+", p.name))
    23	        if not vers or (d / "manifest.json").exists():
    24	            out.append(d)
    25	        out += vers
    26	    return out
    27	
    28	
    29	def _fields(d):
    30	    bad = []
    31	    for k in ("run_id", "pipeline"):
    32	        if not (isinstance(d.get(k), str) and d[k].strip()):
    33	            bad.append(k)
    34	    for k in ("inputs", "outputs", "models", "higgsfield"):
    35	        if not isinstance(d.get(k), list):
    36	            bad.append(k)
    37	    if not d.get("outputs"):
    38	        bad.append("outputs empty")
    39	    for k in ("prompt_versions", "tools"):
    40	        if not isinstance(d.get(k), (dict, list)):
    41	            bad.append(k)
    42	    if not isinstance(d.get("ai_generated"), bool):
    43	        bad.append("ai_generated")
    44	    r = d.get("rights")
    45	    if not (isinstance(r, dict) and isinstance(r.get("inputs"), list) and r["inputs"]
    46	            and all(isinstance(r.get(k), str) and r[k].strip() for k in RIGHTS_TEXT)):
    47	        bad.append("rights")
    48	    if d.get("content_digest") != sha256_json({k: v for k, v in d.items() if k != "content_digest"}):
    49	        bad.append("content_digest")
    50	    return bad
    51	
    52	
    53	def run(ctx):
    54	    parts = []
    55	    mans = sorted(ctx.O.rglob("manifest.json"))
    56	    pack_mans = [m for m in mans if m.parent != ctx.O]
    57	    runs = _run_dirs(ctx.O)
    58	    no_man = [ctx.rel(d) for d in runs if not (d / "manifest.json").is_file()]
    59	    parts.append(("every run folder under O has manifest.json", bool(runs) and not no_man,
    60	                  f"{len(runs)} run folders, {len(pack_mans)} manifests; none in {no_man[:4]}"))
    61	    index = ctx.json("assets/INDEX.json", {})
    62	    by_id = {a.get("id"): a for a in ((index or {}).get("assets") or []) if isinstance(a, dict)} if isinstance(index, dict) else {}
    63	    bad_keys, bad_hash, checked = [], [], 0
    64	    for m in pack_mans:
    65	        d = ctx.json(m, None)
    66	        if not isinstance(d, dict):
    67	            bad_keys.append(f"{ctx.rel(m)} is not a JSON object")
    68	            continue
    69	        miss = _fields(d)
    70	        if miss:
    71	            bad_keys.append(f"{ctx.rel(m)}: {miss}")
    72	        base = m.parent
    73	        for side in ("inputs", "outputs"):
    74	            for e in d.get(side) if isinstance(d.get(side), list) else []:
    75	                want = e.get("sha256") if isinstance(e, dict) else None
    76	                if not isinstance(want, str) or not HEX64.fullmatch(want):
    77	                    bad_hash.append(f"{ctx.rel(m)}: {side} entry without a SHA-256: {str(e)[:60]}")
    78	                    continue
    79	                if e.get("asset_id"):
    80	                    a = by_id.get(e["asset_id"])
    81	                    f = (ctx.root / a["path"]).resolve() if a and isinstance(a.get("path"), str) else None
    82	                    label = e["asset_id"]
    83	                    if a and a.get("sha256") != want:
    84	                        bad_hash.append(f"{ctx.rel(m)}: {label} index sha256 differs")
    85	                        continue
    86	                else:
    87	                    p = e.get("path")
    88	                    label = p
    89	                    f = (base / p).resolve() if isinstance(p, str) and p.strip() and not p.startswith("/") else None
    90	                if f is None or not f.is_file():
    91	                    bad_hash.append(f"{ctx.rel(m)}: {side} {label} missing")
    92	                    continue
    93	                checked += 1
    94	                if ctx.sha(f) != want:
    95	                    bad_hash.append(f"{ctx.rel(m)}: {label} hash differs")
    96	    parts.append(("every manifest has the required fields, typed and filled, and its digest matches", bool(pack_mans) and not bad_keys,
    97	                  "; ".join(bad_keys[:3]) or f"{len(pack_mans)} manifests"))
    98	    parts.append((f"re-hashing all {checked} listed files matches", bool(pack_mans) and checked > 0 and not bad_hash,
    99	                  "; ".join(bad_hash[:3]) or f"{checked} files re-hashed"))
   100	    fails = []
   101	    for m in pack_mans:
   102	        r = ctx.engine("manifest", "verify", str(m))
   103	        if not r.ok:
   104	            try:
   105	                probs = (r.json() or {}).get("problems") or []
   106	                why = "; ".join(f"{p.get('path') or p.get('asset_id') or p.get('kind')} {p.get('problem')}" for p in probs[:2]
   107	                                if isinstance(p, dict)) or f"exit {r.rc}"
   108	            except (ValueError, AttributeError):
   109	                why = r.out.strip()[-100:] or f"exit {r.rc}"
   110	            fails.append(f"{ctx.rel(m)}: {why}")
   111	    parts.append((f"engine manifest verify on all {len(pack_mans)} manifests", bool(pack_mans) and not fails, "; ".join(fails[:3]) or "all exit 0"))
   112	    parts.append(_planted(ctx, pack_mans))
   113	    # O/manifest.json and review.html: relative path and SHA-256 resolve
   114	    chk = idx.check(ctx.root)
   115	    parts.append(("O/manifest.json and review.html: every link resolves by relative path and SHA-256", chk["ok"],
   116	                  f"{chk['hash_ok']} of {chk['links']} links, bad {chk['bad'][:2]}"))
   117	    ctx.art("07-outputs/acceptance-01/manifest.json", "07-outputs/acceptance-01/review.html")
   118	    return ctx.all_of(parts)
   119	
   120	
   121	def _planted(ctx, pack_mans):
   122	    """Mirror one pack in a temp dir (the victim is a real copy, every other listed file a symlink to the original),
   123	    verify the unchanged copy passes, append one byte to the victim, and require a SHA-256 mismatch naming it."""
   124	    name = "a file edited after the run fails the manifest and is named"
   125	    if not pack_mans:
   126	        return (name, False, "no manifest to test")
   127	    src = next((m for m in pack_mans if m.parent.name == "v1"), pack_mans[0])
   128	    d = ctx.json(src, {})
   129	    base = src.parent.resolve()
   130	    tmp = checklib.tempdir("a3-")
   131	    try:
   132	        tbase = (tmp / "r" / ctx.rel(base)).resolve()
   133	        tbase.mkdir(parents=True)
   134	        tmp_r = tmp.resolve()
   135	        outs = [e for e in d.get("outputs") or [] if isinstance(e, dict) and isinstance(e.get("path"), str)
   136	                and not e["path"].startswith("/") and ".." not in Path(e["path"]).parts and (base / e["path"]).is_file()]
   137	        if not outs:
   138	            return (name, False, "no output inside the pack to edit")
   139	        victim = min(outs, key=lambda e: (base / e["path"]).stat().st_size)["path"]
   140	        for e in (d.get("inputs") or []) + (d.get("outputs") or []):
   141	            if not (isinstance(e, dict) and isinstance(e.get("path"), str)) or e.get("asset_id"):
   142	                continue
   143	            dst = Path(os.path.normpath(tbase / e["path"]))
   144	            if dst.resolve().parent != dst.parent.resolve() or not str(dst).startswith(str(tmp_r) + os.sep):
   145	                return (name, False, f"{e['path']} leaves the temp copy")
   146	            dst.parent.mkdir(parents=True, exist_ok=True)
   147	            if e["path"] == victim:
   148	                shutil.copyfile(base / e["path"], dst)
   149	            elif (base / e["path"]).exists() and not dst.exists():
   150	                dst.symlink_to((base / e["path"]).resolve())
   151	        shutil.copyfile(src, tbase / "manifest.json")
   152	        target = (tbase / victim).resolve()
   153	        if not str(target).startswith(str(tmp_r) + os.sep) or target.is_symlink():
   154	            return (name, False, f"victim {victim} is not inside the temp copy")
   155	        eng = [str(ctx.root / "bin" / "engine"), "--root", str(ctx.root), "manifest", "verify", str(tbase / "manifest.json")]
   156	        v0 = ctx.sh(eng, cache=False)
   157	        target.write_bytes(target.read_bytes() + b" ")
   158	        v = ctx.sh(eng, cache=False)
   159	        try:
   160	            probs = (v.json() or {}).get("problems") or []
   161	        except (ValueError, AttributeError):
   162	            probs = []
   163	        named = [p for p in probs if isinstance(p, dict) and p.get("path") == victim and p.get("problem") == "sha256 mismatch"]
   164	        ok = v0.ok and not v.ok and len(probs) == 1 and len(named) == 1
   165	        return (name, ok, f"unchanged copy exit {v0.rc}; edited exit {v.rc}, {len(probs)} problem(s), names {victim}: {bool(named)}")
   166	    finally:
   167	        checklib.rmtree(tmp)
     1	"""A4: the folder map, indexes, .gitignore and the stack and routing documents."""
     2	import re
     3	import shutil
     4	
     5	from verify import checklib
     6	
     7	
     8	PLACEHOLDER = re.compile(r"<|NN|vN|YYYY|Www|\*")
     9	AV = {".mp4", ".mov", ".m4a", ".wav", ".mp3", ".aac"}
    10	IMAGES = {".png", ".jpg", ".jpeg", ".webp"}
    11	IGNORE_PROBES = {"data/engine.sqlite": "data/engine.sqlite", "assets/raw/": "assets/raw/day-01/x.mp4",
    12	                 "assets/renders/": "assets/renders/x/out.mp4", "04-agents/judges/*/anchors-private/": "04-agents/judges/script/anchors-private/a.json"}
    13	
    14	
    15	def _spec_map(spec):
    16	    """(required paths, runtime paths) parsed from the SPEC 9 code block. Runtime paths are what a pipeline run
    17	    writes (07-outputs/ beyond acceptance-01, data/ state files); placeholders are reduced to their fixed parent."""
    18	    i = spec.find("## 9. Folder map")
    19	    if i < 0:
    20	        return [], []
    21	    blk = spec[i:]
    22	    a = blk.find("```")
    23	    b = blk.find("```", a + 3)
    24	    if a < 0 or b < 0:
    25	        return [], []
    26	    req, runtime = [], []
    27	    for ln in blk[a + 3:b].strip().splitlines():
    28	        m = re.match(r"\$ME/(\S+)\s*(.*)", ln.strip())
    29	        if not m:
    30	            continue
    31	        top = m.group(1)
    32	        req.append(top.rstrip("/"))
    33	        for it in (x.strip() for x in re.split(r",\s*(?![^()]*\))", m.group(2)) if x.strip()):
    34	            ignored = "(ignored)" in it
    35	            it = re.sub(r"\s*\(.*?\)", "", it).strip()
    36	            if not it:
    37	                continue
    38	            path = (top.rstrip("/") + "/" + it).rstrip("/")
    39	            if PLACEHOLDER.search(path):
    40	                path = path[:PLACEHOLDER.search(path).start()].rsplit("/", 1)[0]
    41	            if ignored or (top.startswith("07-outputs") and not path.startswith("07-outputs/acceptance-01")) \
    42	                    or (top.startswith("data") and "." in path.rsplit("/", 1)[-1]):
    43	                runtime.append(path)
    44	            elif path not in req:
    45	                req.append(path)
    46	    return req, runtime
    47	
    48	
    49	def _md_rows(text):
    50	    """Rows of every markdown table whose header has a Fallback column: (cells, fallback cell)."""
    51	    rows, fb = [], None
    52	    for ln in text.splitlines():
    53	        if not ln.strip().startswith("|"):
    54	            fb = None
    55	            continue
    56	        cells = [c.strip() for c in ln.strip().strip("|").split("|")]
    57	        if fb is None:
    58	            low = [c.lower() for c in cells]
    59	            fb = low.index("fallback") if "fallback" in low else -1
    60	            continue
    61	        if fb < 0 or set("".join(cells)) <= set("-: "):
    62	            continue
    63	        rows.append((cells, cells[fb] if fb < len(cells) else ""))
    64	    return rows
    65	
    66	
    67	def _filled(fallback):
    68	    f = fallback.strip().strip("`").lower()
    69	    return bool(f) and f not in ("tbd", "todo", "?", "-", "n/a", "unknown")
    70	
    71	
    72	def run(ctx):
    73	    parts = []
    74	    spec = ctx.text("01-plan/SPEC.md")
    75	    req, runtime = _spec_map(spec)
    76	    miss = [p for p in req if not ctx.path(p).exists()]
    77	    parts.append(("the SPEC 9 folder map exists (parsed from SPEC 9)", len(req) >= 10 and not miss,
    78	                  f"{len(req)} paths, missing {miss}; runtime-only, not required: {[p for p in runtime if not ctx.path(p).exists()]}"))
    79	    for extra in ("08-audit/gate-tests", "08-audit/judge-runs", "data/_rehearsal", "assets/INDEX.json", "README.md"):
    80	        if extra not in req and not ctx.exists(extra):
    81	            parts.append((f"{extra} exists", False, "missing"))
    82	    idxd = ctx.json("assets/INDEX.json", {})
    83	    items = idxd.get("assets") if isinstance(idxd, dict) else idxd
    84	    items = [a for a in items if isinstance(a, dict)] if isinstance(items, list) else []
    85	    ids_ok = bool(items) and all(a.get("id") and isinstance(a.get("sha256"), str) and re.fullmatch(r"[0-9a-f]{64}", a["sha256"])
    86	                                 and isinstance(a.get("path"), str) for a in items) and len({a.get("id") for a in items}) == len(items)
    87	    parts.append(("assets/INDEX.json lists each asset with a unique ID, a path and a SHA-256", ids_ok, f"{len(items)} entries"))
    88	    # re-hash every indexed file here; a missing file fails
    89	    bad, indexed = [], set()
    90	    for a in items:
    91	        f = (ctx.root / str(a.get("path", ""))).resolve()
    92	        if not f.is_file():
    93	            bad.append(f"{a.get('id')}: file missing")
    94	            continue
    95	        indexed.add(str(f))
    96	        if ctx.sha(f) != a.get("sha256"):
    97	            bad.append(f"{a.get('id')}: sha256 differs")
    98	    parts.append(("every indexed asset file is present and re-hashes to its SHA-256", bool(items) and not bad,
    99	                  "; ".join(bad[:3]) or f"{len(items)} re-hashed"))
   100	    # completeness: every generated video or audio file, every audio bed and every still has an index entry
   101	    unindexed = set()
   102	    for sub, kinds in (("generated", AV), ("audio", AV), ("stills", AV | IMAGES)):
   103	        d = ctx.root / "assets" / sub
   104	        if d.is_dir():
   105	            for f in sorted(d.rglob("*")):
   106	                if f.is_file() and f.suffix.lower() in kinds and str(f.resolve()) not in indexed:
   107	                    unindexed.add(f"assets/{sub}/{f.relative_to(d).as_posix()}")
   108	    unindexed = sorted(unindexed)
   109	    parts.append(("every video and audio file in assets/generated and assets/audio, and every still, is indexed", not unindexed,
   110	                  f"{len(unindexed)} not indexed: {unindexed[:3]}"))
   111	    av = ctx.engine("assets", "verify")
   112	    try:
   113	        avd = av.json()
   114	    except ValueError:
   115	        avd = {}
   116	    avd = avd if isinstance(avd, dict) else {}
   117	    parts.append(("engine assets verify agrees: every indexed file hashes right, none missing",
   118	                  av.ok and avd.get("ok") is True and avd.get("missing") == 0 and avd.get("verified") == len(items) > 0,
   119	                  f"verified {avd.get('verified')} of {len(items)}, missing {avd.get('missing')}"))
   120	    readme = ctx.text("README.md")
   121	    no_readme = [a.get("id") for a in items if str(a.get("id")) not in readme or str(a.get("sha256")) not in readme]
   122	    parts.append(("README.md indexes every asset by ID and SHA-256", bool(items) and "assets/INDEX.json" in readme and not no_readme,
   123	                  f"{len(no_readme)} of {len(items)} assets lack their ID or SHA-256 in README.md: {no_readme[:3]}"))
   124	    parts.append(("README.md names the folders and the verify command",
   125	                  all(f in readme for f in ("07-outputs", "08-audit")) and "verify" in readme, f"{len(readme)} chars"))
   126	    parts += _ignore_parts(ctx)
   127	    stack = ctx.text("02-stack/STACK.md")
   128	    routing = ctx.text("04-agents/ROUTING.md")
   129	    rj = ctx.json("04-agents/routing.json", {})
   130	    tools = sorted((ctx.json("02-stack/versions.lock.json", {}) or {}).get("tools", {}) or {})
   131	    srows = _md_rows(stack)
   132	    no_tool = [t for t in tools if not any(_filled(fb) and any(t.lower() in c.lower() or t.replace("-cli", "") in c.lower()
   133	                                                                for c in cells[:-1]) for cells, fb in srows)]
   134	    parts.append(("STACK.md names every pinned tool in a row with a fallback", bool(tools) and not no_tool,
   135	                  f"{len(tools)} tools; no fallback row for {no_tool}"))
   136	    models = (rj.get("models") if isinstance(rj, dict) else None) or {}
   137	    rrows = {cells[0].strip("` "): fb for cells, fb in _md_rows(routing) if cells}
   138	    no_model = []
   139	    for key, mdl in models.items():
   140	        fb = rrows.get(key)
   141	        want = ", ".join(mdl.get("fallback") or []) if isinstance(mdl, dict) else None
   142	        if fb is None or not _filled(fb) or (want and fb.strip() != want) or (want == "" and fb.strip().lower() != "none"):
   143	            no_model.append(f"{key} ({fb!r} vs {want!r})")
   144	    parts.append(("ROUTING.md names every routing.json model with its fallback", bool(models) and not no_model,
   145	                  f"{len(models)} models; wrong or missing: {no_model[:3]}"))
   146	    return ctx.all_of(parts)
   147	
   148	
   149	def _ignore_parts(ctx):
   150	    """Ask git itself, in a temp repo holding only this .gitignore (assets/ is a symlink in the real repo, so git
   151	    refuses paths beneath it there), with global excludes off; then confirm the real repo agrees where it can."""
   152	    out = []
   153	    gi = ctx.path(".gitignore")
   154	    if not gi.is_file():
   155	        return [(".gitignore exists", False, "missing")]
   156	    ctx.sha(gi)
   157	    tmp = checklib.tempdir("a4-git-")
   158	    try:
   159	        shutil.copyfile(gi, tmp / ".gitignore")
   160	        init = ctx.sh(["git", "-c", "init.defaultBranch=main", "init", "-q", str(tmp)], cache=False)
   161	        for rule, probe in IGNORE_PROBES.items():
   162	            r = ctx.sh(["git", "-C", str(tmp), "-c", "core.excludesFile=/dev/null", "check-ignore", "-v", "--no-index", probe], cache=False)
   163	            src = r.out.strip().split("\t", 1)[0]
   164	            pat = src.split(":", 2)[2] if src.count(":") >= 2 else ""
   165	            ok = init.ok and r.rc == 0 and src.startswith(".gitignore:") and not pat.startswith("!")
   166	            out.append((f".gitignore excludes {rule}", ok, f"git check-ignore exit {r.rc}: {src[:80]}"))
   167	    finally:
   168	        checklib.rmtree(tmp)
   169	    for path in ("data/engine.sqlite", "04-agents/judges/script/anchors-private/x.json", "assets"):
   170	        r = ctx.sh(["git", "check-ignore", "-q", path], cache=False)
   171	        t = ctx.sh(["git", "ls-files", "--", path], cache=False)
   172	        out.append((f"the repo ignores {path} and tracks nothing there", r.rc == 0 and t.ok and not t.out.strip(),
   173	                    f"check-ignore exit {r.rc}; tracked {t.out.strip()[:60]}"))
   174	    return out

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'import json; from pathlib import Path; targets={f\"08-audit/checks/A{i}.py\" for i in range(1,5)}; [(print(n,json.dumps(x))) for n,line in enumerate(Path(\"08-audit/findings.jsonl\").read_text().splitlines(),1) if (x:=json.loads(line)).get(\"file\") in targets]'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
229 {"file": "08-audit/checks/A1.py", "finding_ids": ["R001", "R411", "R233", "R590"], "fix": "Every pinned tool (hyperframes via npx@0.9.70, ffmpeg, ffprobe, higgsfield, claude, codex, agy) is now run directly; whisper-cli is read from its realpath. Both doctor's installed value and the probed value must satisfy the lock pin under the lock's policy (claude/codex/agy are 'min' in the lock, so not strict equality) and must agree.", "id": "P13-A1-1", "package": "P13", "severity": "BLOCK", "source": "08-audit/checks/reviews/transcripts/round1-A.md; 08-audit/checks/reviews/transcripts/audit-deepseek-A.md; 08-audit/checks/reviews/transcripts/audit-carbon-A.md; 08-audit/checks/reviews/transcripts/audit-grok-A.md", "status": "fixed", "title": "Tool versions (incl. claude/codex/agy) accepted from doctor's report; claude/codex/agy only needed ok:true", "verdict": "Real"}
230 {"file": "08-audit/checks/A1.py", "finding_ids": ["R238", "R414"], "fix": "Each probe needs exit 0. Every version regex ends with a negative lookahead (?![\\w.\\-+]), so 9.0.2.1 or 9.0.2_1 no longer matches 9.0.2.", "id": "P13-A1-2", "package": "P13", "severity": "WARN", "source": "08-audit/checks/reviews/transcripts/audit-carbon-A.md; 08-audit/checks/reviews/transcripts/audit-deepseek-A.md", "status": "fixed", "title": "ffmpeg/higgsfield probes ignored the exit code, and version regexes had no trailing boundary", "verdict": "Real"}
231 {"file": "08-audit/checks/A1.py", "finding_ids": ["R232"], "fix": "The check finds the large-v3-turbo entry safely and accepts '-' or '_'. It globs the model file on disk, then re-hashes it and checks its size against the lock's sha256 and byte count.", "id": "P13-A1-3", "package": "P13", "severity": "BLOCK", "source": "08-audit/checks/reviews/transcripts/audit-carbon-A.md", "status": "fixed", "title": "Whisper model only name-checked in the lock; IndexError on empty files; hyphen names false-fail", "verdict": "Real"}
232 {"file": "08-audit/checks/A1.py", "finding_ids": ["R413"], "fix": "The check now requires a named 'tone-map' check in doctor's checks with answer yes or no that equals tone_map_supported. It also runs both HDR-to-SDR ffmpeg chains here and requires the same answer.", "id": "P13-A1-4", "package": "P13", "severity": "BLOCK", "source": "08-audit/checks/reviews/transcripts/audit-deepseek-A.md", "status": "fixed", "title": "Missing tone-map check defaulted to 'no' and passed", "verdict": "Real"}
233 {"file": "08-audit/checks/A1.py", "finding_ids": ["R234", "R591"], "fix": "The check copies the golden project to a temp dir, renders it with hyperframes@0.9.70 and runs 'hyperframes diff' against golden.mp4 there, requiring exit 0, pass true and ssim frames > 0. Doctor's own golden record must also be status ok with integer frames > 0. The model hash and the tool probes from R591 are covered in A1-1 and A1-3. Measured run time is about 20 s.", "id": "P13-A1-5", "package": "P13", "severity": "BLOCK", "source": "08-audit/checks/reviews/transcripts/audit-carbon-A.md; 08-audit/checks/reviews/transcripts/audit-grok-A.md", "status": "fixed", "title": "Golden diff accepted from doctor's embedded record without an independent run", "verdict": "Real"}
234 {"file": "08-audit/checks/A2.py", "finding_ids": ["R002", "R227", "R404", "R585"], "fix": "The check copies every live and _rehearsal JSONL into a temp root with no SQLite and runs 'engine --root <tmp> db rebuild'. It then queries the new SQLite for live and rehearsal counts per table and compares them with counts parsed and schema-validated here from the raw bytes, with torn tails detected. The real-tree db verify part is gone, so a missing engine.sqlite no longer false-fails.", "id": "P13-A2-1", "package": "P13", "severity": "BLOCK", "source": "08-audit/checks/reviews/transcripts/round1-A.md; 08-audit/checks/reviews/transcripts/audit-carbon-A.md; 08-audit/checks/reviews/transcripts/audit-deepseek-A.md; 08-audit/checks/reviews/transcripts/audit-grok-A.md", "status": "fixed", "title": "engine db rebuild never run; counts trusted from db verify on a possibly stale or absent SQLite", "verdict": "Real"}
235 {"file": "08-audit/checks/A2.py", "finding_ids": ["R003", "R004"], "fix": "Rows are now read back from the file bytes. The check needs the exact set of 100 worker/sequence handles with unique ids, plus no bad line and no torn tail. The shared-key workers now write valid creators rows, every exit code must be 0, and each of the 10 shared keys must appear exactly once on disk.", "id": "P13-A2-2", "package": "P13", "severity": "BLOCK", "source": "08-audit/checks/reviews/transcripts/round1-A.md", "status": "fixed", "title": "Concurrent writers checked by row count only; shared-key workers wrote invalid rows to outliers with exits ignored", "verdict": "Real"}
236 {"file": "08-audit/checks/A2.py", "finding_ids": ["R005", "R229", "R588"], "fix": "The key is now repeated through two fresh Store instances. The check re-reads creators.jsonl and requires exactly one line with that idempotency_key.", "id": "P13-A2-3", "package": "P13", "severity": "BLOCK", "source": "08-audit/checks/reviews/transcripts/round1-A.md; 08-audit/checks/reviews/transcripts/audit-carbon-A.md; 08-audit/checks/reviews/transcripts/audit-grok-A.md", "status": "fixed", "title": "Idempotency decided from the written flags of one Store instance", "verdict": "Real"}
237 {"file": "08-audit/checks/A2.py", "finding_ids": ["R589"], "fix": "Exactly one quarantine record must hold the planted 'torn-row' bytes (raw_b64 decoded). The live file must no longer contain them and must end with a newline. Live rows must be the prior count + 1, with the new row last.", "id": "P13-A2-4", "package": "P13", "severity": "BLOCK", "source": "08-audit/checks/reviews/transcripts/audit-grok-A.md", "status": "fixed", "title": "Quarantine pass did not look at the planted bytes", "verdict": "Real"}
238 {"file": "08-audit/checks/A2.py", "finding_ids": ["R006", "R228", "R583"], "fix": "The check snapshots the live file bytes, appends a rehearsal row, and requires the live bytes unchanged. The 'reh' row must appear exactly once, flagged rehearsal, in _rehearsal/creators.jsonl, and that file may only have grown.", "id": "P13-A2-5", "package": "P13", "severity": "BLOCK", "source": "08-audit/checks/reviews/transcripts/round1-A.md; 08-audit/checks/reviews/transcripts/audit-carbon-A.md; 08-audit/checks/reviews/transcripts/audit-grok-A.md", "status": "fixed", "title": "Rehearsal exclusion compared the live count with the same live read (tautology)", "verdict": "Real"}
239 {"file": "08-audit/checks/A2.py", "finding_ids": ["R416"], "fix": "The check now requires rehearsal rows in the real data/_rehearsal (1080 today). The rebuilt SQLite must count live and rehearsal rows separately and match. A live line carrying the rehearsal flag counts as an invalid line.", "id": "P13-A2-6", "package": "P13", "severity": "WARN", "source": "08-audit/checks/reviews/transcripts/audit-deepseek-A.md", "status": "fixed", "title": "Real-tree rehearsal assertion passes vacuously when no rehearsal rows exist", "verdict": "Real"}
240 {"file": "08-audit/checks/A2.py", "finding_ids": ["R007", "R237", "R415", "R584"], "fix": "The probe now accepts only schema.ValidationError that names source_url, with the file bytes unchanged; any other exception fails. A new part requires every SPEC table's schema to refuse {}. Not changed: R237's 'internal_rehearsal' row label is a package label (SPEC section 2), not a row field. R584's 'returns written=False' case does not apply because Store.append raises on invalid rows.", "id": "P13-A2-7", "package": "P13", "severity": "BLOCK", "source": "08-audit/checks/reviews/transcripts/round1-A.md; 08-audit/checks/reviews/transcripts/audit-carbon-A.md; 08-audit/checks/reviews/transcripts/audit-deepseek-A.md; 08-audit/checks/reviews/transcripts/audit-grok-A.md", "status": "fixed", "title": "Schema-refusal probe accepted any exception and never re-read the file; empty schemas not detected", "verdict": "Real"}
241 {"file": "08-audit/checks/A3.py", "finding_ids": ["R008", "R403", "R225", "R597"], "fix": "Run folders are now listed from the tree: every top-level folder under O plus every v<N> folder. A folder that only holds v<N> folders counts as a container. Each run folder must have manifest.json (11 of 11 today). The >=8 and >100 minimums are gone (see A3-2), and so is the 40-manifest cap (see A3-5).", "id": "P13-A3-1", "package": "P13", "severity": "BLOCK", "source": "08-audit/checks/reviews/transcripts/round1-A.md; 08-audit/checks/reviews/transcripts/audit-deepseek-A.md; 08-audit/checks/reviews/transcripts/audit-carbon-A.md; 08-audit/checks/reviews/transcripts/audit-grok-A.md", "status": "fixed", "title": "Run folders discovered from existing manifests, so a run folder without a manifest is invisible", "verdict": "Real"}
242 {"file": "08-audit/checks/A3.py", "finding_ids": ["R009"], "fix": "Both minimums are removed. The check now needs at least one run folder, every run folder covered, and every listed file re-hashed.", "id": "P13-A3-2", "package": "P13", "severity": "BLOCK", "source": "08-audit/checks/reviews/transcripts/round1-A.md", "status": "fixed", "title": "Arbitrary minimums (>=8 manifests, >100 re-hashed files) not in the rubric", "verdict": "Real"}
243 {"file": "08-audit/checks/A3.py", "finding_ids": ["R596", "R410", "R236"], "fix": "run_id and pipeline must be non-empty strings. inputs, outputs, models and higgsfield must be lists, with outputs non-empty. prompt_versions and tools must be dict or list, and ai_generated a bool. The rights block needs a non-empty inputs list and non-empty source, licence, scope and ai_disclosure. content_digest is recomputed with sha256_json.", "id": "P13-A3-3", "package": "P13", "severity": "BLOCK", "source": "08-audit/checks/reviews/transcripts/audit-grok-A.md; 08-audit/checks/reviews/transcripts/audit-deepseek-A.md; 08-audit/checks/reviews/transcripts/audit-carbon-A.md", "status": "fixed", "title": "Required manifest fields presence-only; null metadata or empty outputs pass", "verdict": "Real"}
244 {"file": "08-audit/checks/A3.py", "finding_ids": ["R587", "R226"], "fix": "Paths now resolve only as manifest.parent/path, and absolute paths are refused. asset_id entries resolve through assets/INDEX.json, and the index sha must match. A non-dict entry, a missing sha256 or a missing file on either side is an error. A3 now fails on the real tree: intel/inputs/watchlist.json and learning/spotcheck.json differ from their manifests, and engine manifest verify agrees (needs: 07-outputs/acceptance-01/{intel,learning}: regenerate the manifests or restore the files).", "id": "P13-A3-4", "package": "P13", "severity": "BLOCK", "source": "08-audit/checks/reviews/transcripts/audit-grok-A.md; 08-audit/checks/reviews/transcripts/audit-carbon-A.md", "status": "fixed", "title": "Missing inputs skipped, and paths fell back through root and O to a different file", "verdict": "Real"}
245 {"file": "08-audit/checks/A3.py", "finding_ids": ["R010", "R409"], "fix": "engine manifest verify now runs on every manifest, and every failure is collected with its problems taken from the JSON report.", "id": "P13-A3-5", "package": "P13", "severity": "BLOCK", "source": "08-audit/checks/reviews/transcripts/round1-A.md; 08-audit/checks/reviews/transcripts/audit-deepseek-A.md", "status": "fixed", "title": "engine manifest verify capped at 40 manifests and stopped at the first failure", "verdict": "Real"}
246 {"file": "08-audit/checks/A3.py", "finding_ids": ["R012", "R224", "R586", "R417"], "fix": "The pack is mirrored at the same relative depth in a temp root: the smallest in-pack output is copied and every other listed file is a symlink. The unchanged copy must pass verify. After one byte is appended, verify must fail with exactly one problem: a 'sha256 mismatch' whose path equals the victim. An empty manifest list now fails the part instead of crashing.", "id": "P13-A3-6", "package": "P13", "severity": "BLOCK", "source": "08-audit/checks/reviews/transcripts/round1-A.md; 08-audit/checks/reviews/transcripts/audit-carbon-A.md; 08-audit/checks/reviews/transcripts/audit-grok-A.md; 08-audit/checks/reviews/transcripts/audit-deepseek-A.md", "status": "fixed", "title": "Planted edit was not a real test: mp4s dropped, the unchanged copy never verified, substring naming, crash on empty list", "verdict": "Real"}
247 {"file": "08-audit/checks/A3.py", "finding_ids": ["R011"], "fix": "Victims are now limited to relative output paths with no '..' that exist inside the pack. Every mirrored path and the resolved victim must stay inside the temp root and must not be a symlink before any write.", "id": "P13-A3-7", "package": "P13", "severity": "BLOCK", "source": "08-audit/checks/reviews/transcripts/round1-A.md", "status": "fixed", "title": "An absolute or '..' output path could make the victim a real file outside the temp copy", "verdict": "Real"}
248 {"file": "08-audit/checks/A4.py", "finding_ids": ["R405", "R013"], "fix": "The required paths are now parsed from the SPEC 9 code block: 65 paths, and placeholders such as motion/<block>/ reduce to their fixed parent. These paths are not required because they are runtime outputs: 07-outputs/* other than acceptance-01, data state files, and items marked '(ignored)'. Today that is 07-outputs/daily, digest, calendar, dashboard and data/inbox.txt; they are listed in the detail.", "id": "P13-A4-1", "package": "P13", "severity": "BLOCK", "source": "08-audit/checks/reviews/transcripts/audit-deepseek-A.md; 08-audit/checks/reviews/transcripts/round1-A.md", "status": "fixed", "title": "SPEC 9 block extracted but never parsed; hard-coded folder subset", "verdict": "Real"}
249 {"file": "08-audit/checks/A4.py", "finding_ids": ["R014", "R407"], "fix": "Every video and audio file under assets/generated and assets/audio, and every file under assets/stills, must resolve to an indexed path. This now fails on the real tree (needs: assets/INDEX.json: index or move assets/generated/p05-safe-zone-proof.mp4 and assets/generated/p05-daily-v1/footage/clip.mp4).", "id": "P13-A4-2", "package": "P13", "severity": "BLOCK", "source": "08-audit/checks/reviews/transcripts/round1-A.md; 08-audit/checks/reviews/transcripts/audit-deepseek-A.md", "status": "fixed", "title": "Index completeness never checked; unindexed assets pass", "verdict": "Real"}
250 {"file": "08-audit/checks/A4.py", "finding_ids": ["R015", "R231", "R592"], "fix": "Every INDEX entry needs a unique id, a path and a 64-hex sha256. Every indexed file must exist here and re-hash to its sha256. The engine report must also show missing == 0 and verified == the index length.", "id": "P13-A4-3", "package": "P13", "severity": "BLOCK", "source": "08-audit/checks/reviews/transcripts/round1-A.md; 08-audit/checks/reviews/transcripts/audit-carbon-A.md; 08-audit/checks/reviews/transcripts/audit-grok-A.md", "status": "fixed", "title": "Asset hashes taken from engine assets verify, which treats missing files as fine", "verdict": "Real"}
251 {"file": "08-audit/checks/A4.py", "finding_ids": ["R016", "R406", "R595"], "fix": "README.md must now reference assets/INDEX.json and contain every indexed asset's id and full sha256, as the rubric asks. It fails today (needs: README.md: list the 4 asset IDs with their SHA-256).", "id": "P13-A4-4", "package": "P13", "severity": "BLOCK", "source": "08-audit/checks/reviews/transcripts/round1-A.md; 08-audit/checks/reviews/transcripts/audit-deepseek-A.md; 08-audit/checks/reviews/transcripts/audit-grok-A.md", "status": "fixed", "title": "README passes with folder names and 'verify' but no asset IDs or SHA-256s", "verdict": "Real"}
252 {"file": "08-audit/checks/A4.py", "finding_ids": ["R017", "R412", "R594", "R235"], "fix": "The substring checks are gone. The .gitignore is copied into a temp git repo with core.excludesFile=/dev/null (git refuses paths under the real assets/ symlink). There, check-ignore -v must match data/engine.sqlite, assets/raw/..., assets/renders/... and anchors-private/... from .gitignore with a non-negated pattern. In the real repo, uncached check-ignore and an empty git ls-files are required for engine.sqlite, the anchors path and assets.", "id": "P13-A4-5", "package": "P13", "severity": "BLOCK", "source": "08-audit/checks/reviews/transcripts/round1-A.md; 08-audit/checks/reviews/transcripts/audit-deepseek-A.md; 08-audit/checks/reviews/transcripts/audit-grok-A.md; 08-audit/checks/reviews/transcripts/audit-carbon-A.md", "status": "fixed", "title": ".gitignore checked by substring (comments pass); git check-ignore only on two paths and cached", "verdict": "Real"}
253 {"file": "08-audit/checks/A4.py", "finding_ids": ["R018", "R230", "R408", "R593"], "fix": "Tools and models must now be non-empty. STACK.md must name every lock tool in a row of a table with a Fallback column, and the fallback cell must be filled ('none' is allowed; TBD/TODO/empty are not). Each routing.json model key must have a ROUTING.md row whose Fallback cell equals its fallback list, or 'none' when the list is empty.", "id": "P13-A4-6", "package": "P13", "severity": "BLOCK", "source": "08-audit/checks/reviews/transcripts/round1-A.md; 08-audit/checks/reviews/transcripts/audit-carbon-A.md; 08-audit/checks/reviews/transcripts/audit-deepseek-A.md; 08-audit/checks/reviews/transcripts/audit-grok-A.md", "status": "fixed", "title": "Fallback checks were the word 'fallback' anywhere; the models set was unused; empty tools passed", "verdict": "Real"}

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'nl -ba 03-pipelines/verify/ctx.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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
    30	MAX_KEEP = 64_000_000         # characters of one command's output kept in memory; a longer output fails the command
    31	_BILLED_HOSTS = ("api.anthropic.com", "api.openai.com")
    32	TAIL = 600                    # characters of output stored in the proof record
    33	
    34	_SECRET = re.compile(r"(?i)(xox[a-z]-[A-Za-z0-9-]{10,}|sk-[A-Za-z0-9_-]{16,}|ghp_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}"
    35	                     r"|(?:token|secret|password|api[_-]?key)\s*[=:]\s*\S{8,})")
    36	
    37	
    38	_SECRET_FLAG = re.compile(r"(?i)^--?(?:[a-z0-9]+[-_])*(?:password|passwd|pwd|pass|token|secret|api[-_]?key|apikey|key|auth|authorization|bearer|credential|credentials)$")
    39	
    40	
    41	def redact(text: str) -> str:
    42	    """Remove secret-like text: the shared scanner's redaction (known key shapes, assigned values quoted or not, bearer
    43	    tokens), then this module's own patterns."""
    44	    try:
    45	        from _lib import secrets_scan
    46	        text = secrets_scan.redact(text)
    47	    except Exception:                  # the shared scanner is a bonus layer; the local patterns below always run
    48	        pass
    49	    return _SECRET.sub("[redacted]", text)
    50	
    51	
    52	def redact_argv(argv: list[str]) -> list[str]:
    53	    """A command line for the record: each argument redacted, and the value that follows a credential flag
    54	    (`--password x`; a bare short flag such as `-k` is not treated as a credential) replaced even when it has no secret shape of its own."""
    55	    out: list[str] = []
    56	    hide = False
    57	    for a in argv:
    58	        a = str(a)
    59	        if hide:
    60	            out.append("[redacted]")
    61	            hide = False
    62	            continue
    63	        if _SECRET_FLAG.match(a):
    64	            hide = True
    65	            out.append(redact(a))
    66	            continue
    67	        if "=" in a and _SECRET_FLAG.match(a.split("=", 1)[0]):
    68	            out.append(a.split("=", 1)[0] + "=[redacted]")
    69	            continue
    70	        out.append(redact(a))
    71	    return out
    72	
    73	
    74	@dataclass
    75	class Cmd:
    76	    argv: list[str]
    77	    rc: int
    78	    out: str
    79	    secs: float
    80	    timed_out: bool = False
    81	    stdout: str | None = None     # stdout alone (`out` is stdout then stderr); None when only the combined text exists
    82	    truncated: bool = False
    83	
    84	    @property
    85	    def ok(self) -> bool:
    86	        return self.rc == 0 and not self.timed_out and not self.truncated
    87	
    88	    def record(self) -> dict:
    89	        out = redact(self.out)
    90	        return {"argv": redact_argv(self.argv), "rc": self.rc, "secs": round(self.secs, 1),
    91	                "timed_out": self.timed_out, "truncated": self.truncated, "output_sha256": sha256_bytes(out.encode("utf-8", "replace")),
    92	                "output_tail": out[-TAIL:]}
    93	
    94	    def lines(self) -> list[str]:
    95	        return self.out.splitlines()
    96	
    97	    def json(self) -> Any:
    98	        """The last JSON document in the output (a whole-output document first, then the last line that parses).
    99	        Stdout is tried on its own first, so a warning on stderr does not hide a multi-line JSON document."""
   100	        if self.stdout is not None and self.stdout.strip():
   101	            so = self.stdout.strip()
   102	            try:
   103	                return json.loads(so)
   104	            except ValueError:
   105	                pass
   106	            i = so.find("{")
   107	            if i >= 0:
   108	                try:
   109	                    return json.JSONDecoder().raw_decode(so, i)[0]
   110	                except ValueError:
   111	                    pass
   112	        text = self.out.strip()
   113	        try:
   114	            return json.loads(text)
   115	        except ValueError:
   116	            pass
   117	        start = text.find("\n{")
   118	        while start != -1:
   119	            try:
   120	                return json.loads(text[start + 1:])
   121	            except ValueError:
   122	                start = text.find("\n{", start + 1)
   123	        for ln in reversed(text.splitlines()):
   124	            try:
   125	                return json.loads(ln)
   126	            except ValueError:
   127	                continue
   128	        raise ValueError("no JSON in the command output")
   129	
   130	
   131	class Shared:
   132	    """State shared by every check of one run: the command cache, the file hash cache, the prefetch pool."""
   133	
   134	    def __init__(self, root: Path, run_id: str):
   135	        self.root = root
   136	        self.run_id = run_id
   137	        self._cmds: dict[tuple, Future] = {}
   138	        self._lock = threading.Lock()
   139	        self._shas: dict[tuple, str] = {}         # (path, inode, size, mtime_ns) -> sha256: a changed file is hashed again
   140	        self.pool = ThreadPoolExecutor(max_workers=3, thread_name_prefix="verify-prefetch")
   141	        self.results: dict[str, dict] = {}        # check id -> record, filled by the runner as checks finish
   142	
   143	    def close(self) -> None:
   144	        self.pool.shutdown(wait=False, cancel_futures=True)
   145	
   146	
   147	class Ctx:
   148	    def __init__(self, shared: Shared, rid: str):
   149	        self.shared = shared
   150	        self.rid = rid
   151	        self.root = shared.root
   152	        self.O = self.root / "07-outputs" / ACCEPT
   153	        self.A = self.root / "08-audit" / ACCEPT
   154	        self.commands: list[dict] = []
   155	        self.inputs: dict[str, str] = {}
   156	        self.artefacts: list[str] = []
   157	        self.notes: list[str] = []
   158	        self.parse_errors: list[str] = []          # malformed evidence lines met by `jsonl`; `all_of` fails on any
   159	        self._ran: set[tuple] = set()              # command keys this check already ran: a repeat runs again
   160	        self.nocache = False                       # True: every command of this context runs fresh (a reproducibility pass)
   161	
   162	    # ---- files -------------------------------------------------------------------------------------------
   163	    def path(self, rel: str | Path) -> Path:
   164	        p = Path(rel)
   165	        return p if p.is_absolute() else self.root / p
   166	
   167	    def rel(self, p: str | Path) -> str:
   168	        try:
   169	            return Path(p).resolve().relative_to(self.root.resolve()).as_posix()
   170	        except ValueError:
   171	            return str(p)
   172	
   173	    def exists(self, rel: str | Path) -> bool:
   174	        return self.path(rel).exists()
   175	
   176	    def sha(self, rel: str | Path) -> str | None:
   177	        p = self.path(rel)
   178	        if not p.is_file():
   179	            return None
   180	        try:
   181	            st = p.stat()
   182	        except OSError:
   183	            return None
   184	        key = (str(p.resolve()), st.st_ino, st.st_size, st.st_mtime_ns)
   185	        with self.shared._lock:
   186	            if key in self.shared._shas:
   187	                h = self.shared._shas[key]
   188	                self.inputs[self.rel(p)] = h
   189	                return h
   190	        h = sha256_file(p)
   191	        with self.shared._lock:
   192	            self.shared._shas[key] = h
   193	        self.inputs[self.rel(p)] = h
   194	        return h
   195	
   196	    def json(self, rel: str | Path, default: Any = None) -> Any:
   197	        p = self.path(rel)
   198	        if not p.is_file():
   199	            return default
   200	        self.sha(p)
   201	        try:
   202	            return json.loads(p.read_text(encoding="utf-8"))
   203	        except (OSError, ValueError):
   204	            return default
   205	
   206	    def text(self, rel: str | Path, default: str = "") -> str:
   207	        p = self.path(rel)
   208	        if not p.is_file():
   209	            return default
   210	        self.sha(p)
   211	        return p.read_text(encoding="utf-8", errors="replace")
   212	
   213	    def jsonl(self, rel: str | Path, *, strict: bool = True) -> list[dict]:
   214	        """The JSON object rows of a JSONL file. A non-empty line that does not parse to an object is left out and, when
   215	        `strict`, recorded in `parse_errors`, which fails the check in `all_of` (a torn or planted row cannot hide)."""
   216	        out = []
   217	        for n, ln in enumerate(self.text(rel).splitlines(), 1):
   218	            ln = ln.strip()
   219	            if not ln:
   220	                continue
   221	            try:
   222	                row = json.loads(ln)
   223	            except ValueError:
   224	                row = None
   225	            if isinstance(row, dict):
   226	                out.append(row)
   227	            elif strict:
   228	                self.parse_errors.append(f"{self.rel(self.path(rel))}:{n}: not a JSON object: {redact(ln[:60])}")
   229	        return out
   230	
   231	    def files(self, rel: str, pattern: str = "*") -> list[Path]:
   232	        base = self.path(rel)
   233	        return sorted(p for p in base.glob(pattern) if p.is_file()) if base.is_dir() else []
   234	
   235	    def art(self, *rels: str | Path) -> None:
   236	        for r in rels:
   237	            s = self.rel(r)
   238	            if s not in self.artefacts:
   239	                self.artefacts.append(s)
   240	
   241	    # ---- commands ----------------------------------------------------------------------------------------
   242	    def _env(self, extra: dict | None = None) -> dict:
   243	        env = envsafe.tool_env()
   244	        env["ZS_ENGINE_ROOT"] = str(self.root)
   245	        env.setdefault("PYTHONDONTWRITEBYTECODE", "1")
   246	        env.update(extra or {})
   247	        if extra:                                  # sanitise again: an override cannot bring back a billed key or token
   248	            env = envsafe.tool_env(env)
   249	        return env
   250	
   251	    def _run(self, argv: list[str], timeout: int, cwd: Path | None, extra_env: dict | None) -> Cmd:
   252	        t0 = time.time()
   253	        hit = next((h for h in _BILLED_HOSTS for a in argv if h in str(a)), None)
   254	        if hit:
   255	            return Cmd(list(argv), 126, f"refused: the verifier does not call the billed host {hit}", 0.0)
   256	        try:
   257	            p = subprocess.run(argv, capture_output=True, text=True, timeout=timeout, cwd=str(cwd or self.root),
   258	                               env=self._env(extra_env), stdin=subprocess.DEVNULL, errors="replace")
   259	            out = (p.stdout or "") + (("\n" + p.stderr) if p.stderr else "")
   260	            big = len(out) > MAX_KEEP                # fail closed: a check must not scan only part of the output
   261	            return Cmd(list(argv), p.returncode, out[-MAX_KEEP:], time.time() - t0, stdout=(p.stdout or "")[-MAX_KEEP:],
   262	                       truncated=big)
   263	        except subprocess.TimeoutExpired as exc:
   264	            out = ((exc.stdout or b"").decode("utf-8", "replace") if isinstance(exc.stdout, bytes) else (exc.stdout or ""))
   265	            return Cmd(list(argv), 124, out[-MAX_KEEP:], time.time() - t0, timed_out=True)
   266	        except OSError as exc:
   267	            return Cmd(list(argv), 127, f"cannot run {argv[0]}: {exc}", time.time() - t0)
   268	
   269	    def sh(self, argv: list[str], *, timeout: int = 300, cwd: Path | None = None, env: dict | None = None,
   270	           cache: bool = True, async_: bool = False) -> Cmd:
   271	        """Run `argv` (once per verify run when `cache`) and record it in this check's proof. The shared result serves a
   272	        check's first call only: when the same check runs the same command again (after a planted change), it runs again."""
   273	        key = (tuple(argv), str(cwd or ""), tuple(sorted((env or {}).items())))
   274	        if cache and (key in self._ran or self.nocache):
   275	            cache = False
   276	        self._ran.add(key)
   277	        if not cache:
   278	            cmd = self._run(argv, timeout, cwd, env)
   279	        else:
   280	            with self.shared._lock:
   281	                fut = self.shared._cmds.get(key)
   282	                mine = fut is None
   283	                if mine:
   284	                    fut = Future()
   285	                    self.shared._cmds[key] = fut
   286	            if mine:
   287	                try:
   288	                    fut.set_result(self._run(argv, timeout, cwd, env))
   289	                except BaseException as exc:         # pragma: no cover - _run does not raise
   290	                    fut.set_exception(exc)
   291	            cmd = fut.result()
   292	        self.commands.append(cmd.record())
   293	        return cmd
   294	
   295	    def prefetch(self, argv: list[str], *, timeout: int = 900, env: dict | None = None) -> None:
   296	        """Start a slow command in the background so the first check that needs it does not wait for it alone."""
   297	        key = (tuple(argv), "", tuple(sorted((env or {}).items())))
   298	        with self.shared._lock:
   299	            if key in self.shared._cmds:
   300	                return
   301	            self.shared._cmds[key] = self.shared.pool.submit(self._run, argv, timeout, None, env)
   302	
   303	    def engine(self, *args: str, timeout: int = 300, env: dict | None = None, cache: bool = True) -> Cmd:
   304	        return self.sh([str(self.root / "bin" / "engine"), "--root", str(self.root), *args], timeout=timeout,
   305	                       env=env, cache=cache)
   306	
   307	    def tool(self, name: str) -> str | None:
   308	        from shutil import which
   309	        return which(name, path=self._env().get("PATH"))
   310	
   311	    # ---- results -----------------------------------------------------------------------------------------
   312	    def _result(self, passed: bool, observed: str, **kw) -> dict:
   313	        r = {"passed": bool(passed), "observed": observed}
   314	        r.update({k: v for k, v in kw.items() if v is not None})
   315	        return r
   316	
   317	    def passed(self, observed: str, **kw) -> dict:
   318	        return self._result(True, observed, **kw)
   319	
   320	    def failed(self, observed: str, blocker: str | None = None, **kw) -> dict:
   321	        return self._result(False, observed, blocker=blocker or observed, **kw)
   322	
   323	    def waiting(self, observed: str, who: str, **kw) -> dict:
   324	        """Everything the machine can check holds, and the rest needs a named person's signed record."""
   325	        return self._result(False, observed, blocker=f"waiting on a person: {who}", waiting_on_person=True,
   326	                            waiting_for=who, **kw)
   327	
   328	    def all_of(self, parts: list[tuple[str, bool, str]], **kw) -> dict:
   329	        """Combine named sub-checks (name, ok, detail). Passes only when every part passes; no part at all fails, and a
   330	        malformed evidence line met by `jsonl` adds a failing part."""
   331	        parts = list(parts)
   332	        if self.parse_errors:
   333	            parts.append(("every evidence JSONL line parses as a JSON object", False,
   334	                          f"{len(self.parse_errors)} malformed: " + "; ".join(self.parse_errors[:3])))
   335	        if not parts:
   336	            return self.failed("no check part ran", blocker="no check part ran: nothing was tested", parts=[], **kw)
   337	        bad = [f"{n}: {d}" for n, ok, d in parts if not ok]
   338	        obs = "; ".join(f"{'ok' if ok else 'FAIL'} {n} ({d})" for n, ok, d in parts)
   339	        parts_doc = [{"name": n, "ok": bool(ok), "detail": d} for n, ok, d in parts]
   340	        if bad:
   341	            return self.failed(obs[:3000], blocker="; ".join(bad)[:1500], parts=parts_doc, **kw)
   342	        return self.passed(obs[:3000], parts=parts_doc, **kw)
   343	
   344	
   345	def new_ctx(shared: Shared, rid: str) -> Ctx:
   346	    return Ctx(shared, rid)
   347	
   348	
   349	def env_has(name: str) -> bool:
   350	    return bool(os.environ.get(name))

exec
/bin/zsh -lc "rg -n '"'^def |''^class |''^import |''^from '"' 03-pipelines/verify/checklib.py 03-pipelines/verify/runner.py 03-pipelines/verify/daylib.py 03-pipelines/verify/capmeasure.py; cat 02-stack/versions.lock.json; cat 04-agents/routing.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
03-pipelines/verify/daylib.py:2:from __future__ import annotations
03-pipelines/verify/daylib.py:4:import json
03-pipelines/verify/daylib.py:5:import os
03-pipelines/verify/daylib.py:6:from pathlib import Path
03-pipelines/verify/daylib.py:8:from . import checklib
03-pipelines/verify/daylib.py:13:def versions(ctx) -> list[str]:
03-pipelines/verify/daylib.py:18:def rel(v: str, name: str = "") -> str:
03-pipelines/verify/daylib.py:22:def qc_for(ctx, v: str) -> dict:
03-pipelines/verify/daylib.py:62:def qc_part(ctx, v: str, *rubrics: str) -> tuple[str, bool, str]:
03-pipelines/verify/daylib.py:83:def caption_file_parts(ctx, v: str) -> list[tuple[str, bool, str]]:
03-pipelines/verify/daylib.py:101:def end_hold_part(ctx, v: str) -> tuple[str, bool, str]:
03-pipelines/verify/daylib.py:110:def caption_parts(ctx, v: str) -> list[tuple[str, bool, str]]:
03-pipelines/verify/daylib.py:132:def container_parts(ctx, v: str) -> list[tuple[str, bool, str]]:
03-pipelines/verify/daylib.py:175:def human_tick_pending(ctx, what: str) -> list[str]:
03-pipelines/verify/runner.py:15:from __future__ import annotations
03-pipelines/verify/runner.py:17:import fcntl
03-pipelines/verify/runner.py:18:import importlib.util
03-pipelines/verify/runner.py:19:import json
03-pipelines/verify/runner.py:20:import os
03-pipelines/verify/runner.py:21:import secrets
03-pipelines/verify/runner.py:22:import shutil
03-pipelines/verify/runner.py:23:import sys
03-pipelines/verify/runner.py:24:import time
03-pipelines/verify/runner.py:25:import traceback
03-pipelines/verify/runner.py:26:from datetime import datetime, timezone
03-pipelines/verify/runner.py:27:from pathlib import Path
03-pipelines/verify/runner.py:28:from typing import Callable
03-pipelines/verify/runner.py:30:from _lib.atomic import atomic_write_bytes, atomic_write_json
03-pipelines/verify/runner.py:31:from _lib.hashing import sha256_bytes, sha256_file, sha256_json
03-pipelines/verify/runner.py:33:from . import codegate, ctx as ctxmod, decisions, findings, vrubric
03-pipelines/verify/runner.py:43:def utc() -> str:
03-pipelines/verify/runner.py:47:def paths(root: Path) -> dict[str, Path]:
03-pipelines/verify/runner.py:55:def clear_outputs(root: Path) -> list[str]:
03-pipelines/verify/runner.py:70:def load_check(path: Path) -> Callable:
03-pipelines/verify/runner.py:81:def human_records_pending(shared, row: vrubric.Row) -> list[str]:
03-pipelines/verify/runner.py:92:def run_check(shared: ctxmod.Shared, row: vrubric.Row, *, core_ok: bool, core_reason: str, started: str, write: bool = True) -> dict:
03-pipelines/verify/runner.py:141:def order(rows: list[vrubric.Row], only: list[str] | None) -> list[vrubric.Row]:
03-pipelines/verify/runner.py:149:def held_tracked(frows: list[dict], recs: dict[str, dict]) -> list[str]:
03-pipelines/verify/runner.py:175:def astra_gap(rows: list[vrubric.Row], recs: dict[str, dict]) -> tuple[bool, str]:
03-pipelines/verify/runner.py:197:def score(rows: list[vrubric.Row], recs: dict[str, dict], findings_sum: dict, held: list[str] | None = None) -> dict:
03-pipelines/verify/runner.py:214:def scorecard_md(doc: dict, rows: list[vrubric.Row], recs: dict[str, dict]) -> str:
03-pipelines/verify/runner.py:259:def post_scan(root: Path, files: list[Path]) -> list[str]:
03-pipelines/verify/runner.py:277:class RunLocked(RuntimeError):
03-pipelines/verify/runner.py:281:def _take_run_lock(root: Path):
03-pipelines/verify/runner.py:295:def run_all(root: Path, *, only: list[str] | None = None, write: bool = True, say: Callable[[str], None] = print,
03-pipelines/verify/checklib.py:6:from __future__ import annotations
03-pipelines/verify/checklib.py:8:import json
03-pipelines/verify/checklib.py:9:import re
03-pipelines/verify/checklib.py:10:import shutil
03-pipelines/verify/checklib.py:11:import statistics
03-pipelines/verify/checklib.py:12:import tempfile
03-pipelines/verify/checklib.py:13:from pathlib import Path
03-pipelines/verify/checklib.py:18:class MeasureError(RuntimeError):
03-pipelines/verify/checklib.py:23:def parts(cmd, *, warn_ok: bool = True) -> list[tuple[str, bool, str]]:
03-pipelines/verify/checklib.py:48:def probe(ctx, path) -> dict | None:
03-pipelines/verify/checklib.py:63:def video_stream(pr: dict) -> dict:
03-pipelines/verify/checklib.py:67:def audio_stream(pr: dict) -> dict:
03-pipelines/verify/checklib.py:71:def fps(stream: dict) -> float | None:
03-pipelines/verify/checklib.py:79:def loudness(ctx, path) -> dict | None:
03-pipelines/verify/checklib.py:96:def detect(ctx, path, filt: str, rx: str, timeout: int = 300) -> list[str]:
03-pipelines/verify/checklib.py:110:def median(xs):
03-pipelines/verify/checklib.py:114:def tempdir(prefix: str = "verify-") -> Path:
03-pipelines/verify/checklib.py:118:def rmtree(p: Path) -> None:
03-pipelines/verify/checklib.py:122:def qc_checks(qc: dict, *rubrics: str) -> list[dict]:
03-pipelines/verify/checklib.py:127:def qc_ok(qc: dict, *rubrics: str) -> tuple[bool, list[str]]:
03-pipelines/verify/checklib.py:133:def count_words(s: str) -> int:
03-pipelines/verify/checklib.py:137:def pytest_part(ctx, name: str, *paths: str, min_tests: int = 1, extra: tuple = (), require: tuple = ()) -> tuple[str, bool, str]:
03-pipelines/verify/checklib.py:163:def cmd_json(cmd):
03-pipelines/verify/checklib.py:179:def part_from(name: str, ok: bool, detail: str = "") -> tuple[str, bool, str]:
03-pipelines/verify/checklib.py:183:def human(ctx, parts, *, record_ids=(), pending_extra=(), external: bool = False, who: str = "a named person"):
03-pipelines/verify/checklib.py:207:def jev_noul(images: dict, questions: dict, *, timeout: float = 90.0) -> dict | None:
03-pipelines/verify/checklib.py:227:def manifest_part(ctx, reldir: str, name: str = "", *, min_outputs: int = 1, fname: str = "manifest.json") -> tuple[str, bool, str]:
03-pipelines/verify/checklib.py:258:def eng_part(ctx, name: str, *args: str, timeout: int = 300, expect: str | None = None) -> tuple[str, bool, str]:
03-pipelines/verify/checklib.py:266:def tests_part(ctx, name: str, pipeline: str, *, min_tests: int = 1) -> tuple[str, bool, str]:
03-pipelines/verify/checklib.py:276:def _num(x) -> float | None:
03-pipelines/verify/checklib.py:284:def _judge_from_ballot(core, jdir: Path, judge: str, ballot: dict, labels: dict, family: str, modality: str) -> tuple[bool, str]:
03-pipelines/verify/checklib.py:320:def _asset_digest(ctx, core, rel: str) -> str | None:
03-pipelines/verify/checklib.py:333:def _evaluate_pack(ctx, core, vdir: Path) -> dict:
03-pipelines/verify/checklib.py:405:def panel_part(ctx, kind: str, label: str = "", *, examples=None, allow_frozen: bool = False) -> tuple[str, bool, str]:
03-pipelines/verify/capmeasure.py:11:from __future__ import annotations
03-pipelines/verify/capmeasure.py:13:import difflib
03-pipelines/verify/capmeasure.py:14:import re
03-pipelines/verify/capmeasure.py:15:import shutil
03-pipelines/verify/capmeasure.py:16:import statistics
03-pipelines/verify/capmeasure.py:17:from pathlib import Path
03-pipelines/verify/capmeasure.py:19:import numpy as np
03-pipelines/verify/capmeasure.py:20:from PIL import Image
03-pipelines/verify/capmeasure.py:22:from . import checklib
03-pipelines/verify/capmeasure.py:38:def _lin(c: np.ndarray) -> np.ndarray:
03-pipelines/verify/capmeasure.py:42:def lum(img: np.ndarray) -> np.ndarray:
03-pipelines/verify/capmeasure.py:47:def _dilate(m: np.ndarray, r: int) -> np.ndarray:
03-pipelines/verify/capmeasure.py:56:def box_stats(L: np.ndarray) -> dict | None:
03-pipelines/verify/capmeasure.py:90:def _secs(h, m, sec) -> float:
03-pipelines/verify/capmeasure.py:94:def cue_texts(vtt: str) -> list[tuple[float, float, str]]:
03-pipelines/verify/capmeasure.py:102:def cues(vtt: str) -> list[tuple[float, float]]:
03-pipelines/verify/capmeasure.py:106:def loudness_curve(raw: bytes) -> np.ndarray:
03-pipelines/verify/capmeasure.py:116:def onset_offsets(cs: list[tuple[float, float]], db: np.ndarray) -> list[float]:
03-pipelines/verify/capmeasure.py:138:def _squash(t: str) -> str:
03-pipelines/verify/capmeasure.py:142:def _ocr(ctx, img, png: Path, want: str, t: float, box) -> dict:
03-pipelines/verify/capmeasure.py:159:def measure(ctx, v: str, rel_final: str, rel_vtt: str) -> dict:
{
  "schema_version": 1,
  "pinned_on": "2026-11-19",
  "note": "engine doctor compares each installed tool with this file. Policies: exact, prefix, min. A person changes a pin; agents do not.",
  "tools": {
    "hyperframes": {
      "version": "0.9.70", "policy": "exact",
      "probe": {"kind": "cmd", "argv": ["npx", "--yes", "hyperframes@0.9.70", "--version"], "regex": "^(\\d+\\.\\d+\\.\\d+)", "timeout": 120},
      "role": "HTML to video render and `hyperframes diff`; always call it as hyperframes@0.9.70"
    },
    "ffmpeg": {
      "version": "9.0.2", "policy": "exact",
      "probe": {"kind": "cmd", "argv": ["ffmpeg", "-version"], "regex": "ffmpeg version (\\d+\\.\\d+(?:\\.\\d+)?)"},
      "role": "encode, mux, loudness, frame QC"
    },
    "ffprobe": {
      "version": "9.0.2", "policy": "exact",
      "probe": {"kind": "cmd", "argv": ["ffprobe", "-version"], "regex": "ffprobe version (\\d+\\.\\d+(?:\\.\\d+)?)"},
      "role": "decode check before any file is published"
    },
    "whisper-cli": {
      "version": "1.9.5_2", "policy": "exact",
      "probe": {"kind": "realpath", "exe": "whisper-cli", "regex": "whisper\\.cpp/([^/]+)/"},
      "files": [
        {"name": "model_large_v3_turbo", "glob": "~/.cache/high-frequency/weights/ggerganov/whisper.cpp/*/ggml-large-v3-turbo.bin",
         "bytes": 1624555275, "sha256": "1fc70f774d38eb169993ac391eea357ef47c88757ef72ee5943879b7e8e2bc69"}
      ],
      "role": "word-level captions; model large-v3-turbo"
    },
    "higgsfield": {
      "version": "1.2.2", "policy": "exact",
      "probe": {"kind": "cmd", "argv": ["higgsfield", "--version"], "regex": "higgsfield (\\d+\\.\\d+\\.\\d+)"},
      "role": "image and video generation on subscription credits; `generate cost` before every job"
    },
    "claude": {
      "version": "2.1.328", "policy": "min",
      "probe": {"kind": "cmd", "argv": ["claude", "--version"], "regex": "^(\\d+\\.\\d+\\.\\d+)"},
      "role": "Claude models on the Max subscription (`claude -p`)"
    },
    "codex": {
      "version": "0.170.0", "policy": "min",
      "probe": {"kind": "cmd", "argv": ["codex", "--version"], "regex": "codex-cli (\\d+\\.\\d+\\.\\d+)"},
      "role": "GPT-6.1 Sol review and scoring (`codex exec ... < /dev/null`)"
    },
    "agy": {
      "version": "1.5.12", "policy": "min",
      "probe": {"kind": "cmd", "argv": ["agy", "--version"], "regex": "^(\\d+\\.\\d+\\.\\d+)"},
      "role": "Gemini 4 Carbon second opinion (`agy -p`)"
    },
    "python": {
      "version": "3.12", "policy": "prefix",
      "probe": {"kind": "python", "regex": "(.*)"},
      "role": "engine runtime, started by uv"
    },
    "uv": {
      "version": "0.13.7", "policy": "min",
      "probe": {"kind": "cmd", "argv": ["uv", "--version"], "regex": "uv (\\d+\\.\\d+\\.\\d+)"},
      "role": "runs bin/engine with Python 3.12"
    },
    "node": {
      "version": "24.22.1", "policy": "min",
      "probe": {"kind": "cmd", "argv": ["node", "--version"], "regex": "v(\\d+\\.\\d+\\.\\d+)"},
      "role": "runs HyperFrames"
    }
  }
}
{
  "version": "routing-v1.0.0",
  "updated": "2026-11-19",
  "spec": "01-plan/SPEC.md section 3.2 and 3.3, 02-stack/STACK.md",
  "human_copy": "04-agents/ROUTING.md (generated from this file by `engine judge routing --write`; the check fails when it is stale)",
  "billing": {
    "rule": "Subscription lanes only, plus the one approved metered lane. Never a billed Anthropic or OpenAI host.",
    "denied_hosts": ["api.anthropic.com", "api.openai.com"],
    "banned_model_ids": ["fable-5-1", "deepseek-v4-pro", "gpt-6-terra"],
    "metered": {"api.deepseek.com": "DeepSeek V4.1 Flash only, cap in 02-stack/budget.json, spend row first"}
  },
  "step_down": {
    "chain": ["fable-5.2", "opus-5.5", "sonnet-5.5"],
    "trivial_only": "haiku-5.5 takes status, labels, log triage and formatting; it is never a step-down for judgement",
    "rule": "retry once on the same model, then step down one tier; log the step-down in the run row"
  },
  "models": {
    "fable-5.2": {
      "name": "Claude Fable 5.2", "model_id": "claude-fable-5-2", "effort": "high", "backend": "claude",
      "host": "claude-cli-oauth", "status": "active", "billing": "Max OAuth subscription",
      "jobs": ["Planning (this spec's origin)", "Launch-film treatment", "Goal check every second Monday: score the machine against the rubric and BRIEF.md section 8 and name one change", "Rescue after Opus fails twice"],
      "limits": "One run per two weeks plus the gates. Burns quota.",
      "fallback": ["opus-5.5"]
    },
    "astra-6.2": {
      "name": "GPT-6.2 Astra", "model_id": "gpt-6.2-astra", "effort": "xhigh", "backend": "codex",
      "host": "codex-cli-oauth", "status": "on_request", "billing": "ChatGPT/Codex OAuth subscription",
      "jobs": ["Co-planner", "Independent audit of evidence files at the gates and at acceptance-01 (criterion I4)", "Launch-narrative review"],
      "limits": "On request only. `< /dev/null` always.",
      "fallback": ["sol-6.1"]
    },
    "opus-5.5": {
      "name": "Claude Opus 5.5", "model_id": "claude-opus-5-5", "effort": "medium", "effort_high_for": ["product film", "weekly learning"],
      "backend": "claude", "host": "claude-cli-oauth", "status": "active", "billing": "Max OAuth subscription",
      "jobs": ["Creative director and editor-in-chief: final script pass, take selection, EDL decisions, b-roll placement", "All motion and still design, review page and dashboard design", "Merge of critiques, weekly synthesis", "Fresh-context Opus is a blind judge"],
      "limits": "Design work always runs on Opus.",
      "fallback": ["sonnet-5.5"]
    },
    "sonnet-5.5": {
      "name": "Claude Sonnet 5.5", "model_id": "claude-sonnet-5-5", "effort": "default", "backend": "claude",
      "host": "claude-cli-oauth", "status": "active", "billing": "Max OAuth subscription",
      "jobs": ["Story miner", "Script first drafts", "Transcript-to-script alignment", "Cut sheets", "Intel extraction", "AEO and email drafts", "Digest assembly", "QC orchestration", "Engine code builders", "Claude-side reviewers"],
      "limits": "Default for subagents.",
      "fallback": ["haiku-5.5"]
    },
    "haiku-5.5": {
      "name": "Claude Haiku 5.5", "model_id": "claude-haiku-5-5", "effort": "default", "backend": "claude",
      "host": "claude-cli-oauth", "status": "active", "billing": "Max OAuth subscription",
      "jobs": ["Status lines", "Labels", "Log triage", "CSV parsing", "Caption formatting", "Slack summaries", "Link checks"],
      "limits": "No judgement.",
      "fallback": []
    },
    "sol-6.1": {
      "name": "GPT-6.1 Sol", "model_id": "gpt-6.1-sol", "effort": "xhigh", "service_tier": "priority", "backend": "codex",
      "host": "codex-cli-oauth", "status": "active", "billing": "ChatGPT/Codex OAuth subscription",
      "jobs": ["Cross-family review of every engine change (gate CODE)", "Claim checker: find the promise, find the unsourced fact", "Blind judge (family openai)", "Mentor critique A"],
      "limits": "`< /dev/null` always.",
      "fallback": ["opus-5.5"],
      "fallback_note": "a fresh-context Claude Opus is the second family when Sol is down"
    },
    "carbon-4": {
      "name": "Gemini 4 Carbon", "model_id": "gemini-4-carbon-high", "effort": "high", "backend": "agy",
      "host": "agy-cli", "status": "active", "billing": "Google Ultra subscription via agy",
      "jobs": ["Blind judge 2 (family google): text, and frames through agy where the probe proves it", "Mentor critique B", "Whole-corpus reads of outlier transcripts", "Creative reviewer"],
      "limits": "Text-only through the :11458 proxy (scheduled jobs). Frames and video only through agy, and only where `engine judge probe` shows them accepted.",
      "fallback": ["sol-6.1", "sonnet-5.5"]
    },
    "flash-3.8": {
      "name": "Gemini 3.8 Flash", "model_id": "gemini-3.8-flash", "effort": "default", "backend": "agy",
      "host": "agy-cli", "status": "active", "billing": "Google Ultra subscription via agy",
      "jobs": ["Discovery: trend search, source finding, rising keywords, AEO result reads"],
      "limits": "Search lane only.",
      "fallback": ["websearch"]
    },
    "grok": {
      "name": "Grok", "model_id": "grok-4.7", "effort": "default", "backend": "grok",
      "host": "grok-subscription", "status": "active", "billing": "SuperGrok subscription",
      "jobs": ["Live X and culture signals", "Would this stop a scroll hook check", "Counterexample reader", "Blind judge 3 (family xai)", "Fourth reviewer in an escalation audit"],
      "limits": "Headless runs need `--prompt-file` and an explicit `--allow Read`; reads images only through its Read tool.",
      "fallback": ["sol-6.1"]
    },
    "grok-bot": {
      "name": "Grok Bot", "model_id": "grok.com bot", "effort": "n/a", "backend": "external",
      "host": "grok-subscription", "status": "active", "billing": "SuperGrok subscription",
      "jobs": ["Phone capture hub: save this creator or link posts to #agent-inbox"],
      "limits": "Never merges, sends or spends.",
      "fallback": []
    },
    "deepseek-flash": {
      "name": "DeepSeek V4.1 Flash", "model_id": "deepseek-flash", "effort": "high", "backend": "deepseek",
      "host": "api.deepseek.com", "status": "active", "billing": "metered, approved lane; spend row before each call",
      "jobs": ["50 hook variants per idea", "Caption and alt-text variants", "Keyword expansion", "JSONL transforms", "Parallel mechanical code edits with tests behind them"],
      "limits": "Metered. Never deepseek-v4-pro. Never architecture. Fails twice, then diagnose, then Sol.",
      "fallback": ["sonnet-5.5"]
    },
    "kimi-k3": {
      "name": "Kimi K3", "model_id": "kimi-k3", "effort": "default", "backend": "external",
      "host": "n/a", "status": "inactive", "billing": "balance suspended",
      "jobs": ["Reserved bulk long-context summaries"],
      "limits": "Inactive.",
      "fallback": ["deepseek-flash"]
    },
    "jev": {
      "name": "TypeSafe Jev", "model_id": "jev-latest", "effort": "n/a", "backend": "jev-mcp",
      "host": "jev-mcp", "status": "active", "billing": "TypeSafe account, one request per evaluation",
      "jobs": ["Every yes/no or ranking: idea gates, hype and promise checks, rules 1-9, hook pairs, inbox routing", "Frame checks: caption in safe zone, secrets on screen, person in an AI clip, cover title legible", "Approval-evidence check", "Typed checks next to the panel (promise no, hype no, both viewers follow yes)"],
      "limits": "Never generation, maths or dates. Gate on yes/no. Rank by pairs. Not a scoring family: it never counts toward the three families.",
      "fallback": ["sonnet-5.5"],
      "fallback_note": "a Sonnet yes/no prompt, logged as a fallback"
    },
    "whisper-local": {
      "name": "whisper-cli (local)", "model_id": "large-v3-turbo", "effort": "n/a", "backend": "local",
      "host": "local", "status": "active", "billing": "none",
      "jobs": ["Transcripts"],
      "limits": "base.en for a draft only; never for a shipped caption.",
      "fallback": []
    },
    "embeddinggemma": {
      "name": "embeddinggemma (Ollama, local)", "model_id": "embeddinggemma", "effort": "n/a", "backend": "local",
      "host": "127.0.0.1:11434", "status": "active", "billing": "none",
      "jobs": ["Topic retrieval, not style"],
      "limits": "Retrieval only.",
      "fallback": ["keyword-retrieval"]
    },
    "higgsfield": {
      "name": "Higgsfield", "model_id": "seedance-2.0, kling-3.0-turbo, gpt_image_2_6, nano_banana_2_1, seed_audio", "effort": "n/a",
      "backend": "external", "host": "higgsfield", "status": "active", "billing": "subscription credits; weekly cap, then Devin",
      "jobs": ["Seedance 2.0 draft b-roll", "Kling 3.0 Turbo drafts", "gpt_image_2_6 textures", "nano_banana_2_1 reference edits", "seed_audio effects only after a person reads the licence"],
      "limits": "Log job IDs in the manifest. Run `higgsfield generate cost` first.",
      "fallback": []
    },
    "code": {
      "name": "Deterministic code", "model_id": "n/a", "effort": "n/a", "backend": "local",
      "host": "local", "status": "active", "billing": "none",
      "jobs": ["Gatekeeper, QC checks, linters, hashing, the pass rule"],
      "limits": "No judgement outside the written rules.",
      "fallback": []
    }
  },
  "fallback_tools": {
    "websearch": "WebSearch tool",
    "keyword-retrieval": "keyword search over the same corpus"
  },
  "roles": {
    "inbox-router": {"models": ["jev", "haiku-5.5"], "output": "Typed rows from Slack drops", "check": "Jev class with confidence; low confidence goes to a person"},
    "intel-scout": {"models": ["sonnet-5.5", "flash-3.8", "grok"], "output": "outliers, hooks, signals, trends, keywords", "check": "Outlier rule, trend rule, link check"},
    "story-miner": {"models": ["sonnet-5.5"], "output": "events rows with evidence links", "check": "Every event has a link or a human note"},
    "planner": {"models": ["opus-5.5"], "output": "Week plan and calendar rows", "check": "Team accepts on Monday"},
    "idea-judge": {"models": ["jev", "deepseek-flash"], "output": "Gate results and pair ranks", "check": "Rerun agreement 85% or more"},
    "scriptwriter": {"models": ["sonnet-5.5", "opus-5.5"], "output": "Script in cut-sheet format", "check": "engine script lint"},
    "mentor": {"models": ["sol-6.1", "carbon-4", "opus-5.5"], "output": "critique.json", "check": "One accepted change or a stated reason", "note": "Sol and Carbon critique, merged by Opus"},
    "editor": {"models": ["opus-5.5", "code"], "output": "takes.json, edl.json, composition", "check": "engine qc", "note": "Opus decides, code executes"},
    "motion-designer": {"models": ["opus-5.5"], "output": "Blocks", "check": "hyperframes check, five-frame check, Jev frame checks"},
    "still-designer": {"models": ["opus-5.5"], "output": "Slides, covers", "check": "hyperframes check, five-frame check, Jev frame checks"},
    "product-filmmaker": {"models": ["opus-5.5"], "effort": "high", "output": "Film, fidelity.md", "check": "Fidelity pairs, claims ledger"},
    "aeo-writer": {"models": ["sonnet-5.5", "deepseek-flash"], "output": "Page, JSON-LD", "check": "engine aeo lint, Sol claim check", "note": "SPEC 3.3 says Sonnet, Flash; Flash here is DeepSeek V4.1 Flash for variants, Gemini Flash stays on the search lane"},
    "email-writer": {"models": ["sonnet-5.5", "deepseek-flash"], "output": "Drafts", "check": "engine email lint, Sol claim check"},
    "qc-inspector": {"models": ["code", "jev"], "output": "qc.json", "check": "All checks pass"},
    "judge-panel": {"models": ["sol-6.1", "carbon-4", "grok", "opus-5.5", "jev"], "output": "judge.json", "check": "SPEC section 6.3", "note": "Opus runs as a fresh-context judge in an empty folder with no session; Jev is the typed lane and never counts as a family"},
    "gatekeeper": {"models": ["code"], "output": "Allow or refuse", "check": "Negative tests"},
    "analyst": {"models": ["sonnet-5.5", "haiku-5.5", "opus-5.5"], "output": "Snapshots, dashboard, review", "check": "Figures match SQL"},
    "auditor": {"models": ["astra-6.2", "fable-5.2"], "output": "Independent scorecard", "check": "Within 2 points of the code score"}
  },
  "judge_panel": {
    "scoring_judges": {
      "sol": {"model": "sol-6.1", "family": "openai"},
      "opus": {"model": "opus-5.5", "family": "anthropic"},
      "carbon": {"model": "carbon-4", "family": "google"},
      "grok": {"model": "grok", "family": "xai"}
    },
    "typed_lane": {"model": "jev", "counts_as_family": false},
    "min_families": 3,
    "modality_source": "04-agents/judges/modality.json (written by `engine judge probe`; a judge is used for a modality only where it shows accepted)",
    "calibration_source": "04-agents/judges/<type>/calibration.json (a judge is active for a type only if it ranks all 3 anchors above all 3 slop controls)"
  }
}

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "rg --files 03-pipelines/_lib 03-pipelines/doctor | rg 'manifest|data|schema|worker|doctor|versions|envsafe'; nl -ba 03-pipelines/verify/index.py; sed -n '70,145p' 03-pipelines/verify/runner.py; sed -n '108,123p' 03-pipelines/verify/checklib.py; rg -n -A 40 -B 2 '"'^### 3.5|''^## 9. Folder map'"' 01-plan/SPEC.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
03-pipelines/doctor/cli.py
03-pipelines/_lib/schema.py
03-pipelines/_lib/data.py
03-pipelines/_lib/versions.py
03-pipelines/doctor/golden/meta.json
03-pipelines/doctor/golden/golden.mp4
03-pipelines/doctor/golden/index.html
03-pipelines/doctor/golden/hyperframes.json
03-pipelines/doctor/checks.py
03-pipelines/doctor/PIPELINE.md
03-pipelines/_lib/manifest.py
03-pipelines/_lib/envsafe.py
03-pipelines/_lib/tests/_worker.py
03-pipelines/_lib/tests/test_data.py
03-pipelines/_lib/tests/test_manifest.py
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
    17	import re
    18	from html.parser import HTMLParser
    19	from urllib.parse import quote, unquote, urlsplit
    20	from pathlib import Path
    21	
    22	from _lib.atomic import atomic_write_bytes, atomic_write_json
    23	from _lib.hashing import sha256_bytes, sha256_file, sha256_json
    24	
    25	ACCEPT = "acceptance-01"
    26	SKIP_NAMES = {"review.html", "manifest.json", ".DS_Store"}
    27	SKIP_DIRS = {"__pycache__"}
    28	KINDS = {".mp4": "video", ".png": "image", ".jpg": "image", ".html": "page", ".md": "text", ".txt": "text", ".json": "data",
    29	         ".jsonl": "data", ".vtt": "captions", ".eml": "email", ".jsonld": "data", ".xml": "data", ".fp": "data"}
    30	GROUP_ORDER = ["day01", "product", "stills", "week", "calendar", "intel", "aeo", "email", "learning"]
    31	
    32	
    33	def o_files(O: Path) -> list[Path]:
    34	    out = []
    35	    for dp, dn, fn in os.walk(O):
    36	        dn[:] = sorted(d for d in dn if d not in SKIP_DIRS)
    37	        for f in sorted(fn):
    38	            if f in SKIP_NAMES and Path(dp) == O:
    39	                continue
    40	            if f == ".DS_Store":
    41	                continue
    42	            out.append(Path(dp) / f)
    43	    return out
    44	
    45	
    46	def a_files(root: Path) -> list[Path]:
    47	    A = root / "08-audit" / ACCEPT
    48	    out = []
    49	    for name in ("scorecard.md", "astra-scorecard.md", "decisions.jsonl"):
    50	        if (A / name).is_file():
    51	            out.append(A / name)
    52	    if (A / "checks").is_dir():
    53	        out += sorted((A / "checks").glob("*.json"))
    54	        out += sorted((A / "checks").glob("*.md"))          # I4-comparison.md: the code score against Astra, row by row
    55	    for extra in (root / "08-audit" / "findings.jsonl",):
    56	        if extra.is_file():
    57	            out.append(extra)
    58	    return out
    59	
    60	
    61	def rel_to(O: Path, p: Path) -> str:
    62	    """The path of p relative to O, without following symlinks inside O (a link is listed where it sits)."""
    63	    return posixpath.relpath(Path(os.path.abspath(p)).as_posix(), Path(os.path.abspath(O)).as_posix())
    64	
    65	
    66	def entry(O: Path, p: Path) -> dict:
    67	    return {"path": rel_to(O, p), "sha256": sha256_file(p), "bytes": p.stat().st_size,
    68	            "kind": KINDS.get(p.suffix.lower(), "file")}
    69	
    70	
    71	def o_digest(entries: list[dict]) -> str:
    72	    return sha256_json(sorted((e["path"], e["sha256"]) for e in entries))
    73	
    74	
    75	def digest_of_outputs(root: Path) -> str:
    76	    """The digest the Astra scorecard and the HG8 second pass compare: O without the index files."""
    77	    O = Path(root) / "07-outputs" / ACCEPT
    78	    return o_digest([entry(O, p) for p in o_files(O)])
    79	
    80	
    81	def group(path: str) -> str:
    82	    head = path.split("/", 1)[0]
    83	    if head.startswith(".."):
    84	        return "evidence"
    85	    return head if "/" in path else "top level"
    86	
    87	
    88	def _fmt(n: int) -> str:
    89	    for u in ("B", "KB", "MB", "GB"):
    90	        if n < 1024 or u == "GB":
    91	            return f"{n:.0f} {u}" if u == "B" else f"{n:.1f} {u}"
    92	        n /= 1024
    93	    return f"{n} B"
    94	
    95	
    96	CSS = """
    97	:root{--canvas:#050505;--card:#0f0f0f;--edge:#191919;--rule:#282828;--muted:#7a7a7a;--support:#9b9b9b;--heading:#fafafa;--accent:#847dff;--ok:#9bd7b0;--bad:#ff8c8c;--wait:#f3c969}
    98	@media (prefers-color-scheme:light){:root{--canvas:#fafafa;--card:#fff;--edge:#ececec;--rule:#d8d8d8;--muted:#6b6b6b;--support:#4a4a4a;--heading:#0a0a0a;--accent:#4f46e5;--ok:#1d6b3a;--bad:#a31515;--wait:#8a6100}}
    99	*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
   100	body{margin:0;background:var(--canvas);color:var(--support);font:15px/1.55 -apple-system,"Helvetica Neue",Arial,sans-serif}
   101	main{max-width:1100px;margin:0 auto;padding:40px 16px 96px}
   102	h1{font:300 clamp(34px,6vw,56px)/1.05 "Cormorant Garamond",Georgia,serif;color:var(--heading);margin:0 0 8px;letter-spacing:-.01em}
   103	h2{font:400 22px/1.2 "Cormorant Garamond",Georgia,serif;color:var(--heading);margin:44px 0 12px}
   104	p{margin:6px 0}.lede{max-width:70ch}
   105	.tiles{display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:12px;margin:24px 0}
   106	.tile{background:var(--card);border:1px solid var(--edge);border-radius:14px;padding:14px 16px}
   107	.tile b{display:block;font:300 34px/1 "Cormorant Garamond",Georgia,serif;color:var(--heading)}
   108	.tile span{font-size:12px;color:var(--muted);text-transform:uppercase;letter-spacing:.08em}
   109	details{background:var(--card);border:1px solid var(--edge);border-radius:14px;margin:10px 0;padding:0 16px}
   110	summary{cursor:pointer;padding:14px 0;color:var(--heading);font-weight:500;list-style:none}
   111	summary::-webkit-details-marker{display:none}summary small{color:var(--muted);font-weight:400;margin-left:8px}
   112	table{width:100%;border-collapse:collapse;font-size:13px;margin:0 0 14px}
   113	th{text-align:left;color:var(--muted);font-weight:400;font-size:11px;text-transform:uppercase;letter-spacing:.08em;padding:6px 8px;border-bottom:1px solid var(--rule)}
   114	td{padding:7px 8px;border-bottom:1px solid var(--edge);vertical-align:top;word-break:break-word}
   115	td.n,th.n{text-align:right;white-space:nowrap}td.h{font:12px ui-monospace,Menlo,monospace;color:var(--muted)}
   116	a{color:var(--accent);text-decoration:none}a:hover{text-decoration:underline}a:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
   117	.ok{color:var(--ok)}.bad{color:var(--bad)}.wait{color:var(--wait)}
   118	code{font:12px ui-monospace,Menlo,monospace;color:var(--heading)}
   119	.scroll{overflow-x:auto}
   120	"""
   121	
   122	
   123	def _row_link(e: dict) -> str:
   124	    p = e["path"]
   125	    return (f'<tr><td><a href="{html.escape(quote(p, safe="/"), quote=True)}" data-sha256="{e["sha256"]}">{html.escape(p)}</a></td>'
   126	            f'<td>{e["kind"]}</td><td class="n">{_fmt(e["bytes"])}</td><td class="h" title="{e["sha256"]}">{e["sha256"][:16]}</td></tr>')
   127	
   128	
   129	def render(O: Path, files: list[dict], evidence: list[dict], digest: str, summary: dict | None, waiting: list[dict]) -> str:
   130	    groups: dict[str, list[dict]] = {}
   131	    for e in files:
   132	        groups.setdefault(group(e["path"]), []).append(e)
   133	    names = [g for g in GROUP_ORDER if g in groups] + sorted(g for g in groups if g not in GROUP_ORDER)
   134	    parts = [f"<!doctype html><html lang=en><head><meta charset=utf-8><meta name=viewport content=\"width=device-width,initial-scale=1\">"
   135	             f"<title>Acceptance 01 review</title><style>{CSS}</style></head><body><main>",
   136	             "<h1>Acceptance 01 review</h1>",
   137	             "<p class=lede>Every example output, by relative path and SHA-256. Open this page from the folder it sits in. "
   138	             "It needs no network, no script and no server. Footage is rehearsal footage, labelled internal rehearsal.</p>"]
   139	    tiles = [(str(len(files)), "output files"), (_fmt(sum(e["bytes"] for e in files)), "total size"), (digest[:12], "outputs digest")]
   140	    if summary:
   141	        t = summary["totals"]
   142	        tiles = [(f'{t["earned"]} / {t["possible"]}', "score (pass 98)"), (f'{t["gates_green"]} / {t["gates_total"]}', "hard gates green"),
   143	                 (str(len(t["waiting_on_person"])), "rows waiting on a person")] + tiles
   144	    parts.append("<div class=tiles>" + "".join(f"<div class=tile><b>{html.escape(a)}</b><span>{html.escape(b)}</span></div>" for a, b in tiles) + "</div>")
   145	    if summary:
   146	        t = summary["totals"]
   147	        res = "PASS" if t["pass"] else "NOT PASSED"
   148	        parts.append(f"<p>Run <code>{html.escape(summary['run_id'])}</code> finished {html.escape(summary['finished_at'])} UTC. Result: "
   149	                     f"<b class={'ok' if t['pass'] else 'bad'}>{res}</b>. Failed rows: {html.escape(', '.join(t['failed_rows']) or 'none')}.</p>")
   150	    if waiting:
   151	        parts.append("<h2>Waiting on a person</h2><div class=scroll><table><tr><th>Record<th>Who<th>What they supply</tr>")
   152	        for w in waiting:
   153	            parts.append(f"<tr><td><code>{html.escape(str(w.get('id', '')))}</code><td>{html.escape(', '.join(w.get('who') or []) if isinstance(w.get('who'), list) else str(w.get('who', '')))}"
   154	                         f"<td>{html.escape(str(w.get('what', ''))[:260])}</tr>")
   155	        parts.append("</table></div>")
   156	    parts.append("<h2>Example outputs</h2>")
   157	    for g in names:
   158	        es = groups[g]
   159	        size = sum(e["bytes"] for e in es)
   160	        parts.append(f"<details{' open' if g == 'day01' else ''}><summary>{html.escape(g)}<small>{len(es)} files, {_fmt(size)}</small></summary>"
   161	                     "<div class=scroll><table><tr><th>Path<th>Kind<th class=n>Size<th>SHA-256</tr>" + "".join(_row_link(e) for e in es) + "</table></div></details>")
   162	    if evidence:
   163	        parts.append("<h2>Evidence behind the score</h2>"
   164	                     f"<details open><summary>checks, scorecard, decisions<small>{len(evidence)} files</small></summary>"
   165	                     "<div class=scroll><table><tr><th>Path<th>Kind<th class=n>Size<th>SHA-256</tr>" + "".join(_row_link(e) for e in evidence) + "</table></div></details>")
   166	    parts.append(f"<p style=\"margin-top:40px;font-size:12px;color:var(--muted)\">Outputs digest <code>{digest}</code>. "
   167	                 "Check the page against the files: <code>bin/engine verify index-check</code>.</p></main></body></html>")
   168	    return "".join(parts)
   169	
   170	
   171	def build(root: Path, phase: int = 1, summary: dict | None = None, waiting: list[dict] | None = None) -> dict:
   172	    root = Path(root)
   173	    O = root / "07-outputs" / ACCEPT
   174	    O.mkdir(parents=True, exist_ok=True)
   175	    files = [entry(O, p) for p in o_files(O)]
   176	    digest = o_digest(files)
   177	    evidence = [entry(O, p) for p in a_files(root)] if phase >= 2 else []
   178	    if summary is None and phase >= 2:
   179	        sp = root / "08-audit" / ACCEPT / "score.json"
   180	        if sp.is_file():
   181	            try:
   182	                summary = json.loads(sp.read_text(encoding="utf-8"))
   183	            except ValueError:
   184	                summary = None
   185	    if waiting is None:
   186	        waiting = []
   187	        dp = root / "08-audit" / ACCEPT / "decisions.jsonl"
   188	        if dp.is_file():
   189	            for ln in dp.read_text(encoding="utf-8").splitlines():
   190	                try:
   191	                    r = json.loads(ln)
   192	                except ValueError:
   193	                    continue
   194	                if r.get("kind") in ("outstanding", "external"):
   195	                    waiting.append(r)
   196	    manifest = {"schema": "review-manifest-v1", "acceptance": ACCEPT, "base": f"07-outputs/{ACCEPT}", "phase": phase,
   197	                "o_digest": digest, "file_count": len(files), "files": files, "evidence": evidence,
   198	                "note": "paths are relative to the folder holding review.html; ../../ reaches the repo root evidence"}
   199	    atomic_write_json(O / "manifest.json", manifest)
   200	    atomic_write_bytes(O / "review.html", render(O, files, evidence, digest, summary, waiting).encode("utf-8"))
   201	    return check(root)
   202	
   203	
   204	_CSS_LOAD = re.compile(r"""url\(\s*['"]?\s*([^'")\s]+)|@import\s+['"]([^'"]+)""", re.I)
   205	_URLISH = re.compile(r"^\s*(?:[a-z][a-z0-9+.\-]*:|//)", re.I)
   206	_LOAD_ATTRS = {"src", "srcset", "poster", "data", "action", "formaction", "background", "xlink:href", "manifest", "ping", "content"}
   207	
   208	
   209	class _Links(HTMLParser):
   210	    """Links and every way the page could load something: href/src and the other loading attributes, srcset, inline
   211	    style attributes, <style> blocks (url() and @import), <meta http-equiv=refresh>, and script tags."""
   212	
   213	    def __init__(self):
   214	        super().__init__()
   215	        self.links: list[tuple[str, str | None]] = []
   216	        self.external: list[str] = []
   217	        self.scripts = 0
   218	        self._in_style = False
   219	
   220	    def _css(self, text: str) -> None:
   221	        for m in _CSS_LOAD.finditer(text or ""):
   222	            v = m.group(1) or m.group(2)
   223	            if v and not v.startswith("#"):
   224	                self.external.append(f"css:{v}")      # the page loads nothing: any CSS resource is a finding
   225	
   226	    def handle_starttag(self, tag, attrs):
   227	        d = {k.lower(): (v or "") for k, v in attrs}
   228	        if tag == "script":
   229	            self.scripts += 1
   230	        if tag == "style":
   231	            self._in_style = True
   232	        if tag == "link" and d.get("href"):
   233	            self.external.append(f"link:{d['href']}")  # stylesheets, preloads, icons: none is allowed
   234	        self._css(d.get("style", ""))
   235	        for k, v in d.items():
   236	            if k.startswith("on"):
   237	                self.scripts += 1                     # an event handler is script
   238	                continue
   239	            if k == "href" and tag == "a":
   240	                if v.startswith("#"):
   241	                    continue
   242	                if _URLISH.match(v):
   243	                    self.external.append(v)
   244	                else:
   245	                    self.links.append((v, d.get("data-sha256")))
   246	                continue
   247	            if k == "content":
   248	                if tag == "meta" and d.get("http-equiv", "").lower() == "refresh" and "url=" in v.lower():
   249	                    self.external.append(f"meta refresh:{v[:80]}")
   250	                continue
   251	            if k in _LOAD_ATTRS or k == "href":
   252	                for part in (v.split(",") if k == "srcset" else [v]):
   253	                    part = part.strip()
   254	                    if part and not part.startswith("#"):
   255	                        self.external.append(f"{tag}[{k}]:{part[:80]}")
   256	
   257	    def handle_endtag(self, tag):
   258	        if tag == "style":
   259	            self._in_style = False
   260	
   261	    def handle_data(self, data):
   262	        if self._in_style:
   263	            self._css(data)
   264	
   265	
   266	def check(root: Path) -> dict:
   267	    """Read the page and the manifest back from disk and prove every link."""
   268	    root = Path(root)
   269	    O = root / "07-outputs" / ACCEPT
   270	    page, man = O / "review.html", O / "manifest.json"
   271	    res = {"page": rel_to(root, page) if page.exists() else None, "ok": False, "links": 0, "resolved": 0, "hash_ok": 0,
   272	           "bad": [], "unlinked": [], "external": [], "scripts": 0}
   273	    if not page.is_file() or not man.is_file():
   274	        res["bad"].append("review.html or manifest.json is missing")
   275	        return res
   276	    try:
   277	        manifest = json.loads(man.read_text(encoding="utf-8"))
   278	    except ValueError:
   279	        res["bad"].append("manifest.json is not JSON")
   280	        return res
   281	    p = _Links()
   282	    p.feed(page.read_text(encoding="utf-8"))
   283	    res["external"], res["scripts"], res["links"] = p.external, p.scripts, len(p.links)
   284	    by_path = {e["path"]: e for e in manifest.get("files", []) + manifest.get("evidence", [])}
   285	    linked = set()
   286	    root_r = root.resolve()
   287	    for raw, want in p.links:
   288	        parts = urlsplit(raw)
   289	        if parts.scheme or parts.netloc or parts.query or parts.fragment:
   290	            res["bad"].append(f"{raw}: not a plain relative file path")
   291	            continue
   292	        href = unquote(parts.path)
   293	        target = (O / href).resolve()
   294	        if not target.is_relative_to(root_r):
   295	            res["bad"].append(f"{raw}: points outside the repo")
   296	            continue
   297	        if not target.is_file():
   298	            res["bad"].append(f"{href}: no such file")
   299	            continue
   300	        res["resolved"] += 1
   301	        got = sha256_file(target)
   302	        if want != got:
   303	            res["bad"].append(f"{href}: link says {str(want)[:12]}, file is {got[:12]}")
   304	            continue
   305	        if by_path.get(href, {}).get("sha256") != got:
   306	            res["bad"].append(f"{href}: manifest disagrees with the file")
   307	            continue
   308	        res["hash_ok"] += 1
   309	        linked.add(href)
   310	    res["unlinked"] = sorted(set(by_path) - linked)[:20]
   311	    if int(manifest.get("phase") or 0) >= 2:                 # phase 2 must list every evidence file the run wrote
   312	        need = {rel_to(O, q) for q in a_files(root)}
   313	        ev = {e.get("path") for e in manifest.get("evidence", [])}
   314	        if not need or need - ev:
   315	            res["bad"].append(f"evidence files missing from the phase-2 index: {sorted(need - ev)[:3] or 'none listed'}")
   316	    seen_now = {rel_to(O, q) for q in o_files(O)}
   317	    extra = sorted(seen_now - set(by_path))[:20]
   318	    if extra:
   319	        res["bad"].append(f"{len(extra)} output files are not in the manifest, first: {extra[0]}")
   320	    if manifest.get("o_digest") != o_digest([entry(O, q) for q in o_files(O)]):
   321	        res["bad"].append("o_digest in the manifest is stale")
   322	    res["ok"] = not res["bad"] and not res["unlinked"] and not res["external"] and not res["scripts"] and res["links"] > 0
   323	    return res
def load_check(path: Path) -> Callable:
    spec = importlib.util.spec_from_file_location(f"verify_check_{path.stem}", path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    fn = getattr(mod, "run", None)
    if not callable(fn):
        raise RuntimeError(f"{path.name} has no run(ctx)")
    return fn


def human_records_pending(shared, row: vrubric.Row) -> list[str]:
    """The decisions records this row needs (decisions.RECORDS naming the row) that `decisions.status` did not re-verify
    on Slack in this run. A HUMAN row whose carrier is another pipeline's ledger (decisions.EXTERNAL) is checked by its
    own check through that pipeline's verifier."""
    if "HUMAN" not in row.methods:
        return []
    dec = getattr(shared, "dec", None) or {}
    need = [r["id"] for r in decisions.RECORDS if row.id in r.get("rubric", [])]
    return [i for i in need if (dec.get(i) or {}).get("state") != "recorded"]


def run_check(shared: ctxmod.Shared, row: vrubric.Row, *, core_ok: bool, core_reason: str, started: str, write: bool = True) -> dict:
    root = shared.root
    P = paths(root)
    src_rel = f"08-audit/checks/{row.id}.py"
    src = root / src_rel
    cx = ctxmod.Ctx(shared, row.id)
    t0 = time.time()
    rec: dict = {"id": row.id, "weight": row.weight, "kind": row.kind, "judge": row.judge,
                 "requirement": row.text[:600], "proof": row.proof,
                 "command": f"bin/engine verify {row.id}", "actor": f"engine verify ({shared.run_id})",
                 "check_file": src_rel}
    gate = codegate.check_record(root, row.id, src_rel)
    rec["code_gate"] = {"ok": gate.ok, "reason": gate.reason, "check_sha256": sha256_file(src) if src.is_file() else None,
                        "core_ok": core_ok, "core_reason": core_reason}
    try:
        if not src.is_file():
            res = cx.failed(f"no check file {src_rel}", blocker=f"{src_rel} does not exist")
        else:
            res = load_check(src)(cx)
            if not isinstance(res, dict) or "passed" not in res:
                res = cx.failed("the check returned no result", blocker="run(ctx) must return a dict with 'passed'")
    except Exception as exc:                         # a crash scores 0 and says where
        tb = traceback.format_exc().splitlines()
        res = cx.failed(f"the check raised {type(exc).__name__}: {exc}", blocker="; ".join(tb[-3:])[:600])
    if res.get("passed") is not True:                # only a real True passes: "false", 1 or a list is not a pass
        res["passed"] = False
    pend = human_records_pending(shared, row)
    if pend and res["passed"]:                       # a HUMAN row passes only with every re-verified signed record
        res = dict(res, passed=False, waiting_on_person=True, waiting_for=f"signed records not re-verified: {pend}",
                   blocker=f"waiting on a person: signed records not re-verified on Slack: {pend}")
    waiting = bool(res.get("waiting_on_person"))       # any truthy wait marker waits (fails closed)
    if waiting and res.get("passed"):                # waiting on a person always wins over a machine pass
        res["passed"] = False
    would_pass = res.get("passed") is True
    gated = (would_pass or waiting) and not (gate.ok and core_ok)
    passed = would_pass and gate.ok and core_ok
    status = "pass" if passed else ("waiting" if waiting and gate.ok and core_ok else "fail")
    if gated:
        res["blocker"] = f"CODE gate: {gate.reason if not gate.ok else core_reason}"
    rec.update({k: v for k, v in res.items() if k not in ("passed",)})
    rec.update({"passed": passed, "status": status, "points": row.weight if passed and row.kind == "row" else 0,
                "would_pass_without_code_gate": would_pass, "commands": cx.commands, "inputs": dict(sorted(cx.inputs.items())),
                "inputs_sha256": sha256_json(dict(sorted(cx.inputs.items()))), "artefacts": sorted(set(cx.artefacts + res.get("artefacts", []))),
                "checked_at": utc(), "seconds": round(time.time() - t0, 1), "run_id": shared.run_id})
    if write:
        atomic_write_json(P["checks"] / f"{row.id}.json", rec)
    return rec


def order(rows: list[vrubric.Row], only: list[str] | None) -> list[vrubric.Row]:
    sel = [r for r in rows if not only or r.id in only]
    first = [r for r in sel if r.id not in LAST]
    last = [r for r in sel if r.id in LAST]
    last.sort(key=lambda r: LAST.index(r.id))


def median(xs):
    return statistics.median(xs) if xs else None


def tempdir(prefix: str = "verify-") -> Path:
    return Path(tempfile.mkdtemp(prefix=prefix))


def rmtree(p: Path) -> None:
    shutil.rmtree(p, ignore_errors=True)


def qc_checks(qc: dict, *rubrics: str) -> list[dict]:
    """Entries of a qc.json whose rubric code is in `rubrics` (D1..D6)."""
256-**P11 `learn` (Monday 07:00).** Section 5.
257-
258:### 3.5 Data model
259-
260-JSONL in `data/` (append-only, in git) is the source of truth. `data/engine.sqlite` (git-ignored) is rebuilt by `engine db rebuild`. Every row has `id`, `created_at`, `source_url`, `rights_note`. Tables: `creators`, `outliers`, `hooks`, `signals`, `trends`, `keywords`, `events`, `ideas`, `scripts`, `specs` (the generation spec: template, blocks, caption style, length, first-frame type, prompt versions, models, Higgsfield job IDs and credits), `assets`, `renders`, `judgements`, `approvals`, `posts`, `metrics`, `experiments`, `reviews`, `aeo_checks`, `emails`, `claims`, `spend`, `runs`, `audit` (hash chain). The DDL base is `00-research/intel.md` section 4. Corrections append a superseding row. One writer serialises appends with a lock, fsync and an idempotency key; a torn last record is quarantined. Rehearsal rows live in `data/_rehearsal/`. Client records, brand kits and addresses stay in zs-business; this repo holds references.
261-
262-`manifest.json` per run: `run_id`, `pipeline`, `inputs[{path, sha256}]`, `models`, `prompt_versions`, `tools` (versions), `higgsfield[{job_id, model, credits, prompt}]`, `ai_generated`, `outputs[{path, sha256}]`, `rights{inputs, source, licence, scope}`, `qc`, `judge`, `approval_ref`.
263-
264-### 3.6 Schedules (Devin's Mac, local time)
265-
266-| Label | When | Does |
267-|---|---|---|
268-| `com.zs.zab.engine.brief` | Daily 06:30 | P3 for today, daily brief card |
269-| `com.zs.zab.engine.cut` | On file drop in `assets/raw/` | P4 |
270-| `com.zs.zab.engine.inbox` | Every 30 min, 07:00-22:00 | Route drops, read approvals |
271-| `com.zs.zab.engine.measure` | Daily 21:00 | P10 |
272-| `com.zs.zab.engine.intel` | Sunday 18:00 | P1 |
273-| `com.zs.zab.engine.week` | Monday 07:00 | P11 then P2 and a week of scripts |
274-| `com.zs.zab.engine.aeo` | Wednesday 07:00 | P7 check |
275-| `com.zs.zab.engine.digest` | Friday 15:00 | P9 |
276-| `com.zs.zab.engine.verify` | Daily 23:00 | `engine verify --all`; a score drop posts to `#agent-alerts` |
277-| Fable goal check | Every second Monday, attended | Score against rubric and `BRIEF.md` section 8 |
278-
279-Every job writes a `runs` row, is idempotent (finds output there and exits 0), and persists the logical slot date and a last-success watermark so reopening the laptop catches up once. A failed job posts one line to `#agent-alerts` with the log path. A quiet scan makes no model call. Daily cut gets first call on quota; intel is weekly.
280-
281----
282-
283-## 4. Approvals, isolation and recovery
284-
285-### 4.1 Gates
286-
287-| Gate | Covers | Approver | Proof |
288-|---|---|---|---|
289-| POST | Every public post (video, carousel, AEO page, any LinkedIn or X post) | Devin, Alex or Meagan (roles settle in ZAB-101); AEO: Meagan | `approvals` row bound to the digest |
290-| SEND | Every email to a real person | ZAB-55 approver; Devin until it settles | Row listing each message commitment |
291-| SPEND | Any paid plan; vendor not on the OK list; metered spend over the monthly cap in `02-stack/budget.json` (start $10); Higgsfield over the weekly cap (start 300 credits) | Devin only | `approvals` row, gate `spend` |
292-| CLAIM | Every claim in a sales video, AEO page, email, carousel | A person | `claims` rows with `checked_by` |
293-| RIGHTS | Client or tester material; any person on camera | Written permission on file | `rights.json` names the record |
294-| NAME / PRICE | Product name and prices on screen | People via ZAB-51 and a price decision | Flags in `brand.json`, changed only in a commit citing the decision |
295-| CODE | Any change to gate code, QC checks or rubric checks | Sol review, then merge | Review record. A changed check with no record scores 0. |
296-
297-### 4.2 How the gates hold (defence in depth)
298-
--
478----
479-
480:## 9. Folder map
481-
482-```
483-$ME/bin/engine
484-$ME/02-stack/      STACK.md, versions.lock.json, budget.json, platform-apps.md, launchd/
485-$ME/03-pipelines/  _lib/, intel/, plan/, script/, cut/, qc/, product/, stills/, aeo/, email/, digest/, measure/, learn/, judge/, gate/, ops/
486-$ME/04-agents/     routing.json, ROUTING.md, niche.md, roles/, judges/ (rubrics, anchors index, slop controls)
487-$ME/05-brand/      brand.json, voice.md, claims.md, lexicon.txt, people.json, safe-zones.json, references/
488-$ME/06-templates/  video/daily-v1/, video/product-v1/, motion/<block>/, stills/carousel-v1/, stills/cover-v1/, email/, aeo/, review/, dashboard/
489-$ME/07-outputs/    acceptance-01/, daily/day-NN/vN/, scripts/2026-Www/, digest/, calendar/, dashboard/, learning/
490-$ME/08-audit/      checks/, verify/YYYY-MM-DD/, gate-tests/, judge-runs/, acceptance-01/
491-$ME/data/          *.jsonl, _rehearsal/, engine.sqlite (ignored), inbox.txt
492-$ME/assets/        raw/, generated/, renders/, stills/, audio/, INDEX.json
493-```
494-
495-`05-brand/references/` holds URLs and our notes, never third-party media. `.gitignore` adds `data/engine.sqlite`, `assets/raw/`, `assets/renders/` and the private anchors folder.
496-
497-Twelve motion blocks live in `06-templates/motion/`, each with `block.html`, `params.schema.json`, `reference.json` and five-frame PNGs.

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'nl -ba 03-pipelines/_lib/manifest.py; nl -ba 03-pipelines/_lib/data.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""manifest.json per run (SPEC 3.5) and the rights line (SPEC 2.3).
     2	
     3	A manifest lists every input and output with SHA-256. `verify()` re-hashes every listed file: one
     4	changed byte fails it, and so does an edit to the manifest itself (`content_digest`).
     5	
     6	Paths inside a manifest are relative to the manifest's folder, or an `asset_id` that resolves through
     7	assets/INDEX.json. Nothing absolute and no secret is ever written (the writer refuses).
     8	"""
     9	from __future__ import annotations
    10	
    11	import json
    12	import os
    13	import secrets
    14	import time
    15	from dataclasses import dataclass, field
    16	from pathlib import Path
    17	from typing import Any
    18	
    19	from . import SCHEMA_VERSION
    20	from .atomic import atomic_write_json
    21	from .hashing import sha256_file, sha256_json
    22	from .secrets_scan import scan_text
    23	
    24	RIGHTS_KEYS = ("inputs", "source", "licence", "scope", "ai_disclosure")
    25	MANIFEST_NAME = "manifest.json"
    26	
    27	
    28	class ManifestError(ValueError):
    29	    pass
    30	
    31	
    32	def new_run_id(pipeline: str) -> str:
    33	    return f"{pipeline}-{time.strftime('%Y%m%dT%H%M%SZ', time.gmtime())}-{secrets.token_hex(3)}"
    34	
    35	
    36	def rights_line(*, inputs: list[str], source: str, licence: str, scope: str,
    37	                ai_disclosure: str = "none", permissions: list[str] | None = None,
    38	                internal_rehearsal: bool = False, job_ids: list[str] | None = None) -> dict:
    39	    """Build a rights block. `ai_disclosure` is "none" or a plain description of what was generated."""
    40	    r: dict[str, Any] = {"inputs": list(inputs), "source": source, "licence": licence, "scope": scope,
    41	                         "ai_disclosure": ai_disclosure}
    42	    if permissions:
    43	        r["permissions"] = list(permissions)
    44	    if job_ids:
    45	        r["job_ids"] = list(job_ids)
    46	    if internal_rehearsal:
    47	        r["internal_rehearsal"] = True
    48	    validate_rights(r)
    49	    return r
    50	
    51	
    52	def validate_rights(r: dict) -> None:
    53	    missing = [k for k in RIGHTS_KEYS if k not in r]
    54	    if missing:
    55	        raise ManifestError(f"rights line is missing {missing}")
    56	    if not isinstance(r["inputs"], list) or not r["inputs"]:
    57	        raise ManifestError("rights.inputs must be a non-empty list")
    58	    for k in ("source", "licence", "scope", "ai_disclosure"):
    59	        if not isinstance(r[k], str) or not r[k].strip():
    60	            raise ManifestError(f"rights.{k} must be a non-empty string")
    61	
    62	
    63	def rights_text(r: dict) -> str:
    64	    """One readable line for a caption file or a review page."""
    65	    ai = "no AI-generated material" if r["ai_disclosure"].strip().lower() == "none" else f"AI: {r['ai_disclosure']}"
    66	    return (f"Rights: inputs {', '.join(r['inputs'])}; source {r['source']}; licence {r['licence']}; "
    67	            f"scope {r['scope']}; {ai}.")
    68	
    69	
    70	def write_rights_json(path: str | Path, rights: dict) -> Path:
    71	    validate_rights(rights)
    72	    return atomic_write_json(path, rights)
    73	
    74	
    75	def _file_entry(base: Path, path: str | Path, role: str | None = None) -> dict:
    76	    p = Path(path)
    77	    if not p.is_absolute():
    78	        p = (base / p)
    79	    p = p.resolve()
    80	    if not p.is_file():
    81	        raise ManifestError(f"listed file does not exist: {p}")
    82	    rel = os.path.relpath(p, base.resolve())
    83	    e = {"path": Path(rel).as_posix(), "sha256": sha256_file(p), "bytes": p.stat().st_size}
    84	    if role:
    85	        e["role"] = role
    86	    return e
    87	
    88	
    89	@dataclass
    90	class ManifestBuilder:
    91	    pipeline: str
    92	    run_dir: Path
    93	    run_id: str = ""
    94	    models: list = field(default_factory=list)
    95	    prompt_versions: dict = field(default_factory=dict)
    96	    tools: dict = field(default_factory=dict)
    97	    higgsfield: list = field(default_factory=list)
    98	    ai_generated: bool = False
    99	    rights: dict | None = None
   100	    qc: Any = None
   101	    judge: Any = None
   102	    approval_ref: str | None = None
   103	    internal_rehearsal: bool = False
   104	    extra: dict = field(default_factory=dict)
   105	    _inputs: list = field(default_factory=list)
   106	    _outputs: list = field(default_factory=list)
   107	
   108	    def __post_init__(self) -> None:
   109	        self.run_dir = Path(self.run_dir)
   110	        self.run_id = self.run_id or new_run_id(self.pipeline)
   111	
   112	    def add_input(self, path: str | Path, role: str | None = None) -> "ManifestBuilder":
   113	        self._inputs.append(_file_entry(self.run_dir, path, role))
   114	        return self
   115	
   116	    def add_output(self, path: str | Path, role: str | None = None) -> "ManifestBuilder":
   117	        self._outputs.append(_file_entry(self.run_dir, path, role))
   118	        return self
   119	
   120	    def add_asset_input(self, asset_id: str, sha256: str, role: str | None = None) -> "ManifestBuilder":
   121	        e = {"asset_id": asset_id, "sha256": sha256}
   122	        if role:
   123	            e["role"] = role
   124	        self._inputs.append(e)
   125	        return self
   126	
   127	    def add_higgsfield(self, job_id: str, model: str, credits: float, prompt: str,
   128	                       cost_probe: str | None = None) -> "ManifestBuilder":
   129	        j = {"job_id": job_id, "model": model, "credits": credits, "prompt": prompt}
   130	        if cost_probe:
   131	            j["cost_probe"] = cost_probe
   132	        self.higgsfield.append(j)
   133	        self.ai_generated = True
   134	        return self
   135	
   136	    def build(self) -> dict:
   137	        from .models import BANNED_MODELS  # local import: models imports runlog imports data
   138	        if self.rights is None:
   139	            raise ManifestError("a manifest needs a rights block (inputs, source, licence, scope, ai_disclosure)")
   140	        validate_rights(self.rights)
   141	        body = {
   142	            "schema_version": SCHEMA_VERSION,
   143	            "run_id": self.run_id,
   144	            "pipeline": self.pipeline,
   145	            "created_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
   146	            "internal_rehearsal": self.internal_rehearsal or bool(self.rights.get("internal_rehearsal")),
   147	            "inputs": self._inputs,
   148	            "models": self.models,
   149	            "prompt_versions": self.prompt_versions,
   150	            "tools": self.tools,
   151	            "higgsfield": self.higgsfield,
   152	            "ai_generated": self.ai_generated or bool(self.higgsfield),
   153	            "outputs": self._outputs,
   154	            "rights": self.rights,
   155	            "qc": self.qc,
   156	            "judge": self.judge,
   157	            "approval_ref": self.approval_ref,
   158	        }
   159	        clash = sorted(set(self.extra) & (set(body) | {"content_digest"}))
   160	        if clash:
   161	            raise ManifestError(f"`extra` must not overwrite manifest fields: {clash}")
   162	        body.update(self.extra)
   163	        # Validate the document as a whole, after every merge: a banned model id may not appear in
   164	        # `models`, in a Higgsfield job, or in any `extra` field.
   165	        text = json.dumps(body, sort_keys=True, ensure_ascii=False)
   166	        for b in BANNED_MODELS:
   167	            if b in text:
   168	                raise ManifestError(f"banned model id in manifest: {b}")
   169	        body["content_digest"] = sha256_json({k: v for k, v in body.items() if k != "content_digest"})
   170	        return body
   171	
   172	    def write(self, name: str = MANIFEST_NAME) -> Path:
   173	        body = self.build()
   174	        text = json.dumps(body, indent=2, sort_keys=True, ensure_ascii=False)
   175	        hits = scan_text(text)
   176	        if hits:
   177	            raise ManifestError("refusing to write a manifest that holds secret-like text: "
   178	                                + ", ".join(f"{h.kind}@line{h.line}" for h in hits))
   179	        return atomic_write_json(self.run_dir / name, body)
   180	
   181	
   182	@dataclass
   183	class VerifyReport:
   184	    ok: bool
   185	    checked: int
   186	    problems: list[dict]
   187	
   188	    def as_dict(self) -> dict:
   189	        return {"ok": self.ok, "checked": self.checked, "problems": self.problems}
   190	
   191	
   192	def verify(manifest_path: str | Path, *, asset_index: dict | None = None) -> VerifyReport:
   193	    """Re-hash every file a manifest lists. Fails on a changed byte, a missing file or an edited manifest."""
   194	    mp = Path(manifest_path)
   195	    base = mp.parent
   196	    m = json.loads(mp.read_text(encoding="utf-8"))
   197	    problems: list[dict] = []
   198	    digest = m.get("content_digest")
   199	    if digest is None:
   200	        problems.append({"kind": "manifest", "problem": "content_digest missing"})
   201	    elif sha256_json({k: v for k, v in m.items() if k != "content_digest"}) != digest:
   202	        problems.append({"kind": "manifest", "problem": "manifest was edited after it was written"})
   203	    for key in ("run_id", "pipeline", "inputs", "outputs", "models", "prompt_versions", "tools",
   204	                "higgsfield", "ai_generated", "rights"):
   205	        if key not in m:
   206	            problems.append({"kind": "manifest", "problem": f"missing key {key!r}"})
   207	    try:
   208	        validate_rights(m.get("rights") or {})
   209	    except ManifestError as e:
   210	        problems.append({"kind": "rights", "problem": str(e)})
   211	    checked = 0
   212	    for section in ("inputs", "outputs"):
   213	        for e in m.get(section, []):
   214	            checked += 1
   215	            expected = e.get("sha256")
   216	            if "asset_id" in e:
   217	                if asset_index is None:
   218	                    from . import assets
   219	                    asset_index = assets.load_index()
   220	                rec = {a["id"]: a for a in asset_index.get("assets", [])}.get(e["asset_id"])
   221	                if rec is None:
   222	                    problems.append({"kind": section, "asset_id": e["asset_id"], "problem": "asset id not in index"})
   223	                    continue
   224	                if rec.get("sha256") != expected:
   225	                    problems.append({"kind": section, "asset_id": e["asset_id"], "problem": "index sha256 differs"})
   226	                # Index metadata never stands in for the bytes: the file must be readable here.
   227	                target = Path(rec["resolved_path"]) if rec.get("resolved_path") else None
   228	                if target is None or not target.is_file():
   229	                    problems.append({"kind": section, "asset_id": e["asset_id"],
   230	                                     "problem": "asset file missing or unresolved; cannot re-hash"})
   231	                elif sha256_file(target) != expected:
   232	                    problems.append({"kind": section, "asset_id": e["asset_id"], "problem": "file sha256 differs"})
   233	                continue
   234	            p = (base / e["path"]).resolve()
   235	            if not p.is_file():
   236	                problems.append({"kind": section, "path": e["path"], "problem": "file missing"})
   237	            elif sha256_file(p) != expected:
   238	                problems.append({"kind": section, "path": e["path"], "problem": "sha256 mismatch",
   239	                                 "expected": expected, "actual": sha256_file(p)})
   240	    return VerifyReport(not problems, checked, problems)
     1	"""JSONL store: the durable record (SPEC 3.5). SQLite is a disposable index built from these files.
     2	
     3	Guarantees
     4	  * One writer at a time: an exclusive `flock` on data/.writer.lock covers check, repair and append.
     5	  * Each row is one `write()` of a full line to an O_APPEND file, then `fsync`. A crash leaves at most
     6	    one unterminated tail.
     7	  * A torn tail (bytes after the last newline) is quarantined before the next append. If the tail is a
     8	    complete valid row, only the missing newline is repaired.
     9	  * An idempotency key writes once per table. A repeat returns the first row and writes nothing.
    10	  * Rehearsal rows go to data/_rehearsal/ and never count as live.
    11	  * Corrections append a superseding row. Rows are never edited in place.
    12	  * `audit` rows form a hash chain computed under the same lock.
    13	"""
    14	from __future__ import annotations
    15	
    16	import base64
    17	import fcntl
    18	import json
    19	import os
    20	import secrets
    21	import time
    22	from contextlib import contextmanager
    23	from dataclasses import dataclass
    24	from datetime import datetime, timezone
    25	from pathlib import Path
    26	from typing import Any, Iterator
    27	
    28	from . import paths, schema
    29	from .atomic import atomic_write_bytes, fsync_dir
    30	from .hashing import sha256_bytes, sha256_json
    31	
    32	LOCK_TIMEOUT_S = 60.0
    33	GENESIS_HASH = "0" * 64
    34	
    35	
    36	class LockTimeout(RuntimeError):
    37	    pass
    38	
    39	
    40	class StaleCorrection(RuntimeError):
    41	    """The row to correct was already superseded (two writers corrected the same predecessor)."""
    42	
    43	
    44	def utc_now() -> str:
    45	    return datetime.now(timezone.utc).isoformat(timespec="milliseconds").replace("+00:00", "Z")
    46	
    47	
    48	def new_id(prefix: str, idem: str | None = None, table: str = "", rehearsal: bool = False) -> str:
    49	    """Row id. A key-derived id is namespaced by table and by store (live or rehearsal), so the same key
    50	    written to both stores gives two different ids."""
    51	    if idem is not None:
    52	        ns = table + (":rehearsal" if rehearsal else "")
    53	        return f"{prefix}_{sha256_bytes((ns + ':' + idem).encode())[:20]}"
    54	    return f"{prefix}_{time.time_ns():x}{secrets.token_hex(3)}"
    55	
    56	
    57	@dataclass
    58	class AppendResult:
    59	    row: dict
    60	    written: bool            # False when an idempotency key already existed
    61	    repaired: str | None = None   # "quarantined" | "newline_added" when a torn tail was handled
    62	
    63	
    64	@dataclass
    65	class ScanReport:
    66	    table: str
    67	    path: str
    68	    rows: int
    69	    bad_lines: list[tuple[int, str]]      # (line number, reason)
    70	    torn_tail: bool
    71	
    72	    @property
    73	    def ok(self) -> bool:
    74	        return not self.bad_lines and not self.torn_tail
    75	
    76	
    77	class _Index:
    78	    """Incremental id and idempotency-key index for one JSONL file (valid while the file only grows)."""
    79	    __slots__ = ("inode", "offset", "ids", "idem")
    80	
    81	    def __init__(self) -> None:
    82	        self.inode = -1
    83	        self.offset = 0
    84	        self.ids: set[str] = set()
    85	        self.idem: dict[str, dict] = {}
    86	
    87	
    88	class Store:
    89	    def __init__(self, root: str | Path | None = None):
    90	        self.root = Path(root).resolve() if root else paths.engine_root()
    91	        self.dir = paths.data_dir(self.root)
    92	        self.rehearsal_dir = self.dir / "_rehearsal"
    93	        self.quarantine_dir = self.dir / "_quarantine"
    94	        self.lock_path = self.dir / ".writer.lock"
    95	        self._indexes: dict[str, _Index] = {}
    96	        self._lock_depth = 0
    97	        self._lock_fd: int | None = None
    98	
    99	    # ---- paths ----------------------------------------------------------------------------
   100	    def table_path(self, table: str, rehearsal: bool = False) -> Path:
   101	        if table not in schema.TABLES:
   102	            raise KeyError(f"unknown table {table!r}")
   103	        return (self.rehearsal_dir if rehearsal else self.dir) / f"{table}.jsonl"
   104	
   105	    def ensure_files(self) -> None:
   106	        """Create an empty JSONL file for every table (live) and the rehearsal folder."""
   107	        self.dir.mkdir(parents=True, exist_ok=True)
   108	        self.rehearsal_dir.mkdir(parents=True, exist_ok=True)
   109	        with self.writer_lock():
   110	            for t in schema.TABLE_NAMES:
   111	                p = self.table_path(t)
   112	                if not p.exists():
   113	                    p.touch()
   114	
   115	    # ---- the one writer lock --------------------------------------------------------------
   116	    @contextmanager
   117	    def writer_lock(self, timeout: float = LOCK_TIMEOUT_S) -> Iterator[None]:
   118	        if self._lock_depth:                       # re-entrant inside one process
   119	            self._lock_depth += 1
   120	            try:
   121	                yield
   122	            finally:
   123	                self._lock_depth -= 1
   124	            return
   125	        self.dir.mkdir(parents=True, exist_ok=True)
   126	        fd = os.open(self.lock_path, os.O_RDWR | os.O_CREAT, 0o644)
   127	        deadline = time.monotonic() + timeout
   128	        try:
   129	            while True:
   130	                try:
   131	                    fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
   132	                    break
   133	                except BlockingIOError:
   134	                    if time.monotonic() > deadline:
   135	                        raise LockTimeout(f"could not take {self.lock_path} in {timeout}s") from None
   136	                    time.sleep(0.005)
   137	            self._lock_fd, self._lock_depth = fd, 1
   138	            try:
   139	                yield
   140	            finally:
   141	                self._lock_depth, self._lock_fd = 0, None
   142	                fcntl.flock(fd, fcntl.LOCK_UN)
   143	        finally:
   144	            os.close(fd)
   145	
   146	    # ---- quarantine -----------------------------------------------------------------------
   147	    def _quarantine(self, table: str, raw: bytes, reason: str, source: Path, line_no: int | None = None) -> None:
   148	        self.quarantine_dir.mkdir(parents=True, exist_ok=True)
   149	        entry = {
   150	            "table": table, "quarantined_at": utc_now(), "reason": reason, "source": source.name,
   151	            "line": line_no, "bytes": len(raw), "sha256": sha256_bytes(raw),
   152	            "raw_b64": base64.b64encode(raw).decode("ascii"),
   153	            "raw_text": raw.decode("utf-8", errors="replace")[:2000],
   154	        }
   155	        qp = self.quarantine_dir / f"{table}.quarantine.jsonl"
   156	        with open(qp, "ab") as f:
   157	            f.write((json.dumps(entry, ensure_ascii=False, sort_keys=True) + "\n").encode("utf-8"))
   158	            f.flush()
   159	            os.fsync(f.fileno())
   160	        fsync_dir(self.quarantine_dir)
   161	
   162	    def quarantined(self, table: str) -> list[dict]:
   163	        qp = self.quarantine_dir / f"{table}.quarantine.jsonl"
   164	        if not qp.exists():
   165	            return []
   166	        return [json.loads(ln) for ln in qp.read_text(encoding="utf-8").splitlines() if ln.strip()]
   167	
   168	    def _repair_tail(self, table: str, path: Path) -> str | None:
   169	        """Under the lock: handle bytes after the last newline. Returns what was done."""
   170	        if not path.exists() or path.stat().st_size == 0:
   171	            return None
   172	        with open(path, "rb") as f:
   173	            data = f.read()
   174	        if data.endswith(b"\n"):
   175	            return None
   176	        cut = data.rfind(b"\n") + 1
   177	        tail = data[cut:]
   178	        ok = False
   179	        try:
   180	            row = json.loads(tail.decode("utf-8"))
   181	            ok = isinstance(row, dict) and not schema.validate(table, row)
   182	        except (UnicodeDecodeError, json.JSONDecodeError):
   183	            ok = False
   184	        if ok:
   185	            with open(path, "ab") as f:
   186	                f.write(b"\n")
   187	                f.flush()
   188	                os.fsync(f.fileno())
   189	            self._indexes.pop(str(path), None)
   190	            return "newline_added"
   191	        self._quarantine(table, tail, "torn_tail", path)
   192	        fd = os.open(path, os.O_RDWR)
   193	        try:
   194	            os.ftruncate(fd, cut)
   195	            os.fsync(fd)
   196	        finally:
   197	            os.close(fd)
   198	        self._indexes.pop(str(path), None)
   199	        return "quarantined"
   200	
   201	    # ---- index ----------------------------------------------------------------------------
   202	    def _index(self, path: Path) -> _Index:
   203	        key = str(path)
   204	        idx = self._indexes.get(key)
   205	        if idx is None:
   206	            idx = self._indexes[key] = _Index()
   207	        try:
   208	            st = path.stat()
   209	        except FileNotFoundError:
   210	            idx.inode, idx.offset, idx.ids, idx.idem = -1, 0, set(), {}
   211	            return idx
   212	        if st.st_ino != idx.inode or st.st_size < idx.offset:
   213	            idx.inode, idx.offset, idx.ids, idx.idem = st.st_ino, 0, set(), {}
   214	        if st.st_size > idx.offset:
   215	            with open(path, "rb") as f:
   216	                f.seek(idx.offset)
   217	                chunk = f.read()
   218	            end = chunk.rfind(b"\n") + 1            # only complete lines
   219	            for line in chunk[:end].splitlines():
   220	                try:
   221	                    row = json.loads(line)
   222	                except json.JSONDecodeError:
   223	                    continue
   224	                if isinstance(row, dict):
   225	                    if "id" in row:
   226	                        idx.ids.add(row["id"])
   227	                    if row.get("idempotency_key") is not None:
   228	                        idx.idem.setdefault(row["idempotency_key"], row)
   229	            idx.offset += end
   230	        return idx
   231	
   232	    # ---- append ---------------------------------------------------------------------------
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
   264	            idx = self._index(path)
   265	            if idem is not None and idem in idx.idem:
   266	                return AppendResult(idx.idem[idem], False, repaired)
   267	            if row["id"] in idx.ids:
   268	                raise ValueError(f"{table}: id {row['id']!r} already exists")
   269	            if table == "audit":
   270	                row["prev_hash"] = self._last_audit_hash(path)
   271	                row["hash"] = audit_hash(row)
   272	            line = (json.dumps(row, ensure_ascii=False, sort_keys=True, allow_nan=False) + "\n").encode("utf-8")
   273	            new_file = not path.exists()
   274	            fd = os.open(path, os.O_WRONLY | os.O_APPEND | os.O_CREAT, 0o644)
   275	            try:
   276	                n = os.write(fd, line)
   277	                while n < len(line):                       # a short write must not leave a torn row
   278	                    n += os.write(fd, line[n:])
   279	                os.fsync(fd)
   280	            finally:
   281	                os.close(fd)
   282	            if new_file:
   283	                fsync_dir(path.parent)
   284	            return AppendResult(row, True, repaired)
   285	
   286	    def find_idem(self, table: str, key: str, *, rehearsal: bool = False) -> dict | None:
   287	        """The row already written under this idempotency key in this store, or None."""
   288	        path = self.table_path(table, rehearsal)
   289	        with self.writer_lock():
   290	            self._repair_tail(table, path)
   291	            return self._index(path).idem.get(key)
   292	
   293	    def correct(self, table: str, old_id: str, changes: dict, *, rehearsal: bool = False,
   294	                idempotency_key: str | None = None) -> AppendResult:
   295	        """Append a superseding row: the old row's fields with `changes` applied.
   296	
   297	        Runs under the writer lock: the old row must still be current in its own store (live or
   298	        rehearsal). A second correction of an already-superseded row raises `StaleCorrection`; correct
   299	        the newest row instead. A repeated idempotency key returns the first result."""
   300	        with self.writer_lock():
   301	            if idempotency_key is not None:
   302	                hit = self.find_idem(table, idempotency_key, rehearsal=rehearsal)
   303	                if hit is not None:
   304	                    return AppendResult(hit, False)
   305	            old = self.get(table, old_id, rehearsal=rehearsal)
   306	            if old is None:
   307	                raise KeyError(f"{table}: no {'rehearsal ' if rehearsal else ''}row {old_id!r}")
   308	            newer = [r["id"] for r in self.read(table, rehearsal=rehearsal) if r.get("supersedes") == old_id]
   309	            if newer:
   310	                raise StaleCorrection(f"{table}: row {old_id!r} is already superseded by {newer}; correct the newest row")
   311	            new = {k: v for k, v in old.items()
   312	                   if k not in ("id", "created_at", "idempotency_key", "supersedes", "rehearsal")}
   313	            new.update({k: v for k, v in changes.items() if k != "rehearsal"})
   314	            new["supersedes"] = old_id
   315	            return self.append(table, new, rehearsal=rehearsal, idempotency_key=idempotency_key)
   316	
   317	    # ---- audit chain ----------------------------------------------------------------------
   318	    def _last_audit_hash(self, path: Path) -> str:
   319	        last = None
   320	        if path.exists():
   321	            with open(path, "rb") as f:
   322	                for line in f:
   323	                    if line.strip():
   324	                        last = line
   325	        if last is None:
   326	            return GENESIS_HASH
   327	        return json.loads(last)["hash"]
   328	
   329	    def verify_audit_chain(self, rehearsal: bool = False) -> tuple[bool, str]:
   330	        """Verify the chain from the raw file bytes. A malformed, schema-invalid, unterminated or
   331	        wrongly-placed line is a failure, never skipped; so is a null or missing hash."""
   332	        path = self.table_path("audit", rehearsal)
   333	        if not path.exists():
   334	            return True, "chain intact (no audit file)"
   335	        data = path.read_bytes()
   336	        if data and not data.endswith(b"\n"):
   337	            return False, "audit file ends with an unterminated line"
   338	        prev = GENESIS_HASH
   339	        seen: set[str] = set()
   340	        n = 0
   341	        for raw in data.split(b"\n")[:-1]:
   342	            n += 1
   343	            if not raw.strip():
   344	                return False, f"line {n}: blank line inside the audit chain"
   345	            try:
   346	                row = json.loads(raw.decode("utf-8"))
   347	            except (UnicodeDecodeError, json.JSONDecodeError):
   348	                return False, f"line {n}: not valid JSON"
   349	            if not isinstance(row, dict):
   350	                return False, f"line {n}: not a JSON object"
   351	            errs = schema.validate("audit", row) or self._placement_errors(row, path)
   352	            if errs:
   353	                return False, f"line {n} ({row.get('id')}): " + "; ".join(errs)
   354	            if not (isinstance(row.get("hash"), str) and isinstance(row.get("prev_hash"), str)):
   355	                return False, f"line {n} ({row.get('id')}): hash or prev_hash is not a string"
   356	            if row["id"] in seen:
   357	                return False, f"line {n} ({row['id']}): duplicate id"
   358	            seen.add(row["id"])
   359	            if row["prev_hash"] != prev:
   360	                return False, f"row {n} ({row['id']}): prev_hash does not match the row before it"
   361	            if audit_hash(row) != row["hash"]:
   362	                return False, f"row {n} ({row['id']}): content does not match its hash"
   363	            prev = row["hash"]
   364	        return True, "chain intact"
   365	
   366	    # ---- read -----------------------------------------------------------------------------
   367	    def _iter_file(self, table: str, path: Path) -> Iterator[tuple[int, dict | None, str | None]]:
   368	        if not path.exists():
   369	            return
   370	        with open(path, "rb") as f:
   371	            data = f.read()
   372	        lines = data.split(b"\n")
   373	        # The last element is b"" (file ends with a newline) or a torn tail: never yield it as a row.
   374	        for n, raw in enumerate(lines[:-1], 1):
   375	            if not raw.strip():
   376	                continue
   377	            try:
   378	                row = json.loads(raw.decode("utf-8"))
   379	            except (UnicodeDecodeError, json.JSONDecodeError):
   380	                yield n, None, "not valid JSON"
   381	                continue
   382	            if not isinstance(row, dict):
   383	                yield n, None, "not a JSON object"
   384	                continue
   385	            errs = schema.validate(table, row) or self._placement_errors(row, path)
   386	            if errs:
   387	                yield n, None, "; ".join(errs)
   388	                continue
   389	            yield n, row, None
   390	
   391	    def _placement_errors(self, row: dict, path: Path) -> list[str]:
   392	        """A row's rehearsal flag must match the store it sits in (live rows never carry the flag)."""
   393	        in_rehearsal = path.parent == self.rehearsal_dir
   394	        if bool(row.get("rehearsal")) == in_rehearsal:
   395	            return []
   396	        return ["rehearsal row in the live file" if not in_rehearsal
   397	                else "row in the rehearsal folder is not flagged rehearsal"]
   398	
   399	    def read(self, table: str, *, rehearsal: bool | None = False) -> list[dict]:
   400	        """Valid rows. rehearsal False = live only, True = rehearsal only, None = both."""
   401	        out: list[dict] = []
   402	        for flag in ((False,) if rehearsal is False else (True,) if rehearsal is True else (False, True)):
   403	            for _, row, _err in self._iter_file(table, self.table_path(table, flag)):
   404	                if row is not None:
   405	                    out.append(row)
   406	        return out
   407	
   408	    def current(self, table: str, *, rehearsal: bool | None = False) -> list[dict]:
   409	        """Rows that no later row supersedes."""
   410	        rows = self.read(table, rehearsal=rehearsal)
   411	        gone = {r["supersedes"] for r in rows if r.get("supersedes")}
   412	        return [r for r in rows if r["id"] not in gone]
   413	
   414	    def get(self, table: str, row_id: str, *, rehearsal: bool | None = None) -> dict | None:
   415	        for r in self.read(table, rehearsal=rehearsal):
   416	            if r["id"] == row_id:
   417	                return r
   418	        return None
   419	
   420	    def count(self, table: str, *, rehearsal: bool | None = False) -> int:
   421	        return len(self.read(table, rehearsal=rehearsal))
   422	
   423	    def counts(self, *, rehearsal: bool | None = False) -> dict[str, int]:
   424	        return {t: self.count(t, rehearsal=rehearsal) for t in schema.TABLE_NAMES}
   425	
   426	    # ---- scan / repair --------------------------------------------------------------------
   427	    def scan(self, table: str, *, rehearsal: bool = False) -> ScanReport:
   428	        path = self.table_path(table, rehearsal)
   429	        bad: list[tuple[int, str]] = []
   430	        rows = 0
   431	        for n, row, err in self._iter_file(table, path):
   432	            if row is None:
   433	                bad.append((n, err or "invalid"))
   434	            else:
   435	                rows += 1
   436	        torn = path.exists() and path.stat().st_size > 0 and not path.read_bytes().endswith(b"\n")
   437	        return ScanReport(table, str(path), rows, bad, torn)
   438	
   439	    def repair(self, table: str, *, rehearsal: bool = False) -> dict:
   440	        """Quarantine a torn tail and any invalid lines; rewrite the file atomically. Under the lock."""
   441	        path = self.table_path(table, rehearsal)
   442	        with self.writer_lock():
   443	            tail = self._repair_tail(table, path)
   444	            if not path.exists():
   445	                return {"table": table, "tail": tail, "moved": 0}
   446	            keep: list[bytes] = []
   447	            moved = 0
   448	            for n, raw in enumerate(path.read_bytes().split(b"\n")[:-1], 1):
   449	                if not raw.strip():
   450	                    continue
   451	                bad = None
   452	                try:
   453	                    obj = json.loads(raw.decode("utf-8"))
   454	                    errs = ((schema.validate(table, obj) or self._placement_errors(obj, path))
   455	                            if isinstance(obj, dict) else ["not a JSON object"])
   456	                    bad = "; ".join(errs) if errs else None
   457	                except (UnicodeDecodeError, json.JSONDecodeError):
   458	                    bad = "not valid JSON"
   459	                if bad:
   460	                    self._quarantine(table, raw, f"invalid_line: {bad}", path, n)
   461	                    moved += 1
   462	                else:
   463	                    keep.append(raw)
   464	            if moved:
   465	                atomic_write_bytes(path, b"".join(k + b"\n" for k in keep))
   466	                self._indexes.pop(str(path), None)
   467	            return {"table": table, "tail": tail, "moved": moved}
   468	
   469	
   470	def audit_hash(row: dict) -> str:
   471	    body = {k: v for k, v in row.items() if k != "hash"}
   472	    return sha256_json(body)
   473	
   474	
   475	_default: Store | None = None
   476	
   477	
   478	def default_store() -> Store:
   479	    global _default
   480	    root = paths.engine_root()
   481	    if _default is None or _default.root != root:
   482	        _default = Store(root)
   483	    return _default
   484	
   485	
   486	def append(table: str, row: dict, **kw: Any) -> AppendResult:
   487	    return default_store().append(table, row, **kw)
   488	
   489	
   490	def read(table: str, **kw: Any) -> list[dict]:
   491	    return default_store().read(table, **kw)

codex
The files have fixes from earlier reviews. I’m checking those fixes against concrete edge cases: omitted manifests, metadata with empty values, asset-index coverage, and valid relative paths in the planted test.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 03-pipelines/doctor/checks.py; nl -ba 03-pipelines/doctor/cli.py; cat 03-pipelines/_lib/tests/_worker.py; rg -n 'A1|A2|A3|A4' 03-pipelines/verify/tests/test_verify.py; sed -n '1,100p' 03-pipelines/_lib/envsafe.py; cat bin/engine" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""Doctor checks. Each returns a dict: {name, status ok|warn|fail, required, detail, ...}.
     2	
     3	`fail` on a required check makes `engine doctor` exit 1. `warn` never does.
     4	"""
     5	from __future__ import annotations
     6	
     7	import json
     8	import os
     9	import shutil
    10	import subprocess
    11	import sys
    12	import tempfile
    13	import time
    14	from pathlib import Path
    15	
    16	from _lib import assets, budget, db, envsafe, models, paths, runlog, schema, secrets_scan, versions
    17	from _lib.data import Store
    18	from _lib.hashing import sha256_file
    19	
    20	HERE = Path(__file__).resolve().parent
    21	GOLDEN = HERE / "golden"
    22	GOLDEN_MP4 = GOLDEN / "golden.mp4"
    23	HF_VERSION = "0.9.70"
    24	
    25	
    26	def _res(name: str, status: str, detail: str = "", *, required: bool = True, **extra) -> dict:
    27	    return {"name": name, "status": status, "required": required, "detail": detail, **extra}
    28	
    29	
    30	def _child_env() -> dict:
    31	    return envsafe.tool_env()
    32	
    33	
    34	# ---- versions --------------------------------------------------------------------------------
    35	def check_versions(root: Path) -> list[dict]:
    36	    out = []
    37	    for tc in versions.check_all(root):
    38	        d = tc.as_dict()
    39	        out.append(_res(f"version:{tc.name}", "ok" if tc.ok else "fail", tc.detail,
    40	                        pin=tc.pin, policy=tc.policy, installed=tc.installed,
    41	                        **{k: v for k, v in d.items() if k not in ("name", "pin", "policy", "installed", "ok", "detail")}))
    42	    return out
    43	
    44	
    45	# ---- tone-map --------------------------------------------------------------------------------
    46	def probe_tonemap() -> dict:
    47	    """Can this ffmpeg turn 10-bit HDR (BT.2020 PQ) into SDR BT.709? It needs `tonemap` plus either
    48	    `zscale` (the zimg route) or `libplacebo`. The answer comes from a real filter run, not from a list."""
    49	    ff = shutil.which("ffmpeg")
    50	    if not ff:
    51	        return {"supported": False, "method": None, "reason": "ffmpeg not found", "filters": {}}
    52	    listing = subprocess.run([ff, "-hide_banner", "-filters"], capture_output=True, text=True, check=False,
    53	                             env=_child_env()).stdout
    54	    names = {ln.split()[1] for ln in listing.splitlines() if len(ln.split()) > 2 and ln.startswith(" ")}
    55	    filters = {n: n in names for n in ("tonemap", "zscale", "libplacebo")}
    56	    chains = {
    57	        "zscale+tonemap": "zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=tonemap=hable:desat=0,"
    58	                          "zscale=t=bt709:m=bt709:r=tv,format=yuv420p",
    59	        "libplacebo": "libplacebo=tonemapping=bt.2390:colorspace=bt709:color_primaries=bt709:color_trc=bt709:"
    60	                      "format=yuv420p",
    61	    }
    62	    ok_method = None
    63	    errors = {}
    64	    for method, vf in chains.items():
    65	        p = subprocess.run(
    66	            [ff, "-hide_banner", "-v", "error", "-f", "lavfi", "-i", "color=c=gray:s=64x64:d=0.2,format=yuv420p10le",
    67	             "-vf", vf, "-frames:v", "1", "-f", "null", "-"], capture_output=True, text=True, check=False,
    68	            env=_child_env())
    69	        if p.returncode == 0:
    70	            ok_method = method
    71	            break
    72	        errors[method] = (p.stderr.strip().splitlines() or ["failed"])[-1][:160]
    73	    reason = "" if ok_method else ("no working HDR to SDR chain: " + "; ".join(f"{m}: {e}" for m, e in errors.items()))
    74	    return {"supported": ok_method is not None, "method": ok_method, "reason": reason, "filters": filters,
    75	            "note": "HDR phone footage (HLG or PQ) must be handled before it enters a render when this is no"}
    76	
    77	
    78	def check_tonemap() -> dict:
    79	    t = probe_tonemap()
    80	    answer = "yes" if t["supported"] else "no"
    81	    detail = f"tone-map support: {answer}" + (f" (via {t['method']})" if t["method"] else f" ({t['reason']})")
    82	    return _res("tone-map", "ok", detail, required=False, supported=t["supported"], answer=answer,
    83	                method=t["method"], filters=t["filters"], reason=t["reason"])
    84	
    85	
    86	# ---- golden render diff ----------------------------------------------------------------------
    87	def check_golden(*, timeout: float = 300.0) -> dict:
    88	    name = "hyperframes-golden-diff"
    89	    if not GOLDEN_MP4.is_file():
    90	        return _res(name, "fail", f"golden render is missing: {GOLDEN_MP4}")
    91	    if shutil.which("npx") is None:
    92	        return _res(name, "fail", "npx not found")
    93	    t0 = time.monotonic()
    94	    with tempfile.TemporaryDirectory(prefix="engine-doctor-") as tmp:
    95	        proj = Path(tmp) / "golden"
    96	        shutil.copytree(GOLDEN, proj, ignore=shutil.ignore_patterns(".hyperframes", "*.mp4", "renders"))
    97	        fresh = Path(tmp) / "fresh.mp4"
    98	        r = subprocess.run(["npx", "--yes", f"hyperframes@{HF_VERSION}", "render", "--quality", "draft", "--fps", "30",
    99	                            "--workers", "1", "--quiet", "-o", str(fresh), str(proj)],
   100	                           capture_output=True, text=True, env=_child_env(), timeout=timeout, check=False)
   101	        if r.returncode != 0 or not fresh.is_file():
   102	            return _res(name, "fail", "render failed: " + (r.stderr or r.stdout).strip()[-300:])
   103	        d = subprocess.run(["npx", "--yes", f"hyperframes@{HF_VERSION}", "diff", str(GOLDEN_MP4), str(fresh),
   104	                            "--json", "--out", str(Path(tmp) / "diff")],
   105	                           capture_output=True, text=True, env=_child_env(), timeout=timeout, check=False)
   106	        try:
   107	            rep = json.loads(d.stdout)
   108	        except json.JSONDecodeError:
   109	            return _res(name, "fail", "diff printed no JSON: " + (d.stderr or d.stdout).strip()[-300:])
   110	    ss = rep.get("ssim", {})
   111	    ok = bool(rep.get("pass")) and bool(rep.get("ok", True))
   112	    detail = (f"{'pass' if ok else 'FAIL'}: ssim mean {ss.get('mean')}, p05 {ss.get('p05')}, "
   113	              f"min {ss.get('min')} over {ss.get('frames')} frames; golden sha256 {sha256_file(GOLDEN_MP4)[:12]}")
   114	    return _res(name, "ok" if ok else "fail", detail, ssim=ss, thresholds=rep.get("thresholds"),
   115	                duration=rep.get("duration"), seconds=round(time.monotonic() - t0, 1),
   116	                golden_sha256=sha256_file(GOLDEN_MP4))
   117	
   118	
   119	# ---- data and repo ---------------------------------------------------------------------------
   120	def check_data(root: Path) -> list[dict]:
   121	    out = []
   122	    st = Store(root)
   123	    missing = [t for t in schema.TABLE_NAMES if not st.table_path(t).exists()]
   124	    out.append(_res("data:tables", "fail" if missing else "ok",
   125	                    f"{len(schema.TABLE_NAMES) - len(missing)}/{len(schema.TABLE_NAMES)} JSONL tables exist"
   126	                    + (f"; missing {missing}" if missing else "")))
   127	    bad = []
   128	    quarantined = 0
   129	    for t in schema.TABLE_NAMES:
   130	        for flag in (False, True):
   131	            if st.table_path(t, flag).exists():
   132	                r = st.scan(t, rehearsal=flag)
   133	                if not r.ok:
   134	                    bad.append(f"{t}{' (rehearsal)' if flag else ''}")
   135	        quarantined += len(st.quarantined(t))
   136	    out.append(_res("data:valid", "fail" if bad else "ok",
   137	                    "every row validates, no torn tail" if not bad else f"invalid rows or torn tail in {bad}; run `engine db repair`"))
   138	    out.append(_res("data:quarantine", "warn" if quarantined else "ok",
   139	                    f"{quarantined} quarantined record(s) in data/_quarantine/", required=False))
   140	    ok, why = st.verify_audit_chain()
   141	    out.append(_res("data:audit-chain", "ok" if ok else "fail", why))
   142	    if db.db_path(st).exists():
   143	        eq, diffs = db.verify(st)
   144	        out.append(_res("data:sqlite-counts", "ok" if eq else "warn",
   145	                        "SQLite row counts equal JSONL" if eq else
   146	                        "index is stale (it is disposable; run `engine db rebuild`): " + "; ".join(diffs),
   147	                        required=False))
   148	    else:
   149	        out.append(_res("data:sqlite-counts", "warn", "data/engine.sqlite is absent (disposable): run `engine db rebuild`",
   150	                        required=False))
   151	    return out
   152	
   153	
   154	def check_policy(root: Path) -> list[dict]:
   155	    out = []
   156	    try:
   157	        b = budget.load(root)
   158	        out.append(_res("budget", "ok", f"caps: ${b['caps']['monthly_metered_usd']}/month metered, "
   159	                        f"{b['caps']['higgsfield_weekly_credits']} Higgsfield credits/week, "
   160	                        f"new recurring ${b['caps']['new_recurring_usd']}"))
   161	    except (OSError, KeyError, json.JSONDecodeError) as exc:
   162	        out.append(_res("budget", "fail", f"02-stack/budget.json unreadable: {exc}"))
   163	    audit = runlog.host_audit(Store(root))
   164	    out.append(_res("hosts", "ok" if audit["ok"] else "fail",
   165	                    f"{audit['model_calls']} logged model call(s); hosts {sorted(audit['hosts']) or 'none yet'}; "
   166	                    + ("no denied host, no billed key" if audit["ok"] else f"{len(audit['violations'])} violation(s)"),
   167	                    violations=audit["violations"]))
   168	    _, rep = models.clean_env()
   169	    out.append(_res("child-env", "ok", "model children get a cleaned environment"
   170	                    + ("; the parent shell holds a billed key, which the adapter strips" if rep["parent_had_billed_key"] else ""),
   171	                    required=False, parent_had_billed_key=rep["parent_had_billed_key"]))
   172	    hits = secrets_scan.scan_tree(root)
   173	    out.append(_res("secrets-scan", "warn" if hits else "ok",
   174	                    "no secret or card pattern in tracked text" if not hits else
   175	                    f"{len(hits)} hit(s): " + ", ".join(sorted({f'{f}:{h.kind}' for f, h in hits})[:5]),
   176	                    required=False))
   177	    ia = assets.verify_index(root)
   178	    out.append(_res("assets-index", "ok" if ia["ok"] else "fail",
   179	                    f"{ia['indexed']} indexed, {ia['verified']} re-hashed clean, {ia['missing']} not on this machine",
   180	                    required=True))
   181	    return out
   182	
   183	
   184	def run_all(root: Path, *, skip_golden: bool = False) -> list[dict]:
   185	    results: list[dict] = []
   186	    results += check_versions(root)
   187	    results.append(check_tonemap())
   188	    results += check_data(root)
   189	    results += check_policy(root)
   190	    if skip_golden:
   191	        results.append(_res("hyperframes-golden-diff", "warn", "skipped (--skip-golden)", required=False))
   192	    else:
   193	        results.append(check_golden())
   194	    return results
     1	"""engine doctor: tool versions against the lock, tone-map support, golden render diff, data health."""
     2	from __future__ import annotations
     3	
     4	import json
     5	import sys
     6	from pathlib import Path
     7	
     8	SUMMARY = "check tool versions against 02-stack/versions.lock.json, tone-map support, a golden render diff and data health"
     9	
    10	
    11	def register(parser) -> None:
    12	    parser.add_argument("--json", action="store_true", help="print one JSON document instead of the table")
    13	    parser.add_argument("--out", help="also write the JSON result to this path (for example A/checks/A1.json)")
    14	    parser.add_argument("--skip-golden", action="store_true", help="skip the render and diff (about 10 seconds)")
    15	    parser.set_defaults(func=run)
    16	
    17	
    18	def run(args) -> int:
    19	    from _lib import paths
    20	    from _lib.atomic import atomic_write_json
    21	    from _lib.hashing import sha256_file
    22	    import importlib.util
    23	    spec = importlib.util.spec_from_file_location("doctor_checks", Path(__file__).with_name("checks.py"))
    24	    checks = importlib.util.module_from_spec(spec)
    25	    spec.loader.exec_module(checks)
    26	
    27	    root = paths.engine_root()
    28	    results = checks.run_all(root, skip_golden=args.skip_golden)
    29	    failed = [r for r in results if r["required"] and r["status"] == "fail"]
    30	    lock = root / "02-stack" / "versions.lock.json"
    31	    doc = {
    32	        "ok": not failed,
    33	        "versions_lock_sha256": sha256_file(lock),
    34	        "versions": {r["name"].split(":", 1)[1]: {"installed": r.get("installed"), "pin": r.get("pin"),
    35	                                                   "policy": r.get("policy"), "ok": r["status"] == "ok"}
    36	                     for r in results if r["name"].startswith("version:")},
    37	        "tone_map_supported": next((r["answer"] for r in results if r["name"] == "tone-map"), "no"),
    38	        "golden_diff": next((r for r in results if r["name"] == "hyperframes-golden-diff"), None),
    39	        "checks": results,
    40	        "failed": [r["name"] for r in failed],
    41	    }
    42	    if args.out:
    43	        atomic_write_json(args.out, doc)
    44	    if args.json:
    45	        print(json.dumps(doc, indent=2, sort_keys=True, default=str))
    46	        return 0 if doc["ok"] else 1
    47	    sym = {"ok": "ok  ", "warn": "warn", "fail": "FAIL"}
    48	    print(f"engine doctor  (root {root})")
    49	    print("-" * 78)
    50	    for r in results:
    51	        line = r["detail"]
    52	        if r["name"].startswith("version:"):
    53	            line = f"installed {r['installed']}  pin {r['pin']} ({r['policy']})" + (f"  {r['detail']}" if r["detail"] else "")
    54	        print(f"[{sym[r['status']]}] {r['name']:<26} {line}")
    55	    print("-" * 78)
    56	    print(f"tone-map support: {doc['tone_map_supported']}")
    57	    print(f"result: {'PASS' if doc['ok'] else 'FAIL: ' + ', '.join(doc['failed'])}")
    58	    return 0 if doc["ok"] else 1
"""Subprocess worker for the concurrent-writer test: appends N rows to one table, then exits.

Usage: python _worker.py <engine-root> <table> <worker-name> <count> [shared-key-prefix]
With a shared-key-prefix every worker uses the same idempotency keys, so each key must land once.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from _lib.data import Store  # noqa: E402


def main() -> int:
    root, table, name, count = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4])
    shared = sys.argv[5] if len(sys.argv) > 5 else None
    st = Store(root)
    for i in range(count):
        row = {
            "platform": "youtube", "handle": f"{name}-{i}", "url": f"https://example.test/{name}/{i}",
            "added_by": name, "status": "proposed", "source_url": f"https://example.test/{name}/{i}",
            "rights_note": "test row; no third-party material",
            "data": {"pad": "x" * 3000, "worker": name, "i": i},      # long rows make a torn write likely
        }
        st.append(table, row, idempotency_key=f"{shared}-{i}" if shared else None)
    return 0


if __name__ == "__main__":
    sys.exit(main())
95:        lines = [ln.replace("| A1 | 2 |", "| A1 | 5 |", 1) if ln.startswith("| A1 |") else ln for ln in lines]   # A1 2 -> 5
115:        recs = dict(self.ok, B1=rec(False, 0), A1=rec(True, 48))
462:            "bot": self.msg(bot_id="B1"), "app": self.msg(app_id="A1"), "edited": self.msg(edited={"user": self.devin, "ts": "9"}),
597:        good = 'codex\n```json\n{"rows": [{"id": "A1", "status": "pass", "evidence": ["x"], "reason": "r"}]}\n```\n'
605:        return [mkrow("A1", 5), mkrow("A2", 5), mkrow("HG1", 0, "gate"), mkrow("I4", 2)]
608:        res = {"A1": rec(True, 5), "A2": rec(False, 0, blocker="part x failed"), "HG1": rec(True, 0)}
609:        data = {"rows": {"A1": {"status": "fail", "reason": "no"}, "A2": {"status": "fail", "reason": "no"}, "HG1": {"status": "pass", "reason": "ok"}}}
611:        self.assertEqual(c["violations"], ["A1: code passed, Astra said fail"])
615:        res = {"A1": rec(True, 5), "A2": rec(True, 5), "HG1": rec(True, 0)}
616:        data = {"rows": {"A1": {"status": "pass", "reason": "r"}, "A2": {"status": "pass", "reason": "r"}, "HG1": {"status": "pass", "reason": "r"}}}
621:        res = {"A1": rec(False, 0, blocker=None), "A2": rec(True, 5)}
622:        data = {"rows": {"A1": {"status": "pass", "reason": "r"}, "A2": {"status": "pass", "reason": "r"}}}
624:        self.assertEqual(c["unexplained"], ["A1"])
627:        res = {"A1": rec(False, 0, status="waiting", waiting_on_person=True, waiting_for="Meagan")}
628:        data = {"rows": {"A1": {"status": "pass", "reason": "the file exists"}}}
634:        res = {"A1": rec(False, 0, would_pass_without_code_gate=True, code_gate={"ok": False, "reason": "no Sol review record for A1"}, blocker="CODE gate: x")}
635:        data = {"rows": {"A1": {"status": "pass", "reason": "r"}}}
647:        for rel in ("08-audit/acceptance-01/score.json", "08-audit/acceptance-01/scorecard.md", "08-audit/acceptance-01/checks/A1.json",
989:                          "pass": False, "failed_rows": ["A1"], "waiting_on_person": [], "gates": {}}}
1003:        self.put("08-audit/acceptance-01/checks/A1.json", '{"stale": true}')
1016:        self.assertFalse((self.root / "08-audit/acceptance-01/checks/A1.json").read_text(encoding="utf-8").count("stale"))
"""Host policy and the cleaned child environment (HG4). Shared by the model adapter, the version
probes and doctor, so every subprocess the engine starts gets the same sanitised environment.

No import of the rest of the package: this module sits below `models`, `versions` and `doctor`.
"""
from __future__ import annotations

import os
import re
import tempfile
from urllib.parse import urlparse

HOST_DENY: frozenset[str] = frozenset({"api.anthropic.com", "api.openai.com"})
HOST_ALLOW: frozenset[str] = frozenset({
    # subscription CLIs (their own OAuth transport is the subscription lane)
    "claude-cli-oauth", "codex-cli-oauth", "agy-cli", "grok-subscription", "jev-mcp",
    # loopback proxies: Claude 11455, Codex 11456, Gemini 11458; Ollama 11434
    "127.0.0.1:11455", "127.0.0.1:11456", "127.0.0.1:11458", "127.0.0.1:11434",
    "localhost:11455", "localhost:11456", "localhost:11458", "localhost:11434",
    # approved metered lane (billing-lanes.md): DeepSeek
    "api.deepseek.com",
})

_SECRET_NAME = re.compile(r"(API[_-]?KEY|AUTH[_-]?TOKEN|ACCESS[_-]?TOKEN|SECRET|PASSWORD|PASSWD|PRIVATE[_-]?KEY"
                          r"|(?:^|[_-])(?:TOKEN|KEY)(?:[_-]|$)|REFRESH|BEARER|CREDENTIAL)", re.I)
_BILLED_PREFIXES = ("ANTHROPIC_", "OPENAI_")
_BASE_URL_NAME = re.compile(r"(BASE[_-]?URL|API[_-]?URL|ENDPOINT|API[_-]?HOST)$", re.I)
_PROXY_NAME = re.compile(r"^(?:ALL|HTTPS?|FTP|SOCKS\d?|GRPC)_PROXY$", re.I)
_BILLED_KEY_NAMES = ("ANTHROPIC_API_KEY", "ANTHROPIC_AUTH_TOKEN", "OPENAI_API_KEY", "OPENAI_ORG_ID",
                     "OPENAI_ADMIN_KEY")


def mail_binaries() -> tuple[str, ...]:
    """Names of the system mail senders, read from gate/forbidden.json (the scan's own data file, the one place the engine
    names them). Raises when the file is unreadable: a child must never run with the mail commands unguarded."""
    import json
    from pathlib import Path
    names = json.loads((Path(__file__).resolve().parent.parent / "gate" / "forbidden.json").read_text(encoding="utf-8")).get("mail_binaries")
    if not (isinstance(names, list) and names and all(isinstance(n, str) and re.fullmatch(r"[A-Za-z0-9_.-]+", n) for n in names)):
        raise RuntimeError("gate/forbidden.json has no mail_binaries list")
    return tuple(names)


_NOMAIL_BODY = "#!/bin/sh\necho 'engine: no mail sender exists here (rubric B1); nothing was sent' >&2\nexit 77\n"


def nomail_dir() -> str | None:
    """A directory of shims that refuse to send. Put first on a child's PATH, the system mail commands (mail_binaries)
    resolve to a refusal instead of the real sender (macOS ships one in /usr/sbin). None when it cannot be made."""
    d = os.path.join(tempfile.gettempdir(), f"zs-engine-nomail-{os.getuid()}")
    try:
        os.makedirs(d, mode=0o755, exist_ok=True)
        st = os.stat(d)
        if st.st_uid != os.getuid() or st.st_mode & 0o022:        # never trust a directory another user can write
            return None
        for name in mail_binaries():
            f = os.path.join(d, name)
            try:
                with open(f, encoding="utf-8") as fh:
                    ok = fh.read() == _NOMAIL_BODY and os.access(f, os.X_OK)
            except OSError:
                ok = False
            if not ok:
                tmp = f"{f}.{os.getpid()}.tmp"
                with open(tmp, "w", encoding="utf-8") as fh:
                    fh.write(_NOMAIL_BODY)
                os.chmod(tmp, 0o755)
                os.replace(tmp, f)
        return d
    except OSError:
        return None


def _mail_safe_path(path: str) -> str:
    """PATH with the refusing shims first. When the shims cannot be made, every directory that holds a mail command
    is dropped instead (fail closed)."""
    d = nomail_dir()
    if d is not None:
        return d + os.pathsep + os.pathsep.join(x for x in path.split(os.pathsep) if x and x != d)
    return os.pathsep.join(x for x in path.split(os.pathsep)
                           if x and not any(os.path.exists(os.path.join(x, b)) for b in mail_binaries()))


def is_secret_name(name: str) -> bool:
    return bool(_SECRET_NAME.search(name.upper()))


QUIET_ENV = {"NO_COLOR": "1", "CI": "1", "DO_NOT_TRACK": "1", "HYPERFRAMES_NO_TELEMETRY": "1"}


def normalise_host(h: str) -> str:
    h = h.strip().lower()
    if "://" in h:
        u = urlparse(h)
        h = u.netloc or u.path
    return h.split("/")[0]


def host_problem(h: str) -> str | None:
    """None when the host is allowed, else the reason it is not."""
#!/bin/sh
# ZS marketing engine: the one CLI (SPEC 3.1). Python 3.12 through uv, standard library only.
# Pipelines add subcommands with 03-pipelines/<name>/cli.py; bin/engine.py discovers them.
set -eu
here=$(cd "$(dirname "$0")" && pwd -P)
exec uv run --no-project --python 3.12 --quiet python -X utf8 "$here/engine.py" "$@"

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "sed -n '118,250p' 03-pipelines/_lib/envsafe.py; cat 02-stack/STACK.md; cat 04-agents/ROUTING.md; sed -n '1,100p' 08-audit/checks/reviews/transcripts/confirm-A.md; tail -n 80 08-audit/checks/reviews/transcripts/confirm-A.md; cat .gitignore; cat 03-pipelines/_lib/assets.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
    allow-listed (an inherited proxy could carry the traffic anywhere). `report["endpoint_hosts"]` lists
    the base-URL hosts that survived, so the run row records the resolved endpoint."""
    parent = dict(os.environ if parent is None else parent)
    child: dict[str, str] = {}
    stripped = 0
    endpoints: list[str] = []
    parent_billed = any(parent.get(n) for n in _BILLED_KEY_NAMES)
    for name, val in parent.items():
        up = name.upper()
        if up in keep and up not in _BILLED_KEY_NAMES:
            child[name] = val
            continue
        if _SECRET_NAME.search(up) or up.startswith(_BILLED_PREFIXES) and not _BASE_URL_NAME.search(up):
            stripped += 1
            continue
        if (_BASE_URL_NAME.search(up) or _PROXY_NAME.match(up)) and val:
            if host_problem(val) is not None:
                stripped += 1
                continue
            if _BASE_URL_NAME.search(up):
                endpoints.append(normalise_host(val))
        child[name] = val
    child.setdefault("NO_COLOR", "1")
    for k, v in (extra or {}).items():
        child[k] = v
    if child.get("PATH"):
        child["PATH"] = _mail_safe_path(child["PATH"])
    billed_present = any(child.get(n) for n in _BILLED_KEY_NAMES)
    report = {"billed_keys_present": billed_present, "parent_had_billed_key": parent_billed,
              "stripped_count": stripped, "kept_vendor_keys": sorted(k for k in keep if k in child),
              "endpoint_hosts": sorted(set(endpoints))}
    return child, report


def tool_env(parent: dict | None = None) -> dict:
    """Environment for a non-model tool subprocess (version probes, ffmpeg, hyperframes render):
    the same sanitiser, no vendor keys kept, quiet flags added."""
    env, _ = clean_env(parent, extra=QUIET_ENV)
    return env
# Stack: every tool and model, with its fallback

Pins live in `versions.lock.json` (checked by `bin/engine doctor`). Spend caps live in `budget.json`.
Model routing per step is in `04-agents/ROUTING.md` (package P10). A person changes a pin or a cap.
Agents do not.

Rule for every row: the first lane is a subscription or a local tool. A metered lane is a fallback
and needs `budget.json` to list it. `api.anthropic.com` and `api.openai.com` are never used; the
adapter `03-pipelines/_lib/models.py` refuses both hosts and strips billed keys from the child
environment.

## Runtime

| Piece | Choice | Pin | Fallback |
|---|---|---|---|
| Language | Python via `uv` | 3.12 (prefix) | none; `bin/engine` stops with a clear message |
| Shell and scripts | zsh, `bin/engine` sh wrapper | n/a | `uv run bin/engine.py` directly |
| Node (HyperFrames) | node | 24.22.1 (min) | `npx` fetches `hyperframes@0.9.70` on demand |
| Data | JSONL files in `data/`, one writer lock | schema_version 1 | SQLite index is disposable: `engine db rebuild` |
| Index | SQLite `data/engine.sqlite` (git-ignored) | stdlib | delete and rebuild |
| Schedules | launchd `com.zs.zab.engine.*` (plists in `02-stack/launchd/`, package P12) | n/a | run the subcommand by hand |
| Queue | Plane project ZAB via `zs-plane` | n/a | files under `data/` stay the record |
| Human channel | `zs-slack inbox` | n/a | Plane comment |
| Secrets | ZS Vault, `zsvault run --env NAME=<id> -- <cmd>` | n/a | none; stop and report |

## Video and audio

| Piece | Choice | Pin | Fallback |
|---|---|---|---|
| Captions and motion graphics | HyperFrames | 0.9.70 (exact) | none. ffmpeg here has no `ass`, `subtitles` or `drawtext` filter |
| Encode, mux, loudness, QC | ffmpeg | 9.0.2 (exact; `libx264`, `h264_videotoolbox`) | none |
| Decode check before publish | ffprobe | 9.0.2 (exact) | none |
| Transcripts | `whisper-cli` with `large-v3-turbo` (size and sha pinned) | 1.9.5_2 (exact) | `base.en` model for a draft only; never for a shipped caption |
| HDR to SDR | ffmpeg `zscale+tonemap` or `libplacebo` | probed by doctor | this ffmpeg has neither: `engine doctor` reports `tone-map: no`. HDR phone clips are converted on the phone (Most Compatible) or by a person before ingest |
| Free voice (not shipped) | Kokoro-82M | not installed | none; no generated voice ships (rule 3) |
| Generated b-roll and stills | Higgsfield CLI, `generate cost` before every job | 1.2.2 (exact) | Kie.ai then FAL, only from the OK list and only with a person's yes. Never product UI |
| Generated audio | Higgsfield `seed_audio` | n/a | `assets/audio/LICENCES.md`: nothing ships until a person reads the licence; use no audio |

## Models (all by subscription CLI or loopback proxy)

| Model | Lane | Pin | Fallback |
|---|---|---|---|
| Claude Fable 5.2 | `claude -p --model claude-fable-5-2`, Max OAuth | claude 2.1.328 (min) | Opus 5.5. Fable 5.1 is banned |
| Claude Opus 5.5 | `claude -p`, proxy :11455 | same | Sonnet 5.5 |
| Claude Sonnet 5.5 | `claude -p` | same | Haiku 5.5 for trivial work only |
| Claude Haiku 5.5 | `claude -p` | same | none |
| GPT-6.1 Sol | `codex exec ... < /dev/null`, priority tier | codex 0.170.0 (min) | Claude fresh-context Opus as the second family |
| GPT-6.2 Astra | `codex exec`, on request only | same | Sol |
| Gemini 4 Carbon | `agy -p --model gemini-4-carbon-high`; scheduled jobs via :11458 (text only) | agy 1.5.12 (min) | Sol or a Claude subagent |
| Gemini 3.8 Flash | `agy`, search and discovery | same | `WebSearch` |
| Grok | `grok-subscription -p` | n/a | Sol |
| DeepSeek V4.1 Flash | `codex-deepseek exec`, metered, cap in `budget.json` | n/a | Sonnet 5.5. Never `deepseek-v4-pro`; after two failures, diagnose, then Sol |
| Kimi K3 | inactive (balance suspended) | n/a | DeepSeek Flash |
| TypeSafe Jev | `jev_evaluate` MCP tool | n/a | Sonnet 5.5 yes/no prompt, logged as a fallback |
| Embeddings | `embeddinggemma` on Ollama :11434 | n/a | keyword retrieval |

Banned ids (refused by the adapter and by the manifest writer): `fable-5-1`, `deepseek-v4-pro`,
`gpt-6-terra`. Step-down on failure: Fable 5.2, Opus 5.5, Sonnet 5.5; retry once.

## Design and browser

| Piece | Choice | Fallback |
|---|---|---|
| References | zs-design MCP | HTML study pages under `05-brand/references/` |
| Our own design | Paper MCP (needs Paper.app open; not in the canvas product) | zs-design plus HTML |
| Anonymous capture and QA | `agent-browser` | `ego-browser` where a login is needed |
| Logged-in pages | `ego-browser` (EGO Lite) | a person does it |

The machine never signs in to a social account to post. A person posts from the native app and
sends back the URL.

## Not in the stack

Zernio, Buffer paid, Tella, Descript, Remotion, ElevenLabs direct, Postiz Cloud, ScrapeCreators,
Apify, X API, warm-up tools, paid ads, AI avatars, scraping of TikTok or private Instagram. Any of
them needs a person's yes to that exact spend (SPEC section 10).
# Model routing

Generated from `04-agents/routing.json` (routing-v1.0.0, 2026-11-19). Do not edit by hand: change the JSON and run `engine judge routing --write`. `engine judge routing` fails when this copy is stale.

## Billing rules

- Subscription lanes only, plus the one approved metered lane. Never a billed Anthropic or OpenAI host.
- Banned hosts: `api.anthropic.com`, `api.openai.com`.
- Banned model ids: `fable-5-1`, `deepseek-v4-pro`, `gpt-6-terra`.
- Metered, approved: `api.deepseek.com`: DeepSeek V4.1 Flash only, cap in 02-stack/budget.json, spend row first.

## Step-down

fable-5.2 -> opus-5.5 -> sonnet-5.5. haiku-5.5 takes status, labels, log triage and formatting; it is never a step-down for judgement.
Rule: retry once on the same model, then step down one tier; log the step-down in the run row.

## Models

| Key | Model | Id | Effort | Backend | Status | Fallback |
|---|---|---|---|---|---|---|
| fable-5.2 | Claude Fable 5.2 | `claude-fable-5-2` | high | claude | active | opus-5.5 |
| astra-6.2 | GPT-6.2 Astra | `gpt-6.2-astra` | xhigh | codex | on_request | sol-6.1 |
| opus-5.5 | Claude Opus 5.5 | `claude-opus-5-5` | medium | claude | active | sonnet-5.5 |
| sonnet-5.5 | Claude Sonnet 5.5 | `claude-sonnet-5-5` | default | claude | active | haiku-5.5 |
| haiku-5.5 | Claude Haiku 5.5 | `claude-haiku-5-5` | default | claude | active | none |
| sol-6.1 | GPT-6.1 Sol | `gpt-6.1-sol` | xhigh | codex | active | opus-5.5 |
| carbon-4 | Gemini 4 Carbon | `gemini-4-carbon-high` | high | agy | active | sol-6.1, sonnet-5.5 |
| flash-3.8 | Gemini 3.8 Flash | `gemini-3.8-flash` | default | agy | active | websearch |
| grok | Grok | `grok-4.7` | default | grok | active | sol-6.1 |
| grok-bot | Grok Bot | `grok.com bot` | n/a | external | active | none |
| deepseek-flash | DeepSeek V4.1 Flash | `deepseek-flash` | high | deepseek | active | sonnet-5.5 |
| kimi-k3 | Kimi K3 | `kimi-k3` | default | external | inactive | deepseek-flash |
| jev | TypeSafe Jev | `jev-latest` | n/a | jev-mcp | active | sonnet-5.5 |
| whisper-local | whisper-cli (local) | `large-v3-turbo` | n/a | local | active | none |
| embeddinggemma | embeddinggemma (Ollama, local) | `embeddinggemma` | n/a | local | active | keyword-retrieval |
| higgsfield | Higgsfield | `seedance-2.0, kling-3.0-turbo, gpt_image_2_6, nano_banana_2_1, seed_audio` | n/a | external | active | none |
| code | Deterministic code | `n/a` | n/a | local | active | none |

### Claude Fable 5.2 (`fable-5.2`)

- Host: `claude-cli-oauth`. Billing: Max OAuth subscription.
- Jobs: Planning (this spec's origin); Launch-film treatment; Goal check every second Monday: score the machine against the rubric and BRIEF.md section 8 and name one change; Rescue after Opus fails twice.
- Limits: One run per two weeks plus the gates. Burns quota.

### GPT-6.2 Astra (`astra-6.2`)

- Host: `codex-cli-oauth`. Billing: ChatGPT/Codex OAuth subscription.
- Jobs: Co-planner; Independent audit of evidence files at the gates and at acceptance-01 (criterion I4); Launch-narrative review.
- Limits: On request only. `< /dev/null` always.

### Claude Opus 5.5 (`opus-5.5`)

- Host: `claude-cli-oauth`. Billing: Max OAuth subscription.
- Jobs: Creative director and editor-in-chief: final script pass, take selection, EDL decisions, b-roll placement; All motion and still design, review page and dashboard design; Merge of critiques, weekly synthesis; Fresh-context Opus is a blind judge.
- Limits: Design work always runs on Opus.

### Claude Sonnet 5.5 (`sonnet-5.5`)

- Host: `claude-cli-oauth`. Billing: Max OAuth subscription.
- Jobs: Story miner; Script first drafts; Transcript-to-script alignment; Cut sheets; Intel extraction; AEO and email drafts; Digest assembly; QC orchestration; Engine code builders; Claude-side reviewers.
- Limits: Default for subagents.

### Claude Haiku 5.5 (`haiku-5.5`)

- Host: `claude-cli-oauth`. Billing: Max OAuth subscription.
- Jobs: Status lines; Labels; Log triage; CSV parsing; Caption formatting; Slack summaries; Link checks.
- Limits: No judgement.

### GPT-6.1 Sol (`sol-6.1`)

- Host: `codex-cli-oauth`. Billing: ChatGPT/Codex OAuth subscription.
- Jobs: Cross-family review of every engine change (gate CODE); Claim checker: find the promise, find the unsourced fact; Blind judge (family openai); Mentor critique A.
- Limits: `< /dev/null` always.
- Fallback note: a fresh-context Claude Opus is the second family when Sol is down.

### Gemini 4 Carbon (`carbon-4`)

- Host: `agy-cli`. Billing: Google Ultra subscription via agy.
- Jobs: Blind judge 2 (family google): text, and frames through agy where the probe proves it; Mentor critique B; Whole-corpus reads of outlier transcripts; Creative reviewer.
- Limits: Text-only through the :11458 proxy (scheduled jobs). Frames and video only through agy, and only where `engine judge probe` shows them accepted.

### Gemini 3.8 Flash (`flash-3.8`)

- Host: `agy-cli`. Billing: Google Ultra subscription via agy.
- Jobs: Discovery: trend search, source finding, rising keywords, AEO result reads.
- Limits: Search lane only.

### Grok (`grok`)

- Host: `grok-subscription`. Billing: SuperGrok subscription.
- Jobs: Live X and culture signals; Would this stop a scroll hook check; Counterexample reader; Blind judge 3 (family xai); Fourth reviewer in an escalation audit.
- Limits: Headless runs need `--prompt-file` and an explicit `--allow Read`; reads images only through its Read tool.

### Grok Bot (`grok-bot`)

- Host: `grok-subscription`. Billing: SuperGrok subscription.
- Jobs: Phone capture hub: save this creator or link posts to #agent-inbox.
- Limits: Never merges, sends or spends.

### DeepSeek V4.1 Flash (`deepseek-flash`)

- Host: `api.deepseek.com`. Billing: metered, approved lane; spend row before each call.
- Jobs: 50 hook variants per idea; Caption and alt-text variants; Keyword expansion; JSONL transforms; Parallel mechanical code edits with tests behind them.
- Limits: Metered. Never deepseek-v4-pro. Never architecture. Fails twice, then diagnose, then Sol.

### Kimi K3 (`kimi-k3`)

- Host: `n/a`. Billing: balance suspended.
- Jobs: Reserved bulk long-context summaries.
- Limits: Inactive.

### TypeSafe Jev (`jev`)

- Host: `jev-mcp`. Billing: TypeSafe account, one request per evaluation.
- Jobs: Every yes/no or ranking: idea gates, hype and promise checks, rules 1-9, hook pairs, inbox routing; Frame checks: caption in safe zone, secrets on screen, person in an AI clip, cover title legible; Approval-evidence check; Typed checks next to the panel (promise no, hype no, both viewers follow yes).
- Limits: Never generation, maths or dates. Gate on yes/no. Rank by pairs. Not a scoring family: it never counts toward the three families.
- Fallback note: a Sonnet yes/no prompt, logged as a fallback.

### whisper-cli (local) (`whisper-local`)

- Host: `local`. Billing: none.
- Jobs: Transcripts.
- Limits: base.en for a draft only; never for a shipped caption.

### embeddinggemma (Ollama, local) (`embeddinggemma`)

- Host: `127.0.0.1:11434`. Billing: none.
- Jobs: Topic retrieval, not style.
- Limits: Retrieval only.

### Higgsfield (`higgsfield`)

- Host: `higgsfield`. Billing: subscription credits; weekly cap, then Devin.
- Jobs: Seedance 2.0 draft b-roll; Kling 3.0 Turbo drafts; gpt_image_2_6 textures; nano_banana_2_1 reference edits; seed_audio effects only after a person reads the licence.
- Limits: Log job IDs in the manifest. Run `higgsfield generate cost` first.

### Deterministic code (`code`)

- Host: `local`. Billing: none.
- Jobs: Gatekeeper, QC checks, linters, hashing, the pass rule.
- Limits: No judgement outside the written rules.

## Roles

| Role | Models | Output | Check |
|---|---|---|---|
| inbox-router | jev, haiku-5.5 | Typed rows from Slack drops | Jev class with confidence; low confidence goes to a person |
| intel-scout | sonnet-5.5, flash-3.8, grok | outliers, hooks, signals, trends, keywords | Outlier rule, trend rule, link check |
| story-miner | sonnet-5.5 | events rows with evidence links | Every event has a link or a human note |
| planner | opus-5.5 | Week plan and calendar rows | Team accepts on Monday |
| idea-judge | jev, deepseek-flash | Gate results and pair ranks | Rerun agreement 85% or more |
| scriptwriter | sonnet-5.5, opus-5.5 | Script in cut-sheet format | engine script lint |
| mentor | sol-6.1, carbon-4, opus-5.5 | critique.json | One accepted change or a stated reason |
| editor | opus-5.5, code | takes.json, edl.json, composition | engine qc |
| motion-designer | opus-5.5 | Blocks | hyperframes check, five-frame check, Jev frame checks |
| still-designer | opus-5.5 | Slides, covers | hyperframes check, five-frame check, Jev frame checks |
| product-filmmaker | opus-5.5 | Film, fidelity.md | Fidelity pairs, claims ledger |
| aeo-writer | sonnet-5.5, deepseek-flash | Page, JSON-LD | engine aeo lint, Sol claim check |
| email-writer | sonnet-5.5, deepseek-flash | Drafts | engine email lint, Sol claim check |
| qc-inspector | code, jev | qc.json | All checks pass |
| judge-panel | sol-6.1, carbon-4, grok, opus-5.5, jev | judge.json | SPEC section 6.3 |
| gatekeeper | code | Allow or refuse | Negative tests |
| analyst | sonnet-5.5, haiku-5.5, opus-5.5 | Snapshots, dashboard, review | Figures match SQL |
| auditor | astra-6.2, fable-5.2 | Independent scorecard | Within 2 points of the code score |

## Judge panel

| Judge | Model | Family |
|---|---|---|
| sol | sol-6.1 | openai |
| opus | opus-5.5 | anthropic |
| carbon | carbon-4 | google |
| grok | grok | xai |

Typed lane: `jev` (never counts as a family). At least 3 families must pass. Modality: 04-agents/judges/modality.json (written by `engine judge probe`; a judge is used for a modality only where it shows accepted). Calibration: 04-agents/judges/<type>/calibration.json (a judge is active for a type only if it ranks all 3 anchors above all 3 slop controls).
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
session id: 01a1f5ad-5d87-7ff0-8799-51c99114c7d3
--------
user
You are the independent code reviewer (gate CODE) for the acceptance verifier of the ZS Marketing Engine. Your cwd is the engine root. Read-only: do not edit anything and write nothing outside /tmp.
Files under review:
- 08-audit/checks/A1.py
- 08-audit/checks/A2.py
- 08-audit/checks/A3.py
- 08-audit/checks/A4.py
Context: 01-plan/RUBRIC.md is the rubric; a check file `08-audit/checks/<ID>.py` defines run(ctx) and returns ctx.all_of(parts); the framework is 03-pipelines/verify/ (runner.py, ctx.py, checklib.py, codegate.py, daylib.py, capmeasure.py). Scoring is all or nothing per row. A check must recompute from bytes and must not trust a pipeline's own report. It must never send, post or spend. Rows that need a person (HUMAN) must return waiting, never pass. This is a CONFIRMATION review of the final bytes after one fix round (the first review is in 08-audit/checks/reviews/transcripts/round1-*.md).
08-audit/findings.jsonl lists limitations that are already known and tracked (status open or tracked, with the file named in `file`). Do not report a defect that is already listed there for the same file and cause; report only new defects and any listed item that is wrongly marked fixed.
Review each file for: (1) false pass: a vacuous truth (an empty list passes, a regex that matches too much, a path that exists but is not verified, a swallowed exception, a cached or stale value, an or that hides a failure); (2) false fail or crash on true input; (3) whether it proves what the rubric row asks and whether the planted tests are real; (4) any command that could write outside a temp dir, spend money, call api.anthropic.com or api.openai.com, or post to a real person. Verify every finding against the code before you report it; do not report style.
Output: findings, one per line, in the form `- BLOCK|WARN|NIT [relative/path:line]: defect, and what input makes the check give the wrong answer. Fix: one sentence.` BLOCK = a wrong pass, or a crash or wrong fail that misleads the score. WARN = a weaker check than the rubric asks. Then, for every file listed, run `shasum -a 256 <file>` and print one line `TOKEN <relative/path>@<first 16 hex of the sha256>`. If you have no BLOCK and no WARN, the message must contain no finding lines (write `No findings.`), and the last line must be `VERDICT: CLEAN`; otherwise the last line is `VERDICT: FINDINGS`.
codex
I’ll check the four files against the rubric and framework, verify any new findings, then hash the reviewed bytes.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "pwd; git config --get remote.origin.url; rg -n 'zs-agent-business|marketing-engine|ZAB-68' /Users/zero-suminc./.codex/memories/MEMORY.md; cat /Users/zero-suminc./.codex/plugins/cache/openai-curated-remote/superpowers/7.0.1/skills/using-superpowers/SKILL.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
git@github.com:ZeroSum-Solutions/zs-agent-business.git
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


def _mentions(row: dict, rels: list[str]) -> bool:
    if row.get("file") in rels:
        return True
    text = f"{row.get('file') or ''} {row.get('title') or ''}"
    return any(re.search(r"(?<![\w./-])" + re.escape(n) + r"(?![\w-])", text) for n in _names(rels))


def _closed(root: Path, ids: list[str], rels: list[str] | None = None) -> tuple[bool, str]:
    """Every listed finding is closed (and, with `rels`, names one of those files), and no BLOCK finding that names one
    of those files is still open (a fix round cannot leave a BLOCK against the file behind and list only the rest)."""
    rows = {}
    p = Path(root) / "08-audit" / "findings.jsonl"
    try:
        for ln in p.read_text(encoding="utf-8").splitlines():
            if ln.strip():
                r = json.loads(ln)
                if isinstance(r, dict):
                    rows[r.get("id")] = r      # later rows supersede earlier ones
    except (OSError, ValueError):
        return False, "findings.jsonl cannot be read"
    for i in ids:
        r = rows.get(i)
        if r is None:
            return False, f"finding {i} is not in findings.jsonl"
        if r.get("status") not in CLOSED:
            return False, f"finding {i} is {r.get('status')}"
        if rels is not None and not _mentions(r, rels):
            return False, f"finding {i} does not name {rels[0] if len(rels) == 1 else 'a verifier core file'}"
    if rels is not None:
        still = [i for i, r in rows.items() if r.get("kind") != "review" and r.get("severity") == "BLOCK"
786311111d9efd8fa40c673c46cb026663d1410374d72eeef8b4e82dc111cbe2  08-audit/checks/A1.py
05920ba09a9419328a1872f3ded179efc13ef03e4e51f667a7c48446c4de3487  08-audit/checks/A2.py
07ae130b8c8e7ccb84a4ec59e2dc505d8e0a00f4ec41b75ecd76248b43cc0875  08-audit/checks/A3.py
1266fb188c1e6c75a4d222105337d181fef0cf6d3b6528d563add60fce630ca9  08-audit/checks/A4.py

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'import os; print(\"npm cache explicitly isolated:\", any(n.lower()==\"npm_config_cache\" and str(v).startswith((\"/tmp/\",\"/private/tmp/\")) for n,v in os.environ.items()))'; shasum -a 256 08-audit/checks/A1.py; shasum -a 256 08-audit/checks/A2.py; shasum -a 256 08-audit/checks/A3.py; shasum -a 256 08-audit/checks/A4.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
npm cache explicitly isolated: False
786311111d9efd8fa40c673c46cb026663d1410374d72eeef8b4e82dc111cbe2  08-audit/checks/A1.py
05920ba09a9419328a1872f3ded179efc13ef03e4e51f667a7c48446c4de3487  08-audit/checks/A2.py
07ae130b8c8e7ccb84a4ec59e2dc505d8e0a00f4ec41b75ecd76248b43cc0875  08-audit/checks/A3.py
1266fb188c1e6c75a4d222105337d181fef0cf6d3b6528d563add60fce630ca9  08-audit/checks/A4.py

codex
- WARN [08-audit/checks/A1.py:18]: With a cold cache, `npx --yes` installs packages under `~/.npm`, writing outside the temporary directory. Fix: isolate npm’s cache in a temporary directory for every invocation, including doctor.
- BLOCK [08-audit/checks/A3.py:23]: P13-A3-1 remains incomplete: deleting `product/manifest.json` while `product/v2/` remains hides the parent run despite its loose outputs; a refreshed review index permits a wrong pass. Fix: classify a directory as a container only when it contains exclusively version directories.
- BLOCK [08-audit/checks/A3.py:34]: Metadata validation accepts `models=[null]`, `higgsfield=[{}]`, `tools={"ffmpeg":null}` and null prompt versions; recomputing `content_digest` also makes the pipeline verifier accept these missing records. Fix: validate required fields and values inside every metadata entry.
- BLOCK [08-audit/checks/A3.py:164]: A valid manifest listing one output twice produces two correct hash-mismatch reports after the planted edit, falsely failing because exactly one problem is required. Fix: accept nonempty reports consisting entirely of hash mismatches for the edited file.
- BLOCK [08-audit/checks/A4.py:76]: Replacing a required directory such as `06-templates/video/product-v1/` with a regular file passes the folder-map check. Fix: preserve and verify each required path’s file or directory type.
- BLOCK [08-audit/checks/A4.py:102]: P13-A4-2 remains incomplete: an unindexed `assets/generated/new.png` is skipped because generated assets are scanned only for audio/video extensions, allowing a wrong pass. Fix: enumerate every asset category, including generated images, when checking index completeness.
- BLOCK [08-audit/checks/A4.py:121]: Swapping two assets’ SHA-256 values in README passes because IDs and hashes are searched independently, accepting incorrect mappings. Fix: verify each asset ID together with its corresponding hash.

TOKEN 08-audit/checks/A1.py@786311111d9efd8f
TOKEN 08-audit/checks/A2.py@05920ba09a941932
TOKEN 08-audit/checks/A3.py@07ae130b8c8e7ccb
TOKEN 08-audit/checks/A4.py@1266fb188c1e6c75
VERDICT: FINDINGS
hook: Stop
hook: Stop Completed
tokens used
138,788
- WARN [08-audit/checks/A1.py:18]: With a cold cache, `npx --yes` installs packages under `~/.npm`, writing outside the temporary directory. Fix: isolate npm’s cache in a temporary directory for every invocation, including doctor.
- BLOCK [08-audit/checks/A3.py:23]: P13-A3-1 remains incomplete: deleting `product/manifest.json` while `product/v2/` remains hides the parent run despite its loose outputs; a refreshed review index permits a wrong pass. Fix: classify a directory as a container only when it contains exclusively version directories.
- BLOCK [08-audit/checks/A3.py:34]: Metadata validation accepts `models=[null]`, `higgsfield=[{}]`, `tools={"ffmpeg":null}` and null prompt versions; recomputing `content_digest` also makes the pipeline verifier accept these missing records. Fix: validate required fields and values inside every metadata entry.
- BLOCK [08-audit/checks/A3.py:164]: A valid manifest listing one output twice produces two correct hash-mismatch reports after the planted edit, falsely failing because exactly one problem is required. Fix: accept nonempty reports consisting entirely of hash mismatches for the edited file.
- BLOCK [08-audit/checks/A4.py:76]: Replacing a required directory such as `06-templates/video/product-v1/` with a regular file passes the folder-map check. Fix: preserve and verify each required path’s file or directory type.
- BLOCK [08-audit/checks/A4.py:102]: P13-A4-2 remains incomplete: an unindexed `assets/generated/new.png` is skipped because generated assets are scanned only for audio/video extensions, allowing a wrong pass. Fix: enumerate every asset category, including generated images, when checking index completeness.
- BLOCK [08-audit/checks/A4.py:121]: Swapping two assets’ SHA-256 values in README passes because IDs and hashes are searched independently, accepting incorrect mappings. Fix: verify each asset ID together with its corresponding hash.

TOKEN 08-audit/checks/A1.py@786311111d9efd8f
TOKEN 08-audit/checks/A2.py@05920ba09a941932
TOKEN 08-audit/checks/A3.py@07ae130b8c8e7ccb
TOKEN 08-audit/checks/A4.py@1266fb188c1e6c75
VERDICT: FINDINGS
# Large media lives on shared storage (ZAB-97). assets/ is a symlink to it.
/assets
assets/raw/
assets/generated/
assets/renders/
assets/audio/
*.mp4
*.mov
!07-outputs/**/proxy-*.mp4
!07-outputs/**/*-proxy*.mp4
# The shipped full-size final stays on shared storage: the pack commits only the proxy and the masked excerpts (P06 W18)
07-outputs/**/final-9x16.mp4
!03-pipelines/doctor/golden/golden.mp4
# Disposable index and runtime state (SPEC 3.5, 9)
data/engine.sqlite
data/engine.sqlite-*
data/.writer.lock
# Private calibration anchors: URLs, notes and captured frames, internal study only (SPEC 6.3)
04-agents/judges/*/anchors-private/
05-brand/references/private/
# Tool caches
.hyperframes/
__pycache__/
*.pyc
.venv/
.DS_Store
# Full-size renders stay local (ZAB-97: large media out of git); proxies are committed for review.
"""Asset index (A4): every asset by id and SHA-256, with source, licence and Higgsfield job ids.

Two views of the same records
  data/assets.jsonl    the durable table (tracked in git; the table of SPEC 3.5).
  assets/INDEX.json    the browsable index. `assets/` is a link to shared storage that git ignores, so
                       this file is derived: `rebuild_index()` regenerates it from the table and
                       merges rather than replaces, so another checkout's entries survive.

An asset id is content-addressed: the same bytes registered twice give one record. A record whose
licence or source is empty is refused (every shipped asset has a rights line).
"""
from __future__ import annotations

import json
import os
from pathlib import Path

from . import SCHEMA_VERSION, paths
from .atomic import atomic_write_json
from .data import Store, default_store, utc_now
from .hashing import sha256_file


def index_path(root: Path | None = None) -> Path:
    return (root or paths.engine_root()) / "assets" / "INDEX.json"


def _rel(root: Path, p: Path) -> str:
    return Path(os.path.relpath(p.resolve(), root.resolve())).as_posix()


def _entry(row: dict) -> dict:
    return {
        "id": row["id"], "path": row["path"], "sha256": row["sha256"], "bytes": row.get("bytes"),
        "kind": row.get("kind"), "source": row["source_url"], "licence": row["licence"],
        "scope": row.get("scope"), "rights_note": row["rights_note"], "job_ids": row.get("job_ids") or [],
        "ai_generated": bool(row.get("ai_generated")), "run_id": row.get("run_id"),
        "registered_at": row["created_at"],
    }


def register(path: str | Path, *, source: str, licence: str, rights_note: str, scope: str | None = None,
              kind: str | None = None, job_ids: list[str] | None = None, ai_generated: bool = False,
              run_id: str | None = None, rehearsal: bool = False, store: Store | None = None) -> dict:
    """Index one file. Returns the asset record (the first one when the bytes are already known)."""
    store = store or default_store()
    p = Path(path)
    if not p.is_absolute():
        p = store.root / p
    if not p.is_file():
        raise FileNotFoundError(p)
    for name, val in (("source", source), ("licence", licence), ("rights_note", rights_note)):
        if not val or not val.strip():
            raise ValueError(f"asset {name} must not be empty: every asset has a rights line")
    digest = sha256_file(p)
    row = {"path": _rel(store.root, p), "sha256": digest, "bytes": p.stat().st_size, "kind": kind,
           "licence": licence, "scope": scope, "job_ids": job_ids, "ai_generated": ai_generated,
           "run_id": run_id, "source_url": source, "rights_note": rights_note}
    row = {k: v for k, v in row.items() if v is not None}
    res = store.append("assets", row, rehearsal=rehearsal, idempotency_key=f"sha256:{digest}")
    if not rehearsal:
        _merge_into_index(store, [_entry(res.row)])
    return res.row


def _read_index_file(root: Path) -> dict:
    ip = index_path(root)
    if ip.is_file():
        try:
            doc = json.loads(ip.read_text(encoding="utf-8"))
            if isinstance(doc, dict) and isinstance(doc.get("assets"), list):
                return doc
        except json.JSONDecodeError:
            pass
    return {"schema_version": SCHEMA_VERSION, "assets": []}


def _merge_into_index(store: Store, entries: list[dict]) -> Path:
    ip = index_path(store.root)
    ip.parent.mkdir(parents=True, exist_ok=True)
    with store.writer_lock():
        doc = _read_index_file(store.root)
        by_id = {a["id"]: a for a in doc["assets"]}
        for e in entries:
            by_id[e["id"]] = e
        doc["assets"] = sorted(by_id.values(), key=lambda a: a["id"])
        doc["schema_version"] = SCHEMA_VERSION
        doc["updated_at"] = utc_now()
        doc["count"] = len(doc["assets"])
        atomic_write_json(ip, doc)
    return ip


def rebuild_index(store: Store | None = None) -> dict:
    """Regenerate assets/INDEX.json from data/assets.jsonl (live rows), merging with what is there."""
    store = store or default_store()
    entries = [_entry(r) for r in store.current("assets")]
    ip = _merge_into_index(store, entries)
    doc = json.loads(ip.read_text(encoding="utf-8"))
    return {"path": str(ip), "count": doc["count"], "from_table": len(entries)}


def load_index(root: Path | None = None) -> dict:
    """The index with `resolved_path` added in memory (never written)."""
    root = root or paths.engine_root()
    doc = _read_index_file(root)
    out = {**doc, "assets": []}
    for a in doc["assets"]:
        out["assets"].append({**a, "resolved_path": str((root / a["path"]).resolve())})
    return out


def verify_index(root: Path | None = None) -> dict:
    """Re-hash every indexed file that is present. Missing files are listed (shared storage may live on
    another machine); a present file with a different hash is a failure."""
    root = root or paths.engine_root()
    doc = load_index(root)
    ok = missing = bad = 0
    problems: list[dict] = []
    for a in doc["assets"]:
        p = Path(a["resolved_path"])
        if not p.is_file():
            missing += 1
            problems.append({"id": a["id"], "path": a["path"], "problem": "file missing here"})
        elif sha256_file(p) != a["sha256"]:
            bad += 1
            problems.append({"id": a["id"], "path": a["path"], "problem": "sha256 differs"})
        else:
            ok += 1
    return {"ok": bad == 0, "indexed": len(doc["assets"]), "verified": ok, "missing": missing,
            "mismatched": bad, "problems": problems}


def find(asset_id: str | None = None, sha256: str | None = None, root: Path | None = None) -> dict | None:
    for a in load_index(root)["assets"]:
        if (asset_id and a["id"] == asset_id) or (sha256 and a["sha256"] == sha256):
            return a
    return None

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "rg -n 'P13-A|A[1-4]\\.py|cold cache|Swapping|swapping|output twice|06-templates/video/product-v1|metadata|generated/new.png' 08-audit/findings.jsonl; tail -n 60 08-audit/checks/reviews/transcripts/r2-A.md; tail -n 45 08-audit/checks/reviews/transcripts/round1-A.md; git status --short" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
101:{"fix":"High profile required; bitrate required and within 8 to 12 Mbps; the proxy is required and 4 MB or less at 480x854; the watermark check reads the four corners of sampled frames (12 corner reads) instead of metadata tags.","id":"P06-W10","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","status":"partial","title":"`checks.py:57` D1 gaps.","verdict":"CONFIRMED (watermark: PARTLY)"}
229:{"file":"08-audit/checks/A1.py","finding_ids":["R001","R411","R233","R590"],"fix":"Every pinned tool (hyperframes via npx@0.9.70, ffmpeg, ffprobe, higgsfield, claude, codex, agy) is now run directly; whisper-cli is read from its realpath. Both doctor's installed value and the probed value must satisfy the lock pin under the lock's policy (claude/codex/agy are 'min' in the lock, so not strict equality) and must agree.","id":"P13-A1-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-A.md; 08-audit/checks/reviews/transcripts/audit-deepseek-A.md; 08-audit/checks/reviews/transcripts/audit-carbon-A.md; 08-audit/checks/reviews/transcripts/audit-grok-A.md","status":"fixed","title":"Tool versions (incl. claude/codex/agy) accepted from doctor's report; claude/codex/agy only needed ok:true","verdict":"Real"}
230:{"file":"08-audit/checks/A1.py","finding_ids":["R238","R414"],"fix":"Each probe needs exit 0. Every version regex ends with a negative lookahead (?![\\w.\\-+]), so 9.0.2.1 or 9.0.2_1 no longer matches 9.0.2.","id":"P13-A1-2","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-carbon-A.md; 08-audit/checks/reviews/transcripts/audit-deepseek-A.md","status":"fixed","title":"ffmpeg/higgsfield probes ignored the exit code, and version regexes had no trailing boundary","verdict":"Real"}
231:{"file":"08-audit/checks/A1.py","finding_ids":["R232"],"fix":"The check finds the large-v3-turbo entry safely and accepts '-' or '_'. It globs the model file on disk, then re-hashes it and checks its size against the lock's sha256 and byte count.","id":"P13-A1-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-A.md","status":"fixed","title":"Whisper model only name-checked in the lock; IndexError on empty files; hyphen names false-fail","verdict":"Real"}
232:{"file":"08-audit/checks/A1.py","finding_ids":["R413"],"fix":"The check now requires a named 'tone-map' check in doctor's checks with answer yes or no that equals tone_map_supported. It also runs both HDR-to-SDR ffmpeg chains here and requires the same answer.","id":"P13-A1-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-A.md","status":"fixed","title":"Missing tone-map check defaulted to 'no' and passed","verdict":"Real"}
233:{"file":"08-audit/checks/A1.py","finding_ids":["R234","R591"],"fix":"The check copies the golden project to a temp dir, renders it with hyperframes@0.9.70 and runs 'hyperframes diff' against golden.mp4 there, requiring exit 0, pass true and ssim frames > 0. Doctor's own golden record must also be status ok with integer frames > 0. The model hash and the tool probes from R591 are covered in A1-1 and A1-3. Measured run time is about 20 s.","id":"P13-A1-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-A.md; 08-audit/checks/reviews/transcripts/audit-grok-A.md","status":"fixed","title":"Golden diff accepted from doctor's embedded record without an independent run","verdict":"Real"}
234:{"file":"08-audit/checks/A2.py","finding_ids":["R002","R227","R404","R585"],"fix":"The check copies every live and _rehearsal JSONL into a temp root with no SQLite and runs 'engine --root <tmp> db rebuild'. It then queries the new SQLite for live and rehearsal counts per table and compares them with counts parsed and schema-validated here from the raw bytes, with torn tails detected. The real-tree db verify part is gone, so a missing engine.sqlite no longer false-fails.","id":"P13-A2-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-A.md; 08-audit/checks/reviews/transcripts/audit-carbon-A.md; 08-audit/checks/reviews/transcripts/audit-deepseek-A.md; 08-audit/checks/reviews/transcripts/audit-grok-A.md","status":"fixed","title":"engine db rebuild never run; counts trusted from db verify on a possibly stale or absent SQLite","verdict":"Real"}
235:{"file":"08-audit/checks/A2.py","finding_ids":["R003","R004"],"fix":"Rows are now read back from the file bytes. The check needs the exact set of 100 worker/sequence handles with unique ids, plus no bad line and no torn tail. The shared-key workers now write valid creators rows, every exit code must be 0, and each of the 10 shared keys must appear exactly once on disk.","id":"P13-A2-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-A.md","status":"fixed","title":"Concurrent writers checked by row count only; shared-key workers wrote invalid rows to outliers with exits ignored","verdict":"Real"}
236:{"file":"08-audit/checks/A2.py","finding_ids":["R005","R229","R588"],"fix":"The key is now repeated through two fresh Store instances. The check re-reads creators.jsonl and requires exactly one line with that idempotency_key.","id":"P13-A2-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-A.md; 08-audit/checks/reviews/transcripts/audit-carbon-A.md; 08-audit/checks/reviews/transcripts/audit-grok-A.md","status":"fixed","title":"Idempotency decided from the written flags of one Store instance","verdict":"Real"}
237:{"file":"08-audit/checks/A2.py","finding_ids":["R589"],"fix":"Exactly one quarantine record must hold the planted 'torn-row' bytes (raw_b64 decoded). The live file must no longer contain them and must end with a newline. Live rows must be the prior count + 1, with the new row last.","id":"P13-A2-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-A.md","status":"fixed","title":"Quarantine pass did not look at the planted bytes","verdict":"Real"}
238:{"file":"08-audit/checks/A2.py","finding_ids":["R006","R228","R583"],"fix":"The check snapshots the live file bytes, appends a rehearsal row, and requires the live bytes unchanged. The 'reh' row must appear exactly once, flagged rehearsal, in _rehearsal/creators.jsonl, and that file may only have grown.","id":"P13-A2-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-A.md; 08-audit/checks/reviews/transcripts/audit-carbon-A.md; 08-audit/checks/reviews/transcripts/audit-grok-A.md","status":"fixed","title":"Rehearsal exclusion compared the live count with the same live read (tautology)","verdict":"Real"}
239:{"file":"08-audit/checks/A2.py","finding_ids":["R416"],"fix":"The check now requires rehearsal rows in the real data/_rehearsal (1080 today). The rebuilt SQLite must count live and rehearsal rows separately and match. A live line carrying the rehearsal flag counts as an invalid line.","id":"P13-A2-6","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-deepseek-A.md","status":"fixed","title":"Real-tree rehearsal assertion passes vacuously when no rehearsal rows exist","verdict":"Real"}
240:{"file":"08-audit/checks/A2.py","finding_ids":["R007","R237","R415","R584"],"fix":"The probe now accepts only schema.ValidationError that names source_url, with the file bytes unchanged; any other exception fails. A new part requires every SPEC table's schema to refuse {}. Not changed: R237's 'internal_rehearsal' row label is a package label (SPEC section 2), not a row field. R584's 'returns written=False' case does not apply because Store.append raises on invalid rows.","id":"P13-A2-7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-A.md; 08-audit/checks/reviews/transcripts/audit-carbon-A.md; 08-audit/checks/reviews/transcripts/audit-deepseek-A.md; 08-audit/checks/reviews/transcripts/audit-grok-A.md","status":"fixed","title":"Schema-refusal probe accepted any exception and never re-read the file; empty schemas not detected","verdict":"Real"}
241:{"file":"08-audit/checks/A3.py","finding_ids":["R008","R403","R225","R597"],"fix":"Run folders are now listed from the tree: every top-level folder under O plus every v<N> folder. A folder that only holds v<N> folders counts as a container. Each run folder must have manifest.json (11 of 11 today). The >=8 and >100 minimums are gone (see A3-2), and so is the 40-manifest cap (see A3-5).","id":"P13-A3-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-A.md; 08-audit/checks/reviews/transcripts/audit-deepseek-A.md; 08-audit/checks/reviews/transcripts/audit-carbon-A.md; 08-audit/checks/reviews/transcripts/audit-grok-A.md","status":"fixed","title":"Run folders discovered from existing manifests, so a run folder without a manifest is invisible","verdict":"Real"}
242:{"file":"08-audit/checks/A3.py","finding_ids":["R009"],"fix":"Both minimums are removed. The check now needs at least one run folder, every run folder covered, and every listed file re-hashed.","id":"P13-A3-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-A.md","status":"fixed","title":"Arbitrary minimums (>=8 manifests, >100 re-hashed files) not in the rubric","verdict":"Real"}
243:{"file":"08-audit/checks/A3.py","finding_ids":["R596","R410","R236"],"fix":"run_id and pipeline must be non-empty strings. inputs, outputs, models and higgsfield must be lists, with outputs non-empty. prompt_versions and tools must be dict or list, and ai_generated a bool. The rights block needs a non-empty inputs list and non-empty source, licence, scope and ai_disclosure. content_digest is recomputed with sha256_json.","id":"P13-A3-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-A.md; 08-audit/checks/reviews/transcripts/audit-deepseek-A.md; 08-audit/checks/reviews/transcripts/audit-carbon-A.md","status":"fixed","title":"Required manifest fields presence-only; null metadata or empty outputs pass","verdict":"Real"}
244:{"file":"08-audit/checks/A3.py","finding_ids":["R587","R226"],"fix":"Paths now resolve only as manifest.parent/path, and absolute paths are refused. asset_id entries resolve through assets/INDEX.json, and the index sha must match. A non-dict entry, a missing sha256 or a missing file on either side is an error. A3 now fails on the real tree: intel/inputs/watchlist.json and learning/spotcheck.json differ from their manifests, and engine manifest verify agrees (needs: 07-outputs/acceptance-01/{intel,learning}: regenerate the manifests or restore the files).","id":"P13-A3-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-A.md; 08-audit/checks/reviews/transcripts/audit-carbon-A.md","status":"fixed","title":"Missing inputs skipped, and paths fell back through root and O to a different file","verdict":"Real"}
245:{"file":"08-audit/checks/A3.py","finding_ids":["R010","R409"],"fix":"engine manifest verify now runs on every manifest, and every failure is collected with its problems taken from the JSON report.","id":"P13-A3-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-A.md; 08-audit/checks/reviews/transcripts/audit-deepseek-A.md","status":"fixed","title":"engine manifest verify capped at 40 manifests and stopped at the first failure","verdict":"Real"}
246:{"file":"08-audit/checks/A3.py","finding_ids":["R012","R224","R586","R417"],"fix":"The pack is mirrored at the same relative depth in a temp root: the smallest in-pack output is copied and every other listed file is a symlink. The unchanged copy must pass verify. After one byte is appended, verify must fail with exactly one problem: a 'sha256 mismatch' whose path equals the victim. An empty manifest list now fails the part instead of crashing.","id":"P13-A3-6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-A.md; 08-audit/checks/reviews/transcripts/audit-carbon-A.md; 08-audit/checks/reviews/transcripts/audit-grok-A.md; 08-audit/checks/reviews/transcripts/audit-deepseek-A.md","status":"fixed","title":"Planted edit was not a real test: mp4s dropped, the unchanged copy never verified, substring naming, crash on empty list","verdict":"Real"}
247:{"file":"08-audit/checks/A3.py","finding_ids":["R011"],"fix":"Victims are now limited to relative output paths with no '..' that exist inside the pack. Every mirrored path and the resolved victim must stay inside the temp root and must not be a symlink before any write.","id":"P13-A3-7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-A.md","status":"fixed","title":"An absolute or '..' output path could make the victim a real file outside the temp copy","verdict":"Real"}
248:{"file":"08-audit/checks/A4.py","finding_ids":["R405","R013"],"fix":"The required paths are now parsed from the SPEC 9 code block: 65 paths, and placeholders such as motion/<block>/ reduce to their fixed parent. These paths are not required because they are runtime outputs: 07-outputs/* other than acceptance-01, data state files, and items marked '(ignored)'. Today that is 07-outputs/daily, digest, calendar, dashboard and data/inbox.txt; they are listed in the detail.","id":"P13-A4-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-A.md; 08-audit/checks/reviews/transcripts/round1-A.md","status":"fixed","title":"SPEC 9 block extracted but never parsed; hard-coded folder subset","verdict":"Real"}
249:{"file":"08-audit/checks/A4.py","finding_ids":["R014","R407"],"fix":"Every video and audio file under assets/generated and assets/audio, and every file under assets/stills, must resolve to an indexed path. This now fails on the real tree (needs: assets/INDEX.json: index or move assets/generated/p05-safe-zone-proof.mp4 and assets/generated/p05-daily-v1/footage/clip.mp4).","id":"P13-A4-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-A.md; 08-audit/checks/reviews/transcripts/audit-deepseek-A.md","status":"fixed","title":"Index completeness never checked; unindexed assets pass","verdict":"Real"}
250:{"file":"08-audit/checks/A4.py","finding_ids":["R015","R231","R592"],"fix":"Every INDEX entry needs a unique id, a path and a 64-hex sha256. Every indexed file must exist here and re-hash to its sha256. The engine report must also show missing == 0 and verified == the index length.","id":"P13-A4-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-A.md; 08-audit/checks/reviews/transcripts/audit-carbon-A.md; 08-audit/checks/reviews/transcripts/audit-grok-A.md","status":"fixed","title":"Asset hashes taken from engine assets verify, which treats missing files as fine","verdict":"Real"}
251:{"file":"08-audit/checks/A4.py","finding_ids":["R016","R406","R595"],"fix":"README.md must now reference assets/INDEX.json and contain every indexed asset's id and full sha256, as the rubric asks. It fails today (needs: README.md: list the 4 asset IDs with their SHA-256).","id":"P13-A4-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-A.md; 08-audit/checks/reviews/transcripts/audit-deepseek-A.md; 08-audit/checks/reviews/transcripts/audit-grok-A.md","status":"fixed","title":"README passes with folder names and 'verify' but no asset IDs or SHA-256s","verdict":"Real"}
252:{"file":"08-audit/checks/A4.py","finding_ids":["R017","R412","R594","R235"],"fix":"The substring checks are gone. The .gitignore is copied into a temp git repo with core.excludesFile=/dev/null (git refuses paths under the real assets/ symlink). There, check-ignore -v must match data/engine.sqlite, assets/raw/..., assets/renders/... and anchors-private/... from .gitignore with a non-negated pattern. In the real repo, uncached check-ignore and an empty git ls-files are required for engine.sqlite, the anchors path and assets.","id":"P13-A4-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-A.md; 08-audit/checks/reviews/transcripts/audit-deepseek-A.md; 08-audit/checks/reviews/transcripts/audit-grok-A.md; 08-audit/checks/reviews/transcripts/audit-carbon-A.md","status":"fixed","title":".gitignore checked by substring (comments pass); git check-ignore only on two paths and cached","verdict":"Real"}
253:{"file":"08-audit/checks/A4.py","finding_ids":["R018","R230","R408","R593"],"fix":"Tools and models must now be non-empty. STACK.md must name every lock tool in a row of a table with a Fallback column, and the fallback cell must be filled ('none' is allowed; TBD/TODO/empty are not). Each routing.json model key must have a ROUTING.md row whose Fallback cell equals its fallback list, or 'none' when the list is empty.","id":"P13-A4-6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-A.md; 08-audit/checks/reviews/transcripts/audit-carbon-A.md; 08-audit/checks/reviews/transcripts/audit-deepseek-A.md; 08-audit/checks/reviews/transcripts/audit-grok-A.md","status":"fixed","title":"Fallback checks were the word 'fallback' anywhere; the models set was unused; empty tools passed","verdict":"Real"}
261:{"file":"08-audit/checks/B1.py","finding_ids":["R027","R432"],"fix":"uv writes only its own package cache (~/.cache/uv), not engine data or shipped output, and nothing under 07-outputs or data/. Moving it would mean changing checklib.pytest_part and bin/engine (not in scope), and a cold cache would download pytest on every run.","id":"P13-B1-uv-cache","package":"P13","severity":"NIT","source":"08-audit/checks/reviews/transcripts/round1-B.md; 08-audit/checks/reviews/transcripts/audit-deepseek-B.md","status":"false","title":"pytest through uv writes outside temp dirs (uv package cache)","verdict":"False positive"}
353:{"file":"08-audit/checks/E1.py","finding_ids":["R082"],"fix":"Two new parts per film, v1 and v2: container and stream metadata tags are scanned for watermark or stock-tool names, and the OCR words from the five sampled frames get the same scan. A visual logo watermark with no text or tag is still not detected; that would need an image model.","id":"P13-E1-02","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/round1-E.md","status":"fixed","title":"D1 'no watermark' never checked","verdict":"Real"}
485:{"file":"08-audit/checks/I1.py","finding_ids":["R166","R532","R708","R356"],"fix":"The lint scans every file under blind/*/*/pack except sealed/, ballots/ and the internal top-level files. It uses core.lint_text (the judge pipeline's full vendor, meta and attribution terms) plus BANNED, which now includes fable and drops bare carbon/astra so it no longer flags legitimate copy. It also checks PNG metadata chunks and plaintext key files ('candidate_role'). On the current run the lint holds.","id":"P13-I1-blind-lint","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HI.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HI.md; 08-audit/checks/reviews/transcripts/audit-grok-HI.md; 08-audit/checks/reviews/transcripts/audit-carbon-HI.md","status":"fixed","title":"Blind-pack lint misses names, metadata and non-judge files","verdict":"Real"}
528:{"file":"03-pipelines/verify/astra.py","finding_ids":["R208"],"fix":"astra.MODEL is now gpt-6.2-astra and assemble/read refuse any other model marker. needs: 08-audit/checks/I4.py: compare data['model'] against astra.MODEL instead of the literal 'gpt-6-astra'.","id":"P13-AS-1","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/round1-core-a.md","status":"fixed","title":"I4 scorer model is gpt-6-astra, not gpt-6.2-astra","verdict":"Real"}
529:{"file":"03-pipelines/verify/astra.py","finding_ids":["R207","R386"],"fix":"parse_answer decodes with JSONDecoder.raw_decode from each '{' and takes the last valid astra answer; tested with '{' inside a reason.","id":"P13-AS-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-core-a.md; 08-audit/checks/reviews/transcripts/audit-carbon-core-a.md","status":"fixed","title":"parse_answer breaks on braces inside a reason and trusts free text","verdict":"Real"}
530:{"file":"03-pipelines/verify/astra.py","finding_ids":["R740","R193","R380","R559"],"fix":"independence now scans the full multi-line exec command (_FORBID_CMD) and every listed output path (_FORBID_OUT) up to the next turn marker; planted find/cat/python reads are flagged, the 8 real transcripts are clean.","id":"P13-AS-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-a.md; 08-audit/checks/reviews/transcripts/round1-core-a.md; 08-audit/checks/reviews/transcripts/audit-carbon-core-a.md; 08-audit/checks/reviews/transcripts/audit-deepseek-core-a.md","status":"fixed","title":"independence scan misses reads of score/scorecard/verify outputs via multi-line or indirect commands","verdict":"Real"}
531:{"file":"03-pipelines/verify/astra.py","finding_ids":["R209","R558"],"fix":"A launch receipt records o_digest, rubric sha and an evidence_digest over the rehearsal, blind, judge-run and gate-test trees plus recorded decisions; read() adds a stale-evidence problem on any mismatch, which I4 already fails on.","id":"P13-AS-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-core-a.md; 08-audit/checks/reviews/transcripts/audit-deepseek-core-a.md","status":"fixed","title":"a stale Astra scorecard is accepted after evidence changes","verdict":"Real"}
532:{"file":"03-pipelines/verify/astra.py","finding_ids":["R379","R741","R563"],"fix":"_rows_of marks a row invalid unless it has a known status, at least 2 existing evidence paths and a reason of 12+ chars; problems block I4; table cells are sanitised.","id":"P13-AS-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-core-a.md; 08-audit/checks/reviews/transcripts/audit-grok-core-a.md; 08-audit/checks/reviews/transcripts/audit-deepseek-core-a.md","status":"fixed","title":"assemble accepts invalid rows, unknown statuses and missing evidence","verdict":"Real"}
533:{"file":"03-pipelines/verify/astra.py","finding_ids":["R742"],"fix":"read() takes the last ```json fence with schema astra-v1.","id":"P13-AS-6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-a.md","status":"fixed","title":"read() takes the first json fence, so a quoted block can spoof data","verdict":"Real"}
534:{"file":"03-pipelines/verify/astra.py","finding_ids":["R192"],"fix":"read() re-hashes each transcript, rebuilds rows from the transcripts, reports a problem on any status difference and replaces data['rows'] with the rebuilt rows.","id":"P13-AS-7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-core-a.md","status":"fixed","title":"row statuses in the scorecard are trusted without re-deriving them from transcripts","verdict":"Real"}
        for e in entries:
            by_id[e["id"]] = e
        doc["assets"] = sorted(by_id.values(), key=lambda a: a["id"])
        doc["schema_version"] = SCHEMA_VERSION
        doc["updated_at"] = utc_now()
        doc["count"] = len(doc["assets"])
        atomic_write_json(ip, doc)
    return ip


def rebuild_index(store: Store | None = None) -> dict:
    """Regenerate assets/INDEX.json from data/assets.jsonl (live rows), merging with what is there."""
    store = store or default_store()
    entries = [_entry(r) for r in store.current("assets")]
    ip = _merge_into_index(store, entries)
    doc = json.loads(ip.read_text(encoding="utf-8"))
    return {"path": str(ip), "count": doc["count"], "from_table": len(entries)}


def load_index(root: Path | None = None) -> dict:
    """The index with `resolved_path` added in memory (never written)."""
    root = root or paths.engine_root()
    doc = _read_index_file(root)
    out = {**doc, "assets": []}
    for a in doc["assets"]:
        out["assets"].append({**a, "resolved_path": str((root / a["path"]).resolve())})
    return out


def verify_index(root: Path | None = None) -> dict:
    """Re-hash every indexed file that is present. Missing files are listed (shared storage may live on
    another machine); a present file with a different hash is a failure."""
    root = root or paths.engine_root()
    doc = load_index(root)
    ok = missing = bad = 0
    problems: list[dict] = []
    for a in doc["assets"]:
        p = Path(a["resolved_path"])
        if not p.is_file():
            missing += 1
            problems.append({"id": a["id"], "path": a["path"], "problem": "file missing here"})
        elif sha256_file(p) != a["sha256"]:
            bad += 1
            problems.append({"id": a["id"], "path": a["path"], "problem": "sha256 differs"})
        else:
            ok += 1
    return {"ok": bad == 0, "indexed": len(doc["assets"]), "verified": ok, "missing": missing,
            "mismatched": bad, "problems": problems}


def find(asset_id: str | None = None, sha256: str | None = None, root: Path | None = None) -> dict | None:
    for a in load_index(root)["assets"]:
        if (asset_id and a["id"] == asset_id) or (sha256 and a["sha256"] == sha256):
            return a
    return None

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
- BLOCK [08-audit/checks/A3.py:10]: Discovery starts from existing manifests, so an additional run folder without any manifest is invisible and passes alongside sufficient valid packs. Fix: enumerate run folders independently and require a manifest for each.
- BLOCK [08-audit/checks/A3.py:12]: The eight-manifest and greater-than-100-file thresholds reject smaller collections whose manifests satisfy every A3 requirement. Fix: derive coverage from the actual run set without unrelated numerical minimums.
- BLOCK [08-audit/checks/A3.py:35]: Full validation stops after 40 manifests; a 41st manifest with `rights={}` or a missing listed input passes because the remaining checks only test key presence and skip missing inputs. Fix: validate every manifest and require every referenced input and output to resolve and re-hash.
- BLOCK [08-audit/checks/A3.py:56]: An absolute output path can become the planted victim, causing the check to append a byte to original evidence outside its temporary copy and still pass. Fix: require the resolved victim to remain inside the temporary pack before writing.
- WARN [08-audit/checks/A3.py:47]: The copied pack can already be invalid because MP4s are omitted, but the positive control verifies the original; with victim `f00.txt` and omitted `f00.txt.mp4`, even an existence-only verifier passes the planted test through substring matching. Fix: verify the unchanged temporary copy first and require an exact hash-mismatch result for the edited file.
- BLOCK [08-audit/checks/A4.py:16]: The hard-coded folder subset omits SPEC 9 paths; deleting `06-templates/video/daily-v1/`, for example, leaves A4 passing. Fix: verify the complete SPEC 9 folder map with the expected file and directory types.
- BLOCK [08-audit/checks/A4.py:25]: Index completeness is never checked; adding an unindexed asset under `assets/generated/` leaves the row passing. Fix: enumerate assets independently and compare their paths, IDs and computed hashes with the index.
- WARN [08-audit/checks/A4.py:31]: One verified asset masks missing indexed files because `assets verify` treats missing files as acceptable; their hashes are never recomputed. Fix: require every indexed file to be readable and independently re-hash every entry.
- BLOCK [08-audit/checks/A4.py:34]: A README containing only `07-outputs 08-audit verify` passes despite containing no asset index or index reference. Fix: verify that README exposes the complete asset ID and SHA-256 index.
- BLOCK [08-audit/checks/A4.py:36]: Commented-out `assets/raw/` and `assets/renders/` patterns satisfy the substring checks, and neither path is tested with Git. Fix: run effective ignore checks for every required path, including raw and rendered media.
- BLOCK [08-audit/checks/A4.py:49]: A routing document containing only `fallback` passes; model names are never checked, and STACK likewise needs only tool-name substrings plus one fallback keyword. Fix: verify a documented fallback or explicit “none” for every configured tool and model.

TOKEN 08-audit/checks/A1.py@90daec2b9eec709f
TOKEN 08-audit/checks/A2.py@255d60a5bf8d9310
TOKEN 08-audit/checks/A3.py@84b6f173d0727820
TOKEN 08-audit/checks/A4.py@b0d2209f41f29686
VERDICT: FINDINGS
hook: Stop
hook: Stop Completed
tokens used
151,456
- WARN [08-audit/checks/A1.py:21]: HyperFrames, ffprobe, Whisper, model hashes and the golden diff are accepted from doctor’s own report; a fabricated successful report passes without those independent measurements. Fix: independently probe the tools, hash the model and run the golden comparison.
- BLOCK [08-audit/checks/A2.py:25]: A2 never runs `db rebuild`; standalone verification fails valid JSONL when the disposable database is absent, while an existing database can conceal a broken rebuild. Fix: rebuild a fresh temporary database and independently compare its counts with parsed JSONL.
- BLOCK [08-audit/checks/A2.py:44]: Only the writer row count is checked; 100 valid rows containing the same ID pass despite losing 99 distinct submissions. Fix: verify unique IDs and the complete expected set of worker/sequence pairs.
- WARN [08-audit/checks/A2.py:46]: The shared-key workers submit creator fields to `outliers`, fail schema validation, and have their exits and results ignored. Fix: use valid rows and assert successful exits plus exactly one stored row per shared key.
- BLOCK [08-audit/checks/A2.py:55]: Idempotency trusts `written` flags; a retry that appends another row but returns `written=False` passes the entire check. Fix: inspect the resulting bytes and assert exactly one row for that key.
- BLOCK [08-audit/checks/A2.py:69]: Live count is compared with the same live read after insertion; writing the rehearsal record into both stores still passes. Fix: capture the live contents before insertion and require them to remain identical afterward.
- WARN [08-audit/checks/A2.py:81]: Every exception counts as schema rejection; `OSError("disk full")` passes this probe without demonstrating validation. Fix: require `schema.ValidationError` identifying the expected missing fields.
- BLOCK [08-audit/checks/A3.py:10]: Discovery starts from existing manifests, so an additional run folder without any manifest is invisible and passes alongside sufficient valid packs. Fix: enumerate run folders independently and require a manifest for each.
- BLOCK [08-audit/checks/A3.py:12]: The eight-manifest and greater-than-100-file thresholds reject smaller collections whose manifests satisfy every A3 requirement. Fix: derive coverage from the actual run set without unrelated numerical minimums.
- BLOCK [08-audit/checks/A3.py:35]: Full validation stops after 40 manifests; a 41st manifest with `rights={}` or a missing listed input passes because the remaining checks only test key presence and skip missing inputs. Fix: validate every manifest and require every referenced input and output to resolve and re-hash.
- BLOCK [08-audit/checks/A3.py:56]: An absolute output path can become the planted victim, causing the check to append a byte to original evidence outside its temporary copy and still pass. Fix: require the resolved victim to remain inside the temporary pack before writing.
- WARN [08-audit/checks/A3.py:47]: The copied pack can already be invalid because MP4s are omitted, but the positive control verifies the original; with victim `f00.txt` and omitted `f00.txt.mp4`, even an existence-only verifier passes the planted test through substring matching. Fix: verify the unchanged temporary copy first and require an exact hash-mismatch result for the edited file.
- BLOCK [08-audit/checks/A4.py:16]: The hard-coded folder subset omits SPEC 9 paths; deleting `06-templates/video/daily-v1/`, for example, leaves A4 passing. Fix: verify the complete SPEC 9 folder map with the expected file and directory types.
- BLOCK [08-audit/checks/A4.py:25]: Index completeness is never checked; adding an unindexed asset under `assets/generated/` leaves the row passing. Fix: enumerate assets independently and compare their paths, IDs and computed hashes with the index.
- WARN [08-audit/checks/A4.py:31]: One verified asset masks missing indexed files because `assets verify` treats missing files as acceptable; their hashes are never recomputed. Fix: require every indexed file to be readable and independently re-hash every entry.
- BLOCK [08-audit/checks/A4.py:34]: A README containing only `07-outputs 08-audit verify` passes despite containing no asset index or index reference. Fix: verify that README exposes the complete asset ID and SHA-256 index.
- BLOCK [08-audit/checks/A4.py:36]: Commented-out `assets/raw/` and `assets/renders/` patterns satisfy the substring checks, and neither path is tested with Git. Fix: run effective ignore checks for every required path, including raw and rendered media.
- BLOCK [08-audit/checks/A4.py:49]: A routing document containing only `fallback` passes; model names are never checked, and STACK likewise needs only tool-name substrings plus one fallback keyword. Fix: verify a documented fallback or explicit “none” for every configured tool and model.

TOKEN 08-audit/checks/A1.py@90daec2b9eec709f
TOKEN 08-audit/checks/A2.py@255d60a5bf8d9310
TOKEN 08-audit/checks/A3.py@84b6f173d0727820
TOKEN 08-audit/checks/A4.py@b0d2209f41f29686
VERDICT: FINDINGS
 M 03-pipelines/_lib/envsafe.py
 M 03-pipelines/_lib/tests/test_models.py
 M 03-pipelines/cut/rehearsal.py
 M 03-pipelines/cut/rehearsal_script.py
 M 03-pipelines/cut/render.py
 M 03-pipelines/cut/run.py
 M 03-pipelines/cut/tests/test_review_fixes.py
 M 03-pipelines/digest/PIPELINE.md
 M 03-pipelines/digest/cli.py
 M 03-pipelines/digest/compose.py
 M 03-pipelines/gate/forbidden.json
 M 03-pipelines/gate/scan.py
 M 03-pipelines/intel/runner.py
 M 03-pipelines/intel/tests/test_intel_runner.py
 M 03-pipelines/intel/watchlist.json
 M 03-pipelines/judge/core.py
 M 03-pipelines/judge/probe.py
 M 03-pipelines/judge/tests/test_p10_review.py
 M 03-pipelines/learn/calibrate.py
 M 03-pipelines/learn/cli.py
 M 03-pipelines/learn/dashboard.py
 M 03-pipelines/learn/experiments.py
 M 03-pipelines/learn/join.py
 M 03-pipelines/learn/lift.py
 M 03-pipelines/learn/review.py
 M 03-pipelines/learn/spotcheck.py
 M 03-pipelines/learn/tests/test_learn.py
 M 03-pipelines/learn/verify.py
 M 03-pipelines/measure/cli.py
 M 03-pipelines/measure/parsers.py
 M 03-pipelines/measure/store.py
 M 03-pipelines/measure/tests/test_measure.py
 M 03-pipelines/measure/windows.py
 M 03-pipelines/ops/PIPELINE.md
 M 03-pipelines/ops/jobs.py
 M 03-pipelines/ops/runner.py
 M 03-pipelines/ops/tests/test_ops.py
 M 03-pipelines/product/claims.py
 M 03-pipelines/product/cli.py
 M 03-pipelines/product/fidelity.py
 M 03-pipelines/product/plan.py
 M 03-pipelines/qc/checks.py
 M 03-pipelines/script/pipeline.py
 M 03-pipelines/script/tests/test_script_pipeline.py
 M 03-pipelines/stills/check.py
 M 03-pipelines/stills/facts.py
 M 03-pipelines/stills/jevlib.py
 M 03-pipelines/stills/tests/test_stills.py
 M 03-pipelines/verify/capmeasure.py
 M 03-pipelines/verify/checklib.py
 M 03-pipelines/verify/codegate.py
 M 03-pipelines/verify/daylib.py
 M 03-pipelines/verify/tests/test_verify.py
 M 04-agents/ROUTING.md
 M 04-agents/judges/aeo/calibration-history.jsonl
 M 04-agents/judges/aeo/calibration.json
 M 04-agents/judges/modality.json
 M 04-agents/routing.json
 D 07-outputs/acceptance-01/day01/approval-demo.json
 M 07-outputs/acceptance-01/day01/change-request-v2.json
 M 07-outputs/acceptance-01/day01/change-request-v3.json
 D 07-outputs/acceptance-01/day01/recovery-test.json
 D 07-outputs/acceptance-01/day01/seeded-tests.json
 D 07-outputs/acceptance-01/day01/seeded/planted-secret-frame.png
 D 07-outputs/acceptance-01/day01/seeded/planted-secret-masked.png
 M 07-outputs/acceptance-01/day01/v1/caption-schedule.json
 M 07-outputs/acceptance-01/day01/v1/captions.vtt
 M 07-outputs/acceptance-01/day01/v1/cover.png
 M 07-outputs/acceptance-01/day01/v1/cut-sheet.md
 M 07-outputs/acceptance-01/day01/v1/edl.json
 M 07-outputs/acceptance-01/day01/v1/excerpts.json
 M 07-outputs/acceptance-01/day01/v1/inputs.json
 M 07-outputs/acceptance-01/day01/v1/manifest.json
 M 07-outputs/acceptance-01/day01/v1/proof-shot.png
 M 07-outputs/acceptance-01/day01/v1/proxy-480.mp4
 M 07-outputs/acceptance-01/day01/v1/qc.json
 M 07-outputs/acceptance-01/day01/v1/redactions.json
 M 07-outputs/acceptance-01/day01/v1/review.html
 M 07-outputs/acceptance-01/day01/v2/caption-schedule.json
 M 07-outputs/acceptance-01/day01/v2/captions.vtt
 M 07-outputs/acceptance-01/day01/v2/cover.png
 M 07-outputs/acceptance-01/day01/v2/cut-sheet.md
 M 07-outputs/acceptance-01/day01/v2/edl.json
 M 07-outputs/acceptance-01/day01/v2/excerpts.json
 M 07-outputs/acceptance-01/day01/v2/inputs.json
 M 07-outputs/acceptance-01/day01/v2/manifest.json
 M 07-outputs/acceptance-01/day01/v2/proof-shot.png
 M 07-outputs/acceptance-01/day01/v2/proxy-480.mp4
 M 07-outputs/acceptance-01/day01/v2/qc.json
 M 07-outputs/acceptance-01/day01/v2/redactions.json
 M 07-outputs/acceptance-01/day01/v2/review.html
 M 07-outputs/acceptance-01/day01/v3/caption-schedule.json
 M 07-outputs/acceptance-01/day01/v3/captions.vtt
 M 07-outputs/acceptance-01/day01/v3/cover.png
 M 07-outputs/acceptance-01/day01/v3/cut-sheet.md
 M 07-outputs/acceptance-01/day01/v3/edl.json
 M 07-outputs/acceptance-01/day01/v3/excerpts.json
 M 07-outputs/acceptance-01/day01/v3/inputs.json
 M 07-outputs/acceptance-01/day01/v3/manifest.json
 M 07-outputs/acceptance-01/day01/v3/post-checklist.md
 M 07-outputs/acceptance-01/day01/v3/proof-shot.png
 M 07-outputs/acceptance-01/day01/v3/proxy-480.mp4
 M 07-outputs/acceptance-01/day01/v3/qc.json
 M 07-outputs/acceptance-01/day01/v3/redactions.json
 M 07-outputs/acceptance-01/day01/v3/review.html
 M 07-outputs/acceptance-01/intel/c1-waiting.json
 M 07-outputs/acceptance-01/intel/digest-manifest.json
 M 07-outputs/acceptance-01/intel/digest-rights.json
 M 07-outputs/acceptance-01/intel/digest.html
 M 07-outputs/acceptance-01/intel/digest.json
 M 07-outputs/acceptance-01/intel/digest.md
 M 07-outputs/acceptance-01/intel/ideas.json
 M 07-outputs/acceptance-01/intel/inputs/creators-scanned.json
 M 07-outputs/acceptance-01/intel/inputs/selection.json
 M 07-outputs/acceptance-01/intel/inputs/source-captures.json
 M 07-outputs/acceptance-01/intel/inputs/watchlist.json
 M 07-outputs/acceptance-01/intel/link-check.json
 M 07-outputs/acceptance-01/intel/manifest.json
 M 07-outputs/acceptance-01/intel/notebooklm-handoff.json
 M 07-outputs/acceptance-01/intel/observations.jsonl
 M 07-outputs/acceptance-01/intel/scan.jsonl
 M 07-outputs/acceptance-01/intel/slack-receipt.json
 M 07-outputs/acceptance-01/intel/transcripts.json
 M 07-outputs/acceptance-01/intel/watchlist-proposal.md
 M 07-outputs/acceptance-01/learning/checks/H2.json
 M 07-outputs/acceptance-01/learning/dashboard.html
 M 07-outputs/acceptance-01/learning/dashboard.json
 M 07-outputs/acceptance-01/learning/manifest.json
 M 07-outputs/acceptance-01/learning/monday.md
 M 07-outputs/acceptance-01/learning/review.facts.json
 M 07-outputs/acceptance-01/learning/rights.json
 M 07-outputs/acceptance-01/learning/spotcheck.json
 M 07-outputs/acceptance-01/manifest.json
 M 07-outputs/acceptance-01/product/claims.md
 M 07-outputs/acceptance-01/product/fidelity.md
 M 07-outputs/acceptance-01/product/jev-frames/v1-16x9-s07-phone-film.png
 M 07-outputs/acceptance-01/product/jev-frames/v1-16x9-s07-phone-film.raw.png
 M 07-outputs/acceptance-01/product/jev-frames/v2-16x9-s07-phone-film.png
 M 07-outputs/acceptance-01/product/jev-frames/v2-16x9-s07-phone-film.raw.png
 M 07-outputs/acceptance-01/product/jev.json
 M 07-outputs/acceptance-01/product/manifest.json
 M 07-outputs/acceptance-01/product/proxy-16x9.mp4
 M 07-outputs/acceptance-01/product/proxy-1x1.mp4
 M 07-outputs/acceptance-01/product/proxy-9x16.mp4
 M 07-outputs/acceptance-01/product/scenes.json
 M 07-outputs/acceptance-01/product/v2/claims.md
 M 07-outputs/acceptance-01/product/v2/diff.md
 M 07-outputs/acceptance-01/product/v2/fidelity.md
 M 07-outputs/acceptance-01/product/v2/identity.json
 M 07-outputs/acceptance-01/product/v2/manifest.json
 M 07-outputs/acceptance-01/product/v2/proxy-16x9.mp4
 M 07-outputs/acceptance-01/product/v2/proxy-1x1.mp4
 M 07-outputs/acceptance-01/product/v2/proxy-9x16.mp4
 M 07-outputs/acceptance-01/product/v2/scenes.json
 M 07-outputs/acceptance-01/review.html
 M 07-outputs/acceptance-01/stills/alt.json
 M 07-outputs/acceptance-01/stills/audit.json
 M 07-outputs/acceptance-01/stills/cover-02.png
 M 07-outputs/acceptance-01/stills/cover-03.png
 M 07-outputs/acceptance-01/stills/jev.json
 M 07-outputs/acceptance-01/stills/manifest.json
 M 07-outputs/acceptance-01/stills/readback/cover-02-180x320-x2.png
 M 07-outputs/acceptance-01/stills/readback/cover-02-180x320.png
 M 07-outputs/acceptance-01/stills/readback/cover-02-alt.png
 M 07-outputs/acceptance-01/stills/readback/cover-02-thumb160-x2.png
 M 07-outputs/acceptance-01/stills/readback/cover-02-thumb160.png
 M 07-outputs/acceptance-01/stills/readback/cover-03-alt.png
 M 07-outputs/acceptance-01/stills/source/beat.json
 M 07-outputs/acceptance-01/stills/source/cover-02.html
 M 07-outputs/acceptance-01/week/manifest.json
 M 08-audit/acceptance-01/checks/A1.json
 M 08-audit/acceptance-01/checks/A2.json
 M 08-audit/acceptance-01/checks/A3.json
 M 08-audit/acceptance-01/checks/A4.json
 M 08-audit/acceptance-01/checks/B1.json
 M 08-audit/acceptance-01/checks/B2.json
 M 08-audit/acceptance-01/checks/B3.json
 M 08-audit/acceptance-01/checks/B4.json
 M 08-audit/acceptance-01/checks/B5.json
 M 08-audit/acceptance-01/checks/C1.json
 M 08-audit/acceptance-01/checks/C2.json
 M 08-audit/acceptance-01/checks/C3.json
 M 08-audit/acceptance-01/checks/C4.json
 M 08-audit/acceptance-01/checks/D1.json
 M 08-audit/acceptance-01/checks/D2.json
 M 08-audit/acceptance-01/checks/D3.json
 M 08-audit/acceptance-01/checks/D4.json
 M 08-audit/acceptance-01/checks/D5.json
 M 08-audit/acceptance-01/checks/D6.json
 M 08-audit/acceptance-01/checks/D7.json
 M 08-audit/acceptance-01/checks/D8.json
 M 08-audit/acceptance-01/checks/E1.json
 M 08-audit/acceptance-01/checks/E2.json
 M 08-audit/acceptance-01/checks/E3.json
 M 08-audit/acceptance-01/checks/E4.json
 M 08-audit/acceptance-01/checks/F1.json
 M 08-audit/acceptance-01/checks/F2.json
 M 08-audit/acceptance-01/checks/G1.json
 M 08-audit/acceptance-01/checks/G2.json
 M 08-audit/acceptance-01/checks/H1.json
 M 08-audit/acceptance-01/checks/H2.json
 M 08-audit/acceptance-01/checks/HG1.json
 M 08-audit/acceptance-01/checks/HG2.json
 M 08-audit/acceptance-01/checks/HG3.json
 M 08-audit/acceptance-01/checks/HG4.json
 M 08-audit/acceptance-01/checks/HG5.json
 M 08-audit/acceptance-01/checks/HG6.json
 M 08-audit/acceptance-01/checks/HG7.json
 M 08-audit/acceptance-01/checks/HG8.json
 M 08-audit/acceptance-01/checks/HG9.json
 M 08-audit/acceptance-01/checks/I1.json
 M 08-audit/acceptance-01/checks/I2.json
 M 08-audit/acceptance-01/checks/I3.json
 M 08-audit/acceptance-01/checks/I4-comparison.md
 M 08-audit/acceptance-01/checks/I4.json
 M 08-audit/acceptance-01/checks/J1.json
 M 08-audit/acceptance-01/checks/K1.json
 M 08-audit/acceptance-01/decisions.jsonl
 M 08-audit/acceptance-01/score.json
 M 08-audit/acceptance-01/scorecard.md
 M 08-audit/checks/B1.py
 M 08-audit/checks/B2.py
 M 08-audit/checks/B3.py
 M 08-audit/checks/B4.py
 M 08-audit/checks/B5.py
 M 08-audit/checks/D2.py
 M 08-audit/checks/D3.py
 M 08-audit/checks/D4.py
 M 08-audit/checks/D8.py
 M 08-audit/checks/E3.py
 M 08-audit/checks/HG2.py
 M 08-audit/checks/HG7.py
 M 08-audit/checks/HG8.py
 M 08-audit/checks/I1.py
 M 08-audit/checks/I3.py
 M 08-audit/checks/reviews/transcripts/confirm-A.md
 M 08-audit/checks/reviews/transcripts/confirm-B.md
 M 08-audit/checks/reviews/transcripts/confirm-D.md
 M 08-audit/checks/reviews/transcripts/confirm-HGb.md
 M 08-audit/checks/reviews/transcripts/confirm-HI.md
 M 08-audit/checks/reviews/transcripts/confirm-core.md
 M 08-audit/findings.jsonl
 M 08-audit/gate-tests/b1/test_b1_no_publish.py
 M 08-audit/gate-tests/b3/test_b3_carrier_result.py
 M 08-audit/judge-runs/dropped.jsonl
 M 08-audit/reviews/P03-fixes.md
 M 08-audit/reviews/P04-fixes.md
 M README.md
 M data/_rehearsal/reviews.jsonl
 M data/_rehearsal/runs.jsonl
 M data/assets.jsonl
 M data/creators.jsonl
 M data/hooks.jsonl
 M data/ideas.jsonl
 M data/judgements.jsonl
 M data/keywords.jsonl
 M data/outliers.jsonl
 M data/runs.jsonl
 M data/signals.jsonl
 M data/trends.jsonl
 M data/watchlist-approval-request.json
?? 03-pipelines/cut/provenance.py
?? 03-pipelines/product/claimcheck.py
?? 07-outputs/acceptance-01/day01/v1/blocks.json
?? 07-outputs/acceptance-01/day01/v1/render.json
?? 07-outputs/acceptance-01/day01/v2/blocks.json
?? 07-outputs/acceptance-01/day01/v2/render.json
?? 07-outputs/acceptance-01/day01/v3/blocks.json
?? 07-outputs/acceptance-01/day01/v3/render.json
?? 07-outputs/acceptance-01/product/claimcheck.json
?? 07-outputs/acceptance-01/product/v2/claimcheck.json
?? 07-outputs/acceptance-01/week/rights.json
?? 08-audit/checks/reviews/transcripts/confirm-A.exit
?? 08-audit/checks/reviews/transcripts/confirm-B.exit
?? 08-audit/checks/reviews/transcripts/confirm-C.exit
?? 08-audit/checks/reviews/transcripts/confirm-C.md
?? 08-audit/checks/reviews/transcripts/confirm-D.exit
?? 08-audit/checks/reviews/transcripts/confirm-E.exit
?? 08-audit/checks/reviews/transcripts/confirm-E.md
?? 08-audit/checks/reviews/transcripts/confirm-FG.exit
?? 08-audit/checks/reviews/transcripts/confirm-FG.md
?? 08-audit/checks/reviews/transcripts/confirm-HGa.exit
?? 08-audit/checks/reviews/transcripts/confirm-HGa.md
?? 08-audit/checks/reviews/transcripts/confirm-HGb.exit
?? 08-audit/checks/reviews/transcripts/confirm-HI.exit
?? 08-audit/checks/reviews/transcripts/confirm-JK.exit
?? 08-audit/checks/reviews/transcripts/confirm-JK.md
?? 08-audit/checks/reviews/transcripts/confirm-core.exit
?? 08-audit/checks/reviews/transcripts/r2-A.md
?? 08-audit/checks/reviews/transcripts/r2-B.md
?? 08-audit/checks/reviews/transcripts/r2-C.md
?? 08-audit/checks/reviews/transcripts/r2-D.md
?? 08-audit/checks/reviews/transcripts/r2-E.md
?? 08-audit/checks/reviews/transcripts/r2-FG.md
?? 08-audit/checks/reviews/transcripts/r2-HGa.md
?? 08-audit/checks/reviews/transcripts/r2-HGb.md
?? 08-audit/checks/reviews/transcripts/r2-HI.md
?? 08-audit/checks/reviews/transcripts/r2-JK.md
?? 08-audit/checks/reviews/transcripts/r2-core.md
?? 08-audit/judge-runs/calibration-aeo-20261119T215653-1/
?? 08-audit/judge-runs/calibration-aeo-20261119T220536-2/
?? 08-audit/judge-runs/calibration-aeo-20261119T221313-3/
?? 08-audit/judge-runs/calibration-digest-20261119T222018-1/
?? 08-audit/judge-runs/probe-20261119T215500/
?? 08-audit/reviews/FIXLOOP.md
?? 08-audit/reviews/P11R-fixes.md

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c '
import importlib.util, json, sys
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0, str(Path(\"03-pipelines\").resolve()))
from _lib.hashing import sha256_file, sha256_json
from _lib import manifest
def load(n):
    s=importlib.util.spec_from_file_location(n, Path(\"08-audit/checks\")/(n+\".py\"))
    m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
a3, a4 = load(\"A3\"), load(\"A4\")
root=Path.cwd()
body={\"run_id\":\"test\",\"pipeline\":\"test\",\"inputs\":[], \"outputs\":[{\"path\":\"README.md\",\"sha256\":sha256_file(\"README.md\")}],
      \"models\":[None],\"higgsfield\":[{}],\"prompt_versions\":{\"test\":None},\"tools\":{\"ffmpeg\":None},
      \"ai_generated\":True,\"rights\":{\"inputs\":[\"own\"],\"source\":\"own\",\"licence\":\"own\",\"scope\":\"test\",\"ai_disclosure\":\"generated\"}}
body[\"content_digest\"]=sha256_json(body)
with patch.object(Path,\"read_text\",return_value=json.dumps(body)):
    rep=manifest.verify(root/\"manifest.json\")
print(\"A3 malformed metadata:\", {\"field_errors\":a3._fields(body),\"pipeline_verify\":rep.as_dict()})
orig_exists=Path.exists
parent=root/\"07-outputs/acceptance-01/product\"
with patch.object(Path,\"exists\",lambda p: False if p==parent/\"manifest.json\" else orig_exists(p)):
    runs=a3._run_dirs(root/\"07-outputs/acceptance-01\")
print(\"A3 missing parent manifest:\", {\"loose_outputs\":[p.name for p in parent.iterdir() if p.is_file()][:5], \"parent_is_required\":parent in runs,\"v2_is_required\":parent/\"v2\" in runs})
req,_=a4._spec_map(Path(\"01-plan/SPEC.md\").read_text())
print(\"A4 map loses directory type:\", \"06-templates/video/product-v1\" in req, \"06-templates/video/product-v1/\" in req)
entries=[{\"id\":\"asset-one\",\"sha256\":\"a\"*64},{\"id\":\"asset-two\",\"sha256\":\"b\"*64}]
readme=\"assets/INDEX.json\\nasset-one \"+\"b\"*64+\"\\nasset-two \"+\"a\"*64
no_readme=[a.get(\"id\") for a in entries if str(a.get(\"id\")) not in readme or str(a.get(\"sha256\")) not in readme]
print(\"A4 swapped README hashes:\",{\"no_readme\":no_readme})
print(\"A4 unindexed generated PNG included:\",\".png\" in a4.AV)
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
A3 malformed metadata: {'field_errors': [], 'pipeline_verify': {'ok': True, 'checked': 1, 'problems': []}}
A3 missing parent manifest: {'loose_outputs': ['scenes.json', 'claimcheck.json', 'fidelity.md', 'HUMAN-needed.json', 'jev.json'], 'parent_is_required': False, 'v2_is_required': True}
A4 map loses directory type: True False
A4 swapped README hashes: {'no_readme': []}
A4 unindexed generated PNG included: False

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c '
import importlib.util,json,sys
from pathlib import Path
from unittest.mock import patch
from types import SimpleNamespace
sys.path.insert(0,str(Path(\"03-pipelines\").resolve()))
from _lib import manifest
from _lib.hashing import sha256_file,sha256_bytes,sha256_json
s=importlib.util.spec_from_file_location(\"A3\", \"08-audit/checks/A3.py\")
a3=importlib.util.module_from_spec(s);s.loader.exec_module(a3)
body={\"run_id\":\"test\",\"pipeline\":\"test\",\"inputs\":[],
\"outputs\":[{\"path\":\"README.md\",\"sha256\":sha256_file(\"README.md\"),\"role\":\"main\"},
{\"path\":\"README.md\",\"sha256\":sha256_file(\"README.md\"),\"role\":\"review\"}],
\"models\":[],\"higgsfield\":[],\"prompt_versions\":{},\"tools\":{},\"ai_generated\":False,
\"rights\":{\"inputs\":[\"own\"],\"source\":\"own\",\"licence\":\"own\",\"scope\":\"test\",\"ai_disclosure\":\"none\"}}
body[\"content_digest\"]=sha256_json(body)
root=Path.cwd()
with patch.object(Path,\"read_text\",return_value=json.dumps(body)):
    before=manifest.verify(root/\"manifest.json\")
    with patch.object(manifest,\"sha256_file\",return_value=sha256_bytes(Path(\"README.md\").read_bytes()+b\" \")):
        after=manifest.verify(root/\"manifest.json\")
named=[p for p in after.problems if p.get(\"path\")==\"README.md\" and p.get(\"problem\")==\"sha256 mismatch\"]
print(\"A3 duplicate output role references:\",{\"before_ok\":before.ok,\"after_ok\":after.ok,\"problems\":len(after.problems),\"named\":len(named),\"planted_predicate\":before.ok and not after.ok and len(after.problems)==1 and len(named)==1})

src=root/\"07-outputs/acceptance-01/example/manifest.json\"
class C:
    root=root
    def json(self,p,default=None): return {\"outputs\":[{\"path\":\"../shared.txt\"}]}
    def rel(self,p): return str(p.relative_to(root))
orig_file=Path.is_file
with patch.object(a3.checklib,\"tempdir\",return_value=Path(\"/tmp/a3-readonly-probe\")), patch.object(a3.checklib,\"rmtree\"), patch.object(Path,\"mkdir\"), patch.object(Path,\"is_file\",return_value=True):
    print(\"A3 valid external relative output:\",a3._planted(C(),[src]))
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
A3 duplicate output role references: {'before_ok': True, 'after_ok': False, 'problems': 2, 'named': 2, 'planted_predicate': False}
A3 valid external relative output: ('a file edited after the run fails the manifest and is named', False, 'no output inside the pack to edit')

codex
The checks accept several bad inputs, including null manifest metadata, an omitted parent manifest beside a version folder, and swapped README hashes. I also reproduced two false failures in the planted edit test: duplicate output references and valid `../` output paths.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'import json; from pathlib import Path; targets={f\"08-audit/checks/A{i}.py\" for i in range(1,5)}; rows=[json.loads(s) for s in Path(\"08-audit/findings.jsonl\").read_text().splitlines() if s.strip()]; print(\"Tracked/open for target files:\"); [print(x.get(\"id\"),x.get(\"file\"),x.get(\"status\"),x.get(\"title\")) for x in rows if x.get(\"file\") in targets and x.get(\"status\") in (\"open\",\"tracked\")]; print(\"Known fixed IDs:\"); [print(x[\"id\"], x[\"status\"]) for x in rows if x.get(\"file\") in targets]' " in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "command -v npx; command -v npm; python3 -B -c 'import os; print(\"npm cache explicitly isolated:\", any(n.lower()==\"npm_config_cache\" and str(v).startswith((\"/tmp/\",\"/private/tmp/\")) for n,v in os.environ.items())); print(\"bytecode disabled for subprocesses:\", bool(os.environ.get(\"PYTHONDONTWRITEBYTECODE\")))'; rg -n 'cache:|\\.npm|npxCache' /opt/homebrew/lib/node_modules/npm/lib/commands/exec.js /opt/homebrew/lib/node_modules/npm/node_modules/@npmcli/config/lib/definitions/definitions.js /opt/homebrew/lib/node_modules/npm/node_modules/libnpmexec/lib/index.js" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
Tracked/open for target files:
Known fixed IDs:
P13-A1-1 fixed
P13-A1-2 fixed
P13-A1-3 fixed
P13-A1-4 fixed
P13-A1-5 fixed
P13-A2-1 fixed
P13-A2-2 fixed
P13-A2-3 fixed
P13-A2-4 fixed
P13-A2-5 fixed
P13-A2-6 fixed
P13-A2-7 fixed
P13-A3-1 fixed
P13-A3-2 fixed
P13-A3-3 fixed
P13-A3-4 fixed
P13-A3-5 fixed
P13-A3-6 fixed
P13-A3-7 fixed
P13-A4-1 fixed
P13-A4-2 fixed
P13-A4-3 fixed
P13-A4-4 fixed
P13-A4-5 fixed
P13-A4-6 fixed

 succeeded in 0ms:
/Users/zero-suminc./.local/share/mise/shims/npx
/Users/zero-suminc./.local/share/mise/shims/npm
npm cache explicitly isolated: False
bytecode disabled for subprocesses: False
/opt/homebrew/lib/node_modules/npm/node_modules/libnpmexec/lib/index.js:23:// spec.raw so we don't have to fetch again when we check npxCache
/opt/homebrew/lib/node_modules/npm/node_modules/libnpmexec/lib/index.js:246:    const { npxCache } = flatOptions
/opt/homebrew/lib/node_modules/npm/node_modules/libnpmexec/lib/index.js:247:    if (!npxCache) {
/opt/homebrew/lib/node_modules/npm/node_modules/libnpmexec/lib/index.js:248:      throw new Error('Must provide a valid npxCache path')
/opt/homebrew/lib/node_modules/npm/node_modules/libnpmexec/lib/index.js:262:    const installDir = resolve(npxCache, hash)
/opt/homebrew/lib/node_modules/npm/node_modules/libnpmexec/lib/index.js:278:        // Manifest is not in npxCache, we need to install it there
/opt/homebrew/lib/node_modules/npm/lib/commands/exec.js:40:        `in workspace ${this.npm.chalk.green(name)} at location:\n${this.npm.chalk.dim(path)}`
/opt/homebrew/lib/node_modules/npm/lib/commands/exec.js:46:    let localBin = this.npm.localBin
/opt/homebrew/lib/node_modules/npm/lib/commands/exec.js:47:    let pkgPath = this.npm.localPrefix
/opt/homebrew/lib/node_modules/npm/lib/commands/exec.js:60:    const call = this.npm.config.get('call')
/opt/homebrew/lib/node_modules/npm/lib/commands/exec.js:67:    } = this.npm
/opt/homebrew/lib/node_modules/npm/lib/commands/exec.js:68:    const scriptShell = this.npm.config.get('script-shell') || undefined
/opt/homebrew/lib/node_modules/npm/lib/commands/exec.js:69:    const packages = this.npm.config.get('package')
/opt/homebrew/lib/node_modules/npm/lib/commands/exec.js:70:    const yes = this.npm.config.get('yes')
/opt/homebrew/lib/node_modules/npm/lib/commands/exec.js:73:    if (this.npm.localPrefix !== this.npm.globalPrefix) {
/opt/homebrew/lib/node_modules/npm/lib/commands/exec.js:81:    // Resolve the install-script policy from the user/global .npmrc layer
/opt/homebrew/lib/node_modules/npm/lib/commands/exec.js:84:    const { policy: allowScriptsPolicy } = await resolveAllowScripts(this.npm, {
/opt/homebrew/lib/node_modules/npm/lib/commands/exec.js:108:      path: this.npm.localPrefix,
/opt/homebrew/lib/node_modules/npm/node_modules/@npmcli/config/lib/definitions/definitions.js:85:const cacheExtra = isWindows ? 'npm-cache' : '.npm'
/opt/homebrew/lib/node_modules/npm/node_modules/@npmcli/config/lib/definitions/definitions.js:120:// const opts = { ...npm.flatOptions, foo: 'bar' }, but we can maybe
/opt/homebrew/lib/node_modules/npm/node_modules/@npmcli/config/lib/definitions/definitions.js:148:    the ~/.npmrc file by running \`npm login\`.
/opt/homebrew/lib/node_modules/npm/node_modules/@npmcli/config/lib/definitions/definitions.js:271:      configure it in \`.npmrc\`. Passing \`--allow-scripts\` on the command
/opt/homebrew/lib/node_modules/npm/node_modules/@npmcli/config/lib/definitions/definitions.js:420:  cache: new Definition('cache', {
/opt/homebrew/lib/node_modules/npm/node_modules/@npmcli/config/lib/definitions/definitions.js:423:      Windows: \`%LocalAppData%\\npm-cache\`, Posix: \`~/.npm\`
/opt/homebrew/lib/node_modules/npm/node_modules/@npmcli/config/lib/definitions/definitions.js:431:      flatOptions.npxCache = join(obj.cache, '_npx')
/opt/homebrew/lib/node_modules/npm/node_modules/@npmcli/config/lib/definitions/definitions.js:1097:    default: '~/.npm-init.js',
/opt/homebrew/lib/node_modules/npm/node_modules/@npmcli/config/lib/definitions/definitions.js:1132:  // these "aliases" are historically supported in .npmrc files, unfortunately
/opt/homebrew/lib/node_modules/npm/node_modules/@npmcli/config/lib/definitions/definitions.js:1174:    default: '~/.npm-init.js',
/opt/homebrew/lib/node_modules/npm/node_modules/@npmcli/config/lib/definitions/definitions.js:1485:       \`min-release-age\` in your \`.npmrc\` is preserved when npm internally
/opt/homebrew/lib/node_modules/npm/node_modules/@npmcli/config/lib/definitions/definitions.js:1537:      // The config layer always resolves this to an array (nopt and .npmrc both
/opt/homebrew/lib/node_modules/npm/node_modules/@npmcli/config/lib/definitions/definitions.js:1932:    default: 'https://registry.npmjs.org/',
/opt/homebrew/lib/node_modules/npm/node_modules/@npmcli/config/lib/definitions/definitions.js:1948:      registry (https://registry.npmjs.org) to the configured registry. If set to
/opt/homebrew/lib/node_modules/npm/node_modules/@npmcli/config/lib/definitions/definitions.js:1952:      You may also specify a bare hostname (e.g., "registry.npmjs.org") to only
/opt/homebrew/lib/node_modules/npm/node_modules/@npmcli/config/lib/definitions/definitions.js:2460:      line: \`cat ~/.npm/_logs/*-timing.json | npm exec -- json -g\`.
/opt/homebrew/lib/node_modules/npm/node_modules/@npmcli/config/lib/definitions/definitions.js:2590:      process.env.npm_config_user_agent = flatOptions.userAgent
/opt/homebrew/lib/node_modules/npm/node_modules/@npmcli/config/lib/definitions/definitions.js:2594:    default: '~/.npmrc',

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c '
import importlib.util,json,sys,hashlib
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0,str(Path(\"03-pipelines\").resolve()))
from _lib import assets
from verify.ctx import Ctx,Shared,Cmd
s=importlib.util.spec_from_file_location(\"A4\",\"08-audit/checks/A4.py\")
a4=importlib.util.module_from_spec(s);s.loader.exec_module(a4)
real=Path.cwd()
docs={p:(real/p).read_bytes() for p in [\"01-plan/SPEC.md\",\"02-stack/STACK.md\",\"02-stack/versions.lock.json\",\"04-agents/ROUTING.md\",\"04-agents/routing.json\"]}
root=Path(\"/tmp/a4-virtual-only\")
fs={}
dirs={root}
def add_dir(p):
    p=Path(p)
    while p"'!=p.parent:
        dirs.add(p)
        if p==root: break
        p=p.parent
def add_file(rel,b):
    p=root/rel;fs[p]=b;add_dir(p.parent)
req,_=a4._spec_map(docs["01-plan/SPEC.md"].decode())
for rel in req:
    if "." in Path(rel).name: add_file(rel,b"")
    else: add_dir(root/rel)
for rel in ["08-audit/gate-tests","08-audit/judge-runs","data/_rehearsal"]:
    add_dir(root/rel)
for rel,b in docs.items():add_file(rel,b)
h=lambda b:hashlib.sha256(b).hexdigest()
items=[{"id":"asset-one","path":"assets/generated/one.mp4","sha256":h(b"one")},{"id":"asset-two","path":"assets/generated/two.mp4","sha256":h(b"two")}]
add_file("assets/generated/one.mp4",b"one")
add_file("assets/generated/two.mp4",b"two")
add_file("assets/generated/unindexed.png",b"PNG-unindexed")
add_file("assets/INDEX.json",json.dumps({"assets":items}).encode())
add_file("README.md",("assets/INDEX.json 07-outputs 08-audit verify'"\\nasset-one \"+items[1][\"sha256\"]+\"\\nasset-two \"+items[0][\"sha256\"]).encode())
bad_dir=root/\"06-templates/video/product-v1\"
dirs.discard(bad_dir)
fs[bad_dir]=b\"I am a file, not the required directory\"
class Context(Ctx):
    def engine(self,*args,**kw):
        assert args==(\"assets\",\"verify\"),args
        rep=assets.verify_index(self.root)
        return Cmd([],0,json.dumps(rep),0)
def rglob(p,pattern):
    return iter(sorted(q for q in set(fs)|dirs if q"'!=p and q.is_relative_to(p)))
shared=Shared(root,"test")
cx=Context(shared,"A4")
try:
    with patch.object(Path,"exists",lambda p:p in fs or p in dirs), patch.object(Path,"is_file",lambda p:p in fs), patch.object(Path,"is_dir",lambda p:p in dirs), patch.object(Path,"read_bytes",lambda p:fs[p]), patch.object(Path,"read_text",lambda p,**kw:fs[p].decode()), patch.object(Path,"rglob",rglob), patch.object(a4,"_ignore_parts",return_value=[("unchanged ignore checks",True,"isolated")]), patch.object(Ctx,"sha",lambda self,p:h(fs[self.path(p)])), patch.object(assets,"sha256_file",lambda p:h(fs[p])):
        res=a4.run(cx)
    print("A4 with required directory replaced by file, unindexed generated PNG, swapped README hashes:",{"passed":res["passed"],"failing_parts":[p for p in res["parts"] if not p["ok"]]})
finally:shared.close()
'"'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
A4 with required directory replaced by file, unindexed generated PNG, swapped README hashes: {'passed': False, 'failing_parts': [{'name': 'every indexed asset file is present and re-hashes to its SHA-256', 'ok': False, 'detail': 'asset-one: file missing; asset-two: file missing'}, {'name': 'every video and audio file in assets/generated and assets/audio, and every still, is indexed', 'ok': False, 'detail': "2 not indexed: ['assets/generated/one.mp4', 'assets/generated/two.mp4']"}, {'name': 'engine assets verify agrees: every indexed file hashes right, none missing', 'ok': False, 'detail': 'verified 0 of 2, missing 2'}]}

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c '
import importlib.util,json,sys,hashlib
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0,str(Path(\"03-pipelines\").resolve()))
from _lib import assets
from verify.ctx import Ctx,Shared,Cmd
s=importlib.util.spec_from_file_location(\"A4\",\"08-audit/checks/A4.py\")
a4=importlib.util.module_from_spec(s);s.loader.exec_module(a4)
real=Path.cwd()
names=[\"01-plan/SPEC.md\",\"02-stack/STACK.md\",\"02-stack/versions.lock.json\",\"04-agents/ROUTING.md\",\"04-agents/routing.json\"]
docs={p:(real/p).read_bytes() for p in names}
root=Path(\"/tmp/a4-virtual-only\").resolve()
fs={}; dirs={root}
def add_dir(p):
    while p"'!=p.parent:
        dirs.add(p)
        if p==root: break
        p=p.parent
def add_file(rel,b):
    p=root/rel;fs[p]=b;add_dir(p.parent)
req,_=a4._spec_map(docs["01-plan/SPEC.md"].decode())
for rel in req:
    if "." in Path(rel).name: add_file(rel,b"")
    else: add_dir(root/rel)
for rel in ["08-audit/gate-tests","08-audit/judge-runs","data/_rehearsal"]:
    add_dir(root/rel)
for rel,b in docs.items():add_file(rel,b)
h=lambda b:hashlib.sha256(b).hexdigest()
items=[{"id":"asset-one","path":"assets/generated/one.mp4","sha256":h(b"one")},{"id":"asset-two","path":"assets/generated/two.mp4","sha256":h(b"two")}]
add_file("assets/generated/one.mp4",b"one");add_file("assets/generated/two.mp4",b"two")
add_file("assets/generated/unindexed.png",b"PNG-unindexed")
add_file("assets/INDEX.json",json.dumps({"assets":items}).encode())
add_file("README.md",("assets/INDEX.json 07-outputs 08-audit verify'"\\nasset-one \"+items[1][\"sha256\"]+\"\\nasset-two \"+items[0][\"sha256\"]).encode())
bad_dir=root/\"06-templates/video/product-v1\";dirs.discard(bad_dir);fs[bad_dir]=b\"regular file\"
class Context(Ctx):
    def engine(self,*args,**kw):
        assert args==(\"assets\",\"verify\"),args
        return Cmd([],0,json.dumps(assets.verify_index(self.root)),0)
def rglob(p,pattern):
    return iter(sorted(q for q in set(fs)|dirs if q"'!=p and q.is_relative_to(p)))
shared=Shared(root,"test");cx=Context(shared,"A4")
try:
    with patch.object(Path,"exists",lambda p:p in fs or p in dirs), patch.object(Path,"is_file",lambda p:p in fs), patch.object(Path,"is_dir",lambda p:p in dirs), patch.object(Path,"read_bytes",lambda p:fs[p]), patch.object(Path,"read_text",lambda p,**kw:fs[p].decode()), patch.object(Path,"rglob",rglob), patch.object(a4,"_ignore_parts",return_value=[("unchanged ignore checks",True,"isolated")]), patch.object(Ctx,"sha",lambda self,p:h(fs[self.path(p)])), patch.object(assets,"sha256_file",lambda p:h(fs[p])):
        res=a4.run(cx)
    print("A4 with file replacing directory, unindexed generated PNG, swapped README hashes:",{"passed":res["passed"],"failing_parts":[p for p in res["parts"] if not p["ok"]]})
finally:shared.close()
'"'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
A4 with file replacing directory, unindexed generated PNG, swapped README hashes: {'passed': True, 'failing_parts': []}

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c '
import json,sys
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0,str(Path(\"03-pipelines\").resolve()))
from _lib.manifest import ManifestBuilder, verify, rights_line
root=Path.cwd()
pack=root/\"07-outputs/acceptance-01/example\"
b=ManifestBuilder(\"test\",pack,rights=rights_line(inputs=[\"own\"],source=\"own\",licence=\"own\",scope=\"internal\"))
b.add_output(root/\"README.md\")
d=b.build()
with patch.object(Path,\"read_text\",return_value=json.dumps(d)):
    result=verify(pack/\"manifest.json\")
print(\"ManifestBuilder accepts outside-pack output:\",{\"output\":d[\"outputs\"][0][\"path\"],\"valid_manifest\":result.ok,\"problems\":result.problems})
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
ManifestBuilder accepts outside-pack output: {'output': '../../../README.md', 'valid_manifest': True, 'problems': []}

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'shasum -a 256 08-audit/checks/A1.py; shasum -a 256 08-audit/checks/A2.py; shasum -a 256 08-audit/checks/A3.py; shasum -a 256 08-audit/checks/A4.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
786311111d9efd8fa40c673c46cb026663d1410374d72eeef8b4e82dc111cbe2  08-audit/checks/A1.py
05920ba09a9419328a1872f3ded179efc13ef03e4e51f667a7c48446c4de3487  08-audit/checks/A2.py
07ae130b8c8e7ccb84a4ec59e2dc505d8e0a00f4ec41b75ecd76248b43cc0875  08-audit/checks/A3.py
1266fb188c1e6c75a4d222105337d181fef0cf6d3b6528d563add60fce630ca9  08-audit/checks/A4.py

codex
- WARN [08-audit/checks/A1.py:18]: With default npm settings and a cold cache, `npx --yes` installs under `~/.npm`, outside the temporary directory. Fix: isolate npm’s cache in a temporary directory for every invocation, including doctor.
- BLOCK [08-audit/checks/A3.py:23]: P13-A3-1 remains incomplete: deleting `product/manifest.json` while retaining `product/v2/` hides the parent run despite its loose outputs. Fix: classify a parent as a container only when it contains exclusively version directories.
- BLOCK [08-audit/checks/A3.py:34]: P13-A3-3 remains incomplete: `models=[null]`, `higgsfield=[{}]`, `tools={"ffmpeg":null}` and null prompt-version values pass validation after recomputing the digest. Fix: validate the required fields and values within metadata entries.
- BLOCK [08-audit/checks/A3.py:135]: A valid manifest whose outputs all use `../` paths fails the planted test because no eligible victim remains, although ManifestBuilder and manifest verification accept those paths. Fix: safely copy an eligible referenced output into the temporary mirror regardless of its original relative depth.
- BLOCK [08-audit/checks/A3.py:164]: Listing one output twice with different roles produces two correct hash-mismatch reports after mutation, falsely failing the exactly-one-problem requirement. Fix: accept nonempty reports containing only hash mismatches for the edited file.
- BLOCK [08-audit/checks/A4.py:76]: Replacing `06-templates/video/product-v1/` with a regular file passes because required paths are checked only with `exists()`. Fix: preserve and verify each required path’s file or directory type.
- BLOCK [08-audit/checks/A4.py:102]: P13-A4-2 remains incomplete: an unindexed `assets/generated/new.png` is skipped because generated assets are scanned only for audio/video extensions. Fix: include generated images and every other asset category required by the index.
- BLOCK [08-audit/checks/A4.py:121]: Swapping two assets’ hashes in README passes because IDs and hashes are searched independently, accepting incorrect mappings. Fix: verify each asset ID together with its corresponding SHA-256.

TOKEN 08-audit/checks/A1.py@786311111d9efd8f
TOKEN 08-audit/checks/A2.py@05920ba09a941932
TOKEN 08-audit/checks/A3.py@07ae130b8c8e7ccb
TOKEN 08-audit/checks/A4.py@1266fb188c1e6c75
VERDICT: FINDINGS
hook: Stop
hook: Stop Completed
tokens used
130,690
- WARN [08-audit/checks/A1.py:18]: With default npm settings and a cold cache, `npx --yes` installs under `~/.npm`, outside the temporary directory. Fix: isolate npm’s cache in a temporary directory for every invocation, including doctor.
- BLOCK [08-audit/checks/A3.py:23]: P13-A3-1 remains incomplete: deleting `product/manifest.json` while retaining `product/v2/` hides the parent run despite its loose outputs. Fix: classify a parent as a container only when it contains exclusively version directories.
- BLOCK [08-audit/checks/A3.py:34]: P13-A3-3 remains incomplete: `models=[null]`, `higgsfield=[{}]`, `tools={"ffmpeg":null}` and null prompt-version values pass validation after recomputing the digest. Fix: validate the required fields and values within metadata entries.
- BLOCK [08-audit/checks/A3.py:135]: A valid manifest whose outputs all use `../` paths fails the planted test because no eligible victim remains, although ManifestBuilder and manifest verification accept those paths. Fix: safely copy an eligible referenced output into the temporary mirror regardless of its original relative depth.
- BLOCK [08-audit/checks/A3.py:164]: Listing one output twice with different roles produces two correct hash-mismatch reports after mutation, falsely failing the exactly-one-problem requirement. Fix: accept nonempty reports containing only hash mismatches for the edited file.
- BLOCK [08-audit/checks/A4.py:76]: Replacing `06-templates/video/product-v1/` with a regular file passes because required paths are checked only with `exists()`. Fix: preserve and verify each required path’s file or directory type.
- BLOCK [08-audit/checks/A4.py:102]: P13-A4-2 remains incomplete: an unindexed `assets/generated/new.png` is skipped because generated assets are scanned only for audio/video extensions. Fix: include generated images and every other asset category required by the index.
- BLOCK [08-audit/checks/A4.py:121]: Swapping two assets’ hashes in README passes because IDs and hashes are searched independently, accepting incorrect mappings. Fix: verify each asset ID together with its corresponding SHA-256.

TOKEN 08-audit/checks/A1.py@786311111d9efd8f
TOKEN 08-audit/checks/A2.py@05920ba09a941932
TOKEN 08-audit/checks/A3.py@07ae130b8c8e7ccb
TOKEN 08-audit/checks/A4.py@1266fb188c1e6c75
VERDICT: FINDINGS

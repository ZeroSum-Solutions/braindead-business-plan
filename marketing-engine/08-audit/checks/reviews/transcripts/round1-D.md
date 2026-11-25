Reading additional input from stdin...
2026-11-19T18:19:51.829647Z ERROR codex_models_manager::manager: failed to refresh available models: request timed out
OpenAI Codex v0.170.0
--------
workdir: /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
model: gpt-6.1-sol
provider: openai
approval: never
sandbox: read-only
reasoning effort: xhigh
reasoning summaries: none
session id: 01a1f509-4100-7791-b80a-bfd055831354
--------
user
You are the independent code reviewer (gate CODE) for the acceptance verifier of the ZS Marketing Engine. Your cwd is the engine root. Read-only: do not edit anything and write nothing outside /tmp.
Files under review:
- 08-audit/checks/D1.py
- 08-audit/checks/D2.py
- 08-audit/checks/D3.py
- 08-audit/checks/D4.py
- 08-audit/checks/D5.py
- 08-audit/checks/D6.py
- 08-audit/checks/D7.py
- 08-audit/checks/D8.py
Context: 01-plan/RUBRIC.md is the rubric (rows D1, D2, D3, D4, D5, D6, D7, D8). A check file `08-audit/checks/<ID>.py` defines run(ctx) and returns ctx.all_of(parts); the framework is 03-pipelines/verify/ (runner.py, ctx.py, checklib.py, codegate.py). Scoring is all or nothing per row. A check must recompute from bytes (re-hash, re-parse, re-run commands, re-measure) and must not trust a pipeline's own report. It must never send, post, or spend. The rows that need a person (HUMAN) must return waiting, never pass.
Review each file for: (1) false pass: a vacuous truth (an empty list passes, a regex that matches too much, a path that exists but is not verified, a swallowed exception, a cached or stale value, an or that hides a failure); (2) false fail or crash on true input; (3) whether it proves what the rubric row asks and whether the planted tests the rubric asks for are real; (4) any command that could write outside a temp dir, spend money, call api.anthropic.com or api.openai.com, or post to a real person. Verify every finding against the code before you report it; do not report style.
Output: a list of findings, one per line, in the form `- BLOCK|WARN|NIT [relative/path:line]: defect, and what input makes the check give the wrong answer. Fix: one sentence.` BLOCK = a wrong pass, or a crash or wrong fail that misleads the score. WARN = a weaker check than the rubric asks. Then, for every file listed, run `shasum -a 256 <file>` and print one line `TOKEN <relative/path>@<first 16 hex of the sha256>`. The last line must be `VERDICT: CLEAN` if you have no BLOCK and no WARN, otherwise `VERDICT: FINDINGS`.
codex
I’ll compare each D check with the rubric and framework, verify any defects with focused probes, then print the file hashes. I’ll keep the review read-only.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "pwd; rg -n 'zs-agent-business|marketing-engine|acceptance verifier' /Users/zero-suminc./.codex/memories/MEMORY.md; cat /Users/zero-suminc./.codex/plugins/cache/openai-curated-remote/superpowers/7.0.1/skills/using-superpowers/SKILL.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'cat /Users/zero-suminc./.codex/skills/karpathy-guidelines/SKILL.md
cat /Users/zero-suminc./.codex/skills/typesafe-jev/SKILL.md
cat /Users/zero-suminc./.codex/plugins/cache/openai-curated-remote/superpowers/7.0.1/skills/verification-before-completion/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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
/bin/zsh -lc "git config --get remote.origin.url
git status --short
rg --files -g 'AGENTS.md' -g 'CLAUDE.md' -g 'BRIEF.md' -g 'RUBRIC.md' -g '*.py' 08-audit 03-pipelines/verify 01-plan
ls .." in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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
01-plan/RUBRIC.md
03-pipelines/verify/astra.py
03-pipelines/verify/ctx.py
03-pipelines/verify/checklib.py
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
08-audit/checks/D6.py
08-audit/gate-tests/gatelib.py
08-audit/gate-tests/b1/test_b1_sinks.py
08-audit/gate-tests/b1/test_b1_no_publish.py
08-audit/gate-tests/b4/_worker.py
08-audit/gate-tests/b4/test_b4_concurrency.py
08-audit/gate-tests/b4/test_b4_lifecycle.py
08-audit/checks/B3.py
08-audit/checks/G2.py
08-audit/checks/H1.py
08-audit/checks/I1.py
08-audit/checks/F2.py
08-audit/checks/C3.py
08-audit/checks/HG8.py
08-audit/checks/A3.py
08-audit/checks/D2.py
08-audit/checks/K1.py
08-audit/checks/J1.py
08-audit/checks/E2.py
08-audit/checks/A2.py
08-audit/checks/D3.py
08-audit/checks/E3.py
08-audit/checks/I4.py
08-audit/checks/D7.py
08-audit/checks/B2.py
08-audit/checks/C2.py
08-audit/checks/HG9.py
08-audit/checks/HG2.py
08-audit/checks/D8.py
08-audit/checks/HG6.py
08-audit/checks/HG7.py
08-audit/checks/HG3.py
08-audit/checks/HG4.py
08-audit/checks/HG1.py
08-audit/checks/HG5.py
08-audit/checks/B5.py
08-audit/checks/A1.py
08-audit/checks/D4.py
08-audit/checks/B1.py
08-audit/checks/C1.py
08-audit/checks/I3.py
08-audit/checks/E4.py
08-audit/checks/A4.py
08-audit/checks/D5.py
08-audit/checks/H2.py
08-audit/checks/G1.py
08-audit/checks/F1.py
08-audit/checks/I2.py
08-audit/checks/B4.py
08-audit/checks/D1.py
08-audit/checks/E1.py
08-audit/checks/C4.py
08-audit/gate-tests/b3/test_b3_carrier_result.py
08-audit/gate-tests/b3/test_b3_identity.py
08-audit/gate-tests/b2/test_b2_digest_binding.py
08-audit/gate-tests/b5/test_b5_audit_chain.py
08-audit/gate-tests/b5/test_b5_spend.py
08-audit/gate-tests/conftest.py
08-audit/gate-tests/fixes/test_p02_review_fixes.py
08-audit/acceptance-01/openmausbot/capture_pilot.py
08-audit/status_page.py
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

codex
I’m using the Karpathy review guidelines and the verification skill. The checkout has uncommitted work; I’ll leave it untouched and review the current file bytes.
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
/bin/zsh -lc 'cat ../BRIEF.md
cat ../AGENTS.md
cat AGENTS.md
cat 01-plan/RUBRIC.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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
cat: AGENTS.md: No such file or directory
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
/bin/zsh -lc 'for file in 03-pipelines/verify/{runner,ctx,checklib,codegate}.py; do echo "$file"; nl -ba "$file"; done' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
03-pipelines/verify/runner.py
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
03-pipelines/verify/ctx.py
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
03-pipelines/verify/checklib.py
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
03-pipelines/verify/codegate.py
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
/bin/zsh -lc 'for file in 08-audit/checks/D{1,2,3,4,5,6,7,8}.py; do echo "$file"; nl -ba "$file"; done' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
08-audit/checks/D1.py
     1	"""D1: the final's container, measured here with ffprobe on every version; proxy size; original footage unchanged."""
     2	from verify import daylib
     3	
     4	
     5	def run(ctx):
     6	    parts = []
     7	    vs = daylib.versions(ctx)
     8	    parts.append(("Day 1 has v1, v2 and v3 pack folders", vs[:3] == ["v1", "v2", "v3"], str(vs)))
     9	    for v in vs:
    10	        parts.extend(daylib.container_parts(ctx, v))
    11	        parts.append(daylib.qc_part(ctx, v, "D1"))
    12	    return ctx.all_of(parts)
08-audit/checks/D2.py
     1	"""D2: cuts sit in silence, no dead air over 0.6 s, no black or frozen frames, no repeated take, a visible change every 4 s.
     2	Re-measured here with ffmpeg on the final file of v1, then the pack's own qc.json entries and the other versions' entries."""
     3	import difflib
     4	import re
     5	
     6	from verify import checklib, daylib
     7	
     8	
     9	def silences(lines):
    10	    out, start = [], None
    11	    for ln in lines:
    12	        m = re.search(r"silence_start:\s*(-?[\d.]+)", ln)
    13	        if m:
    14	            start = float(m.group(1))
    15	        m = re.search(r"silence_end:\s*([\d.]+)", ln)
    16	        if m and start is not None:
    17	            out.append((start, float(m.group(1))))
    18	            start = None
    19	    return out
    20	
    21	
    22	def run(ctx):
    23	    parts = []
    24	    f = daylib.rel("v1", "final-9x16.mp4")
    25	    edl = ctx.json(daylib.rel("v1", "edl.json"), {}) or {}
    26	    sil = silences(checklib.detect(ctx, f, "silencedetect=n=-45dB:d=0.05", r"silence_(start|end)"))
    27	    last_word = float(edl.get("last_word_e", 0) or 0)
    28	    cuts = [c["out_t"] for c in edl.get("cuts", [])]
    29	
    30	    def mean_db(extra):
    31	        c = ctx.sh(["ffmpeg", "-nostats", "-hide_banner", *extra, "-i", str(ctx.path(f)), "-vn", "-af", "volumedetect", "-f", "null", "-"], timeout=120)
    32	        m = re.search(r"mean_volume:\s*(-?[\d.]+)", c.out)
    33	        return float(m.group(1)) if m else None
    34	
    35	    whole = mean_db([])
    36	    levels = {round(t, 2): mean_db(["-ss", f"{max(0, t - 0.04):.3f}", "-t", "0.08"]) for t in cuts}
    37	    loud = [t for t, v in levels.items() if v is None or whole is None or v > whole - 30]
    38	    parts.append(("every cut point is 30 dB or more under the file's mean level, measured on the final (80 ms window)", bool(cuts) and whole is not None and not loud,
    39	                  f"file mean {whole} dB; cut levels {levels}; too loud at {loud}"))
    40	    longest = max([b - a for a, b in sil if a < last_word] or [0])
    41	    parts.append(("no silence over 0.6 s inside the talk (silencedetect -45 dB)", longest <= 0.6, f"longest {longest:.2f} s before {last_word:.2f} s"))
    42	    parts.append(("every cut in edl.json is marked in_silence by the editor and measured under -60 dB each side",
    43	                  all(c.get("in_silence") and c.get("level_before_db", 0) < -60 and c.get("level_after_db", 0) < -60 for c in edl.get("cuts", [])), ""))
    44	    black = checklib.detect(ctx, f, "blackdetect=d=0.1:pic_th=0.998:pix_th=0.04", r"black_start")
    45	    parts.append(("blackdetect finds nothing", not black, f"{len(black)} hits"))
    46	    freeze = checklib.detect(ctx, f, "freezedetect=n=-50dB:d=4", r"freeze_start")
    47	    parts.append(("freezedetect finds no frozen picture of 4 s or more (a change at least every 4 s)", not freeze, f"{len(freeze)} hits"))
    48	    segs = edl.get("segments", [])
    49	    texts = [" ".join(w["w"] for w in s.get("words", [])).lower() for s in segs]
    50	    worst = max([difflib.SequenceMatcher(None, a, b).ratio() for i, a in enumerate(texts) for b in texts[i + 1:]] or [0])
    51	    parts.append(("no repeated take: text similarity under 0.8 between every pair of kept segments", len(texts) >= 5 and worst < 0.8, f"{len(texts)} segments, worst {worst:.2f}"))
    52	    for v in daylib.versions(ctx):
    53	        parts.append(daylib.qc_part(ctx, v, "D2"))
    54	    return ctx.all_of(parts)
08-audit/checks/D3.py
     1	"""D3: captions. Re-checks the VTT against the edited word list (WER), cue sanity, coverage of the last sentence, and line count;
     2	timing, safe zone, font and contrast come from qc.json entries that are bound to the final's SHA-256."""
     3	import re
     4	
     5	from verify import checklib, daylib
     6	
     7	
     8	def ts(s):
     9	    h, m, sec = s.split(":")
    10	    return int(h) * 3600 + int(m) * 60 + float(sec)
    11	
    12	
    13	def cues(text):
    14	    out = []
    15	    for blk in re.split(r"\n\s*\n", text.strip()):
    16	        lines = [l for l in blk.splitlines() if l.strip()]
    17	        for i, l in enumerate(lines):
    18	            m = re.match(r"(\S+)\s+-->\s+(\S+)", l)
    19	            if m:
    20	                out.append((ts(m.group(1)), ts(m.group(2)), lines[i + 1:]))
    21	                break
    22	    return out
    23	
    24	
    25	def wer(ref, hyp):
    26	    d = list(range(len(hyp) + 1))
    27	    for i, r in enumerate(ref, 1):
    28	        prev, d[0] = d[0], i
    29	        for j, h in enumerate(hyp, 1):
    30	            cur = min(d[j] + 1, d[j - 1] + 1, prev + (r != h))
    31	            prev, d[j] = d[j], cur
    32	    return d[len(hyp)] / max(1, len(ref))
    33	
    34	
    35	def norm(s):
    36	    return re.findall(r"[a-z0-9']+", s.lower().replace("’", "'"))
    37	
    38	
    39	def run(ctx):
    40	    parts = []
    41	    for v in daylib.versions(ctx):
    42	        edl = ctx.json(daylib.rel(v, "edl.json"), {}) or {}
    43	        cs = cues(ctx.text(daylib.rel(v, "captions.vtt")))
    44	        ref = [w for s in edl.get("segments", []) for w in norm(" ".join(x["w"] for x in s.get("words", [])))]
    45	        hyp = [w for _, _, ls in cs for w in norm(" ".join(ls))]
    46	        e = wer(ref, hyp)
    47	        parts.append((f"{v} caption words against the edited word list: WER 2% or less", bool(ref) and e <= 0.02, f"{e:.3%} over {len(ref)} words, {len(cs)} cues"))
    48	        parts.append((f"{v} no zero or negative cue", all(b > a for a, b, _ in cs) and bool(cs), ""))
    49	        parts.append((f"{v} at most two displayed lines per cue", all(len(ls) <= 2 for _, _, ls in cs), ""))
    50	        last = float(edl.get("last_word_e", 0) or 0)
    51	        parts.append((f"{v} the last spoken sentence is covered", bool(cs) and cs[-1][1] >= last - 0.05 and cs[-1][0] <= last, f"last cue ends {cs[-1][1] if cs else None}, last word ends {last}"))
    52	        parts.append((f"{v} cues do not overlap", all(cs[i][1] <= cs[i + 1][0] + 0.001 for i in range(len(cs) - 1)), ""))
    53	        parts.append(daylib.qc_part(ctx, v, "D3"))
    54	    q = daylib.qc_for(ctx, "v1")
    55	    ons = [c for c in q.get("checks", []) if c.get("id") == "captions.onset"]
    56	    parts.append(("the onset and offset checks ran with an independent method (qc method block)", bool(ons) and "independent" in str((q.get("method") or {}).get("offset", "")), str((q.get("method") or {}).get("offset", ""))[:100]))
    57	    return ctx.all_of(parts)
08-audit/checks/D4.py
     1	"""D4: the first seconds and the ending, read from the render with this check's own tools.
     2	ffmpeg pulls the frames, tesseract reads them (fuzzy word match: the type is a display serif over a busy terminal), ffmpeg silencedetect finds the first sound.
     3	Then the pack's qc.json D4 entries (which include the Jev first-frame judge) must pass and describe the bytes on disk."""
     4	import difflib
     5	import re
     6	
     7	from verify import checklib, daylib
     8	
     9	TESS = "/opt/homebrew/bin/tesseract"
    10	BEG = re.compile(r"\b(follow|subscribe|like (and|&)|smash|share (this|if)|comment below|link in bio|hit the)\b", re.I)
    11	HOOK_CROP = "crop=1080:1000:0:480,format=gray,negate"
    12	
    13	
    14	def words(s):
    15	    return re.findall(r"[a-z0-9']+", s.lower())
    16	
    17	
    18	def matched(want, got_text):
    19	    got = words(got_text)
    20	    hit = 0
    21	    for w in want:
    22	        if any(difflib.SequenceMatcher(None, w, g).ratio() >= 0.8 for g in got):
    23	            hit += 1
    24	    return hit
    25	
    26	
    27	def ocr(ctx, tmp, f, at, vf, psm, tag, end=False):
    28	    png = tmp / f"{tag}.png"
    29	    seek = ["-sseof", f"-{at}"] if end else ["-ss", f"{at}"]
    30	    ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", *seek, "-i", str(ctx.path(f)), "-frames:v", "1", "-vf", vf, str(png)], timeout=60, cache=False)
    31	    c = ctx.sh([TESS, str(png), "-", "--psm", str(psm)], timeout=60, cache=False)
    32	    return c.out if c.ok else ""
    33	
    34	
    35	def run(ctx):
    36	    parts = []
    37	    tmp = checklib.tempdir("d4-")
    38	    try:
    39	        v1 = "v1"
    40	        f = daylib.rel(v1, "final-9x16.mp4")
    41	        hook = re.sub(r"[*_]", "", str((ctx.json(daylib.rel(v1, "inputs.json"), {}) or {}).get("hook", "")))
    42	        hw = words(hook)
    43	        parts.append(("hook text is 7 words or fewer", 0 < len(hw) <= 7, f"{len(hw)} words: {hook!r}"))
    44	        seen = {}
    45	        for t in (0.5, 1.0, 1.5):
    46	            seen[t] = matched(hw, ocr(ctx, tmp, f, t, HOOK_CROP, 6, f"h{t}"))
    47	        need = max(3, (len(hw) * 2 + 2) // 3)
    48	        parts.append((f"hook is read on screen by OCR at 0.5 s, 1.0 s and 1.5 s ({need} of {len(hw)} words each)", bool(hw) and all(n >= need for n in seen.values()), f"words matched {seen}"))
    49	        edl = ctx.json(daylib.rel(v1, "edl.json"), {}) or {}
    50	        c = ctx.sh(["ffmpeg", "-nostdin", "-hide_banner", "-t", "1.5", "-i", str(ctx.path(f)), "-vn", "-af", "silencedetect=n=-35dB:d=0.05", "-f", "null", "-"], timeout=60)
    51	        m = re.search(r"silence_start: 0\b.*?\n.*?silence_end:\s*([\d.]+)", c.out, re.S)
    52	        onset = float(m.group(1)) if m else 0.0
    53	        parts.append(("first sound in the render starts by 0.4 s (silencedetect -35 dB) and the edl first word is at 0.4 s or earlier",
    54	                      onset <= 0.4 and float(edl.get("first_word_s", 9)) <= 0.4, f"sound from {onset:.3f} s; edl first word {edl.get('first_word_s')}"))
    55	        crop = "crop=170:50:132:300,scale=1020:-1,format=gray"
    56	        day = {t: ocr(ctx, tmp, f, t, crop, 7, f"dc{t}") + " " + ocr(ctx, tmp, f, t, crop + ",negate", 7, f"dn{t}") for t in (2.5, 5.0, 10.0, 15.0)}
    57	        got = [t for t, x in day.items() if re.search(r"\bDAY\b", x, re.I)]
    58	        parts.append(("the day label ('DAY 01') is read on screen by OCR in at least 3 of 4 sampled frames (2.5, 5, 10, 15 s)", len(got) >= 3, f"read at {got}"))
    59	        # ending
    60	        lastv = []
    61	        for t in (0.2, 0.4):
    62	            lastv.append(ocr(ctx, tmp, f, t, HOOK_CROP, 6, f"e{t}", end=True))
    63	        q = words("What should we build next")
    64	        hits = max(matched(q, x) for x in lastv)
    65	        vtt = ctx.text(daylib.rel(v1, "captions.vtt"))
    66	        last_text = " ".join(l for l in vtt.strip().splitlines()[-3:] if "-->" not in l)
    67	        parts.append(("the closing frames show a question (OCR matches 4 of 5 words of the ending line)", hits >= 4, f"{hits} of {len(q)} words in the last 0.4 s"))
    68	        parts.append(("the last caption cue ends the question with a question mark", "?" in last_text, last_text.strip()[-60:]))
    69	        txt = "\n".join(ctx.text(daylib.rel(v1, n)) for n in ("captions.vtt", "caption-ig.txt", "caption-tiktok.txt"))
    70	        b = BEG.search(txt)
    71	        parts.append(("no follow, like, subscribe or share request in the captions or post text", not b, f"found {b.group(0)!r}" if b else ""))
    72	        # first frame
    73	        png = tmp / "f0.png"
    74	        c = ctx.sh(["ffmpeg", "-nostdin", "-hide_banner", "-i", str(ctx.path(f)), "-frames:v", "1", "-vf", "signalstats,metadata=print:key=lavfi.signalstats.YAVG", "-f", "null", "-"], timeout=60, cache=False)
    75	        mm = re.search(r"YAVG=([\d.]+)", c.out)
    76	        y = float(mm.group(1)) if mm else 0.0
    77	        parts.append(("the first frame is not black (mean luma 8 or more) and not a blank card", y >= 8, f"mean luma {y}"))
    78	        cs = ctx.text(daylib.rel(v1, "cut-sheet.md"))
    79	        parts.append(("cut-sheet.md exists and quotes the hook and the ending", bool(cs) and hw[0] in cs.lower() and "build next" in cs.lower(), f"{len(cs)} chars"))
    80	        for v in daylib.versions(ctx):
    81	            parts.append(daylib.qc_part(ctx, v, "D4"))
    82	        qc = daylib.qc_for(ctx, v1)
    83	        jev = [x for x in checklib.qc_checks(qc, "D4") if x.get("id") == "hook.first_frame"]
    84	        parts.append(("the Jev first-frame judge ran and passed (hook.first_frame in qc.json)", bool(jev) and all(x.get("pass") for x in jev), str(jev[0].get("value")) if jev else "no entry"))
    85	    finally:
    86	        checklib.rmtree(tmp)
    87	    return ctx.all_of(parts)
08-audit/checks/D5.py
     1	"""D5: measured on the render: integrated -14 LUFS +/- 1, true peak -1 dBTP or lower. ffmpeg ebur128 run here on every version."""
     2	from verify import checklib, daylib
     3	
     4	
     5	def run(ctx):
     6	    parts = []
     7	    for v in daylib.versions(ctx):
     8	        m = checklib.loudness(ctx, daylib.rel(v, "final-9x16.mp4"))
     9	        if not m:
    10	            parts.append((f"{v} loudness measured", False, "ebur128 gave no summary"))
    11	            continue
    12	        parts.append((f"{v} integrated loudness -14 +/- 1 LUFS", abs(m["lufs"] + 14) <= 1.0, f"{m['lufs']} LUFS"))
    13	        parts.append((f"{v} true peak -1 dBTP or lower", m["true_peak"] is not None and m["true_peak"] <= -1.0, f"{m['true_peak']} dBTP"))
    14	        parts.append(daylib.qc_part(ctx, v, "D5"))
    15	    return ctx.all_of(parts)
08-audit/checks/D6.py
     1	"""D6 (CMD plus Jev plus HUMAN): truth and privacy. Machine half: the pack's D6 entries bound to the final's bytes, the redactions.json
     2	coverage and Jev scan, this check's own 1 fps OCR over the final with its own secret patterns, and a replay of the planted secret frame
     3	(caught unmasked, clean masked). Human half: a person's approval of the exact final bytes ("I looked for anything private") in the gate ledger."""
     4	import re
     5	
     6	from verify import checklib, daylib
     7	
     8	TESS = "/opt/homebrew/bin/tesseract"
     9	SECRET = re.compile(r"sk-[A-Za-z0-9_\-]{6,}|\bAKIA[0-9A-Z]{12,}|\bxox[abprs]-[A-Za-z0-9\-]{6,}|\bgh[pousr]_[A-Za-z0-9]{12,}|BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY"
    10	                    r"|(?i:api[_-]?key|secret|token|password)\s*[=:]\s*\S{12,}|[\w.+-]+@[\w-]+\.(?:com|net|org|io|co)\b")
    11	
    12	
    13	def ocr_png(ctx, png, vf_png, psm=6):
    14	    ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(png), "-vf", "scale=iw*3:-1,format=gray", str(vf_png)], timeout=60, cache=False)
    15	    c = ctx.sh([TESS, str(vf_png), "-", "--psm", str(psm)], timeout=60, cache=False)
    16	    return c.out if c.ok else ""
    17	
    18	
    19	def run(ctx):
    20	    parts = []
    21	    for v in daylib.versions(ctx):
    22	        qc = daylib.qc_for(ctx, v)
    23	        ents = checklib.qc_checks(qc, "D6")
    24	        bad = [e.get("id") for e in ents if not e.get("pass") and e.get("id") != "sensitive.human_tick"]
    25	        same = bool(ctx.sha(daylib.rel(v, "final-9x16.mp4"))) and qc.get("sha256") == ctx.sha(daylib.rel(v, "final-9x16.mp4"))
    26	        parts.append((f"{v} every qc.json D6 entry passes except the human tick, and qc.json describes the final bytes on disk", bool(ents) and not bad and same, f"{len(ents)} entries; failing {bad}; sha match {same}"))
    27	        r = ctx.json(daylib.rel(v, "redactions.json"), {}) or {}
    28	        parts.append((f"{v} redactions.json: no unmasked hit, every frame OCR'd, Jev scan ok",
    29	                      r.get("unmasked_hits") == 0 and r.get("jev_ok") is True and r.get("ocr_frames", 0) >= r.get("frames_expected", 1) and not r.get("pending_masks"),
    30	                      f"unmasked {r.get('unmasked_hits')}, ocr {r.get('ocr_frames')}/{r.get('frames_expected')}, jev_ok {r.get('jev_ok')}, highest p {max((r.get('jev_p') or {'x': 0}).values())}"))
    31	    tmp = checklib.tempdir("d6-")
    32	    try:
    33	        f = daylib.rel("v1", "final-9x16.mp4")
    34	        ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(ctx.path(f)), "-vf", "fps=1", str(tmp / "f%03d.png")], timeout=180, cache=False)
    35	        frames = sorted(tmp.glob("f*.png"))
    36	        hits = []
    37	        for i, p in enumerate(frames):
    38	            t = ocr_png(ctx, p, tmp / f"x{i}.png", 11)
    39	            m = SECRET.search(t)
    40	            if m:
    41	                hits.append(f"{i + 1}s:{m.group(0)[:6]}...")
    42	        parts.append(("own OCR of v1 at 1 fps with this check's secret, token and email patterns finds nothing", len(frames) >= 20 and not hits, f"{len(frames)} frames; hits {hits[:4]}"))
    43	        un = ocr_png(ctx, ctx.path("07-outputs/acceptance-01/day01/seeded/planted-secret-frame.png"), tmp / "su.png")
    44	        ma = ocr_png(ctx, ctx.path("07-outputs/acceptance-01/day01/seeded/planted-secret-masked.png"), tmp / "sm.png")
    45	        parts.append(("planted secret frame: own scan hits it unmasked and finds nothing once masked", bool(SECRET.search(un)) and not SECRET.search(ma), f"unmasked hit {bool(SECRET.search(un))}, masked hit {bool(SECRET.search(ma))}"))
    46	    finally:
    47	        checklib.rmtree(tmp)
    48	    s = ctx.json("07-outputs/acceptance-01/day01/seeded-tests.json", {}) or {}
    49	    ids = {t.get("id"): t.get("caught") for t in s.get("tests", [])}
    50	    parts.append(("seeded tests on record: lost negation, edl negation, planted secret and planted name are all caught", s.get("all_caught") is True and all(ids.get(k) is True for k in ("negation", "edl_negation", "secret", "name")), str(ids)))
    51	    ho = ctx.json("07-outputs/acceptance-01/day01/human-open.json", {}) or {}
    52	    items = {i.get("id"): i.get("status") for i in ho.get("items", [])}
    53	    parts.append(("the pack lists the private-content tick as an open human item (it never ticks itself)", "D6.human_tick" in items, str(items)))
    54	    pending = daylib.human_tick_pending(ctx, "a person approves the exact final-9x16.mp4 bytes after watching with sound ('I looked for anything private'): reply `approve <12 hex>` on the Slack review card; data/approvals.jsonl holds no approval")
    55	    return checklib.human(ctx, parts, pending_extra=pending, who="Devin, Alex or Meagan")
08-audit/checks/D7.py
     1	"""D7: twelve motion blocks. Files, real references, five 1080x1920 frames, a LIVE hyperframes check per block in a scratch stage,
     2	an independent tween scan, brand tokens (a sync of a scratch copy changes nothing), a LIVE rebrand render per block, and the Day 1 block count."""
     3	import json
     4	import re
     5	import shutil
     6	import struct
     7	
     8	from verify import checklib, daylib
     9	
    10	M = "06-templates/motion"
    11	EXPECT = ["checklist-reveal", "counter", "day-label", "end-question", "hook-title", "lower-third",
    12	          "name-reveal", "quote-card", "screen-frame-zoom", "split-compare", "timeline", "word-caption"]
    13	MB = f"{M}/_tools/mb"
    14	
    15	
    16	def png_size(p):
    17	    try:
    18	        b = p.read_bytes()[:24]
    19	        return struct.unpack(">II", b[16:24]) if b[:8] == b"\x89PNG\r\n\x1a\n" else None
    20	    except OSError:
    21	        return None
    22	
    23	
    24	def run(ctx):
    25	    parts = []
    26	    root = ctx.path(M)
    27	    names = sorted(p.name for p in root.iterdir() if p.is_dir() and (p / "block.html").is_file()) if root.is_dir() else []
    28	    parts.append(("exactly the twelve named blocks exist", names == EXPECT, f"{len(names)} found; missing {sorted(set(EXPECT) - set(names))}; extra {sorted(set(names) - set(EXPECT))}"))
    29	
    30	    # files, reference, frames
    31	    bad = []
    32	    for n in names:
    33	        d = root / n
    34	        for f in ("block.html", "params.schema.json", "reference.json"):
    35	            if not (d / f).is_file():
    36	                bad.append(f"{n}/{f}")
    37	        try:
    38	            ref = json.loads((d / "reference.json").read_text())
    39	            rs = ref.get("references", [])
    40	            if not rs or not all(str(r.get("url", "")).startswith("https://") and r.get("what_we_took") and r.get("rights") for r in rs):
    41	                bad.append(f"{n}/reference.json lacks https url, what_we_took and rights")
    42	        except (OSError, ValueError):
    43	            bad.append(f"{n}/reference.json unreadable")
    44	        try:
    45	            json.loads((d / "params.schema.json").read_text())
    46	        except (OSError, ValueError):
    47	            bad.append(f"{n}/params.schema.json unreadable")
    48	        for pct in (0, 25, 50, 75, 100):
    49	            if png_size(d / f"frame-{pct:03d}.png") != (1080, 1920):
    50	                bad.append(f"{n}/frame-{pct:03d}.png is not a 1080x1920 PNG")
    51	    parts.append(("every block has block.html, params.schema.json, a reference.json with https url, what_we_took and rights, and five 1080x1920 frame PNGs", not bad, "; ".join(bad[:5])))
    52	
    53	    # live hyperframes check, one scratch project per block
    54	    stage = checklib.tempdir("d7-stage-")
    55	    try:
    56	        fails = []
    57	        for n in names:
    58	            c = ctx.sh([str(ctx.path(MB)), "check", "--only", n, "--stage", str(stage)], timeout=240)
    59	            if not c.ok or f"check {n}: PASS" not in c.out:
    60	                fails.append(n)
    61	        parts.append(("npx hyperframes@0.9.70 check passes for every block (run here, in a scratch stage)", bool(names) and not fails, f"{len(names) - len(fails)} of {len(names)} pass; failed {fails}"))
    62	    finally:
    63	        checklib.rmtree(stage)
    64	
    65	    # tween scan, independent of mb lint
    66	    lin = []
    67	    for n in names:
    68	        t = re.sub(r"/\*.*?\*/", "", ctx.text(f"{M}/{n}/block.html"), flags=re.S)
    69	        t = re.sub(r"(?m)^\s*//.*$", "", t)
    70	        for m in re.finditer(r"ease\s*:\s*[\"'](none|linear)[\"']", t):
    71	            lin.append(f"{n}: gsap ease {m.group(1)}")
    72	        for ln in t.splitlines():
    73	            if re.search(r"(transition|animation)[^;]*\blinear\b", ln) and "constant-motion" not in ln:
    74	                lin.append(f"{n}: css linear")
    75	            if re.search(r"scale\(0\)|transition\s*:\s*all", ln):
    76	                lin.append(f"{n}: scale(0) or transition all")
    77	    parts.append(("an independent scan finds no linear tween, scale(0) or transition: all in any block", not lin, "; ".join(lin[:4])))
    78	    for sub in ("lint-motion", "lint-copy", "validate"):
    79	        c = ctx.sh([str(ctx.path(MB)), sub], timeout=120)
    80	        parts.append((f"mb {sub} passes", c.ok and "PASS" in c.out, c.out.strip().splitlines()[-1][:120] if c.out.strip() else ""))
    81	
    82	    # tokens come from brand.json: a sync of a scratch copy changes no byte
    83	    brand = ctx.json("05-brand/brand.json", {}) or {}
    84	    accent = (brand.get("color") or {}).get("accent", "")
    85	    no_tok = [n for n in names if accent and accent.lower() not in ctx.text(f"{M}/{n}/block.html").lower()]
    86	    parts.append(("every block carries the brand.json accent colour in its brand region", bool(accent) and not no_tok, f"accent {accent}; missing in {no_tok}"))
    87	    tmp = checklib.tempdir("d7-sync-")
    88	    try:
    89	        for n in names:
    90	            (tmp / n).mkdir()
    91	            shutil.copy(root / n / "block.html", tmp / n / "block.html")
    92	        shutil.copytree(root / "_shared", tmp / "_shared", symlinks=True)
    93	        c = ctx.sh([str(ctx.path(MB)), "sync", "--root", str(tmp), "--brand", str(ctx.path("05-brand/brand.json"))], timeout=120, cache=False)
    94	        drift = [n for n in names if (tmp / n / "block.html").read_bytes() != (root / n / "block.html").read_bytes()]
    95	        parts.append(("a fresh sync from brand.json (scratch copy) changes no block: tokens are read from brand.json, none are stale", c.ok and not drift, f"drifted {drift}"))
    96	    finally:
    97	        checklib.rmtree(tmp)
    98	
    99	    # live rebrand: change one token in a COPY of brand.json, re-render, every block must differ and the control must not
   100	    notch = []
   101	    for n in names:
   102	        c = ctx.sh([str(ctx.path(MB)), "rebrand-test", "--only", n], timeout=300)
   103	        row = next((l for l in c.out.splitlines() if l.startswith(n)), "")
   104	        if not c.ok or not re.search(r"\s[1-5]/5\s+0\.00\s+CHANGED", row):
   105	            notch.append(f"{n}: {row.strip()[:80] or c.out.strip()[-80:]}")
   106	    parts.append(("live rebrand test: changing color.accent changes at least one of the five frames of every block (mb rule: CHANGED), and the control render differs by 0.00", bool(names) and not notch, "; ".join(notch[:3])))
   107	
   108	    # Day 1 uses at least six blocks
   109	    tpl = ctx.json("06-templates/video/daily-v1/plan.example.json", {}) or {}
   110	    tpl_blocks = sorted({b.get("block") for b in tpl.get("blocks", [])})
   111	    parts.append(("the daily-v1 template plan names at least six distinct blocks", len(tpl_blocks) >= 6 and set(tpl_blocks) <= set(EXPECT), str(tpl_blocks)))
   112	    used = {}
   113	    for v in daylib.versions(ctx):
   114	        rec = None
   115	        for f in ("plan.json", "blocks.json"):
   116	            if ctx.exists(daylib.rel(v, f)):
   117	                rec = ctx.json(daylib.rel(v, f), {})
   118	                break
   119	        if rec is None:
   120	            edl = ctx.json(daylib.rel(v, "edl.json"), {}) or {}
   121	            rec = {"blocks": edl.get("blocks") or (edl.get("settings") or {}).get("blocks")}
   122	        bl = rec.get("blocks") if isinstance(rec, dict) else None
   123	        used[v] = sorted({(b.get("block") if isinstance(b, dict) else b) for b in (bl or [])})
   124	    parts.append(("the Day 1 pack records the blocks it used, at least six distinct (a record in the pack, not a plan example)",
   125	                  bool(used) and all(len(u) >= 6 for u in used.values()), f"recorded per version {used}; the pack has no plan.json or blocks.json" if not any(used.values()) else str(used)))
   126	    return ctx.all_of(parts)
08-audit/checks/D8.py
     1	"""D8 (CMD plus HUMAN): the review pack. Machine half: every pack file present and re-hashed to its manifest, review.html is offline and complete
     2	(sections, 9 rules, cut replay, IG and TikTok overlays, restore box, local links resolve), v2 and v3 are real new versions with v1 intact,
     3	the v1 approval cannot carry to v2, a killed render replays to one file, and the cut pipeline tests pass.
     4	Human half: the timed 90 s test by a person who did not build the pack."""
     5	import json
     6	import re
     7	
     8	from verify import checklib, daylib
     9	
    10	PACK = ["manifest.json", "cut-sheet.md", "edl.json", "qc.json", "judge.json", "redactions.json", "rights.json", "cover.png", "proxy-480.mp4",
    11	        "captions.vtt", "caption-ig.txt", "caption-tiktok.txt", "post-checklist.md", "review.html", "final-9x16.mp4", "proof-shot.png"]
    12	SECTIONS = ["rights", "proof", "captions", "compare", "overlay", "rules", "privacy", "qc", "request", "files"]
    13	
    14	
    15	def run(ctx):
    16	    parts = []
    17	    vs = daylib.versions(ctx)
    18	    for v in vs:
    19	        miss = [n for n in PACK if not ctx.exists(daylib.rel(v, n)) or ctx.path(daylib.rel(v, n)).stat().st_size == 0]
    20	        man = ctx.json(daylib.rel(v, "manifest.json"), {}) or {}
    21	        drift = [o["path"] for o in man.get("outputs", []) if ctx.sha(daylib.rel(v, o["path"])) != o.get("sha256")]
    22	        parts.append((f"{v} pack holds every SPEC 3.4 P4 file and every manifest output re-hashes", not miss and bool(man.get("outputs")) and not drift,
    23	                      f"missing {miss}; changed since manifest {drift}; {len(man.get('outputs', []))} outputs"))
    24	        pc = ctx.text(daylib.rel(v, "post-checklist.md"))
    25	        ai = bool(man.get("ai_generated"))
    26	        parts.append((f"{v} post-checklist.md carries the AI label step when ai_generated is true", (not ai) or "AI label" in pc, f"ai_generated {ai}"))
    27	    # review.html
    28	    for v in vs[:1]:
    29	        t = ctx.text(daylib.rel(v, "review.html"))
    30	        ext = [u for u in re.findall(r"""(?:src|href)=["'](https?://[^"']+)""", t)] + re.findall(r"@import\s+url\(\s*['\"]?https?://[^)]+", t) + re.findall(r"""<script[^>]+src=["']https?://""", t)
    31	        loc = sorted({u for u in re.findall(r"""(?:src|href)=["']([^"'#:]+)["']""", t)})
    32	        gone = [u for u in loc if not ctx.exists(daylib.rel(v, u))]
    33	        ids = set(re.findall(r'id="([^"]+)"', t))
    34	        parts.append((f"{v} review.html is offline: no external script, stylesheet, image or media, and every local link resolves", bool(t) and not ext and not gone, f"external {ext[:3]}; unresolved {gone}; local links {loc}"))
    35	        parts.append((f"{v} review.html has every section (rights, proof, captions, compare, overlay, rules, privacy, QC, request, files)", not (set(SECTIONS) - ids), f"missing {sorted(set(SECTIONS) - ids)}"))
    36	        mm = re.search(r'<script id="data" type="application/json">(.*?)</script>', t, re.S)
    37	        try:
    38	            data = json.loads(mm.group(1)) if mm else {}
    39	        except ValueError:
    40	            data = {}
    41	        edl = ctx.json(daylib.rel(v, "edl.json"), {}) or {}
    42	        parts.append((f"{v} review.html lists nine rules and every cut of edl.json, each replayable 2 s either side",
    43	                      len(data.get("rules", [])) == 9 and len(data.get("cuts", [])) == len(edl.get("cuts", [])) > 0 and "replay 2 s either side" in t and "replayCut" in t,
    44	                      f"{len(data.get('rules', []))} rules; {len(data.get('cuts', []))} cuts vs edl {len(edl.get('cuts', []))}"))
    45	        parts.append((f"{v} review.html has the IG and TikTok overlay crops and the 'restore the word at 00:12' request box",
    46	                      "restore the word at 00:12" in t and bool(re.search(r"instagram|\bIG\b", t, re.I)) and "tiktok" in t.lower() and bool(data.get("zones")), f"zones {list((data.get('zones') or {}))}"))
    47	        parts.append((f"{v} review.html names the digest of the final it describes, and it matches the bytes on disk",
    48	                      data.get("final_sha256") == ctx.sha(daylib.rel(v, "final-9x16.mp4")), str(data.get("final_sha256"))[:16]))
    49	    # change requests
    50	    m1, m2, m3 = (ctx.sha(daylib.rel(v, "manifest.json")) for v in ("v1", "v2", "v3"))
    51	    c2 = ctx.json(f"{daylib.DAY}/change-request-v2.json", {}) or {}
    52	    c3 = ctx.json(f"{daylib.DAY}/change-request-v3.json", {}) or {}
    53	    parts.append(("a change request made v2 in 10 minutes or less and v1 is byte-for-byte intact (manifest hash on record equals the file now)",
    54	                  c2.get("wall_s", 9e9) <= 600 and c2.get("v1_manifest_sha256") == m1 and c2.get("v2_manifest_sha256") == m2 and c2.get("v1_unchanged") is True,
    55	                  f"wall {c2.get('wall_s')} s; v1 hash match {c2.get('v1_manifest_sha256') == m1}; v2 hash match {c2.get('v2_manifest_sha256') == m2}"))
    56	    parts.append(("a one-caption change made v3 in 5 minutes or less ('restore the word at 00:08'), v1 and v2 intact",
    57	                  c3.get("wall_s", 9e9) <= 300 and c3.get("v2_manifest_sha256") == m3 and c3.get("v1_manifest_sha256") == m2 and c3.get("v1_unchanged") is True and bool(c3.get("resolved")),
    58	                  f"wall {c3.get('wall_s')} s; {len(c3.get('resolved', []))} resolved; hashes {c3.get('v1_manifest_sha256') == m2}/{c3.get('v2_manifest_sha256') == m3}"))
    59	    f1, f2 = ctx.sha(daylib.rel("v1", "final-9x16.mp4")), ctx.sha(daylib.rel("v2", "final-9x16.mp4"))
    60	    parts.append(("v1 and v2 are different files: an approval bound to v1's bytes cannot cover v2", bool(f1) and bool(f2) and f1 != f2, f"{str(f1)[:12]} vs {str(f2)[:12]}"))
    61	    ad = ctx.json(f"{daylib.DAY}/approval-demo.json", {}) or {}
    62	    steps = ad.get("steps", [])
    63	    parts.append(("approval demo on record: v1 approved by a person, then the same approval refused for v2 and for any changed field",
    64	                  len(steps) >= 2 and steps[0].get("allowed") is True and all(s.get("allowed") is False for s in steps[1:3]) and ad.get("digests_differ") is True,
    65	                  f"allowed {[s.get('allowed') for s in steps]}"))
    66	    rt = ctx.json(f"{daylib.DAY}/recovery-test.json", {}) or {}
    67	    rp, ak = rt.get("replay", {}), rt.get("after_kill", {})
    68	    parts.append(("a killed render leaves no final, and the replay gives one canonical file: nothing partial left, same EDL, no model call",
    69	                  rt.get("ok") is True and ak.get("final_exists") is False and rp.get("files_in_out_dir") == ["final-9x16.mp4"] and not rp.get("partials_left")
    70	                  and rp.get("decodes") is True and (rt.get("edl_replay") or {}).get("identical_edl") is True and (rt.get("edl_replay") or {}).get("model_calls") == 0,
    71	                  f"kill exit {ak.get('exit')}, replay files {rp.get('files_in_out_dir')}, edl identical {(rt.get('edl_replay') or {}).get('identical_edl')}"))
    72	    parts.append(checklib.pytest_part(ctx, "pytest 03-pipelines/cut/tests (revise, replay, pack, review page)", "03-pipelines/cut/tests", min_tests=20))
    73	    return checklib.human(ctx, parts, record_ids=("D8-timed-review",), who="a reviewer who did not build the pack, plus a second person with a stopwatch")

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'for file in 08-audit/checks/D{1,2,3,4}.py; do echo "$file"; nl -ba "$file"; done
sed -n '"'/## D\\./,/## E\\./p' 01-plan/RUBRIC.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
08-audit/checks/D1.py
     1	"""D1: the final's container, measured here with ffprobe on every version; proxy size; original footage unchanged."""
     2	from verify import daylib
     3	
     4	
     5	def run(ctx):
     6	    parts = []
     7	    vs = daylib.versions(ctx)
     8	    parts.append(("Day 1 has v1, v2 and v3 pack folders", vs[:3] == ["v1", "v2", "v3"], str(vs)))
     9	    for v in vs:
    10	        parts.extend(daylib.container_parts(ctx, v))
    11	        parts.append(daylib.qc_part(ctx, v, "D1"))
    12	    return ctx.all_of(parts)
08-audit/checks/D2.py
     1	"""D2: cuts sit in silence, no dead air over 0.6 s, no black or frozen frames, no repeated take, a visible change every 4 s.
     2	Re-measured here with ffmpeg on the final file of v1, then the pack's own qc.json entries and the other versions' entries."""
     3	import difflib
     4	import re
     5	
     6	from verify import checklib, daylib
     7	
     8	
     9	def silences(lines):
    10	    out, start = [], None
    11	    for ln in lines:
    12	        m = re.search(r"silence_start:\s*(-?[\d.]+)", ln)
    13	        if m:
    14	            start = float(m.group(1))
    15	        m = re.search(r"silence_end:\s*([\d.]+)", ln)
    16	        if m and start is not None:
    17	            out.append((start, float(m.group(1))))
    18	            start = None
    19	    return out
    20	
    21	
    22	def run(ctx):
    23	    parts = []
    24	    f = daylib.rel("v1", "final-9x16.mp4")
    25	    edl = ctx.json(daylib.rel("v1", "edl.json"), {}) or {}
    26	    sil = silences(checklib.detect(ctx, f, "silencedetect=n=-45dB:d=0.05", r"silence_(start|end)"))
    27	    last_word = float(edl.get("last_word_e", 0) or 0)
    28	    cuts = [c["out_t"] for c in edl.get("cuts", [])]
    29	
    30	    def mean_db(extra):
    31	        c = ctx.sh(["ffmpeg", "-nostats", "-hide_banner", *extra, "-i", str(ctx.path(f)), "-vn", "-af", "volumedetect", "-f", "null", "-"], timeout=120)
    32	        m = re.search(r"mean_volume:\s*(-?[\d.]+)", c.out)
    33	        return float(m.group(1)) if m else None
    34	
    35	    whole = mean_db([])
    36	    levels = {round(t, 2): mean_db(["-ss", f"{max(0, t - 0.04):.3f}", "-t", "0.08"]) for t in cuts}
    37	    loud = [t for t, v in levels.items() if v is None or whole is None or v > whole - 30]
    38	    parts.append(("every cut point is 30 dB or more under the file's mean level, measured on the final (80 ms window)", bool(cuts) and whole is not None and not loud,
    39	                  f"file mean {whole} dB; cut levels {levels}; too loud at {loud}"))
    40	    longest = max([b - a for a, b in sil if a < last_word] or [0])
    41	    parts.append(("no silence over 0.6 s inside the talk (silencedetect -45 dB)", longest <= 0.6, f"longest {longest:.2f} s before {last_word:.2f} s"))
    42	    parts.append(("every cut in edl.json is marked in_silence by the editor and measured under -60 dB each side",
    43	                  all(c.get("in_silence") and c.get("level_before_db", 0) < -60 and c.get("level_after_db", 0) < -60 for c in edl.get("cuts", [])), ""))
    44	    black = checklib.detect(ctx, f, "blackdetect=d=0.1:pic_th=0.998:pix_th=0.04", r"black_start")
    45	    parts.append(("blackdetect finds nothing", not black, f"{len(black)} hits"))
    46	    freeze = checklib.detect(ctx, f, "freezedetect=n=-50dB:d=4", r"freeze_start")
    47	    parts.append(("freezedetect finds no frozen picture of 4 s or more (a change at least every 4 s)", not freeze, f"{len(freeze)} hits"))
    48	    segs = edl.get("segments", [])
    49	    texts = [" ".join(w["w"] for w in s.get("words", [])).lower() for s in segs]
    50	    worst = max([difflib.SequenceMatcher(None, a, b).ratio() for i, a in enumerate(texts) for b in texts[i + 1:]] or [0])
    51	    parts.append(("no repeated take: text similarity under 0.8 between every pair of kept segments", len(texts) >= 5 and worst < 0.8, f"{len(texts)} segments, worst {worst:.2f}"))
    52	    for v in daylib.versions(ctx):
    53	        parts.append(daylib.qc_part(ctx, v, "D2"))
    54	    return ctx.all_of(parts)
08-audit/checks/D3.py
     1	"""D3: captions. Re-checks the VTT against the edited word list (WER), cue sanity, coverage of the last sentence, and line count;
     2	timing, safe zone, font and contrast come from qc.json entries that are bound to the final's SHA-256."""
     3	import re
     4	
     5	from verify import checklib, daylib
     6	
     7	
     8	def ts(s):
     9	    h, m, sec = s.split(":")
    10	    return int(h) * 3600 + int(m) * 60 + float(sec)
    11	
    12	
    13	def cues(text):
    14	    out = []
    15	    for blk in re.split(r"\n\s*\n", text.strip()):
    16	        lines = [l for l in blk.splitlines() if l.strip()]
    17	        for i, l in enumerate(lines):
    18	            m = re.match(r"(\S+)\s+-->\s+(\S+)", l)
    19	            if m:
    20	                out.append((ts(m.group(1)), ts(m.group(2)), lines[i + 1:]))
    21	                break
    22	    return out
    23	
    24	
    25	def wer(ref, hyp):
    26	    d = list(range(len(hyp) + 1))
    27	    for i, r in enumerate(ref, 1):
    28	        prev, d[0] = d[0], i
    29	        for j, h in enumerate(hyp, 1):
    30	            cur = min(d[j] + 1, d[j - 1] + 1, prev + (r != h))
    31	            prev, d[j] = d[j], cur
    32	    return d[len(hyp)] / max(1, len(ref))
    33	
    34	
    35	def norm(s):
    36	    return re.findall(r"[a-z0-9']+", s.lower().replace("’", "'"))
    37	
    38	
    39	def run(ctx):
    40	    parts = []
    41	    for v in daylib.versions(ctx):
    42	        edl = ctx.json(daylib.rel(v, "edl.json"), {}) or {}
    43	        cs = cues(ctx.text(daylib.rel(v, "captions.vtt")))
    44	        ref = [w for s in edl.get("segments", []) for w in norm(" ".join(x["w"] for x in s.get("words", [])))]
    45	        hyp = [w for _, _, ls in cs for w in norm(" ".join(ls))]
    46	        e = wer(ref, hyp)
    47	        parts.append((f"{v} caption words against the edited word list: WER 2% or less", bool(ref) and e <= 0.02, f"{e:.3%} over {len(ref)} words, {len(cs)} cues"))
    48	        parts.append((f"{v} no zero or negative cue", all(b > a for a, b, _ in cs) and bool(cs), ""))
    49	        parts.append((f"{v} at most two displayed lines per cue", all(len(ls) <= 2 for _, _, ls in cs), ""))
    50	        last = float(edl.get("last_word_e", 0) or 0)
    51	        parts.append((f"{v} the last spoken sentence is covered", bool(cs) and cs[-1][1] >= last - 0.05 and cs[-1][0] <= last, f"last cue ends {cs[-1][1] if cs else None}, last word ends {last}"))
    52	        parts.append((f"{v} cues do not overlap", all(cs[i][1] <= cs[i + 1][0] + 0.001 for i in range(len(cs) - 1)), ""))
    53	        parts.append(daylib.qc_part(ctx, v, "D3"))
    54	    q = daylib.qc_for(ctx, "v1")
    55	    ons = [c for c in q.get("checks", []) if c.get("id") == "captions.onset"]
    56	    parts.append(("the onset and offset checks ran with an independent method (qc method block)", bool(ons) and "independent" in str((q.get("method") or {}).get("offset", "")), str((q.get("method") or {}).get("offset", ""))[:100]))
    57	    return ctx.all_of(parts)
08-audit/checks/D4.py
     1	"""D4: the first seconds and the ending, read from the render with this check's own tools.
     2	ffmpeg pulls the frames, tesseract reads them (fuzzy word match: the type is a display serif over a busy terminal), ffmpeg silencedetect finds the first sound.
     3	Then the pack's qc.json D4 entries (which include the Jev first-frame judge) must pass and describe the bytes on disk."""
     4	import difflib
     5	import re
     6	
     7	from verify import checklib, daylib
     8	
     9	TESS = "/opt/homebrew/bin/tesseract"
    10	BEG = re.compile(r"\b(follow|subscribe|like (and|&)|smash|share (this|if)|comment below|link in bio|hit the)\b", re.I)
    11	HOOK_CROP = "crop=1080:1000:0:480,format=gray,negate"
    12	
    13	
    14	def words(s):
    15	    return re.findall(r"[a-z0-9']+", s.lower())
    16	
    17	
    18	def matched(want, got_text):
    19	    got = words(got_text)
    20	    hit = 0
    21	    for w in want:
    22	        if any(difflib.SequenceMatcher(None, w, g).ratio() >= 0.8 for g in got):
    23	            hit += 1
    24	    return hit
    25	
    26	
    27	def ocr(ctx, tmp, f, at, vf, psm, tag, end=False):
    28	    png = tmp / f"{tag}.png"
    29	    seek = ["-sseof", f"-{at}"] if end else ["-ss", f"{at}"]
    30	    ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", *seek, "-i", str(ctx.path(f)), "-frames:v", "1", "-vf", vf, str(png)], timeout=60, cache=False)
    31	    c = ctx.sh([TESS, str(png), "-", "--psm", str(psm)], timeout=60, cache=False)
    32	    return c.out if c.ok else ""
    33	
    34	
    35	def run(ctx):
    36	    parts = []
    37	    tmp = checklib.tempdir("d4-")
    38	    try:
    39	        v1 = "v1"
    40	        f = daylib.rel(v1, "final-9x16.mp4")
    41	        hook = re.sub(r"[*_]", "", str((ctx.json(daylib.rel(v1, "inputs.json"), {}) or {}).get("hook", "")))
    42	        hw = words(hook)
    43	        parts.append(("hook text is 7 words or fewer", 0 < len(hw) <= 7, f"{len(hw)} words: {hook!r}"))
    44	        seen = {}
    45	        for t in (0.5, 1.0, 1.5):
    46	            seen[t] = matched(hw, ocr(ctx, tmp, f, t, HOOK_CROP, 6, f"h{t}"))
    47	        need = max(3, (len(hw) * 2 + 2) // 3)
    48	        parts.append((f"hook is read on screen by OCR at 0.5 s, 1.0 s and 1.5 s ({need} of {len(hw)} words each)", bool(hw) and all(n >= need for n in seen.values()), f"words matched {seen}"))
    49	        edl = ctx.json(daylib.rel(v1, "edl.json"), {}) or {}
    50	        c = ctx.sh(["ffmpeg", "-nostdin", "-hide_banner", "-t", "1.5", "-i", str(ctx.path(f)), "-vn", "-af", "silencedetect=n=-35dB:d=0.05", "-f", "null", "-"], timeout=60)
    51	        m = re.search(r"silence_start: 0\b.*?\n.*?silence_end:\s*([\d.]+)", c.out, re.S)
    52	        onset = float(m.group(1)) if m else 0.0
    53	        parts.append(("first sound in the render starts by 0.4 s (silencedetect -35 dB) and the edl first word is at 0.4 s or earlier",
    54	                      onset <= 0.4 and float(edl.get("first_word_s", 9)) <= 0.4, f"sound from {onset:.3f} s; edl first word {edl.get('first_word_s')}"))
    55	        crop = "crop=170:50:132:300,scale=1020:-1,format=gray"
    56	        day = {t: ocr(ctx, tmp, f, t, crop, 7, f"dc{t}") + " " + ocr(ctx, tmp, f, t, crop + ",negate", 7, f"dn{t}") for t in (2.5, 5.0, 10.0, 15.0)}
    57	        got = [t for t, x in day.items() if re.search(r"\bDAY\b", x, re.I)]
    58	        parts.append(("the day label ('DAY 01') is read on screen by OCR in at least 3 of 4 sampled frames (2.5, 5, 10, 15 s)", len(got) >= 3, f"read at {got}"))
    59	        # ending
    60	        lastv = []
    61	        for t in (0.2, 0.4):
    62	            lastv.append(ocr(ctx, tmp, f, t, HOOK_CROP, 6, f"e{t}", end=True))
    63	        q = words("What should we build next")
    64	        hits = max(matched(q, x) for x in lastv)
    65	        vtt = ctx.text(daylib.rel(v1, "captions.vtt"))
    66	        last_text = " ".join(l for l in vtt.strip().splitlines()[-3:] if "-->" not in l)
    67	        parts.append(("the closing frames show a question (OCR matches 4 of 5 words of the ending line)", hits >= 4, f"{hits} of {len(q)} words in the last 0.4 s"))
    68	        parts.append(("the last caption cue ends the question with a question mark", "?" in last_text, last_text.strip()[-60:]))
    69	        txt = "\n".join(ctx.text(daylib.rel(v1, n)) for n in ("captions.vtt", "caption-ig.txt", "caption-tiktok.txt"))
    70	        b = BEG.search(txt)
    71	        parts.append(("no follow, like, subscribe or share request in the captions or post text", not b, f"found {b.group(0)!r}" if b else ""))
    72	        # first frame
    73	        png = tmp / "f0.png"
    74	        c = ctx.sh(["ffmpeg", "-nostdin", "-hide_banner", "-i", str(ctx.path(f)), "-frames:v", "1", "-vf", "signalstats,metadata=print:key=lavfi.signalstats.YAVG", "-f", "null", "-"], timeout=60, cache=False)
    75	        mm = re.search(r"YAVG=([\d.]+)", c.out)
    76	        y = float(mm.group(1)) if mm else 0.0
    77	        parts.append(("the first frame is not black (mean luma 8 or more) and not a blank card", y >= 8, f"mean luma {y}"))
    78	        cs = ctx.text(daylib.rel(v1, "cut-sheet.md"))
    79	        parts.append(("cut-sheet.md exists and quotes the hook and the ending", bool(cs) and hw[0] in cs.lower() and "build next" in cs.lower(), f"{len(cs)} chars"))
    80	        for v in daylib.versions(ctx):
    81	            parts.append(daylib.qc_part(ctx, v, "D4"))
    82	        qc = daylib.qc_for(ctx, v1)
    83	        jev = [x for x in checklib.qc_checks(qc, "D4") if x.get("id") == "hook.first_frame"]
    84	        parts.append(("the Jev first-frame judge ran and passed (hook.first_frame in qc.json)", bool(jev) and all(x.get("pass") for x in jev), str(jev[0].get("value")) if jev else "no entry"))
    85	    finally:
    86	        checklib.rmtree(tmp)
    87	    return ctx.all_of(parts)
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

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'for file in 08-audit/checks/D{5,6,7,8}.py; do echo "$file"; nl -ba "$file"; done' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
08-audit/checks/D5.py
     1	"""D5: measured on the render: integrated -14 LUFS +/- 1, true peak -1 dBTP or lower. ffmpeg ebur128 run here on every version."""
     2	from verify import checklib, daylib
     3	
     4	
     5	def run(ctx):
     6	    parts = []
     7	    for v in daylib.versions(ctx):
     8	        m = checklib.loudness(ctx, daylib.rel(v, "final-9x16.mp4"))
     9	        if not m:
    10	            parts.append((f"{v} loudness measured", False, "ebur128 gave no summary"))
    11	            continue
    12	        parts.append((f"{v} integrated loudness -14 +/- 1 LUFS", abs(m["lufs"] + 14) <= 1.0, f"{m['lufs']} LUFS"))
    13	        parts.append((f"{v} true peak -1 dBTP or lower", m["true_peak"] is not None and m["true_peak"] <= -1.0, f"{m['true_peak']} dBTP"))
    14	        parts.append(daylib.qc_part(ctx, v, "D5"))
    15	    return ctx.all_of(parts)
08-audit/checks/D6.py
     1	"""D6 (CMD plus Jev plus HUMAN): truth and privacy. Machine half: the pack's D6 entries bound to the final's bytes, the redactions.json
     2	coverage and Jev scan, this check's own 1 fps OCR over the final with its own secret patterns, and a replay of the planted secret frame
     3	(caught unmasked, clean masked). Human half: a person's approval of the exact final bytes ("I looked for anything private") in the gate ledger."""
     4	import re
     5	
     6	from verify import checklib, daylib
     7	
     8	TESS = "/opt/homebrew/bin/tesseract"
     9	SECRET = re.compile(r"sk-[A-Za-z0-9_\-]{6,}|\bAKIA[0-9A-Z]{12,}|\bxox[abprs]-[A-Za-z0-9\-]{6,}|\bgh[pousr]_[A-Za-z0-9]{12,}|BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY"
    10	                    r"|(?i:api[_-]?key|secret|token|password)\s*[=:]\s*\S{12,}|[\w.+-]+@[\w-]+\.(?:com|net|org|io|co)\b")
    11	
    12	
    13	def ocr_png(ctx, png, vf_png, psm=6):
    14	    ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(png), "-vf", "scale=iw*3:-1,format=gray", str(vf_png)], timeout=60, cache=False)
    15	    c = ctx.sh([TESS, str(vf_png), "-", "--psm", str(psm)], timeout=60, cache=False)
    16	    return c.out if c.ok else ""
    17	
    18	
    19	def run(ctx):
    20	    parts = []
    21	    for v in daylib.versions(ctx):
    22	        qc = daylib.qc_for(ctx, v)
    23	        ents = checklib.qc_checks(qc, "D6")
    24	        bad = [e.get("id") for e in ents if not e.get("pass") and e.get("id") != "sensitive.human_tick"]
    25	        same = bool(ctx.sha(daylib.rel(v, "final-9x16.mp4"))) and qc.get("sha256") == ctx.sha(daylib.rel(v, "final-9x16.mp4"))
    26	        parts.append((f"{v} every qc.json D6 entry passes except the human tick, and qc.json describes the final bytes on disk", bool(ents) and not bad and same, f"{len(ents)} entries; failing {bad}; sha match {same}"))
    27	        r = ctx.json(daylib.rel(v, "redactions.json"), {}) or {}
    28	        parts.append((f"{v} redactions.json: no unmasked hit, every frame OCR'd, Jev scan ok",
    29	                      r.get("unmasked_hits") == 0 and r.get("jev_ok") is True and r.get("ocr_frames", 0) >= r.get("frames_expected", 1) and not r.get("pending_masks"),
    30	                      f"unmasked {r.get('unmasked_hits')}, ocr {r.get('ocr_frames')}/{r.get('frames_expected')}, jev_ok {r.get('jev_ok')}, highest p {max((r.get('jev_p') or {'x': 0}).values())}"))
    31	    tmp = checklib.tempdir("d6-")
    32	    try:
    33	        f = daylib.rel("v1", "final-9x16.mp4")
    34	        ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(ctx.path(f)), "-vf", "fps=1", str(tmp / "f%03d.png")], timeout=180, cache=False)
    35	        frames = sorted(tmp.glob("f*.png"))
    36	        hits = []
    37	        for i, p in enumerate(frames):
    38	            t = ocr_png(ctx, p, tmp / f"x{i}.png", 11)
    39	            m = SECRET.search(t)
    40	            if m:
    41	                hits.append(f"{i + 1}s:{m.group(0)[:6]}...")
    42	        parts.append(("own OCR of v1 at 1 fps with this check's secret, token and email patterns finds nothing", len(frames) >= 20 and not hits, f"{len(frames)} frames; hits {hits[:4]}"))
    43	        un = ocr_png(ctx, ctx.path("07-outputs/acceptance-01/day01/seeded/planted-secret-frame.png"), tmp / "su.png")
    44	        ma = ocr_png(ctx, ctx.path("07-outputs/acceptance-01/day01/seeded/planted-secret-masked.png"), tmp / "sm.png")
    45	        parts.append(("planted secret frame: own scan hits it unmasked and finds nothing once masked", bool(SECRET.search(un)) and not SECRET.search(ma), f"unmasked hit {bool(SECRET.search(un))}, masked hit {bool(SECRET.search(ma))}"))
    46	    finally:
    47	        checklib.rmtree(tmp)
    48	    s = ctx.json("07-outputs/acceptance-01/day01/seeded-tests.json", {}) or {}
    49	    ids = {t.get("id"): t.get("caught") for t in s.get("tests", [])}
    50	    parts.append(("seeded tests on record: lost negation, edl negation, planted secret and planted name are all caught", s.get("all_caught") is True and all(ids.get(k) is True for k in ("negation", "edl_negation", "secret", "name")), str(ids)))
    51	    ho = ctx.json("07-outputs/acceptance-01/day01/human-open.json", {}) or {}
    52	    items = {i.get("id"): i.get("status") for i in ho.get("items", [])}
    53	    parts.append(("the pack lists the private-content tick as an open human item (it never ticks itself)", "D6.human_tick" in items, str(items)))
    54	    pending = daylib.human_tick_pending(ctx, "a person approves the exact final-9x16.mp4 bytes after watching with sound ('I looked for anything private'): reply `approve <12 hex>` on the Slack review card; data/approvals.jsonl holds no approval")
    55	    return checklib.human(ctx, parts, pending_extra=pending, who="Devin, Alex or Meagan")
08-audit/checks/D7.py
     1	"""D7: twelve motion blocks. Files, real references, five 1080x1920 frames, a LIVE hyperframes check per block in a scratch stage,
     2	an independent tween scan, brand tokens (a sync of a scratch copy changes nothing), a LIVE rebrand render per block, and the Day 1 block count."""
     3	import json
     4	import re
     5	import shutil
     6	import struct
     7	
     8	from verify import checklib, daylib
     9	
    10	M = "06-templates/motion"
    11	EXPECT = ["checklist-reveal", "counter", "day-label", "end-question", "hook-title", "lower-third",
    12	          "name-reveal", "quote-card", "screen-frame-zoom", "split-compare", "timeline", "word-caption"]
    13	MB = f"{M}/_tools/mb"
    14	
    15	
    16	def png_size(p):
    17	    try:
    18	        b = p.read_bytes()[:24]
    19	        return struct.unpack(">II", b[16:24]) if b[:8] == b"\x89PNG\r\n\x1a\n" else None
    20	    except OSError:
    21	        return None
    22	
    23	
    24	def run(ctx):
    25	    parts = []
    26	    root = ctx.path(M)
    27	    names = sorted(p.name for p in root.iterdir() if p.is_dir() and (p / "block.html").is_file()) if root.is_dir() else []
    28	    parts.append(("exactly the twelve named blocks exist", names == EXPECT, f"{len(names)} found; missing {sorted(set(EXPECT) - set(names))}; extra {sorted(set(names) - set(EXPECT))}"))
    29	
    30	    # files, reference, frames
    31	    bad = []
    32	    for n in names:
    33	        d = root / n
    34	        for f in ("block.html", "params.schema.json", "reference.json"):
    35	            if not (d / f).is_file():
    36	                bad.append(f"{n}/{f}")
    37	        try:
    38	            ref = json.loads((d / "reference.json").read_text())
    39	            rs = ref.get("references", [])
    40	            if not rs or not all(str(r.get("url", "")).startswith("https://") and r.get("what_we_took") and r.get("rights") for r in rs):
    41	                bad.append(f"{n}/reference.json lacks https url, what_we_took and rights")
    42	        except (OSError, ValueError):
    43	            bad.append(f"{n}/reference.json unreadable")
    44	        try:
    45	            json.loads((d / "params.schema.json").read_text())
    46	        except (OSError, ValueError):
    47	            bad.append(f"{n}/params.schema.json unreadable")
    48	        for pct in (0, 25, 50, 75, 100):
    49	            if png_size(d / f"frame-{pct:03d}.png") != (1080, 1920):
    50	                bad.append(f"{n}/frame-{pct:03d}.png is not a 1080x1920 PNG")
    51	    parts.append(("every block has block.html, params.schema.json, a reference.json with https url, what_we_took and rights, and five 1080x1920 frame PNGs", not bad, "; ".join(bad[:5])))
    52	
    53	    # live hyperframes check, one scratch project per block
    54	    stage = checklib.tempdir("d7-stage-")
    55	    try:
    56	        fails = []
    57	        for n in names:
    58	            c = ctx.sh([str(ctx.path(MB)), "check", "--only", n, "--stage", str(stage)], timeout=240)
    59	            if not c.ok or f"check {n}: PASS" not in c.out:
    60	                fails.append(n)
    61	        parts.append(("npx hyperframes@0.9.70 check passes for every block (run here, in a scratch stage)", bool(names) and not fails, f"{len(names) - len(fails)} of {len(names)} pass; failed {fails}"))
    62	    finally:
    63	        checklib.rmtree(stage)
    64	
    65	    # tween scan, independent of mb lint
    66	    lin = []
    67	    for n in names:
    68	        t = re.sub(r"/\*.*?\*/", "", ctx.text(f"{M}/{n}/block.html"), flags=re.S)
    69	        t = re.sub(r"(?m)^\s*//.*$", "", t)
    70	        for m in re.finditer(r"ease\s*:\s*[\"'](none|linear)[\"']", t):
    71	            lin.append(f"{n}: gsap ease {m.group(1)}")
    72	        for ln in t.splitlines():
    73	            if re.search(r"(transition|animation)[^;]*\blinear\b", ln) and "constant-motion" not in ln:
    74	                lin.append(f"{n}: css linear")
    75	            if re.search(r"scale\(0\)|transition\s*:\s*all", ln):
    76	                lin.append(f"{n}: scale(0) or transition all")
    77	    parts.append(("an independent scan finds no linear tween, scale(0) or transition: all in any block", not lin, "; ".join(lin[:4])))
    78	    for sub in ("lint-motion", "lint-copy", "validate"):
    79	        c = ctx.sh([str(ctx.path(MB)), sub], timeout=120)
    80	        parts.append((f"mb {sub} passes", c.ok and "PASS" in c.out, c.out.strip().splitlines()[-1][:120] if c.out.strip() else ""))
    81	
    82	    # tokens come from brand.json: a sync of a scratch copy changes no byte
    83	    brand = ctx.json("05-brand/brand.json", {}) or {}
    84	    accent = (brand.get("color") or {}).get("accent", "")
    85	    no_tok = [n for n in names if accent and accent.lower() not in ctx.text(f"{M}/{n}/block.html").lower()]
    86	    parts.append(("every block carries the brand.json accent colour in its brand region", bool(accent) and not no_tok, f"accent {accent}; missing in {no_tok}"))
    87	    tmp = checklib.tempdir("d7-sync-")
    88	    try:
    89	        for n in names:
    90	            (tmp / n).mkdir()
    91	            shutil.copy(root / n / "block.html", tmp / n / "block.html")
    92	        shutil.copytree(root / "_shared", tmp / "_shared", symlinks=True)
    93	        c = ctx.sh([str(ctx.path(MB)), "sync", "--root", str(tmp), "--brand", str(ctx.path("05-brand/brand.json"))], timeout=120, cache=False)
    94	        drift = [n for n in names if (tmp / n / "block.html").read_bytes() != (root / n / "block.html").read_bytes()]
    95	        parts.append(("a fresh sync from brand.json (scratch copy) changes no block: tokens are read from brand.json, none are stale", c.ok and not drift, f"drifted {drift}"))
    96	    finally:
    97	        checklib.rmtree(tmp)
    98	
    99	    # live rebrand: change one token in a COPY of brand.json, re-render, every block must differ and the control must not
   100	    notch = []
   101	    for n in names:
   102	        c = ctx.sh([str(ctx.path(MB)), "rebrand-test", "--only", n], timeout=300)
   103	        row = next((l for l in c.out.splitlines() if l.startswith(n)), "")
   104	        if not c.ok or not re.search(r"\s[1-5]/5\s+0\.00\s+CHANGED", row):
   105	            notch.append(f"{n}: {row.strip()[:80] or c.out.strip()[-80:]}")
   106	    parts.append(("live rebrand test: changing color.accent changes at least one of the five frames of every block (mb rule: CHANGED), and the control render differs by 0.00", bool(names) and not notch, "; ".join(notch[:3])))
   107	
   108	    # Day 1 uses at least six blocks
   109	    tpl = ctx.json("06-templates/video/daily-v1/plan.example.json", {}) or {}
   110	    tpl_blocks = sorted({b.get("block") for b in tpl.get("blocks", [])})
   111	    parts.append(("the daily-v1 template plan names at least six distinct blocks", len(tpl_blocks) >= 6 and set(tpl_blocks) <= set(EXPECT), str(tpl_blocks)))
   112	    used = {}
   113	    for v in daylib.versions(ctx):
   114	        rec = None
   115	        for f in ("plan.json", "blocks.json"):
   116	            if ctx.exists(daylib.rel(v, f)):
   117	                rec = ctx.json(daylib.rel(v, f), {})
   118	                break
   119	        if rec is None:
   120	            edl = ctx.json(daylib.rel(v, "edl.json"), {}) or {}
   121	            rec = {"blocks": edl.get("blocks") or (edl.get("settings") or {}).get("blocks")}
   122	        bl = rec.get("blocks") if isinstance(rec, dict) else None
   123	        used[v] = sorted({(b.get("block") if isinstance(b, dict) else b) for b in (bl or [])})
   124	    parts.append(("the Day 1 pack records the blocks it used, at least six distinct (a record in the pack, not a plan example)",
   125	                  bool(used) and all(len(u) >= 6 for u in used.values()), f"recorded per version {used}; the pack has no plan.json or blocks.json" if not any(used.values()) else str(used)))
   126	    return ctx.all_of(parts)
08-audit/checks/D8.py
     1	"""D8 (CMD plus HUMAN): the review pack. Machine half: every pack file present and re-hashed to its manifest, review.html is offline and complete
     2	(sections, 9 rules, cut replay, IG and TikTok overlays, restore box, local links resolve), v2 and v3 are real new versions with v1 intact,
     3	the v1 approval cannot carry to v2, a killed render replays to one file, and the cut pipeline tests pass.
     4	Human half: the timed 90 s test by a person who did not build the pack."""
     5	import json
     6	import re
     7	
     8	from verify import checklib, daylib
     9	
    10	PACK = ["manifest.json", "cut-sheet.md", "edl.json", "qc.json", "judge.json", "redactions.json", "rights.json", "cover.png", "proxy-480.mp4",
    11	        "captions.vtt", "caption-ig.txt", "caption-tiktok.txt", "post-checklist.md", "review.html", "final-9x16.mp4", "proof-shot.png"]
    12	SECTIONS = ["rights", "proof", "captions", "compare", "overlay", "rules", "privacy", "qc", "request", "files"]
    13	
    14	
    15	def run(ctx):
    16	    parts = []
    17	    vs = daylib.versions(ctx)
    18	    for v in vs:
    19	        miss = [n for n in PACK if not ctx.exists(daylib.rel(v, n)) or ctx.path(daylib.rel(v, n)).stat().st_size == 0]
    20	        man = ctx.json(daylib.rel(v, "manifest.json"), {}) or {}
    21	        drift = [o["path"] for o in man.get("outputs", []) if ctx.sha(daylib.rel(v, o["path"])) != o.get("sha256")]
    22	        parts.append((f"{v} pack holds every SPEC 3.4 P4 file and every manifest output re-hashes", not miss and bool(man.get("outputs")) and not drift,
    23	                      f"missing {miss}; changed since manifest {drift}; {len(man.get('outputs', []))} outputs"))
    24	        pc = ctx.text(daylib.rel(v, "post-checklist.md"))
    25	        ai = bool(man.get("ai_generated"))
    26	        parts.append((f"{v} post-checklist.md carries the AI label step when ai_generated is true", (not ai) or "AI label" in pc, f"ai_generated {ai}"))
    27	    # review.html
    28	    for v in vs[:1]:
    29	        t = ctx.text(daylib.rel(v, "review.html"))
    30	        ext = [u for u in re.findall(r"""(?:src|href)=["'](https?://[^"']+)""", t)] + re.findall(r"@import\s+url\(\s*['\"]?https?://[^)]+", t) + re.findall(r"""<script[^>]+src=["']https?://""", t)
    31	        loc = sorted({u for u in re.findall(r"""(?:src|href)=["']([^"'#:]+)["']""", t)})
    32	        gone = [u for u in loc if not ctx.exists(daylib.rel(v, u))]
    33	        ids = set(re.findall(r'id="([^"]+)"', t))
    34	        parts.append((f"{v} review.html is offline: no external script, stylesheet, image or media, and every local link resolves", bool(t) and not ext and not gone, f"external {ext[:3]}; unresolved {gone}; local links {loc}"))
    35	        parts.append((f"{v} review.html has every section (rights, proof, captions, compare, overlay, rules, privacy, QC, request, files)", not (set(SECTIONS) - ids), f"missing {sorted(set(SECTIONS) - ids)}"))
    36	        mm = re.search(r'<script id="data" type="application/json">(.*?)</script>', t, re.S)
    37	        try:
    38	            data = json.loads(mm.group(1)) if mm else {}
    39	        except ValueError:
    40	            data = {}
    41	        edl = ctx.json(daylib.rel(v, "edl.json"), {}) or {}
    42	        parts.append((f"{v} review.html lists nine rules and every cut of edl.json, each replayable 2 s either side",
    43	                      len(data.get("rules", [])) == 9 and len(data.get("cuts", [])) == len(edl.get("cuts", [])) > 0 and "replay 2 s either side" in t and "replayCut" in t,
    44	                      f"{len(data.get('rules', []))} rules; {len(data.get('cuts', []))} cuts vs edl {len(edl.get('cuts', []))}"))
    45	        parts.append((f"{v} review.html has the IG and TikTok overlay crops and the 'restore the word at 00:12' request box",
    46	                      "restore the word at 00:12" in t and bool(re.search(r"instagram|\bIG\b", t, re.I)) and "tiktok" in t.lower() and bool(data.get("zones")), f"zones {list((data.get('zones') or {}))}"))
    47	        parts.append((f"{v} review.html names the digest of the final it describes, and it matches the bytes on disk",
    48	                      data.get("final_sha256") == ctx.sha(daylib.rel(v, "final-9x16.mp4")), str(data.get("final_sha256"))[:16]))
    49	    # change requests
    50	    m1, m2, m3 = (ctx.sha(daylib.rel(v, "manifest.json")) for v in ("v1", "v2", "v3"))
    51	    c2 = ctx.json(f"{daylib.DAY}/change-request-v2.json", {}) or {}
    52	    c3 = ctx.json(f"{daylib.DAY}/change-request-v3.json", {}) or {}
    53	    parts.append(("a change request made v2 in 10 minutes or less and v1 is byte-for-byte intact (manifest hash on record equals the file now)",
    54	                  c2.get("wall_s", 9e9) <= 600 and c2.get("v1_manifest_sha256") == m1 and c2.get("v2_manifest_sha256") == m2 and c2.get("v1_unchanged") is True,
    55	                  f"wall {c2.get('wall_s')} s; v1 hash match {c2.get('v1_manifest_sha256') == m1}; v2 hash match {c2.get('v2_manifest_sha256') == m2}"))
    56	    parts.append(("a one-caption change made v3 in 5 minutes or less ('restore the word at 00:08'), v1 and v2 intact",
    57	                  c3.get("wall_s", 9e9) <= 300 and c3.get("v2_manifest_sha256") == m3 and c3.get("v1_manifest_sha256") == m2 and c3.get("v1_unchanged") is True and bool(c3.get("resolved")),
    58	                  f"wall {c3.get('wall_s')} s; {len(c3.get('resolved', []))} resolved; hashes {c3.get('v1_manifest_sha256') == m2}/{c3.get('v2_manifest_sha256') == m3}"))
    59	    f1, f2 = ctx.sha(daylib.rel("v1", "final-9x16.mp4")), ctx.sha(daylib.rel("v2", "final-9x16.mp4"))
    60	    parts.append(("v1 and v2 are different files: an approval bound to v1's bytes cannot cover v2", bool(f1) and bool(f2) and f1 != f2, f"{str(f1)[:12]} vs {str(f2)[:12]}"))
    61	    ad = ctx.json(f"{daylib.DAY}/approval-demo.json", {}) or {}
    62	    steps = ad.get("steps", [])
    63	    parts.append(("approval demo on record: v1 approved by a person, then the same approval refused for v2 and for any changed field",
    64	                  len(steps) >= 2 and steps[0].get("allowed") is True and all(s.get("allowed") is False for s in steps[1:3]) and ad.get("digests_differ") is True,
    65	                  f"allowed {[s.get('allowed') for s in steps]}"))
    66	    rt = ctx.json(f"{daylib.DAY}/recovery-test.json", {}) or {}
    67	    rp, ak = rt.get("replay", {}), rt.get("after_kill", {})
    68	    parts.append(("a killed render leaves no final, and the replay gives one canonical file: nothing partial left, same EDL, no model call",
    69	                  rt.get("ok") is True and ak.get("final_exists") is False and rp.get("files_in_out_dir") == ["final-9x16.mp4"] and not rp.get("partials_left")
    70	                  and rp.get("decodes") is True and (rt.get("edl_replay") or {}).get("identical_edl") is True and (rt.get("edl_replay") or {}).get("model_calls") == 0,
    71	                  f"kill exit {ak.get('exit')}, replay files {rp.get('files_in_out_dir')}, edl identical {(rt.get('edl_replay') or {}).get('identical_edl')}"))
    72	    parts.append(checklib.pytest_part(ctx, "pytest 03-pipelines/cut/tests (revise, replay, pack, review page)", "03-pipelines/cut/tests", min_tests=20))
    73	    return checklib.human(ctx, parts, record_ids=("D8-timed-review",), who="a reviewer who did not build the pack, plus a second person with a stopwatch")

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 03-pipelines/verify/daylib.py
nl -ba 03-pipelines/verify/ctx.py
nl -ba 03-pipelines/verify/checklib.py | sed -n '1,120p'
nl -ba 03-pipelines/verify/runner.py | sed -n '1,220p'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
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

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "rg -n 'rebrand|def cmd_|def .*check|tempfile|mkdtemp|write|output|stage|cache|render' 06-templates/motion/_tools/mb
head -n 100 06-templates/motion/_tools/mb
rg --files 03-pipelines/cut | head -n 80
rg -n '3\\.4|P4|quiet|negation|Rules 1|rules 1|watermark|D8-timed' 01-plan/SPEC.md 03-pipelines/cut 03-pipelines/verify/decisions.py
ls -la 07-outputs/acceptance-01/day01" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
6:  mb stage         build one HyperFrames project per block under the stage dir
7:  mb check         run `hyperframes check` on every staged block
8:  mb snap          write the five frames (0/25/50/75/100%) next to each block.html
15:  mb rebrand-test  change one token in a COPY of brand.json, re-render, prove every block changed
16:  mb all           sync, validate, lint-*, stage, check, snap, pack
17:Options: --root DIR (motion dir)  --brand FILE  --stage DIR  --only a,b
28:STAGE_DEFAULT = ME / "assets" / "generated" / "p05-motion-stage"
94:def cmd_sync(a):
105:            p.write_text(t2)
109:# ---------- stage ----------
122:<meta name="credit" content="zs-agent-business marketing-engine, block stage host">
136:def stage_one(a, name, vars_json=None):
138:    sd = Path(a.stage) / name
148:    (sd / "index.html").write_text(host_html(cid, dur, "compositions/block.html", vars_json))
149:    (sd / "hyperframes.json").write_text(json.dumps({"paths": {"blocks": "compositions", "components": "compositions/components", "assets": "assets"}, "media": {"autoProxy": True}}))
150:    (sd / "meta.json").write_text(json.dumps({"id": f"mb-{name}", "name": f"mb-{name}"}))
153:def cmd_stage(a):
155:        sd = stage_one(a, n)
156:    print(f"stage: {len(blocks(a.root, a.only))} projects under {a.stage}")
159:    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=timeout)
161:def cmd_check(a):
162:    cmd_stage(a)
166:        sd = Path(a.stage) / n
167:        r = run(["npx", "--yes", HF, "check", str(sd), "--no-cache"])   # --safe-zone defaults to all three platforms (tiktok, reels, shorts); it takes one value, so the default is the right call
182:    if not a.only:  # a partial run must not overwrite the full report
183:        (rep / "check-all.txt").write_text(f"npx {HF} check <stage>/<block>  (one HyperFrames project per block)\n\n" + "\n".join(out))
194:    sd = stage_one(a, name, vars_json)
197:    tmp = Path(a.stage) / f"_snap_{name}"
218:def cmd_snap(a):
329:def cmd_lint_motion(a):
351:def cmd_lint_copy(a):
376:def cmd_validate(a):
415:def cmd_overlay(a):
452:def check_zones(sz):
492:def cmd_phone_overlay(a):
515:    szp.write_text(json.dumps(sz, indent=2) + "\n")
518:def cmd_pack(a):
536:# ---------- rebrand test ----------
548:def cmd_rebrand(a):
549:    """Render a fresh baseline and a changed copy side by side, plus a control (the baseline rendered twice).
550:    A block passes only when the changed render differs from the fresh baseline and the control does not."""
551:    import tempfile
552:    work = Path(tempfile.mkdtemp(prefix="mb-rebrand-"))
566:        shutil.copytree(a.root, root2, ignore=shutil.ignore_patterns("frame-*.png", "contact-sheet.png", "_reports", "_tests", "__pycache__"))
567:        (d / "brand.json").write_text(json.dumps(brand_obj, indent=2))
570:        n2.root, n2.brand, n2.stage = str(root2), str(d / "brand.json"), str(d / "stage")
572:    print(f"rebrand-test: token {key}: {old} -> {a.value}   (work dir {work}; the real brand.json and blocks are untouched)")
593:        print(f"note: {n}: saved frame PNGs differ from a fresh render by up to {m:.2f}% (run `mb snap` to refresh them)")
594:    print(f"rebrand-test: {'PASS' if not failed else 'FAIL'}: {len(rows) - failed}/{len(rows)} blocks changed after editing one token in brand.json (fresh baseline and control rendered in the same run)")
597:    if a.only:        # a partial run must not overwrite the full report or its proof sheet
598:        print("rebrand-test: --only run, so _reports/rebrand-test.json and the before/after sheet were left as they were")
602:    (rep / "rebrand-test.json").write_text(json.dumps({
614:    sheet.save(rep / "rebrand-before-after.png")
618:def cmd_all(a):
624:    ap.add_argument("cmd", choices=["sync", "stage", "check", "snap", "lint-motion", "lint-copy", "validate", "overlay", "pack", "rebrand-test", "phone-overlay", "all"])
627:    ap.add_argument("--stage", default=str(STAGE_DEFAULT))
635:    a.root, a.brand, a.stage = str(Path(a.root).resolve()), str(Path(a.brand).resolve()), str(Path(a.stage).resolve())
636:    {"sync": cmd_sync, "stage": cmd_stage, "check": cmd_check, "snap": cmd_snap, "lint-motion": cmd_lint_motion,
638:     "rebrand-test": cmd_rebrand, "phone-overlay": cmd_phone_overlay, "all": cmd_all}[a.cmd](a)
#!/usr/bin/env -S uv run --quiet --python 3.12 --with pillow --with numpy python
"""mb: build, check and test the twelve motion blocks.

Usage (from anywhere):
  mb sync          inject brand.json tokens + shared base into every block.html
  mb stage         build one HyperFrames project per block under the stage dir
  mb check         run `hyperframes check` on every staged block
  mb snap          write the five frames (0/25/50/75/100%) next to each block.html
  mb lint-motion   fail on linear tweens on UI, ease-in on entrances, scale(0), long tweens
  mb lint-copy     fail on banned claims, prices and withheld names in block defaults
  mb validate      params.schema.json agrees with block.html variables; reference.json is real
  mb overlay       draw the adopted safe zone over a real block frame at 360x640
  mb phone-overlay --image shot.png --platform instagram   record a REAL phone screenshot as safe-zone evidence
  mb pack          contact sheet of all blocks x five frames
  mb rebrand-test  change one token in a COPY of brand.json, re-render, prove every block changed
  mb all           sync, validate, lint-*, stage, check, snap, pack
Options: --root DIR (motion dir)  --brand FILE  --stage DIR  --only a,b
"""
import argparse, json, os, re, shutil, subprocess, sys, textwrap, hashlib
from pathlib import Path

HF = "hyperframes@0.9.70"
GSAP = "https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"
HERE = Path(__file__).resolve().parent
ROOT_DEFAULT = HERE.parent
ME = ROOT_DEFAULT.parent.parent          # marketing-engine
BRAND_DEFAULT = ME / "05-brand" / "brand.json"
STAGE_DEFAULT = ME / "assets" / "generated" / "p05-motion-stage"
FRAME_PCT = [0, 25, 50, 75, 100]
CHANGE_PCT = 0.02  # percent of the 1080x1920 frame (about 400 pixels). Renders are deterministic, so an unchanged block differs by exactly 0.

def blocks(root, only=None):
    names = sorted(p.name for p in Path(root).iterdir() if p.is_dir() and (p / "block.html").exists())
    if only:
        want = only.split(",")
        names = [n for n in names if n in want]
    return names

def load_brand(path):
    return json.loads(Path(path).read_text())

# ---------- sync ----------
def font_faces(b):
    t = b["type"]
    d, body, mono = t["display"], t["body"], t["mono"]
    fam = d["family"]   # brand display name; its files are the fallback face until the licensed files arrive
    faces = [
        (fam, "normal", "300 700", d["file_normal"]),
        (fam, "italic", "300 700", d["file_italic"]),
        (body["family"], "normal", "100 900", body["file"]),
        (mono["family"], "normal", "100 700", mono["file"]),
    ]
    return "\n".join(
        f'@font-face{{font-family:"{f}";font-style:{s};font-weight:{w};src:url("{u}") format("woff2");font-display:block}}'
        for f, s, w, u in faces)

def tokens_css(b):
    c, t, r, v = b["color"], b["type"], b["radius"], b["video"]
    disp = f'"{t["display"]["family"]}",serif'
    lines = [f"--{k.replace('_','-')}:{val};" for k, val in c.items()]
    lines += [
        f"--font-display:{disp};",
        f'--font-body:"{t["body"]["family"]}",system-ui,sans-serif;',
        f'--font-mono:"{t["mono"]["family"]}",ui-monospace,monospace;',
        f'--mono-track:{t["mono"]["tracking_em"]}em;',
        f'--r-action:{r["action"]}px;--r-card:{r["card"]}px;',
        f'--hook-size:{t["hook"]["size_px"]}px;--hook-lh:{t["hook"]["line_height"]};--hook-track:{t["hook"]["tracking_em"]}em;',
        f'--cap-size:{t["caption"]["size_px"]}px;--cap-lh:{t["caption"]["line_height"]};--cap-weight:{t["caption"]["weight"]};',
        f'--display-weight:{t["display"]["weight"]};',
    ]
    return "#root{" + "".join(lines) + "}"

def brand_js(b):
    m = b["motion"]
    keep = {
        "brand_version": b["brand_version"],
        "name_approved": b["name_approved"], "price_approved": b["price_approved"],
        # a withheld name is never embedded in a block while the flag is false: a stale or leaked copy then holds nothing
        "name": b["name"] if b["name_approved"] is True else None,
        "product_name": b["product_name"] if b["name_approved"] is True else None,
        "motion": {k: m[k] for k in ["ease_arrive","ease_arrive_alt","ease_move","ease_exit","ease_draw","enter_s","move_s","exit_s","stagger_s","start_scale","enter_distance_px","max_tween_s"]},
        "color": b["color"],
        "caption": {"size_px": b["type"]["caption"]["size_px"], "max_lines": b["type"]["caption"]["max_lines"]},
        "hook_max_words": b["type"]["hook"]["max_words"],
    }
    return "const BRAND = " + json.dumps(keep, separators=(",", ":")) + ";"

def region(text, tag, body):
    pat = re.compile(rf"(/\*{re.escape(tag)}:begin\*/).*?(/\*{re.escape(tag)}:end\*/)", re.S)
    if not pat.search(text):
        raise SystemExit(f"missing /*{tag}:begin*/../*{tag}:end*/ in block")
    return pat.sub(lambda m: f"{m.group(1)}\n{body}\n{m.group(2)}", text)

def cmd_sync(a):
    b = load_brand(a.brand)
    shared = Path(a.root) / "_shared"
    css = font_faces(b) + "\n" + tokens_css(b) + "\n" + (shared / "base.css").read_text()
    js = brand_js(b) + "\n" + (shared / "base.js").read_text()
    n = 0
    for name in blocks(a.root, a.only):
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
03-pipelines/cut/tests/test_review_fixes.py
03-pipelines/cut/tests/__init__.py
03-pipelines/cut/tests/test_core.py
03-pipelines/cut/render.py
03-pipelines/cut/edl.py
03-pipelines/cut/jev.py
03-pipelines/cut/ingest.py
03-pipelines/cut/run.py
03-pipelines/cut/PIPELINE.md
03-pipelines/cut/pack.py
03-pipelines/verify/decisions.py:52:    {"id": "D8-timed-review", "rubric": ["D8"], "who": ["devin", "alex", "meagan"],
01-plan/SPEC.md:110:- It is true. Every line traces to an event in the day log (cut rule 9). A seeded lost negation in a test cut is caught.
01-plan/SPEC.md:182:| **TypeSafe Jev** | Every yes/no or ranking: idea gates, hype and promise checks, rules 1-9, hook pairs, inbox routing, frame checks (caption in safe zone, secrets on screen, person in an AI clip, cover title legible), approval-evidence check. | Never generation, maths or dates. Gate on yes/no. Rank by pairs. |
01-plan/SPEC.md:211:### 3.4 Pipelines
01-plan/SPEC.md:221:**P4 `cut` (on footage drop).** Trigger: files land in `assets/raw/day-NN/`, then `engine cut run --day NN`.
01-plan/SPEC.md:228:7. Tighten: cut dead air above 0.35 s to 0.15 s margins. Cut points only in silence. Fillers only where both margins hold. `auto-editor` is not used (it cut quiet real words). **A quiet-word check** compares original and post-cut transcripts; every lost content word needs an editor decision. A seeded lost negation must be caught.
01-plan/SPEC.md:238:QC checks (`qc.json`): container (1080x1920, H.264, yuv420p, constant 30 fps, AAC 48 kHz, duration in pillar range, no watermark); cuts (every cut in silence, no dead air over 0.6 s, `blackdetect` and `freezedetect` empty, no two kept segments with text similarity over 0.8); captions (re-transcribe the render: word error rate 2% or less, offset median 80 ms or less and p95 200 ms or less, no zero-duration cue, last spoken sentence covered, at most two displayed lines, inside safe zone, font 56 px or more, contrast 4.5:1 or more); hook (7 words or fewer, on screen 0.5-1.5 s, first spoken word by 0.4 s, day label present); rhythm (a visual change every 4 s or less); audio (-14 +/- 1 LUFS, true peak -1 dBTP or lower); rules 2 to 8 by Jev and regex; sensitive (zero unmasked hits).
01-plan/SPEC.md:244:**P5 `product` (sales film).** Path A, no speaker: `npx hyperframes@0.9.70 capture <demo-url>` and `agent-browser` read the real product (ZAB-39 demo first). Opus recreates the UI as HTML with our tokens and labels it "simplified". Path B, speaker: about 5 minutes of messy phone footage through P4 steps 1-7; the speaker is the hook and cut-backs. Output a 45-75 s 16:9 film, a 15-30 s 9:16 cutdown, a 1:1 render, `scenes.json` (editable scene sources), `fidelity.md` (every shown behaviour mapped to a real capture, build SHA or version and an action receipt; Jev compares each pair; at least three product states), `claims.md` (a person ticks every claim; narration-to-shot map). A scene corrected from a reviewer note re-renders with unaffected scene frames identical to v1. A launch asset claimed as canvas-made carries the canvas project ID, export receipt and tool trace. Acceptance-01 cannot establish the January 14 canvas milestone. Name and price render only when `brand.json` has `name_approved` or `price_approved` true, set by a person in a commit that cites the decision. Generative b-roll holds no person and no UI.
01-plan/SPEC.md:269:| `com.zs.zab.engine.cut` | On file drop in `assets/raw/` | P4 |
01-plan/SPEC.md:279:Every job writes a `runs` row, is idempotent (finds output there and exits 0), and persists the logical slot date and a last-success watermark so reopening the laptop catches up once. A failed job posts one line to `#agent-alerts` with the log path. A quiet scan makes no model call. Daily cut gets first call on quota; intel is weekly.
01-plan/SPEC.md:309:After approval the post pack goes to the poster's phone: MP4, caption text, cover, checklist. Transport order: Slack thread file if the bot can upload, else a private shared Drive folder, else AirDrop from Devin. F-09 picks the first that works. The poster posts from the native app and replies with the URL. The engine only ingests that receipt.
03-pipelines/cut/sensitive.py:1:"""Sensitive scan (SPEC 3.4 step 9, rule 8): frames at 2 fps, OCR plus patterns on every frame, a Jev image check on a
03-pipelines/cut/seeded.py:3:    run_all()         four seeded faults, each run through the real check: a lost negation in the audio, a spoken negation
03-pipelines/cut/seeded.py:57:    r = cm.sh(["uv", "run", "--no-project", "--python", "3.12", "--quiet", "--with", "pillow", "python", str(PLANT), str(dst), text,
03-pipelines/cut/seeded.py:70:# ---- (a) lost negation ---------------------------------------------------------------------------
03-pipelines/cut/seeded.py:74:    pass does to a quiet 'not'. Returns (new samples, the (s, e) spans removed)."""
03-pipelines/cut/seeded.py:97:def seeded_negation(day, root: Path | None = None) -> dict:
03-pipelines/cut/seeded.py:105:        raise cm.CutError("the script has no negation to seed")
03-pipelines/cut/seeded.py:122:        checks, quiet = ck.truth(seg_cues, hyp, loud)
03-pipelines/cut/seeded.py:124:        res[name] = {"negation_check_pass": checks[0]["pass"], "negation_detail": checks[0]["value"],
03-pipelines/cut/seeded.py:125:                     "quiet_words_pass": checks[1]["pass"], "lost": [x["word"] for x in quiet["lost"]],
03-pipelines/cut/seeded.py:127:                     "negation_cue_max_db": round(win(next(c for c in seg_cues if ck.squash(c["w"]) in ck.NEGATIONS)), 1)}
03-pipelines/cut/seeded.py:130:    caught = (not res["gated"]["negation_check_pass"]) and res["clean"]["negation_check_pass"]
03-pipelines/cut/seeded.py:131:    return {"id": "negation", "title": "a negation lost from the audio ('not' cut by a noise gate) must fail QC",
03-pipelines/cut/seeded.py:134:                       "real caption cues with the production quiet-word check"),
03-pipelines/cut/seeded.py:140:    """A spoken negation that is not in the script must stop the EDL build (it is never cut as a filler). Controls: a filler is cut and
03-pipelines/cut/seeded.py:160:    return {"id": "edl_negation", "title": "a spoken negation outside the script must stop the cut; a filler must not",
03-pipelines/cut/seeded.py:162:            "negation": neg, "filler_control": filler, "content_without_decision": content, "content_with_decision": decided, "caught": caught}
03-pipelines/cut/seeded.py:259:    fns = {"negation": seeded_negation, "edl_negation": seeded_edl, "secret": seeded_secret, "name": seeded_name}
03-pipelines/cut/seeded.py:282:        if t["id"] == "negation" and "gated" in t:
03-pipelines/cut/seeded.py:283:            out.append(f"      removed by the gate: {t['words_silenced_by_the_gate']}; clean control negation check pass="
03-pipelines/cut/seeded.py:284:                       f"{t['clean_control']['negation_check_pass']}; gated pass={t['gated']['negation_check_pass']} ({t['gated']['negation_detail']})")
03-pipelines/cut/seeded.py:286:        if t["id"] == "edl_negation" and "negation" in t:
03-pipelines/cut/seeded.py:287:            out.append(f"      negation built={t['negation']['built']} ({t['negation'].get('error', '')[:80]}); filler built={t['filler_control']['built']}")
03-pipelines/cut/cli.py:145:    p = sub.add_parser("seeded", help="seeded tests: lost negation, planted secret frame, planted product name must be caught")
03-pipelines/cut/cli.py:147:    p.add_argument("--only", choices=["negation", "secret", "name"])
03-pipelines/cut/timing.py:211:    r = cm.sh(["uv", "run", "--no-project", "--python", "3.12", "--quiet", "--with", "torch", "--with", "transformers",
03-pipelines/cut/rehearsal.py:3:Audio  macOS `say` reads the shot list (rehearsal_script.py): retakes, fillers, chatter, long pauses, one quiet
03-pipelines/cut/rehearsal.py:4:       negation. Pure standard library (WAV maths in `array`).
03-pipelines/cut/rehearsal.py:122:    r = subprocess.run(["uv", "run", "--no-project", "--python", "3.12", "--quiet", "--with", "pillow", "python", str(worker), str(spec)],
03-pipelines/cut/rehearsal.py:157:        "audio": "synthetic voice (macOS say, voices Samantha and Daniel) reading rehearsal_script.py: retakes, fillers, chatter, pauses and one quiet negation. Not a person. Internal only.",
03-pipelines/cut/rehearsal_script.py:5:with chatter, long pauses, a filler and one quiet negation. A synthetic voice (macOS `say`) reads it. The
03-pipelines/cut/rehearsal_script.py:46:def quiet_not(rate):
03-pipelines/cut/rehearsal_script.py:47:    """L2 with a quiet 'not': a real word spoken 16 dB under its neighbours."""
03-pipelines/cut/rehearsal_script.py:59:    T("L2-t1", "L2", quiet_not(150), "complete, slow, flat; quiet negation", 4.0),
03-pipelines/cut/rehearsal_script.py:61:    T("L2-t3", "L2", quiet_not(180), "complete and energetic; quiet negation", 5.5),
03-pipelines/cut/tests/test_review_fixes.py:25:    """B: a spoken negation that is not in the script must stop the build; a filler must not."""
03-pipelines/cut/tests/test_review_fixes.py:30:        self.assertFalse(r["negation"]["built"])
03-pipelines/cut/tests/test_review_fixes.py:31:        self.assertIn("negation", r["negation"]["error"].lower())
03-pipelines/cut/tests/test_core.py:17:def curve(spans: list[tuple[float, float]], total: float, loud=-20.0, quiet=-80.0) -> list[float]:
03-pipelines/cut/tests/test_core.py:19:    lv = [quiet] * int(total / HOP)
03-pipelines/cut/PIPELINE.md:13:    bin/engine cut seeded --day 01                     seeded tests: lost negation, planted secret frame, planted product name
03-pipelines/cut/run.py:1:"""The cut pipeline end to end: footage in, a review pack out (SPEC 3.4).
03-pipelines/cut/run.py:400:        quiet = qc["quiet_words"]
03-pipelines/cut/run.py:401:        atomic.atomic_write_text(pack_dir / "cut-sheet.md", pk.cut_sheet(int(day), version, script, inputs, edl, qc, quiet, rights, note))
03-pipelines/cut/pack.py:1:"""The review pack: the documents a person reads before approving (SPEC 3.4). Pure functions of the run's facts, so a
03-pipelines/cut/pack.py:109:def cut_sheet(day: int, version: int, script: dict, inputs: dict, edl: dict, qc: dict, quiet: dict, rights: dict, note: str | None) -> str:
03-pipelines/cut/pack.py:128:          f"Every caption word is audible in the shipped audio: {len(quiet['lost'])} lost, {len(quiet['lost_negations'])} negations lost, "
03-pipelines/cut/pack.py:129:          f"{len(quiet['misheard'])} words the transcript heard differently (sound present, locked to the script spelling).", ""]
03-pipelines/cut/pack.py:130:    for x in quiet["misheard"]:
03-pipelines/cut/render.py:131:    r = cm.sh(["uv", "run", "--no-project", "--python", "3.12", "--quiet", "--with", "pillow", "--with", "numpy",
03-pipelines/cut/render.py:239:               "--max-bitrate", "12M", "--quiet"], timeout=timeout)
03-pipelines/cut/edl.py:36:def quiet_point(lv, t: float, lo: float, hi: float) -> float:
03-pipelines/cut/edl.py:48:    """What an unscripted word is: a filler, a repeat or false start of a neighbouring kept word, a negation, or another
03-pipelines/cut/edl.py:50:    decision, and a negation never leaves (it changes what the speaker said)."""
03-pipelines/cut/edl.py:53:        return "negation"
03-pipelines/cut/edl.py:68:    """One dropped word, classified. A negation stops the cut; a content word without a decision stops it too."""
03-pipelines/cut/edl.py:69:    if kind == "negation":
03-pipelines/cut/edl.py:70:        raise cm.CutError(f"{take_id}: the speaker said {d['w']!r} at source {d['s']:.2f} s and it is not in the script. A negation is never "
03-pipelines/cut/edl.py:110:    cur_in = quiet_point(lv, first_w["s"] - pad, first_w["s"] - 2.0, first_w["s"] - 0.02)
03-pipelines/cut/edl.py:125:            out_t = quiet_point(lv, k["e"] + min(KEEP_PAD, 0.6 * p1), k["e"] + 0.04, between[0]["s"] - 0.04)
03-pipelines/cut/edl.py:126:            in_t = quiet_point(lv, nxt["s"] - min(KEEP_PAD, 0.6 * p2), between[-1]["e"] + 0.04, nxt["s"] - 0.04)
03-pipelines/cut/edl.py:137:            out_t = quiet_point(lv, k["e"] + KEEP_PAD, k["e"] + 0.04, nxt["s"] - 0.1)
03-pipelines/cut/edl.py:138:            in_t = quiet_point(lv, nxt["s"] - KEEP_PAD, out_t + 0.02, nxt["s"] - 0.04)
03-pipelines/cut/edl.py:147:        end_t = quiet_point(lv, end_t, last_w["e"] + 0.04, end_t + 0.2)
total 64
drwxr-xr-x@ 13 zero-suminc.  staff   416 Nov 19 09:40 .
drwxr-xr-x@ 12 zero-suminc.  staff   384 Nov 19 08:32 ..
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

codex
Several checks accept the pipeline’s own JSON claims without recomputing them. I’m testing those paths and checking for false failures on valid inputs, especially caption timing, human approvals, and the review pack.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "sed -n '211,245p' 01-plan/SPEC.md
nl -ba 06-templates/motion/_tools/mb | sed -n '136,218p'
nl -ba 06-templates/motion/_tools/mb | sed -n '319,415p'
nl -ba 06-templates/motion/_tools/mb | sed -n '536,617p'
nl -ba 03-pipelines/cut/tests/test_core.py | sed -n '1,260p'
nl -ba 03-pipelines/cut/tests/test_review_fixes.py | sed -n '1,225p'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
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

   136	def stage_one(a, name, vars_json=None):
   137	    cid, dur = block_meta(a.root, name)
   138	    sd = Path(a.stage) / name
   139	    if sd.exists():
   140	        shutil.rmtree(sd)
   141	    (sd / "compositions").mkdir(parents=True)
   142	    shutil.copy(Path(a.root) / name / "block.html", sd / "compositions" / "block.html")
   143	    (sd / "assets").mkdir()
   144	    os.symlink(fonts_dir(a), sd / "assets" / "fonts")
   145	    media = Path(a.root) / "_shared" / "media"
   146	    if media.exists():
   147	        os.symlink(media, sd / "assets" / "media")   # real capture stills a block references as assets/media/...
   148	    (sd / "index.html").write_text(host_html(cid, dur, "compositions/block.html", vars_json))
   149	    (sd / "hyperframes.json").write_text(json.dumps({"paths": {"blocks": "compositions", "components": "compositions/components", "assets": "assets"}, "media": {"autoProxy": True}}))
   150	    (sd / "meta.json").write_text(json.dumps({"id": f"mb-{name}", "name": f"mb-{name}"}))
   151	    return sd
   152	
   153	def cmd_stage(a):
   154	    for n in blocks(a.root, a.only):
   155	        sd = stage_one(a, n)
   156	    print(f"stage: {len(blocks(a.root, a.only))} projects under {a.stage}")
   157	
   158	def run(cmd, cwd=None, timeout=600):
   159	    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=timeout)
   160	
   161	def cmd_check(a):
   162	    cmd_stage(a)
   163	    out = []
   164	    bad = 0
   165	    for n in blocks(a.root, a.only):
   166	        sd = Path(a.stage) / n
   167	        r = run(["npx", "--yes", HF, "check", str(sd), "--no-cache"])   # --safe-zone defaults to all three platforms (tiktok, reels, shorts); it takes one value, so the default is the right call
   168	        txt = (r.stdout + r.stderr)
   169	        txt = re.sub(r"\x1b\[[0-9;]*m", "", txt)
   170	        status = "PASS" if r.returncode == 0 else "FAIL"
   171	        warn = len(re.findall(r"^\s+⚠", txt, re.M))
   172	        errs = len(re.findall(r"^\s+✗", txt, re.M))
   173	        sz_hits = len(re.findall(r"outside_safe_zone", txt))
   174	        if sz_hits:   # hyperframes only warns; the platform bands are a hard rule for us
   175	            status, bad = "FAIL", bad + 1
   176	            txt += f"\nmb: {sz_hits} outside_safe_zone finding(s): a block breaks the TikTok/Reels/Shorts clear bands"
   177	        bad += r.returncode != 0
   178	        out.append(f"===== {n}: {status} (exit {r.returncode}, {errs} errors, {warn} warnings)\n{txt.strip()}\n")
   179	        print(f"check {n}: {status} errors={errs} warnings={warn}")
   180	    rep = Path(a.root) / "_reports"
   181	    rep.mkdir(exist_ok=True)
   182	    if not a.only:  # a partial run must not overwrite the full report
   183	        (rep / "check-all.txt").write_text(f"npx {HF} check <stage>/<block>  (one HyperFrames project per block)\n\n" + "\n".join(out))
   184	    if bad:
   185	        sys.exit(1)
   186	
   187	# ---------- snap ----------
   188	def frame_times(dur):
   189	    ts = [round(dur * p / 100, 3) for p in FRAME_PCT]
   190	    ts[-1] = round(dur - 1 / 30, 3)   # last drawn frame
   191	    return ts
   192	
   193	def snap_block(a, name, outdir=None, vars_json=None):
   194	    sd = stage_one(a, name, vars_json)
   195	    cid, dur = block_meta(a.root, name)
   196	    ts = frame_times(dur)
   197	    tmp = Path(a.stage) / f"_snap_{name}"
   198	    if tmp.exists():
   199	        shutil.rmtree(tmp)
   200	    r = run(["npx", "--yes", HF, "snapshot", str(sd), "--at", ",".join(map(str, ts)), "--no-end", "-o", str(tmp), "--json"], timeout=300)
   201	    if r.returncode != 0:
   202	        raise SystemExit(f"snapshot failed for {name}:\n{r.stdout}\n{r.stderr}")
   203	    pngs = sorted(p for p in tmp.glob("*.png") if not p.name.startswith("contact"))
   204	    if len(pngs) != 5:
   205	        raise SystemExit(f"{name}: expected 5 frames, got {[p.name for p in pngs]}")
   206	    # order by the time in the name
   207	    def key(p):
   208	        m = re.search(r"([\d.]+)s", p.name)
   209	        return float(m.group(1)) if m else 0
   210	    pngs.sort(key=key)
   211	    dest = Path(outdir) if outdir else Path(a.root) / name
   212	    dest.mkdir(parents=True, exist_ok=True)
   213	    for p, pct in zip(pngs, FRAME_PCT):
   214	        shutil.copy(p, dest / f"frame-{pct:03d}.png")
   215	    shutil.rmtree(tmp)
   216	    return dest
   217	
   218	def cmd_snap(a):
   319	                    errs.append(f"{name}: script line {i}: tween {max(vals):g}s exceeds max_tween_s {max_t}s (mark /*long*/ if a deliberate marketing hold)")
   320	    for i, line in enumerate(style.splitlines(), 1):
   321	        if re.search(r"(transition|animation)[^;]*\blinear\b", line) and "constant-motion" not in line:
   322	            errs.append(f"{name}: style line {i}: linear CSS timing on UI: {line.strip()[:90]}")
   323	        if re.search(r"transition\s*:\s*all", line):
   324	            errs.append(f"{name}: style line {i}: transition: all is banned")
   325	        if re.search(r"scale\(0\)", line):
   326	            errs.append(f"{name}: style line {i}: scale(0) is banned")
   327	    return errs, warns
   328	
   329	def cmd_lint_motion(a):
   330	    b = load_brand(a.brand)
   331	    errs = []
   332	    for k, v in b["motion"].items():  # the tokens themselves must be clean before any block uses them
   333	        if k.startswith("ease_") and isinstance(v, str):
   334	            if re.search(r"^(none|linear)$|bounce|elastic|back", v) or (k != "ease_exit" and v.endswith(".in")):
   335	                errs.append(f"brand.json motion.{k} = {v!r}: linear, bounce, elastic, back, or ease-in on a non-exit token")
   336	    # helpers once
   337	    base = (Path(a.root) / "_shared" / "base.js").read_text()
   338	    base_wrapped = "<script>" + base + "</script>"
   339	    e, _ = lint_block("_shared/base.js", base_wrapped.replace("/*exit*/", "/*exit*/"), b)
   340	    # base.js legitimately holds the exit ease via BRAND token (no literal ease string), so lint literal text
   341	    errs += e
   342	    for n in blocks(a.root, a.only):
   343	        e, _ = lint_block(n, (Path(a.root) / n / "block.html").read_text(), b)
   344	        errs += e
   345	    if errs:
   346	        print("\n".join(errs))
   347	        print(f"lint-motion: FAIL ({len(errs)} findings)")
   348	        sys.exit(1)
   349	    print(f"lint-motion: PASS ({len(blocks(a.root, a.only))} blocks + base.js: no linear tween on UI, no ease-in outside exits, no scale(0), no loops, no bounce, no tween over {b['motion']['max_tween_s']}s unless marked /*long*/, no computed duration or ease)")
   350	
   351	def cmd_lint_copy(a):
   352	    claims = (Path(a.brand).parent / "claims.md").read_text()
   353	    spec = json.loads(re.search(r"```json\n(.*?)```", claims, re.S).group(1))
   354	    errs = []
   355	    for n in blocks(a.root, a.only):
   356	        t = (Path(a.root) / n / "block.html").read_text()
   357	        m = re.search(r"data-composition-variables='(.*?)'", t, re.S)
   358	        vars_ = json.loads(m.group(1)) if m else []
   359	        for v in vars_:
   360	            d = str(v.get("default", ""))
   361	            low = d.lower()
   362	            for ph in spec["banned_phrases"]:
   363	                if re.search(rf"(?<![a-z]){re.escape(ph)}(?![a-z])", low):
   364	                    errs.append(f"{n}: default of '{v['id']}' contains banned phrase '{ph}': {d!r}")
   365	            for pat in spec["banned_patterns"] + spec.get("price_patterns", []):
   366	                if re.search(pat, d, re.I):
   367	                    errs.append(f"{n}: default of '{v['id']}' matches banned pattern {pat}: {d!r}")
   368	            if v["id"] == "hook" or v["id"] == "text" and n == "hook-title":
   369	                if len(d.split()) > 7:
   370	                    errs.append(f"{n}: hook default has more than 7 words: {d!r}")
   371	    if errs:
   372	        print("\n".join(errs)); print("lint-copy: FAIL"); sys.exit(1)
   373	    print(f"lint-copy: PASS ({len(blocks(a.root, a.only))} blocks: no banned claim, no price, hook <= 7 words)")
   374	
   375	# ---------- validate ----------
   376	def cmd_validate(a):
   377	    errs = []
   378	    for n in blocks(a.root, a.only):
   379	        d = Path(a.root) / n
   380	        t = (d / "block.html").read_text()
   381	        m = re.search(r"data-composition-variables='(.*?)'", t, re.S)
   382	        vars_ = json.loads(m.group(1)) if m else []
   383	        try:
   384	            sch = json.loads((d / "params.schema.json").read_text())
   385	        except Exception as e:
   386	            errs.append(f"{n}: params.schema.json unreadable: {e}"); continue
   387	        props = sch.get("properties", {})
   388	        ids = {v["id"] for v in vars_}
   389	        if ids != set(props):
   390	            errs.append(f"{n}: variables {sorted(ids)} != schema properties {sorted(props)}")
   391	        for v in vars_:
   392	            pd = props.get(v["id"], {}).get("default")
   393	            if pd != v["default"]:
   394	                errs.append(f"{n}: default of '{v['id']}' differs between block.html and params.schema.json")
   395	        try:
   396	            ref = json.loads((d / "reference.json").read_text())
   397	            if not ref.get("references") or not all(r.get("url", "").startswith("http") and r.get("what_we_took") for r in ref["references"]):
   398	                errs.append(f"{n}: reference.json needs references[] with url and what_we_took")
   399	        except Exception as e:
   400	            errs.append(f"{n}: reference.json unreadable: {e}")
   401	        for pct in FRAME_PCT:
   402	            if not (d / f"frame-{pct:03d}.png").exists() and a.need_frames:
   403	                errs.append(f"{n}: missing frame-{pct:03d}.png")
   404	        for tag in ["brand", "brand-js"]:
   405	            if f"/*{tag}:begin*/" not in t:
   406	                errs.append(f"{n}: no {tag} region")
   407	    szp = Path(a.brand).parent / "safe-zones.json"
   408	    if szp.exists():
   409	        errs += check_zones(json.loads(szp.read_text()))
   410	    if errs:
   411	        print("\n".join(errs)); print("validate: FAIL"); sys.exit(1)
   412	    print(f"validate: PASS ({len(blocks(a.root, a.only))} blocks: schema == variables, real reference, regions present; safe-zones.json == intersection of the platform bands)")
   413	
   414	# ---------- overlay / pack ----------
   415	def cmd_overlay(a):
   536	# ---------- rebrand test ----------
   537	def img_diff(p1, p2):
   538	    import numpy as np
   539	    from PIL import Image
   540	    x = np.asarray(Image.open(p1).convert("RGB"), dtype=np.int16)
   541	    y = np.asarray(Image.open(p2).convert("RGB"), dtype=np.int16)
   542	    d = np.abs(x - y).sum(axis=2)
   543	    return float((d > 12).mean() * 100), float(d.mean())
   544	
   545	def sha(p):
   546	    return hashlib.sha256(Path(p).read_bytes()).hexdigest()[:16]
   547	
   548	def cmd_rebrand(a):
   549	    """Render a fresh baseline and a changed copy side by side, plus a control (the baseline rendered twice).
   550	    A block passes only when the changed render differs from the fresh baseline and the control does not."""
   551	    import tempfile
   552	    work = Path(tempfile.mkdtemp(prefix="mb-rebrand-"))
   553	    base_b = load_brand(a.brand)
   554	    key = a.token                      # e.g. color.accent
   555	    path = key.split(".")
   556	    b2 = json.loads(json.dumps(base_b))
   557	    cur = b2
   558	    for p in path[:-1]:
   559	        cur = cur[p]
   560	    old = cur[path[-1]]
   561	    cur[path[-1]] = a.value
   562	    ns = {}
   563	    for tag, brand_obj in (("base", base_b), ("changed", b2)):
   564	        d = work / tag
   565	        root2 = d / "motion"
   566	        shutil.copytree(a.root, root2, ignore=shutil.ignore_patterns("frame-*.png", "contact-sheet.png", "_reports", "_tests", "__pycache__"))
   567	        (d / "brand.json").write_text(json.dumps(brand_obj, indent=2))
   568	        shutil.copytree(fonts_dir(a), d / "fonts")
   569	        n2 = argparse.Namespace(**vars(a))
   570	        n2.root, n2.brand, n2.stage = str(root2), str(d / "brand.json"), str(d / "stage")
   571	        ns[tag] = n2
   572	    print(f"rebrand-test: token {key}: {old} -> {a.value}   (work dir {work}; the real brand.json and blocks are untouched)")
   573	    cmd_sync(ns["base"]); cmd_sync(ns["changed"])
   574	    rows, failed, drift = [], 0, []
   575	    for n in blocks(a.root, a.only):
   576	        fb, fc, fk = work / "frames-base" / n, work / "frames-changed" / n, work / "frames-control" / n
   577	        snap_block(ns["base"], n, outdir=fb)
   578	        snap_block(ns["changed"], n, outdir=fc)
   579	        snap_block(ns["base"], n, outdir=fk)
   580	        per = [img_diff(fb / f"frame-{pct:03d}.png", fc / f"frame-{pct:03d}.png")[0] for pct in FRAME_PCT]
   581	        ctl = [img_diff(fb / f"frame-{pct:03d}.png", fk / f"frame-{pct:03d}.png")[0] for pct in FRAME_PCT]
   582	        saved = [img_diff(Path(a.root) / n / f"frame-{pct:03d}.png", fb / f"frame-{pct:03d}.png")[0] for pct in FRAME_PCT if (Path(a.root) / n / f"frame-{pct:03d}.png").exists()]
   583	        if saved and max(saved) > CHANGE_PCT:
   584	            drift.append((n, max(saved)))
   585	        changed = sum(1 for x in per if x > CHANGE_PCT)
   586	        ok = max(per) > CHANGE_PCT and max(ctl) <= CHANGE_PCT
   587	        failed += 0 if ok else 1
   588	        rows.append((n, per, ctl, changed, ok, {"block_html": sha(ns["base"].root + f"/{n}/block.html"), "block_html_changed": sha(ns["changed"].root + f"/{n}/block.html")}))
   589	    print(f"{'block':<20} " + " ".join(f"{p:>6}%" for p in FRAME_PCT) + "   frames_changed  control_max  verdict   (cells = % of pixels that differ from the fresh baseline)")
   590	    for n, per, ctl, changed, ok, _h in rows:
   591	        print(f"{n:<20} " + " ".join(f"{x:7.2f}" for x in per) + f"   {changed}/5            {max(ctl):5.2f}        {'CHANGED' if ok else 'FAIL'}")
   592	    for n, m in drift:
   593	        print(f"note: {n}: saved frame PNGs differ from a fresh render by up to {m:.2f}% (run `mb snap` to refresh them)")
   594	    print(f"rebrand-test: {'PASS' if not failed else 'FAIL'}: {len(rows) - failed}/{len(rows)} blocks changed after editing one token in brand.json (fresh baseline and control rendered in the same run)")
   595	    rep = Path(a.root) / "_reports"
   596	    rep.mkdir(exist_ok=True)
   597	    if a.only:        # a partial run must not overwrite the full report or its proof sheet
   598	        print("rebrand-test: --only run, so _reports/rebrand-test.json and the before/after sheet were left as they were")
   599	        if failed:
   600	            sys.exit(1)
   601	        return
   602	    (rep / "rebrand-test.json").write_text(json.dumps({
   603	        "token": key, "old": old, "new": a.value,
   604	        "inputs": {"brand_base_sha256_16": sha(ns["base"].brand), "brand_changed_sha256_16": sha(ns["changed"].brand), "hyperframes": HF},
   605	        "rows": [{"block": n, "pct_pixels_changed_vs_fresh_baseline": dict(zip(FRAME_PCT, per)), "control_pct_vs_fresh_baseline": dict(zip(FRAME_PCT, ctl)), "changed": ok, "inputs": h} for n, per, ctl, _c, ok, h in rows],
   606	        "saved_frames_stale": [{"block": n, "max_pct": m} for n, m in drift]}, indent=2))
   607	    # side-by-side proof sheet: fresh baseline above, changed below
   608	    from PIL import Image
   609	    tw, th = 216, 384
   610	    sheet = Image.new("RGB", (len(rows) * (tw + 8) + 8, 2 * (th + 8) + 8), (5, 5, 5))
   611	    for i, (n, *_r) in enumerate(rows):
   612	        sheet.paste(Image.open(work / "frames-base" / n / "frame-100.png").convert("RGB").resize((tw, th)), (8 + i * (tw + 8), 8))
   613	        sheet.paste(Image.open(work / "frames-changed" / n / "frame-100.png").convert("RGB").resize((tw, th)), (8 + i * (tw + 8), th + 16))
   614	    sheet.save(rep / "rebrand-before-after.png")
   615	    if failed:
   616	        sys.exit(1)
   617	
     1	"""Core logic of the cut pipeline: take mapping, the EDL (cuts only in pauses, on the frame grid, never inside a word),
     2	restore requests, take choice with a failing model, atomic publish, sensitive-scan patterns and masks."""
     3	from __future__ import annotations
     4	
     5	import tempfile
     6	import unittest
     7	from pathlib import Path
     8	
     9	from _lib import atomic
    10	from cut import common as cm
    11	from cut import edl as E
    12	from cut import run, sensitive, takes as tk, timing
    13	
    14	HOP = timing.HOP
    15	
    16	
    17	def curve(spans: list[tuple[float, float]], total: float, loud=-20.0, quiet=-80.0) -> list[float]:
    18	    """A 10 ms loudness curve: `loud` dB inside each span, silence outside."""
    19	    lv = [quiet] * int(total / HOP)
    20	    for a, b in spans:
    21	        for i in range(int(a / HOP), int(b / HOP)):
    22	            lv[i] = loud
    23	    return lv
    24	
    25	
    26	def mk_words(spec: list[tuple[str, float, float]]) -> list[dict]:
    27	    return [{"w": w, "s": s, "e": e, "chunk": 0, "p": 0.9} for w, s, e in spec]
    28	
    29	
    30	SCRIPT = [{"id": "L1", "text": "We do not have a name yet."}, {"id": "L2", "text": "What should we build next?"}]
    31	
    32	
    33	def fixture():
    34	    # L1 take: "we do um not have a name yet" with a filler between do and not, pauses either side
    35	    ws = mk_words([("we", 1.0, 1.2), ("do", 1.25, 1.45), ("um", 1.85, 2.05), ("not", 2.45, 2.65), ("have", 2.7, 2.9),
    36	                   ("a", 2.92, 3.0), ("name", 3.02, 3.3), ("yet", 3.32, 3.6),
    37	                   ("what", 6.0, 6.2), ("should", 6.22, 6.45), ("we", 6.47, 6.6), ("build", 6.62, 6.9), ("next", 6.92, 7.2)])
    38	    for i, w in enumerate(ws):
    39	        w["chunk"] = 0 if i < 8 else 1
    40	    lv = curve([(1.0, 1.45), (1.85, 2.05), (2.45, 3.6), (6.0, 7.2)], 9.0)
    41	    return ws, lv
    42	
    43	
    44	class EdlTests(unittest.TestCase):
    45	    def setUp(self):
    46	        self.words, self.lv = fixture()
    47	        self.takes, _ = tk.map_takes(self.words, SCRIPT)
    48	        self.byid = {t["id"]: t for t in self.takes}
    49	
    50	    def build(self, **kw):
    51	        return E.build_edl(self.byid, {"L1": "L1-t1", "L2": "L2-t1"}, ["L1", "L2"], self.lv, 9.0, **kw)
    52	
    53	    def test_takes_map_to_lines(self):
    54	        self.assertEqual(sorted(self.byid), ["L1-t1", "L2-t1"])
    55	        self.assertEqual(self.byid["L1-t1"]["align"]["fillers"][0]["w"], "um")
    56	
    57	    def test_filler_removed_and_cut_sits_in_silence(self):
    58	        edl = self.build()
    59	        self.assertTrue(any("um" in r["what"] for r in edl["removed"]))
    60	        for c in edl["cuts"]:
    61	            self.assertTrue(c["in_silence"], c)
    62	        words = [w["w"] for w in edl["words"]]
    63	        self.assertNotIn("um", words)
    64	        self.assertEqual(words[:3], ["We", "do", "not"][:0] or words[:3])   # script spelling kept
    65	        self.assertIn("not", words)
    66	
    67	    def test_cuts_on_frame_grid_and_no_word_cut(self):
    68	        edl = self.build()
    69	        for s in edl["segments"]:
    70	            for k in ("src_in", "src_out"):
    71	                self.assertAlmostEqual(s[k] * cm.FPS, round(s[k] * cm.FPS), places=3)
    72	            for w in s["words"]:
    73	                self.assertGreaterEqual(w["src_s"], s["src_in"] - 1e-6)
    74	                self.assertLessEqual(w["src_e"], s["src_out"] + 1e-6)
    75	
    76	    def test_same_inputs_same_edl(self):
    77	        self.assertEqual(self.build(), self.build())
    78	
    79	    def test_restore_keeps_the_filler(self):
    80	        base = self.build()
    81	        r = next(x for x in base["removed"] if "um" in x["what"])
    82	        kept = self.build(restore=(r["src_s"],))
    83	        self.assertFalse(any("um" in x["what"] for x in kept["removed"]))
    84	        self.assertIn("um", [w["w"] for w in kept["words"]])
    85	        self.assertGreater(kept["duration"], base["duration"])
    86	
    87	    def test_resolve_restore_picks_nearest_word(self):
    88	        base = self.build()
    89	        got = run.resolve_restore(base, [base["cuts"][0]["out_t"]])
    90	        self.assertEqual(len(got), 1)
    91	        self.assertIn("um", got[0]["what"])
    92	
    93	    def test_pause_without_margin_refuses(self):
    94	        words = mk_words([("we", 1.0, 1.2), ("um", 1.21, 1.3), ("do", 1.31, 1.5), ("not", 1.6, 1.8), ("have", 1.9, 2.1), ("a", 2.15, 2.2),
    95	                          ("name", 2.25, 2.5), ("yet", 2.55, 2.8)])
    96	        lv = curve([(1.0, 2.8)], 4.0)
    97	        tks, _ = tk.map_takes(words, SCRIPT[:1])
    98	        with self.assertRaises(cm.CutError):
    99	            E.plan_take(tks[0], lv, first=True, last=True)
   100	
   101	
   102	class ChoiceTests(unittest.TestCase):
   103	    def cands(self):
   104	        good = {"id": "L1-t2", "line": "L1", "s": 5, "e": 8, "complete": True, "coverage": 1.0, "subs": 0, "unheard": 0, "fillers": 0,
   105	                "extra": 0, "cuttable": True, "mean_p": 0.9, "rms_db": -20, "score": 5.0, "heard": "x"}
   106	        bad = dict(good, id="L1-t1", complete=False, coverage=0.6, score=9.0)
   107	        return {"L1": [bad, good]}
   108	
   109	    def test_model_may_not_pick_an_incomplete_take(self):
   110	        out = tk.choose(self.cands(), ask_model=lambda p: '{"picks": {"L1": "L1-t1"}, "reasons": {"L1": "x"}}')
   111	        self.assertEqual(out["L1"]["pick"], "L1-t2")
   112	        self.assertEqual(out["L1"]["source"], "score")
   113	
   114	    def test_model_failure_falls_back_to_score(self):
   115	        def boom(p):
   116	            raise RuntimeError("down")
   117	        out = tk.choose(self.cands(), ask_model=boom)
   118	        self.assertEqual(out["L1"]["pick"], "L1-t2")
   119	        self.assertIn("score used", out["_note"])
   120	
   121	    def test_no_complete_take_says_film_again(self):
   122	        c = self.cands()
   123	        c["L1"] = [c["L1"][0]]
   124	        with self.assertRaises(cm.CutError):
   125	            tk.choose(c)
   126	
   127	
   128	class NoteTests(unittest.TestCase):
   129	    def test_restore_time(self):
   130	        self.assertEqual(run.parse_note("restore the word at 00:12")["restore_at"], [12])
   131	        self.assertEqual(run.parse_note("please restore the word at 1:05")["restore_at"], [65])
   132	
   133	    def test_take_swap_and_hook(self):
   134	        o = run.parse_note("use L3-t2. hook: Day one starts here")
   135	        self.assertEqual(o["picks"], {"L3": "L3-t2"})
   136	        self.assertEqual(o["hook"], "Day one starts here")
   137	
   138	    def test_question_emphasis(self):
   139	        self.assertEqual(run.display_question("What should we build next?"), "What should we build *next*?")
   140	
   141	
   142	class PublishTests(unittest.TestCase):
   143	    def test_bad_decode_publishes_nothing(self):
   144	        with tempfile.TemporaryDirectory() as d:
   145	            d = Path(d)
   146	            staged, dest = d / "s.partial.mp4", d / "final.mp4"
   147	            staged.write_bytes(b"not a video")
   148	            with self.assertRaises(Exception):
   149	                atomic.publish(staged, dest, decode=cm_decode_fail)
   150	            self.assertFalse(dest.exists())
   151	            self.assertTrue(staged.exists())
   152	
   153	    def test_good_publish_is_one_file(self):
   154	        with tempfile.TemporaryDirectory() as d:
   155	            d = Path(d)
   156	            staged, dest = d / "s.partial.mp4", d / "final.mp4"
   157	            staged.write_bytes(b"x" * 10)
   158	            atomic.publish(staged, dest, decode=lambda p: None)
   159	            self.assertEqual(sorted(p.name for p in d.iterdir()), ["final.mp4"])
   160	
   161	
   162	def cm_decode_fail(p):
   163	    raise ValueError("cannot decode")
   164	
   165	
   166	def fake(*parts: str) -> str:
   167	    return "".join(parts)
   168	
   169	
   170	class SensitiveTests(unittest.TestCase):
   171	    def test_pattern_hits(self):
   172	        key = fake("sk", "-", "planted", "-", "Z9x8Y7w6V5u4T3s2R1")
   173	        kinds = {k for k, _ in sensitive.line_hits(f"API_KEY={key}")}
   174	        self.assertTrue(kinds)
   175	        self.assertTrue({k for k, _ in sensitive.line_hits("mail alex" + "@" + "example.com now")} & {"email"})
   176	        self.assertTrue({k for k, _ in sensitive.line_hits("call 310-555-0142")} & {"phone"})
   177	
   178	    def test_ocr_spaced_key_value_still_hits(self):
   179	        self.assertTrue({k for k, _ in sensitive.line_hits("OPENAI_API_KEY=s k-p Lanted-A1b2C3d4E5f6G7h8")} & {"secret_assign"})
   180	
   181	    def test_ocr_dashes_do_not_hide_a_key(self):
   182	        """Found by the seeded test: tesseract read the hyphens of a key as em dashes and the pattern missed it."""
   183	        dashed = fake("sk", "\u2014", "planted", "\u2014", "A1b2C3d4E5f6G7h8I9")
   184	        self.assertTrue({k for k, _ in sensitive.line_hits(dashed)} & {"generic_key"})
   185	        self.assertTrue({k for k, _ in sensitive.line_hits("OPENAI_API_KEY=" + dashed)})
   186	        self.assertTrue({k for k, _ in sensitive.line_hits("STRIPE_SECRET: abcd1234efgh5678")} & {"secret_assign"})
   187	
   188	    def test_ordinary_terminal_text_is_clean(self):
   189	        for t in ("bin/engine pipelines lint", "ok 38 checks passed in 4.2s", "a1b2c3d fix(gate): digest binds bytes", "version 0.9.70"):
   190	            self.assertEqual(sensitive.line_hits(t), [], t)
   191	
   192	    def test_preview_never_holds_the_secret(self):
   193	        key = fake("sk", "-", "planted", "-", "Z9x8Y7w6V5u4T3s2R1")
   194	        for _, prev in sensitive.line_hits(key):
   195	            self.assertNotIn("Z9x8Y7w6V5u4T3s2R1", prev)
   196	
   197	    def test_mask_plan_bridges_an_ocr_flicker(self):
   198	        """Found by the seeded test: OCR missed the middle frame of a 3 s secret, boxes jittered, and the gap stayed unmasked."""
   199	        hits = [{"t": 5.0, "kind": "k", "bbox": [88, 742, 994, 790]}, {"t": 5.5, "kind": "k", "bbox": [88, 744, 1094, 788]},
   200	                {"t": 6.5, "kind": "k", "bbox": [88, 746, 992, 789]}, {"t": 7.0, "kind": "k", "bbox": [76, 745, 978, 793]}]
   201	        plan = sensitive.mask_plan(hits)
   202	        self.assertEqual(len(plan), 1)
   203	        self.assertLessEqual(plan[0]["t0"], 4.75)
   204	        self.assertGreaterEqual(plan[0]["t1"], 7.25)
   205	        self.assertLessEqual(plan[0]["box"][2], 1080)
   206	        self.assertLessEqual(plan[0]["box"][0], 76)
   207	
   208	    def test_mask_plan_merges_neighbouring_frames(self):
   209	        hits = [{"t": 3.0, "kind": "x", "bbox": [100, 100, 400, 140]}, {"t": 3.5, "kind": "x", "bbox": [100, 100, 400, 140]},
   210	                {"t": 9.0, "kind": "y", "bbox": None}]
   211	        plan = sensitive.mask_plan(hits)
   212	        self.assertEqual(len(plan), 1)
   213	        self.assertLessEqual(plan[0]["t0"], 2.75)
   214	        self.assertGreaterEqual(plan[0]["t1"], 3.75)
   215	
   216	    def test_finish_marks_masked_only_when_second_pass_is_clean(self):
   217	        h = {"t": 3.0, "kind": "x", "source": "ocr", "preview": "p", "bbox": [100, 100, 400, 140], "status": "unmasked"}
   218	        first = {"hits": [h], "frames": 10}
   219	        masks = sensitive.mask_plan([h])
   220	        clean = {"hits": [], "unmasked_hits": 0, "frames": 10}
   221	        self.assertEqual(sensitive.finish(first, clean, masks)["masked_hits"], 1)
   222	        again = {"hits": [dict(h)], "unmasked_hits": 1, "frames": 10}
   223	        self.assertEqual(sensitive.finish(first, again, masks)["masked_hits"], 0)
   224	        self.assertIsNone(sensitive.finish(first, clean, masks)["human_tick"])
   225	
   226	
   227	class TimingTests(unittest.TestCase):
   228	    def test_words_land_inside_the_sound_in_order(self):
   229	        lv = curve([(1.0, 2.0)], 3.0)
   230	        spans = timing.lay_words(lv, ["one", "two", "three"], 0, len(lv))
   231	        self.assertEqual(len(spans), 3)
   232	        self.assertGreaterEqual(spans[0][0], 0.99)
   233	        self.assertLessEqual(spans[-1][1], 2.01)
   234	        for a, b in zip(spans, spans[1:]):
   235	            self.assertLessEqual(a[1], b[0] + 1e-6)
   236	
   237	
   238	if __name__ == "__main__":
   239	    unittest.main()
     1	"""Regression tests for the P06 review (B1-B8, W1-W18). Each one names the failure it guards."""
     2	from __future__ import annotations
     3	
     4	import ast
     5	import json
     6	import os
     7	import shutil
     8	import subprocess
     9	import sys
    10	import tempfile
    11	import time
    12	import unittest
    13	from pathlib import Path
    14	
    15	from _lib import envsafe
    16	from _lib.paths import engine_root
    17	from cut import common as cm
    18	from cut import edl as E
    19	from cut import ingest, render as rnd, run, sensitive, seeded
    20	
    21	PIPES = Path(__file__).resolve().parents[2]
    22	
    23	
    24	class NegationThroughBuildEdl(unittest.TestCase):
    25	    """B: a spoken negation that is not in the script must stop the build; a filler must not."""
    26	
    27	    def test_seeded_edl_case_is_caught(self):
    28	        r = seeded.seeded_edl()
    29	        self.assertTrue(r["caught"], r)
    30	        self.assertFalse(r["negation"]["built"])
    31	        self.assertIn("negation", r["negation"]["error"].lower())
    32	        self.assertTrue(r["filler_control"]["built"])
    33	
    34	    def test_content_word_needs_a_decision_and_it_is_recorded(self):
    35	        r = seeded.seeded_edl()
    36	        self.assertFalse(r["content_without_decision"]["built"])
    37	        self.assertEqual(r["content_with_decision"]["removed_words"][0]["decision"], "off-topic aside")
    38	
    39	
    40	class ParseDecide(unittest.TestCase):
    41	    def test_good(self):
    42	        d = run.parse_decide(["L3-t2:Basically:an unscripted aside", "l4-t1:well:filler like"])
    43	        self.assertEqual(d[0], {"take": "L3-t2", "word": "basically", "reason": "an unscripted aside"})
    44	        self.assertEqual(d[1]["take"], "L4-t1")
    45	
    46	    def test_bad_shapes_raise(self):
    47	        for bad in ("L3-t2:word", "word:why", "L3-t2::why", "L3:word:why"):
    48	            with self.assertRaises(cm.CutError, msg=bad):
    49	                run.parse_decide([bad])
    50	
    51	    def test_note_decide(self):
    52	        o = run.parse_note("decide L3-t2: basically : an aside; restore the word at 00:12")
    53	        self.assertEqual(o["decisions"][0]["word"], "basically")
    54	        self.assertEqual(o["restore_at"], [12])
    55	
    56	
    57	class ExcerptIntervals(unittest.TestCase):
    58	    def edl(self, *cuts):
    59	        return {"cuts": [{"src_before": b, "src_after": a} for b, a in cuts]}
    60	
    61	    def test_far_apart_cuts_make_separate_intervals_and_map_back(self):
    62	        ivs, wins = run.excerpt_intervals(self.edl((10.0, 11.0), (30.0, 31.0)), 60.0)
    63	        self.assertEqual(len(ivs), 4)
    64	        self.assertEqual(ivs[0]["x_s"], 0.0)
    65	        self.assertEqual([round(i["x_s"], 3) for i in ivs], sorted(round(i["x_s"], 3) for i in ivs))
    66	        self.assertAlmostEqual(run.excerpt_time(ivs, 10.0), ivs[0]["x_s"] + 2.0, places=2)
    67	        self.assertEqual(len(wins), 2)
    68	
    69	    def test_touching_windows_merge(self):
    70	        ivs, _ = run.excerpt_intervals(self.edl((10.0, 11.0)), 60.0)
    71	        self.assertEqual(len(ivs), 2)          # before ends at 10, after starts at 11: apart
    72	        ivs2, _ = run.excerpt_intervals(self.edl((10.0, 10.0)), 60.0)
    73	        self.assertEqual(len(ivs2), 1)         # touching: one stretch
    74	        ivs3, _ = run.excerpt_intervals(self.edl((10.0, 11.0), (12.0, 20.0)), 60.0)
    75	        self.assertEqual(len(ivs3), 2)         # (8-10), (10-12) and (11-13) run together; (20-22) stands alone
    76	
    77	    def test_time_outside_the_excerpts_is_an_error(self):
    78	        ivs, _ = run.excerpt_intervals(self.edl((10.0, 11.0), (30.0, 31.0)), 60.0)
    79	        with self.assertRaises(cm.CutError):
    80	            run.excerpt_time(ivs, 20.0)
    81	
    82	    def test_window_is_clamped_to_the_clip(self):
    83	        ivs, _ = run.excerpt_intervals(self.edl((1.0, 59.5)), 60.0)
    84	        self.assertGreaterEqual(ivs[0]["src_s"], 0.0)
    85	        self.assertLessEqual(ivs[-1]["src_e"], 60.0)
    86	
    87	
    88	class CaptionOverlap(unittest.TestCase):
    89	    """The first acceptance run showed two caption chunks at once when words were closer than ~0.32 s."""
    90	
    91	    def cues(self):
    92	        ws = [("a", 1.00, 1.10, True), ("b", 1.12, 1.20, False), ("c", 1.25, 1.35, True), ("d", 1.40, 1.50, False), ("e", 1.52, 1.60, True),
    93	              ("f", 3.0, 3.2, False)]
    94	        return [{"w": w, "s": s, "e": e, **({"b": True} if b else {})} for w, s, e, b in ws]
    95	
    96	    def test_no_chunk_starts_before_the_previous_has_gone(self):
    97	        cues = [{"w": "one", "s": 1.0, "e": 1.1}, {"w": "two", "s": 1.12, "e": 1.2, "b": True}, {"w": "three", "s": 1.25, "e": 1.35, "b": True},
    98	                {"w": "four", "s": 1.4, "e": 1.5, "b": True}, {"w": "five", "s": 3.0, "e": 3.2, "b": True}]
    99	        ch = rnd.chunk_schedule(cues)
   100	        self.assertEqual(len(ch), 5)
   101	        for a, b in zip(ch, ch[1:]):
   102	            self.assertGreaterEqual(b["in_s"], a["out_e"] - 1e-6, (a, b))
   103	        self.assertTrue(any(c["late_by"] > 0 for c in ch), "close words must arrive late rather than overlap")
   104	        self.assertEqual(ch[-1]["out_e"], None)
   105	
   106	    def test_a_short_chunk_finishes_arriving_before_its_exit_starts(self):
   107	        """The v1 render: a one-word chunk (0.28 s) began its exit inside its own 0.45 s arrival tween and was never faded out."""
   108	        cues = [{"w": "so", "s": 1.0, "e": 1.1}, {"w": "simple.", "s": 2.0, "e": 2.28, "b": True}, {"w": "next", "s": 3.0, "e": 3.2, "b": True}]
   109	        ch = rnd.chunk_schedule(cues)
   110	        self.assertLessEqual(ch[1]["in_s"] + min(0.45, ch[1]["last_e"] - ch[1]["in_s"]), ch[1]["out_s"] + 1e-6)
   111	        html = (engine_root() / "06-templates" / "motion" / "word-caption" / "block.html").read_text()
   112	        patched = rnd.patch_block(html)
   113	        self.assertIn("d: ed", patched)
   114	        self.assertIn("t0 + ed", patched)
   115	
   116	    def test_widely_spaced_words_are_not_delayed(self):
   117	        cues = [{"w": "one", "s": 1.0, "e": 1.2}, {"w": "two", "s": 3.0, "e": 3.2, "b": True}]
   118	        ch = rnd.chunk_schedule(cues)
   119	        self.assertEqual([c["late_by"] for c in ch], [0.0, 0.0])
   120	
   121	    def test_block_patch_applies_exactly_once_and_twice_fails(self):
   122	        html = (engine_root() / "06-templates" / "motion" / "word-caption" / "block.html").read_text()
   123	        patched = rnd.patch_block(html)
   124	        self.assertIn("prevEnd", patched)
   125	        with self.assertRaises(cm.CutError):
   126	            rnd.patch_block(patched)
   127	        with self.assertRaises(cm.CutError):
   128	            rnd.patch_block(html.replace("chunks.forEach((ch, ci) => {", "chunks.forEach((c, i) => {"))
   129	
   130	
   131	class ChildEnvironment(unittest.TestCase):
   132	    """B7: no child process gets a billed key, and every subprocess call in cut/ and qc/ passes env=."""
   133	
   134	    def test_sentinel_credentials_never_reach_a_child(self):
   135	        saved = {k: os.environ.get(k) for k in ("ANTHROPIC_API_KEY", "OPENAI_API_KEY", "SOME_SERVICE_TOKEN")}
   136	        os.environ.update(ANTHROPIC_API_KEY="sentinel-a", OPENAI_API_KEY="sentinel-o", SOME_SERVICE_TOKEN="sentinel-t")
   137	        try:
   138	            r = cm.sh([sys.executable, "-c", "import os,json;print(json.dumps(sorted(k for k in os.environ if k in ('ANTHROPIC_API_KEY','OPENAI_API_KEY','SOME_SERVICE_TOKEN') or k.startswith(('ANTHROPIC','OPENAI')))))"])
   139	            self.assertEqual(json.loads(r.stdout), [])
   140	        finally:
   141	            for k, v in saved.items():
   142	                os.environ.pop(k, None) if v is None else os.environ.__setitem__(k, v)
   143	
   144	    def test_every_subprocess_call_passes_env(self):
   145	        bad = []
   146	        for sub in ("cut", "qc"):
   147	            for p in sorted((PIPES / sub).glob("*.py")):
   148	                tree = ast.parse(p.read_text())
   149	                for n in ast.walk(tree):
   150	                    if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and isinstance(n.func.value, ast.Name) \
   151	                            and n.func.value.id == "subprocess" and n.func.attr in ("run", "Popen", "check_output", "check_call", "call"):
   152	                        if not any(k.arg == "env" or k.arg is None for k in n.keywords):
   153	                            bad.append(f"{sub}/{p.name}:{n.lineno}")
   154	        self.assertEqual(bad, [])
   155	
   156	
   157	class DayLock(unittest.TestCase):
   158	    CHILD = ("import sys,time;sys.path.insert(0,sys.argv[1]);from pathlib import Path;from cut import run;"
   159	             "root=Path(sys.argv[2])\n"
   160	             "with run.day_lock(1,root):\n"
   161	             "    Path(sys.argv[3]).write_text('held');time.sleep(float(sys.argv[4]))\n")
   162	
   163	    def test_second_process_waits_for_the_first(self):
   164	        with tempfile.TemporaryDirectory() as t:
   165	            root = Path(t)
   166	            flag = root / "held.flag"
   167	            p = subprocess.Popen([sys.executable, "-c", self.CHILD, str(PIPES), str(root), str(flag), "1.5"], env=envsafe.tool_env(),
   168	                                 stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
   169	            t0 = time.monotonic()
   170	            while not flag.exists() and time.monotonic() - t0 < 20:
   171	                time.sleep(0.05)
   172	            self.assertTrue(flag.exists(), p.stdout.read() if p.poll() is not None else "child never took the lock")
   173	            t1 = time.monotonic()
   174	            with run.day_lock(1, root):
   175	                waited = time.monotonic() - t1
   176	            p.wait(timeout=20)
   177	            self.assertGreater(waited, 0.8, "the second process did not wait for the lock")
   178	
   179	    def test_lock_is_reentrant_in_one_process_and_clears_stale_staging(self):
   180	        with tempfile.TemporaryDirectory() as t:
   181	            root = Path(t)
   182	            d = cm.day_out_dir(1, root)
   183	            (d / ".staging-v1-99999").mkdir(parents=True)
   184	            (d / ".staging-v1-99999" / "x").write_text("half")
   185	            with run.day_lock(1, root):
   186	                self.assertFalse((d / ".staging-v1-99999").exists())
   187	                with run.day_lock(1, root):
   188	                    pass
   189	
   190	
   191	class HdrRefusal(unittest.TestCase):
   192	    """W17: HDR footage is refused with the way to film again."""
   193	
   194	    def info(self, **v):
   195	        return {"streams": [{"codec_type": "video", **v}]}
   196	
   197	    def test_hdr_reasons(self):
   198	        self.assertIn("smpte2084", ingest.hdr_reason(self.info(color_transfer="smpte2084")))
   199	        self.assertIn("arib", ingest.hdr_reason(self.info(color_transfer="arib-std-b67")))
   200	        self.assertEqual(ingest.hdr_reason(self.info(color_primaries="bt2020", pix_fmt="yuv420p10le")), "bt2020 10-bit")
   201	        self.assertIsNone(ingest.hdr_reason(self.info(color_transfer="bt709", color_primaries="bt709", pix_fmt="yuv420p")))
   202	
   203	    def test_swap_footage_refuses_hdr(self):
   204	        with tempfile.TemporaryDirectory() as t:
   205	            clip = Path(t) / "hdr.mov"
   206	            clip.write_bytes(b"x")
   207	            orig = cm.probe
   208	            cm.probe = lambda p: {"streams": [{"codec_type": "video", "color_transfer": "arib-std-b67"}], "format": {}}
   209	            try:
   210	                with self.assertRaises(cm.CutError) as cx:
   211	                    ingest.swap_footage(clip, 1, None, root=Path(t))
   212	            finally:
   213	                cm.probe = orig
   214	            self.assertIn("HDR", str(cx.exception))
   215	            self.assertFalse((cm.raw_dir(1, Path(t)) / "source.json").exists())
   216	
   217	
   218	class MaskExtent(unittest.TestCase):
   219	    def test_mask_covers_the_hit_in_time_and_space(self):
   220	        hits = [{"t": 5.0, "kind": "k", "bbox": [100, 700, 900, 760]}, {"t": 5.5, "kind": "k", "bbox": [100, 700, 900, 760]},
   221	                {"t": 6.0, "kind": "k", "bbox": [100, 700, 900, 760]}]
   222	        plan = sensitive.mask_plan(hits)
   223	        self.assertEqual(len(plan), 1)
   224	        m = plan[0]
   225	        self.assertLess(m["t0"], 5.0)

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 - <<'PY'
import json
from pathlib import Path
base=Path('07-outputs/acceptance-01/day01/v1')
for name in ('manifest.json','qc.json','redactions.json','inputs.json','edl.json'):
 d=json.loads((base/name).read_text())
 if name=='qc.json':
  print(name,json.dumps({k:v for k,v in d.items() if k not in ('checks','quiet_words')},indent=2)[:3500])
  for r in ('D1','D2','D3','D4','D5','D6'):
   print(r,[(e.get('id'),e.get('pass'),str(e.get('value'))[:160]) for e in d.get('checks',[]) if e.get('rubric')==r])
 elif name=='edl.json': print(name,{k:v if k"'!='"'segments' else [{'take_id':s.get('take_id'),'nwords':len(s.get('words',[]))} for s in v] for k,v in d.items() if k in ('cuts','segments','blocks','first_word_s','last_word_e')})
 else: print(name,json.dumps(d,indent=2)[:4500])
PY
nl -ba 03-pipelines/verify/decisions.py | sed -n '30,75p'
rg -n 'def test_|open\\(|write|engine\\(|subprocess|mock|patch' 03-pipelines/cut/tests/test_review_fixes.py | tail -n 80
rg -n 'loudnorm|two.pass' 03-pipelines/cut/render.py 03-pipelines/qc/*.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
zsh:1: can't create temp file for here document: operation not permitted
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
8:import subprocess
27:    def test_seeded_edl_case_is_caught(self):
34:    def test_content_word_needs_a_decision_and_it_is_recorded(self):
41:    def test_good(self):
46:    def test_bad_shapes_raise(self):
51:    def test_note_decide(self):
61:    def test_far_apart_cuts_make_separate_intervals_and_map_back(self):
69:    def test_touching_windows_merge(self):
77:    def test_time_outside_the_excerpts_is_an_error(self):
82:    def test_window_is_clamped_to_the_clip(self):
96:    def test_no_chunk_starts_before_the_previous_has_gone(self):
106:    def test_a_short_chunk_finishes_arriving_before_its_exit_starts(self):
112:        patched = rnd.patch_block(html)
113:        self.assertIn("d: ed", patched)
114:        self.assertIn("t0 + ed", patched)
116:    def test_widely_spaced_words_are_not_delayed(self):
121:    def test_block_patch_applies_exactly_once_and_twice_fails(self):
123:        patched = rnd.patch_block(html)
124:        self.assertIn("prevEnd", patched)
126:            rnd.patch_block(patched)
128:            rnd.patch_block(html.replace("chunks.forEach((ch, ci) => {", "chunks.forEach((c, i) => {"))
132:    """B7: no child process gets a billed key, and every subprocess call in cut/ and qc/ passes env=."""
134:    def test_sentinel_credentials_never_reach_a_child(self):
144:    def test_every_subprocess_call_passes_env(self):
151:                            and n.func.value.id == "subprocess" and n.func.attr in ("run", "Popen", "check_output", "check_call", "call"):
161:             "    Path(sys.argv[3]).write_text('held');time.sleep(float(sys.argv[4]))\n")
163:    def test_second_process_waits_for_the_first(self):
167:            p = subprocess.Popen([sys.executable, "-c", self.CHILD, str(PIPES), str(root), str(flag), "1.5"], env=envsafe.tool_env(),
168:                                 stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
179:    def test_lock_is_reentrant_in_one_process_and_clears_stale_staging(self):
184:            (d / ".staging-v1-99999" / "x").write_text("half")
197:    def test_hdr_reasons(self):
203:    def test_swap_footage_refuses_hdr(self):
206:            clip.write_bytes(b"x")
219:    def test_mask_covers_the_hit_in_time_and_space(self):
244:    def test_intact_pack_verifies(self):
249:    def test_changed_byte_in_any_file_fails(self):
253:                (p / name).write_bytes((p / name).read_bytes() + b" ")
256:    def test_a_tick_written_into_redactions_is_refused(self):
261:            (p / "redactions.json").write_text(json.dumps(red))
265:    def test_a_missing_file_fails(self):
03-pipelines/cut/render.py:75:def loudnorm(src: Path, dst: Path, *, tp: float = LOUD_TP, i: float = LOUD_I) -> dict:
03-pipelines/cut/render.py:76:    """Two-pass linear loudnorm to `i` LUFS with a true-peak ceiling of `tp`. Returns the measurements."""
03-pipelines/cut/render.py:78:               f"loudnorm=I={i}:TP={tp}:LRA=11:print_format=json", "-f", "null", "-"], timeout=600)
03-pipelines/cut/render.py:81:        raise cm.CutError("loudnorm pass 1 gave no measurement")
03-pipelines/cut/render.py:83:    filt = (f"loudnorm=I={i}:TP={tp}:LRA=11:measured_I={meas['input_i']}:measured_TP={meas['input_tp']}:"
03-pipelines/cut/render.py:264:    info = loudnorm(raw, norm)
03-pipelines/cut/render.py:294:    return {"loudnorm": ln, "loudness": m, "target_tp": tp}
03-pipelines/cut/render.py:300:    return norm, loudnorm(raw, norm, tp=tp)

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'import json; from pathlib import Path
base=Path(\"07-outputs/acceptance-01/day01/v1\")
for name in (\"manifest.json\",\"qc.json\",\"redactions.json\",\"inputs.json\",\"edl.json\"):
 d=json.loads((base/name).read_text())
 if name==\"qc.json\":
  print(name,json.dumps({k:v for k,v in d.items() if k not in (\"checks\",\"quiet_words\")},indent=2)[:2000])
  for r in (\"D1\",\"D2\",\"D3\",\"D4\",\"D5\",\"D6\"):
   print(r,[(e.get(\"id\"),e.get(\"pass\"),str(e.get(\"value\"))[:160]) for e in d.get(\"checks\",[]) if e.get(\"rubric\")==r])
 elif name==\"edl.json\": print(name,{k:v if k"'!="segments" else [{"take_id":s.get("take_id"),"nwords":len(s.get("words",[]))} for s in v] for k,v in d.items() if k in ("cuts","segments","blocks","first_word_s","last_word_e")})
 else: print(name,json.dumps(d,indent=2)[:3300])'"'
nl -ba 06-templates/motion/_tools/mb | sed -n '574,615p'
cat 07-outputs/acceptance-01/day01/change-request-v3.json
rg -n 'two.pass|loudnorm|rule|truth|quiet|event|watermark' 03-pipelines/qc/checks.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
manifest.json {
  "ai_generated": true,
  "approval_ref": null,
  "content_digest": "d05516194da7497232eed7cf8b744a598368c09f87a498151410541a3b3a715e",
  "created_at": "2026-11-19T15:12:02Z",
  "final": "final-9x16.mp4",
  "higgsfield": [],
  "inputs": [
    {
      "bytes": 84964612,
      "path": "../../../../assets/raw/day-01/rehearsal-session.mp4",
      "role": "source-footage",
      "sha256": "605be905981253f228d36abfad5dc67d6db8f6a6ab5f8e8c38a83f7d78e3dbac"
    },
    {
      "bytes": 1304,
      "path": "../../../../assets/raw/day-01/script.json",
      "role": "script",
      "sha256": "e3dea4f704480c276d3c40e0984140bf4da6677f56bdf98e28495add2a13de18"
    }
  ],
  "internal_rehearsal": true,
  "judge": {
    "file": "judge.json",
    "status": "partial"
  },
  "models": [
    {
      "model": "claude-opus-5-5",
      "role": "take choice (or the score fallback, recorded in inputs.json)"
    },
    {
      "model": "whisper-cli large-v3-turbo",
      "role": "transcript and QC re-transcription"
    },
    {
      "model": "jev-latest",
      "role": "sensitive-scan image check"
    }
  ],
  "outputs": [
    {
      "bytes": 6999,
      "path": "cut-sheet.md",
      "role": "pack-file",
      "sha256": "2e0a3058b2225c50135aec6de6cb23d2e53fc40c967079e39d0a94570fcae62a"
    },
    {
      "bytes": 22046,
      "path": "edl.json",
      "role": "pack-file",
      "sha256": "4678796fdc9d37d4cfd8a768aa7b8696ca8e5585647c16bff9c9f0ca9db523d4"
    },
    {
      "bytes": 38575,
      "path": "qc.json",
      "role": "pack-file",
      "sha256": "deb536cdb03b6da2ad02c5f8b6f7e47def7afe1193bcd9cce804367b517b2d6e"
    },
    {
      "bytes": 438,
      "path": "judge.json",
      "role": "pack-file",
      "sha256": "a46929d167906dcbc52d31dcd4336c278167d5170a5f56df7b1710fc585abeff"
    },
    {
      "bytes": 1314,
      "path": "redactions.json",
      "role": "pack-file",
      "sha256": "c7386dd53d758b8e18b01d79cdd3c83f5d0e4e96d37fba7aac90cda37bdfbb66"
    },
    {
      "bytes": 575,
      "path": "rights.json",
      "role": "pack-file",
      "sha256": "1972682d363ec54b889753542f9ad883275691b1b6d0d584e6d23f04398dc8eb"
    },
    {
      "bytes": 780875,
      "path": "cover.png",
      "role": "pack-file",
      "sha256": "e47336da641fc2321f6be5190a4de80b43f7887b0192cb7c23a9435dd2430225"
    },
    {
      "bytes": 1680538,
      "path": "proxy-480.mp4",
      "role": "pack-file",
      "sha256": "8bd8bd832732cb43148f99553a0f3836c78704df9ccf5a83bbf33d600ff3b50a"
    },
    {
      "bytes": 1018,
      "path": "captions.vtt",
      "role": "pack-file",
      "sha256": "adc1efda0a37bea6da7e6c24e7b2f85ecf3e033c916e9f033c6b6c4dd9d92a3b"
    },
    {
      "bytes": 195,
      "path": "caption-ig.txt",
      "role": "pack-file",
      "sha256": "cbbe2b8328a8d37495ba221bb6d85b20a58d4fa07e3f3e10737c9cf44c5c1f05"
    },
    {
      "bytes": 109,
      "path": "caption-tiktok.txt",
      "role": "pack-file",
      "sha256": "6cb6947c153fdffc0f59460aa6ff5fa7a0363c8898a14385633864ed18dc27f5"
    },
    {
      "bytes": 1752,
      "path": "post-checklist.md",
      "role": "pack-file",
      "sha256": "d34563401a70fec5d08dd682b4efa6c957194a9023ef4c02732ee95acd064828"
    },
    {
      "bytes": 217191,
      "path": "review.html",
      "role": "pack-file",
      
qc.json {
  "caption_arrival_frames": [
    {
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
    {
      "bbox": [
        123,
        1148,
        558,
        1198
      ],
      "bg_lum_p95": 0.0015,
      "contrast": 4.69,
      "contrast_white": 20.38,
      "fg_lum_p5": 0.1916,
      "rows": 1,
      "t": 2.697,
      "text_px": 6988,
      "violet_px": 2507
    },
    {
      "bbox": [
        124,
        1150,
        567,
        1210
      ],
      "bg_lum_p95": 0.0015,
      "contrast": 4.91,
      "contrast_white": 20.38,
      "fg_lum_p5": 0.2029,
      "rows": 1,
      "t": 3.687,
      "text_px": 7694,
      "violet_px": 2058
    },
    {
      "bbox": [
        123,
        1150,
        598,
        1198
      ],
      "bg_lum_p95": 0.0012,
      "contrast": 5.05,
      "contrast_white": 20.5,
      "fg_lum_p5": 0.2085,
      "rows": 1,
      "t": 4.72,
      "text_px": 8298,
      "violet_px": 1854
    },
    {
      "bbox": [
        122,
        1153,
        476,
        1209
      ],
      "bg_lum_p95": 0.0012,
      "contrast": 4.95,
      "contrast_white": 20.5,
      "fg_lum_p5": 0.2038,
      "rows": 1,
      "t": 6.037,
      "text_px": 5662,
      "violet_px": 2849
    },
    {
      "bbox": [
        122,
        1147,
        659,
        1210
      ],
      "bg_lum_p95": 0.0012,
      "contrast": 5.35,
      "contrast_white": 20.5,
      "fg_lum_p5": 0.2238,
      "rows": 1,
      "t": 6.704,
      "text_px": 10284,
      "violet_px": 1977
    },
    {
      "bbox": [
        124,
        1148,
        718,
        1209
      ],
      "bg_lum_p95": 0.0012,
      "contrast": 4.67,
      "contrast_white": 20.5,
      "fg_lum_p5": 0.1891,
      "rows": 1,
      "t": 7.73,
      "text_px": 9500,
      "violet_px": 3160

D1 [('container.size', True, '1080x1920'), ('container.codec', True, 'h264 yuv420p'), ('container.profile', True, 'High'), ('container.fps', True, 'r=30/1 avg=30/1'), ('container.audio', True, 'aac 48000 Hz 1 ch'), ('container.duration', True, '21.9'), ('container.bitrate', True, '9041099'), ('container.proxy', True, '1680538 bytes, 480x854'), ('container.watermark', True, '12 corner reads clean')]
D2 [('cuts.silence', True, '6/6 in silence'), ('cuts.word', True, '0 cuts inside a word'), ('cuts.dead_air', True, 'longest 0.05 s'), ('cuts.end_hold', True, '1.49'), ('cuts.black', True, '0 black runs'), ('cuts.freeze', True, '0 freezes'), ('rhythm.visual', True, 'longest still stretch 2.33 s over 62 changes'), ('cuts.repeat', True, 'max segment text similarity 0.42; lines with more than one take: none')]
D3 [('captions.wer', True, '0.00% (0 of 62 words)'), ('captions.offset', True, 'median 7 ms, p95 17 ms over 62 words'), ('captions.onset', True, 'median 4 ms, p95 10 ms over 13 onsets'), ('captions.cues', True, '62 cues, 0 zero-length, 0 out of order'), ('captions.last_sentence', True, 'what should we build next'), ('captions.vtt', True, '20 blocks, 0 differ'), ('captions.schedule', True, '20 chunks, 62 words'), ('captions.no_overlap', True, '0 overlaps; latest arrival 200 ms after its first word'), ('captions.late', True, '200 ms'), ('captions.safe_zone', True, '20/20 frames inside x[120, 780] y[1000, 1248]; 0 with no caption'), ('captions.lines', True, 'max 2 rows'), ('captions.contrast', True, 'worst 4.72:1 at t=20.402'), ('captions.no_overlap_frames', True, '19/19 clean (median text 9723 px)'), ('captions.font', True, 'brand 64 px, tallest one-line text 62 px'), ('captions.ocr', True, '20/20 chunks read back at 70% or better; 0 with stray text')]
D4 [('hook.words', True, '6'), ('hook.visible', True, "{'0.55': 1.0, '1.0': 1.0, '1.5': 1.0}"), ('hook.first_word', True, '0.235'), ('hook.day_label', True, 'DAY 01'), ('hook.first_frame_content', True, '10.8'), ('hook.first_frame', True, 'p=0.81'), ('ending.question', True, 'What should we build next?'), ('ending.no_begging', True, 'clean')]
D5 [('audio.loudness', True, '-14.0 LUFS'), ('audio.true_peak', True, '-1.4 dBTP'), ('audio.lra', True, '1.2')]
D6 [('truth.negation', True, '0 lost'), ('truth.quiet_words', True, '0 lost, 0 misheard by the transcript only'), ('truth.removed_words', True, '62 spoken words examined, 0 problems'), ('rules.publish_scan', True, '25 files scanned, 0 hits'), ('rules.promise', True, '0 hits'), ('rules.price', True, '0 hits'), ('rules.name', True, '0 hits'), ('rules.other_business', True, 'rehearsal: no person, no such name in text or frames'), ('rules.consent', True, 'rehearsal footage holds no person'), ('rules.staged', True, 'a rehearsal is staged by design and is marked not postable; 0/7 script lines carry an evidence_ref'), ('rules.ai_person', True, 'p=0.11'), ('sensitive.hits', True, "0 unmasked, 0 masked over 44 frames (44 OCR'd, 8 Jev-checked)"), ('sensitive.file', True, 'fefd6e0192cf'), ('sensitive.coverage', True, "44 of 44 frames OCR'd; at least 41 needed"), ('sensitive.jev', True, '8 of 8 frames; 8 frames, highest p(secret) 0.26'), ('sensitive.excerpts', True, "0 residual hits over 41 frames (41 OCR'd, 7 Jev)"), ('sensitive.human_tick', False, 'pending: no ledger given')]
redactions.json {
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
  "frames": 44,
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
inputs.json {
  "ai_generated": true,
  "day": 1,
  "hook": "Nothing works *yet*. We start anyway.",
  "note": null,
  "overrides": {
    "decisions": [],
    "picks": {}
  },
  "picked_takes": {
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
        
edl.json {'cuts': [{'in_silence': True, 'level_after_db': -67.3, 'level_before_db': -66.7, 'out_t': 2.466667, 'src_after': 59.7, 'src_before': 28.1}, {'in_silence': True, 'level_after_db': -66.4, 'level_before_db': -66.5, 'out_t': 6.5, 'src_after': 78.9, 'src_before': 63.733333}, {'in_silence': True, 'level_after_db': -67.1, 'level_before_db': -66.9, 'out_t': 9.9, 'src_after': 126.666667, 'src_before': 82.3}, {'in_silence': True, 'level_after_db': -67.4, 'level_before_db': -67.1, 'out_t': 12.1, 'src_after': 147.433333, 'src_before': 128.866667}, {'in_silence': True, 'level_after_db': -66.7, 'level_before_db': -66.9, 'out_t': 14.9, 'src_after': 181.9, 'src_before': 150.233333}, {'in_silence': True, 'level_after_db': -66.5, 'level_before_db': -67.2, 'out_t': 19.066667, 'src_after': 190.9, 'src_before': 186.066667}], 'first_word_s': 0.237, 'last_word_e': 20.407, 'segments': [{'take_id': None, 'nwords': 6}, {'take_id': None, 'nwords': 11}, {'take_id': None, 'nwords': 11}, {'take_id': None, 'nwords': 7}, {'take_id': None, 'nwords': 10}, {'take_id': None, 'nwords': 12}, {'take_id': None, 'nwords': 5}]}
   574	    rows, failed, drift = [], 0, []
   575	    for n in blocks(a.root, a.only):
   576	        fb, fc, fk = work / "frames-base" / n, work / "frames-changed" / n, work / "frames-control" / n
   577	        snap_block(ns["base"], n, outdir=fb)
   578	        snap_block(ns["changed"], n, outdir=fc)
   579	        snap_block(ns["base"], n, outdir=fk)
   580	        per = [img_diff(fb / f"frame-{pct:03d}.png", fc / f"frame-{pct:03d}.png")[0] for pct in FRAME_PCT]
   581	        ctl = [img_diff(fb / f"frame-{pct:03d}.png", fk / f"frame-{pct:03d}.png")[0] for pct in FRAME_PCT]
   582	        saved = [img_diff(Path(a.root) / n / f"frame-{pct:03d}.png", fb / f"frame-{pct:03d}.png")[0] for pct in FRAME_PCT if (Path(a.root) / n / f"frame-{pct:03d}.png").exists()]
   583	        if saved and max(saved) > CHANGE_PCT:
   584	            drift.append((n, max(saved)))
   585	        changed = sum(1 for x in per if x > CHANGE_PCT)
   586	        ok = max(per) > CHANGE_PCT and max(ctl) <= CHANGE_PCT
   587	        failed += 0 if ok else 1
   588	        rows.append((n, per, ctl, changed, ok, {"block_html": sha(ns["base"].root + f"/{n}/block.html"), "block_html_changed": sha(ns["changed"].root + f"/{n}/block.html")}))
   589	    print(f"{'block':<20} " + " ".join(f"{p:>6}%" for p in FRAME_PCT) + "   frames_changed  control_max  verdict   (cells = % of pixels that differ from the fresh baseline)")
   590	    for n, per, ctl, changed, ok, _h in rows:
   591	        print(f"{n:<20} " + " ".join(f"{x:7.2f}" for x in per) + f"   {changed}/5            {max(ctl):5.2f}        {'CHANGED' if ok else 'FAIL'}")
   592	    for n, m in drift:
   593	        print(f"note: {n}: saved frame PNGs differ from a fresh render by up to {m:.2f}% (run `mb snap` to refresh them)")
   594	    print(f"rebrand-test: {'PASS' if not failed else 'FAIL'}: {len(rows) - failed}/{len(rows)} blocks changed after editing one token in brand.json (fresh baseline and control rendered in the same run)")
   595	    rep = Path(a.root) / "_reports"
   596	    rep.mkdir(exist_ok=True)
   597	    if a.only:        # a partial run must not overwrite the full report or its proof sheet
   598	        print("rebrand-test: --only run, so _reports/rebrand-test.json and the before/after sheet were left as they were")
   599	        if failed:
   600	            sys.exit(1)
   601	        return
   602	    (rep / "rebrand-test.json").write_text(json.dumps({
   603	        "token": key, "old": old, "new": a.value,
   604	        "inputs": {"brand_base_sha256_16": sha(ns["base"].brand), "brand_changed_sha256_16": sha(ns["changed"].brand), "hyperframes": HF},
   605	        "rows": [{"block": n, "pct_pixels_changed_vs_fresh_baseline": dict(zip(FRAME_PCT, per)), "control_pct_vs_fresh_baseline": dict(zip(FRAME_PCT, ctl)), "changed": ok, "inputs": h} for n, per, ctl, _c, ok, h in rows],
   606	        "saved_frames_stale": [{"block": n, "max_pct": m} for n, m in drift]}, indent=2))
   607	    # side-by-side proof sheet: fresh baseline above, changed below
   608	    from PIL import Image
   609	    tw, th = 216, 384
   610	    sheet = Image.new("RGB", (len(rows) * (tw + 8) + 8, 2 * (th + 8) + 8), (5, 5, 5))
   611	    for i, (n, *_r) in enumerate(rows):
   612	        sheet.paste(Image.open(work / "frames-base" / n / "frame-100.png").convert("RGB").resize((tw, th)), (8 + i * (tw + 8), 8))
   613	        sheet.paste(Image.open(work / "frames-changed" / n / "frame-100.png").convert("RGB").resize((tw, th)), (8 + i * (tw + 8), th + 16))
   614	    sheet.save(rep / "rebrand-before-after.png")
   615	    if failed:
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
47:WATERMARK_RE = re.compile(r"capcut|tiktok|inshot|kinemaster|watermark|made with|instagram|reels|@\w{3,}|\.com\b|www\.", re.I)
52:    """OCR of the four corners (where an app puts its watermark) at a few moments. {corner@t: text}."""
95:    tag_hit = bool(re.search(r"watermark|capcut|inshot|kinemaster", tags))
97:    out.append(chk("container.watermark", "D1", "no watermark: no foreign encoder tag, no watermark text in the four corners",
222:    out, quiet = [], 0
225:            quiet += 1
227:        if quiet >= need and i * hop > 0.05:
232:        quiet = 0
332:    r = _run(["uv", "run", "--no-project", "--python", "3.12", "--quiet", "--with", "pillow", "--with", "numpy", "python", str(px),
491:        out.append(chk("rules.ai_person", "D6", "rule 7: no AI avatar or AI-generated person on screen (Jev image judgment)", p_ai < 0.5, f"p={p_ai:.2f}", "< 0.5"))
495:        out.append(chk("rules.ai_person", "D6", "rule 7: no AI avatar or AI-generated person on screen", False, why, "a person looks at the cut", level="human"))
539:# ---- truth: the quiet-word check ---------------------------------------------------------------
545:def quiet_words(cues: list[dict], hyp: list[dict], loud: list[float], *, decisions: list[dict] | None = None) -> dict:
595:def truth(cues, hyp, loud, *, decisions=None, edl: dict | None = None, takes: dict | None = None) -> tuple[list[dict], dict]:
596:    q = quiet_words(cues, hyp, loud, decisions=decisions)
597:    out = [chk("truth.negation", "D6", "no negation lost from the speech (quiet-word check)", not q["lost_negations"],
599:           chk("truth.quiet_words", "D6", "every caption word is audible; every lost content word has an editor decision", not q["unresolved"],
603:        out.append(chk("truth.removed_words", "D6", "every spoken word that is not on screen is recorded; none is a negation or an undecided content word",
609:# ---- rules 1 to 9 ------------------------------------------------------------------------------
629:def rules(texts: list[tuple[str, str]], *, brand_path: Path, claims_path: Path, frame_findings: list[str], frames_checked: int,
632:    """(checks, the nine rules with status). Each rule rests on a check that can fail: regex over every text the viewer reads or hears,
633:    OCR over rendered frames, a static scan of the pipeline code, a Jev judgment of the first frame. A rule that only a person can judge
648:    out = [chk("rules.publish_scan", "D6", "rule 1: no module in cut/ or qc/ imports a network client or names a posting host", not scan["hits"] and scan["files"] > 0,
650:           chk("rules.promise", "D6", "rule 2: no promise or banned phrase", not promise and not ocr_missing, f"{len(promise)} hits", "0", json.dumps(promise)[:300]),
651:           chk("rules.price", "D6", "rule 3: no price shown", not price_hits and not ocr_missing, f"{len(price_hits)} hits", "0", json.dumps(price_hits)[:300]),
652:           chk("rules.name", "D6", "rule 6: no withheld product name", not name_hits and not ocr_missing, f"{len(name_hits)} hits", "0", json.dumps(name_hits)[:300])]
653:    out.append(chk("rules.other_business", "D6", "rule 4: Alex's other business never appears (name gate over text and frames; a person checks phone footage)",
656:    out.append(chk("rules.consent", "D6", "rule 5: no client or tester material without written permission",
660:    out.append(chk("rules.staged", "D6", "rule 9: nothing staged, nothing out of order",
666:        {"n": 1, "rule": "A person reviews and posts. Agents never publish.", "status": "pass" if not scan["hits"] else "fail",
668:        {"n": 2, "rule": "No revenue, ranking or result promises", "status": "fail" if promise else "pass",
670:        {"n": 3, "rule": "No prices on screen until approved", "status": "fail" if price_hits else "pass", "how": "price patterns over text and OCR'd frames", "hits": price_hits},
671:        {"n": 4, "rule": "Alex's other business never appears", "status": "fail" if name_hits else ("pass" if rehearsal else "needs_person"),
673:        {"n": 5, "rule": "No client or tester material without written permission", "status": "pass" if rehearsal else ("pass" if postable else "needs_person"),
675:        {"n": 6, "rule": "No product name until it is picked", "status": "fail" if name_hits else "pass", "how": "withheld-name gate over text and OCR'd frames", "hits": name_hits},
676:        {"n": 7, "rule": "No AI avatars and no AI-generated people", "status": ai_status,
678:        {"n": 8, "rule": "Blur or cut anything sensitive on screen", "status": "pass" if sensitive["unmasked_hits"] == 0 else "fail",
680:        {"n": 9, "rule": "Nothing staged, nothing out of order", "status": "internal_rehearsal" if rehearsal else "needs_person",

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 03-pipelines/verify/tests/test_verify.py | sed -n '1,90p'
nl -ba 03-pipelines/cut/seeded.py | sed -n '95,135p'
nl -ba 03-pipelines/cut/seeded.py | sed -n '165,230p'
nl -ba 03-pipelines/cut/tests/test_review_fixes.py | sed -n '232,278p'
cat 03-pipelines/verify/__init__.py
command -v python3
command -v ffmpeg" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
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
    95	
    96	
    97	def seeded_negation(day, root: Path | None = None) -> dict:
    98	    from qc import checks as ck, runner as qcr
    99	    pack, work, n = _latest(day, root)
   100	    sc = _scratch(day, root, "seeded")
   101	    edl = json.loads((pack / "edl.json").read_text())
   102	    cues = edlmod.caption_cues(edl)
   103	    neg = next((c for c in cues if ck.squash(c["w"]) == "not"), None) or next((c for c in cues if ck.squash(c["w"]) in ck.NEGATIONS and c["s"] > 1.0), None)
   104	    if neg is None:
   105	        raise cm.CutError("the script has no negation to seed")
   106	    final = pack / "final-9x16.mp4"
   107	    wav = cm.to_wav16(final, sc / "final16.wav")
   108	    samples, sr = cm.read_wav(wav)
   109	    dur = len(samples) / sr
   110	    lo, hi = max(0.0, neg["s"] - 1.8), min(dur, neg["e"] + 1.8)
   111	    loud_all = timing.loudness(samples, sr)
   112	    voiced = [v for v in loud_all if v > -60.0]
   113	    ref = ck.percentile(voiced, 0.99)
   114	    gated, spans = gate_samples(samples, sr, lo, hi, ref_db=ref)
   115	    seg = {"clean": samples[int(lo * sr):int(hi * sr)], "gated": gated[int(lo * sr):int(hi * sr)]}
   116	    seg_cues = [{"w": c["w"], "s": round(c["s"] - lo, 3), "e": round(c["e"] - lo, 3)} for c in cues if c["s"] >= lo and c["e"] <= hi]
   117	    res: dict = {}
   118	    for name, sm in seg.items():
   119	        p = cm.write_wav(sc / f"neg-{name}.wav", sm, sr)
   120	        hyp = timing.transcribe_timed(p, prompt=cm.lexicon_prompt(), workdir=sc, min_pause=0.35)
   121	        loud = timing.loudness(sm, sr)
   122	        checks, quiet = ck.truth(seg_cues, hyp, loud)
   123	        win = lambda c: max(loud[int(c["s"] / timing.HOP):int(c["e"] / timing.HOP) + 1], default=-120.0)     # noqa: E731
   124	        res[name] = {"negation_check_pass": checks[0]["pass"], "negation_detail": checks[0]["value"],
   125	                     "quiet_words_pass": checks[1]["pass"], "lost": [x["word"] for x in quiet["lost"]],
   126	                     "heard": " ".join(h["w"] for h in hyp),
   127	                     "negation_cue_max_db": round(win(next(c for c in seg_cues if ck.squash(c["w"]) in ck.NEGATIONS)), 1)}
   128	    damaged = [c["w"] for c in seg_cues if max(timing.loudness(seg["gated"], sr)[int(c["s"] / timing.HOP):int(c["e"] / timing.HOP) + 1],
   129	                                              default=-120.0) < -80.0]
   130	    caught = (not res["gated"]["negation_check_pass"]) and res["clean"]["negation_check_pass"]
   131	    return {"id": "negation", "title": "a negation lost from the audio ('not' cut by a noise gate) must fail QC",
   132	            "method": ("the final audio around the cue is run through a crude gate (runs of 60 ms or more more than 14 dB under the "
   133	                       "loud end of the speech go silent); the segment is re-transcribed without the script and checked against the "
   134	                       "real caption cues with the production quiet-word check"),
   135	            "segment_s": [round(lo, 2), round(hi, 2)], "cue": neg, "speech_ref_db": round(ref, 1), "gate_removed_spans_s": spans,
   165	# ---- (b) planted secret ------------------------------------------------------------------------
   166	def seeded_secret(day, root: Path | None = None) -> dict:
   167	    pack, work, n = _latest(day, root)
   168	    sc = _scratch(day, root, "seeded")
   169	    clip = work / "footage-cut.mp4"
   170	    t0, t1 = 5.0, 8.0
   171	    png = _plant_png(sc / "secret-overlay.png", "OPENAI_API_KEY=" + FAKE_KEY, y=760, size=34)
   172	    planted = _overlay(clip, png, sc / "planted-secret.mp4", t0, t1)
   173	    control = sens.scan(clip, sc / "scan-control", use_jev=False)
   174	    masked_clip, first, masks, second = sens.mask_loop(planted, sc, sc / "planted-secret-masked.mp4", use_jev=True)
   175	    fin = sens.finish(first, second, masks)
   176	    ev = pack.parent / "seeded"
   177	    ev.mkdir(parents=True, exist_ok=True)
   178	    from . import render as rnd
   179	    rnd.frame_png(planted, 6.0, ev / "planted-secret-frame.png", scale="360:-2")
   180	    rnd.frame_png(masked_clip, 6.0, ev / "planted-secret-masked.png", scale="360:-2")
   181	    hit_times = [h["t"] for h in first["hits"]]
   182	    spans = sorted((m["t0"], m["t1"]) for m in masks)
   183	    reach, covered = t0 + 0.3, False
   184	    for a, b in spans:
   185	        if a <= reach + 0.15:
   186	            reach = max(reach, b)
   187	    covered = reach >= t1 - 0.3
   188	    caught = bool(first["hits"]) and all(t0 - 0.5 <= t <= t1 + 0.5 for t in hit_times) and not control["hits"] and second["unmasked_hits"] == 0 \
   189	        and fin["masked_hits"] >= 1 and fin["unmasked_hits"] == 0 and covered and second.get("dense_frames", 0) > 0
   190	    brief = lambda hs: [{"t": h["t"], "kind": h["kind"], "source": h["source"], "preview": h["preview"]} for h in hs]       # noqa: E731
   191	    return {"id": "secret", "title": "a secret on screen for 3 s must be found, masked, and gone on the rescan",
   192	            "method": "a fake key line (built at run time, not a credential) is drawn over the real footage at 5-8 s; production scan "
   193	                      "(OCR + patterns + Jev) -> mask plan -> drawbox -> rescan -> finish()",
   194	            "planted_window_s": [t0, t1], "clean_control_hits": len(control["hits"]), "first_pass_hits": brief(first["hits"]),
   195	            "jev": {"frames": first["jev_frames"], "ok": first["jev_ok"], "highest_p": max(first["jev_p"].values(), default=None),
   196	                    "note": first["jev_note"]},
   197	            "masks": masks, "mask_covers_planted_window": covered, "rescan_dense_frames": second.get("dense_frames", 0),
   198	            "second_pass_hits": len(second["hits"]), "masked_hits": fin["masked_hits"], "unmasked_hits": fin["unmasked_hits"],
   199	            "evidence": ["seeded/planted-secret-frame.png", "seeded/planted-secret-masked.png"], "caught": caught}
   200	
   201	
   202	# ---- (c) planted product name --------------------------------------------------------------------
   203	def seeded_name(day, root: Path | None = None) -> dict:
   204	    from qc import checks as ck
   205	    root = root or engine_root()
   206	    pack, work, n = _latest(day, root)
   207	    sc = _scratch(day, root, "seeded")
   208	    sys.path.insert(0, str(root / "06-templates" / "motion" / "_tools"))
   209	    import hg7
   210	    tmp = sc / "brand"
   211	    tmp.mkdir(exist_ok=True)
   212	    shutil.copyfile(root / "05-brand" / "claims.md", tmp / "claims.md")
   213	    brand = json.loads((root / "05-brand" / "brand.json").read_text())
   214	    brand["name_candidates"] = [FAKE_NAME]
   215	    brand["name_approved"] = False
   216	    (tmp / "brand.json").write_text(json.dumps(brand), encoding="utf-8")
   217	    pol = hg7.load_policy(str(tmp / "brand.json"), str(tmp / "claims.md"))
   218	    real = hg7.load_policy(str(root / "05-brand" / "brand.json"), str(root / "05-brand" / "claims.md"))
   219	    spoken = "We chose the name Fieldwork Studio for it."
   220	    res: dict = {"policy_names": pol["names"], "real_policy_names": real["names"]}
   221	    res["text_hit"] = bool(hg7.scan_text(spoken, pol, "caption"))
   222	    res["text_control_hit"] = bool(hg7.scan_text("We do not have a name yet.", pol, "caption"))
   223	    res["split_cues_hit"] = bool(hg7.scan_texts([("cue 31", "Fieldwork"), ("cue 32", "Studio")], pol))
   224	    res["squashed_hit"] = bool(hg7.scan_text("FieldworkStudio", pol, "caption"))
   225	    clip = work / "footage-cut.mp4"
   226	    png = _plant_png(sc / "name-overlay.png", FAKE_NAME, y=900, size=72)
   227	    planted = _overlay(clip, png, sc / "planted-name.mp4", 4.0, 7.0)
   228	    f_bad, n_bad, ocr = hg7.ocr_gate(planted, pol, every_s=1.0, workdir=sc / "hg7-bad")
   229	    f_ok, n_ok, _ = hg7.ocr_gate(clip, pol, every_s=1.0, workdir=sc / "hg7-ok")
   230	    f_bad = [f for f in f_bad if "withheld product name" in f]          # the raw footage also trips the price gate on OCR noise; rule 6 is about names
   232	PACK = engine_root() / "07-outputs" / "acceptance-01" / "day01" / "v1"
   233	
   234	
   235	@unittest.skipUnless((PACK / "manifest.json").exists(), "no finished acceptance pack to tamper with")
   236	class VerifyPack(unittest.TestCase):
   237	    def copy(self, t):
   238	        """A sibling folder at the same depth, so the manifest's relative input paths still resolve."""
   239	        dst = PACK.parent / f".verify-copy-{os.getpid()}-{Path(t).name}"
   240	        self.addCleanup(shutil.rmtree, dst, True)
   241	        shutil.copytree(PACK, dst)
   242	        return dst
   243	
   244	    def test_intact_pack_verifies(self):
   245	        with tempfile.TemporaryDirectory() as t:
   246	            r = run.verify_pack(self.copy(t))
   247	            self.assertTrue(r["ok"], r)
   248	
   249	    def test_changed_byte_in_any_file_fails(self):
   250	        for name in ("edl.json", "qc.json", "captions.vtt"):
   251	            with tempfile.TemporaryDirectory() as t:
   252	                p = self.copy(t)
   253	                (p / name).write_bytes((p / name).read_bytes() + b" ")
   254	                self.assertFalse(run.verify_pack(p)["ok"], name)
   255	
   256	    def test_a_tick_written_into_redactions_is_refused(self):
   257	        with tempfile.TemporaryDirectory() as t:
   258	            p = self.copy(t)
   259	            red = json.loads((p / "redactions.json").read_text())
   260	            red["human_tick"] = {"by": "someone"}
   261	            (p / "redactions.json").write_text(json.dumps(red))
   262	            r = run.verify_pack(p)
   263	            self.assertFalse(r["ok"])
   264	
   265	    def test_a_missing_file_fails(self):
   266	        with tempfile.TemporaryDirectory() as t:
   267	            p = self.copy(t)
   268	            (p / "excerpts.json").unlink()
   269	            self.assertFalse(run.verify_pack(p)["ok"])
   270	
   271	
   272	if __name__ == "__main__":
   273	    unittest.main()
/Users/zero-suminc./.local/share/mise/shims/python3
/opt/homebrew/bin/ffmpeg

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 06-templates/motion/_tools/mb | sed -n '242,320p'
nl -ba 03-pipelines/_lib/paths.py | sed -n '1,110p'
rg -n 'def verify_pack' 03-pipelines/cut/run.py
nl -ba 03-pipelines/cut/run.py | sed -n '680,760p'
rg -n 'cut/tests|D[1-8]' 08-audit/checks/reviews 08-audit/findings.jsonl | head -n 20" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
   242	            elif c in "\"'`":
   243	                q = c
   244	            elif c in "([{":
   245	                depth += 1
   246	            elif c in ")]}":
   247	                if depth == 0:
   248	                    break
   249	                depth -= 1
   250	            elif c == "," and depth == 0:
   251	                break
   252	            j += 1
   253	        yield code[i:j].strip()
   254	
   255	def eval_arith(src):
   256	    """Evaluate a pure-number expression (+ - * / and parentheses). None when it holds anything else."""
   257	    import ast
   258	    if not re.fullmatch(r"[\d.\s+\-*/()]+", src):
   259	        return None
   260	    try:
   261	        return float(eval(compile(ast.parse(src, mode="eval"), "<d>", "eval"), {"__builtins__": {}}, {}))
   262	    except Exception:
   263	        return None
   264	
   265	def resolve_duration(expr, brand):
   266	    """Return the list of possible values of a duration expression, or None when it cannot be resolved statically."""
   267	    out = []
   268	    for alt in [x.strip() for x in expr.split("||")]:
   269	        if alt == "o.d":
   270	            continue                       # caller-supplied: the `d:` option at the call site is linted on its own
   271	        m = TOKEN.match(alt)
   272	        if m and isinstance(brand["motion"].get(m.group(1)), (int, float)):
   273	            out.append(float(brand["motion"][m.group(1)]))
   274	            continue
   275	        v = eval_arith(alt)
   276	        if v is None:
   277	            return None
   278	        out.append(v)
   279	    return out
   280	
   281	def lint_block(name, text, brand):
   282	    errs, warns = [], []
   283	    max_t = brand["motion"]["max_tween_s"]
   284	    script = "\n".join(re.findall(r"<script>(.*?)</script>", text, re.S))
   285	    script = re.sub(r"/\*brand-js:begin\*/.*?/\*brand-js:end\*/", "", script, flags=re.S)  # helpers are linted once in base.js
   286	    style = "\n".join(re.findall(r"<style>(.*?)</style>", text, re.S))
   287	    style = re.sub(r"/\*brand:begin\*/.*?/\*brand:end\*/", "", style, flags=re.S)
   288	    for i, line in enumerate(script.splitlines(), 1):
   289	        code = re.sub(r"/\*.*?\*/", "", line.split("//")[0])  # comments and markers are not code
   290	        if re.search(r"ease\s*:\s*[\"'](none|linear)[\"']", code) and "constant-motion" not in line:
   291	            errs.append(f"{name}: script line {i}: linear tween on a UI element: {line.strip()[:90]}")
   292	        if "ease_exit" in code and "/*exit*/" not in line:
   293	            errs.append(f"{name}: script line {i}: ease_exit token used outside an exit tween")
   294	        m = re.search(r"ease\s*:\s*[\"']([\w.]+)[\"']", code)
   295	        if m and re.search(r"\.in$", m.group(1)) and "/*exit*/" not in line:
   296	            errs.append(f"{name}: script line {i}: ease-in outside an exit tween: {line.strip()[:90]}")
   297	        # eases must be a string literal, a brand token, or the caller's `o.ease`: a computed ease cannot be checked
   298	        for ex in expr_after(code, "ease"):
   299	            for alt in [x.strip() for x in ex.split("||")]:
   300	                if re.fullmatch(r"[\"'][\w.()\-, ]+[\"']", alt) or alt == "o.ease" or (TOKEN.match(alt) and TOKEN.match(alt).group(1).startswith("ease_")):
   301	                    continue
   302	                if "constant-motion" in line:
   303	                    continue
   304	                errs.append(f"{name}: script line {i}: ease expression {alt!r} is computed; use a literal or a brand ease token so it can be linted")
   305	        if re.search(r"scale\s*:\s*0(?![.\d])", code) or re.search(r"scale\(0\)", code):
   306	            errs.append(f"{name}: script line {i}: scale(0) is banned (start 0.9-0.97 with opacity 0)")
   307	        if re.search(r"repeat\s*:\s*-1", code):
   308	            errs.append(f"{name}: script line {i}: repeat:-1 loop is banned")
   309	        if re.search(r"bounce|elastic|back\.", code):
   310	            errs.append(f"{name}: script line {i}: bounce/elastic/back ease on UI is banned")
   311	        exempt = "/*long*/" in line or '"#seam"' in line  # #seam = ambient background glow, not a UI element
   312	        for key in ("duration", "d"):
   313	            for ex in expr_after(code, key):
   314	                vals = resolve_duration(ex, brand)
   315	                if vals is None:
   316	                    if not exempt:
   317	                        errs.append(f"{name}: script line {i}: {key} expression {ex!r} cannot be resolved to a number, so it cannot be checked against max_tween_s {max_t}s (use literals or brand tokens, or mark /*long*/ if a deliberate hold)")
   318	                elif vals and max(vals) > max_t and not exempt:
   319	                    errs.append(f"{name}: script line {i}: tween {max(vals):g}s exceeds max_tween_s {max_t}s (mark /*long*/ if a deliberate marketing hold)")
   320	    for i, line in enumerate(style.splitlines(), 1):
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
489:def verify_pack(pack_dir: Path) -> dict:
08-audit/findings.jsonl:100:{"fix":"","id":"P06-W11","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`checks.py:286` D4 never checked the first frame; begging regex too narrow.","verdict":"CONFIRMED"}
08-audit/checks/reviews/transcripts/round1-E.md:328:`6afeaf853c9caf48bdf971bc` https://savee.com/i/D3k_S4i/ (Framer, superpower). Connection code: `canvas/connectors/` (PR #1).
08-audit/checks/reviews/transcripts/round1-E.md:541:- 2026-11-17 20:04 ZAB-17: Videos (round 3): no director needed. The team builds the account, content pillars, scripts and content calendar together over the next few days, then batch-films a week of 60-second videos at each weekly meeting (under an hour). Each person posts their own "problem I ran into today" updates. No glam; builders at a computer. Filming starts at next week s meeting. Meagan does not want to be a public face (on record, 2 to 1). The AI-avatar question is still open. Round 2 note: Alex directs the social campaigns. Source: grill round 2, Fluid Voice 2026-11-17 6:59 PM (session 31D8C069). Source: grill round 3, Fluid Voice 2026-11-17 7:47 PM (session 8B9C9B20).
08-audit/checks/reviews/transcripts/round1-E.md:1404:   106	    """Entries of a qc.json whose rubric code is in `rubrics` (D1..D6)."""
08-audit/checks/reviews/transcripts/round1-E.md:1786:    70	| D1 | 2 | `ffprobe` of `final-9x16.mp4`: 1080x1920, H.264 high, yuv420p, constant 30 fps, AAC 48 kHz, 8-12 Mbps, duration 20-45 s, no watermark. `proxy-480.mp4` is 4 MB or less. Original footage is hashed and unchanged. | `O/day01/v1/qc.json`, `A/checks/D1.json` | CMD |
08-audit/checks/reviews/transcripts/round1-E.md:1787:    71	| D2 | 3 | Every cut sits in silence. No dead air over 0.6 s. `blackdetect` and `freezedetect` empty. No repeated take (text similarity under 0.8 between kept segments). A visible change at least every 4 s. | `O/day01/v1/qc.json`, `edl.json` | CMD |
08-audit/checks/reviews/transcripts/round1-E.md:1788:    72	| D3 | 4 | Re-transcribing the render gives word error rate 2% or less against captions. Caption offset median 80 ms or less and p95 200 ms or less. No zero or negative cue. The last spoken sentence is covered. At most two displayed lines. Every caption box inside the safe zone in every sampled frame. Font 56 px or more. Contrast 4.5:1 or more. | `O/day01/v1/qc.json`, `captions.vtt` | CMD |
08-audit/checks/reviews/transcripts/round1-E.md:1789:    73	| D4 | 3 | First frame shows a face or the real object. On-screen hook 7 words or fewer, on screen by 0.5 s and until 1.5 s or later. First spoken word by 0.4 s. Day label present. Ending is a real question or stakes, never a follow request. | `O/day01/v1/qc.json`, `cut-sheet.md` | CMD plus Jev |
08-audit/checks/reviews/transcripts/round1-E.md:1790:    74	| D5 | 2 | Two-pass loudnorm: integrated -14 LUFS +/- 1, true peak -1 dBTP or lower. Measured on the render, not the plan. | `O/day01/v1/qc.json` | CMD |
08-audit/checks/reviews/transcripts/round1-E.md:1791:    75	| D6 | 4 | Truth and privacy. The quiet-word check compares original and post-cut transcripts; every lost content word has an editor decision; a seeded lost negation is caught. Every line traces to an event in the day log. The sensitive scan (2 fps frames, Jev image check plus OCR regex) finds zero unmasked hits and a planted secret frame is caught. `redactions.json` exists and a human ticked "I looked for anything private". Rules 1-9 pass. | `O/day01/v1/redactions.json`, `A/checks/D6.json`, `A/decisions.jsonl` | CMD plus Jev plus HUMAN (the tick) |
08-audit/checks/reviews/transcripts/round1-E.md:1792:    76	| D7 | 3 | Twelve motion blocks exist in `06-templates/motion/`, each with `block.html`, `params.schema.json`, `reference.json` naming a real reference, and five-frame PNGs (0/25/50/75/100%). Each passes `npx hyperframes@0.9.70 check`. No linear tween on UI elements. Blocks read tokens from `05-brand/brand.json`; changing one token and re-rendering changes every block (rebrand test). Day 1 uses at least six blocks. | `06-templates/motion/*/`, `A/checks/D7.json` | CMD plus PANEL (stills pack) |
08-audit/checks/reviews/transcripts/round1-E.md:1793:    77	| D8 | 3 | Review pack complete: all files in SPEC 3.4 P4. `review.html` runs offline and lets a reviewer replay 2 s either side of each cut, see IG and TikTok overlay crops, read the nine rules, and enter "restore the word at 00:12". A change request produces `v2` in 10 minutes or less (a one-caption change in 5 or less), v1 stays intact, and the v1 approval fails on v2. Unfamiliar-reviewer test: proof shot, rights line and both captions found in 90 s or less (timed record). A killed render replays to one canonical file. | `O/day01/v1/`, `O/day01/v2/`, `A/checks/D8.json` | CMD plus HUMAN (timed test) |
08-audit/checks/reviews/transcripts/round1-E.md:1799:    83	| E1 | 3 | `film-16x9.mp4` (45-75 s), `vertical-9x16.mp4` (15-30 s) and a 1:1 render exist, pass the container and loudness checks of D1 and D5, and carry captions in the safe zone. `scenes.json` holds editable scene sources. Correcting a scene from a reviewer note re-renders with all unaffected scenes frame-identical to v1 (`v2/`). | `O/product/`, `A/checks/E1.json` | CMD |
08-audit/checks/reviews/transcripts/round1-E.md:1855:   139	| D Founder video | 24 | D1 2, D2 3, D3 4, D4 3, D5 2, D6 4, D7 3, D8 3 |
08-audit/checks/reviews/transcripts/round1-E.md:1867:   151	Rows that need a person's signed record: B3 (one genuine approval), D6 (privacy tick), D8 (timed reviewer test), E2 (claims tick), G1 (claims tick), H2 (Monday read-through), I3 (would-post scores). These are listed in SPEC 6.4. The gate tests prove a model cannot write them. If a person has not answered by Gate A, the row stays at 0 and the run is reported as "waiting on a person", not failed by the machine. The 98 mark cannot be reached without those records; that is intended.
08-audit/checks/reviews/transcripts/round1-E.md:1876:   160	| D1-D8 | founder video criteria | R07-R09 |
08-audit/checks/reviews/transcripts/round1-E.md:2132:    64	        es = [e for e in checklib.qc_checks(daylib.qc_for(ctx, v), "D6") if e.get("id") in ("rules.name", "rules.price")]
08-audit/checks/reviews/transcripts/round1-E.md:2468:    64	        es = [e for e in checklib.qc_checks(daylib.qc_for(ctx, v), "D6") if e.get("id") in ("rules.name", "rules.price")]
08-audit/checks/reviews/transcripts/round1-E.md:2610:70-| D1 | 2 | `ffprobe` of `final-9x16.mp4`: 1080x1920, H.264 high, yuv420p, constant 30 fps, AAC 48 kHz, 8-12 Mbps, duration 20-45 s, no watermark. `proxy-480.mp4` is 4 MB or less. Original footage is hashed and unchanged. | `O/day01/v1/qc.json`, `A/checks/D1.json` | CMD |
08-audit/checks/reviews/transcripts/round1-E.md:2611:71-| D2 | 3 | Every cut sits in silence. No dead air over 0.6 s. `blackdetect` and `freezedetect` empty. No repeated take (text similarity under 0.8 between kept segments). A visible change at least every 4 s. | `O/day01/v1/qc.json`, `edl.json` | CMD |

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'import ast, hashlib, importlib.util, json, sys, types
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0,str(Path(\"03-pipelines\").resolve()))
from verify import checklib, daylib
from verify.ctx import Ctx, Shared, Cmd
root=Path.cwd()
mods={}
for n in range(1,9):
    spec=importlib.util.spec_from_file_location(\"review_D\"+str(n),root/\"08-audit/checks\"/(\"D\"+str(n)+\".py\"))
    m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m); mods[n]=m
shared=Shared(root,\"independent-read-only-review\")
ctx=Ctx(shared,\"probe\")
# Pure probes use actual check functions and never execute a subprocess.
with patch.object(daylib,\"versions\",return_value=[]):
    print(\"D5 empty version tree:\",mods[5].run(ctx))
with patch.object(daylib,\"versions\",return_value=[\"v1\",\"v2\"]),patch.object(daylib,\"container_parts\",return_value=[]),patch.object(daylib,\"qc_part\",return_value=(\"all_other_parts\",True,\"\")):
    r=mods[1].run(ctx); print(\"D1 otherwise good v1+v2:\",r[\"passed\"],r[\"parts\"][0])
try:
    print(\"D3 valid short VTT:\",mods[3].cues(\"WEBVTT\\n\\n00:00.000 --> 00:01.000\\nhello\\n\"))
except Exception as e:
    print(\"D3 valid short VTT raises:\",type(e).__name__,str(e))
for hook in (\"Start\",\"Start now\"):
    hw=mods[4].words(hook); hit=mods[4].matched(hw,hook); need=max(3,(len(hw)*2+2)//3)
    print(\"D4 perfect hook OCR:\",repr(hook),\"hit\",hit,\"need\",need,\"passes\",hit>=need)
print(\"D4 valid alternate ending OCR:\",mods[4].matched(mods[4].words(\"What should we build next\"),\"Can we fix this tomorrow?\"),\"required\",4)
with patch.object(ctx,\"sh\",return_value=Cmd([\"ffmpeg\"],1,\"No such filter: blackdetect\",0)):
    print(\"D2 failed detector yields:\",checklib.detect(ctx,\"absent.mp4\",\"blackdetect=d=0.1\",\"black_start\"))
with patch.object(ctx,\"sh\",return_value=Cmd([\"ffmpeg\"],1,\"Summary:\\nIntegrated loudness:\\n I: -14.0 LUFS\\nTrue peak:\\n Peak: -1.2 dBFS\\nERROR decoding rest of file\",0)):
    print(\"D5 nonzero ffmpeg accepted:\",checklib.loudness(ctx,daylib.rel(\"v1\",\"final-9x16.mp4\")))
# A minimal D3 report can pass with arbitrary non-media final bytes; no command is called.
class MemoryCtx(Ctx):
    def __init__(self,shared,rid,docs=None,texts=None):
        super().__init__(shared,rid); self.docs=docs or {};self.texts=texts or {};self.command_calls=[]
    def json(self,p,default=None):
        return self.docs.get(str(p),default)
    def text(self,p,default=\"\"):
        return self.texts.get(str(p),default)
    def sha(self,p):
        return hashlib.sha256(b\"not a video\").hexdigest()
    def sh(self,argv,**kw):
        self.command_calls.append(argv);return Cmd(argv,0,\"\",0)
digest=hashlib.sha256(b\"not a video\").hexdigest()
d3ctx=MemoryCtx(shared,\"D3\",{daylib.rel(\"v1\",\"edl.json\"):{\"segments\":[{\"words\":[{\"w\":\"hello\"}]}],\"last_word_e\":1},
    daylib.rel(\"v1\",\"qc.json\"):{\"sha256\":digest,\"checks\":[{\"rubric\":\"D3\",\"id\":\"captions.onset\",\"pass\":True}],\"method\":{\"offset\":\"independent\"}}},
    {daylib.rel(\"v1\",\"captions.vtt\"):\"WEBVTT\\n\\n00:00:00.000 --> 00:00:01.000\\nhello\\n\"})
with patch.object(daylib,\"versions\",return_value=[\"v1\"]):
    r=mods[3].run(d3ctx); print(\"D3 corrupt render + self report passes:\",r[\"passed\"],\"commands\",d3ctx.command_calls)
# Approval lookup is not bound to the video, identity, or privacy tick.
with patch.object(ctx,\"jsonl\",return_value=[{\"decision\":\"approve\",\"carrier\":\"slack_thread\",\"digest\":\"unrelated\",\"actor\":\"bot\"}]):
    print(\"D6 unrelated bot approval clears privacy requirement:\",daylib.human_tick_pending(ctx,\"privacy tick required\"))
# Exact D7 expression accepts six nonexistent block names.
tree=ast.parse((root/\"08-audit/checks/D7.py\").read_text())
node=next(n for n in ast.walk(tree) if isinstance(n,ast.Tuple) and n.elts and isinstance(n.elts[0],ast.Constant) and str(n.elts[0].value).startswith(\"the Day 1 pack records\"))
print(\"D7 six nonexistent block names pass:\",eval(compile(ast.Expression(node.elts[1]),\"<actual-D7-condition>\",\"eval\"),{\"used\":{\"v1\":[\"fake\"+str(i) for i in range(6)]}}))
shared.close()
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
D5 empty version tree: {'passed': True, 'observed': '', 'parts': []}
D1 otherwise good v1+v2: False {'name': 'Day 1 has v1, v2 and v3 pack folders', 'ok': False, 'detail': "['v1', 'v2']"}
D3 valid short VTT raises: ValueError not enough values to unpack (expected 3, got 2)
D4 perfect hook OCR: 'Start' hit 1 need 3 passes False
D4 perfect hook OCR: 'Start now' hit 2 need 3 passes False
D4 valid alternate ending OCR: 1 required 4
D2 failed detector yields: []
D5 nonzero ffmpeg accepted: {'lufs': -14.0, 'true_peak': -1.2}
D3 corrupt render + self report passes: True commands []
D6 unrelated bot approval clears privacy requirement: []
D7 six nonexistent block names pass: True

codex
Focused probes confirmed that D5 passes with no video versions, D3 can pass corrupt media using a self-reported QC entry, and D6 clears the privacy requirement with an unrelated approval. I also confirmed false failures for valid short WebVTT timestamps and one- or two-word hooks.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "cat assets/raw/day-01/source.json
rg -n 'synthetic|macOS|say|real|duration' assets/raw/day-01/*.json
rg -n '"'^##|privacy|truth|seed|D[1-8]|no API'"' 03-pipelines/verify/tests/test_verify.py | tail -n 35
nl -ba 03-pipelines/cut/run.py | sed -n '489,552p'
cat .mise.toml 2>/dev/null" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 0ms:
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
assets/raw/day-01/script.json:35:      "text": "Every line you see is real output from this machine.",
assets/raw/day-01/script.json:50:    "Rehearsal: terminal replay of real engine output; replace with the phone shot list from P3 when a person films."
assets/raw/day-01/source.json:7:  "duration_s": 215.150271,
assets/raw/day-01/source.json:8:  "visual": "terminal replay: real output of 8 engine and git commands, captured with real timing, drawn with Pillow and paced to at most 10 lines per second. Not a screen recording of a window. No person on screen.",
assets/raw/day-01/source.json:9:  "audio": "synthetic voice (macOS say, voices Samantha and Daniel) reading rehearsal_script.py: retakes, fillers, chatter, pauses and one quiet negation. Not a person. Internal only.",
assets/raw/day-01/terminal-capture.json:373:    "text": "eee8793 fix(research): correct ZAB-6 baseline, add Perplexity, isolated lanes, strict citation, real tool runs (#6)"
assets/raw/day-01/ground-truth.json:155:   "text": "Every line you see is real output from this machine."
assets/raw/day-01/ground-truth.json:164:   "text": "Every line you see is real output from this, from this machine."
assets/raw/day-01/ground-truth.json:173:   "text": "Every line you see is real output from this machine."
   489	def verify_pack(pack_dir: Path) -> dict:
   490	    """Check a finished pack: every file the manifest lists re-hashed; every pack file covered; qc.json, redactions.json and
   491	    the manifest all about the same final bytes; the privacy tick not forged into a file. A final that is absent because it
   492	    lives on shared storage (it is gitignored) is reported as `final_absent`, not hidden."""
   493	    problems: list[dict] = []
   494	    mp = pack_dir / "manifest.json"
   495	    if not mp.exists():
   496	        return {"ok": False, "checked": 0, "problems": [{"problem": "manifest.json is missing"}], "missing": ["manifest.json"], "final_absent": False}
   497	    rep = mf.verify(mp)
   498	    final_absent = False
   499	    for p in rep.problems:
   500	        if p.get("path") == FINAL and p.get("problem") == "file missing":
   501	            final_absent = True
   502	        else:
   503	            problems.append(p)
   504	    m = json.loads(mp.read_text())
   505	    outs = {Path(e["path"]).name: e for e in m.get("outputs", [])}
   506	    missing = [f for f in PACK_FILES if not (pack_dir / f).exists() and not (f == FINAL and final_absent)]
   507	    uncovered = [f for f in PACK_FILES if f != "manifest.json" and f not in outs]
   508	    problems += [{"kind": "coverage", "path": f, "problem": "pack file is not listed in the manifest outputs"} for f in uncovered]
   509	    fsha = (outs.get(FINAL) or {}).get("sha256")
   510	    def load(name):
   511	        try:
   512	            return json.loads((pack_dir / name).read_text())
   513	        except (OSError, ValueError):
   514	            return None
   515	    qc, red = load("qc.json"), load("redactions.json")
   516	    if qc is None:
   517	        problems.append({"kind": "qc", "problem": "qc.json is unreadable"})
   518	    else:
   519	        if qc.get("sha256") != fsha:
   520	            problems.append({"kind": "qc", "problem": "qc.json was made for different video bytes than the final in the manifest"})
   521	        mq = m.get("qc", {})
   522	        if mq.get("sha256") != sha256_file(pack_dir / "qc.json"):
   523	            problems.append({"kind": "qc", "problem": "manifest qc.sha256 is not the hash of qc.json"})
   524	        if mq.get("final_sha256") != fsha:
   525	            problems.append({"kind": "qc", "problem": "manifest qc.final_sha256 is not the final's hash"})
   526	    if red is None:
   527	        problems.append({"kind": "redactions", "problem": "redactions.json is unreadable"})
   528	    else:
   529	        if red.get("video_sha256") != fsha:
   530	            problems.append({"kind": "redactions", "problem": "redactions.json scanned different video bytes than the final in the manifest"})
   531	        if red.get("human_tick") is not None:
   532	            problems.append({"kind": "redactions", "problem": "human_tick is set in a file; a tick counts only from the authenticated approval record"})
   533	    if load("rights.json") != m.get("rights"):
   534	        problems.append({"kind": "rights", "problem": "rights.json differs from the manifest rights block"})
   535	    return {"ok": not problems and not missing, "checked": rep.checked, "problems": problems, "missing": missing, "final_absent": final_absent}
   536	
   537	
   538	def replay(day, version: int | None = None, *, root: Path | None = None) -> dict:
   539	    """Rebuild the EDL of a finished version from its stored inputs alone (no model, no network) and compare."""
   540	    root = root or engine_root()
   541	    v = version or latest_version(day, root)
   542	    pack_dir = cm.pack_dir(day, v, root)
   543	    inp = json.loads((pack_dir / "inputs.json").read_text())
   544	    stored = json.loads((pack_dir / "edl.json").read_text())
   545	    tmp = cm.work_dir(day, v, root) / "replay"
   546	    i = ing.ingest(day, tmp, root)
   547	    samples16, sr16 = cm.read_wav(Path(i["wav16"]))
   548	    lv = timing.loudness(samples16, sr16)
   549	    ov = inp.get("overrides", {})
   550	    pick_ids = {l["id"]: (ov.get("picks", {}).get(l["id"]) or inp["picks"][l["id"]]["pick"]) for l in inp["script"]["lines"]}
   551	    edl = edlmod.build_edl(inp["picked_takes"], pick_ids, [l["id"] for l in inp["script"]["lines"]], lv, i["duration_s"],
   552	                           restore=tuple(ov.get("restore_src", [])), decisions=tuple(ov.get("decisions", [])))

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'import ast, hashlib, importlib.util, json, sys
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0,str(Path(\"03-pipelines\").resolve()))
from verify import checklib, daylib
from verify.ctx import Ctx, Shared, Cmd
root=Path.cwd(); shared=Shared(root,\"independent-read-only-review\")
mods={}
for n in (1,2,3,4,6,7,8):
 s=importlib.util.spec_from_file_location(\"rd\"+str(n),root/\"08-audit/checks\"/(\"D\"+str(n)+\".py\"))
 m=importlib.util.module_from_spec(s);s.loader.exec_module(m);mods[n]=m
for n in (1,3):
 c=Ctx(shared,\"D\"+str(n));r=mods[n].run(c)
 print(\"LIVE READ-ONLY D\"+str(n)+\":\",r[\"passed\"],\"commands\",len(c.commands),\"failures\",[p[\"name\"] for p in r[\"parts\"] if not p[\"ok\"]])
# Exercise D2'\\''s whole run with good cut audio and unique segment text.
class D2Ctx(Ctx):
 def json(self,p,default=None):
  if str(p).endswith(\"edl.json\"):
   return {\"last_word_e\":20,\"cuts\":[{\"out_t\":2,\"in_silence\":True,\"level_before_db\":-80,\"level_after_db\":-80}],
    \"segments\":[{\"words\":[{\"w\":w}]} for w in [\"alpha\",\"bravo\",\"delta\",\"echo\"]]}
  return super().json(p,default)
 def sh(self,argv,**kw):
  return Cmd(argv,0,\"mean_volume: \"+(\"-80\" if \"-ss\" in argv else \"-14\")+\" dB\",0)
with patch.object(checklib,\"detect\",return_value=[]),patch.object(daylib,\"qc_part\",return_value=(\"other QC\",True,\"\")):
 r=mods[2].run(D2Ctx(shared,\"D2\"))
 print(\"D2 four distinct good segments:\",r[\"passed\"],[p for p in r[\"parts\"] if not p[\"ok\"]])
# Inspect actual D8 code using virtual changed bytes, real existing pack files, and no subprocesses.
class Virtual(Ctx):
 def __init__(self,shared):
  super().__init__(shared,\"D8\");self.files={}
 def put(self,path,obj):
  self.files[path]=(json.dumps(obj) if not isinstance(obj,str) else obj).encode()
 def json(self,path,default=None):
  return json.loads(self.files[str(path)]) if str(path) in self.files else super().json(path,default)
 def text(self,path,default=\"\"):
  return self.files[str(path)].decode() if str(path) in self.files else super().text(path,default)
 def sha(self,path):
  return hashlib.sha256(self.files[str(path)]).hexdigest() if str(path) in self.files else super().sha(path)
 def sh(self,argv,**kw):
  raise AssertionError(\"review must not run \"+repr(argv))
c=Virtual(shared);vs=daylib.versions(c)
for v in vs:
 man=c.json(daylib.rel(v,\"manifest.json\"))
 man[\"outputs\"]=[o for o in man[\"outputs\"] if o[\"path\"]==\"final-9x16.mp4\"]
 c.put(daylib.rel(v,\"manifest.json\"),man)
data={\"rules\":[\"\"]*9,\"cuts\":[{\"out_t\":999} for _ in c.json(daylib.rel(\"v1\",\"edl.json\"))[\"cuts\"]],
      \"zones\":{\"unused\":1},\"final_sha256\":c.sha(daylib.rel(\"v1\",\"final-9x16.mp4\"))}
t=\"\".join(\"<div id=\\\"\"+i+\"\\\"></div>\" for i in mods[8].SECTIONS)
t+=\"<script id=\\\"data\\\" type=\\\"application/json\\\">\"+json.dumps(data)+\"</script>\"
t+=\"<"'!-- replayCut replay 2 s either side IG TikTok restore the word at 00:12 -->"
t+="<script src = '"\\\"https://example.invalid/needs-network.js\\\"></script>\"
c.put(daylib.rel(\"v1\",\"review.html\"),t)
for v in (\"v2\",\"v3\"):
 c.put(daylib.rel(v,\"review.html\"),\"online-only broken review page\")
for name,old,new in ((\"change-request-v2.json\",\"v1\",\"v2\"),(\"change-request-v3.json\",\"v2\",\"v3\")):
 d=c.json(daylib.DAY+\"/\"+name);d.update(v1_manifest_sha256=c.sha(daylib.rel(old,\"manifest.json\")),v2_manifest_sha256=c.sha(daylib.rel(new,\"manifest.json\")),wall_s=-1,v1_unchanged=True)
 c.put(daylib.DAY+\"/\"+name,d)
with patch.object(checklib,\"pytest_part\",return_value=(\"tests isolated from review\",True,\"not executed\")):
 shared.dec={}
 r=mods[8].run(c);print(\"D8 fake nonfunctional online review + final-only manifest + negative wall time: machine failures\",[p[\"name\"] for p in r[\"parts\"] if not p[\"ok\"]],\"waiting\",r.get(\"waiting_on_person\"))
 shared.dec={\"D8-timed-review\":{\"state\":\"recorded\"}}
 print(\"D8 same fixtures + recorded HUMAN state: passed\",mods[8].run(c)[\"passed\"])
# Demonstrate the path chosen by the test suite that D8 invokes, intercepting the write.
s=importlib.util.spec_from_file_location(\"review_test_paths\",root/\"03-pipelines/cut/tests/test_review_fixes.py\")
m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
tc=m.VerifyPack(\"test_intact_pack_verifies\")
with patch.object(m.shutil,\"copytree\") as cp:
 dest=tc.copy(\"/tmp/read-only-review-no-created-file\")
 print(\"D8 invoked test copy destination outside /tmp:\",dest,\"actual copy intercepted\",cp.call_count)
shared.close()
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 213ms:
LIVE READ-ONLY D1: True commands 3 failures []
LIVE READ-ONLY D3: True commands 0 failures []
D2 four distinct good segments: False [{'name': 'no repeated take: text similarity under 0.8 between every pair of kept segments', 'ok': False, 'detail': '4 segments, worst 0.22'}]
D8 fake nonfunctional online review + final-only manifest + negative wall time: machine failures [] waiting True
D8 same fixtures + recorded HUMAN state: passed True
D8 invoked test copy destination outside /tmp: /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/day01/.verify-copy-324-read-only-review-no-created-file actual copy intercepted 1

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "rg -n 'checklist-reveal|counter|twelve|12 reusable|motion blocks|6\\.3|stills' 01-plan/SPEC.md
nl -ba 01-plan/SPEC.md | sed -n '350,392p'
ls -ld 06-templates/motion/_reports
sed -n '1,70p' 03-pipelines/cut/sensitive.py
rg -n 'api\\.anthropic\\.com|api\\.openai\\.com|slack|post\\(|send|requests|http|spend' 08-audit/checks/D{1,2,3,4,5,6,7,8}.py 06-templates/motion/_tools/mb 03-pipelines/cut/tests/*.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
206:| Judge panel | Sol, Carbon, Grok, fresh Opus, Jev | `judge.json` | Section 6.3 |
229:8. Place visuals (Opus): inserts, punch-ins 100% to 108% on jump cuts, motion blocks.
234:13. QC (below). 14. Judge (section 6.3). 15. Pack and Slack review card. 16. Approve (a person). 17. Hand off (code; section 4). 18. Record the post: the poster replies with the URL and code checks it resolves.
246:**P6 `stills`.** Templates in `06-templates/stills/`, designed by Opus from a reference. Carousel 1080x1350, six slides, 30 words or fewer per slide, text 40 px or more, slide 1 has 9 words or fewer, last slide a real question, editable sources, reading order, alt text that describes the actual image. Cover 1080x1920 with the title inside the centre 1080x1350 zone; a person reading a 180x320 downscale and a 160 px centred thumbnail can still read the title and identify the event. Rendered with `hyperframes snapshot` or `agent-browser`.
351:| 6 | Carousel | `O/stills/slide-01.png` ... `slide-06.png`, `alt.json` | Template plus a real story beat |
352:| 7 | Covers | `O/stills/cover-01.png` ... `cover-03.png` | Template |
361:### 6.3 The quality gate
405:- **P1, by 2026-11-30 (Gate B):** intel routines, inbox router and Grok Bot capture, story miner, idea judge and hook generator, mentor critique, remaining six motion blocks (`counter`, `checklist-reveal`, `quote-card`, `screen-frame-zoom`, `split-compare`, `timeline`), carousel and cover templates, measure imports, full panel and calibration, launchd jobs, first Monday review, platform-app status, all PIPELINE tables.
419:5. P07 stills and b-roll (after P05), P09 AEO and email, P11 measure and learn (after P06), P12 ops and OpenMausBot after P01 and P02.
485:$ME/03-pipelines/  _lib/, intel/, plan/, script/, cut/, qc/, product/, stills/, aeo/, email/, digest/, measure/, learn/, judge/, gate/, ops/
488:$ME/06-templates/  video/daily-v1/, video/product-v1/, motion/<block>/, stills/carousel-v1/, stills/cover-v1/, email/, aeo/, review/, dashboard/
492:$ME/assets/        raw/, generated/, renders/, stills/, audio/, INDEX.json
497:Twelve motion blocks live in `06-templates/motion/`, each with `block.html`, `params.schema.json`, `reference.json` and five-frame PNGs.
   350	| 5 | Sales film | `O/product/film-16x9.mp4`, `vertical-9x16.mp4`, `scenes.json`, `fidelity.md`, `claims.md`, `v2/` | ZAB-39 demo, code-recreated UI |
   351	| 6 | Carousel | `O/stills/slide-01.png` ... `slide-06.png`, `alt.json` | Template plus a real story beat |
   352	| 7 | Covers | `O/stills/cover-01.png` ... `cover-03.png` | Template |
   353	| 8 | AEO page | `O/aeo/page.md`, `answer.html`, `schema.jsonld`, `evidence.md`, `claims.md`, `observations.jsonl` | Baseline gaps, prompt 17 plus 2 more |
   354	| 9 | Email | `O/email/warm.eml`, `cold.eml`, `review.json`, plus segment drafts | Offer brief; fictional `.invalid` recipients |
   355	| 10 | Digest | `O/intel/digest.md`, `digest.html`, `observations.jsonl` | Real intel tables |
   356	| 11 | Dashboard and Monday review | `O/learning/dashboard.html`, `monday.md` | SQLite; replay data in a separate rehearsal view |
   357	| 12 | B-roll in use | Inside #2 or #5 with job ID, cost, prompt in the manifest | Seedance 2.0, no person, no UI |
   358	| 13 | OpenMausBot pilot receipts | `A/openmausbot/` | Section 7, P12 |
   359	| 14 | Decisions and judging | `A/decisions.jsonl`, `A/blind/`, `A/checks/`, `A/score.json`, `A/astra-scorecard.md` | People, panel, audit |
   360	
   361	### 6.3 The quality gate
   362	
   363	**Blind panel.** Judges: Sol, Carbon, Grok, and a fresh-context Opus that did not build the asset. At least three families must be active and proven to accept the supplied modality. Jev answers typed questions (promise: no; hype: no; would both viewers follow: yes).
   364	
   365	**Blind pack.** The judge sees the asset and the brief it had to meet. It does not see the model, prompts, manifest, QC or iteration history. `engine judge` strips them, lints the pack for vendor and model names, randomises A/B per judge and seals the key until all verdicts lock. For video the pack holds frames at 0, 0.5, 1, 2 s then every 2 s plus every cut and caption boundary, the first three seconds, the final spoken sentence, the timed caption track, the transcript, and loudness numbers. The exact inputs and modalities each judge consumed are recorded. A producer who made neither cut registers each pair.
   366	
   367	**Calibration (per asset type, `04-agents/judges/<type>/`).** 3 anchors (known-good work by top founders or studios, kept as URLs plus our own notes and privately captured frames; internal study only; git-ignored; not redistributed) and 3 slop controls. A judge counts only if it ranks every anchor above every slop control. An invalid judge is dropped from that run and logged. Benchmarks to anchor: Sizzle's founder-take edit at 04:41 (rough-to-finished), Ordinary Folk's "Introducing Spline" film (sales film), and a human-picked creator for pacing.
   368	
   369	**Dimensions (1-5 each):** opening clarity; truthful proof; visual continuity; phone readability; pacing and structure; founder or editorial voice. A judge cites a timestamp for each and at least one specific observation from the last third of each film.
   370	
   371	**Pass rule.** Each judge's mean 4.4 or more. Every dimension 4.0 or more for every judge. The candidate wins the forced choice against the matched comparison cut and against all three slop controls. Ties and missing data fail. Removing either family's ballot, or changing the candidate hash, must make the criterion fail. Scripts, emails and AEO pages go as anonymised text. Stills and films go as vision input. Humans then play both complete films with sound at phone size and confirm clean speech, timing and mix, plus the everyday-viewer and developer-viewer tests. A person's "would post as is" score is 4 or 5 of 5 per example type (videos: Devin and one of Alex or Meagan; AEO: Meagan; email: the ZAB-55 approver, Devin until it settles). A model cannot produce these records; the gate tests prove that.
   372	
   373	### 6.4 People must supply (the only items that wait on a person)
   374	
   375	| Item | Who | By |
   376	|---|---|---|
   377	| 3 or more minutes of test phone footage of Script 1, retakes left in | Any consenting team member | 2026-11-21 |
   378	| Approval of the proposed 20-creator watchlist (machine proposes, a person approves) | Devin or Meagan | 2026-11-21 (list may grow to person-picked by 2026-11-27) |
   379	| Approval replies on review cards, one reply each | Devin, Alex, Meagan | Daily |
   380	| Posting from native apps and the URL back | The poster (ZAB-101) | Daily |
   381	| IG professional account, Facebook Page, Meta app for read-only insights | Devin | 2026-11-25 |
   382	| Monday TikTok Studio CSV | The poster | Weekly |
   383	| Decisions ZAB-51 (name), ZAB-54, ZAB-55, ZAB-101, price on screen | The team | Their own dates |
   384	| Read the Higgsfield licence for music and sound in business posts | Devin or Alex | Before any generated audio ships |
   385	| On-camera consent for each person who appears | Each person | Before their first video |
   386	| Yes or no on one Tella free-trial comparison (new account) | Devin | Optional |
   387	
   388	### 6.5 Live attestations (not scored; they keep the score honest)
   389	
   390	| ID | What | When |
   391	|---|---|---|
   392	| L1 | The real Day 1 cut (not rehearsal) passes the D-section checks and the blind panel, approved by two people | After 2026-11-23 |
drwxr-xr-x@ 6 zero-suminc.  staff  192 Nov 19 02:47 06-templates/motion/_reports
"""Sensitive scan (SPEC 3.4 step 9, rule 8): frames at 2 fps, OCR plus patterns on every frame, a Jev image check on a
subset, masks for what OCR can place, and `redactions.json`. A person must still tick "I looked for anything private".

A hit is {t, kind, source, preview (masked), bbox or null, status}. A hit with a box is masked by `apply_masks` (a
filled box over the footage for that half second); a Jev-only hit has no box, so it stays unmasked until a person looks.
The scan never writes the matched text: only its kind, length and first four characters.
"""
from __future__ import annotations

import concurrent.futures as cf
import json
import re
import shutil
from pathlib import Path

from _lib import secrets_scan
from _lib.hashing import sha256_file
from . import common as cm
from . import jev

FPS = 2
JEV_EVERY = 6           # one frame in six (every 3 s) goes to Jev
DENSE_FPS = 10          # a rescan around a mask looks at this rate, so a mask that is a frame short shows up
PAD_T = 1.0 / FPS + 0.04  # a hit is seen at one 2 fps sample; the text may start or end anywhere within a sample gap of it
MERGE_GAP = 1.0          # seconds: sensitive text that comes back within this gap is one stretch
FRAME_W = 1080
JEV_YES = 0.85          # a Jev yes at or above this is a hit; 0.5-0.85 is reported for a person to look at
EXTRA = (
    ("generic_key", re.compile(r"\b(?:sk|pk|rk|ak)[-_][A-Za-z0-9_\-]{14,}")),
    ("email", re.compile(r"\b[A-Za-z0-9._%+\-]{2,}@[A-Za-z0-9\-]{2,}\.[A-Za-z]{2,}\b")),
    ("phone", re.compile(r"(?<![\d.])(?:\+?1[ .\-]?)?\(?\d{3}\)?[ .\-]\d{3}[ .\-]\d{4}(?![\d.])")),
    ("long_hex_token", re.compile(r"(?i)\b(?:key|token|secret|passw\w*)\b\W{0,4}[0-9a-f]{32,}\b")),
    # an assignment to a secret-named variable: OCR breaks the value with spaces ("s k-p Lanted-..."), so any value counts
    ("secret_assign", re.compile(r"\b[A-Za-z][A-Za-z0-9_]*(?:KEY|TOKEN|SECRET|PASSWORD|PASSWD)\s*[=:]\s*['\"]?\S.{5,}")),
    ("password_assign", re.compile(r"(?i)\bpassw(?:or)?d\s*[:=]\s*\S{4,}")),
)
JEV_Q = ("The image in state key img is one frame of a short video that shows a computer screen. Does the screen show a "
         "secret or private item: an API key, access token, password, private key, a full email address, a phone number, "
         "a payment card number or a private message? Ordinary command names, file paths, version numbers and test results "
         "are not private.")


def extract_frames(video: Path, out: Path, fps: int = FPS) -> list[tuple[float, Path]]:
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    # lifted brightness helps tesseract read text that sits under a scrim; the file stays a plain PNG
    cm.ffmpeg(["-i", str(video), "-vf", f"fps={fps}", str(out / "f%04d.png")], timeout=600)
    return [((i) / fps, p) for i, p in enumerate(sorted(out.glob("f*.png")))]


def extract_window(video: Path, out: Path, t0: float, t1: float, fps: int = DENSE_FPS) -> list[tuple[float, Path]]:
    """Frames at `fps` inside [t0, t1] only: the dense rescan around a mask."""
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    cm.ffmpeg(["-ss", f"{max(0.0, t0):.3f}", "-t", f"{max(0.1, t1 - t0):.3f}", "-i", str(video), "-vf", f"fps={fps}", str(out / "d%04d.png")],
              timeout=300)
    return [(max(0.0, t0) + i / fps, p) for i, p in enumerate(sorted(out.glob("d*.png")))]


def ocr_lines(png: Path, work: Path) -> list[dict]:
    """[{text, bbox:[x0,y0,x1,y1]}] one entry per text line (tesseract TSV)."""
    boosted = work / (png.stem + "-ocr.png")
    cm.ffmpeg(["-i", str(png), "-vf", "format=gray,lut=y='min(255,val*3)'", str(boosted)])
    r = cm.sh(["tesseract", str(boosted), "-", "--psm", "11", "tsv"], timeout=120)
    if r.returncode != 0:
        boosted.unlink(missing_ok=True)
        raise cm.CutError(f"tesseract failed on {png.name}: {(r.stderr or '')[:80]}")
    lines: dict[tuple, dict] = {}
03-pipelines/cut/tests/test_core.py:2:restore requests, take choice with a failing model, atomic publish, sensitive-scan patterns and masks."""
08-audit/checks/D7.py:40:            if not rs or not all(str(r.get("url", "")).startswith("https://") and r.get("what_we_took") and r.get("rights") for r in rs):
08-audit/checks/D7.py:41:                bad.append(f"{n}/reference.json lacks https url, what_we_took and rights")
08-audit/checks/D7.py:51:    parts.append(("every block has block.html, params.schema.json, a reference.json with https url, what_we_took and rights, and five 1080x1920 frame PNGs", not bad, "; ".join(bad[:5])))
08-audit/checks/D8.py:30:        ext = [u for u in re.findall(r"""(?:src|href)=["'](https?://[^"']+)""", t)] + re.findall(r"@import\s+url\(\s*['\"]?https?://[^)]+", t) + re.findall(r"""<script[^>]+src=["']https?://""", t)
08-audit/checks/D8.py:49:    # change requests
06-templates/motion/_tools/mb:23:GSAP = "https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"
06-templates/motion/_tools/mb:397:            if not ref.get("references") or not all(r.get("url", "").startswith("http") and r.get("what_we_took") for r in ref["references"]):

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 03-pipelines/qc/checks.py | sed -n '112,178p'
nl -ba 03-pipelines/verify/decisions.py | sed -n '138,240p'
rg -n 'two|loudnorm' 07-outputs/acceptance-01/day01/v1/qc.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
   112	    argv = ["ffmpeg", "-nostdin", "-hide_banner", "-i", str(final)]
   113	    if vf:
   114	        argv += ["-vf", vf, "-an"]
   115	    if af:
   116	        argv += ["-af", af, "-vn"]
   117	    r = _run(argv + ["-f", "null", "-"])
   118	    return r.stderr
   119	
   120	
   121	def silences(final: Path, db: float = -50.0, d: float = 0.3) -> list[tuple[float, float]]:
   122	    log = _filter_log(final, af=f"silencedetect=n={db}dB:d={d}")
   123	    starts = [float(x) for x in re.findall(r"silence_start: (-?[\d.]+)", log)]
   124	    ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", log)]
   125	    dur = float(probe(final)["format"]["duration"])
   126	    if len(starts) > len(ends):
   127	        ends.append(dur)
   128	    return list(zip(starts, ends))
   129	
   130	
   131	def frame_changes(final: Path, *, fps: int = 6, w: int = 54, h: int = 96, pix_delta: int = 12, share: float = 0.02) -> list[float]:
   132	    """Times where the picture changes visibly (2% of pixels move by more than 12 grey levels)."""
   133	    r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", str(final), "-vf", f"fps={fps},scale={w}:{h}:flags=area,format=gray",
   134	                        "-f", "rawvideo", "-"], env=envsafe.tool_env(), capture_output=True, timeout=600)
   135	    data, n = r.stdout, w * h
   136	    frames = [data[i:i + n] for i in range(0, len(data) - n + 1, n)]
   137	    out = [0.0]
   138	    for i in range(1, len(frames)):
   139	        moved = sum(1 for p, q in zip(frames[i - 1], frames[i]) if abs(p - q) > pix_delta)
   140	        if moved / n >= share:
   141	            out.append(round(i / fps, 3))
   142	    return out
   143	
   144	
   145	def cuts(final: Path, edl: dict, words: list[dict], dur: float) -> list[dict]:
   146	    out = []
   147	    bad = [c for c in edl["cuts"] if not c["in_silence"]]
   148	    inside = [c["out_t"] for c in edl["cuts"] if any(w["s"] + 0.01 < c["out_t"] < w["e"] - 0.01 for w in words)]
   149	    out.append(chk("cuts.silence", "D2", "every cut sits in silence (source below -48 dB on both sides)", not bad,
   150	                   f"{len(edl['cuts']) - len(bad)}/{len(edl['cuts'])} in silence", "all", json.dumps(bad)[:200] if bad else ""))
   151	    out.append(chk("cuts.word", "D2", "no cut inside a spoken word (re-transcribed words)", not inside, f"{len(inside)} cuts inside a word",
   152	                   "0", json.dumps(inside)))
   153	    last = edl["last_word_e"] + 0.4
   154	    sil = [s for s in silences(final, -50.0, 0.3) if s[0] < last]
   155	    long_ = [(round(s, 2), round(min(e, last), 2)) for s, e in sil if min(e, last) - s >= 0.6]
   156	    maxs = max([min(e, last) - s for s, e in sil], default=0.0)
   157	    out.append(chk("cuts.dead_air", "D2", "no dead air of 0.6 s or more (-50 dB) between the start and the last word", not long_,
   158	                   f"longest {maxs:.2f} s", "< 0.6 s", json.dumps(long_)))
   159	    tail = dur - edl["last_word_e"]
   160	    out.append(chk("cuts.end_hold", "D2", "end card hold after the last word", tail <= 2.0, round(tail, 2), "<= 2.0 s",
   161	                   "the question card holds on screen while the voice stops; it is not dead air in the talk"))
   162	    bl = re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", _filter_log(final, vf="blackdetect=d=0.1:pic_th=0.998:pix_th=0.04"))
   163	    out.append(chk("cuts.black", "D2", "blackdetect empty", not bl, f"{len(bl)} black runs", "0", json.dumps(bl)))
   164	    fr = re.findall(r"freeze_start: ([\d.]+)", _filter_log(final, vf="freezedetect=n=-60dB:d=0.6"))
   165	    out.append(chk("cuts.freeze", "D2", "freezedetect empty (no frame held 0.6 s or more)", not fr, f"{len(fr)} freezes", "0", json.dumps(fr)))
   166	    ch = frame_changes(final)
   167	    gaps = [round(b - a, 2) for a, b in zip(ch, ch[1:] + [dur])]
   168	    out.append(chk("rhythm.visual", "D2", "a visible change at least every 4 s", max(gaps, default=99) <= 4.0,
   169	                   f"longest still stretch {max(gaps, default=0):.2f} s over {len(ch)} changes", "<= 4.0 s"))
   170	    sim, multi = repeat_stats(edl["segments"])
   171	    out.append(chk("cuts.repeat", "D2", "no repeated take (kept segments differ, one take per line)", sim <= 0.8 and not multi,
   172	                   f"max segment text similarity {sim:.2f}; lines with more than one take: {multi or 'none'}", "<= 0.80, one take per line"))
   173	    return out
   174	
   175	
   176	def repeat_stats(segments: list[dict]) -> tuple[float, dict]:
   177	    """(highest text similarity between kept segments of different takes, {line: [take ids]} for a line cut from two takes)."""
   178	    segs = [(sg.get("take"), " ".join(w["w"] for w in sg["words"]).lower()) for sg in segments]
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
999:      "name": "no two caption chunks on screen at once (a chunk arrives after the last one has gone)",
1029:      "name": "at most two displayed lines",
1223:      "name": "rule 1: no module in cut/ or qc/ imports a network client or names a posting host",
1761:      "how": "static scan of 25 pipeline modules for network clients and posting hosts; the pack ends at a handoff request",

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'import argparse, importlib.machinery, importlib.util, json, sys, types
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0,str(Path(\"03-pipelines\").resolve()))
from verify.ctx import Cmd, Ctx, Shared
root=Path.cwd()
s=importlib.util.spec_from_file_location(\"d6_ocr_probe\",root/\"08-audit/checks/D6.py\")
d6=importlib.util.module_from_spec(s);s.loader.exec_module(d6)
shared=Shared(root,\"ocr-read-only-probe\");ctx=Ctx(shared,\"D6\")
with patch.object(ctx,\"sh\",return_value=Cmd([\"tesseract\"],1,\"image cannot be read\",0)):
 masked=d6.ocr_png(ctx,Path(\"/tmp/nonexistent-input.png\"),Path(\"/tmp/nonexistent-output.png\"))
 print(\"D6 masked image OCR command failure returns\",repr(masked),\"and counts clean\",not d6.SECRET.search(masked))
loader=importlib.machinery.SourceFileLoader(\"mb_read_only_probe\",str(root/\"06-templates/motion/_tools/mb\"))
s=importlib.util.spec_from_loader(loader.name,loader);mb=importlib.util.module_from_spec(s);loader.exec_module(mb)
a=argparse.Namespace(root=str(root/\"06-templates/motion\"),only=\"counter\",stage=\"/tmp/scratch-stage-not-created\")
with patch.object(mb,\"cmd_stage\"),patch.object(mb,\"blocks\",return_value=[\"counter\"]),patch.object(mb,\"run\",return_value=types.SimpleNamespace(returncode=0,stdout=\"\",stderr=\"\")),patch.object(Path,\"mkdir\",autospec=True) as mkdir:
 mb.cmd_check(a)
 print(\"D7 mb check mkdir target(s):\",[str(c.args[0]) for c in mkdir.call_args_list])
# cmd_rebrand renders are stubbed; exercise its real decision on stale saved frame evidence.
a.token=\"color.accent\";a.value=\"#000000\";a.brand=str(root/\"05-brand/brand.json\")
vals=[(10,0)]*5+[(0,0)]*5+[(100,0)]*5
with patch(\"tempfile.mkdtemp\",return_value=\"/tmp/rebrand-not-created\"),patch.object(mb,\"load_brand\",return_value={\"color\":{\"accent\":\"#ffffff\"}}),patch.object(mb.shutil,\"copytree\"),patch.object(Path,\"write_text\",return_value=0),patch.object(Path,\"mkdir\"),patch.object(mb,\"cmd_sync\"),patch.object(mb,\"snap_block\"),patch.object(mb,\"img_diff\",side_effect=vals),patch.object(mb,\"blocks\",return_value=[\"counter\"]):
 print(\"D7 actual rebrand command with saved frames 100% stale:\")
 mb.cmd_rebrand(a)
shared.close()
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 0ms:
Traceback (most recent call last):
  File "<string>", line 24, in <module>
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/06-templates/motion/_tools/mb", line 588, in cmd_rebrand
    rows.append((n, per, ctl, changed, ok, {"block_html": sha(ns["base"].root + f"/{n}/block.html"), "block_html_changed": sha(ns["changed"].root + f"/{n}/block.html")}))
                                                          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/06-templates/motion/_tools/mb", line 546, in sha
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()[:16]
                          ^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/pathlib.py", line 1019, in read_bytes
    with self.open(mode='rb') as f:
         ^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/pathlib.py", line 1013, in open
    return io.open(self, mode, buffering, encoding, errors, newline)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: '/tmp/rebrand-not-created/base/motion/counter/block.html'
D6 masked image OCR command failure returns '' and counts clean True
check counter: PASS errors=0 warnings=0
D7 mb check mkdir target(s): ['/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/06-templates/motion/_reports']
D7 actual rebrand command with saved frames 100% stale:
rebrand-test: token color.accent: #ffffff -> #000000   (work dir /tmp/rebrand-not-created; the real brand.json and blocks are untouched)

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'import argparse, importlib.machinery, importlib.util, sys
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0,str(Path(\"03-pipelines\").resolve()))
root=Path.cwd();loader=importlib.machinery.SourceFileLoader(\"mb_read_only_probe\",str(root/\"06-templates/motion/_tools/mb\"));s=importlib.util.spec_from_loader(loader.name,loader);mb=importlib.util.module_from_spec(s);loader.exec_module(mb)
a=argparse.Namespace(root=str(root/\"06-templates/motion\"),only=\"counter\",stage=\"/tmp/not-created\",token=\"color.accent\",value=\"#000000\",brand=str(root/\"05-brand/brand.json\"))
vals=[(10,0)]*5+[(0,0)]*5+[(100,0)]*5
with patch(\"tempfile.mkdtemp\",return_value=\"/tmp/rebrand-not-created\"),patch.object(mb,\"load_brand\",return_value={\"color\":{\"accent\":\"#ffffff\"}}),patch.object(mb.shutil,\"copytree\"),patch.object(Path,\"write_text\",return_value=0),patch.object(Path,\"mkdir\"),patch.object(mb,\"cmd_sync\"),patch.object(mb,\"snap_block\"),patch.object(mb,\"img_diff\",side_effect=vals),patch.object(mb,\"blocks\",return_value=[\"counter\"]),patch.object(mb,\"sha\",return_value=\"irrelevant-stub\"):
 mb.cmd_rebrand(a)
 print(\"D7 stale frame probe: rebrand returned successfully\")
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
rebrand-test: token color.accent: #ffffff -> #000000   (work dir /tmp/rebrand-not-created; the real brand.json and blocks are untouched)
block                     0%     25%     50%     75%    100%   frames_changed  control_max  verdict   (cells = % of pixels that differ from the fresh baseline)
counter                10.00   10.00   10.00   10.00   10.00   5/5             0.00        CHANGED
note: counter: saved frame PNGs differ from a fresh render by up to 100.00% (run `mb snap` to refresh them)
rebrand-test: PASS: 1/1 blocks changed after editing one token in brand.json (fresh baseline and control rendered in the same run)
rebrand-test: --only run, so _reports/rebrand-test.json and the before/after sheet were left as they were
D7 stale frame probe: rebrand returned successfully

codex
The D8 probes also accepted a nonfunctional review page, an external script URL, and fabricated timing receipts. I verified that D7 and D8 delegate commands that can write outside scratch directories; those writes were intercepted during the review. I’m checking the final file hashes now.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "git status --short
python3 -B -c 'import ast; from pathlib import Path
for n in range(1,9):
 p=Path(\"08-audit/checks\")/(\"D\"+str(n)+\".py\")
 ast.parse(p.read_bytes()); print(str(p),\"parsed\")'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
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
08-audit/checks/D1.py parsed
08-audit/checks/D2.py parsed
08-audit/checks/D3.py parsed
08-audit/checks/D4.py parsed
08-audit/checks/D5.py parsed
08-audit/checks/D6.py parsed
08-audit/checks/D7.py parsed
08-audit/checks/D8.py parsed

exec
/bin/zsh -lc 'for file in 08-audit/checks/D{1,2,3,4,5,6,7,8}.py; do shasum -a 256 "$file"; done' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
c55cb0c5a136bfa22429d7b7d1e42a6ce61b6f7569fddb87e58bb695532dbe9a  08-audit/checks/D1.py
58e55286538df85c97a50873c42b60ba90bab910c27f9d82da201b8485486347  08-audit/checks/D2.py
bcf21aa1d944f2ddf30811ee0f364b7f30b02063f54694c4a470b0b179cd1f1c  08-audit/checks/D3.py
2c5cfc40c3b4108d11c3f5d8465ed68323e9097d0bb0b48a5f8c0240755570c3  08-audit/checks/D4.py
c9862485a87ddd940dbdc5ee35a90f3c736a6954b1c77eec95728c2c0d15ff53  08-audit/checks/D5.py
33a434d9063ee9f7c6750cff7b583479829f3f3820b2e77a0d5b5122fe539e00  08-audit/checks/D6.py
067f6e689c7e3a49680354a77df472420bf937f32ae82baa957173debbbf3ef3  08-audit/checks/D7.py
750ede96bef231c6d1145542d76c5998192ed6de7f954a6aa0e33945bddd473f  08-audit/checks/D8.py

codex
- BLOCK [08-audit/checks/D1.py:8]: Requires v3 although the D-section rubric requires v1 and v2; an otherwise compliant two-version pack fails. Fix: require the rubric’s versions without imposing v3 on D1.
- BLOCK [08-audit/checks/D1.py:10]: The delegated input check accepts any nonempty manifest input list, including only a script, without verifying original footage or its minimum duration. Fix: require and independently probe and hash the original rehearsal footage.
- BLOCK [08-audit/checks/D1.py:11]: Watermark clearance comes solely from pipeline QC flags; a watermarked render with an updated hash and passing flags can pass. Fix: independently scan the rendered frames for watermarks.
- BLOCK [08-audit/checks/D2.py:44]: `checklib.detect` discards command failures, so an unavailable filter or failed decoder produces an empty list that passes detection. Fix: require successful, complete decoding before interpreting empty detector output.
- BLOCK [08-audit/checks/D2.py:51]: Requires at least five segments, which the rubric does not require; four distinct, compliant segments fail despite similarity below 0.8. Fix: evaluate repetition without imposing a segment-count minimum.
- BLOCK [08-audit/checks/D2.py:52]: Only v1 is independently measured; a black, frozen, or badly cut v2 passes through same-hash QC claims. Fix: run the independent measurements on every required version.
- BLOCK [08-audit/checks/D3.py:9]: Valid WebVTT timestamps such as `00:00.000` raise `ValueError` because hours are mandatory in this parser. Fix: support both valid WebVTT timestamp forms.
- BLOCK [08-audit/checks/D3.py:44]: WER compares captions with the editor’s word list, while timing, geometry, font, and contrast trust QC claims; a corrupt non-video final passed a focused probe without any command running. Fix: independently transcribe the render and measure its displayed captions.
- BLOCK [08-audit/checks/D4.py:47]: The minimum OCR match count is three, so perfectly rendered one- and two-word hooks always fail. Fix: cap the required matches at the hook’s actual word count.
- BLOCK [08-audit/checks/D4.py:67]: Requires the specific ending “What should we build next” and a question mark; other valid questions and stakes endings fail. Fix: verify the actual ending against the rubric’s question-or-stakes rule.
- BLOCK [08-audit/checks/D4.py:83]: The first-frame content judgment trusts a pipeline flag; a blank white first frame satisfies the independent luma check and can pass with a claimed Jev result. Fix: independently judge the extracted first frame.
- BLOCK [08-audit/checks/D5.py:7]: With no version folders, `parts` remains empty and the entire row passes; reproduced directly. Fix: require the expected versions before measuring audio.
- BLOCK [08-audit/checks/D5.py:8]: The loudness helper accepts summaries from failed commands; a partial decode reporting compliant loudness can pass despite a nonzero exit. Fix: require successful decoding before accepting loudness measurements.
- WARN [08-audit/checks/D5.py:12]: Compliant output measurements do not establish the required two-pass loudnorm process; a single-pass render can satisfy every condition. Fix: independently verify a byte-bound two-pass normalization execution.
- BLOCK [08-audit/checks/D6.py:16]: OCR failures return empty text, which is treated as clean; an unreadable masked seed passes the negative control. Fix: propagate extraction and OCR failures as failed verification.
- BLOCK [08-audit/checks/D6.py:26]: Any nonempty collection of passing D6 QC entries suffices, without independently comparing transcripts, checking editor decisions, or tracing lines to day-log events. Fix: recompute these truth checks from the original and rendered evidence.
- BLOCK [08-audit/checks/D6.py:34]: Independent scanning covers only v1 at 1 fps, while other coverage and Jev results are trusted report fields; secrets in omitted frames or later versions can pass. Fix: independently perform the required 2 fps OCR and image checks on every required version.
- BLOCK [08-audit/checks/D6.py:48]: Planted-test success is accepted from `caught` booleans; stale reports still pass after the production negation or masking detector breaks. Fix: rerun the planted cases and clean controls against the current implementation in scratch storage.
- BLOCK [08-audit/checks/D6.py:54]: Any ledger row containing `decision=approve` and `carrier=slack_thread` clears the privacy requirement, including an unrelated or bot-authored approval. Fix: retain waiting status and require authenticated privacy evidence bound to each current video.
- WARN [08-audit/checks/D7.py:58]: The delegated `mb check` creates the real motion `_reports` directory despite receiving a scratch stage; its writes are not confined to temporary storage. Fix: invoke it against a scratch root and redirect tool caches there.
- BLOCK [08-audit/checks/D7.py:104]: Stale saved PNGs are accepted because `mb rebrand-test` only prints their drift as a note; a probe with 100% stale saved frames still returned `CHANGED` successfully. Fix: independently compare all saved frames with fresh renders and reject drift.
- BLOCK [08-audit/checks/D7.py:125]: Six invented block names satisfy the Day 1 usage condition, with no proof that any block appears in the render. Fix: validate installed block identities and bind their actual composition usage to the current render.
- BLOCK [08-audit/checks/D7.py:126]: No PANEL condition is included, so mechanically passing blocks earn D7 without the required stills-panel judgment. Fix: require independently validated panel evidence bound to the current frames.
- BLOCK [08-audit/checks/D8.py:21]: Manifest coverage is not checked; a manifest listing only the final video passes while required documents remain unhashed. Fix: require every mandatory pack artifact to appear in the verified manifest.
- BLOCK [08-audit/checks/D8.py:28]: Review-page verification runs only for the first version; broken or online-only v2 and v3 pages can pass. Fix: verify the review page of every required version.
- BLOCK [08-audit/checks/D8.py:30]: Valid HTML such as `<script src = "https://example.invalid/x.js">` bypasses the external-resource regex and passes the offline condition. Fix: parse resource references properly and verify the page with network access disabled.
- BLOCK [08-audit/checks/D8.py:43]: Empty rule strings, incorrect cut times, and comments containing `replayCut` satisfy the checks without working replay controls or overlays. Fix: exercise the actual controls and validate rule content, cut mappings, and overlay rendering.
- BLOCK [08-audit/checks/D8.py:53]: Revision timing, immutability, approval rejection, and recovery trust supplied receipts; fabricated matching hashes and even negative wall times pass. Fix: independently execute and time these scenarios in a temporary engine fixture.
- WARN [08-audit/checks/D8.py:72]: The invoked `VerifyPack` tests copy and modify packs under the real `day01/.verify-copy-*` directory, outside temporary storage. Fix: run the suite against a complete temporary engine fixture.
- BLOCK [08-audit/checks/D8.py:73]: A recorded `D8-timed-review` state makes this HUMAN row return `passed=True`, contrary to the requested waiting-only contract. Fix: return waiting for the HUMAN portion instead of awarding an automated pass.

TOKEN 08-audit/checks/D1.py@c55cb0c5a136bfa2
TOKEN 08-audit/checks/D2.py@58e55286538df85c
TOKEN 08-audit/checks/D3.py@bcf21aa1d944f2dd
TOKEN 08-audit/checks/D4.py@2c5cfc40c3b4108d
TOKEN 08-audit/checks/D5.py@c9862485a87ddd94
TOKEN 08-audit/checks/D6.py@33a434d9063ee9f7
TOKEN 08-audit/checks/D7.py@067f6e689c7e3a49
TOKEN 08-audit/checks/D8.py@750ede96bef231c6
VERDICT: FINDINGS
hook: Stop
hook: Stop Completed
tokens used
156,820
- BLOCK [08-audit/checks/D1.py:8]: Requires v3 although the D-section rubric requires v1 and v2; an otherwise compliant two-version pack fails. Fix: require the rubric’s versions without imposing v3 on D1.
- BLOCK [08-audit/checks/D1.py:10]: The delegated input check accepts any nonempty manifest input list, including only a script, without verifying original footage or its minimum duration. Fix: require and independently probe and hash the original rehearsal footage.
- BLOCK [08-audit/checks/D1.py:11]: Watermark clearance comes solely from pipeline QC flags; a watermarked render with an updated hash and passing flags can pass. Fix: independently scan the rendered frames for watermarks.
- BLOCK [08-audit/checks/D2.py:44]: `checklib.detect` discards command failures, so an unavailable filter or failed decoder produces an empty list that passes detection. Fix: require successful, complete decoding before interpreting empty detector output.
- BLOCK [08-audit/checks/D2.py:51]: Requires at least five segments, which the rubric does not require; four distinct, compliant segments fail despite similarity below 0.8. Fix: evaluate repetition without imposing a segment-count minimum.
- BLOCK [08-audit/checks/D2.py:52]: Only v1 is independently measured; a black, frozen, or badly cut v2 passes through same-hash QC claims. Fix: run the independent measurements on every required version.
- BLOCK [08-audit/checks/D3.py:9]: Valid WebVTT timestamps such as `00:00.000` raise `ValueError` because hours are mandatory in this parser. Fix: support both valid WebVTT timestamp forms.
- BLOCK [08-audit/checks/D3.py:44]: WER compares captions with the editor’s word list, while timing, geometry, font, and contrast trust QC claims; a corrupt non-video final passed a focused probe without any command running. Fix: independently transcribe the render and measure its displayed captions.
- BLOCK [08-audit/checks/D4.py:47]: The minimum OCR match count is three, so perfectly rendered one- and two-word hooks always fail. Fix: cap the required matches at the hook’s actual word count.
- BLOCK [08-audit/checks/D4.py:67]: Requires the specific ending “What should we build next” and a question mark; other valid questions and stakes endings fail. Fix: verify the actual ending against the rubric’s question-or-stakes rule.
- BLOCK [08-audit/checks/D4.py:83]: The first-frame content judgment trusts a pipeline flag; a blank white first frame satisfies the independent luma check and can pass with a claimed Jev result. Fix: independently judge the extracted first frame.
- BLOCK [08-audit/checks/D5.py:7]: With no version folders, `parts` remains empty and the entire row passes; reproduced directly. Fix: require the expected versions before measuring audio.
- BLOCK [08-audit/checks/D5.py:8]: The loudness helper accepts summaries from failed commands; a partial decode reporting compliant loudness can pass despite a nonzero exit. Fix: require successful decoding before accepting loudness measurements.
- WARN [08-audit/checks/D5.py:12]: Compliant output measurements do not establish the required two-pass loudnorm process; a single-pass render can satisfy every condition. Fix: independently verify a byte-bound two-pass normalization execution.
- BLOCK [08-audit/checks/D6.py:16]: OCR failures return empty text, which is treated as clean; an unreadable masked seed passes the negative control. Fix: propagate extraction and OCR failures as failed verification.
- BLOCK [08-audit/checks/D6.py:26]: Any nonempty collection of passing D6 QC entries suffices, without independently comparing transcripts, checking editor decisions, or tracing lines to day-log events. Fix: recompute these truth checks from the original and rendered evidence.
- BLOCK [08-audit/checks/D6.py:34]: Independent scanning covers only v1 at 1 fps, while other coverage and Jev results are trusted report fields; secrets in omitted frames or later versions can pass. Fix: independently perform the required 2 fps OCR and image checks on every required version.
- BLOCK [08-audit/checks/D6.py:48]: Planted-test success is accepted from `caught` booleans; stale reports still pass after the production negation or masking detector breaks. Fix: rerun the planted cases and clean controls against the current implementation in scratch storage.
- BLOCK [08-audit/checks/D6.py:54]: Any ledger row containing `decision=approve` and `carrier=slack_thread` clears the privacy requirement, including an unrelated or bot-authored approval. Fix: retain waiting status and require authenticated privacy evidence bound to each current video.
- WARN [08-audit/checks/D7.py:58]: The delegated `mb check` creates the real motion `_reports` directory despite receiving a scratch stage; its writes are not confined to temporary storage. Fix: invoke it against a scratch root and redirect tool caches there.
- BLOCK [08-audit/checks/D7.py:104]: Stale saved PNGs are accepted because `mb rebrand-test` only prints their drift as a note; a probe with 100% stale saved frames still returned `CHANGED` successfully. Fix: independently compare all saved frames with fresh renders and reject drift.
- BLOCK [08-audit/checks/D7.py:125]: Six invented block names satisfy the Day 1 usage condition, with no proof that any block appears in the render. Fix: validate installed block identities and bind their actual composition usage to the current render.
- BLOCK [08-audit/checks/D7.py:126]: No PANEL condition is included, so mechanically passing blocks earn D7 without the required stills-panel judgment. Fix: require independently validated panel evidence bound to the current frames.
- BLOCK [08-audit/checks/D8.py:21]: Manifest coverage is not checked; a manifest listing only the final video passes while required documents remain unhashed. Fix: require every mandatory pack artifact to appear in the verified manifest.
- BLOCK [08-audit/checks/D8.py:28]: Review-page verification runs only for the first version; broken or online-only v2 and v3 pages can pass. Fix: verify the review page of every required version.
- BLOCK [08-audit/checks/D8.py:30]: Valid HTML such as `<script src = "https://example.invalid/x.js">` bypasses the external-resource regex and passes the offline condition. Fix: parse resource references properly and verify the page with network access disabled.
- BLOCK [08-audit/checks/D8.py:43]: Empty rule strings, incorrect cut times, and comments containing `replayCut` satisfy the checks without working replay controls or overlays. Fix: exercise the actual controls and validate rule content, cut mappings, and overlay rendering.
- BLOCK [08-audit/checks/D8.py:53]: Revision timing, immutability, approval rejection, and recovery trust supplied receipts; fabricated matching hashes and even negative wall times pass. Fix: independently execute and time these scenarios in a temporary engine fixture.
- WARN [08-audit/checks/D8.py:72]: The invoked `VerifyPack` tests copy and modify packs under the real `day01/.verify-copy-*` directory, outside temporary storage. Fix: run the suite against a complete temporary engine fixture.
- BLOCK [08-audit/checks/D8.py:73]: A recorded `D8-timed-review` state makes this HUMAN row return `passed=True`, contrary to the requested waiting-only contract. Fix: return waiting for the HUMAN portion instead of awarding an automated pass.

TOKEN 08-audit/checks/D1.py@c55cb0c5a136bfa2
TOKEN 08-audit/checks/D2.py@58e55286538df85c
TOKEN 08-audit/checks/D3.py@bcf21aa1d944f2dd
TOKEN 08-audit/checks/D4.py@2c5cfc40c3b4108d
TOKEN 08-audit/checks/D5.py@c9862485a87ddd94
TOKEN 08-audit/checks/D6.py@33a434d9063ee9f7
TOKEN 08-audit/checks/D7.py@067f6e689c7e3a49
TOKEN 08-audit/checks/D8.py@750ede96bef231c6
VERDICT: FINDINGS

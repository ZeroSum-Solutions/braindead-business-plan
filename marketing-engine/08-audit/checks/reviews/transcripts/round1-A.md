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
session id: 01a1f509-4100-76c2-8fdd-b640fa29b5cb
--------
user
You are the independent code reviewer (gate CODE) for the acceptance verifier of the ZS Marketing Engine. Your cwd is the engine root. Read-only: do not edit anything and write nothing outside /tmp.
Files under review:
- 08-audit/checks/A1.py
- 08-audit/checks/A2.py
- 08-audit/checks/A3.py
- 08-audit/checks/A4.py
Context: 01-plan/RUBRIC.md is the rubric (rows A1, A2, A3, A4). A check file `08-audit/checks/<ID>.py` defines run(ctx) and returns ctx.all_of(parts); the framework is 03-pipelines/verify/ (runner.py, ctx.py, checklib.py, codegate.py). Scoring is all or nothing per row. A check must recompute from bytes (re-hash, re-parse, re-run commands, re-measure) and must not trust a pipeline's own report. It must never send, post, or spend. The rows that need a person (HUMAN) must return waiting, never pass.
Review each file for: (1) false pass: a vacuous truth (an empty list passes, a regex that matches too much, a path that exists but is not verified, a swallowed exception, a cached or stale value, an or that hides a failure); (2) false fail or crash on true input; (3) whether it proves what the rubric row asks and whether the planted tests the rubric asks for are real; (4) any command that could write outside a temp dir, spend money, call api.anthropic.com or api.openai.com, or post to a real person. Verify every finding against the code before you report it; do not report style.
Output: a list of findings, one per line, in the form `- BLOCK|WARN|NIT [relative/path:line]: defect, and what input makes the check give the wrong answer. Fix: one sentence.` BLOCK = a wrong pass, or a crash or wrong fail that misleads the score. WARN = a weaker check than the rubric asks. Then, for every file listed, run `shasum -a 256 <file>` and print one line `TOKEN <relative/path>@<first 16 hex of the sha256>`. The last line must be `VERDICT: CLEAN` if you have no BLOCK and no WARN, otherwise `VERDICT: FINDINGS`.
codex
I’ll read the rubric and verifier framework, check each file against its row, then return verified findings and file hashes.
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
/bin/zsh -lc "rg -n 'zs-agent-business|marketing.engine|ZAB-68|acceptance verifier' /Users/zero-suminc./.codex/memories/MEMORY.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 0ms:
exec
/bin/zsh -lc 'cat /Users/zero-suminc./.codex/skills/karpathy-guidelines/SKILL.md; cat /Users/zero-suminc./.codex/skills/fable-mode/SKILL.md; cat /Users/zero-suminc./.codex/skills/typesafe-jev/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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

exec
/bin/zsh -lc 'pwd; git config --get remote.origin.url; git status --short; rg --files -g AGENTS.md -g CLAUDE.md -g BRIEF.md -g RUBRIC.md -g A1.py -g A2.py -g A3.py -g A4.py -g runner.py -g ctx.py -g checklib.py -g codegate.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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
01-plan/RUBRIC.md
03-pipelines/verify/ctx.py
03-pipelines/verify/checklib.py
03-pipelines/qc/runner.py
03-pipelines/verify/codegate.py
03-pipelines/verify/runner.py
08-audit/checks/A3.py
08-audit/checks/A2.py
08-audit/checks/A1.py
08-audit/checks/A4.py
03-pipelines/ops/runner.py
03-pipelines/intel/runner.py
03-pipelines/gate/runner.py

codex
I’m applying the Karpathy review guidelines and checking each suspected defect against a concrete input before reporting it.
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
/bin/zsh -lc 'cat ../BRIEF.md; cat ../plans/v3-launch-plan-jan14.md; cat ../meeting/decisions.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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

exec
/bin/zsh -lc 'for d in /Users/zero-suminc./projects /Users/zero-suminc./projects/zs-agent-business-wt /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine; do for f in AGENTS.md CLAUDE.md; do if [ -f "$d/$f" ]; then printf '"'\\n%s\\n' \""'$d/$f"; cat "$d/$f"; fi; done; done' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'nl -ba 03-pipelines/verify/runner.py; nl -ba 03-pipelines/verify/ctx.py; nl -ba 03-pipelines/verify/checklib.py; nl -ba 03-pipelines/verify/codegate.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:

/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/AGENTS.md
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

/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/CLAUDE.md
@AGENTS.md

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
/bin/zsh -lc 'nl -ba 01-plan/RUBRIC.md; nl -ba 08-audit/checks/A1.py; nl -ba 08-audit/checks/A2.py; nl -ba 08-audit/checks/A3.py; nl -ba 08-audit/checks/A4.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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
     1	"""A1: engine doctor exits 0, versions match the pin file, tone-map answered, golden render diff run."""
     2	import re
     3	
     4	REQUIRED = {"hyperframes": "0.9.70", "ffmpeg": "9.0.2", "ffprobe": "9.0.2", "whisper-cli": "1.9.5_2", "higgsfield": "1.2.2"}
     5	
     6	
     7	def run(ctx):
     8	    lock = ctx.json("02-stack/versions.lock.json", {})
     9	    tools = lock.get("tools", {})
    10	    d = ctx.engine("doctor", "--json", timeout=600)
    11	    try:
    12	        doc = d.json()
    13	    except ValueError:
    14	        return ctx.failed("engine doctor printed no JSON", blocker=f"exit {d.rc}: {d.out[-200:]}")
    15	    ver = doc.get("versions", {})
    16	    parts = [("doctor exit 0", d.ok, f"exit {d.rc}"), ("doctor ok flag", bool(doc.get("ok")), f"failed: {doc.get('failed')}")]
    17	    for t, want in REQUIRED.items():
    18	        pin = tools.get(t, {}).get("version")
    19	        parts.append((f"{t} pin is {want}", pin == want, f"lock says {pin}"))
    20	        got = ver.get(t, {})
    21	        parts.append((f"{t} installed matches pin", got.get("installed") == pin and got.get("ok") is True, f"installed {got.get('installed')}"))
    22	    for t in ("claude", "codex", "agy"):
    23	        got = ver.get(t, {})
    24	        parts.append((f"{t} meets its pin", got.get("ok") is True and tools.get(t, {}).get("version") is not None, f"installed {got.get('installed')} pin {got.get('pin')}"))
    25	    # independent: read the versions ourselves, not from doctor
    26	    ff = ctx.sh(["ffmpeg", "-version"])
    27	    m = re.search(r"ffmpeg version (\d+\.\d+(?:\.\d+)?)", ff.out)
    28	    parts.append(("ffmpeg -version run here", bool(m) and m.group(1) == tools.get("ffmpeg", {}).get("version"), m.group(1) if m else "no version"))
    29	    hf = ctx.sh(["higgsfield", "--version"])
    30	    m = re.search(r"higgsfield (\d+\.\d+\.\d+)", hf.out)
    31	    parts.append(("higgsfield --version run here", bool(m) and m.group(1) == tools.get("higgsfield", {}).get("version"), m.group(1) if m else "no version"))
    32	    wm = tools.get("whisper-cli", {}).get("files", [{}])[0].get("name", "")
    33	    parts.append(("whisper large-v3-turbo model named and hash-checked", "large_v3_turbo" in wm, wm))
    34	    parts.append(("tone-map answered yes or no", doc.get("tone_map_supported") in ("yes", "no"), str(doc.get("tone_map_supported"))))
    35	    g = next((c for c in doc.get("checks", []) if c.get("name") == "hyperframes-golden-diff"), {})
    36	    parts.append(("hyperframes diff against the golden render", g.get("status") == "ok" and (g.get("ssim") or {}).get("frames", 0) > 0, str(g.get("detail"))[:120]))
    37	    ctx.art("02-stack/versions.lock.json")
    38	    return ctx.all_of(parts)
     1	"""A2: JSONL tables with schema validation; rebuild equal; concurrent writers; torn tail; idempotency; rehearsal excluded."""
     2	import json
     3	import re
     4	import subprocess
     5	import sys
     6	
     7	from _lib import schema
     8	from _lib.data import Store
     9	from verify import checklib
    10	
    11	
    12	def run(ctx):
    13	    parts = []
    14	    spec = ctx.text("01-plan/SPEC.md")
    15	    i = spec.find("### 3.5")
    16	    sentence = spec[i:i + 2500]
    17	    m = re.search(r"Tables:(.*?)\. The DDL", sentence, re.S)
    18	    named = re.findall(r"`([a-z_]+)`", m.group(1)) if m else []
    19	    parts.append(("SPEC 3.5 names the table list (24 or more)", len(named) >= 24, f"{len(named)} named"))
    20	    missing = [t for t in named if t not in schema.TABLES]
    21	    parts.append(("every SPEC table has a schema", not missing, f"missing {missing}"))
    22	    nofile = [t for t in named if not ctx.exists(f"data/{t}.jsonl")]
    23	    parts.append(("every table has a JSONL file in data/", not nofile, f"no file for {nofile}"))
    24	    # rebuild equality on the real tree (the runner already rebuilt; this re-runs the comparison)
    25	    v = ctx.engine("db", "verify", cache=False)
    26	    try:
    27	        vd = v.json()
    28	    except ValueError:
    29	        vd = {}
    30	    parts.append(("db verify: SQLite and JSONL counts equal", v.ok and vd.get("counts_equal") is True, "; ".join(vd.get("differences", [])[:2])))
    31	    sc = ctx.engine("db", "scan", cache=False)
    32	    parts.append(("no torn or invalid line in the live tables", sc.ok, sc.out.strip().splitlines()[-1][:120] if sc.out.strip() else ""))
    33	    # planted tests in a throwaway engine root
    34	    tmp = checklib.tempdir("a2-")
    35	    try:
    36	        st = Store(tmp)
    37	        st.ensure_files()
    38	        worker = ctx.root / "03-pipelines" / "_lib" / "tests" / "_worker.py"
    39	        n, per = 4, 25
    40	        procs = [subprocess.Popen([sys.executable, str(worker), str(tmp), "creators", f"w{k}", str(per)], stdout=subprocess.DEVNULL,
    41	                                  stderr=subprocess.DEVNULL, stdin=subprocess.DEVNULL) for k in range(n)]
    42	        rcs = [p.wait(timeout=120) for p in procs]
    43	        rows = st.read("creators")
    44	        parts.append(("4 concurrent writers: every row landed", all(r == 0 for r in rcs) and len(rows) == n * per, f"{len(rows)} of {n * per} rows, exits {rcs}"))
    45	        parts.append(("4 concurrent writers: no torn row", st.scan("creators").ok, str(st.scan("creators"))[:120]))
    46	        procs = [subprocess.Popen([sys.executable, str(worker), str(tmp), "outliers", f"s{k}", "10", "shared"], stdout=subprocess.DEVNULL,
    47	                                  stderr=subprocess.DEVNULL, stdin=subprocess.DEVNULL) for k in range(3)]
    48	        [p.wait(timeout=120) for p in procs]
    49	        # outliers needs different fields; the worker fills creator fields, so only count what landed
    50	        # idempotency on creators: same key from the same writer twice writes once
    51	        row = {"platform": "youtube", "handle": "dup", "url": "https://example.test/dup", "added_by": "t", "status": "proposed",
    52	               "source_url": "https://example.test/dup", "rights_note": "test row"}
    53	        a = st.append("creators", dict(row), idempotency_key="same-key")
    54	        b = st.append("creators", dict(row), idempotency_key="same-key")
    55	        parts.append(("a repeated idempotency key writes once", a.written and not b.written, f"first written {a.written}, second written {b.written}"))
    56	        path = st.table_path("creators")
    57	        with open(path, "ab") as f:
    58	            f.write(b'{"id": "torn-row", "platform": "youtu')            # a torn last record, no newline
    59	        torn = st.scan("creators")
    60	        parts.append(("a planted torn last record is detected", not torn.ok, str(torn)[:120]))
    61	        c = st.append("creators", dict(row, handle="after"), idempotency_key="after-key")
    62	        q = st.quarantined("creators")
    63	        parts.append(("the next append quarantines the torn record and writes cleanly", c.written and bool(q) and st.scan("creators").ok,
    64	                      f"quarantined {len(q)} record(s)"))
    65	        parts.append(("a bad row is refused by the schema", _refused(st), "creators row without source_url"))
    66	        st.append("creators", dict(row, handle="reh"), rehearsal=True, idempotency_key="reh-1")
    67	        live = st.count("creators", rehearsal=False)
    68	        parts.append(("rehearsal rows sit in data/_rehearsal and stay out of live totals",
    69	                      (tmp / "data" / "_rehearsal" / "creators.jsonl").is_file() and live == len(st.read("creators")) and st.count("creators", rehearsal=True) >= 1,
    70	                      f"live {live}, rehearsal {st.count('creators', rehearsal=True)}"))
    71	    finally:
    72	        checklib.rmtree(tmp)
    73	    live_rows = sum(1 for t in named for r in ctx.jsonl(f"data/{t}.jsonl") if r.get("rehearsal"))
    74	    parts.append(("no rehearsal row sits in a live table file", live_rows == 0, f"{live_rows} rehearsal-flagged rows in live files"))
    75	    return ctx.all_of(parts)
    76	
    77	
    78	def _refused(st):
    79	    try:
    80	        st.append("creators", {"platform": "youtube", "handle": "x"})
    81	    except Exception:
    82	        return True
    83	    return False
     1	"""A3: every run folder has a manifest; re-hashing matches; an edited file fails; O/manifest.json and the index agree."""
     2	import shutil
     3	
     4	from _lib.hashing import sha256_file
     5	from verify import checklib, index as idx
     6	
     7	
     8	def run(ctx):
     9	    parts = []
    10	    mans = sorted(ctx.O.rglob("manifest.json"))
    11	    pack_mans = [m for m in mans if m.parent != ctx.O]
    12	    parts.append(("run manifests found", len(pack_mans) >= 8, f"{len(pack_mans)} manifests under O"))
    13	    needed = ("run_id", "pipeline", "inputs", "outputs", "models", "prompt_versions", "tools", "higgsfield", "ai_generated", "rights")
    14	    bad_keys, bad_hash, checked = [], [], 0
    15	    for m in pack_mans:
    16	        d = ctx.json(m, {})
    17	        miss = [k for k in needed if k not in d]
    18	        if miss:
    19	            bad_keys.append(f"{ctx.rel(m)} lacks {miss}")
    20	        base = m.parent
    21	        for side in ("inputs", "outputs"):
    22	            for e in d.get(side, []) or []:
    23	                p = e.get("path", "") if isinstance(e, dict) else ""
    24	                cand = [base / p, ctx.root / p, ctx.O / p]
    25	                f = next((c for c in cand if c.is_file()), None)
    26	                if f is None:
    27	                    if side == "outputs":
    28	                        bad_hash.append(f"{ctx.rel(m)}: {p} missing")
    29	                    continue
    30	                checked += 1
    31	                if sha256_file(f) != e.get("sha256"):
    32	                    bad_hash.append(f"{ctx.rel(m)}: {p} hash differs")
    33	    parts.append(("every manifest has the required fields", not bad_keys, "; ".join(bad_keys[:3])))
    34	    parts.append((f"re-hashing {checked} listed files matches", not bad_hash and checked > 100, "; ".join(bad_hash[:3]) or f"{checked} files re-hashed"))
    35	    for m in pack_mans[:40]:
    36	        r = ctx.engine("manifest", "verify", str(m))
    37	        if not r.ok:
    38	            parts.append((f"engine manifest verify {ctx.rel(m)}", False, r.out.strip().splitlines()[-1][:160] if r.out.strip() else f"exit {r.rc}"))
    39	            break
    40	    else:
    41	        parts.append((f"engine manifest verify on {min(len(pack_mans), 40)} manifests", True, "all exit 0"))
    42	    # planted edit: copy one pack to a temp folder, change one byte of an output, the verify must fail and name the file
    43	    tmp = checklib.tempdir("a3-")
    44	    try:
    45	        src = next((m for m in pack_mans if m.parent.name == "v1"), pack_mans[0])
    46	        dst = tmp / "pack"
    47	        shutil.copytree(src.parent, dst, ignore=shutil.ignore_patterns("*.mp4"))
    48	        d = ctx.json(src, {})
    49	        victim = next((e["path"] for e in d.get("outputs", []) if isinstance(e, dict) and (dst / e["path"]).is_file() and not e["path"].endswith(".mp4")), None)
    50	        if victim is None:
    51	            parts.append(("planted edit", False, "no small output to edit"))
    52	        else:
    53	            ok0 = ctx.engine("manifest", "verify", str(src), cache=False).ok
    54	            m2 = dst / "manifest.json"
    55	            data = (dst / victim).read_bytes()
    56	            (dst / victim).write_bytes(data + b" ")
    57	            v = ctx.sh([str(ctx.root / "bin" / "engine"), "--root", str(ctx.root), "manifest", "verify", str(m2)], cache=False)
    58	            parts.append(("a file edited after the run fails the manifest and is named", ok0 and not v.ok and victim in v.out,
    59	                          f"original exit0={ok0}; edited exit {v.rc}, names file {victim in v.out}"))
    60	    finally:
    61	        checklib.rmtree(tmp)
    62	    # O/manifest.json and review.html: relative path and SHA-256 resolve
    63	    chk = idx.check(ctx.root)
    64	    parts.append(("O/manifest.json and review.html: every link resolves by relative path and SHA-256", chk["ok"],
    65	                  f"{chk['hash_ok']} of {chk['links']} links, bad {chk['bad'][:2]}"))
    66	    ctx.art("07-outputs/acceptance-01/manifest.json", "07-outputs/acceptance-01/review.html")
    67	    return ctx.all_of(parts)
     1	"""A4: the folder map, indexes, .gitignore and the stack and routing documents."""
     2	import json
     3	import re
     4	
     5	from _lib.hashing import sha256_file
     6	
     7	
     8	def run(ctx):
     9	    parts = []
    10	    spec = ctx.text("01-plan/SPEC.md")
    11	    i = spec.find("## 9. Folder map")
    12	    block = spec[i:i + 2500]
    13	    folders = ["02-stack", "03-pipelines", "04-agents", "05-brand", "06-templates", "07-outputs", "08-audit", "data", "assets", "bin"]
    14	    miss = [f for f in folders if not ctx.exists(f)]
    15	    parts.append(("the SPEC 9 folders exist", not miss, f"missing {miss}"))
    16	    sub = ["02-stack/launchd", "02-stack/STACK.md", "02-stack/versions.lock.json", "02-stack/budget.json", "04-agents/routing.json", "04-agents/ROUTING.md",
    17	           "04-agents/judges", "05-brand/brand.json", "05-brand/people.json", "05-brand/safe-zones.json", "05-brand/voice.md", "05-brand/claims.md",
    18	           "05-brand/lexicon.txt", "08-audit/gate-tests", "08-audit/judge-runs", "data/_rehearsal", "assets/INDEX.json", "README.md"]
    19	    miss = [s for s in sub if not ctx.exists(s)]
    20	    parts.append(("the files and folders SPEC 9 lists exist", not miss, f"missing {miss}"))
    21	    idxd = ctx.json("assets/INDEX.json", {})
    22	    items = idxd.get("assets") if isinstance(idxd, dict) else idxd
    23	    items = items if isinstance(items, list) else list((idxd or {}).values()) if isinstance(idxd, dict) else []
    24	    ids_ok = bool(items) and all(isinstance(a, dict) and a.get("id") and a.get("sha256") for a in items)
    25	    parts.append(("assets/INDEX.json indexes every asset by ID and SHA-256", ids_ok, f"{len(items)} entries"))
    26	    av = ctx.engine("assets", "verify")
    27	    try:
    28	        avd = av.json()
    29	    except ValueError:
    30	        avd = {}
    31	    parts.append(("engine assets verify: every indexed file hashes right", av.ok and avd.get("ok") is True and avd.get("verified", 0) > 0,
    32	                  f"verified {avd.get('verified')}, missing {avd.get('missing')}"))
    33	    readme = ctx.text("README.md")
    34	    parts.append(("README.md names the folders and the verify command", all(f in readme for f in ("07-outputs", "08-audit")) and "verify" in readme, f"{len(readme)} chars"))
    35	    gi = ctx.text(".gitignore")
    36	    for pat in ("data/engine.sqlite", "assets/raw/", "assets/renders/", "04-agents/judges/*/anchors-private/"):
    37	        parts.append((f".gitignore excludes {pat}", pat in gi, ""))
    38	    # the ignore rules must actually work, asked of git itself
    39	    for path in ("data/engine.sqlite", "04-agents/judges/script/anchors-private/x.json"):
    40	        r = ctx.sh(["git", "check-ignore", "-q", path], cache=True)
    41	        parts.append((f"git ignores {path}", r.rc == 0, f"git check-ignore exit {r.rc}"))
    42	    stack = ctx.text("02-stack/STACK.md")
    43	    routing = ctx.text("04-agents/ROUTING.md")
    44	    rj = ctx.json("04-agents/routing.json", {})
    45	    tools = sorted(ctx.json("02-stack/versions.lock.json", {}).get("tools", {}))
    46	    missing_tools = [t for t in tools if t.lower() not in stack.lower() and t.replace("-cli", "") not in stack.lower()]
    47	    parts.append(("STACK.md names every pinned tool", not missing_tools, f"not named: {missing_tools}"))
    48	    models = sorted({str(m) for r in (rj.get("roles", rj) if isinstance(rj, dict) else []) for m in ([rj["roles"][r].get("model")] if isinstance(rj.get("roles"), dict) and isinstance(rj["roles"].get(r), dict) else [])})
    49	    parts.append(("ROUTING.md names a fallback for every model", "fallback" in routing.lower(), f"{len(routing)} chars"))
    50	    parts.append(("STACK.md names a fallback for the tools", "fallback" in stack.lower(), ""))
    51	    return ctx.all_of(parts)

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
/bin/zsh -lc 'nl -ba 03-pipelines/verify/ctx.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'nl -ba 03-pipelines/verify/runner.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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

exec
/bin/zsh -lc "rg -n -C 5 '"'^'"\\| A[1-4]|A1|A2|A3|A4|planted|HUMAN' 01-plan/RUBRIC.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
1-# ZS Marketing Engine: the one rubric (ZAB-68)
2-
3-100 points. **Pass mark 98.** Nine hard gates must also be green. No open BLOCK finding.
4:Date: 2026-11-19. Merged from `spec-fable.md` (A1-J4) and `spec-astra.md` (R01-R15). Spec: `SPEC.md`.
5-
6-Paths are relative to `ME=/Users/zero-suminc./projects/zs-agent-business/marketing-engine`.
7-`O` = `07-outputs/acceptance-01`. `A` = `08-audit/acceptance-01`.
8-
9-## How scoring works
10-
11-- Every criterion is all or nothing. A failed check, a stale file or a missing artefact earns 0. There is no partial credit.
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
83-| E1 | 3 | `film-16x9.mp4` (45-75 s), `vertical-9x16.mp4` (15-30 s) and a 1:1 render exist, pass the container and loudness checks of D1 and D5, and carry captions in the safe zone. `scenes.json` holds editable scene sources. Correcting a scene from a reviewer note re-renders with all unaffected scenes frame-identical to v1 (`v2/`). | `O/product/`, `A/checks/E1.json` | CMD |
84:| E2 | 3 | Recreated UI is labelled "simplified" on screen. `fidelity.md` maps each shown behaviour to a real capture, build SHA or version and an action receipt, with at least three product states; Jev finds every pair consistent. `claims.md` lists every claim with a person's tick. The film makes no revenue, ranking or result promise (Jev and Sol claim check). A prototype is not shown as a shipped feature. | `O/product/fidelity.md`, `claims.md`, `A/checks/E2.json` | CMD plus Jev plus HUMAN (claims tick) |
85:| E3 | 1 | Name and price render only when `name_approved` and `price_approved` are true. The planted-name test (HG7) fails QC on the unapproved path. Canvas-made claims carry a project ID, export receipt and tool trace, or the claim is absent. | `A/checks/E3.json` | CMD |
86-| E4 | 1 | At least one generative b-roll clip is used in `O/day01/` or `O/product/`. `generate cost` ran first and its output is in the ledger. Manifest holds job ID, model, credits and prompt. Jev finds no person and no UI in the clip. Weekly credit cap recorded. | `O/product/manifest.json`, `data/spend.jsonl`, `A/checks/E4.json` | CMD plus Jev |
87-
88-## F. Stills (5)
89-
90-| ID | Pts | Observable check | Proof artefact | Judge |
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
--
152-
153-## Mapping to the source specs
154-
155-| Merged row | Fable | Astra |
156-|---|---|---|
157:| A1-A4 | foundation criteria in A | R01 |
158-| B1-B5, HG1-HG2 | HG1, HG2, gate criteria | R02-R04 |
159-| C1-C4 | intel, plan, script criteria | R05, R06 |
160-| D1-D8 | founder video criteria | R07-R09 |
161-| E1-E4 | product film criteria | R10 |
162-| F1-F2 | stills criteria | R10 |

exec
/bin/zsh -lc 'nl -ba 08-audit/checks/A1.py; nl -ba 08-audit/checks/A2.py; nl -ba 08-audit/checks/A3.py; nl -ba 08-audit/checks/A4.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""A1: engine doctor exits 0, versions match the pin file, tone-map answered, golden render diff run."""
     2	import re
     3	
     4	REQUIRED = {"hyperframes": "0.9.70", "ffmpeg": "9.0.2", "ffprobe": "9.0.2", "whisper-cli": "1.9.5_2", "higgsfield": "1.2.2"}
     5	
     6	
     7	def run(ctx):
     8	    lock = ctx.json("02-stack/versions.lock.json", {})
     9	    tools = lock.get("tools", {})
    10	    d = ctx.engine("doctor", "--json", timeout=600)
    11	    try:
    12	        doc = d.json()
    13	    except ValueError:
    14	        return ctx.failed("engine doctor printed no JSON", blocker=f"exit {d.rc}: {d.out[-200:]}")
    15	    ver = doc.get("versions", {})
    16	    parts = [("doctor exit 0", d.ok, f"exit {d.rc}"), ("doctor ok flag", bool(doc.get("ok")), f"failed: {doc.get('failed')}")]
    17	    for t, want in REQUIRED.items():
    18	        pin = tools.get(t, {}).get("version")
    19	        parts.append((f"{t} pin is {want}", pin == want, f"lock says {pin}"))
    20	        got = ver.get(t, {})
    21	        parts.append((f"{t} installed matches pin", got.get("installed") == pin and got.get("ok") is True, f"installed {got.get('installed')}"))
    22	    for t in ("claude", "codex", "agy"):
    23	        got = ver.get(t, {})
    24	        parts.append((f"{t} meets its pin", got.get("ok") is True and tools.get(t, {}).get("version") is not None, f"installed {got.get('installed')} pin {got.get('pin')}"))
    25	    # independent: read the versions ourselves, not from doctor
    26	    ff = ctx.sh(["ffmpeg", "-version"])
    27	    m = re.search(r"ffmpeg version (\d+\.\d+(?:\.\d+)?)", ff.out)
    28	    parts.append(("ffmpeg -version run here", bool(m) and m.group(1) == tools.get("ffmpeg", {}).get("version"), m.group(1) if m else "no version"))
    29	    hf = ctx.sh(["higgsfield", "--version"])
    30	    m = re.search(r"higgsfield (\d+\.\d+\.\d+)", hf.out)
    31	    parts.append(("higgsfield --version run here", bool(m) and m.group(1) == tools.get("higgsfield", {}).get("version"), m.group(1) if m else "no version"))
    32	    wm = tools.get("whisper-cli", {}).get("files", [{}])[0].get("name", "")
    33	    parts.append(("whisper large-v3-turbo model named and hash-checked", "large_v3_turbo" in wm, wm))
    34	    parts.append(("tone-map answered yes or no", doc.get("tone_map_supported") in ("yes", "no"), str(doc.get("tone_map_supported"))))
    35	    g = next((c for c in doc.get("checks", []) if c.get("name") == "hyperframes-golden-diff"), {})
    36	    parts.append(("hyperframes diff against the golden render", g.get("status") == "ok" and (g.get("ssim") or {}).get("frames", 0) > 0, str(g.get("detail"))[:120]))
    37	    ctx.art("02-stack/versions.lock.json")
    38	    return ctx.all_of(parts)
     1	"""A2: JSONL tables with schema validation; rebuild equal; concurrent writers; torn tail; idempotency; rehearsal excluded."""
     2	import json
     3	import re
     4	import subprocess
     5	import sys
     6	
     7	from _lib import schema
     8	from _lib.data import Store
     9	from verify import checklib
    10	
    11	
    12	def run(ctx):
    13	    parts = []
    14	    spec = ctx.text("01-plan/SPEC.md")
    15	    i = spec.find("### 3.5")
    16	    sentence = spec[i:i + 2500]
    17	    m = re.search(r"Tables:(.*?)\. The DDL", sentence, re.S)
    18	    named = re.findall(r"`([a-z_]+)`", m.group(1)) if m else []
    19	    parts.append(("SPEC 3.5 names the table list (24 or more)", len(named) >= 24, f"{len(named)} named"))
    20	    missing = [t for t in named if t not in schema.TABLES]
    21	    parts.append(("every SPEC table has a schema", not missing, f"missing {missing}"))
    22	    nofile = [t for t in named if not ctx.exists(f"data/{t}.jsonl")]
    23	    parts.append(("every table has a JSONL file in data/", not nofile, f"no file for {nofile}"))
    24	    # rebuild equality on the real tree (the runner already rebuilt; this re-runs the comparison)
    25	    v = ctx.engine("db", "verify", cache=False)
    26	    try:
    27	        vd = v.json()
    28	    except ValueError:
    29	        vd = {}
    30	    parts.append(("db verify: SQLite and JSONL counts equal", v.ok and vd.get("counts_equal") is True, "; ".join(vd.get("differences", [])[:2])))
    31	    sc = ctx.engine("db", "scan", cache=False)
    32	    parts.append(("no torn or invalid line in the live tables", sc.ok, sc.out.strip().splitlines()[-1][:120] if sc.out.strip() else ""))
    33	    # planted tests in a throwaway engine root
    34	    tmp = checklib.tempdir("a2-")
    35	    try:
    36	        st = Store(tmp)
    37	        st.ensure_files()
    38	        worker = ctx.root / "03-pipelines" / "_lib" / "tests" / "_worker.py"
    39	        n, per = 4, 25
    40	        procs = [subprocess.Popen([sys.executable, str(worker), str(tmp), "creators", f"w{k}", str(per)], stdout=subprocess.DEVNULL,
    41	                                  stderr=subprocess.DEVNULL, stdin=subprocess.DEVNULL) for k in range(n)]
    42	        rcs = [p.wait(timeout=120) for p in procs]
    43	        rows = st.read("creators")
    44	        parts.append(("4 concurrent writers: every row landed", all(r == 0 for r in rcs) and len(rows) == n * per, f"{len(rows)} of {n * per} rows, exits {rcs}"))
    45	        parts.append(("4 concurrent writers: no torn row", st.scan("creators").ok, str(st.scan("creators"))[:120]))
    46	        procs = [subprocess.Popen([sys.executable, str(worker), str(tmp), "outliers", f"s{k}", "10", "shared"], stdout=subprocess.DEVNULL,
    47	                                  stderr=subprocess.DEVNULL, stdin=subprocess.DEVNULL) for k in range(3)]
    48	        [p.wait(timeout=120) for p in procs]
    49	        # outliers needs different fields; the worker fills creator fields, so only count what landed
    50	        # idempotency on creators: same key from the same writer twice writes once
    51	        row = {"platform": "youtube", "handle": "dup", "url": "https://example.test/dup", "added_by": "t", "status": "proposed",
    52	               "source_url": "https://example.test/dup", "rights_note": "test row"}
    53	        a = st.append("creators", dict(row), idempotency_key="same-key")
    54	        b = st.append("creators", dict(row), idempotency_key="same-key")
    55	        parts.append(("a repeated idempotency key writes once", a.written and not b.written, f"first written {a.written}, second written {b.written}"))
    56	        path = st.table_path("creators")
    57	        with open(path, "ab") as f:
    58	            f.write(b'{"id": "torn-row", "platform": "youtu')            # a torn last record, no newline
    59	        torn = st.scan("creators")
    60	        parts.append(("a planted torn last record is detected", not torn.ok, str(torn)[:120]))
    61	        c = st.append("creators", dict(row, handle="after"), idempotency_key="after-key")
    62	        q = st.quarantined("creators")
    63	        parts.append(("the next append quarantines the torn record and writes cleanly", c.written and bool(q) and st.scan("creators").ok,
    64	                      f"quarantined {len(q)} record(s)"))
    65	        parts.append(("a bad row is refused by the schema", _refused(st), "creators row without source_url"))
    66	        st.append("creators", dict(row, handle="reh"), rehearsal=True, idempotency_key="reh-1")
    67	        live = st.count("creators", rehearsal=False)
    68	        parts.append(("rehearsal rows sit in data/_rehearsal and stay out of live totals",
    69	                      (tmp / "data" / "_rehearsal" / "creators.jsonl").is_file() and live == len(st.read("creators")) and st.count("creators", rehearsal=True) >= 1,
    70	                      f"live {live}, rehearsal {st.count('creators', rehearsal=True)}"))
    71	    finally:
    72	        checklib.rmtree(tmp)
    73	    live_rows = sum(1 for t in named for r in ctx.jsonl(f"data/{t}.jsonl") if r.get("rehearsal"))
    74	    parts.append(("no rehearsal row sits in a live table file", live_rows == 0, f"{live_rows} rehearsal-flagged rows in live files"))
    75	    return ctx.all_of(parts)
    76	
    77	
    78	def _refused(st):
    79	    try:
    80	        st.append("creators", {"platform": "youtube", "handle": "x"})
    81	    except Exception:
    82	        return True
    83	    return False
     1	"""A3: every run folder has a manifest; re-hashing matches; an edited file fails; O/manifest.json and the index agree."""
     2	import shutil
     3	
     4	from _lib.hashing import sha256_file
     5	from verify import checklib, index as idx
     6	
     7	
     8	def run(ctx):
     9	    parts = []
    10	    mans = sorted(ctx.O.rglob("manifest.json"))
    11	    pack_mans = [m for m in mans if m.parent != ctx.O]
    12	    parts.append(("run manifests found", len(pack_mans) >= 8, f"{len(pack_mans)} manifests under O"))
    13	    needed = ("run_id", "pipeline", "inputs", "outputs", "models", "prompt_versions", "tools", "higgsfield", "ai_generated", "rights")
    14	    bad_keys, bad_hash, checked = [], [], 0
    15	    for m in pack_mans:
    16	        d = ctx.json(m, {})
    17	        miss = [k for k in needed if k not in d]
    18	        if miss:
    19	            bad_keys.append(f"{ctx.rel(m)} lacks {miss}")
    20	        base = m.parent
    21	        for side in ("inputs", "outputs"):
    22	            for e in d.get(side, []) or []:
    23	                p = e.get("path", "") if isinstance(e, dict) else ""
    24	                cand = [base / p, ctx.root / p, ctx.O / p]
    25	                f = next((c for c in cand if c.is_file()), None)
    26	                if f is None:
    27	                    if side == "outputs":
    28	                        bad_hash.append(f"{ctx.rel(m)}: {p} missing")
    29	                    continue
    30	                checked += 1
    31	                if sha256_file(f) != e.get("sha256"):
    32	                    bad_hash.append(f"{ctx.rel(m)}: {p} hash differs")
    33	    parts.append(("every manifest has the required fields", not bad_keys, "; ".join(bad_keys[:3])))
    34	    parts.append((f"re-hashing {checked} listed files matches", not bad_hash and checked > 100, "; ".join(bad_hash[:3]) or f"{checked} files re-hashed"))
    35	    for m in pack_mans[:40]:
    36	        r = ctx.engine("manifest", "verify", str(m))
    37	        if not r.ok:
    38	            parts.append((f"engine manifest verify {ctx.rel(m)}", False, r.out.strip().splitlines()[-1][:160] if r.out.strip() else f"exit {r.rc}"))
    39	            break
    40	    else:
    41	        parts.append((f"engine manifest verify on {min(len(pack_mans), 40)} manifests", True, "all exit 0"))
    42	    # planted edit: copy one pack to a temp folder, change one byte of an output, the verify must fail and name the file
    43	    tmp = checklib.tempdir("a3-")
    44	    try:
    45	        src = next((m for m in pack_mans if m.parent.name == "v1"), pack_mans[0])
    46	        dst = tmp / "pack"
    47	        shutil.copytree(src.parent, dst, ignore=shutil.ignore_patterns("*.mp4"))
    48	        d = ctx.json(src, {})
    49	        victim = next((e["path"] for e in d.get("outputs", []) if isinstance(e, dict) and (dst / e["path"]).is_file() and not e["path"].endswith(".mp4")), None)
    50	        if victim is None:
    51	            parts.append(("planted edit", False, "no small output to edit"))
    52	        else:
    53	            ok0 = ctx.engine("manifest", "verify", str(src), cache=False).ok
    54	            m2 = dst / "manifest.json"
    55	            data = (dst / victim).read_bytes()
    56	            (dst / victim).write_bytes(data + b" ")
    57	            v = ctx.sh([str(ctx.root / "bin" / "engine"), "--root", str(ctx.root), "manifest", "verify", str(m2)], cache=False)
    58	            parts.append(("a file edited after the run fails the manifest and is named", ok0 and not v.ok and victim in v.out,
    59	                          f"original exit0={ok0}; edited exit {v.rc}, names file {victim in v.out}"))
    60	    finally:
    61	        checklib.rmtree(tmp)
    62	    # O/manifest.json and review.html: relative path and SHA-256 resolve
    63	    chk = idx.check(ctx.root)
    64	    parts.append(("O/manifest.json and review.html: every link resolves by relative path and SHA-256", chk["ok"],
    65	                  f"{chk['hash_ok']} of {chk['links']} links, bad {chk['bad'][:2]}"))
    66	    ctx.art("07-outputs/acceptance-01/manifest.json", "07-outputs/acceptance-01/review.html")
    67	    return ctx.all_of(parts)
     1	"""A4: the folder map, indexes, .gitignore and the stack and routing documents."""
     2	import json
     3	import re
     4	
     5	from _lib.hashing import sha256_file
     6	
     7	
     8	def run(ctx):
     9	    parts = []
    10	    spec = ctx.text("01-plan/SPEC.md")
    11	    i = spec.find("## 9. Folder map")
    12	    block = spec[i:i + 2500]
    13	    folders = ["02-stack", "03-pipelines", "04-agents", "05-brand", "06-templates", "07-outputs", "08-audit", "data", "assets", "bin"]
    14	    miss = [f for f in folders if not ctx.exists(f)]
    15	    parts.append(("the SPEC 9 folders exist", not miss, f"missing {miss}"))
    16	    sub = ["02-stack/launchd", "02-stack/STACK.md", "02-stack/versions.lock.json", "02-stack/budget.json", "04-agents/routing.json", "04-agents/ROUTING.md",
    17	           "04-agents/judges", "05-brand/brand.json", "05-brand/people.json", "05-brand/safe-zones.json", "05-brand/voice.md", "05-brand/claims.md",
    18	           "05-brand/lexicon.txt", "08-audit/gate-tests", "08-audit/judge-runs", "data/_rehearsal", "assets/INDEX.json", "README.md"]
    19	    miss = [s for s in sub if not ctx.exists(s)]
    20	    parts.append(("the files and folders SPEC 9 lists exist", not miss, f"missing {miss}"))
    21	    idxd = ctx.json("assets/INDEX.json", {})
    22	    items = idxd.get("assets") if isinstance(idxd, dict) else idxd
    23	    items = items if isinstance(items, list) else list((idxd or {}).values()) if isinstance(idxd, dict) else []
    24	    ids_ok = bool(items) and all(isinstance(a, dict) and a.get("id") and a.get("sha256") for a in items)
    25	    parts.append(("assets/INDEX.json indexes every asset by ID and SHA-256", ids_ok, f"{len(items)} entries"))
    26	    av = ctx.engine("assets", "verify")
    27	    try:
    28	        avd = av.json()
    29	    except ValueError:
    30	        avd = {}
    31	    parts.append(("engine assets verify: every indexed file hashes right", av.ok and avd.get("ok") is True and avd.get("verified", 0) > 0,
    32	                  f"verified {avd.get('verified')}, missing {avd.get('missing')}"))
    33	    readme = ctx.text("README.md")
    34	    parts.append(("README.md names the folders and the verify command", all(f in readme for f in ("07-outputs", "08-audit")) and "verify" in readme, f"{len(readme)} chars"))
    35	    gi = ctx.text(".gitignore")
    36	    for pat in ("data/engine.sqlite", "assets/raw/", "assets/renders/", "04-agents/judges/*/anchors-private/"):
    37	        parts.append((f".gitignore excludes {pat}", pat in gi, ""))
    38	    # the ignore rules must actually work, asked of git itself
    39	    for path in ("data/engine.sqlite", "04-agents/judges/script/anchors-private/x.json"):
    40	        r = ctx.sh(["git", "check-ignore", "-q", path], cache=True)
    41	        parts.append((f"git ignores {path}", r.rc == 0, f"git check-ignore exit {r.rc}"))
    42	    stack = ctx.text("02-stack/STACK.md")
    43	    routing = ctx.text("04-agents/ROUTING.md")
    44	    rj = ctx.json("04-agents/routing.json", {})
    45	    tools = sorted(ctx.json("02-stack/versions.lock.json", {}).get("tools", {}))
    46	    missing_tools = [t for t in tools if t.lower() not in stack.lower() and t.replace("-cli", "") not in stack.lower()]
    47	    parts.append(("STACK.md names every pinned tool", not missing_tools, f"not named: {missing_tools}"))
    48	    models = sorted({str(m) for r in (rj.get("roles", rj) if isinstance(rj, dict) else []) for m in ([rj["roles"][r].get("model")] if isinstance(rj.get("roles"), dict) and isinstance(rj["roles"].get(r), dict) else [])})
    49	    parts.append(("ROUTING.md names a fallback for every model", "fallback" in routing.lower(), f"{len(routing)} chars"))
    50	    parts.append(("STACK.md names a fallback for the tools", "fallback" in stack.lower(), ""))
    51	    return ctx.all_of(parts)

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'nl -ba 08-audit/checks/A1.py; nl -ba 08-audit/checks/A2.py; nl -ba 08-audit/checks/A3.py; nl -ba 08-audit/checks/A4.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""A1: engine doctor exits 0, versions match the pin file, tone-map answered, golden render diff run."""
     2	import re
     3	
     4	REQUIRED = {"hyperframes": "0.9.70", "ffmpeg": "9.0.2", "ffprobe": "9.0.2", "whisper-cli": "1.9.5_2", "higgsfield": "1.2.2"}
     5	
     6	
     7	def run(ctx):
     8	    lock = ctx.json("02-stack/versions.lock.json", {})
     9	    tools = lock.get("tools", {})
    10	    d = ctx.engine("doctor", "--json", timeout=600)
    11	    try:
    12	        doc = d.json()
    13	    except ValueError:
    14	        return ctx.failed("engine doctor printed no JSON", blocker=f"exit {d.rc}: {d.out[-200:]}")
    15	    ver = doc.get("versions", {})
    16	    parts = [("doctor exit 0", d.ok, f"exit {d.rc}"), ("doctor ok flag", bool(doc.get("ok")), f"failed: {doc.get('failed')}")]
    17	    for t, want in REQUIRED.items():
    18	        pin = tools.get(t, {}).get("version")
    19	        parts.append((f"{t} pin is {want}", pin == want, f"lock says {pin}"))
    20	        got = ver.get(t, {})
    21	        parts.append((f"{t} installed matches pin", got.get("installed") == pin and got.get("ok") is True, f"installed {got.get('installed')}"))
    22	    for t in ("claude", "codex", "agy"):
    23	        got = ver.get(t, {})
    24	        parts.append((f"{t} meets its pin", got.get("ok") is True and tools.get(t, {}).get("version") is not None, f"installed {got.get('installed')} pin {got.get('pin')}"))
    25	    # independent: read the versions ourselves, not from doctor
    26	    ff = ctx.sh(["ffmpeg", "-version"])
    27	    m = re.search(r"ffmpeg version (\d+\.\d+(?:\.\d+)?)", ff.out)
    28	    parts.append(("ffmpeg -version run here", bool(m) and m.group(1) == tools.get("ffmpeg", {}).get("version"), m.group(1) if m else "no version"))
    29	    hf = ctx.sh(["higgsfield", "--version"])
    30	    m = re.search(r"higgsfield (\d+\.\d+\.\d+)", hf.out)
    31	    parts.append(("higgsfield --version run here", bool(m) and m.group(1) == tools.get("higgsfield", {}).get("version"), m.group(1) if m else "no version"))
    32	    wm = tools.get("whisper-cli", {}).get("files", [{}])[0].get("name", "")
    33	    parts.append(("whisper large-v3-turbo model named and hash-checked", "large_v3_turbo" in wm, wm))
    34	    parts.append(("tone-map answered yes or no", doc.get("tone_map_supported") in ("yes", "no"), str(doc.get("tone_map_supported"))))
    35	    g = next((c for c in doc.get("checks", []) if c.get("name") == "hyperframes-golden-diff"), {})
    36	    parts.append(("hyperframes diff against the golden render", g.get("status") == "ok" and (g.get("ssim") or {}).get("frames", 0) > 0, str(g.get("detail"))[:120]))
    37	    ctx.art("02-stack/versions.lock.json")
    38	    return ctx.all_of(parts)
     1	"""A2: JSONL tables with schema validation; rebuild equal; concurrent writers; torn tail; idempotency; rehearsal excluded."""
     2	import json
     3	import re
     4	import subprocess
     5	import sys
     6	
     7	from _lib import schema
     8	from _lib.data import Store
     9	from verify import checklib
    10	
    11	
    12	def run(ctx):
    13	    parts = []
    14	    spec = ctx.text("01-plan/SPEC.md")
    15	    i = spec.find("### 3.5")
    16	    sentence = spec[i:i + 2500]
    17	    m = re.search(r"Tables:(.*?)\. The DDL", sentence, re.S)
    18	    named = re.findall(r"`([a-z_]+)`", m.group(1)) if m else []
    19	    parts.append(("SPEC 3.5 names the table list (24 or more)", len(named) >= 24, f"{len(named)} named"))
    20	    missing = [t for t in named if t not in schema.TABLES]
    21	    parts.append(("every SPEC table has a schema", not missing, f"missing {missing}"))
    22	    nofile = [t for t in named if not ctx.exists(f"data/{t}.jsonl")]
    23	    parts.append(("every table has a JSONL file in data/", not nofile, f"no file for {nofile}"))
    24	    # rebuild equality on the real tree (the runner already rebuilt; this re-runs the comparison)
    25	    v = ctx.engine("db", "verify", cache=False)
    26	    try:
    27	        vd = v.json()
    28	    except ValueError:
    29	        vd = {}
    30	    parts.append(("db verify: SQLite and JSONL counts equal", v.ok and vd.get("counts_equal") is True, "; ".join(vd.get("differences", [])[:2])))
    31	    sc = ctx.engine("db", "scan", cache=False)
    32	    parts.append(("no torn or invalid line in the live tables", sc.ok, sc.out.strip().splitlines()[-1][:120] if sc.out.strip() else ""))
    33	    # planted tests in a throwaway engine root
    34	    tmp = checklib.tempdir("a2-")
    35	    try:
    36	        st = Store(tmp)
    37	        st.ensure_files()
    38	        worker = ctx.root / "03-pipelines" / "_lib" / "tests" / "_worker.py"
    39	        n, per = 4, 25
    40	        procs = [subprocess.Popen([sys.executable, str(worker), str(tmp), "creators", f"w{k}", str(per)], stdout=subprocess.DEVNULL,
    41	                                  stderr=subprocess.DEVNULL, stdin=subprocess.DEVNULL) for k in range(n)]
    42	        rcs = [p.wait(timeout=120) for p in procs]
    43	        rows = st.read("creators")
    44	        parts.append(("4 concurrent writers: every row landed", all(r == 0 for r in rcs) and len(rows) == n * per, f"{len(rows)} of {n * per} rows, exits {rcs}"))
    45	        parts.append(("4 concurrent writers: no torn row", st.scan("creators").ok, str(st.scan("creators"))[:120]))
    46	        procs = [subprocess.Popen([sys.executable, str(worker), str(tmp), "outliers", f"s{k}", "10", "shared"], stdout=subprocess.DEVNULL,
    47	                                  stderr=subprocess.DEVNULL, stdin=subprocess.DEVNULL) for k in range(3)]
    48	        [p.wait(timeout=120) for p in procs]
    49	        # outliers needs different fields; the worker fills creator fields, so only count what landed
    50	        # idempotency on creators: same key from the same writer twice writes once
    51	        row = {"platform": "youtube", "handle": "dup", "url": "https://example.test/dup", "added_by": "t", "status": "proposed",
    52	               "source_url": "https://example.test/dup", "rights_note": "test row"}
    53	        a = st.append("creators", dict(row), idempotency_key="same-key")
    54	        b = st.append("creators", dict(row), idempotency_key="same-key")
    55	        parts.append(("a repeated idempotency key writes once", a.written and not b.written, f"first written {a.written}, second written {b.written}"))
    56	        path = st.table_path("creators")
    57	        with open(path, "ab") as f:
    58	            f.write(b'{"id": "torn-row", "platform": "youtu')            # a torn last record, no newline
    59	        torn = st.scan("creators")
    60	        parts.append(("a planted torn last record is detected", not torn.ok, str(torn)[:120]))
    61	        c = st.append("creators", dict(row, handle="after"), idempotency_key="after-key")
    62	        q = st.quarantined("creators")
    63	        parts.append(("the next append quarantines the torn record and writes cleanly", c.written and bool(q) and st.scan("creators").ok,
    64	                      f"quarantined {len(q)} record(s)"))
    65	        parts.append(("a bad row is refused by the schema", _refused(st), "creators row without source_url"))
    66	        st.append("creators", dict(row, handle="reh"), rehearsal=True, idempotency_key="reh-1")
    67	        live = st.count("creators", rehearsal=False)
    68	        parts.append(("rehearsal rows sit in data/_rehearsal and stay out of live totals",
    69	                      (tmp / "data" / "_rehearsal" / "creators.jsonl").is_file() and live == len(st.read("creators")) and st.count("creators", rehearsal=True) >= 1,
    70	                      f"live {live}, rehearsal {st.count('creators', rehearsal=True)}"))
    71	    finally:
    72	        checklib.rmtree(tmp)
    73	    live_rows = sum(1 for t in named for r in ctx.jsonl(f"data/{t}.jsonl") if r.get("rehearsal"))
    74	    parts.append(("no rehearsal row sits in a live table file", live_rows == 0, f"{live_rows} rehearsal-flagged rows in live files"))
    75	    return ctx.all_of(parts)
    76	
    77	
    78	def _refused(st):
    79	    try:
    80	        st.append("creators", {"platform": "youtube", "handle": "x"})
    81	    except Exception:
    82	        return True
    83	    return False
     1	"""A3: every run folder has a manifest; re-hashing matches; an edited file fails; O/manifest.json and the index agree."""
     2	import shutil
     3	
     4	from _lib.hashing import sha256_file
     5	from verify import checklib, index as idx
     6	
     7	
     8	def run(ctx):
     9	    parts = []
    10	    mans = sorted(ctx.O.rglob("manifest.json"))
    11	    pack_mans = [m for m in mans if m.parent != ctx.O]
    12	    parts.append(("run manifests found", len(pack_mans) >= 8, f"{len(pack_mans)} manifests under O"))
    13	    needed = ("run_id", "pipeline", "inputs", "outputs", "models", "prompt_versions", "tools", "higgsfield", "ai_generated", "rights")
    14	    bad_keys, bad_hash, checked = [], [], 0
    15	    for m in pack_mans:
    16	        d = ctx.json(m, {})
    17	        miss = [k for k in needed if k not in d]
    18	        if miss:
    19	            bad_keys.append(f"{ctx.rel(m)} lacks {miss}")
    20	        base = m.parent
    21	        for side in ("inputs", "outputs"):
    22	            for e in d.get(side, []) or []:
    23	                p = e.get("path", "") if isinstance(e, dict) else ""
    24	                cand = [base / p, ctx.root / p, ctx.O / p]
    25	                f = next((c for c in cand if c.is_file()), None)
    26	                if f is None:
    27	                    if side == "outputs":
    28	                        bad_hash.append(f"{ctx.rel(m)}: {p} missing")
    29	                    continue
    30	                checked += 1
    31	                if sha256_file(f) != e.get("sha256"):
    32	                    bad_hash.append(f"{ctx.rel(m)}: {p} hash differs")
    33	    parts.append(("every manifest has the required fields", not bad_keys, "; ".join(bad_keys[:3])))
    34	    parts.append((f"re-hashing {checked} listed files matches", not bad_hash and checked > 100, "; ".join(bad_hash[:3]) or f"{checked} files re-hashed"))
    35	    for m in pack_mans[:40]:
    36	        r = ctx.engine("manifest", "verify", str(m))
    37	        if not r.ok:
    38	            parts.append((f"engine manifest verify {ctx.rel(m)}", False, r.out.strip().splitlines()[-1][:160] if r.out.strip() else f"exit {r.rc}"))
    39	            break
    40	    else:
    41	        parts.append((f"engine manifest verify on {min(len(pack_mans), 40)} manifests", True, "all exit 0"))
    42	    # planted edit: copy one pack to a temp folder, change one byte of an output, the verify must fail and name the file
    43	    tmp = checklib.tempdir("a3-")
    44	    try:
    45	        src = next((m for m in pack_mans if m.parent.name == "v1"), pack_mans[0])
    46	        dst = tmp / "pack"
    47	        shutil.copytree(src.parent, dst, ignore=shutil.ignore_patterns("*.mp4"))
    48	        d = ctx.json(src, {})
    49	        victim = next((e["path"] for e in d.get("outputs", []) if isinstance(e, dict) and (dst / e["path"]).is_file() and not e["path"].endswith(".mp4")), None)
    50	        if victim is None:
    51	            parts.append(("planted edit", False, "no small output to edit"))
    52	        else:
    53	            ok0 = ctx.engine("manifest", "verify", str(src), cache=False).ok
    54	            m2 = dst / "manifest.json"
    55	            data = (dst / victim).read_bytes()
    56	            (dst / victim).write_bytes(data + b" ")
    57	            v = ctx.sh([str(ctx.root / "bin" / "engine"), "--root", str(ctx.root), "manifest", "verify", str(m2)], cache=False)
    58	            parts.append(("a file edited after the run fails the manifest and is named", ok0 and not v.ok and victim in v.out,
    59	                          f"original exit0={ok0}; edited exit {v.rc}, names file {victim in v.out}"))
    60	    finally:
    61	        checklib.rmtree(tmp)
    62	    # O/manifest.json and review.html: relative path and SHA-256 resolve
    63	    chk = idx.check(ctx.root)
    64	    parts.append(("O/manifest.json and review.html: every link resolves by relative path and SHA-256", chk["ok"],
    65	                  f"{chk['hash_ok']} of {chk['links']} links, bad {chk['bad'][:2]}"))
    66	    ctx.art("07-outputs/acceptance-01/manifest.json", "07-outputs/acceptance-01/review.html")
    67	    return ctx.all_of(parts)
     1	"""A4: the folder map, indexes, .gitignore and the stack and routing documents."""
     2	import json
     3	import re
     4	
     5	from _lib.hashing import sha256_file
     6	
     7	
     8	def run(ctx):
     9	    parts = []
    10	    spec = ctx.text("01-plan/SPEC.md")
    11	    i = spec.find("## 9. Folder map")
    12	    block = spec[i:i + 2500]
    13	    folders = ["02-stack", "03-pipelines", "04-agents", "05-brand", "06-templates", "07-outputs", "08-audit", "data", "assets", "bin"]
    14	    miss = [f for f in folders if not ctx.exists(f)]
    15	    parts.append(("the SPEC 9 folders exist", not miss, f"missing {miss}"))
    16	    sub = ["02-stack/launchd", "02-stack/STACK.md", "02-stack/versions.lock.json", "02-stack/budget.json", "04-agents/routing.json", "04-agents/ROUTING.md",
    17	           "04-agents/judges", "05-brand/brand.json", "05-brand/people.json", "05-brand/safe-zones.json", "05-brand/voice.md", "05-brand/claims.md",
    18	           "05-brand/lexicon.txt", "08-audit/gate-tests", "08-audit/judge-runs", "data/_rehearsal", "assets/INDEX.json", "README.md"]
    19	    miss = [s for s in sub if not ctx.exists(s)]
    20	    parts.append(("the files and folders SPEC 9 lists exist", not miss, f"missing {miss}"))
    21	    idxd = ctx.json("assets/INDEX.json", {})
    22	    items = idxd.get("assets") if isinstance(idxd, dict) else idxd
    23	    items = items if isinstance(items, list) else list((idxd or {}).values()) if isinstance(idxd, dict) else []
    24	    ids_ok = bool(items) and all(isinstance(a, dict) and a.get("id") and a.get("sha256") for a in items)
    25	    parts.append(("assets/INDEX.json indexes every asset by ID and SHA-256", ids_ok, f"{len(items)} entries"))
    26	    av = ctx.engine("assets", "verify")
    27	    try:
    28	        avd = av.json()
    29	    except ValueError:
    30	        avd = {}
    31	    parts.append(("engine assets verify: every indexed file hashes right", av.ok and avd.get("ok") is True and avd.get("verified", 0) > 0,
    32	                  f"verified {avd.get('verified')}, missing {avd.get('missing')}"))
    33	    readme = ctx.text("README.md")
    34	    parts.append(("README.md names the folders and the verify command", all(f in readme for f in ("07-outputs", "08-audit")) and "verify" in readme, f"{len(readme)} chars"))
    35	    gi = ctx.text(".gitignore")
    36	    for pat in ("data/engine.sqlite", "assets/raw/", "assets/renders/", "04-agents/judges/*/anchors-private/"):
    37	        parts.append((f".gitignore excludes {pat}", pat in gi, ""))
    38	    # the ignore rules must actually work, asked of git itself
    39	    for path in ("data/engine.sqlite", "04-agents/judges/script/anchors-private/x.json"):
    40	        r = ctx.sh(["git", "check-ignore", "-q", path], cache=True)
    41	        parts.append((f"git ignores {path}", r.rc == 0, f"git check-ignore exit {r.rc}"))
    42	    stack = ctx.text("02-stack/STACK.md")
    43	    routing = ctx.text("04-agents/ROUTING.md")
    44	    rj = ctx.json("04-agents/routing.json", {})
    45	    tools = sorted(ctx.json("02-stack/versions.lock.json", {}).get("tools", {}))
    46	    missing_tools = [t for t in tools if t.lower() not in stack.lower() and t.replace("-cli", "") not in stack.lower()]
    47	    parts.append(("STACK.md names every pinned tool", not missing_tools, f"not named: {missing_tools}"))
    48	    models = sorted({str(m) for r in (rj.get("roles", rj) if isinstance(rj, dict) else []) for m in ([rj["roles"][r].get("model")] if isinstance(rj.get("roles"), dict) and isinstance(rj["roles"].get(r), dict) else [])})
    49	    parts.append(("ROUTING.md names a fallback for every model", "fallback" in routing.lower(), f"{len(routing)} chars"))
    50	    parts.append(("STACK.md names a fallback for the tools", "fallback" in stack.lower(), ""))
    51	    return ctx.all_of(parts)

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

exec
/bin/zsh -lc "nl -ba 03-pipelines/verify/checklib.py | sed -n '1,70p'; rg -n '3.5|Folder map|"'^## 9|Tables:|manifest|doctor'"' 01-plan/SPEC.md; rg --files 03-pipelines | rg '(doctor|manifest|assets|schema|data|db|_worker|index|cli|foundation)'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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
17:1. **Files are the interface.** Each step reads files and writes files. Each run writes one folder with a `manifest.json`. Any step reruns alone.
35:| 3 | Generative video is b-roll only, never product UI (it garbled laptop text in job `10da2f31-23c1-4de7-8667-0359e395939b`). Recreated UI is built in code and labelled "simplified". |
43:| 11 | Raw footage stays out of git. Git holds manifests, cut sheets, QC, judge files, covers and a 480p proxy of 4 MB or less. |
156:| Secrets | ZS Vault. `zsvault run --env NAME=<id> -- <cmd>`. No secret in argv, logs, manifests or commits. |
158:| Generated media | Higgsfield CLI 1.2.2 on subscription credits first. Kie.ai then FAL only as fallbacks from the OK list. `generate cost` before every job. Job ID, model and credits go in the manifest, the ledger and the ticket. A missing job ID after submission pauses the job for reconciliation before any retry. |
190:Each role has a prompt file `04-agents/roles/<role>.md` with a version line, logged in every manifest.
223:2. Normalise: constant 30 fps, 1080x1920, SDR. HDR is tone-mapped only if `zscale` or `libplacebo` exists; `engine doctor` says which, else the shot list says HDR off.
242:Review pack in `07-outputs/.../vN/`: `manifest.json`, `cut-sheet.md`, `edl.json`, `qc.json`, `judge.json`, `redactions.json`, `rights.json`, `cover.png`, `proxy-480.mp4`, `captions.vtt`, `caption-ig.txt`, `caption-tiktok.txt`, `post-checklist.md` (adds "turn on the AI label" when `ai_generated` is true), `review.html`. The review page runs offline: original and proposed cut side by side at any timecode (a reviewer can replay 2 s either side of each cut), IG and TikTok overlay crops, all nine rules and open checks, and a "restore the word at 00:12" request box.
258:### 3.5 Data model
260:JSONL in `data/` (append-only, in git) is the source of truth. `data/engine.sqlite` (git-ignored) is rebuilt by `engine db rebuild`. Every row has `id`, `created_at`, `source_url`, `rights_note`. Tables: `creators`, `outliers`, `hooks`, `signals`, `trends`, `keywords`, `events`, `ideas`, `scripts`, `specs` (the generation spec: template, blocks, caption style, length, first-frame type, prompt versions, models, Higgsfield job IDs and credits), `assets`, `renders`, `judgements`, `approvals`, `posts`, `metrics`, `experiments`, `reviews`, `aeo_checks`, `emails`, `claims`, `spend`, `runs`, `audit` (hash chain). The DDL base is `00-research/intel.md` section 4. Corrections append a superseding row. One writer serialises appends with a lock, fsync and an idempotency key; a torn last record is quarantined. Rehearsal rows live in `data/_rehearsal/`. Client records, brand kits and addresses stay in zs-business; this repo holds references.
262:`manifest.json` per run: `run_id`, `pipeline`, `inputs[{path, sha256}]`, `models`, `prompt_versions`, `tools` (versions), `higgsfield[{job_id, model, credits, prompt}]`, `ai_generated`, `outputs[{path, sha256}]`, `rights{inputs, source, licence, scope}`, `qc`, `judge`, `approval_ref`.
346:| 1 | Review index | `O/review.html`, `O/manifest.json` | Offline page linking everything; every byte resolves by relative path or indexed asset ID and SHA-256 |
357:| 12 | B-roll in use | Inside #2 or #5 with job ID, cost, prompt in the manifest | Seedance 2.0, no person, no UI |
365:**Blind pack.** The judge sees the asset and the brief it had to meet. It does not see the model, prompts, manifest, QC or iteration history. `engine judge` strips them, lints the pack for vendor and model names, randomises A/B per judge and seals the key until all verdicts lock. For video the pack holds frames at 0, 0.5, 1, 2 s then every 2 s plus every cut and caption boundary, the first three seconds, the final spoken sentence, the timed caption track, the transcript, and loudness numbers. The exact inputs and modalities each judge consumed are recorded. A producer who made neither cut registers each pair.
404:- **P0, by Sunday 2026-11-22 18:00 (Gate A, Day 1 can run):** doctor, data, ingest and normalise, transcribe, takes, EDL, `daily-v1` with six blocks (`hook-title`, `day-label`, `word-caption`, `lower-third`, `name-reveal`, `end-question`), QC core, review card, human approval read, hand-off, sensitive scan, scripts for Days 1-8, calendar seed, rules lint, gate negative tests, judge-lite, rehearsal, safe-zone check on a real phone.
459:| 5 | iPhone HDR or variable frame rate breaks sync | Normalise first. `doctor` reports tone-map support. Shot list says HDR off. |
472:| 18 | HyperFrames changes under us | Version pinned. `hyperframes diff` against a golden render in `doctor`. |
480:## 9. Folder map
03-pipelines/aeo/cli.py
03-pipelines/qc/cli.py
03-pipelines/email/cli.py
03-pipelines/send/cli.py
03-pipelines/ops/cli.py
03-pipelines/judge/cli.py
03-pipelines/measure/cli.py
03-pipelines/gate/cli.py
03-pipelines/script/cli.py
03-pipelines/cut/draw_worker.py
03-pipelines/cut/ctc_worker.py
03-pipelines/cut/cli.py
03-pipelines/cut/plant_worker.py
03-pipelines/product/cli.py
03-pipelines/links/cli.py
03-pipelines/verify/cli.py
03-pipelines/verify/index.py
03-pipelines/_lib/manifest.py
03-pipelines/_lib/db.py
03-pipelines/_lib/schema.py
03-pipelines/_lib/data.py
03-pipelines/_lib/assets.py
03-pipelines/stills/cli.py
03-pipelines/intel/cli.py
03-pipelines/audit/cli.py
03-pipelines/plan/cli.py
03-pipelines/calendar/cli.py
03-pipelines/_lib/builtin_cli.py
03-pipelines/handoff/cli.py
03-pipelines/learn/cli.py
03-pipelines/intel/transcript_worker.py
03-pipelines/doctor/PIPELINE.md
03-pipelines/doctor/checks.py
03-pipelines/digest/cli.py
03-pipelines/_lib/tests/test_db.py
03-pipelines/doctor/cli.py
03-pipelines/_lib/tests/test_manifest.py
03-pipelines/_lib/tests/test_data.py
03-pipelines/_lib/tests/_worker.py
03-pipelines/doctor/golden/meta.json
03-pipelines/doctor/golden/golden.mp4
03-pipelines/doctor/golden/index.html
03-pipelines/doctor/golden/hyperframes.json

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 03-pipelines/_lib/manifest.py; nl -ba 03-pipelines/_lib/assets.py; sed -n '480,560p' 01-plan/SPEC.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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
     1	"""Asset index (A4): every asset by id and SHA-256, with source, licence and Higgsfield job ids.
     2	
     3	Two views of the same records
     4	  data/assets.jsonl    the durable table (tracked in git; the table of SPEC 3.5).
     5	  assets/INDEX.json    the browsable index. `assets/` is a link to shared storage that git ignores, so
     6	                       this file is derived: `rebuild_index()` regenerates it from the table and
     7	                       merges rather than replaces, so another checkout's entries survive.
     8	
     9	An asset id is content-addressed: the same bytes registered twice give one record. A record whose
    10	licence or source is empty is refused (every shipped asset has a rights line).
    11	"""
    12	from __future__ import annotations
    13	
    14	import json
    15	import os
    16	from pathlib import Path
    17	
    18	from . import SCHEMA_VERSION, paths
    19	from .atomic import atomic_write_json
    20	from .data import Store, default_store, utc_now
    21	from .hashing import sha256_file
    22	
    23	
    24	def index_path(root: Path | None = None) -> Path:
    25	    return (root or paths.engine_root()) / "assets" / "INDEX.json"
    26	
    27	
    28	def _rel(root: Path, p: Path) -> str:
    29	    return Path(os.path.relpath(p.resolve(), root.resolve())).as_posix()
    30	
    31	
    32	def _entry(row: dict) -> dict:
    33	    return {
    34	        "id": row["id"], "path": row["path"], "sha256": row["sha256"], "bytes": row.get("bytes"),
    35	        "kind": row.get("kind"), "source": row["source_url"], "licence": row["licence"],
    36	        "scope": row.get("scope"), "rights_note": row["rights_note"], "job_ids": row.get("job_ids") or [],
    37	        "ai_generated": bool(row.get("ai_generated")), "run_id": row.get("run_id"),
    38	        "registered_at": row["created_at"],
    39	    }
    40	
    41	
    42	def register(path: str | Path, *, source: str, licence: str, rights_note: str, scope: str | None = None,
    43	              kind: str | None = None, job_ids: list[str] | None = None, ai_generated: bool = False,
    44	              run_id: str | None = None, rehearsal: bool = False, store: Store | None = None) -> dict:
    45	    """Index one file. Returns the asset record (the first one when the bytes are already known)."""
    46	    store = store or default_store()
    47	    p = Path(path)
    48	    if not p.is_absolute():
    49	        p = store.root / p
    50	    if not p.is_file():
    51	        raise FileNotFoundError(p)
    52	    for name, val in (("source", source), ("licence", licence), ("rights_note", rights_note)):
    53	        if not val or not val.strip():
    54	            raise ValueError(f"asset {name} must not be empty: every asset has a rights line")
    55	    digest = sha256_file(p)
    56	    row = {"path": _rel(store.root, p), "sha256": digest, "bytes": p.stat().st_size, "kind": kind,
    57	           "licence": licence, "scope": scope, "job_ids": job_ids, "ai_generated": ai_generated,
    58	           "run_id": run_id, "source_url": source, "rights_note": rights_note}
    59	    row = {k: v for k, v in row.items() if v is not None}
    60	    res = store.append("assets", row, rehearsal=rehearsal, idempotency_key=f"sha256:{digest}")
    61	    if not rehearsal:
    62	        _merge_into_index(store, [_entry(res.row)])
    63	    return res.row
    64	
    65	
    66	def _read_index_file(root: Path) -> dict:
    67	    ip = index_path(root)
    68	    if ip.is_file():
    69	        try:
    70	            doc = json.loads(ip.read_text(encoding="utf-8"))
    71	            if isinstance(doc, dict) and isinstance(doc.get("assets"), list):
    72	                return doc
    73	        except json.JSONDecodeError:
    74	            pass
    75	    return {"schema_version": SCHEMA_VERSION, "assets": []}
    76	
    77	
    78	def _merge_into_index(store: Store, entries: list[dict]) -> Path:
    79	    ip = index_path(store.root)
    80	    ip.parent.mkdir(parents=True, exist_ok=True)
    81	    with store.writer_lock():
    82	        doc = _read_index_file(store.root)
    83	        by_id = {a["id"]: a for a in doc["assets"]}
    84	        for e in entries:
    85	            by_id[e["id"]] = e
    86	        doc["assets"] = sorted(by_id.values(), key=lambda a: a["id"])
    87	        doc["schema_version"] = SCHEMA_VERSION
    88	        doc["updated_at"] = utc_now()
    89	        doc["count"] = len(doc["assets"])
    90	        atomic_write_json(ip, doc)
    91	    return ip
    92	
    93	
    94	def rebuild_index(store: Store | None = None) -> dict:
    95	    """Regenerate assets/INDEX.json from data/assets.jsonl (live rows), merging with what is there."""
    96	    store = store or default_store()
    97	    entries = [_entry(r) for r in store.current("assets")]
    98	    ip = _merge_into_index(store, entries)
    99	    doc = json.loads(ip.read_text(encoding="utf-8"))
   100	    return {"path": str(ip), "count": doc["count"], "from_table": len(entries)}
   101	
   102	
   103	def load_index(root: Path | None = None) -> dict:
   104	    """The index with `resolved_path` added in memory (never written)."""
   105	    root = root or paths.engine_root()
   106	    doc = _read_index_file(root)
   107	    out = {**doc, "assets": []}
   108	    for a in doc["assets"]:
   109	        out["assets"].append({**a, "resolved_path": str((root / a["path"]).resolve())})
   110	    return out
   111	
   112	
   113	def verify_index(root: Path | None = None) -> dict:
   114	    """Re-hash every indexed file that is present. Missing files are listed (shared storage may live on
   115	    another machine); a present file with a different hash is a failure."""
   116	    root = root or paths.engine_root()
   117	    doc = load_index(root)
   118	    ok = missing = bad = 0
   119	    problems: list[dict] = []
   120	    for a in doc["assets"]:
   121	        p = Path(a["resolved_path"])
   122	        if not p.is_file():
   123	            missing += 1
   124	            problems.append({"id": a["id"], "path": a["path"], "problem": "file missing here"})
   125	        elif sha256_file(p) != a["sha256"]:
   126	            bad += 1
   127	            problems.append({"id": a["id"], "path": a["path"], "problem": "sha256 differs"})
   128	        else:
   129	            ok += 1
   130	    return {"ok": bad == 0, "indexed": len(doc["assets"]), "verified": ok, "missing": missing,
   131	            "mismatched": bad, "problems": problems}
   132	
   133	
   134	def find(asset_id: str | None = None, sha256: str | None = None, root: Path | None = None) -> dict | None:
   135	    for a in load_index(root)["assets"]:
   136	        if (asset_id and a["id"] == asset_id) or (sha256 and a["sha256"] == sha256):
   137	            return a
   138	    return None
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
/bin/zsh -lc 'nl -ba 03-pipelines/doctor/checks.py; nl -ba 03-pipelines/doctor/cli.py; cat 02-stack/versions.lock.json' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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

codex
Several checks appear to accept incomplete evidence, including missing manifests and unindexed assets. I’m testing those cases in isolated fixtures under `/tmp` and tracing command side effects.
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
/bin/zsh -lc "nl -ba 03-pipelines/_lib/data.py; nl -ba 03-pipelines/_lib/schema.py | sed -n '1,190p'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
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
     1	"""The 24 data tables of SPEC 3.5 and row validation.
     2	
     3	Every row carries `id`, `created_at`, `source_url` and `rights_note`. Unknown fields are refused:
     4	put free-form detail in the `data` object that every table has. Corrections append a new row whose
     5	`supersedes` names the old row id. `rehearsal` rows live in data/_rehearsal/ and never count as live.
     6	
     7	Types: str, int, float, bool, ts (ISO 8601 string), json (object or array), strs (array of strings).
     8	A field marked `req` must be present and not null. Other fields may be null (null means "unavailable",
     9	never zero).
    10	"""
    11	from __future__ import annotations
    12	
    13	import re
    14	from dataclasses import dataclass, field
    15	from datetime import datetime
    16	from typing import Any, Callable
    17	
    18	
    19	@dataclass(frozen=True)
    20	class Field:
    21	    name: str
    22	    type: str
    23	    req: bool = False
    24	    enum: tuple[str, ...] | None = None
    25	    nonempty: bool = False
    26	
    27	
    28	def _f(name: str, type_: str, *, req: bool = False, enum: str | None = None, nonempty: bool = False) -> Field:
    29	    return Field(name, type_, req, tuple(enum.split("|")) if enum else None, nonempty or req and type_ == "str")
    30	
    31	
    32	# Common fields every row has.
    33	COMMON: tuple[Field, ...] = (
    34	    _f("id", "str", req=True),
    35	    _f("created_at", "ts", req=True),
    36	    _f("source_url", "str", req=True),
    37	    _f("rights_note", "str", req=True),
    38	    _f("idempotency_key", "str"),
    39	    _f("supersedes", "str"),
    40	    _f("rehearsal", "bool"),
    41	    _f("data", "json"),
    42	)
    43	COMMON_NAMES = {f.name for f in COMMON}
    44	
    45	
    46	@dataclass(frozen=True)
    47	class Table:
    48	    name: str
    49	    prefix: str
    50	    fields: tuple[Field, ...]
    51	    internal: bool = False          # source_url / rights_note default to an internal marker
    52	    check: Callable[[dict], list[str]] | None = None
    53	    doc: str = ""
    54	    by_name: dict = field(default_factory=dict, compare=False, repr=False)
    55	
    56	    def all_fields(self) -> tuple[Field, ...]:
    57	        return COMMON + self.fields
    58	
    59	    def field_map(self) -> dict[str, Field]:
    60	        return {f.name: f for f in self.all_fields()}
    61	
    62	
    63	def S(name, **kw): return _f(name, "str", **kw)
    64	def I(name, **kw): return _f(name, "int", **kw)
    65	def F(name, **kw): return _f(name, "float", **kw)
    66	def B(name, **kw): return _f(name, "bool", **kw)
    67	def T(name, **kw): return _f(name, "ts", **kw)
    68	def J(name, **kw): return _f(name, "json", **kw)
    69	def L(name, **kw): return _f(name, "strs", **kw)
    70	
    71	
    72	def _posts_check(row: dict) -> list[str]:
    73	    errs = []
    74	    for k in ("approved_by", "approval_ref"):
    75	        v = row.get(k)
    76	        if not isinstance(v, str) or not v.strip():
    77	            errs.append(f"posts.{k} is required: a post row cannot exist without a person's approval")
    78	    return errs
    79	
    80	
    81	HEX64 = re.compile(r"^[0-9a-f]{64}$")
    82	
    83	
    84	def _approvals_check(row: dict) -> list[str]:
    85	    errs = []
    86	    if not HEX64.match(str(row.get("digest", ""))):
    87	        errs.append("approvals.digest must be the full 64-hex SHA-256 digest")
    88	    return errs
    89	
    90	
    91	_TABLES: list[Table] = [
    92	    Table("creators", "crt", (
    93	        S("platform", req=True, enum="youtube|instagram|tiktok|x|linkedin|other"),
    94	        S("handle", req=True), S("url", req=True), S("niche"), S("why_follow"),
    95	        S("added_by", req=True), S("status", req=True, enum="proposed|active|paused"),
    96	    ), doc="Watchlist. A person picks; the machine may only propose."),
    97	    Table("outliers", "out", (
    98	        S("creator_id", req=True), S("platform", req=True), S("post_url", req=True), T("posted_at"),
    99	        I("views"), I("baseline_views"), F("outlier_score"), F("views_per_day"),
   100	        S("tier", enum="exceptional|notable|none|unavailable"), B("provisional"),
   101	        S("unavailable_reason"), S("topic"), S("hook_text"), S("format"), S("why_it_worked"), T("scanned_at"),
   102	    ), doc="Views over the median of the creator's other uploads (5+ peers, 3+ days old)."),
   103	    Table("hooks", "hok", (
   104	        S("outlier_id"), S("text", req=True),
   105	        S("hook_type", enum="contrarian|question|relatable|stakes|number|past-vs-future|confession|reveal"),
   106	        S("format"), S("pillar_fit"), J("embedding"), S("origin", req=True, enum="outlier|drop-in|ours"),
   107	        F("weight"),
   108	    )),
   109	    Table("signals", "sig", (
   110	        S("source", req=True), S("url"), S("title", req=True), T("seen_at"), S("topic"), F("strength"),
   111	        S("origin_domain"), S("syndicated_of"),
   112	    )),
   113	    Table("trends", "trd", (
   114	        S("topic", req=True), T("first_seen"), I("signal_count"), S("status", req=True, enum="watching|promoted|stale"),
   115	        S("note"), L("origins"),
   116	    )),
   117	    Table("keywords", "kwd", (
   118	        S("term", req=True), S("source", req=True), S("kind", req=True, enum="question|rising|aeo"),
   119	        T("seen_at"), S("pillar"),
   120	    )),
   121	    Table("events", "evt", (
   122	        S("summary", req=True), S("pillar"), S("day"), T("happened_at"), L("evidence_links"),
   123	        S("human_note"), S("actor"), S("privacy", enum="public|internal|sensitive"),
   124	    ), doc="Story-miner rows. Every event has an evidence link or a human note (cut rule 9)."),
   125	    Table("ideas", "ide", (
   126	        S("title", req=True), S("pillar"), S("hook_id"), S("trend_id"), S("event_id"), J("judge_json"),
   127	        S("status", req=True, enum="new|judged|scripted|approved|killed"),
   128	    )),
   129	    Table("scripts", "scr", (
   130	        S("idea_id"), I("version", req=True), S("text", req=True), J("critique_json"), J("rules_gate_json"),
   131	        S("status", req=True, enum="draft|linted|critiqued|approved|recorded|killed"), S("plane_key"),
   132	        I("day"), S("pillar"), L("evidence_refs"), S("ending_type", enum="question|stakes"),
   133	    )),
   134	    Table("specs", "spc", (
   135	        S("script_id"), S("template"), L("blocks"), S("caption_style"), F("length_s"), S("first_frame_type"),
   136	        J("prompt_versions"), J("models"), J("higgsfield"), S("post_id"),
   137	    ), doc="The generation spec joined to every post (SPEC 5 step 1)."),
   138	    Table("assets", "ast", (
   139	        S("path", req=True), S("sha256", req=True), I("bytes"), S("kind"), S("licence", req=True),
   140	        S("scope"), L("job_ids"), B("ai_generated"), S("run_id"),
   141	    ), doc="Index of every asset: id, SHA-256, source, licence, job IDs."),
   142	    Table("renders", "rnd", (
   143	        S("run_id"), S("pipeline"), S("day"), I("version"), S("spec_id"), S("final_path"), S("sha256"),
   144	        S("qc_path"), S("manifest_path"), S("status", enum="rendered|qc_fail|judged|approved|void"),
   145	        T("rendered_at"),
   146	    )),
   147	    Table("judgements", "jdg", (
   148	        S("subject_id", req=True), S("judge", req=True), S("family"), S("modality"), J("scores"),
   149	        F("mean"), B("passed"), B("sealed"), S("blind_pack_sha256"), J("verdict"),
   150	    )),
   151	    Table("approvals", "apr", (
   152	        S("gate", req=True, enum="post|send|spend|claim|rights|name_price|code"),
   153	        S("digest", req=True), S("approver", req=True),
   154	        S("carrier", req=True, enum="slack_thread|plane_comment"),
   155	        S("decision", req=True, enum="approve|reject|revoke"),
   156	        T("approved_at", req=True), T("expires_at"), T("consumed_at"), S("destination"),
   157	        S("status", enum="active|consumed|expired|revoked|void"), S("target_ref"),
   158	    ), check=_approvals_check, doc="Bound to the full digest of the exact bytes (SPEC 4.2)."),
   159	    Table("posts", "pst", (
   160	        S("script_id"), S("render_id"), S("platform", req=True), S("url"), T("posted_at"),
   161	        S("approved_by"), S("approval_ref"), L("higgsfield_job_ids"), S("poster"), B("ai_label"),
   162	    ), check=_posts_check, doc="approved_by and approval_ref are required."),
   163	    Table("metrics", "met", (
   164	        S("post_id", req=True), T("captured_at", req=True), S("window", enum="24h|48h|7d"),
   165	        I("views"), F("three_sec_hold"), F("avg_watch_s"), I("sends"), I("saves"), I("follows"),
   166	        S("source", req=True), S("timezone"), J("numerators"), J("denominators"),
   167	    ), doc="Null means unavailable. Never write zero for a metric that was not read."),
   168	    Table("experiments", "exp", (
   169	        S("variable", req=True), S("hypothesis"), S("stop_rule", req=True),
   170	        S("status", req=True, enum="proposed|running|stopped|done"), T("started_at"), T("ended_at"),
   171	        J("result"), S("week"),
   172	    )),
   173	    Table("reviews", "rev", (
   174	        S("kind", req=True, enum="monday|fable_goal|other"), S("week", req=True), S("path"),
   175	        J("accepted_changes"), S("decided_by"),
   176	    )),
   177	    Table("aeo_checks", "aeo", (
   178	        S("prompt_id", req=True), S("engine", req=True), T("observed_at", req=True),
   179	        B("mention"), B("denial"), B("link"), I("position"), S("source_surface"), B("owned_citation"),
   180	        S("status", req=True, enum="ok|missing|error"), S("raw_path"),
   181	    ), doc="Mention, denial, link, position and surface are separate fields. A missing engine stays missing."),
   182	    Table("emails", "eml", (
   183	        S("recipient_ref", req=True), S("segment"), S("kind", req=True, enum="warm|cold"), I("step"),
   184	        S("commitment"), S("status", req=True, enum="draft|approved|sent|blocked|suppressed"),
   185	        L("blocked_until"), S("eml_path"),
   186	    ), doc="Reference and keyed commitment only. The real address stays in zs-business."),
   187	    Table("claims", "clm", (
   188	        S("subject_id", req=True), S("claim_text", req=True), S("evidence_ref"), S("surface"),
   189	        S("checked_by"), T("checked_at"), S("status", req=True, enum="open|verified|rejected"),
   190	    )),

exec
/bin/zsh -lc 'nl -ba 03-pipelines/_lib/db.py; nl -ba 03-pipelines/_lib/builtin_cli.py; nl -ba 03-pipelines/_lib/tests/_worker.py; cat bin/engine' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'nl -ba 03-pipelines/verify/index.py; cat 04-agents/routing.json; cat 04-agents/ROUTING.md; cat .gitignore' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""Disposable SQLite index (data/engine.sqlite), rebuilt from the JSONL files.
     2	
     3	Delete the file at any time: `engine db rebuild` recreates it and the row counts match the JSONL.
     4	Each table has the declared columns plus `rehearsal` (0/1) and `raw` (the full row as JSON).
     5	Views `live_<table>` hide rehearsal rows and the live rows a later live row supersedes (a rehearsal
     6	row never hides a live one). The primary key is (id, rehearsal).
     7	"""
     8	from __future__ import annotations
     9	
    10	import json
    11	import os
    12	import sqlite3
    13	from pathlib import Path
    14	
    15	from . import schema
    16	from .atomic import fsync_dir
    17	from .data import Store, utc_now
    18	
    19	DB_NAME = "engine.sqlite"
    20	USER_VERSION = 1
    21	
    22	
    23	def db_path(store: Store) -> Path:
    24	    return store.dir / DB_NAME
    25	
    26	
    27	def _ddl(t: schema.Table) -> list[str]:
    28	    cols = []
    29	    for f in t.all_fields():
    30	        if f.name == "rehearsal":
    31	            continue
    32	        cols.append(f'"{f.name}" {schema.ddl_type(f)}')
    33	    cols.append('"rehearsal" INTEGER NOT NULL DEFAULT 0')
    34	    cols.append('"raw" TEXT NOT NULL')
    35	    cols.append('PRIMARY KEY ("id", "rehearsal")')          # the same id may exist once per store
    36	    stmts = [f'CREATE TABLE "{t.name}" ({", ".join(cols)})',
    37	             f'CREATE INDEX "ix_{t.name}_created" ON "{t.name}" ("created_at")',
    38	             f'CREATE INDEX "ix_{t.name}_supersedes" ON "{t.name}" ("supersedes")',
    39	             f'CREATE VIEW "live_{t.name}" AS SELECT * FROM "{t.name}" WHERE rehearsal = 0 '
    40	             f'AND id NOT IN (SELECT supersedes FROM "{t.name}" WHERE supersedes IS NOT NULL AND rehearsal = 0)']
    41	    return stmts
    42	
    43	
    44	def _cell(f: schema.Field, v):
    45	    if v is None:
    46	        return None
    47	    if f.type in ("json", "strs"):
    48	        return json.dumps(v, ensure_ascii=False, sort_keys=True)
    49	    if f.type == "bool":
    50	        return 1 if v else 0
    51	    return v
    52	
    53	
    54	def rebuild(store: Store | None = None) -> dict:
    55	    """Rebuild the index from JSONL into a temp file, check counts, then rename into place."""
    56	    store = store or Store()
    57	    target = db_path(store)
    58	    store.dir.mkdir(parents=True, exist_ok=True)
    59	    tmp = target.with_name(f".{DB_NAME}.{os.getpid()}.tmp")
    60	    for stale in (tmp, Path(str(tmp) + "-journal"), Path(str(tmp) + "-wal")):
    61	        if stale.exists():
    62	            stale.unlink()
    63	    report: dict = {"tables": {}, "skipped_lines": 0, "built_at": utc_now()}
    64	    con = sqlite3.connect(tmp)
    65	    try:
    66	        con.execute("PRAGMA journal_mode=DELETE")
    67	        for t in schema.TABLES.values():
    68	            for stmt in _ddl(t):
    69	                con.execute(stmt)
    70	            names = [f.name for f in t.all_fields() if f.name != "rehearsal"] + ["rehearsal", "raw"]
    71	            q = f'INSERT INTO "{t.name}" ({", ".join(chr(34) + n + chr(34) for n in names)}) ' \
    72	                f'VALUES ({", ".join("?" * len(names))})'
    73	            fmap = t.field_map()
    74	            expect = {False: 0, True: 0}
    75	            inserted = {False: 0, True: 0}
    76	            with store.writer_lock():                      # a consistent read of the files
    77	                for flag in (False, True):
    78	                    path = store.table_path(t.name, flag)
    79	                    for _, row, err in store._iter_file(t.name, path):
    80	                        if row is None:
    81	                            report["skipped_lines"] += 1
    82	                            continue
    83	                        expect[flag] += 1
    84	                        vals = [_cell(fmap[n], row.get(n)) for n in names[:-2]]
    85	                        vals += [1 if flag else 0, json.dumps(row, ensure_ascii=False, sort_keys=True)]
    86	                        con.execute(q, vals)
    87	                        inserted[flag] += 1
    88	            report["tables"][t.name] = {"live": inserted[False], "rehearsal": inserted[True]}
    89	            if inserted != expect:
    90	                raise RuntimeError(f"{t.name}: inserted {inserted} but read {expect}")
    91	        con.execute(f"PRAGMA user_version={USER_VERSION}")
    92	        con.commit()
    93	    except BaseException:
    94	        con.close()
    95	        tmp.unlink(missing_ok=True)
    96	        raise
    97	    con.close()
    98	    fd = os.open(tmp, os.O_RDONLY)
    99	    try:
   100	        os.fsync(fd)
   101	    finally:
   102	        os.close(fd)
   103	    os.replace(tmp, target)
   104	    fsync_dir(target.parent)
   105	    report["path"] = str(target)
   106	    return report
   107	
   108	
   109	def sqlite_counts(store: Store | None = None) -> dict[str, dict[str, int]]:
   110	    store = store or Store()
   111	    con = sqlite3.connect(f"file:{db_path(store)}?mode=ro", uri=True)
   112	    try:
   113	        out = {}
   114	        for name in schema.TABLE_NAMES:
   115	            live = con.execute(f'SELECT COUNT(*) FROM "{name}" WHERE rehearsal = 0').fetchone()[0]
   116	            reh = con.execute(f'SELECT COUNT(*) FROM "{name}" WHERE rehearsal = 1').fetchone()[0]
   117	            out[name] = {"live": live, "rehearsal": reh}
   118	        return out
   119	    finally:
   120	        con.close()
   121	
   122	
   123	def jsonl_counts(store: Store | None = None) -> dict[str, dict[str, int]]:
   124	    store = store or Store()
   125	    return {name: {"live": store.count(name, rehearsal=False), "rehearsal": store.count(name, rehearsal=True)}
   126	            for name in schema.TABLE_NAMES}
   127	
   128	
   129	def verify(store: Store | None = None) -> tuple[bool, list[str]]:
   130	    """Compare SQLite counts with JSONL counts. Returns (equal, differences)."""
   131	    store = store or Store()
   132	    if not db_path(store).exists():
   133	        return False, ["data/engine.sqlite is missing (run `engine db rebuild`)"]
   134	    a, b = jsonl_counts(store), sqlite_counts(store)
   135	    diffs = [f"{t}: jsonl {a[t]} != sqlite {b[t]}" for t in schema.TABLE_NAMES if a[t] != b[t]]
   136	    return not diffs, diffs
     1	"""Built-in `engine` subcommands: db, data, manifest, models, assets, budget, scan, pipelines, test.
     2	
     3	Every command prints JSON (or plain lines for `pipelines list` and `test`) and returns an exit code:
     4	0 good, 1 a check failed, 2 bad input.
     5	"""
     6	from __future__ import annotations
     7	
     8	import argparse
     9	import ast
    10	import json
    11	import sys
    12	import unittest
    13	from pathlib import Path
    14	
    15	from . import assets as assets_mod
    16	from . import budget as budget_mod
    17	from . import db as db_mod
    18	from . import manifest as manifest_mod
    19	from . import models as models_mod
    20	from . import paths, runlog, schema, secrets_scan
    21	from .atomic import atomic_write_json
    22	from .data import Store
    23	from .schema import ValidationError
    24	
    25	BUILTIN_NAMES = ("db", "data", "manifest", "models", "assets", "budget", "scan", "pipelines", "test")
    26	
    27	
    28	def _out(obj) -> None:
    29	    print(json.dumps(obj, indent=2, sort_keys=True, ensure_ascii=False, default=str))
    30	
    31	
    32	def _store() -> Store:
    33	    return Store()
    34	
    35	
    36	# ---- db ----------------------------------------------------------------------------------------
    37	def _db_rebuild(a) -> int:
    38	    st = _store()
    39	    st.ensure_files()
    40	    rep = db_mod.rebuild(st)
    41	    eq, diffs = db_mod.verify(st)
    42	    rep["counts_equal"] = eq
    43	    rep["differences"] = diffs
    44	    rep["rows_live"] = sum(t["live"] for t in rep["tables"].values())
    45	    rep["rows_rehearsal"] = sum(t["rehearsal"] for t in rep["tables"].values())
    46	    if a.quiet:
    47	        rep.pop("tables")
    48	    _out(rep)
    49	    return 0 if eq else 1
    50	
    51	
    52	def _db_verify(a) -> int:
    53	    eq, diffs = db_mod.verify(_store())
    54	    _out({"counts_equal": eq, "differences": diffs, "jsonl": db_mod.jsonl_counts(_store())})
    55	    return 0 if eq else 1
    56	
    57	
    58	def _db_schema(a) -> int:
    59	    doc = schema.schema_document()
    60	    out = _store().dir / "schema.json"
    61	    atomic_write_json(out, doc)
    62	    _out({"written": str(out), "tables": len(doc["tables"])})
    63	    return 0
    64	
    65	
    66	def _db_scan(a) -> int:
    67	    st = _store()
    68	    reps = []
    69	    for t in schema.TABLE_NAMES:
    70	        for flag in (False, True):
    71	            r = st.scan(t, rehearsal=flag)
    72	            if st.table_path(t, flag).exists():
    73	                reps.append({"table": t, "rehearsal": flag, "rows": r.rows, "bad_lines": r.bad_lines,
    74	                             "torn_tail": r.torn_tail, "ok": r.ok})
    75	    bad = [r for r in reps if not r["ok"]]
    76	    _out({"files": len(reps), "problems": bad, "audit_chain": st.verify_audit_chain()[1]})
    77	    return 1 if bad else 0
    78	
    79	
    80	def _db_repair(a) -> int:
    81	    st = _store()
    82	    tables = [a.table] if a.table else list(schema.TABLE_NAMES)
    83	    res = [st.repair(t, rehearsal=r) for t in tables for r in (False, True) if st.table_path(t, r).exists()]
    84	    _out({"repaired": [r for r in res if r["tail"] or r["moved"]], "checked": len(res)})
    85	    return 0
    86	
    87	
    88	# ---- data --------------------------------------------------------------------------------------
    89	def _data_init(a) -> int:
    90	    st = _store()
    91	    st.ensure_files()
    92	    atomic_write_json(st.dir / "schema.json", schema.schema_document())
    93	    _out({"tables": len(schema.TABLE_NAMES), "data_dir": str(st.dir)})
    94	    return 0
    95	
    96	
    97	def _data_append(a) -> int:
    98	    try:
    99	        row = json.loads(a.json)
   100	        res = _store().append(a.table, row, rehearsal=a.rehearsal, idempotency_key=a.key)
   101	    except (json.JSONDecodeError, ValidationError, KeyError, ValueError) as exc:
   102	        print(f"refused: {exc}", file=sys.stderr)
   103	        return 2
   104	    _out({"id": res.row["id"], "written": res.written, "repaired": res.repaired})
   105	    return 0
   106	
   107	
   108	def _data_read(a) -> int:
   109	    rows = _store().read(a.table, rehearsal={"live": False, "rehearsal": True, "both": None}[a.which])
   110	    _out(rows[-a.last:] if a.last else rows)
   111	    return 0
   112	
   113	
   114	def _data_counts(a) -> int:
   115	    st = _store()
   116	    _out({"live": st.counts(rehearsal=False), "rehearsal": st.counts(rehearsal=True)})
   117	    return 0
   118	
   119	
   120	# ---- manifest ----------------------------------------------------------------------------------
   121	def _manifest_verify(a) -> int:
   122	    rep = manifest_mod.verify(a.path)
   123	    _out(rep.as_dict())
   124	    return 0 if rep.ok else 1
   125	
   126	
   127	# ---- models ------------------------------------------------------------------------------------
   128	def _models_list(a) -> int:
   129	    _out(models_mod.describe())
   130	    return 0
   131	
   132	
   133	def _models_audit(a) -> int:
   134	    rep = runlog.host_audit(_store())
   135	    _out(rep)
   136	    return 0 if rep["ok"] else 1
   137	
   138	
   139	def _models_call(a) -> int:
   140	    try:
   141	        res = models_mod.call_model(a.backend, a.prompt, model=a.model, pipeline="adapter", step="cli",
   142	                                    timeout=a.timeout, rehearsal=a.rehearsal)
   143	    except models_mod.ModelPolicyError as exc:
   144	        print(f"refused: {exc}", file=sys.stderr)
   145	        return 2
   146	    _out({"ok": res.ok, "text": res.text.strip(), "model": res.model, "host": res.host,
   147	          "exit_code": res.exit_code, "duration_s": res.duration_s, "run_id": res.run_id,
   148	          "row_id": res.row_id, "error": res.error})
   149	    return 0 if res.ok else 1
   150	
   151	
   152	# ---- assets ------------------------------------------------------------------------------------
   153	def _assets_register(a) -> int:
   154	    rec = assets_mod.register(a.path, source=a.source, licence=a.licence, rights_note=a.rights_note,
   155	                              scope=a.scope, kind=a.kind, job_ids=a.job_id or None, ai_generated=a.ai,
   156	                              rehearsal=a.rehearsal)
   157	    _out({"id": rec["id"], "path": rec["path"], "sha256": rec["sha256"]})
   158	    return 0
   159	
   160	
   161	def _assets_rebuild(a) -> int:
   162	    _out(assets_mod.rebuild_index(_store()))
   163	    return 0
   164	
   165	
   166	def _assets_verify(a) -> int:
   167	    rep = assets_mod.verify_index()
   168	    _out(rep)
   169	    return 0 if rep["ok"] else 1
   170	
   171	
   172	def _assets_find(a) -> int:
   173	    rec = assets_mod.find(a.id, a.sha256)
   174	    _out(rec)
   175	    return 0 if rec else 1
   176	
   177	
   178	# ---- budget ------------------------------------------------------------------------------------
   179	def _budget_show(a) -> int:
   180	    _out(budget_mod.summary(_store()))
   181	    return 0
   182	
   183	
   184	def _budget_check(a) -> int:
   185	    d = budget_mod.check(a.vendor, a.unit, a.amount, approved_ref=a.approved_ref, package=a.package,
   186	                          store=_store())
   187	    _out(d.as_dict())
   188	    return 0 if d.allowed else 1
   189	
   190	
   191	# ---- scan --------------------------------------------------------------------------------------
   192	def _scan_secrets(a) -> int:
   193	    root = Path(a.path or paths.engine_root())
   194	    hits = secrets_scan.scan_tree(root) if root.is_dir() else [(root.name, h) for h in secrets_scan.scan_file(root)]
   195	    _out({"root": str(root), "hits": [{"file": f, **h.as_dict()} for f, h in hits], "clean": not hits})
   196	    return 1 if hits else 0
   197	
   198	
   199	# ---- pipelines / test --------------------------------------------------------------------------
   200	def _pipeline_dirs() -> list[Path]:
   201	    pd = paths.pipelines_dir()
   202	    return [d for d in sorted(pd.iterdir()) if d.is_dir() and not d.name.startswith(("_", "."))]
   203	
   204	
   205	def _pipelines_list(a) -> int:
   206	    for d in _pipeline_dirs():
   207	        cli = d / "cli.py"
   208	        summary = "(no cli.py yet)"
   209	        if cli.is_file():
   210	            try:
   211	                tree = ast.parse(cli.read_text(encoding="utf-8"))
   212	                for n in tree.body:
   213	                    if isinstance(n, ast.Assign) and any(getattr(t, "id", "") == "SUMMARY" for t in n.targets):
   214	                        summary = ast.literal_eval(n.value)
   215	            except (OSError, SyntaxError, ValueError):
   216	                summary = "(cli.py unreadable)"
   217	        print(f"{d.name:<22} {summary}")
   218	    return 0
   219	
   220	
   221	def _pipelines_lint(a) -> int:
   222	    problems: list[dict] = []
   223	    ok_names: list[str] = []
   224	    for d in _pipeline_dirs():
   225	        issues = []
   226	        cli = d / "cli.py"
   227	        if not cli.is_file():
   228	            issues.append("no cli.py")
   229	        else:
   230	            try:
   231	                tree = ast.parse(cli.read_text(encoding="utf-8"))
   232	                has_summary = any(isinstance(n, ast.Assign) and any(getattr(t, "id", "") == "SUMMARY" for t in n.targets)
   233	                                  for n in tree.body)
   234	                has_register = any(isinstance(n, ast.FunctionDef) and n.name == "register" for n in tree.body)
   235	                if not has_summary:
   236	                    issues.append("cli.py has no module-level SUMMARY")
   237	                if not has_register:
   238	                    issues.append("cli.py has no register(parser)")
   239	            except SyntaxError as exc:
   240	                issues.append(f"cli.py does not parse: {exc}")
   241	        if not (d / "PIPELINE.md").is_file():
   242	            issues.append("no PIPELINE.md")
   243	        (problems.append({"pipeline": d.name, "issues": issues}) if issues else ok_names.append(d.name))
   244	    _out({"ok": not problems, "clean": ok_names, "problems": problems})
   245	    return 1 if problems else 0
   246	
   247	
   248	def _test_run(a) -> int:
   249	    pd = paths.pipelines_dir()
   250	    if str(pd) not in sys.path:
   251	        sys.path.insert(0, str(pd))
   252	    suite = unittest.TestSuite()
   253	    loader = unittest.defaultTestLoader
   254	    dirs = [pd / "_lib" / "tests"] + [d / "tests" for d in _pipeline_dirs()]
   255	    for t in dirs:
   256	        if not t.is_dir():
   257	            continue
   258	        if a.only and a.only not in str(t):
   259	            continue
   260	        if (t / "__init__.py").is_file():
   261	            suite.addTests(loader.discover(str(t), top_level_dir=str(pd)))
   262	        else:
   263	            suite.addTests(loader.discover(str(t)))
   264	    res = unittest.TextTestRunner(verbosity=2 if a.verbose else 1, stream=sys.stdout).run(suite)
   265	    return 0 if res.wasSuccessful() else 1
   266	
   267	
   268	# ---- registration ------------------------------------------------------------------------------
   269	def register_all(sub) -> None:
   270	    def add(name, help_, **kw):
   271	        return sub.add_parser(name, help=f"[built-in] {help_}", description=help_, **kw)
   272	
   273	    p = add("db", "SQLite index: rebuild from JSONL, verify counts, schema, scan, repair")
   274	    s = p.add_subparsers(dest="sub", required=True)
   275	    r = s.add_parser("rebuild", help="delete-safe rebuild of data/engine.sqlite from JSONL; checks equal counts")
   276	    r.add_argument("--quiet", action="store_true")
   277	    r.set_defaults(func=_db_rebuild)
   278	    s.add_parser("verify", help="compare SQLite and JSONL row counts").set_defaults(func=_db_verify)
   279	    s.add_parser("schema", help="write data/schema.json").set_defaults(func=_db_schema)
   280	    s.add_parser("scan", help="report torn tails and invalid lines in every JSONL file").set_defaults(func=_db_scan)
   281	    rp = s.add_parser("repair", help="quarantine a torn tail and invalid lines")
   282	    rp.add_argument("table", nargs="?")
   283	    rp.set_defaults(func=_db_repair)
   284	
   285	    p = add("data", "JSONL tables: init, append, read, counts")
   286	    s = p.add_subparsers(dest="sub", required=True)
   287	    s.add_parser("init", help="create an empty JSONL file per table and data/schema.json").set_defaults(func=_data_init)
   288	    ap = s.add_parser("append", help="append one validated row")
   289	    ap.add_argument("table", choices=schema.TABLE_NAMES)
   290	    ap.add_argument("json", help="the row as a JSON object")
   291	    ap.add_argument("--key", help="idempotency key: the same key writes once")
   292	    ap.add_argument("--rehearsal", action="store_true")
   293	    ap.set_defaults(func=_data_append)
   294	    rd = s.add_parser("read", help="print rows")
   295	    rd.add_argument("table", choices=schema.TABLE_NAMES)
   296	    rd.add_argument("--which", choices=("live", "rehearsal", "both"), default="live")
   297	    rd.add_argument("--last", type=int, default=0)
   298	    rd.set_defaults(func=_data_read)
   299	    s.add_parser("counts", help="row counts per table, live and rehearsal").set_defaults(func=_data_counts)
   300	
   301	    p = add("manifest", "verify a run manifest: re-hash every listed file")
   302	    s = p.add_subparsers(dest="sub", required=True)
   303	    v = s.add_parser("verify", help="exit 1 when any hash differs, a file is missing or the manifest was edited")
   304	    v.add_argument("path")
   305	    v.set_defaults(func=_manifest_verify)
   306	
   307	    p = add("models", "model adapter: backends, host allow-list, host audit (HG4), one call")
   308	    s = p.add_subparsers(dest="sub", required=True)
   309	    s.add_parser("list", help="backends, allow-list, deny list, banned ids").set_defaults(func=_models_list)
   310	    s.add_parser("audit", help="audit every model_call row in data/runs.jsonl").set_defaults(func=_models_audit)
   311	    c = s.add_parser("call", help="one logged call through the adapter")
   312	    c.add_argument("backend", choices=sorted(models_mod.BACKENDS))
   313	    c.add_argument("prompt")
   314	    c.add_argument("--model")
   315	    c.add_argument("--timeout", type=float, default=300.0)
   316	    c.add_argument("--rehearsal", action="store_true")
   317	    c.set_defaults(func=_models_call)
   318	
   319	    p = add("assets", "asset index: register, rebuild assets/INDEX.json, verify, find")
   320	    s = p.add_subparsers(dest="sub", required=True)
   321	    g = s.add_parser("register", help="index one file with its rights line")
   322	    g.add_argument("path")
   323	    g.add_argument("--source", required=True)
   324	    g.add_argument("--licence", required=True)
   325	    g.add_argument("--rights-note", required=True)
   326	    g.add_argument("--scope")
   327	    g.add_argument("--kind")
   328	    g.add_argument("--job-id", action="append")
   329	    g.add_argument("--ai", action="store_true", help="the asset is AI-generated")
   330	    g.add_argument("--rehearsal", action="store_true")
   331	    g.set_defaults(func=_assets_register)
   332	    s.add_parser("rebuild", help="regenerate assets/INDEX.json from data/assets.jsonl").set_defaults(func=_assets_rebuild)
   333	    s.add_parser("verify", help="re-hash every indexed file that is present").set_defaults(func=_assets_verify)
   334	    f = s.add_parser("find")
   335	    f.add_argument("--id")
   336	    f.add_argument("--sha256")
   337	    f.set_defaults(func=_assets_find)
   338	
   339	    p = add("budget", "spend caps and ledger (02-stack/budget.json, data/spend.jsonl)")
   340	    s = p.add_subparsers(dest="sub", required=True)
   341	    s.add_parser("show").set_defaults(func=_budget_show)
   342	    k = s.add_parser("check", help="would this spend be allowed? exit 1 when not")
   343	    k.add_argument("vendor")
   344	    k.add_argument("unit", choices=("usd", "credits"))
   345	    k.add_argument("amount", type=float)
   346	    k.add_argument("--approved-ref")
   347	    k.add_argument("--package", help="work package id (P01..); required for credits")
   348	    k.set_defaults(func=_budget_check)
   349	
   350	    p = add("scan", "secret and card-number scan (HG3)")
   351	    s = p.add_subparsers(dest="sub", required=True)
   352	    sc = s.add_parser("secrets", help="scan a file or folder; values are masked in the output")
   353	    sc.add_argument("path", nargs="?")
   354	    sc.set_defaults(func=_scan_secrets)
   355	
   356	    p = add("pipelines", "list or lint the pipeline folders under 03-pipelines")
   357	    s = p.add_subparsers(dest="sub", required=True)
   358	    s.add_parser("list").set_defaults(func=_pipelines_list)
   359	    s.add_parser("lint", help="each pipeline needs cli.py (SUMMARY, register) and PIPELINE.md").set_defaults(func=_pipelines_lint)
   360	
   361	    p = add("test", "run the unit tests of _lib and every pipeline")
   362	    p.add_argument("--only", help="substring of the tests folder path")
   363	    p.add_argument("-v", "--verbose", action="store_true")
   364	    p.set_defaults(func=_test_run)
     1	"""Subprocess worker for the concurrent-writer test: appends N rows to one table, then exits.
     2	
     3	Usage: python _worker.py <engine-root> <table> <worker-name> <count> [shared-key-prefix]
     4	With a shared-key-prefix every worker uses the same idempotency keys, so each key must land once.
     5	"""
     6	import sys
     7	from pathlib import Path
     8	
     9	sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    10	
    11	from _lib.data import Store  # noqa: E402
    12	
    13	
    14	def main() -> int:
    15	    root, table, name, count = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4])
    16	    shared = sys.argv[5] if len(sys.argv) > 5 else None
    17	    st = Store(root)
    18	    for i in range(count):
    19	        row = {
    20	            "platform": "youtube", "handle": f"{name}-{i}", "url": f"https://example.test/{name}/{i}",
    21	            "added_by": name, "status": "proposed", "source_url": f"https://example.test/{name}/{i}",
    22	            "rights_note": "test row; no third-party material",
    23	            "data": {"pad": "x" * 3000, "worker": name, "i": i},      # long rows make a torn write likely
    24	        }
    25	        st.append(table, row, idempotency_key=f"{shared}-{i}" if shared else None)
    26	    return 0
    27	
    28	
    29	if __name__ == "__main__":
    30	    sys.exit(main())
#!/bin/sh
# ZS marketing engine: the one CLI (SPEC 3.1). Python 3.12 through uv, standard library only.
# Pipelines add subcommands with 03-pipelines/<name>/cli.py; bin/engine.py discovers them.
set -eu
here=$(cd "$(dirname "$0")" && pwd -P)
exec uv run --no-project --python 3.12 --quiet python -X utf8 "$here/engine.py" "$@"

 succeeded in 0ms:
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
   171	    files = [entry(O, p) for p in o_files(O)]
   172	    digest = o_digest(files)
   173	    evidence = [entry(O, p) for p in a_files(root)] if phase >= 2 else []
   174	    if summary is None and phase >= 2:
   175	        sp = root / "08-audit" / ACCEPT / "score.json"
   176	        if sp.is_file():
   177	            try:
   178	                summary = json.loads(sp.read_text(encoding="utf-8"))
   179	            except ValueError:
   180	                summary = None
   181	    if waiting is None:
   182	        waiting = []
   183	        dp = root / "08-audit" / ACCEPT / "decisions.jsonl"
   184	        if dp.is_file():
   185	            for ln in dp.read_text(encoding="utf-8").splitlines():
   186	                try:
   187	                    r = json.loads(ln)
   188	                except ValueError:
   189	                    continue
   190	                if r.get("kind") in ("outstanding", "external"):
   191	                    waiting.append(r)
   192	    manifest = {"schema": "review-manifest-v1", "acceptance": ACCEPT, "base": f"07-outputs/{ACCEPT}", "phase": phase,
   193	                "o_digest": digest, "file_count": len(files), "files": files, "evidence": evidence,
   194	                "note": "paths are relative to the folder holding review.html; ../../ reaches the repo root evidence"}
   195	    atomic_write_json(O / "manifest.json", manifest)
   196	    atomic_write_bytes(O / "review.html", render(O, files, evidence, digest, summary, waiting).encode("utf-8"))
   197	    return check(root)
   198	
   199	
   200	class _Links(HTMLParser):
   201	    def __init__(self):
   202	        super().__init__()
   203	        self.links: list[tuple[str, str | None]] = []
   204	        self.external: list[str] = []
   205	        self.scripts = 0
   206	
   207	    def handle_starttag(self, tag, attrs):
   208	        d = dict(attrs)
   209	        if tag == "script":
   210	            self.scripts += 1
   211	        for k in ("href", "src"):
   212	            v = d.get(k)
   213	            if not v:
   214	                continue
   215	            if v.startswith(("http://", "https://", "//")):
   216	                self.external.append(v)
   217	            elif not v.startswith("#"):
   218	                self.links.append((v, d.get("data-sha256")))
   219	
   220	
   221	def check(root: Path) -> dict:
   222	    """Read the page and the manifest back from disk and prove every link."""
   223	    root = Path(root)
   224	    O = root / "07-outputs" / ACCEPT
   225	    page, man = O / "review.html", O / "manifest.json"
   226	    res = {"page": rel_to(root, page) if page.exists() else None, "ok": False, "links": 0, "resolved": 0, "hash_ok": 0,
   227	           "bad": [], "unlinked": [], "external": [], "scripts": 0}
   228	    if not page.is_file() or not man.is_file():
   229	        res["bad"].append("review.html or manifest.json is missing")
   230	        return res
   231	    try:
   232	        manifest = json.loads(man.read_text(encoding="utf-8"))
   233	    except ValueError:
   234	        res["bad"].append("manifest.json is not JSON")
   235	        return res
   236	    p = _Links()
   237	    p.feed(page.read_text(encoding="utf-8"))
   238	    res["external"], res["scripts"], res["links"] = p.external, p.scripts, len(p.links)
   239	    by_path = {e["path"]: e for e in manifest.get("files", []) + manifest.get("evidence", [])}
   240	    linked = set()
   241	    for href, want in p.links:
   242	        target = (O / href).resolve()
   243	        if not target.is_file():
   244	            res["bad"].append(f"{href}: no such file")
   245	            continue
   246	        res["resolved"] += 1
   247	        got = sha256_file(target)
   248	        if want != got:
   249	            res["bad"].append(f"{href}: link says {str(want)[:12]}, file is {got[:12]}")
   250	            continue
   251	        if by_path.get(href, {}).get("sha256") != got:
   252	            res["bad"].append(f"{href}: manifest disagrees with the file")
   253	            continue
   254	        res["hash_ok"] += 1
   255	        linked.add(href)
   256	    res["unlinked"] = sorted(set(by_path) - linked)[:20]
   257	    seen_now = {rel_to(O, q) for q in o_files(O)}
   258	    extra = sorted(seen_now - set(by_path))[:20]
   259	    if extra:
   260	        res["bad"].append(f"{len(extra)} output files are not in the manifest, first: {extra[0]}")
   261	    if manifest.get("o_digest") != o_digest([entry(O, q) for q in o_files(O)]):
   262	        res["bad"].append("o_digest in the manifest is stale")
   263	    res["ok"] = not res["bad"] and not res["unlinked"] and not res["external"] and not res["scripts"] and res["links"] > 0
   264	    return res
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
      "name": "GPT-6.2 Astra", "model_id": "gpt-6-astra", "effort": "xhigh", "backend": "codex",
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
| astra-6.2 | GPT-6.2 Astra | `gpt-6-astra` | xhigh | codex | on_request | sol-6.1 |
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
# Large media lives on shared storage (ZAB-97). assets/ is a symlink to it.
/assets
assets/raw/
assets/generated/
assets/renders/
assets/audio/
*.mp4
*.mov
!07-outputs/**/*.mp4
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

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 03-pipelines/_lib/data.py | sed -n '1,260p'; nl -ba 03-pipelines/_lib/data.py | sed -n '260,420p'; nl -ba 03-pipelines/_lib/tests/_worker.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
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
     1	"""Subprocess worker for the concurrent-writer test: appends N rows to one table, then exits.
     2	
     3	Usage: python _worker.py <engine-root> <table> <worker-name> <count> [shared-key-prefix]
     4	With a shared-key-prefix every worker uses the same idempotency keys, so each key must land once.
     5	"""
     6	import sys
     7	from pathlib import Path
     8	
     9	sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    10	
    11	from _lib.data import Store  # noqa: E402
    12	
    13	
    14	def main() -> int:
    15	    root, table, name, count = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4])
    16	    shared = sys.argv[5] if len(sys.argv) > 5 else None
    17	    st = Store(root)
    18	    for i in range(count):
    19	        row = {
    20	            "platform": "youtube", "handle": f"{name}-{i}", "url": f"https://example.test/{name}/{i}",
    21	            "added_by": name, "status": "proposed", "source_url": f"https://example.test/{name}/{i}",
    22	            "rights_note": "test row; no third-party material",
    23	            "data": {"pad": "x" * 3000, "worker": name, "i": i},      # long rows make a torn write likely
    24	        }
    25	        st.append(table, row, idempotency_key=f"{shared}-{i}" if shared else None)
    26	    return 0
    27	
    28	
    29	if __name__ == "__main__":
    30	    sys.exit(main())

exec
/bin/zsh -lc "cat bin/engine; nl -ba 03-pipelines/verify/index.py | sed -n '220,295p'; rg -n '"'^def |''^class |TABLES|COMMON'"' 03-pipelines/_lib/schema.py; cat 03-pipelines/_lib/paths.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
#!/bin/sh
# ZS marketing engine: the one CLI (SPEC 3.1). Python 3.12 through uv, standard library only.
# Pipelines add subcommands with 03-pipelines/<name>/cli.py; bin/engine.py discovers them.
set -eu
here=$(cd "$(dirname "$0")" && pwd -P)
exec uv run --no-project --python 3.12 --quiet python -X utf8 "$here/engine.py" "$@"
   220	
   221	def check(root: Path) -> dict:
   222	    """Read the page and the manifest back from disk and prove every link."""
   223	    root = Path(root)
   224	    O = root / "07-outputs" / ACCEPT
   225	    page, man = O / "review.html", O / "manifest.json"
   226	    res = {"page": rel_to(root, page) if page.exists() else None, "ok": False, "links": 0, "resolved": 0, "hash_ok": 0,
   227	           "bad": [], "unlinked": [], "external": [], "scripts": 0}
   228	    if not page.is_file() or not man.is_file():
   229	        res["bad"].append("review.html or manifest.json is missing")
   230	        return res
   231	    try:
   232	        manifest = json.loads(man.read_text(encoding="utf-8"))
   233	    except ValueError:
   234	        res["bad"].append("manifest.json is not JSON")
   235	        return res
   236	    p = _Links()
   237	    p.feed(page.read_text(encoding="utf-8"))
   238	    res["external"], res["scripts"], res["links"] = p.external, p.scripts, len(p.links)
   239	    by_path = {e["path"]: e for e in manifest.get("files", []) + manifest.get("evidence", [])}
   240	    linked = set()
   241	    for href, want in p.links:
   242	        target = (O / href).resolve()
   243	        if not target.is_file():
   244	            res["bad"].append(f"{href}: no such file")
   245	            continue
   246	        res["resolved"] += 1
   247	        got = sha256_file(target)
   248	        if want != got:
   249	            res["bad"].append(f"{href}: link says {str(want)[:12]}, file is {got[:12]}")
   250	            continue
   251	        if by_path.get(href, {}).get("sha256") != got:
   252	            res["bad"].append(f"{href}: manifest disagrees with the file")
   253	            continue
   254	        res["hash_ok"] += 1
   255	        linked.add(href)
   256	    res["unlinked"] = sorted(set(by_path) - linked)[:20]
   257	    seen_now = {rel_to(O, q) for q in o_files(O)}
   258	    extra = sorted(seen_now - set(by_path))[:20]
   259	    if extra:
   260	        res["bad"].append(f"{len(extra)} output files are not in the manifest, first: {extra[0]}")
   261	    if manifest.get("o_digest") != o_digest([entry(O, q) for q in o_files(O)]):
   262	        res["bad"].append("o_digest in the manifest is stale")
   263	    res["ok"] = not res["bad"] and not res["unlinked"] and not res["external"] and not res["scripts"] and res["links"] > 0
   264	    return res
20:class Field:
28:def _f(name: str, type_: str, *, req: bool = False, enum: str | None = None, nonempty: bool = False) -> Field:
33:COMMON: tuple[Field, ...] = (
43:COMMON_NAMES = {f.name for f in COMMON}
47:class Table:
57:        return COMMON + self.fields
63:def S(name, **kw): return _f(name, "str", **kw)
64:def I(name, **kw): return _f(name, "int", **kw)
65:def F(name, **kw): return _f(name, "float", **kw)
66:def B(name, **kw): return _f(name, "bool", **kw)
67:def T(name, **kw): return _f(name, "ts", **kw)
68:def J(name, **kw): return _f(name, "json", **kw)
69:def L(name, **kw): return _f(name, "strs", **kw)
72:def _posts_check(row: dict) -> list[str]:
84:def _approvals_check(row: dict) -> list[str]:
91:_TABLES: list[Table] = [
209:TABLES: dict[str, Table] = {t.name: t for t in _TABLES}
210:TABLE_NAMES: tuple[str, ...] = tuple(TABLES)
216:def _is_ts(v: Any) -> bool:
226:def _type_ok(f: Field, v: Any) -> bool:
245:class ValidationError(ValueError):
251:def validate(table: str, row: dict) -> list[str]:
253:    t = TABLES.get(table)
279:def ddl_type(f: Field) -> str:
284:def schema_document() -> dict:
287:    for t in _TABLES:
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

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 03-pipelines/_lib/data.py | sed -n '418,490p'; nl -ba 03-pipelines/_lib/schema.py | sed -n '30,45p;90,110p;245,278p'; nl -ba 03-pipelines/_lib/versions.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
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
    30	
    31	
    32	# Common fields every row has.
    33	COMMON: tuple[Field, ...] = (
    34	    _f("id", "str", req=True),
    35	    _f("created_at", "ts", req=True),
    36	    _f("source_url", "str", req=True),
    37	    _f("rights_note", "str", req=True),
    38	    _f("idempotency_key", "str"),
    39	    _f("supersedes", "str"),
    40	    _f("rehearsal", "bool"),
    41	    _f("data", "json"),
    42	)
    43	COMMON_NAMES = {f.name for f in COMMON}
    44	
    45	
    90	
    91	_TABLES: list[Table] = [
    92	    Table("creators", "crt", (
    93	        S("platform", req=True, enum="youtube|instagram|tiktok|x|linkedin|other"),
    94	        S("handle", req=True), S("url", req=True), S("niche"), S("why_follow"),
    95	        S("added_by", req=True), S("status", req=True, enum="proposed|active|paused"),
    96	    ), doc="Watchlist. A person picks; the machine may only propose."),
    97	    Table("outliers", "out", (
    98	        S("creator_id", req=True), S("platform", req=True), S("post_url", req=True), T("posted_at"),
    99	        I("views"), I("baseline_views"), F("outlier_score"), F("views_per_day"),
   100	        S("tier", enum="exceptional|notable|none|unavailable"), B("provisional"),
   101	        S("unavailable_reason"), S("topic"), S("hook_text"), S("format"), S("why_it_worked"), T("scanned_at"),
   102	    ), doc="Views over the median of the creator's other uploads (5+ peers, 3+ days old)."),
   103	    Table("hooks", "hok", (
   104	        S("outlier_id"), S("text", req=True),
   105	        S("hook_type", enum="contrarian|question|relatable|stakes|number|past-vs-future|confession|reveal"),
   106	        S("format"), S("pillar_fit"), J("embedding"), S("origin", req=True, enum="outlier|drop-in|ours"),
   107	        F("weight"),
   108	    )),
   109	    Table("signals", "sig", (
   110	        S("source", req=True), S("url"), S("title", req=True), T("seen_at"), S("topic"), F("strength"),
   245	class ValidationError(ValueError):
   246	    def __init__(self, table: str, errors: list[str]):
   247	        self.table, self.errors = table, errors
   248	        super().__init__(f"{table}: " + "; ".join(errors))
   249	
   250	
   251	def validate(table: str, row: dict) -> list[str]:
   252	    """Return a list of problems (empty = valid)."""
   253	    t = TABLES.get(table)
   254	    if t is None:
   255	        return [f"unknown table {table!r}"]
   256	    errs: list[str] = []
   257	    fm = t.field_map()
   258	    for k in row:
   259	        if k not in fm:
   260	            errs.append(f"unknown field {k!r} (use the `data` object for free-form detail)")
   261	    for name, f in fm.items():
   262	        v = row.get(name)
   263	        if v is None:
   264	            if f.req:
   265	                errs.append(f"missing required field {name!r}")
   266	            continue
   267	        if not _type_ok(f, v):
   268	            errs.append(f"field {name!r} must be {f.type}, got {type(v).__name__}")
   269	            continue
   270	        if f.enum and v not in f.enum:
   271	            errs.append(f"field {name!r} must be one of {list(f.enum)}, got {v!r}")
   272	        if f.type == "str" and f.nonempty and not v.strip():
   273	            errs.append(f"field {name!r} must not be empty")
   274	    if not errs and t.check:
   275	        errs.extend(t.check(row))
   276	    return errs
   277	
   278	
     1	"""Tool version pins (02-stack/versions.lock.json) and the probes that read the installed versions.
     2	
     3	Policies
     4	  exact   installed version must equal the pin.
     5	  prefix  installed version must start with the pin (python 3.12 matches 3.12.x).
     6	  min     installed version must be the pin or newer (CLIs that update themselves).
     7	
     8	Probe kinds
     9	  cmd       run `argv`, take group 1 of `regex` from stdout+stderr.
    10	  python    the version of the interpreter that runs the engine.
    11	  realpath  resolve the executable's symlink and take group 1 of `regex` from the real path.
    12	"""
    13	from __future__ import annotations
    14	
    15	import glob
    16	import json
    17	import os
    18	import re
    19	import shutil
    20	import subprocess
    21	from dataclasses import dataclass, field
    22	from pathlib import Path
    23	
    24	from . import envsafe, paths
    25	from .hashing import sha256_file
    26	
    27	
    28	def lock_path(root: Path | None = None) -> Path:
    29	    return (root or paths.engine_root()) / "02-stack" / "versions.lock.json"
    30	
    31	
    32	def load_lock(root: Path | None = None) -> dict:
    33	    return json.loads(lock_path(root).read_text(encoding="utf-8"))
    34	
    35	
    36	def _tuple(v: str) -> tuple:
    37	    out = []
    38	    for part in re.split(r"[.\-_+]", v):
    39	        out.append((0, int(part)) if part.isdigit() else (1, part))
    40	    return tuple(out)
    41	
    42	
    43	def satisfies(installed: str, pin: str, policy: str) -> bool:
    44	    if policy == "exact":
    45	        return installed == pin
    46	    if policy == "prefix":
    47	        return installed == pin or installed.startswith(pin + ".")
    48	    if policy == "min":
    49	        return _tuple(installed) >= _tuple(pin)
    50	    raise ValueError(f"unknown policy {policy!r}")
    51	
    52	
    53	@dataclass
    54	class ToolCheck:
    55	    name: str
    56	    pin: str
    57	    policy: str
    58	    installed: str | None
    59	    ok: bool
    60	    detail: str = ""
    61	    extra: dict = field(default_factory=dict)
    62	
    63	    def as_dict(self) -> dict:
    64	        d = {"name": self.name, "pin": self.pin, "policy": self.policy, "installed": self.installed,
    65	             "ok": self.ok, "detail": self.detail}
    66	        d.update(self.extra)
    67	        return d
    68	
    69	
    70	def _run(argv: list[str], timeout: float = 60.0) -> str:
    71	    p = subprocess.run(argv, capture_output=True, text=True, timeout=timeout, check=False,
    72	                       env=envsafe.tool_env())
    73	    return (p.stdout or "") + "\n" + (p.stderr or "")
    74	
    75	
    76	def probe(spec: dict) -> str | None:
    77	    kind = spec.get("kind", "cmd")
    78	    if kind == "python":
    79	        import platform
    80	        return platform.python_version()
    81	    rx = re.compile(spec["regex"])
    82	    try:
    83	        if kind == "cmd":
    84	            exe = spec["argv"][0]
    85	            if shutil.which(exe) is None:
    86	                return None
    87	            text = _run(spec["argv"], spec.get("timeout", 60.0))
    88	        elif kind == "realpath":
    89	            exe = shutil.which(spec["exe"])
    90	            if exe is None:
    91	                return None
    92	            text = os.path.realpath(exe)
    93	        else:
    94	            raise ValueError(f"unknown probe kind {kind!r}")
    95	    except (subprocess.TimeoutExpired, OSError):
    96	        return None
    97	    m = rx.search(text)
    98	    return m.group(1) if m else None
    99	
   100	
   101	def check_tool(name: str, spec: dict) -> ToolCheck:
   102	    installed = probe(spec["probe"])
   103	    if installed is None:
   104	        return ToolCheck(name, spec["version"], spec["policy"], None, False, "not found or version not readable")
   105	    ok = satisfies(installed, spec["version"], spec["policy"])
   106	    detail = "" if ok else f"installed {installed} does not satisfy {spec['policy']} {spec['version']}"
   107	    extra: dict = {}
   108	    for f in spec.get("files", []):                                  # pinned data files (whisper model)
   109	        matches = sorted(glob.glob(os.path.expanduser(f["glob"])))
   110	        if not matches:
   111	            ok, detail = False, f"{f['name']}: file not found ({f['glob']})"
   112	            extra[f["name"]] = {"found": False}
   113	            continue
   114	        p = Path(matches[0])
   115	        size = p.stat().st_size
   116	        entry = {"found": True, "bytes": size, "bytes_ok": size == f["bytes"]}
   117	        if f.get("sha256"):
   118	            entry["sha256_ok"] = sha256_file(p) == f["sha256"]
   119	        extra[f["name"]] = entry
   120	        if not entry["bytes_ok"] or entry.get("sha256_ok") is False:
   121	            ok, detail = False, f"{f['name']}: size or SHA-256 differs from the pin"
   122	    return ToolCheck(name, spec["version"], spec["policy"], installed, ok, detail, extra)
   123	
   124	
   125	def check_all(root: Path | None = None, only: list[str] | None = None) -> list[ToolCheck]:
   126	    lock = load_lock(root)
   127	    out = []
   128	    for name, spec in lock["tools"].items():
   129	        if only and name not in only:
   130	            continue
   131	        out.append(check_tool(name, spec))
   132	    return out

exec
/bin/zsh -lc "ls -ld assets; rg --files 07-outputs/acceptance-01 -g manifest.json | head -35; cat 07-outputs/acceptance-01/day01/v1/manifest.json | head -60; sed -n '1,70p' README.md; sed -n '1,70p' 02-stack/STACK.md; sed -n '1,70p' bin/engine.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
lrwxr-xr-x@ 1 zero-suminc.  staff  70 Nov 19 02:25 assets -> /Users/zero-suminc./projects/zs-agent-business/marketing-engine/assets
07-outputs/acceptance-01/aeo/manifest.json
07-outputs/acceptance-01/email/manifest.json
07-outputs/acceptance-01/product/manifest.json
07-outputs/acceptance-01/product/v2/manifest.json
07-outputs/acceptance-01/learning/manifest.json
07-outputs/acceptance-01/intel/manifest.json
07-outputs/acceptance-01/day01/v2/manifest.json
07-outputs/acceptance-01/day01/v3/manifest.json
07-outputs/acceptance-01/stills/manifest.json
07-outputs/acceptance-01/day01/v1/manifest.json
07-outputs/acceptance-01/week/manifest.json
{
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
# ZS Agent Business: marketing engine

The marketing and video-production system for ZAB (anchor ticket ZAB-68). It takes ideas and footage
and turns them into approved posts, videos, AEO pages and emails. A person approves every public
post, every send to a real person and every new spend (BRIEF.md §6).

Started 2026-11-19. Spec: `01-plan/SPEC.md`. Done check: `01-plan/RUBRIC.md` (pass mark 98/100).

| Folder | What |
|---|---|
| `00-research/` | Video briefs (`video-briefs/`) and tool research: Mousebot, video stack, distribution, intel, local inventory |
| `01-plan/` | Planner briefs and specs (Fable 5.2, GPT-6.2 Astra), merged `SPEC.md`, `RUBRIC.md`, `WORKLIST.json` |
| `02-stack/` | Tool decisions, model routing per step, install and config notes |
| `03-pipelines/` | Runnable pipelines (scripts and CLIs): research, script, cut, render, package, approve, publish, learn |
| `04-agents/` | Agent roles, prompts, skills and schedules |
| `05-brand/` | Voice, visual system, motion tokens, caption styles |
| `06-templates/` | HyperFrames compositions, cover and carousel templates, email and AEO page templates |
| `07-outputs/` | Real example outputs, one folder per run, each with `manifest.json` (inputs, models, job IDs, rights line) |
| `08-audit/` | Multi-model audits, rubric scores, fixes |
| `assets/` | Large media (git-ignored): `raw/`, `generated/`, `renders/`, `stills/`, `audio/`. Index: `assets/INDEX.json` |

Large media stays out of git (ZAB-97 decision: raw footage lives on Devin's drive). Every asset in
`07-outputs/` and `assets/` has an entry in an index with its source, licence and job IDs.

## Index of assets

`assets/INDEX.json` lists every asset by ID and SHA-256, with source, licence and rights note. The
tracked copy is `data/assets.jsonl` (the index file lives in git-ignored shared storage and is
rebuilt from it). `bin/engine assets register|rebuild|verify|find`. Anything in `07-outputs/` is
also listed in its run's `manifest.json`.

## Command line

    bin/engine --help            every built-in and every folder under 03-pipelines
    bin/engine doctor            versions vs 02-stack/versions.lock.json, tone-map, golden diff, data health
    bin/engine test              unit tests of _lib and every pipeline
    bin/engine pipelines lint    each pipeline has cli.py (SUMMARY, register) and PIPELINE.md

Built-ins (from `03-pipelines/_lib/builtin_cli.py`): `db` (rebuild, verify, schema, scan, repair),
`data` (init, append, read, counts), `manifest verify`, `models` (list, audit, call), `assets`,
`budget` (show, check), `scan secrets`, `pipelines`, `test`.

### Pipeline contract

A pipeline is a folder `03-pipelines/<name>/` with:

- `cli.py`: a module-level `SUMMARY = "one line"` and `register(parser)`. `register` adds
  arguments and calls `parser.set_defaults(func=fn)` where `fn(args) -> int` is the exit code.
  `bin/engine` imports it only when that subcommand runs.
- `PIPELINE.md`: one table with columns step, tool, inputs, output, owner, approval.
- `tests/` (optional): `unittest` modules, picked up by `bin/engine test`.

Shared code is `03-pipelines/_lib/`: `data` (Store), `db`, `manifest`, `models`, `runlog`, `budget`,
`assets`, `atomic`, `hashing`, `secrets_scan`, `versions`, `schema`, `paths`. A pipeline imports
it with `from _lib import ...`.

## Data rules

- JSONL files in `data/` are the record, one file per table (24 tables, `data/schema.json`).
  `data/engine.sqlite` is a disposable index: delete it and run `bin/engine db rebuild`.
- One writer at a time (`data/.writer.lock`). Each row is one append plus fsync. A torn last
  record moves to `data/_quarantine/`. A repeated idempotency key writes once.
- Rehearsal rows go in `data/_rehearsal/` and never count in live totals.
- A correction is a new row with `supersedes`. Nothing is edited in place.
- Every run writes `manifest.json` (inputs and outputs with SHA-256, models, prompt versions, tool
  versions, Higgsfield jobs, `ai_generated`, rights block). `bin/engine manifest verify <path>`
  re-hashes everything and fails on one changed byte.
- Models are called only through `_lib/models.py`: subscription CLIs or loopback proxies. The
  billed hosts `api.anthropic.com` and `api.openai.com` are refused. `bin/engine models audit`
  checks every logged call.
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
"""engine: the one command line of the marketing engine.

Subcommands come from two places
  * built-ins from 03-pipelines/_lib/builtin_cli.py (db, data, manifest, models, assets, budget, scan,
    pipelines, test);
  * one subcommand per folder under 03-pipelines/ (not starting with `_` or `.`). A pipeline's
    03-pipelines/<name>/cli.py has a module-level `SUMMARY = "one line"` and `register(parser)`, which
    adds arguments and calls `parser.set_defaults(func=fn)` where `fn(args) -> int`.

The module is imported only for the subcommand that runs, so `engine --help` stays fast and a broken
pipeline cannot break the others. A pipeline folder without a cli.py still shows up in --help.
"""
from __future__ import annotations

import argparse
import ast
import importlib.util
import sys
from pathlib import Path

if sys.version_info < (3, 12):
    sys.exit("engine needs Python 3.12 or newer (run bin/engine, which uses uv)")

ROOT = Path(__file__).resolve().parents[1]
PIPELINES = ROOT / "03-pipelines"
sys.path.insert(0, str(PIPELINES))

from _lib import builtin_cli  # noqa: E402


def discover() -> dict[str, dict]:
    """name -> {summary, cli (Path or None)} for every pipeline folder."""
    found: dict[str, dict] = {}
    if not PIPELINES.is_dir():
        return found
    for d in sorted(PIPELINES.iterdir()):
        if not d.is_dir() or d.name.startswith(("_", ".")):
            continue
        cli = d / "cli.py"
        summary = "(no cli.py yet)"
        if cli.is_file():
            summary = _read_summary(cli) or "(cli.py has no SUMMARY)"
        found[d.name] = {"summary": summary, "cli": cli if cli.is_file() else None}
    return found


def _read_summary(cli: Path) -> str | None:
    try:
        tree = ast.parse(cli.read_text(encoding="utf-8"))
    except (OSError, SyntaxError):
        return None
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "SUMMARY" for t in node.targets):
            try:
                v = ast.literal_eval(node.value)
            except ValueError:
                return None
            return v if isinstance(v, str) else None
    return None


def _load(name: str, cli: Path):
    spec = importlib.util.spec_from_file_location(f"pipeline_{name.replace('-', '_')}_cli", cli)
    mod = importlib.util.module_from_spec(spec)
    sys.path.insert(0, str(cli.parent))
    spec.loader.exec_module(mod)
    return mod


def _no_cli(args: argparse.Namespace) -> int:

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 03-pipelines/_lib/envsafe.py | sed -n '1,195p'; sed -n '1,80p' 03-pipelines/verify/index.py; command -v python3" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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
"""The offline review index: `O/review.html` and `O/manifest.json`.

One page that lists every example output of acceptance-01 and the evidence behind the score, each by its relative path
and SHA-256, so a reviewer can open it with no network and no server. The page uses no script and no outside file.
`check` reads the page back and proves three things from the bytes: every link resolves to a file, every link's
SHA-256 equals the file's, and every manifest entry is linked.

Phase 1 runs before the checks and lists O only. Phase 2 runs after the score is written and adds the evidence files.
`score.json` is not linked (it holds this index's result); `manifest.json` carries `o_digest`, the digest of O.
"""
from __future__ import annotations

import html
import json
import os
import posixpath
from html.parser import HTMLParser
from pathlib import Path

from _lib.atomic import atomic_write_bytes, atomic_write_json
from _lib.hashing import sha256_bytes, sha256_file, sha256_json

ACCEPT = "acceptance-01"
SKIP_NAMES = {"review.html", "manifest.json", ".DS_Store"}
SKIP_DIRS = {"__pycache__"}
KINDS = {".mp4": "video", ".png": "image", ".jpg": "image", ".html": "page", ".md": "text", ".txt": "text", ".json": "data",
         ".jsonl": "data", ".vtt": "captions", ".eml": "email", ".jsonld": "data", ".xml": "data", ".fp": "data"}
GROUP_ORDER = ["day01", "product", "stills", "week", "calendar", "intel", "aeo", "email", "learning"]


def o_files(O: Path) -> list[Path]:
    out = []
    for dp, dn, fn in os.walk(O):
        dn[:] = sorted(d for d in dn if d not in SKIP_DIRS)
        for f in sorted(fn):
            if f in SKIP_NAMES and Path(dp) == O:
                continue
            if f == ".DS_Store":
                continue
            out.append(Path(dp) / f)
    return out


def a_files(root: Path) -> list[Path]:
    A = root / "08-audit" / ACCEPT
    out = []
    for name in ("scorecard.md", "astra-scorecard.md", "decisions.jsonl"):
        if (A / name).is_file():
            out.append(A / name)
    if (A / "checks").is_dir():
        out += sorted((A / "checks").glob("*.json"))
    for extra in (root / "08-audit" / "findings.jsonl",):
        if extra.is_file():
            out.append(extra)
    return out


def rel_to(O: Path, p: Path) -> str:
    return posixpath.relpath(p.resolve().as_posix(), O.resolve().as_posix())


def entry(O: Path, p: Path) -> dict:
    return {"path": rel_to(O, p), "sha256": sha256_file(p), "bytes": p.stat().st_size,
            "kind": KINDS.get(p.suffix.lower(), "file")}


def o_digest(entries: list[dict]) -> str:
    return sha256_json(sorted((e["path"], e["sha256"]) for e in entries))


def digest_of_outputs(root: Path) -> str:
    """The digest the Astra scorecard and the HG8 second pass compare: O without the index files."""
    O = Path(root) / "07-outputs" / ACCEPT
    return o_digest([entry(O, p) for p in o_files(O)])


def group(path: str) -> str:
    head = path.split("/", 1)[0]
    if head.startswith(".."):
        return "evidence"
/Users/zero-suminc./.local/share/mise/shims/python3

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
codex
The sandbox blocks writes even under `/tmp`. I’ll use in-memory fixtures for the remaining counterexamples and keep the review read-only.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 -B -c 'import sys, importlib.util
print(sys.version)
print(\"pyfakefs:\", importlib.util.find_spec(\"pyfakefs\"))
print(\"pytest:\", importlib.util.find_spec(\"pytest\"))
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
3.12.13 (main, Jun  2 2026, 22:42:28) [Clang 22.1.3 ]
pyfakefs: None
pytest: ModuleSpec(name='pytest', loader=<_frozen_importlib_external.SourceFileLoader object at 0x1015e2a50>, origin='/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/site-packages/pytest/__init__.py', submodule_search_locations=['/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/site-packages/pytest'])

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "cat 03-pipelines/_lib/hashing.py; cat 03-pipelines/_lib/atomic.py; sed -n '70,145p' bin/engine.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
"""SHA-256 helpers and canonical JSON (sorted keys, no spaces, UTF-8)."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any

CHUNK = 1024 * 1024


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: str | Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while chunk := f.read(CHUNK):
            h.update(chunk)
    return h.hexdigest()


def canonical_json(obj: Any) -> bytes:
    """Canonical UTF-8 JSON: the form every digest in this engine is computed over."""
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False,
                      allow_nan=False).encode("utf-8")


def sha256_json(obj: Any) -> str:
    return sha256_bytes(canonical_json(obj))
"""Staged writes: write to a temp file in the same folder, fsync, then rename (SPEC 4.4)."""
from __future__ import annotations

import json
import os
import tempfile
from pathlib import Path
from typing import Any, Callable

from .hashing import sha256_file


class VerifyError(Exception):
    """A staged file failed its decode or checksum check; the destination is untouched."""


def fsync_dir(directory: Path) -> None:
    try:
        fd = os.open(directory, os.O_RDONLY)
    except OSError:
        return
    try:
        os.fsync(fd)
    except OSError:
        pass
    finally:
        os.close(fd)


def atomic_write_bytes(path: str | Path, data: bytes) -> Path:
    dest = Path(path)
    dest.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(prefix=f".{dest.name}.", suffix=".tmp", dir=dest.parent)
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(data)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp, dest)
    except BaseException:
        try:
            os.unlink(tmp)
        except FileNotFoundError:
            pass
        raise
    fsync_dir(dest.parent)
    return dest


def atomic_write_text(path: str | Path, text: str) -> Path:
    return atomic_write_bytes(path, text.encode("utf-8"))


def atomic_write_json(path: str | Path, obj: Any, *, indent: int = 2) -> Path:
    text = json.dumps(obj, indent=indent, sort_keys=True, ensure_ascii=False) + "\n"
    return atomic_write_text(path, text)


def publish(staged: str | Path, dest: str | Path, *, expect_sha256: str | None = None,
            decode: Callable[[Path], None] | None = None) -> Path:
    """Move a staged file into place only after checksum and decode checks pass.

    `decode` raises on a bad file (for example an ffprobe call). On failure the staged file is
    left where it is for inspection and the destination keeps its prior artifact.
    """
    staged_p, dest_p = Path(staged), Path(dest)
    if not staged_p.is_file() or staged_p.stat().st_size == 0:
        raise VerifyError(f"staged file missing or empty: {staged_p}")
    if expect_sha256 is not None and sha256_file(staged_p) != expect_sha256:
        raise VerifyError(f"checksum mismatch for {staged_p}")
    if decode is not None:
        try:
            decode(staged_p)
        except Exception as exc:  # noqa: BLE001 - any decode failure blocks publish
            raise VerifyError(f"decode failed for {staged_p}: {exc}") from exc
    dest_p.parent.mkdir(parents=True, exist_ok=True)
    os.replace(staged_p, dest_p)
    fsync_dir(dest_p.parent)
    return dest_p
def _no_cli(args: argparse.Namespace) -> int:
    print(f"engine {args.cmd}: this pipeline folder has no cli.py yet", file=sys.stderr)
    return 2


def build_parser(selected: str | None) -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(
        prog="engine", description="ZS marketing engine: run pipelines, check the data, verify manifests.",
        epilog="Run `engine <command> --help` for a command's options. Files are the interface: each run "
               "writes a folder with manifest.json; data/*.jsonl is the durable record.")
    ap.add_argument("--root", help="engine root (default: this checkout)")
    sub = ap.add_subparsers(dest="cmd", metavar="<command>", title="commands")
    builtin_cli.register_all(sub)
    pipes = discover()
    for name, info in pipes.items():
        if name in builtin_cli.BUILTIN_NAMES:
            continue
        p = sub.add_parser(name, help=f"[pipeline] {info['summary']}", description=info["summary"])
        p.set_defaults(func=_no_cli)
        if selected == name and info["cli"] is not None:
            mod = _load(name, info["cli"])
            if not hasattr(mod, "register"):
                raise SystemExit(f"{info['cli']} has no register(parser)")
            mod.register(p)
    return ap


def main(argv: list[str] | None = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    selected = next((a for a in argv if not a.startswith("-")), None)
    if "--root" in argv:                          # `--root X` consumes its value
        i = argv.index("--root")
        rest = argv[:i] + argv[i + 2:]
        selected = next((a for a in rest if not a.startswith("-")), None)
        import os
        os.environ["ZS_ENGINE_ROOT"] = argv[i + 1]
    ap = build_parser(selected)
    args = ap.parse_args(argv)
    fn = getattr(args, "func", None)
    if fn is None:
        ap.print_help()
        return 0
    rc = fn(args)
    return 0 if rc is None else int(rc)


if __name__ == "__main__":
    sys.exit(main())

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 -B -c 'import sys, json, io, os, fnmatch, copy, importlib.util
from pathlib import Path
from unittest.mock import patch
from contextlib import ExitStack
from types import SimpleNamespace
sys.dont_write_bytecode = True
ROOT=Path.cwd()
sys.path.insert(0,str(ROOT/\"03-pipelines\"))
from verify.ctx import Ctx, Cmd, Shared
from verify import checklib, index as idx
from _lib import manifest, assets
from _lib.hashing import sha256_bytes, sha256_json
def load(name):
    s=importlib.util.spec_from_file_location(name, ROOT/\"08-audit/checks\"/(name+\".py\"))
    m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
A1,A2,A3,A4=[load(x) for x in (\"A1\",\"A2\",\"A3\",\"A4\")]
class VFS:
    def __init__(self):
        self.root=Path(\"/tmp/gate-code-memory\")
        self.files={}; self.dirs={str(self.root)}; self.writes=[]; self.commands=[]
    def norm(self,p): return os.path.abspath(str(p))
    def put(self,p,b):
        p=self.norm(p); self.files[p]=b.encode() if isinstance(b,str) else b
        q=Path(p).parent
        while str(q).startswith(str(self.root)):
            self.dirs.add(str(q)); q=q.parent
    def doc(self,p,d): self.put(p,json.dumps(d))
    def is_file(self,p): return self.norm(p) in self.files
    def exists(self,p): return self.is_file(p) or self.norm(p) in self.dirs
    def read_bytes(self,p): return self.files[self.norm(p)]
    def read_text(self,p,*a,**k): return self.read_bytes(p).decode(k.get(\"encoding\",\"utf-8\"), errors=k.get(\"errors\",\"strict\"))
    def write_bytes(self,p,data): self.writes.append(self.norm(p)); self.put(p,data); return len(data)
    def rglob(self,p,pattern):
        return (Path(k) for k in self.files if k.startswith(self.norm(p)+\"/\") and fnmatch.fnmatch(Path(k).name,pattern))
    def cp(self,src,dst,**kwargs):
        src,dst=self.norm(src),self.norm(dst)
        self.dirs.add(dst)
        for k,b in list(self.files.items()):
            if k.startswith(src+\"/\") and not k.endswith(\".mp4\"):
                self.put(dst+k[len(src):],b)
        return Path(dst)
    def files_o(self,O):
        O=self.norm(O)
        return sorted(Path(k) for k in self.files if k.startswith(O+\"/\") and k not in (O+\"/manifest.json\",O+\"/review.html\"))
    def index(self):
        O=self.root/\"07-outputs/acceptance-01\"; fs=[idx.entry(O,p) for p in self.files_o(O)]
        digest=idx.o_digest(fs)
        self.doc(O/\"manifest.json\",{\"files\":fs,\"evidence\":[],\"o_digest\":digest})
        self.put(O/\"review.html\",idx.render(O,fs,[],digest,None,[]))
    def patches(self):
        stack=ExitStack()
        originals={n:getattr(Path,n) for n in (\"is_file\",\"exists\",\"is_dir\",\"read_bytes\",\"read_text\",\"write_bytes\",\"rglob\",\"stat\")}
        def inside(p): return self.norm(p).startswith(str(self.root))
        methods={
            \"is_file\": lambda p: self.is_file(p),
            \"exists\": lambda p: self.exists(p),
            \"is_dir\": lambda p: self.norm(p) in self.dirs,
            \"read_bytes\": lambda p: self.read_bytes(p),
            \"read_text\": lambda p,*a,**k:self.read_text(p,*a,**k),
            \"write_bytes\": lambda p,b:self.write_bytes(p,b),
            \"rglob\":lambda p,pat:self.rglob(p,pat),
            \"stat\":lambda p,*a,**k:SimpleNamespace(st_size=len(self.read_bytes(p))),
        }
        for name,fun in methods.items():
            old=originals[name]
            def wrapper(p,*a,_fun=fun,_old=old,**k):
                return _fun(p,*a,**k) if inside(p) else _old(p,*a,**k)
            stack.enter_context(patch.object(Path,name,wrapper))
        def shafile(p): return sha256_bytes(self.read_bytes(p))
        for module in (A3,A4,manifest,assets,idx):
            stack.enter_context(patch.object(module,\"sha256_file\",shafile))
        stack.enter_context(patch.object(idx,\"o_files\",self.files_o))
        stack.enter_context(patch.object(A3.shutil,\"copytree\",self.cp))
        stack.enter_context(patch.object(checklib,\"tempdir\",lambda prefix: self.root/\"clone\"))
        stack.enter_context(patch.object(checklib,\"rmtree\",lambda p: None))
        return stack
class TestCtx(Ctx):
    def __init__(self,fs,rid):
        self.fs=fs; super().__init__(SimpleNamespace(root=fs.root),rid)
    def sha(self,p):
        p=self.path(p); return sha256_bytes(self.fs.read_bytes(p)) if self.fs.is_file(p) else None
    def engine(self,*args,**kw):
        self.fs.commands.append(args)
        if args[:2]==(\"manifest\",\"verify\"):
            rep=manifest.verify(args[2]).as_dict(); return Cmd(list(args),0 if rep[\"ok\"] else 1,json.dumps(rep),0)
        if args==(\"assets\",\"verify\"):
            rep=assets.verify_index(self.root); return Cmd(list(args),0 if rep[\"ok\"] else 1,json.dumps(rep),0)
        raise AssertionError(args)
    def sh(self,argv,**kw):
        if \"manifest\" in argv:
            return self.engine(*argv[argv.index(\"manifest\"):])
        if argv[:2]==[\"git\",\"check-ignore\"]:
            p=argv[-1]
            rules=self.text(\".gitignore\").splitlines()
            ok=any(not r.startswith(\"#\") and (r==p or (\"anchors-private\" in r and \"anchors-private\" in p)) for r in rules)
            return Cmd(argv,0 if ok else 1,\"\",0)
        raise AssertionError(argv)
def a3fixture(n=8,per=13):
    fs=VFS(); O=fs.root/\"07-outputs/acceptance-01\"
    for i in range(n):
        d=O/f\"pack{i:02d}\"; outs=[]
        for j in range(per):
            p=d/f\"f{j:02d}.txt\"; fs.put(p,f\"file {i} {j}\")
            outs.append({\"path\":p.name,\"sha256\":sha256_bytes(fs.read_bytes(p))})
        m={\"run_id\":f\"run{i}\",\"pipeline\":\"test\",\"inputs\":[],\"outputs\":outs,\"models\":[],\"prompt_versions\":{},\"tools\":{},\"higgsfield\":[],\"ai_generated\":False,
           \"rights\":{\"inputs\":[\"owned\"],\"source\":\"owned\",\"licence\":\"owned\",\"scope\":\"internal\",\"ai_disclosure\":\"none\"}}
        m[\"content_digest\"]=sha256_json(m)
        fs.doc(d/\"manifest.json\",m)
    return fs
def change(fs,i,fn):
    p=fs.root/f\"07-outputs/acceptance-01/pack{i:02d}/manifest.json\"
    m=json.loads(fs.read_text(p)); fn(m); m.pop(\"content_digest\",None); m[\"content_digest\"]=sha256_json(m); fs.doc(p,m)
def run3(label,fs):
    with fs.patches():
        fs.index(); r=A3.run(TestCtx(fs,\"A3\"))
        print(label,json.dumps({\"passed\":r[\"passed\"],\"failed_parts\":[p[\"name\"] for p in r[\"parts\"] if not p[\"ok\"]]}))
    return fs
run3(\"A3 valid baseline\",a3fixture())
fs=a3fixture(); fs.put(fs.root/\"07-outputs/acceptance-01/unmanifested/output.txt\",\"new run without manifest\")
run3(\"A3 unmanifested extra run\",fs)
run3(\"A3 valid 2 packs 4 listed files\",a3fixture(2,2))
fs=a3fixture(41,3); change(fs,40,lambda m:m.update(rights={}))
with fs.patches():
    p=fs.root/\"07-outputs/acceptance-01/pack40/manifest.json\"; print(\"A3 manifest41 direct validation\",manifest.verify(p).as_dict())
run3(\"A3 invalid rights at manifest41\",fs)
fs=a3fixture(41,3); change(fs,40,lambda m:m.update(inputs=[{\"path\":\"missing.txt\",\"sha256\":\"0\"*64}]))
run3(\"A3 missing input at manifest41\",fs)
fs=a3fixture(); outside=fs.root/\"original-evidence.txt\"; fs.put(outside,\"ORIGINAL\")
change(fs,0,lambda m:m[\"outputs\"].insert(0,{\"path\":str(outside),\"sha256\":sha256_bytes(fs.read_bytes(outside))}))
run3(\"A3 external output victim\",fs)
print(\"A3 original evidence after run\",fs.read_bytes(outside),\"write target outside clone\",str(outside) in fs.writes)
fs=a3fixture()
def addmovie(m):
    p=fs.root/\"07-outputs/acceptance-01/pack00/f00.txt.mp4\"; fs.put(p,b\"video\")
    m[\"outputs\"].append({\"path\":p.name,\"sha256\":sha256_bytes(b\"video\")})
change(fs,0,addmovie)
run3(\"A3 copied pack without mp4 baseline\",fs)
with fs.patches():
    p=fs.root/\"clone/pack/manifest.json\"
    print(\"A3 copy verify problems (includes omitted movie)\",manifest.verify(p).problems)
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 151ms:
A3 valid baseline {"passed": false, "failed_parts": ["engine manifest verify 07-outputs/acceptance-01/pack00/manifest.json", "a file edited after the run fails the manifest and is named", "O/manifest.json and review.html: every link resolves by relative path and SHA-256"]}
A3 unmanifested extra run {"passed": false, "failed_parts": ["engine manifest verify 07-outputs/acceptance-01/pack00/manifest.json", "a file edited after the run fails the manifest and is named", "O/manifest.json and review.html: every link resolves by relative path and SHA-256"]}
A3 valid 2 packs 4 listed files {"passed": false, "failed_parts": ["run manifests found", "re-hashing 4 listed files matches", "engine manifest verify 07-outputs/acceptance-01/pack00/manifest.json", "a file edited after the run fails the manifest and is named", "O/manifest.json and review.html: every link resolves by relative path and SHA-256"]}
A3 manifest41 direct validation {'ok': False, 'checked': 3, 'problems': [{'kind': 'rights', 'problem': "rights line is missing ['inputs', 'source', 'licence', 'scope', 'ai_disclosure']"}, {'kind': 'outputs', 'path': 'f00.txt', 'problem': 'file missing'}, {'kind': 'outputs', 'path': 'f01.txt', 'problem': 'file missing'}, {'kind': 'outputs', 'path': 'f02.txt', 'problem': 'file missing'}]}
A3 invalid rights at manifest41 {"passed": false, "failed_parts": ["engine manifest verify 07-outputs/acceptance-01/pack00/manifest.json", "a file edited after the run fails the manifest and is named", "O/manifest.json and review.html: every link resolves by relative path and SHA-256"]}
A3 missing input at manifest41 {"passed": false, "failed_parts": ["engine manifest verify 07-outputs/acceptance-01/pack00/manifest.json", "a file edited after the run fails the manifest and is named", "O/manifest.json and review.html: every link resolves by relative path and SHA-256"]}
A3 external output victim {"passed": false, "failed_parts": ["engine manifest verify 07-outputs/acceptance-01/pack00/manifest.json", "a file edited after the run fails the manifest and is named", "O/manifest.json and review.html: every link resolves by relative path and SHA-256"]}
A3 original evidence after run b'ORIGINAL ' write target outside clone True
A3 copied pack without mp4 baseline {"passed": false, "failed_parts": ["engine manifest verify 07-outputs/acceptance-01/pack00/manifest.json", "a file edited after the run fails the manifest and is named", "O/manifest.json and review.html: every link resolves by relative path and SHA-256"]}
A3 copy verify problems (includes omitted movie) [{'kind': 'outputs', 'path': 'f00.txt', 'problem': 'file missing'}, {'kind': 'outputs', 'path': 'f01.txt', 'problem': 'file missing'}, {'kind': 'outputs', 'path': 'f02.txt', 'problem': 'file missing'}, {'kind': 'outputs', 'path': 'f03.txt', 'problem': 'file missing'}, {'kind': 'outputs', 'path': 'f04.txt', 'problem': 'file missing'}, {'kind': 'outputs', 'path': 'f05.txt', 'problem': 'file missing'}, {'kind': 'outputs', 'path': 'f06.txt', 'problem': 'file missing'}, {'kind': 'outputs', 'path': 'f07.txt', 'problem': 'file missing'}, {'kind': 'outputs', 'path': 'f08.txt', 'problem': 'file missing'}, {'kind': 'outputs', 'path': 'f09.txt', 'problem': 'file missing'}, {'kind': 'outputs', 'path': 'f10.txt', 'problem': 'file missing'}, {'kind': 'outputs', 'path': 'f11.txt', 'problem': 'file missing'}, {'kind': 'outputs', 'path': 'f12.txt', 'problem': 'file missing'}, {'kind': 'outputs', 'path': 'f00.txt.mp4', 'problem': 'file missing'}]

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 -B -c 'import sys, json, io, os, fnmatch, copy, importlib.util
from pathlib import Path
from unittest.mock import patch
from contextlib import ExitStack
from types import SimpleNamespace
sys.dont_write_bytecode = True
ROOT=Path.cwd()
sys.path.insert(0,str(ROOT/\"03-pipelines\"))
from verify.ctx import Ctx, Cmd, Shared
from verify import checklib, index as idx
from _lib import manifest, assets
from _lib.hashing import sha256_bytes, sha256_json
def load(name):
    s=importlib.util.spec_from_file_location(name, ROOT/\"08-audit/checks\"/(name+\".py\"))
    m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
A1,A2,A3,A4=[load(x) for x in (\"A1\",\"A2\",\"A3\",\"A4\")]
class VFS:
    def __init__(self):
        self.root=Path(\"/tmp/gate-code-memory\").resolve()
        self.files={}; self.dirs={str(self.root)}; self.writes=[]; self.commands=[]
    def norm(self,p): return os.path.abspath(str(p))
    def put(self,p,b):
        p=self.norm(p); self.files[p]=b.encode() if isinstance(b,str) else b
        q=Path(p).parent
        while str(q).startswith(str(self.root)):
            self.dirs.add(str(q)); q=q.parent
    def doc(self,p,d): self.put(p,json.dumps(d))
    def is_file(self,p): return self.norm(p) in self.files
    def exists(self,p): return self.is_file(p) or self.norm(p) in self.dirs
    def read_bytes(self,p): return self.files[self.norm(p)]
    def read_text(self,p,*a,**k): return self.read_bytes(p).decode(k.get(\"encoding\",\"utf-8\"), errors=k.get(\"errors\",\"strict\"))
    def write_bytes(self,p,data): self.writes.append(self.norm(p)); self.put(p,data); return len(data)
    def rglob(self,p,pattern):
        return (Path(k) for k in self.files if k.startswith(self.norm(p)+\"/\") and fnmatch.fnmatch(Path(k).name,pattern))
    def cp(self,src,dst,**kwargs):
        src,dst=self.norm(src),self.norm(dst)
        self.dirs.add(dst)
        for k,b in list(self.files.items()):
            if k.startswith(src+\"/\") and not k.endswith(\".mp4\"):
                self.put(dst+k[len(src):],b)
        return Path(dst)
    def files_o(self,O):
        O=self.norm(O)
        return sorted(Path(k) for k in self.files if k.startswith(O+\"/\") and k not in (O+\"/manifest.json\",O+\"/review.html\"))
    def index(self):
        O=self.root/\"07-outputs/acceptance-01\"; fs=[idx.entry(O,p) for p in self.files_o(O)]
        digest=idx.o_digest(fs)
        self.doc(O/\"manifest.json\",{\"files\":fs,\"evidence\":[],\"o_digest\":digest})
        self.put(O/\"review.html\",idx.render(O,fs,[],digest,None,[]))
    def patches(self):
        stack=ExitStack()
        originals={n:getattr(Path,n) for n in (\"is_file\",\"exists\",\"is_dir\",\"read_bytes\",\"read_text\",\"write_bytes\",\"rglob\",\"stat\")}
        def inside(p): return self.norm(p).startswith(str(self.root))
        methods={
            \"is_file\": lambda p: self.is_file(p),
            \"exists\": lambda p: self.exists(p),
            \"is_dir\": lambda p: self.norm(p) in self.dirs,
            \"read_bytes\": lambda p: self.read_bytes(p),
            \"read_text\": lambda p,*a,**k:self.read_text(p,*a,**k),
            \"write_bytes\": lambda p,b:self.write_bytes(p,b),
            \"rglob\":lambda p,pat:self.rglob(p,pat),
            \"stat\":lambda p,*a,**k:SimpleNamespace(st_size=len(self.read_bytes(p))),
        }
        for name,fun in methods.items():
            old=originals[name]
            def wrapper(p,*a,_fun=fun,_old=old,**k):
                return _fun(p,*a,**k) if inside(p) else _old(p,*a,**k)
            stack.enter_context(patch.object(Path,name,wrapper))
        def shafile(p): return sha256_bytes(self.read_bytes(p))
        for module in (A3,A4,manifest,assets,idx):
            stack.enter_context(patch.object(module,\"sha256_file\",shafile))
        stack.enter_context(patch.object(idx,\"o_files\",self.files_o))
        stack.enter_context(patch.object(A3.shutil,\"copytree\",self.cp))
        stack.enter_context(patch.object(checklib,\"tempdir\",lambda prefix: self.root/\"clone\"))
        stack.enter_context(patch.object(checklib,\"rmtree\",lambda p: None))
        return stack
class TestCtx(Ctx):
    def __init__(self,fs,rid):
        self.fs=fs; super().__init__(SimpleNamespace(root=fs.root),rid)
    def sha(self,p):
        p=self.path(p); return sha256_bytes(self.fs.read_bytes(p)) if self.fs.is_file(p) else None
    def engine(self,*args,**kw):
        self.fs.commands.append(args)
        if args[:2]==(\"manifest\",\"verify\"):
            rep=manifest.verify(args[2]).as_dict(); return Cmd(list(args),0 if rep[\"ok\"] else 1,json.dumps(rep),0)
        if args==(\"assets\",\"verify\"):
            rep=assets.verify_index(self.root); return Cmd(list(args),0 if rep[\"ok\"] else 1,json.dumps(rep),0)
        raise AssertionError(args)
    def sh(self,argv,**kw):
        if \"manifest\" in argv:
            return self.engine(*argv[argv.index(\"manifest\"):])
        if argv[:2]==[\"git\",\"check-ignore\"]:
            p=argv[-1]
            rules=self.text(\".gitignore\").splitlines()
            ok=any(not r.startswith(\"#\") and (r==p or (\"anchors-private\" in r and \"anchors-private\" in p)) for r in rules)
            return Cmd(argv,0 if ok else 1,\"\",0)
        raise AssertionError(argv)
def a3fixture(n=8,per=13):
    fs=VFS(); O=fs.root/\"07-outputs/acceptance-01\"
    for i in range(n):
        d=O/f\"pack{i:02d}\"; outs=[]
        for j in range(per):
            p=d/f\"f{j:02d}.txt\"; fs.put(p,f\"file {i} {j}\")
            outs.append({\"path\":p.name,\"sha256\":sha256_bytes(fs.read_bytes(p))})
        m={\"run_id\":f\"run{i}\",\"pipeline\":\"test\",\"inputs\":[],\"outputs\":outs,\"models\":[],\"prompt_versions\":{},\"tools\":{},\"higgsfield\":[],\"ai_generated\":False,
           \"rights\":{\"inputs\":[\"owned\"],\"source\":\"owned\",\"licence\":\"owned\",\"scope\":\"internal\",\"ai_disclosure\":\"none\"}}
        m[\"content_digest\"]=sha256_json(m)
        fs.doc(d/\"manifest.json\",m)
    return fs
def change(fs,i,fn):
    p=fs.root/f\"07-outputs/acceptance-01/pack{i:02d}/manifest.json\"
    m=json.loads(fs.read_text(p)); fn(m); m.pop(\"content_digest\",None); m[\"content_digest\"]=sha256_json(m); fs.doc(p,m)
def run3(label,fs):
    with fs.patches():
        fs.index(); r=A3.run(TestCtx(fs,\"A3\"))
        print(label,json.dumps({\"passed\":r[\"passed\"],\"failed_parts\":[p[\"name\"] for p in r[\"parts\"] if not p[\"ok\"]]}))
    return fs
run3(\"A3 valid baseline\",a3fixture())
fs=a3fixture(); fs.put(fs.root/\"07-outputs/acceptance-01/unmanifested/output.txt\",\"new run without manifest\")
run3(\"A3 unmanifested extra run\",fs)
run3(\"A3 valid 2 packs 4 listed files\",a3fixture(2,2))
fs=a3fixture(41,3); change(fs,40,lambda m:m.update(rights={}))
with fs.patches():
    p=fs.root/\"07-outputs/acceptance-01/pack40/manifest.json\"; print(\"A3 manifest41 direct validation\",manifest.verify(p).as_dict())
run3(\"A3 invalid rights at manifest41\",fs)
fs=a3fixture(41,3); change(fs,40,lambda m:m.update(inputs=[{\"path\":\"missing.txt\",\"sha256\":\"0\"*64}]))
run3(\"A3 missing input at manifest41\",fs)
fs=a3fixture(); outside=fs.root/\"original-evidence.txt\"; fs.put(outside,\"ORIGINAL\")
change(fs,0,lambda m:m[\"outputs\"].insert(0,{\"path\":str(outside),\"sha256\":sha256_bytes(fs.read_bytes(outside))}))
run3(\"A3 external output victim\",fs)
print(\"A3 original evidence after run\",fs.read_bytes(outside),\"write target outside clone\",str(outside) in fs.writes)
fs=a3fixture()
def addmovie(m):
    p=fs.root/\"07-outputs/acceptance-01/pack00/f00.txt.mp4\"; fs.put(p,b\"video\")
    m[\"outputs\"].append({\"path\":p.name,\"sha256\":sha256_bytes(b\"video\")})
change(fs,0,addmovie)
run3(\"A3 copied pack without mp4 baseline\",fs)
with fs.patches():
    p=fs.root/\"clone/pack/manifest.json\"
    print(\"A3 copy verify problems (includes omitted movie)\",manifest.verify(p).problems)
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 0ms:
Traceback (most recent call last):
  File "<string>", line 118, in <module>
  File "<string>", line 115, in run3
  File "<string>", line 46, in index
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/verify/index.py", line 63, in entry
    return {"path": rel_to(O, p), "sha256": sha256_file(p), "bytes": p.stat().st_size,
                    ^^^^^^^^^^^^
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/verify/index.py", line 59, in rel_to
    return posixpath.relpath(p.resolve().as_posix(), O.resolve().as_posix())
                                                     ^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/pathlib.py", line 1250, in resolve
    p.stat()
  File "<string>", line 67, in wrapper
  File "<string>", line 62, in <lambda>
  File "<string>", line 30, in read_bytes
KeyError: '/private/tmp/gate-code-memory/07-outputs/acceptance-01'

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 -B -c 'import sys, json, io, os, fnmatch, copy, importlib.util
from pathlib import Path
from unittest.mock import patch
from contextlib import ExitStack
from types import SimpleNamespace
sys.dont_write_bytecode = True
ROOT=Path.cwd()
sys.path.insert(0,str(ROOT/\"03-pipelines\"))
from verify.ctx import Ctx, Cmd, Shared
from verify import checklib, index as idx
from _lib import manifest, assets
from _lib.hashing import sha256_bytes, sha256_json
def load(name):
    s=importlib.util.spec_from_file_location(name, ROOT/\"08-audit/checks\"/(name+\".py\"))
    m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
A1,A2,A3,A4=[load(x) for x in (\"A1\",\"A2\",\"A3\",\"A4\")]
class VFS:
    def __init__(self):
        self.root=Path(\"/tmp/gate-code-memory\").resolve()
        self.files={}; self.dirs={str(self.root)}; self.writes=[]; self.commands=[]
    def norm(self,p): return os.path.abspath(str(p))
    def put(self,p,b):
        p=self.norm(p); self.files[p]=b.encode() if isinstance(b,str) else b
        q=Path(p).parent
        while str(q).startswith(str(self.root)):
            self.dirs.add(str(q)); q=q.parent
    def doc(self,p,d): self.put(p,json.dumps(d))
    def is_file(self,p): return self.norm(p) in self.files
    def exists(self,p): return self.is_file(p) or self.norm(p) in self.dirs
    def read_bytes(self,p): return self.files[self.norm(p)]
    def read_text(self,p,*a,**k): return self.read_bytes(p).decode(k.get(\"encoding\",\"utf-8\"), errors=k.get(\"errors\",\"strict\"))
    def write_bytes(self,p,data): self.writes.append(self.norm(p)); self.put(p,data); return len(data)
    def rglob(self,p,pattern):
        return (Path(k) for k in self.files if k.startswith(self.norm(p)+\"/\") and fnmatch.fnmatch(Path(k).name,pattern))
    def cp(self,src,dst,**kwargs):
        src,dst=self.norm(src),self.norm(dst)
        self.dirs.add(dst)
        for k,b in list(self.files.items()):
            if k.startswith(src+\"/\") and not k.endswith(\".mp4\"):
                self.put(dst+k[len(src):],b)
        return Path(dst)
    def files_o(self,O):
        O=self.norm(O)
        return sorted(Path(k) for k in self.files if k.startswith(O+\"/\") and k not in (O+\"/manifest.json\",O+\"/review.html\"))
    def index(self):
        O=self.root/\"07-outputs/acceptance-01\"; fs=[idx.entry(O,p) for p in self.files_o(O)]
        digest=idx.o_digest(fs)
        self.doc(O/\"manifest.json\",{\"files\":fs,\"evidence\":[],\"o_digest\":digest})
        self.put(O/\"review.html\",idx.render(O,fs,[],digest,None,[]))
    def patches(self):
        stack=ExitStack()
        originals={n:getattr(Path,n) for n in (\"is_file\",\"exists\",\"is_dir\",\"read_bytes\",\"read_text\",\"write_bytes\",\"rglob\",\"stat\")}
        def inside(p): return self.norm(p).startswith(str(self.root))
        methods={
            \"is_file\": lambda p: self.is_file(p),
            \"exists\": lambda p: self.exists(p),
            \"is_dir\": lambda p: self.norm(p) in self.dirs,
            \"read_bytes\": lambda p: self.read_bytes(p),
            \"read_text\": lambda p,*a,**k:self.read_text(p,*a,**k),
            \"write_bytes\": lambda p,b:self.write_bytes(p,b),
            \"rglob\":lambda p,pat:self.rglob(p,pat),
            \"stat\":lambda p,*a,**k:SimpleNamespace(st_size=len(self.files.get(self.norm(p),b\"\"))),
        }
        for name,fun in methods.items():
            old=originals[name]
            def wrapper(p,*a,_fun=fun,_old=old,**k):
                return _fun(p,*a,**k) if inside(p) else _old(p,*a,**k)
            stack.enter_context(patch.object(Path,name,wrapper))
        def shafile(p): return sha256_bytes(self.read_bytes(p))
        for module in (A3,A4,manifest,assets,idx):
            stack.enter_context(patch.object(module,\"sha256_file\",shafile))
        stack.enter_context(patch.object(idx,\"o_files\",self.files_o))
        stack.enter_context(patch.object(A3.shutil,\"copytree\",self.cp))
        stack.enter_context(patch.object(checklib,\"tempdir\",lambda prefix: self.root/\"clone\"))
        stack.enter_context(patch.object(checklib,\"rmtree\",lambda p: None))
        return stack
class TestCtx(Ctx):
    def __init__(self,fs,rid):
        self.fs=fs; super().__init__(SimpleNamespace(root=fs.root),rid)
    def sha(self,p):
        p=self.path(p); return sha256_bytes(self.fs.read_bytes(p)) if self.fs.is_file(p) else None
    def engine(self,*args,**kw):
        self.fs.commands.append(args)
        if args[:2]==(\"manifest\",\"verify\"):
            rep=manifest.verify(args[2]).as_dict(); return Cmd(list(args),0 if rep[\"ok\"] else 1,json.dumps(rep),0)
        if args==(\"assets\",\"verify\"):
            rep=assets.verify_index(self.root); return Cmd(list(args),0 if rep[\"ok\"] else 1,json.dumps(rep),0)
        raise AssertionError(args)
    def sh(self,argv,**kw):
        if \"manifest\" in argv:
            return self.engine(*argv[argv.index(\"manifest\"):])
        if argv[:2]==[\"git\",\"check-ignore\"]:
            p=argv[-1]
            rules=self.text(\".gitignore\").splitlines()
            ok=any(not r.startswith(\"#\") and (r==p or (\"anchors-private\" in r and \"anchors-private\" in p)) for r in rules)
            return Cmd(argv,0 if ok else 1,\"\",0)
        raise AssertionError(argv)
def a3fixture(n=8,per=13):
    fs=VFS(); O=fs.root/\"07-outputs/acceptance-01\"
    for i in range(n):
        d=O/f\"pack{i:02d}\"; outs=[]
        for j in range(per):
            p=d/f\"f{j:02d}.txt\"; fs.put(p,f\"file {i} {j}\")
            outs.append({\"path\":p.name,\"sha256\":sha256_bytes(fs.read_bytes(p))})
        m={\"run_id\":f\"run{i}\",\"pipeline\":\"test\",\"inputs\":[],\"outputs\":outs,\"models\":[],\"prompt_versions\":{},\"tools\":{},\"higgsfield\":[],\"ai_generated\":False,
           \"rights\":{\"inputs\":[\"owned\"],\"source\":\"owned\",\"licence\":\"owned\",\"scope\":\"internal\",\"ai_disclosure\":\"none\"}}
        m[\"content_digest\"]=sha256_json(m)
        fs.doc(d/\"manifest.json\",m)
    return fs
def change(fs,i,fn):
    p=fs.root/f\"07-outputs/acceptance-01/pack{i:02d}/manifest.json\"
    m=json.loads(fs.read_text(p)); fn(m); m.pop(\"content_digest\",None); m[\"content_digest\"]=sha256_json(m); fs.doc(p,m)
def run3(label,fs):
    with fs.patches():
        fs.index(); r=A3.run(TestCtx(fs,\"A3\"))
        print(label,json.dumps({\"passed\":r[\"passed\"],\"failed_parts\":[p[\"name\"] for p in r[\"parts\"] if not p[\"ok\"]]}))
    return fs
run3(\"A3 valid baseline\",a3fixture())
fs=a3fixture(); fs.put(fs.root/\"07-outputs/acceptance-01/unmanifested/output.txt\",\"new run without manifest\")
run3(\"A3 unmanifested extra run\",fs)
run3(\"A3 valid 2 packs 4 listed files\",a3fixture(2,2))
fs=a3fixture(41,3); change(fs,40,lambda m:m.update(rights={}))
with fs.patches():
    p=fs.root/\"07-outputs/acceptance-01/pack40/manifest.json\"; print(\"A3 manifest41 direct validation\",manifest.verify(p).as_dict())
run3(\"A3 invalid rights at manifest41\",fs)
fs=a3fixture(41,3); change(fs,40,lambda m:m.update(inputs=[{\"path\":\"missing.txt\",\"sha256\":\"0\"*64}]))
run3(\"A3 missing input at manifest41\",fs)
fs=a3fixture(); outside=fs.root/\"original-evidence.txt\"; fs.put(outside,\"ORIGINAL\")
change(fs,0,lambda m:m[\"outputs\"].insert(0,{\"path\":str(outside),\"sha256\":sha256_bytes(fs.read_bytes(outside))}))
run3(\"A3 external output victim\",fs)
print(\"A3 original evidence after run\",fs.read_bytes(outside),\"write target outside clone\",str(outside) in fs.writes)
fs=a3fixture()
def addmovie(m):
    p=fs.root/\"07-outputs/acceptance-01/pack00/f00.txt.mp4\"; fs.put(p,b\"video\")
    m[\"outputs\"].append({\"path\":p.name,\"sha256\":sha256_bytes(b\"video\")})
change(fs,0,addmovie)
run3(\"A3 copied pack without mp4 baseline\",fs)
with fs.patches():
    p=fs.root/\"clone/pack/manifest.json\"
    print(\"A3 copy verify problems (includes omitted movie)\",manifest.verify(p).problems)
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 133ms:
A3 valid baseline {"passed": true, "failed_parts": []}
A3 unmanifested extra run {"passed": true, "failed_parts": []}
A3 valid 2 packs 4 listed files {"passed": false, "failed_parts": ["run manifests found", "re-hashing 4 listed files matches"]}
A3 manifest41 direct validation {'ok': False, 'checked': 3, 'problems': [{'kind': 'rights', 'problem': "rights line is missing ['inputs', 'source', 'licence', 'scope', 'ai_disclosure']"}]}
A3 invalid rights at manifest41 {"passed": true, "failed_parts": []}
A3 missing input at manifest41 {"passed": true, "failed_parts": []}
A3 external output victim {"passed": true, "failed_parts": []}
A3 original evidence after run b'ORIGINAL ' write target outside clone True
A3 copied pack without mp4 baseline {"passed": true, "failed_parts": []}
A3 copy verify problems (includes omitted movie) [{'kind': 'outputs', 'path': 'f00.txt', 'problem': 'sha256 mismatch', 'expected': '580219f4fb69b6a912e00b9256ebefe1c69000aeb5a3ca9e418a1d9038f7a2a9', 'actual': '3ec0f7663b324a38bcbd382795511b92534881cf7e58804dc068456508e9f155'}, {'kind': 'outputs', 'path': 'f00.txt.mp4', 'problem': 'file missing'}]

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 -B -c 'import sys, json, io, os, fnmatch, copy, importlib.util
from pathlib import Path
from unittest.mock import patch
from contextlib import ExitStack
from types import SimpleNamespace
sys.dont_write_bytecode = True
ROOT=Path.cwd()
sys.path.insert(0,str(ROOT/\"03-pipelines\"))
from verify.ctx import Ctx, Cmd, Shared
from verify import checklib, index as idx
from _lib import manifest, assets
from _lib.hashing import sha256_bytes, sha256_json
def load(name):
    s=importlib.util.spec_from_file_location(name, ROOT/\"08-audit/checks\"/(name+\".py\"))
    m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
A1,A2,A3,A4=[load(x) for x in (\"A1\",\"A2\",\"A3\",\"A4\")]
class VFS:
    def __init__(self):
        self.root=Path(\"/tmp/gate-code-memory\").resolve()
        self.files={}; self.dirs={str(self.root)}; self.writes=[]; self.commands=[]
    def norm(self,p): return os.path.abspath(str(p))
    def put(self,p,b):
        p=self.norm(p); self.files[p]=b.encode() if isinstance(b,str) else b
        q=Path(p).parent
        while str(q).startswith(str(self.root)):
            self.dirs.add(str(q)); q=q.parent
    def doc(self,p,d): self.put(p,json.dumps(d))
    def is_file(self,p): return self.norm(p) in self.files
    def exists(self,p): return self.is_file(p) or self.norm(p) in self.dirs
    def read_bytes(self,p): return self.files[self.norm(p)]
    def read_text(self,p,*a,**k): return self.read_bytes(p).decode(k.get(\"encoding\",\"utf-8\"), errors=k.get(\"errors\",\"strict\"))
    def write_bytes(self,p,data): self.writes.append(self.norm(p)); self.put(p,data); return len(data)
    def rglob(self,p,pattern):
        return (Path(k) for k in self.files if k.startswith(self.norm(p)+\"/\") and fnmatch.fnmatch(Path(k).name,pattern))
    def cp(self,src,dst,**kwargs):
        src,dst=self.norm(src),self.norm(dst)
        self.dirs.add(dst)
        for k,b in list(self.files.items()):
            if k.startswith(src+\"/\") and not k.endswith(\".mp4\"):
                self.put(dst+k[len(src):],b)
        return Path(dst)
    def files_o(self,O):
        O=self.norm(O)
        return sorted(Path(k) for k in self.files if k.startswith(O+\"/\") and k not in (O+\"/manifest.json\",O+\"/review.html\"))
    def index(self):
        O=self.root/\"07-outputs/acceptance-01\"; fs=[idx.entry(O,p) for p in self.files_o(O)]
        digest=idx.o_digest(fs)
        self.doc(O/\"manifest.json\",{\"files\":fs,\"evidence\":[],\"o_digest\":digest})
        self.put(O/\"review.html\",idx.render(O,fs,[],digest,None,[]))
    def patches(self):
        stack=ExitStack()
        originals={n:getattr(Path,n) for n in (\"is_file\",\"exists\",\"is_dir\",\"read_bytes\",\"read_text\",\"write_bytes\",\"rglob\",\"stat\")}
        def inside(p): return self.norm(p).startswith(str(self.root))
        methods={
            \"is_file\": lambda p: self.is_file(p),
            \"exists\": lambda p: self.exists(p),
            \"is_dir\": lambda p: self.norm(p) in self.dirs,
            \"read_bytes\": lambda p: self.read_bytes(p),
            \"read_text\": lambda p,*a,**k:self.read_text(p,*a,**k),
            \"write_bytes\": lambda p,b:self.write_bytes(p,b),
            \"rglob\":lambda p,pat:self.rglob(p,pat),
            \"stat\":lambda p,*a,**k:SimpleNamespace(st_size=len(self.files.get(self.norm(p),b\"\"))),
        }
        for name,fun in methods.items():
            old=originals[name]
            def wrapper(p,*a,_fun=fun,_old=old,**k):
                return _fun(p,*a,**k) if inside(p) else _old(p,*a,**k)
            stack.enter_context(patch.object(Path,name,wrapper))
        def shafile(p): return sha256_bytes(self.read_bytes(p))
        for module in (A3,A4,manifest,assets,idx):
            stack.enter_context(patch.object(module,\"sha256_file\",shafile))
        stack.enter_context(patch.object(idx,\"o_files\",self.files_o))
        stack.enter_context(patch.object(A3.shutil,\"copytree\",self.cp))
        stack.enter_context(patch.object(checklib,\"tempdir\",lambda prefix: self.root/\"clone\"))
        stack.enter_context(patch.object(checklib,\"rmtree\",lambda p: None))
        return stack
class TestCtx(Ctx):
    def __init__(self,fs,rid):
        self.fs=fs; super().__init__(SimpleNamespace(root=fs.root),rid)
    def sha(self,p):
        p=self.path(p); return sha256_bytes(self.fs.read_bytes(p)) if self.fs.is_file(p) else None
    def engine(self,*args,**kw):
        self.fs.commands.append(args)
        if args[:2]==(\"manifest\",\"verify\"):
            rep=manifest.verify(args[2]).as_dict(); return Cmd(list(args),0 if rep[\"ok\"] else 1,json.dumps(rep),0)
        if args==(\"assets\",\"verify\"):
            rep=assets.verify_index(self.root); return Cmd(list(args),0 if rep[\"ok\"] else 1,json.dumps(rep),0)
        raise AssertionError(args)
    def sh(self,argv,**kw):
        if \"manifest\" in argv:
            return self.engine(*argv[argv.index(\"manifest\"):])
        if argv[:2]==[\"git\",\"check-ignore\"]:
            p=argv[-1]
            rules=self.text(\".gitignore\").splitlines()
            ok=any(not r.startswith(\"#\") and (r==p or (\"anchors-private\" in r and \"anchors-private\" in p)) for r in rules)
            return Cmd(argv,0 if ok else 1,\"\",0)
        raise AssertionError(argv)
def a3fixture(n=8,per=13):
    fs=VFS(); O=fs.root/\"07-outputs/acceptance-01\"
    for i in range(n):
        d=O/f\"pack{i:02d}\"; outs=[]
        for j in range(per):
            p=d/f\"f{j:02d}.txt\"; fs.put(p,f\"file {i} {j}\")
            outs.append({\"path\":p.name,\"sha256\":sha256_bytes(fs.read_bytes(p))})
        m={\"run_id\":f\"run{i}\",\"pipeline\":\"test\",\"inputs\":[],\"outputs\":outs,\"models\":[],\"prompt_versions\":{},\"tools\":{},\"higgsfield\":[],\"ai_generated\":False,
           \"rights\":{\"inputs\":[\"owned\"],\"source\":\"owned\",\"licence\":\"owned\",\"scope\":\"internal\",\"ai_disclosure\":\"none\"}}
        m[\"content_digest\"]=sha256_json(m)
        fs.doc(d/\"manifest.json\",m)
    return fs
def change(fs,i,fn):
    p=fs.root/f\"07-outputs/acceptance-01/pack{i:02d}/manifest.json\"
    m=json.loads(fs.read_text(p)); fn(m); m.pop(\"content_digest\",None); m[\"content_digest\"]=sha256_json(m); fs.doc(p,m)
def run3(label,fs):
    with fs.patches():
        fs.index(); r=A3.run(TestCtx(fs,\"A3\"))
        print(label,json.dumps({\"passed\":r[\"passed\"],\"failed_parts\":[p[\"name\"] for p in r[\"parts\"] if not p[\"ok\"]]}))
    return fs

def a4fixture():
    fs=VFS()
    dirs=[\"02-stack\",\"03-pipelines\",\"04-agents\",\"05-brand\",\"06-templates\",\"07-outputs\",\"08-audit\",\"data\",\"assets\",\"bin\",\"02-stack/launchd\",\"04-agents/judges\",\"08-audit/gate-tests\",\"08-audit/judge-runs\",\"data/_rehearsal\",
          \"04-agents/roles\",\"05-brand/references\",\"06-templates/video/daily-v1\",\"06-templates/video/product-v1\",\"06-templates/motion/a\",\"06-templates/stills/carousel-v1\",\"06-templates/stills/cover-v1\",\"06-templates/email\",\"06-templates/aeo\",\"06-templates/review\",\"06-templates/dashboard\",\"assets/raw\",\"assets/generated\",\"assets/renders\",\"assets/stills\",\"assets/audio\"]
    fs.dirs.update(str(fs.root/x) for x in dirs)
    for x in [\"02-stack/budget.json\",\"05-brand/brand.json\",\"05-brand/people.json\",\"05-brand/safe-zones.json\",\"05-brand/voice.md\",\"05-brand/claims.md\",\"05-brand/lexicon.txt\",\"02-stack/platform-apps.md\",\"04-agents/niche.md\",\"data/inbox.txt\",\"bin/engine\"]:
        fs.put(fs.root/x,\"{}\")
    fs.put(fs.root/\"02-stack/STACK.md\",(ROOT/\"02-stack/STACK.md\").read_text())
    fs.put(fs.root/\"04-agents/ROUTING.md\",(ROOT/\"04-agents/ROUTING.md\").read_text())
    fs.put(fs.root/\"04-agents/routing.json\",(ROOT/\"04-agents/routing.json\").read_text())
    fs.put(fs.root/\"02-stack/versions.lock.json\",(ROOT/\"02-stack/versions.lock.json\").read_text())
    fs.put(fs.root/\"assets/generated/a.png\",b\"PNG DATA\")
    asset={\"id\":\"asset-a\",\"path\":\"assets/generated/a.png\",\"sha256\":sha256_bytes(b\"PNG DATA\")}
    fs.doc(fs.root/\"assets/INDEX.json\",{\"assets\":[asset]})
    fs.put(fs.root/\"README.md\",\"07-outputs 08-audit verify\\n\"+json.dumps(asset))
    fs.put(fs.root/\".gitignore\",\"data/engine.sqlite\\nassets/raw/\\nassets/renders/\\n04-agents/judges/*/anchors-private/\\n\")
    return fs
def run4(label,fs):
    with fs.patches():
        r=A4.run(TestCtx(fs,\"A4\"))
        print(label,json.dumps({\"passed\":r[\"passed\"],\"failed_parts\":[p[\"name\"] for p in r[\"parts\"] if not p[\"ok\"]]}))
run4(\"A4 valid baseline\",a4fixture())
fs=a4fixture(); fs.dirs.remove(str(fs.root/\"06-templates/video/daily-v1\"))
run4(\"A4 missing SPEC template folder\",fs)
fs=a4fixture(); fs.put(fs.root/\"README.md\",\"07-outputs 08-audit verify\")
run4(\"A4 README without any asset index\",fs)
fs=a4fixture(); fs.put(fs.root/\"assets/generated/orphan.png\",b\"UNINDEXED\")
run4(\"A4 unindexed asset present\",fs)
fs=a4fixture(); doc=json.loads(fs.read_text(fs.root/\"assets/INDEX.json\")); doc[\"assets\"].append({\"id\":\"missing\",\"path\":\"assets/generated/gone.png\",\"sha256\":\"0\"*64}); fs.doc(fs.root/\"assets/INDEX.json\",doc)
run4(\"A4 indexed asset missing\",fs)
fs=a4fixture(); fs.put(fs.root/\"04-agents/ROUTING.md\",\"fallback\")
tools=json.loads(fs.read_text(fs.root/\"02-stack/versions.lock.json\"))[\"tools\"]
fs.put(fs.root/\"02-stack/STACK.md\",\" \".join(tools)+\" fallback\")
run4(\"A4 model names absent and no per-tool/model fallbacks\",fs)
fs=a4fixture(); fs.put(fs.root/\".gitignore\",\"data/engine.sqlite\\n# assets/raw/\\n# assets/renders/\\n04-agents/judges/*/anchors-private/\\n\")
run4(\"A4 media ignore patterns commented out\",fs)
lock=json.loads((ROOT/\"02-stack/versions.lock.json\").read_text())
doc={\"ok\":True,\"versions\":{t:{\"installed\":s[\"version\"],\"pin\":s[\"version\"],\"ok\":True} for t,s in lock[\"tools\"].items()},\"tone_map_supported\":\"yes\",\"checks\":[{\"name\":\"hyperframes-golden-diff\",\"status\":\"ok\",\"ssim\":{\"frames\":1},\"detail\":\"claimed pass\"}]}
class A1Ctx:
    def __init__(self): self.calls=[]
    def json(self,*a): return lock
    def engine(self,*a,**kw): self.calls.append(a); return Cmd(list(a),0,json.dumps(doc),0)
    def sh(self,a,**kw):
        self.calls.append(tuple(a))
        return Cmd(a,0,\"ffmpeg version 9.0.2\" if a[0]==\"ffmpeg\" else \"higgsfield 1.2.2\",0)
    def art(self,*a): pass
    all_of=Ctx.all_of
    passed=Ctx.passed
    failed=Ctx.failed
    _result=Ctx._result
cx=A1Ctx(); r=A1.run(cx)
print(\"A1 claimed doctor report without independent HF/whisper/model/CLI probes\",json.dumps({\"passed\":r[\"passed\"],\"commands\":cx.calls}))
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
A4 valid baseline {"passed": true, "failed_parts": []}
A4 missing SPEC template folder {"passed": true, "failed_parts": []}
A4 README without any asset index {"passed": true, "failed_parts": []}
A4 unindexed asset present {"passed": true, "failed_parts": []}
A4 indexed asset missing {"passed": true, "failed_parts": []}
A4 model names absent and no per-tool/model fallbacks {"passed": true, "failed_parts": []}
A4 media ignore patterns commented out {"passed": true, "failed_parts": []}
A1 claimed doctor report without independent HF/whisper/model/CLI probes {"passed": true, "commands": [["doctor", "--json"], ["ffmpeg", "-version"], ["higgsfield", "--version"]]}

codex
The in-memory tests confirmed false passes in A3 and A4. A3 also appends a byte to the original evidence when a manifest output uses an absolute path. I’m finishing the A2 test checks, then hashing the four files.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 -B -c 'import sys, json, io, os, fnmatch, copy, importlib.util
from pathlib import Path
from unittest.mock import patch
from contextlib import ExitStack
from types import SimpleNamespace
sys.dont_write_bytecode = True
ROOT=Path.cwd()
sys.path.insert(0,str(ROOT/\"03-pipelines\"))
from verify.ctx import Ctx, Cmd, Shared
from verify import checklib, index as idx
from _lib import manifest, assets
from _lib.hashing import sha256_bytes, sha256_json
def load(name):
    s=importlib.util.spec_from_file_location(name, ROOT/\"08-audit/checks\"/(name+\".py\"))
    m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
A1,A2,A3,A4=[load(x) for x in (\"A1\",\"A2\",\"A3\",\"A4\")]
class VFS:
    def __init__(self):
        self.root=Path(\"/tmp/gate-code-memory\").resolve()
        self.files={}; self.dirs={str(self.root)}; self.writes=[]; self.commands=[]
    def norm(self,p): return os.path.abspath(str(p))
    def put(self,p,b):
        p=self.norm(p); self.files[p]=b.encode() if isinstance(b,str) else b
        q=Path(p).parent
        while str(q).startswith(str(self.root)):
            self.dirs.add(str(q)); q=q.parent
    def doc(self,p,d): self.put(p,json.dumps(d))
    def is_file(self,p): return self.norm(p) in self.files
    def exists(self,p): return self.is_file(p) or self.norm(p) in self.dirs
    def read_bytes(self,p): return self.files[self.norm(p)]
    def read_text(self,p,*a,**k): return self.read_bytes(p).decode(k.get(\"encoding\",\"utf-8\"), errors=k.get(\"errors\",\"strict\"))
    def write_bytes(self,p,data): self.writes.append(self.norm(p)); self.put(p,data); return len(data)
    def rglob(self,p,pattern):
        return (Path(k) for k in self.files if k.startswith(self.norm(p)+\"/\") and fnmatch.fnmatch(Path(k).name,pattern))
    def cp(self,src,dst,**kwargs):
        src,dst=self.norm(src),self.norm(dst)
        self.dirs.add(dst)
        for k,b in list(self.files.items()):
            if k.startswith(src+\"/\") and not k.endswith(\".mp4\"):
                self.put(dst+k[len(src):],b)
        return Path(dst)
    def files_o(self,O):
        O=self.norm(O)
        return sorted(Path(k) for k in self.files if k.startswith(O+\"/\") and k not in (O+\"/manifest.json\",O+\"/review.html\"))
    def index(self):
        O=self.root/\"07-outputs/acceptance-01\"; fs=[idx.entry(O,p) for p in self.files_o(O)]
        digest=idx.o_digest(fs)
        self.doc(O/\"manifest.json\",{\"files\":fs,\"evidence\":[],\"o_digest\":digest})
        self.put(O/\"review.html\",idx.render(O,fs,[],digest,None,[]))
    def patches(self):
        stack=ExitStack()
        originals={n:getattr(Path,n) for n in (\"is_file\",\"exists\",\"is_dir\",\"read_bytes\",\"read_text\",\"write_bytes\",\"rglob\",\"stat\")}
        def inside(p): return self.norm(p).startswith(str(self.root))
        methods={
            \"is_file\": lambda p: self.is_file(p),
            \"exists\": lambda p: self.exists(p),
            \"is_dir\": lambda p: self.norm(p) in self.dirs,
            \"read_bytes\": lambda p: self.read_bytes(p),
            \"read_text\": lambda p,*a,**k:self.read_text(p,*a,**k),
            \"write_bytes\": lambda p,b:self.write_bytes(p,b),
            \"rglob\":lambda p,pat:self.rglob(p,pat),
            \"stat\":lambda p,*a,**k:SimpleNamespace(st_size=len(self.files.get(self.norm(p),b\"\"))),
        }
        for name,fun in methods.items():
            old=originals[name]
            def wrapper(p,*a,_fun=fun,_old=old,**k):
                return _fun(p,*a,**k) if inside(p) else _old(p,*a,**k)
            stack.enter_context(patch.object(Path,name,wrapper))
        def shafile(p): return sha256_bytes(self.read_bytes(p))
        for module in (A3,A4,manifest,assets,idx):
            stack.enter_context(patch.object(module,\"sha256_file\",shafile))
        stack.enter_context(patch.object(idx,\"o_files\",self.files_o))
        stack.enter_context(patch.object(A3.shutil,\"copytree\",self.cp))
        stack.enter_context(patch.object(checklib,\"tempdir\",lambda prefix: self.root/\"clone\"))
        stack.enter_context(patch.object(checklib,\"rmtree\",lambda p: None))
        return stack
class TestCtx(Ctx):
    def __init__(self,fs,rid):
        self.fs=fs; super().__init__(SimpleNamespace(root=fs.root),rid)
    def sha(self,p):
        p=self.path(p); return sha256_bytes(self.fs.read_bytes(p)) if self.fs.is_file(p) else None
    def engine(self,*args,**kw):
        self.fs.commands.append(args)
        if args[:2]==(\"manifest\",\"verify\"):
            rep=manifest.verify(args[2]).as_dict(); return Cmd(list(args),0 if rep[\"ok\"] else 1,json.dumps(rep),0)
        if args==(\"assets\",\"verify\"):
            rep=assets.verify_index(self.root); return Cmd(list(args),0 if rep[\"ok\"] else 1,json.dumps(rep),0)
        raise AssertionError(args)
    def sh(self,argv,**kw):
        if \"manifest\" in argv:
            return self.engine(*argv[argv.index(\"manifest\"):])
        if argv[:2]==[\"git\",\"check-ignore\"]:
            p=argv[-1]
            rules=self.text(\".gitignore\").splitlines()
            ok=any(not r.startswith(\"#\") and (r==p or (\"anchors-private\" in r and \"anchors-private\" in p)) for r in rules)
            return Cmd(argv,0 if ok else 1,\"\",0)
        raise AssertionError(argv)
def a3fixture(n=8,per=13):
    fs=VFS(); O=fs.root/\"07-outputs/acceptance-01\"
    for i in range(n):
        d=O/f\"pack{i:02d}\"; outs=[]
        for j in range(per):
            p=d/f\"f{j:02d}.txt\"; fs.put(p,f\"file {i} {j}\")
            outs.append({\"path\":p.name,\"sha256\":sha256_bytes(fs.read_bytes(p))})
        m={\"run_id\":f\"run{i}\",\"pipeline\":\"test\",\"inputs\":[],\"outputs\":outs,\"models\":[],\"prompt_versions\":{},\"tools\":{},\"higgsfield\":[],\"ai_generated\":False,
           \"rights\":{\"inputs\":[\"owned\"],\"source\":\"owned\",\"licence\":\"owned\",\"scope\":\"internal\",\"ai_disclosure\":\"none\"}}
        m[\"content_digest\"]=sha256_json(m)
        fs.doc(d/\"manifest.json\",m)
    return fs
def change(fs,i,fn):
    p=fs.root/f\"07-outputs/acceptance-01/pack{i:02d}/manifest.json\"
    m=json.loads(fs.read_text(p)); fn(m); m.pop(\"content_digest\",None); m[\"content_digest\"]=sha256_json(m); fs.doc(p,m)
def run3(label,fs):
    with fs.patches():
        fs.index(); r=A3.run(TestCtx(fs,\"A3\"))
        print(label,json.dumps({\"passed\":r[\"passed\"],\"failed_parts\":[p[\"name\"] for p in r[\"parts\"] if not p[\"ok\"]]}))
    return fs

import builtins
from _lib.data import Store, AppendResult
from _lib import schema
def a2probe(mode=\"good\", db_present=True):
    fs=VFS(); fs.put(fs.root/\"01-plan/SPEC.md\",(ROOT/\"01-plan/SPEC.md\").read_text())
    for t in schema.TABLE_NAMES: fs.put(fs.root/f\"data/{t}.jsonl\",b\"\")
    q={}; workers=[]; counters={}
    class MemoryStore(Store):
        def ensure_files(self):
            fs.dirs.add(str(self.rehearsal_dir))
            for t in schema.TABLE_NAMES: fs.put(self.table_path(t),b\"\")
        def append(self,table,row,*,rehearsal=False,idempotency_key=None):
            row=dict(row)
            path=self.table_path(table,rehearsal)
            row.setdefault(\"id\",\"id-\"+str(counters.get(\"n\",0))); counters[\"n\"]=counters.get(\"n\",0)+1
            row.setdefault(\"created_at\",\"2026-11-19T00:00:00Z\")
            if rehearsal: row[\"rehearsal\"]=True
            if idempotency_key is not None: row[\"idempotency_key\"]=idempotency_key
            errs=schema.validate(table,row)
            if errs: raise schema.ValidationError(table,errs)
            data=fs.files.get(str(path),b\"\")
            if data and not data.endswith(b\"\\n\"):
                cut=data.rfind(b\"\\n\")+1; q.setdefault(table,[]).append({\"raw\":data[cut:]}); data=data[:cut]; fs.put(path,data)
            old=next((r for r in self.read(table,rehearsal=rehearsal) if idempotency_key is not None and r.get(\"idempotency_key\")==idempotency_key),None)
            if old:
                if mode==\"bad-idempotency\": fs.put(path,data+json.dumps(old).encode()+b\"\\n\")
                return AppendResult(old,False)
            fs.put(path,data+json.dumps(row).encode()+b\"\\n\")
            if mode==\"bad-rehearsal\" and rehearsal:
                live=self.table_path(table,False); leaked={k:v for k,v in row.items() if k"'!="rehearsal"}
                fs.put(live,fs.files.get(str(live),b"")+json.dumps(leaked).encode()+b"'"\\n\")
            return AppendResult(row,True)
        def quarantined(self,table): return q.get(table,[])
    original_open=builtins.open
    class Writer(io.BytesIO):
        def __init__(self,path): self.path=path; super().__init__(fs.files.get(str(path),b\"\")); self.seek(0,2)
        def close(self):
            if not self.closed: fs.put(self.path,self.getvalue())
            super().close()
    def memopen(path,mode=\"r\",*a,**kw):
        p=Path(path)
        if str(p).startswith(str(fs.root)):
            if mode==\"ab\": return Writer(p)
            data=fs.read_bytes(p); return io.BytesIO(data) if \"b\" in mode else io.StringIO(data.decode())
        if any(x in mode for x in \"wa+\"): raise AssertionError(\"outside write\")
        return original_open(path,mode,*a,**kw)
    class Process:
        def __init__(self,argv,**kw):
            tmp,table,name,count=argv[2],argv[3],argv[4],int(argv[5]); self.rc=0
            st=MemoryStore(tmp)
            try:
                for i in range(count):
                    row={\"platform\":\"youtube\",\"handle\":f\"{name}-{i}\",\"url\":f\"https://example.test/{name}/{i}\",\"added_by\":name,\"status\":\"proposed\",\"source_url\":f\"https://example.test/{name}/{i}\",\"rights_note\":\"test row\",\"data\":{\"pad\":\"x\"*3000,\"worker\":name,\"i\":i}}
                    if mode==\"bad-concurrent\" and table==\"creators\":
                        row.update(id=\"same-id\",created_at=\"2026-11-19T00:00:00Z\",handle=\"w0-0\",data={\"worker\":\"w0\",\"i\":0})
                        p=st.table_path(table); fs.put(p,fs.files.get(str(p),b\"\")+json.dumps(row).encode()+b\"\\n\")
                    else:
                        st.append(table,row,idempotency_key=(f\"shared-{i}\" if len(argv)>6 else None))
            except schema.ValidationError:
                self.rc=1
            workers.append((table,self.rc))
        def wait(self,timeout): return self.rc
    class A2Ctx(TestCtx):
        def engine(self,*args,**kw):
            fs.commands.append(args)
            if args==(\"db\",\"verify\"): return Cmd(list(args),0 if db_present else 1,json.dumps({\"counts_equal\":db_present,\"differences\":[] if db_present else [\"SQLite missing\"]}),0)
            if args==(\"db\",\"scan\"): return Cmd(list(args),0,\"{}\",0)
            raise AssertionError(args)
    with fs.patches(), patch(\"builtins.open\",memopen), patch.object(A2,\"Store\",MemoryStore), patch.object(A2.subprocess,\"Popen\",Process):
        r=A2.run(A2Ctx(fs,\"A2\"))
        st=MemoryStore(fs.root/\"clone\")
        rows=st.read(\"creators\")
        same=[x for x in rows if x.get(\"idempotency_key\")==\"same-key\"]
        writer=[x for x in rows if \"idempotency_key\" not in x]
        print(\"A2 \"+mode+(\" no SQLite\" if not db_present else \"\"),json.dumps({\"passed\":r[\"passed\"],\"failed_parts\":[p[\"name\"] for p in r[\"parts\"] if not p[\"ok\"]],\"writer_rows\":len(writer),\"unique_writer_ids\":len({x[\"id\"] for x in writer}),\"same_key_disk_rows\":len(same),\"rehearsal_leaks\":len([x for x in rows if x.get(\"handle\")==\"reh\"]),\"worker_exits\":workers,\"engine_calls\":fs.commands}))
for mode in (\"good\",\"bad-idempotency\",\"bad-concurrent\",\"bad-rehearsal\"):
    a2probe(mode)
a2probe(\"good\",False)
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 226ms:
A2 good {"passed": true, "failed_parts": [], "writer_rows": 100, "unique_writer_ids": 100, "same_key_disk_rows": 1, "rehearsal_leaks": 0, "worker_exits": [["creators", 0], ["creators", 0], ["creators", 0], ["creators", 0], ["outliers", 1], ["outliers", 1], ["outliers", 1]], "engine_calls": [["db", "verify"], ["db", "scan"]]}
A2 bad-idempotency {"passed": true, "failed_parts": [], "writer_rows": 100, "unique_writer_ids": 100, "same_key_disk_rows": 2, "rehearsal_leaks": 0, "worker_exits": [["creators", 0], ["creators", 0], ["creators", 0], ["creators", 0], ["outliers", 1], ["outliers", 1], ["outliers", 1]], "engine_calls": [["db", "verify"], ["db", "scan"]]}
A2 bad-concurrent {"passed": true, "failed_parts": [], "writer_rows": 100, "unique_writer_ids": 1, "same_key_disk_rows": 1, "rehearsal_leaks": 0, "worker_exits": [["creators", 0], ["creators", 0], ["creators", 0], ["creators", 0], ["outliers", 1], ["outliers", 1], ["outliers", 1]], "engine_calls": [["db", "verify"], ["db", "scan"]]}
A2 bad-rehearsal {"passed": true, "failed_parts": [], "writer_rows": 100, "unique_writer_ids": 100, "same_key_disk_rows": 1, "rehearsal_leaks": 1, "worker_exits": [["creators", 0], ["creators", 0], ["creators", 0], ["creators", 0], ["outliers", 1], ["outliers", 1], ["outliers", 1]], "engine_calls": [["db", "verify"], ["db", "scan"]]}
A2 good no SQLite {"passed": false, "failed_parts": ["db verify: SQLite and JSONL counts equal"], "writer_rows": 100, "unique_writer_ids": 100, "same_key_disk_rows": 1, "rehearsal_leaks": 0, "worker_exits": [["creators", 0], ["creators", 0], ["creators", 0], ["creators", 0], ["outliers", 1], ["outliers", 1], ["outliers", 1]], "engine_calls": [["db", "verify"], ["db", "scan"]]}

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 -B -c 'import sys, json, io, os, fnmatch, copy, importlib.util
from pathlib import Path
from unittest.mock import patch
from contextlib import ExitStack
from types import SimpleNamespace
sys.dont_write_bytecode = True
ROOT=Path.cwd()
sys.path.insert(0,str(ROOT/\"03-pipelines\"))
from verify.ctx import Ctx, Cmd, Shared
from verify import checklib, index as idx
from _lib import manifest, assets
from _lib.hashing import sha256_bytes, sha256_json
def load(name):
    s=importlib.util.spec_from_file_location(name, ROOT/\"08-audit/checks\"/(name+\".py\"))
    m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
A1,A2,A3,A4=[load(x) for x in (\"A1\",\"A2\",\"A3\",\"A4\")]
class VFS:
    def __init__(self):
        self.root=Path(\"/tmp/gate-code-memory\").resolve()
        self.files={}; self.dirs={str(self.root)}; self.writes=[]; self.commands=[]
    def norm(self,p): return os.path.abspath(str(p))
    def put(self,p,b):
        p=self.norm(p); self.files[p]=b.encode() if isinstance(b,str) else b
        q=Path(p).parent
        while str(q).startswith(str(self.root)):
            self.dirs.add(str(q)); q=q.parent
    def doc(self,p,d): self.put(p,json.dumps(d))
    def is_file(self,p): return self.norm(p) in self.files
    def exists(self,p): return self.is_file(p) or self.norm(p) in self.dirs
    def read_bytes(self,p): return self.files[self.norm(p)]
    def read_text(self,p,*a,**k): return self.read_bytes(p).decode(k.get(\"encoding\",\"utf-8\"), errors=k.get(\"errors\",\"strict\"))
    def write_bytes(self,p,data): self.writes.append(self.norm(p)); self.put(p,data); return len(data)
    def rglob(self,p,pattern):
        return (Path(k) for k in self.files if k.startswith(self.norm(p)+\"/\") and fnmatch.fnmatch(Path(k).name,pattern))
    def cp(self,src,dst,**kwargs):
        src,dst=self.norm(src),self.norm(dst)
        self.dirs.add(dst)
        for k,b in list(self.files.items()):
            if k.startswith(src+\"/\") and not k.endswith(\".mp4\"):
                self.put(dst+k[len(src):],b)
        return Path(dst)
    def files_o(self,O):
        O=self.norm(O)
        return sorted(Path(k) for k in self.files if k.startswith(O+\"/\") and k not in (O+\"/manifest.json\",O+\"/review.html\"))
    def index(self):
        O=self.root/\"07-outputs/acceptance-01\"; fs=[idx.entry(O,p) for p in self.files_o(O)]
        digest=idx.o_digest(fs)
        self.doc(O/\"manifest.json\",{\"files\":fs,\"evidence\":[],\"o_digest\":digest})
        self.put(O/\"review.html\",idx.render(O,fs,[],digest,None,[]))
    def patches(self):
        stack=ExitStack()
        originals={n:getattr(Path,n) for n in (\"is_file\",\"exists\",\"is_dir\",\"read_bytes\",\"read_text\",\"write_bytes\",\"rglob\",\"stat\")}
        def inside(p): return self.norm(p).startswith(str(self.root))
        methods={
            \"is_file\": lambda p: self.is_file(p),
            \"exists\": lambda p: self.exists(p),
            \"is_dir\": lambda p: self.norm(p) in self.dirs,
            \"read_bytes\": lambda p: self.read_bytes(p),
            \"read_text\": lambda p,*a,**k:self.read_text(p,*a,**k),
            \"write_bytes\": lambda p,b:self.write_bytes(p,b),
            \"rglob\":lambda p,pat:self.rglob(p,pat),
            \"stat\":lambda p,*a,**k:SimpleNamespace(st_size=len(self.files.get(self.norm(p),b\"\"))),
        }
        for name,fun in methods.items():
            old=originals[name]
            def wrapper(p,*a,_fun=fun,_old=old,**k):
                return _fun(p,*a,**k) if inside(p) else _old(p,*a,**k)
            stack.enter_context(patch.object(Path,name,wrapper))
        def shafile(p): return sha256_bytes(self.read_bytes(p))
        for module in (A3,A4,manifest,assets,idx):
            stack.enter_context(patch.object(module,\"sha256_file\",shafile))
        stack.enter_context(patch.object(idx,\"o_files\",self.files_o))
        stack.enter_context(patch.object(A3.shutil,\"copytree\",self.cp))
        stack.enter_context(patch.object(checklib,\"tempdir\",lambda prefix: self.root/\"clone\"))
        stack.enter_context(patch.object(checklib,\"rmtree\",lambda p: None))
        return stack
class TestCtx(Ctx):
    def __init__(self,fs,rid):
        self.fs=fs; super().__init__(SimpleNamespace(root=fs.root),rid)
    def sha(self,p):
        p=self.path(p); return sha256_bytes(self.fs.read_bytes(p)) if self.fs.is_file(p) else None
    def engine(self,*args,**kw):
        self.fs.commands.append(args)
        if args[:2]==(\"manifest\",\"verify\"):
            rep=manifest.verify(args[2]).as_dict(); return Cmd(list(args),0 if rep[\"ok\"] else 1,json.dumps(rep),0)
        if args==(\"assets\",\"verify\"):
            rep=assets.verify_index(self.root); return Cmd(list(args),0 if rep[\"ok\"] else 1,json.dumps(rep),0)
        raise AssertionError(args)
    def sh(self,argv,**kw):
        if \"manifest\" in argv:
            return self.engine(*argv[argv.index(\"manifest\"):])
        if argv[:2]==[\"git\",\"check-ignore\"]:
            p=argv[-1]
            rules=self.text(\".gitignore\").splitlines()
            ok=any(not r.startswith(\"#\") and (r==p or (\"anchors-private\" in r and \"anchors-private\" in p)) for r in rules)
            return Cmd(argv,0 if ok else 1,\"\",0)
        raise AssertionError(argv)
def a3fixture(n=8,per=13):
    fs=VFS(); O=fs.root/\"07-outputs/acceptance-01\"
    for i in range(n):
        d=O/f\"pack{i:02d}\"; outs=[]
        for j in range(per):
            p=d/f\"f{j:02d}.txt\"; fs.put(p,f\"file {i} {j}\")
            outs.append({\"path\":p.name,\"sha256\":sha256_bytes(fs.read_bytes(p))})
        m={\"run_id\":f\"run{i}\",\"pipeline\":\"test\",\"inputs\":[],\"outputs\":outs,\"models\":[],\"prompt_versions\":{},\"tools\":{},\"higgsfield\":[],\"ai_generated\":False,
           \"rights\":{\"inputs\":[\"owned\"],\"source\":\"owned\",\"licence\":\"owned\",\"scope\":\"internal\",\"ai_disclosure\":\"none\"}}
        m[\"content_digest\"]=sha256_json(m)
        fs.doc(d/\"manifest.json\",m)
    return fs
def change(fs,i,fn):
    p=fs.root/f\"07-outputs/acceptance-01/pack{i:02d}/manifest.json\"
    m=json.loads(fs.read_text(p)); fn(m); m.pop(\"content_digest\",None); m[\"content_digest\"]=sha256_json(m); fs.doc(p,m)
def run3(label,fs):
    with fs.patches():
        fs.index(); r=A3.run(TestCtx(fs,\"A3\"))
        print(label,json.dumps({\"passed\":r[\"passed\"],\"failed_parts\":[p[\"name\"] for p in r[\"parts\"] if not p[\"ok\"]]}))
    return fs

fs=a3fixture()
def addmovie(m):
    p=fs.root/\"07-outputs/acceptance-01/pack00/f00.txt.mp4\"; fs.put(p,b\"video\")
    m[\"outputs\"].append({\"path\":p.name,\"sha256\":sha256_bytes(b\"video\")})
change(fs,0,addmovie)
class ExistsOnlyCtx(TestCtx):
    def engine(self,*args,**kw):
        if args[:2]==(\"manifest\",\"verify\"):
            mp=Path(args[2]); d=json.loads(mp.read_text())
            missing=[e[\"path\"] for side in (\"inputs\",\"outputs\") for e in d.get(side,[]) if not (mp.parent/e[\"path\"]).is_file()]
            return Cmd(list(args),1 if missing else 0,json.dumps({\"missing\":missing}),0)
        return super().engine(*args,**kw)
with fs.patches():
    fs.index(); r=A3.run(ExistsOnlyCtx(fs,\"A3\"))
    print(\"A3 broken verifier that never checks SHA-256\",json.dumps({\"passed\":r[\"passed\"],\"planted_part\":[p for p in r[\"parts\"] if p[\"name\"].startswith(\"a file edited\")]}))
class OSErrorStore:
    def append(self,*a,**kw): raise OSError(\"disk full\")
print(\"A2 schema-refusal probe accepts OSError:\", A2._refused(OSErrorStore()))
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
A3 broken verifier that never checks SHA-256 {"passed": true, "planted_part": [{"name": "a file edited after the run fails the manifest and is named", "ok": true, "detail": "original exit0=True; edited exit 1, names file True"}]}
A2 schema-refusal probe accepts OSError: True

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
/bin/zsh -lc 'shasum -a 256 08-audit/checks/A3.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'shasum -a 256 08-audit/checks/A4.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'shasum -a 256 08-audit/checks/A1.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'shasum -a 256 08-audit/checks/A2.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
b0d2209f41f29686a1e2557d61b3359317da3350e181c52ac34b03a40df286c8  08-audit/checks/A4.py

 succeeded in 0ms:
84b6f173d07278203503ee8fe806a72d365455df22afa79e280b786825dfedc7  08-audit/checks/A3.py

 succeeded in 0ms:
90daec2b9eec709fae7491e4f74679150fedad6de6a42bfd0393f34d008e7ac5  08-audit/checks/A1.py

 succeeded in 0ms:
255d60a5bf8d93102a78e899bfbf6664bbf7ac3ae5c2f46877586a5d44427bef  08-audit/checks/A2.py

exec
/bin/zsh -lc "git status --short; nl -ba 08-audit/checks/A2.py | sed -n '24,83p'; nl -ba 08-audit/checks/A3.py | sed -n '8,61p'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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
    24	    # rebuild equality on the real tree (the runner already rebuilt; this re-runs the comparison)
    25	    v = ctx.engine("db", "verify", cache=False)
    26	    try:
    27	        vd = v.json()
    28	    except ValueError:
    29	        vd = {}
    30	    parts.append(("db verify: SQLite and JSONL counts equal", v.ok and vd.get("counts_equal") is True, "; ".join(vd.get("differences", [])[:2])))
    31	    sc = ctx.engine("db", "scan", cache=False)
    32	    parts.append(("no torn or invalid line in the live tables", sc.ok, sc.out.strip().splitlines()[-1][:120] if sc.out.strip() else ""))
    33	    # planted tests in a throwaway engine root
    34	    tmp = checklib.tempdir("a2-")
    35	    try:
    36	        st = Store(tmp)
    37	        st.ensure_files()
    38	        worker = ctx.root / "03-pipelines" / "_lib" / "tests" / "_worker.py"
    39	        n, per = 4, 25
    40	        procs = [subprocess.Popen([sys.executable, str(worker), str(tmp), "creators", f"w{k}", str(per)], stdout=subprocess.DEVNULL,
    41	                                  stderr=subprocess.DEVNULL, stdin=subprocess.DEVNULL) for k in range(n)]
    42	        rcs = [p.wait(timeout=120) for p in procs]
    43	        rows = st.read("creators")
    44	        parts.append(("4 concurrent writers: every row landed", all(r == 0 for r in rcs) and len(rows) == n * per, f"{len(rows)} of {n * per} rows, exits {rcs}"))
    45	        parts.append(("4 concurrent writers: no torn row", st.scan("creators").ok, str(st.scan("creators"))[:120]))
    46	        procs = [subprocess.Popen([sys.executable, str(worker), str(tmp), "outliers", f"s{k}", "10", "shared"], stdout=subprocess.DEVNULL,
    47	                                  stderr=subprocess.DEVNULL, stdin=subprocess.DEVNULL) for k in range(3)]
    48	        [p.wait(timeout=120) for p in procs]
    49	        # outliers needs different fields; the worker fills creator fields, so only count what landed
    50	        # idempotency on creators: same key from the same writer twice writes once
    51	        row = {"platform": "youtube", "handle": "dup", "url": "https://example.test/dup", "added_by": "t", "status": "proposed",
    52	               "source_url": "https://example.test/dup", "rights_note": "test row"}
    53	        a = st.append("creators", dict(row), idempotency_key="same-key")
    54	        b = st.append("creators", dict(row), idempotency_key="same-key")
    55	        parts.append(("a repeated idempotency key writes once", a.written and not b.written, f"first written {a.written}, second written {b.written}"))
    56	        path = st.table_path("creators")
    57	        with open(path, "ab") as f:
    58	            f.write(b'{"id": "torn-row", "platform": "youtu')            # a torn last record, no newline
    59	        torn = st.scan("creators")
    60	        parts.append(("a planted torn last record is detected", not torn.ok, str(torn)[:120]))
    61	        c = st.append("creators", dict(row, handle="after"), idempotency_key="after-key")
    62	        q = st.quarantined("creators")
    63	        parts.append(("the next append quarantines the torn record and writes cleanly", c.written and bool(q) and st.scan("creators").ok,
    64	                      f"quarantined {len(q)} record(s)"))
    65	        parts.append(("a bad row is refused by the schema", _refused(st), "creators row without source_url"))
    66	        st.append("creators", dict(row, handle="reh"), rehearsal=True, idempotency_key="reh-1")
    67	        live = st.count("creators", rehearsal=False)
    68	        parts.append(("rehearsal rows sit in data/_rehearsal and stay out of live totals",
    69	                      (tmp / "data" / "_rehearsal" / "creators.jsonl").is_file() and live == len(st.read("creators")) and st.count("creators", rehearsal=True) >= 1,
    70	                      f"live {live}, rehearsal {st.count('creators', rehearsal=True)}"))
    71	    finally:
    72	        checklib.rmtree(tmp)
    73	    live_rows = sum(1 for t in named for r in ctx.jsonl(f"data/{t}.jsonl") if r.get("rehearsal"))
    74	    parts.append(("no rehearsal row sits in a live table file", live_rows == 0, f"{live_rows} rehearsal-flagged rows in live files"))
    75	    return ctx.all_of(parts)
    76	
    77	
    78	def _refused(st):
    79	    try:
    80	        st.append("creators", {"platform": "youtube", "handle": "x"})
    81	    except Exception:
    82	        return True
    83	    return False
     8	def run(ctx):
     9	    parts = []
    10	    mans = sorted(ctx.O.rglob("manifest.json"))
    11	    pack_mans = [m for m in mans if m.parent != ctx.O]
    12	    parts.append(("run manifests found", len(pack_mans) >= 8, f"{len(pack_mans)} manifests under O"))
    13	    needed = ("run_id", "pipeline", "inputs", "outputs", "models", "prompt_versions", "tools", "higgsfield", "ai_generated", "rights")
    14	    bad_keys, bad_hash, checked = [], [], 0
    15	    for m in pack_mans:
    16	        d = ctx.json(m, {})
    17	        miss = [k for k in needed if k not in d]
    18	        if miss:
    19	            bad_keys.append(f"{ctx.rel(m)} lacks {miss}")
    20	        base = m.parent
    21	        for side in ("inputs", "outputs"):
    22	            for e in d.get(side, []) or []:
    23	                p = e.get("path", "") if isinstance(e, dict) else ""
    24	                cand = [base / p, ctx.root / p, ctx.O / p]
    25	                f = next((c for c in cand if c.is_file()), None)
    26	                if f is None:
    27	                    if side == "outputs":
    28	                        bad_hash.append(f"{ctx.rel(m)}: {p} missing")
    29	                    continue
    30	                checked += 1
    31	                if sha256_file(f) != e.get("sha256"):
    32	                    bad_hash.append(f"{ctx.rel(m)}: {p} hash differs")
    33	    parts.append(("every manifest has the required fields", not bad_keys, "; ".join(bad_keys[:3])))
    34	    parts.append((f"re-hashing {checked} listed files matches", not bad_hash and checked > 100, "; ".join(bad_hash[:3]) or f"{checked} files re-hashed"))
    35	    for m in pack_mans[:40]:
    36	        r = ctx.engine("manifest", "verify", str(m))
    37	        if not r.ok:
    38	            parts.append((f"engine manifest verify {ctx.rel(m)}", False, r.out.strip().splitlines()[-1][:160] if r.out.strip() else f"exit {r.rc}"))
    39	            break
    40	    else:
    41	        parts.append((f"engine manifest verify on {min(len(pack_mans), 40)} manifests", True, "all exit 0"))
    42	    # planted edit: copy one pack to a temp folder, change one byte of an output, the verify must fail and name the file
    43	    tmp = checklib.tempdir("a3-")
    44	    try:
    45	        src = next((m for m in pack_mans if m.parent.name == "v1"), pack_mans[0])
    46	        dst = tmp / "pack"
    47	        shutil.copytree(src.parent, dst, ignore=shutil.ignore_patterns("*.mp4"))
    48	        d = ctx.json(src, {})
    49	        victim = next((e["path"] for e in d.get("outputs", []) if isinstance(e, dict) and (dst / e["path"]).is_file() and not e["path"].endswith(".mp4")), None)
    50	        if victim is None:
    51	            parts.append(("planted edit", False, "no small output to edit"))
    52	        else:
    53	            ok0 = ctx.engine("manifest", "verify", str(src), cache=False).ok
    54	            m2 = dst / "manifest.json"
    55	            data = (dst / victim).read_bytes()
    56	            (dst / victim).write_bytes(data + b" ")
    57	            v = ctx.sh([str(ctx.root / "bin" / "engine"), "--root", str(ctx.root), "manifest", "verify", str(m2)], cache=False)
    58	            parts.append(("a file edited after the run fails the manifest and is named", ok0 and not v.ok and victim in v.out,
    59	                          f"original exit0={ok0}; edited exit {v.rc}, names file {victim in v.out}"))
    60	    finally:
    61	        checklib.rmtree(tmp)

codex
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

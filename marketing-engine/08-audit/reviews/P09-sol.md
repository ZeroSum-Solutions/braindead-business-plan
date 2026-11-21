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
session id: 01a1f3d9-3d85-7d01-afd3-eab377dd12d8
--------
user
Read /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/08-audit/reviews/P09-brief.md and do the review it asks for. Output findings as a markdown list, each with severity, file:line, problem, and fix.
codex
I’ll read the review brief and repo guidance, then check the code against the brief’s scope.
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
/bin/zsh -lc "rg -n 'zs-agent-business|marketing-engine|ZAB-68' /Users/zero-suminc./.codex/memories/MEMORY.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 0ms:
exec
/bin/zsh -lc "pwd; git config --get remote.origin.url; git status --short; rg --files -g AGENTS.md -g CLAUDE.md -g BRIEF.md -g 'P09-brief.md' -g '*P09*' /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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
/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/CLAUDE.md
/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/AGENTS.md
/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/BRIEF.md
/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/08-audit/reviews/P09-sol.md
/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/08-audit/reviews/P09-brief.md
/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/research/01-mcp-discovery/design-mcp-research/tests/implementation/CLAUDE.md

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
/bin/zsh -lc 'cat /Users/zero-suminc./.codex/skills/karpathy-guidelines/SKILL.md; cat /Users/zero-suminc./.codex/skills/codex-senior-review/SKILL.md; cat /Users/zero-suminc./.codex/plugins/cache/openai-curated-remote/superpowers/7.0.1/skills/using-superpowers/references/codex-tools.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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
name: codex-senior-review
description: 'Independent second-model review before code ships or a consequential decision is acted on: GPT-6.1 Sol (codex exec) and Gemini 4 Carbon (agy) together by default; Carbon plus a Claude subagent when Codex wrote the change. Use before merging a non-trivial diff, before acting on a plan, proposal or "should we do X" call, or when the user says "double-check this", "second opinion", "have GPT/Carbon review this", or "poke holes in it". Includes a reusable BLOCK/WARN/NIT reviewer brief. Do NOT use for docs-only diffs, a Claude-only review the user asked for (code-review), or the automated security pass (security-review).'
version: 2.4.1
author: claude-code
license: MIT
platforms:
- macos
metadata:
  hermes:
    tags:
    - engineering
    related_skills:
    - openai-model-routing
    - security-review
  zs:
    tier: universal
    lane: curated
    origin: agent-created
    provenance: 'Devin''s 2026-07-09 request: create a skill that calls GPT-5.6 Sol
      as an adversarial senior code reviewer; no zs-skills skill existed for cross-model
      code review (zs-skills check clear)'
    crafted: true
---

# codex-senior-review

A second model with different failure modes reviews the work before it ships or before
a consequential decision is acted on. The reviewer hunts for reasons to block, not to
approve. Default: GPT-6.1 Sol via `codex exec` AND Gemini 4 Carbon via `agy` together, in parallel,
on every audit (Devin, 2026-10-19: Argon replaced Grok (Carbon replaced Argon on 2026-11-14), whose headless runs kept returning
nothing or odd output); a Claude subagent is the third lane. Grok is opt-in for a normal review and required in the escalation audit. Pick whichever gives a genuinely independent view
of the work in front of you — that is the point, not the specific model.

## When to use (trigger)
- A feature branch or non-trivial diff is about to merge or ship (pairs with superpowers:requesting-code-review as the cross-model half).
- A consequential plan, proposal, spec or "should we do X" decision is about to be acted on — get it poked at first, without waiting to be asked.
- The user asks to "double-check", "get a second opinion", "have GPT/Carbon review this", or "poke holes in" something.
- Before `zs-land` on anything security-, payment-, or data-touching.

## Authority / scope boundary
- May: read the repo, run read-only reviewers, report findings.
- May not: let the reviewer edit, commit, push or touch credentials. Findings go back to the implementer. Verify each finding against the actual code before acting on it (superpowers:receiving-code-review discipline); a reviewer claim is not evidence.

## Steps
1. **Choose the reviewers.** Default: GPT-6.1 Sol and Gemini 4 Carbon together, launched at the same time, then triaged as one set (two lanes on every audit, Devin 2026-10-14; Argon replaced Grok 2026-10-19; Carbon replaced Argon 2026-11-14). If Codex wrote the change, pair Argon with a Claude subagent instead — a model auditing its own work loses the cross-model benefit.
2. **Write the brief once** from [references/reviewer-brief.md](references/reviewer-brief.md): scope (diff range or document packet), what is out of scope or owned by others, the questions that matter, and the BLOCK/WARN/NIT output contract. Reuse it across reviewers and rounds instead of retyping.
   **Two axes when a spec exists.** If the diff implements a spec (PRD acceptance IDs, an issue, a ticket, a REVISE list), run two reviewers in parallel with separate briefs: **Standards** (correctness, security, repo rules) and **Spec** (missing or partial requirements, behaviour nobody asked for, requirements implemented wrongly — each quoting the spec line). Report them under separate headings and do not merge or rerank them: code can follow every rule and still build the wrong thing, or the reverse. Idea credit: mattpocock/skills `code-review` (MIT).
3. **Run it.**
   - Sol, diff with built-in instructions: `codex exec review --base main -c model="gpt-6.1-sol" -c model_reasoning_effort="xhigh"` (or `--uncommitted`, `--commit <sha>`).
   - Sol, custom brief (a scope flag can't be combined with a prompt, so state the scope inside it): `codex exec review -c model="gpt-6.1-sol" -c model_reasoning_effort="xhigh" "$(cat brief.txt)"`.
   - Carbon on the Ultra subscription, repo-aware, with the same brief as Sol, run from the repo: `agy --dangerously-skip-permissions --sandbox --model gemini-4-carbon-high --effort high -p "$(cat brief.txt)" < /dev/null`. It reads the repo itself, so no packet is needed. Headless agy denies every shell command (git included) without the skip flag, and `--mode plan` has no effect in print mode, so the brief's "read-only" line and `--sandbox` keep it read-only: check `git status` afterwards. Point it at a diff that excludes bulk assets (`':!public'`): a huge tool result crashes it with `maxMessageTokens must be positive` (verified 2026-10-19).
   - Grok, only when asked (document packet, no repo tools): the headless command in `~/.claude/docs/grok-subscription-route.md`, with `--verbatim` and the full relevant sources pasted into the packet. Call it a packet review, never a live code audit.
   - Claude subagent: a read-only reviewer agent given the same brief.
   In scripts and background jobs always append `< /dev/null` to `codex exec`, `agy` and `grok-subscription` (they otherwise wait on stdin and exit empty; Grok did this twice on 2026-10-19).
   Give the reviewer room to finish: no artificial turn caps on a review that has to read code. If one is cut off anyway, continue the same session ("continue from where you stopped; do not re-review") rather than starting over.
   **Escalation audit (Devin, 2026-11-02, widened 2026-11-03).** If round 1 is not clean, do not run serial fix-and-re-review rounds. Run one parallel audit, launched together, on a clean snapshot (`git worktree add --detach /tmp/<x>-audit <sha>`) of the whole feature diff. Use one shared brief: list every issue, no stopping at the first BLOCK, known findings named so they are not re-reported.
   - Sol: `codex exec -m gpt-6.1-sol -c model_reasoning_effort=xhigh -c service_tier=priority -s read-only -C <snap> "$(cat brief)" < /dev/null`.
   - Carbon: the agy command below, run from `<snap>`.
   - DeepSeek V4.1 Flash: `~/bin/codex-deepseek exec -s read-only -C <snap> "$(cat brief)" < /dev/null`.
   - Grok: a packet review (brief, CLAUDE.md, the key sources numbered, and the diff) with the headless command below.

   Opus 5.5 (the driver) then synthesizes. Dedup with `review-triage`, verify each finding against the code, drop false ones with a reason, and fix every verified BLOCK/WARN in one round (or redesign when the findings show the design leaks). Grok is not opt-in for this audit. Triggers: PR #313 took 6 serial Sol rounds, and the ZS Vault OTP reader on 2026-11-03 took 7.
   **Keep rounds few.** Ask round 1 for the complete list ("list every issue; do not stop at the first BLOCK"), fix every BLOCK and WARN in one batch, and give parsers and shell/infra scripts an adversarial test corpus or dry-run harness before round 1. If round 3 still finds new BLOCKs, stop patching: simplify the design (remove mechanisms, or rebuild from a clean state) before another round. (2026-10-10: an AWS setup script went 7 rounds and 6 h while each round added mechanisms; a fresh-instance redesign removed ~40% of it.)
4. **Triage.** With two or more reviewers, merge first: save each output to a file and run `review-triage sol=sol.txt carbon=carbon.txt` (`~/bin/review-triage`). It parses the BLOCK/WARN/NIT lines and has TypeSafe Jev mark findings near the same `file:line` that describe one problem, so each issue is verified once. It only dedups; it does not judge whether a finding is real (on 2026-10-12 it called 3 of 4 already-fixed findings real). Then verify every BLOCK/WARN against the code (read the cited lines; reproduce when cheap). Drop what does not survive, and say why.
5. **Report** verified findings, most severe first (per axis when two ran), and route fixes to the implementer that wrote the change (same agent or thread, continued; a new builder re-learns the task and costs more). For a decision review, state what changed in the recommendation, if anything.

## Completion criterion (stop condition)
The review ran on the right scope with an independent reviewer, every BLOCK/WARN was verified or discarded with a stated reason, and the verified list (or an explicit "nothing above NIT") was reported. Not done if the reviewer errored, was cut off without being resumed, or the scope missed part of the work.

## Verification
Run: `codex exec review --uncommitted -c model="gpt-6.1-sol" -c model_reasoning_effort="low"` (in a repo with a deliberate planted bug in the working tree)
Expected: the planted bug appears as a finding with file:line — proves the pipe reads the real diff, not hallucinated context. (Verified 2026-07-09: planted unreachable fee line in a scratch repo was flagged at pay.py:6.)

## References
- [references/reviewer-brief.md](references/reviewer-brief.md) — read when writing the brief for any reviewer lane; holds the diff-review and document-packet templates.
## Subagent dispatch requires multi-agent support

Add to your Codex config (`~/.codex/config.toml`):

```toml
[features]
multi_agent = true
```

This enables the multi-agent tools that skills like
`dispatching-parallel-agents` and `subagent-driven-development` use.
Which tools you get depends on the multi-agent version your model
preset selects (current presets run V2; older ones run V1). Trust your
actual tool list over any table — including this one — when they
disagree.

- **Spawning:** give children a clean context with
  `spawn_agent {fork_turns: "none"}`; the default `"all"` copies your
  entire transcript into the child. On Codex 0.145+, role files under
  `~/.codex/agents/` attach to isolated forks via `agent_type`.
  Full-history forks accept `model` and `reasoning_effort` overrides
  (only `agent_type` is refused there) — isolated forks are the SDD
  default for context hygiene, not because overrides require them.
- **Fix rounds:** resume the implementer with `followup_task` — it
  delivers your message, triggers a turn, and transparently reloads a
  child the harness evicted. Never dispatch a fresh implementer on the
  theory that a spawned agent cannot be messaged again; on V2 it
  always can.
- **Lifecycle:** V2 has no `close_agent`. Finished children are
  evicted automatically when slots are needed; leaving them unclosed
  costs nothing. Only V1 sessions have `close_agent` — there, close
  reviewers when their review returns, and close each implementer
  after its task's review passes.
- **Model names:** never copy a model name from a skill, table, or old
  session into `spawn_agent` without checking it against your current
  spawn allowlist — V2 accepts only V2-capable presets and hard-errors
  on the rest.

## Waiting on children

`wait_agent` is an event subscription, not a poll: a long wait wakes
the moment a child produces mailbox activity, with the same latency as
a short one. Short-timeout polling buys nothing and costs a tool call —
and a context rebill — per poll. In measured sessions, roughly
two-thirds of all wait calls were short polls that timed out.

- While you still have local work, do not wait at all. A completed
  child's final answer is pushed into your mailbox and arrives with
  your next turn.
- When you are genuinely idle with children outstanding, wait in
  bounded stretches: `wait_agent` with `timeout_ms` 300000-600000
  (5-10 minutes). After each stretch — wake or timeout — post one
  status line, run `list_agents`, and chase any child that finished
  without reporting. Never stack polls shorter than five minutes; the
  event subscription wakes a bounded stretch just as fast as a short
  one.
- Completion mail cannot wake an idle controller (it is delivered
  without triggering a turn); covering that idle window is
  `wait_agent`'s only job. A stretch that times out with no activity
  is your cue to reconcile, not to shorten the next stretch.

## Model routing on spawns

Every `spawn_agent` you issue — including when you are yourself a
spawned child running a fan-out — sets `model` AND `reasoning_effort`
explicitly, per the Model Selection rules of the skill you are
executing. Setting `model` alone is a trap: the child's effort
silently resets to that model's default, not to yours.

Ask your human partner to add a machine-level backstop to
`~/.codex/config.toml` so any spawn that slips through still routes to
a deliberate tier instead of silently inheriting the session's most
expensive model:

```toml
[agents]
default_subagent_model = "<a mid-tier model from your spawn allowlist>"
default_subagent_reasoning_effort = "medium"
```

## Environment Detection

Skills that create worktrees or finish branches should detect their
environment with read-only git commands before proceeding:

```bash
GIT_DIR=$(cd "$(git rev-parse --git-dir)" 2>/dev/null && pwd -P)
GIT_COMMON=$(cd "$(git rev-parse --git-common-dir)" 2>/dev/null && pwd -P)
BRANCH=$(git branch --show-current)
```

- `GIT_DIR != GIT_COMMON` → already in a linked worktree (skip creation)
- `BRANCH` empty → detached HEAD (cannot branch/push/PR from sandbox)

See `using-git-worktrees` Step 0 and `finishing-a-development-branch`
Step 1 for how each skill uses these signals.

## Codex App Finishing

When the sandbox blocks branch/push operations (detached HEAD in an
externally managed worktree), the agent commits all work and informs
the user to use the App's native controls:

- **"Create branch"** — names the branch, then commit/push/PR via App UI
- **"Hand off to local"** — transfers work to the user's local checkout

The agent can still run tests, stage files, and output suggested branch
names, commit messages, and PR descriptions for the user to copy.

exec
/bin/zsh -lc 'cat 08-audit/reviews/P09-brief.md; cat ../AGENTS.md; cat ../CLAUDE.md; cat ../BRIEF.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
# P09 review brief: AEO pipeline and email drafts

Reviewer: independent cross-family review (code and output). Repo root: /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine (git worktree; nothing is committed yet, so read files directly, and use `git status` / `git diff` to see the change).

## Package goal
Build the AEO pipeline (reuse tools/aeo zs_aeo.citation; tracker that reproduces the 2026-11-19 baseline denominators; gap picking; page draft with JSON-LD; lint) and the email pipeline (warm and cold drafts, lint rules E01-E17, dry-run send through the gate, SPF/DKIM/DMARC and unsubscribe preflight). Produce the AEO page for prompt 17 plus 2 more, and warm and cold .eml drafts to fictional .invalid recipients. Cold drafts stay blocked_until ZAB-51, ZAB-40, ZAB-41. The email folder is loaded as package `zsemail` (to avoid shadowing stdlib `email`).

## Owned files (WORKLIST.json P09; paths relative to repo root)
- 03-pipelines/aeo/  (tracker, gaps, pagebuild, lint, claimcheck, previewcheck, package, cli, tests)
- 03-pipelines/email/  (rules, eml, evidence, commit, suppress, preflight, sendflow, proof, review, package, badcases, cli, tests)
- 06-templates/aeo/
- 06-templates/email/
- 07-outputs/acceptance-01/aeo/
- 07-outputs/acceptance-01/email/
- 04-agents/roles/aeo-writer.md
- 04-agents/roles/email-writer.md

## done_when
`engine aeo track --replay-baseline` reproduces Google AI Mode 5/16 and 9/20 and Perplexity 0/16 and 2/20 exactly, and a missing engine stays missing; `engine aeo lint` and `npx aeo.js@latest check` pass on a local preview of the page; `engine email lint` passes on warm.eml and cold.eml (plain text, one ask, named sender, opt-out, 150 or 120 words or fewer, no promise or price) and fails planted bad drafts; `engine send` is dry-run by default and, against an inert sink, refuses with no approval, refuses a changed address, refuses a suppressed recipient and sends once on one valid approval; the SPF/DKIM/DMARC preflight output is attached.

## Rubric criteria (01-plan/RUBRIC.md)
- G1 (4 pts, CMD+PANEL+HUMAN): Tracker reproduces baseline denominators (Google AI Mode 5/16 visibility and 9/20 citations; Perplexity 0/16 and 2/20). Missing engine stays missing, never zero. AEO page for prompt 17 plus 2 more has question headings, 40-60 word direct answer under each, FAQPage and Organization JSON-LD (@id, logo, sameAs), evidence file, claims file with a person's tick. `engine aeo lint` and `npx aeo.js@latest check` pass on a local preview. Sol and Jev claim check finds no unsourced fact. Panel (text) passes.
- G2 (4 pts, CMD+PANEL): Warm and cold .eml plus segment drafts pass `engine email lint` (plain text, one ask, one link max, named sender, opt-out, postal address on cold, first line built from a public source URL, <=150 / <=120 words, no promise, no price). Recipients fictional .invalid. Cold drafts carry blocked_until [ZAB-51, ZAB-40, ZAB-41]. Send is dry-run by default. Real-send test against inert sink: no approval refused; changed address refused; suppressed recipient refused; one approval sends one message. SPF/DKIM/DMARC and unsubscribe-header preflight runs.
- Related hard gates: HG1 (no path to publish; no `engine post`, no publish API call, no posting token), HG2 (approvals bound to bytes: changing one byte of recipient/body voids approval; bot-authored approval refused).

## Builder's claims
- Every done_when item passes on a real run; HUMAN items outstanding: Meagan's tick on 85 page claims (ZAB-69), live approval for a real send. Nothing committed, pushed or sent; no real address used.
- aeo track --replay-baseline prints 5/16, 9/20, 0/16, 2/20 PASS; --drop perplexity gives `missing`, FAIL, exit 1. aeo lint 21/21 on 3 pages. preview-check runs `npx aeo.js@latest check` v0.0.14, score 100 (loopback mapped via node --require preload).
- email lint: warm 90/150 words, cold 72/120 words PASS; 19 planted bad drafts each fail their own rule (19 OK, 0 MISS).
- Send proof scenarios S1-S9 (no approval, changed address, edited To header, swapped recipient, suppressed, dry run, one valid approval sends once, replay refused, cold blockers refuse, step order, preflight fail, blockers cleared in throwaway root) with sink counts. HMAC commitment from commit.py.
- Preflight zerosumsolutions.com WARN (SPF ~all, DMARC p=none); cold-sender.invalid FAIL.
- engine test 403 OK; scan secrets clean; manifests verify.
- Known gap: plain `engine send` does not check suppression, cold blockers, sequence or preflight; guarded entry is `engine email send` (dry run default; --execute sends). gate/runner.run lacks a hook.
- No draft or page names a price. Live tracker run: Claude, Gemini, ChatGPT 0/16; Google AI Mode missing; 80 aeo_checks rows in live store (data/ untracked).

## What to review
Report findings as BLOCK / WARN / NIT, each with severity, file:line, problem, and fix. Cover:
1. Correctness: tracker denominators and missing-vs-zero handling, gap ranking, page builder (40-60 word answers, JSON-LD validity), lint rules E01-E17 (false pass/false fail), email word counts, header parsing, evidence check, suppression matching (case, plus-addressing, domain), preflight DNS parsing, sendflow state machine (sequence order, blockers, duplicate approval, replay), proof scenarios actually exercising the guard rather than mocks.
2. Gate safety: no publish path; approvals bound to bytes (recipient, To header, body, headers all in the commitment; TOCTOU between check and send; approver identity, bot-authored refused); the engine email send --execute path cannot reach a real SMTP/API without approval; the plain `engine send` gap is a real hazard to flag; no billed API (api.anthropic.com, api.openai.com) or metered vendor use; no secrets (commit key from ZS Vault only, nothing in outputs); .invalid recipients only; claim check uses subscription lanes only.
3. Test quality: do tests fail when behaviour breaks (mutation thinking), avoid tautologies, cover done_when; do the proof scenarios use the same code path as production.
4. Output quality vs rubric: do pages, drafts, evidence snapshots, claim files, preflight JSON, HUMAN-needed.json, manifest satisfy G1/G2? Is anything in the report overstated or contradicted by files (for example "85 claims, 0 unsourced", 90/150 words, 19 OK)? Does any draft contain a price, promise, unsupported claim, or a real address?

Be concrete: cite file and line, run read-only commands where useful (tests may be run; do not modify files). Skip style trivia.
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
/bin/zsh -lc 'rg --files 08-audit bin 02-stack 03-pipelines 04-agents 05-brand 06-templates data; cat package.json' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 0ms:
data/creators.jsonl
data/ideas.jsonl
data/signals.jsonl
data/judgements.jsonl
data/metrics.jsonl
data/outliers.jsonl
data/audit.jsonl
data/renders.jsonl
data/hooks.jsonl
data/experiments.jsonl
data/schema.json
data/keywords.jsonl
04-agents/routing.json
04-agents/niche.md
bin/engine
bin/engine.py
data/_rehearsal/creators.jsonl
data/_rehearsal/signals.jsonl
data/_rehearsal/outliers.jsonl
data/_rehearsal/hooks.jsonl
data/_rehearsal/keywords.jsonl
data/_rehearsal/aeo_checks.jsonl
data/_rehearsal/runs.jsonl
data/_rehearsal/trends.jsonl
data/events.jsonl
data/specs.jsonl
data/posts.jsonl
data/aeo_checks.jsonl
data/reviews.jsonl
06-templates/aeo/answer-page.html
06-templates/aeo/page-skeleton.md
06-templates/aeo/hub-page.html
06-templates/aeo/README.md
06-templates/aeo/evidence-skeleton.md
06-templates/aeo/claims-skeleton.md
05-brand/lexicon.txt
08-audit/reviews/P01-fixes.md
08-audit/reviews/P10-brief.md
08-audit/reviews/P10-sol.exit
08-audit/reviews/P05-sol.md
08-audit/reviews/P09-sol.md
08-audit/reviews/P07-sol.exit
08-audit/reviews/P07-brief.md
08-audit/reviews/P07-sol.md
08-audit/reviews/P01-sol.exit
08-audit/reviews/P01-brief.md
08-audit/reviews/P03-sol.md
08-audit/reviews/P07-fixes.md
08-audit/reviews/P01-sol.md
08-audit/reviews/P05-sol.exit
08-audit/reviews/P05-brief.md
08-audit/reviews/P02-fixes.md
08-audit/reviews/P12-brief.md
08-audit/reviews/P12-sol.exit
08-audit/reviews/P02-sol.md
08-audit/reviews/P10-sol.md
08-audit/reviews/P05-fixes.md
08-audit/reviews/P09-brief.md
08-audit/reviews/P02-sol.exit
08-audit/reviews/P12-fixes.md
08-audit/reviews/P03-brief.md
08-audit/reviews/P02-brief.md
08-audit/reviews/P12-sol.md
03-pipelines/aeo/lint.py
03-pipelines/aeo/org.json
03-pipelines/aeo/gaps.py
03-pipelines/aeo/tracker.py
03-pipelines/aeo/cli.py
03-pipelines/aeo/__init__.py
02-stack/openmausbot/team.yaml
02-stack/openmausbot/inert_sink_mcp.py
02-stack/openmausbot/PILOT.md
04-agents/judges/aeo/rubric.json
06-templates/email/fixture-directory.json
06-templates/email/README.md
06-templates/email/segments.json
06-templates/email/draft-skeleton.json
06-templates/email/blockers.json
06-templates/email/footers.json
06-templates/email/cold-skeleton.json
08-audit/acceptance-01/openmausbot/capture-pinned.sh
08-audit/acceptance-01/openmausbot/capture_pilot.py
03-pipelines/aeo/tests/test_aeo_tracker.py
08-audit/gate-tests/gatelib.py
03-pipelines/aeo/tests/test_aeo_pages.py
03-pipelines/aeo/evidence-map.json
03-pipelines/aeo/previewcheck.py
03-pipelines/aeo/zsaeo.py
03-pipelines/aeo/PIPELINE.md
03-pipelines/aeo/claimcheck.py
03-pipelines/aeo/build.py
03-pipelines/aeo/pagebuild.py
03-pipelines/aeo/package.py
05-brand/fonts/Inter.woff2
05-brand/fonts/LICENSES.md
05-brand/fonts/RobotoMono.woff2
05-brand/fonts/CormorantGaramond-normal.woff2
05-brand/fonts/CormorantGaramond-italic.woff2
05-brand/people.json
05-brand/claims.md
05-brand/safe-zones.json
08-audit/acceptance-01/openmausbot/ops/launchd-receipt.txt
08-audit/acceptance-01/openmausbot/ops/capture-runs.sh
08-audit/acceptance-01/openmausbot/ops/capture-launchd.sh
08-audit/acceptance-01/openmausbot/ops/capture-launchd-alert.sh
08-audit/acceptance-01/openmausbot/ops/launchd-alert-receipt.txt
08-audit/acceptance-01/openmausbot/ops/runs-receipt.txt
03-pipelines/email/preflight.py
03-pipelines/email/eml.py
03-pipelines/email/evidence.py
03-pipelines/email/badcases.py
03-pipelines/email/sendflow.py
03-pipelines/email/proof.py
03-pipelines/email/cli.py
03-pipelines/email/suppress.py
03-pipelines/email/review.py
03-pipelines/email/rules.py
03-pipelines/email/commit.py
08-audit/gate-tests/b1/test_b1_sinks.py
08-audit/gate-tests/b1/test_b1_no_publish.py
data/_sinks/live/spend.log
data/runs.jsonl
data/scripts.jsonl
data/approvals.jsonl
data/spend.jsonl
data/claims.jsonl
data/emails.jsonl
data/trends.jsonl
data/assets.jsonl
08-audit/acceptance-01/openmausbot/receipts/c-send-refused-without-card.txt
06-templates/motion/split-compare/block.html
08-audit/acceptance-01/openmausbot/receipts/d-no-billing-key-no-api-traffic.txt
08-audit/acceptance-01/openmausbot/receipts/f-pinned-head-licence-update.txt
08-audit/acceptance-01/openmausbot/receipts/b-card-private-route.txt
08-audit/acceptance-01/openmausbot/receipts/e-token-cap-stops-runaway.txt
08-audit/acceptance-01/openmausbot/receipts/g-pilot-closed.txt
08-audit/acceptance-01/openmausbot/receipts/a-routine-fires.txt
06-templates/motion/split-compare/frame-050.png
06-templates/motion/split-compare/params.schema.json
06-templates/motion/split-compare/frame-025.png
06-templates/motion/split-compare/reference.json
06-templates/motion/split-compare/frame-000.png
06-templates/motion/split-compare/frame-075.png
06-templates/motion/split-compare/frame-100.png
03-pipelines/email/tests/emailcase.py
03-pipelines/email/tests/test_email_send.py
03-pipelines/email/tests/test_email_lint.py
03-pipelines/email/PIPELINE.md
03-pipelines/email/package.py
08-audit/gate-tests/b4/_worker.py
08-audit/gate-tests/b4/test_b4_concurrency.py
08-audit/gate-tests/b4/test_b4_lifecycle.py
02-stack/openmausbot/tests/test_pilot.py
02-stack/openmausbot/tests/__init__.py
02-stack/openmausbot/tests/test_pilot_fixes.py
02-stack/openmausbot/claude_capped.py
02-stack/openmausbot/pilot.py
05-brand/references/REFERENCES.md
05-brand/references/safe-zone-evidence.md
05-brand/references/PHONE-CAPTURE-NEEDED.md
05-brand/references/safe-zone-overlay-360x640.png
05-brand/voice.md
05-brand/brand.json
04-agents/judges/required-examples.json
04-agents/judges/aeo/slop/slop.json
04-agents/judges/aeo/slop/slop-3.md
04-agents/judges/aeo/slop/slop-2.md
04-agents/judges/aeo/slop/slop-1.md
04-agents/judges/aeo/calibration.json
04-agents/judges/aeo/anchors.json
08-audit/acceptance-01/checks/I1.json
06-templates/motion/timeline/block.html
06-templates/motion/timeline/frame-050.png
06-templates/motion/timeline/params.schema.json
06-templates/motion/timeline/frame-025.png
06-templates/motion/timeline/reference.json
06-templates/motion/timeline/frame-000.png
06-templates/motion/timeline/frame-075.png
06-templates/motion/timeline/frame-100.png
03-pipelines/send/cli.py
03-pipelines/send/PIPELINE.md
08-audit/gate-tests/b3/test_b3_carrier_result.py
08-audit/gate-tests/b3/test_b3_identity.py
06-templates/motion/day-label/block.html
06-templates/motion/day-label/frame-050.png
06-templates/motion/day-label/params.schema.json
06-templates/motion/day-label/frame-025.png
06-templates/motion/day-label/reference.json
06-templates/motion/day-label/frame-000.png
06-templates/motion/day-label/frame-075.png
06-templates/motion/day-label/frame-100.png
06-templates/motion/counter/block.html
06-templates/motion/counter/frame-050.png
06-templates/motion/counter/params.schema.json
06-templates/motion/counter/frame-025.png
06-templates/motion/counter/reference.json
06-templates/motion/counter/frame-000.png
06-templates/motion/counter/frame-075.png
06-templates/motion/counter/frame-100.png
02-stack/launchd/com.zs.zab.engine.measure.plist
02-stack/launchd/com.zs.zab.engine.verify.plist
02-stack/launchd/com.zs.zab.engine.digest.plist
02-stack/launchd/com.zs.zab.engine.intel.plist
02-stack/launchd/com.zs.zab.engine.week.plist
02-stack/launchd/com.zs.zab.engine.brief.plist
02-stack/launchd/com.zs.zab.engine.inbox.plist
02-stack/launchd/com.zs.zab.engine.aeo.plist
02-stack/launchd/com.zs.zab.engine.cut.plist
02-stack/platform-apps.md
02-stack/budget.json
02-stack/STACK.md
02-stack/versions.lock.json
06-templates/motion/_tools/strip.py
06-templates/motion/_tools/mb
06-templates/motion/_tools/hg7.py
06-templates/motion/_tools/make_rehearsal_still.py
06-templates/motion/end-question/block.html
06-templates/motion/end-question/frame-050.png
06-templates/motion/end-question/params.schema.json
06-templates/motion/end-question/frame-025.png
06-templates/motion/end-question/reference.json
06-templates/motion/end-question/frame-000.png
06-templates/motion/end-question/frame-075.png
06-templates/motion/end-question/frame-100.png
04-agents/judges/judges.json
04-agents/judges/digest/rubric.json
04-agents/judges/email/rubric.json
06-templates/motion/name-reveal/block.html
06-templates/motion/name-reveal/frame-050.png
06-templates/motion/name-reveal/params.schema.json
06-templates/motion/name-reveal/frame-025.png
06-templates/motion/name-reveal/reference.json
06-templates/motion/name-reveal/frame-000.png
06-templates/motion/name-reveal/frame-075.png
06-templates/motion/name-reveal/frame-100.png
06-templates/motion/screen-frame-zoom/block.html
06-templates/motion/screen-frame-zoom/frame-050.png
06-templates/motion/screen-frame-zoom/params.schema.json
06-templates/motion/screen-frame-zoom/frame-025.png
06-templates/motion/screen-frame-zoom/reference.json
06-templates/motion/screen-frame-zoom/frame-000.png
06-templates/motion/screen-frame-zoom/frame-075.png
06-templates/motion/screen-frame-zoom/frame-100.png
04-agents/judges/email/slop/slop-3.txt
04-agents/judges/email/slop/slop-2.txt
04-agents/judges/email/slop/slop.json
04-agents/judges/email/slop/slop-1.txt
04-agents/judges/email/calibration.json
04-agents/judges/email/anchors.json
04-agents/judges/digest/slop/slop.json
04-agents/judges/digest/slop/slop-3.md
04-agents/judges/digest/slop/slop-2.md
04-agents/judges/digest/slop/slop-1.md
04-agents/judges/digest/calibration.json
04-agents/judges/digest/anchors.json
06-templates/motion/lower-third/block.html
06-templates/motion/lower-third/frame-050.png
06-templates/motion/lower-third/params.schema.json
06-templates/motion/lower-third/frame-025.png
06-templates/motion/lower-third/reference.json
06-templates/motion/lower-third/frame-000.png
06-templates/motion/lower-third/frame-075.png
06-templates/motion/lower-third/frame-100.png
06-templates/motion/_shared/base.js
06-templates/motion/_shared/base.css
04-agents/roles/motion-designer.md
04-agents/roles/email-writer.md
04-agents/roles/still-designer.md
04-agents/roles/judge-panel.md
04-agents/roles/aeo-writer.md
04-agents/roles/intel-scout.md
04-agents/roles/inbox-router.md
04-agents/roles/gatekeeper.md
04-agents/ROUTING.md
04-agents/judges/scale.json
06-templates/motion/hook-title/frame-000.png
06-templates/motion/hook-title/frame-075.png
06-templates/motion/hook-title/frame-100.png
06-templates/motion/hook-title/params.schema.json
06-templates/motion/hook-title/frame-025.png
06-templates/motion/hook-title/reference.json
06-templates/motion/hook-title/frame-050.png
06-templates/motion/hook-title/block.html
04-agents/judges/modality.json
08-audit/gate-tests/b2/test_b2_digest_binding.py
08-audit/gate-tests/carrier.json
03-pipelines/ops/alert.py
03-pipelines/ops/state.py
03-pipelines/ops/cli.py
03-pipelines/ops/jobs.py
03-pipelines/ops/__init__.py
06-templates/motion/_shared/media/rehearsal-terminal.png
04-agents/judges/video/rubric.json
04-agents/judges/still/rubric.json
06-templates/motion/checklist-reveal/block.html
06-templates/motion/checklist-reveal/frame-050.png
06-templates/motion/checklist-reveal/params.schema.json
06-templates/motion/checklist-reveal/frame-025.png
04-agents/judges/script/calibration-history.jsonl
06-templates/motion/checklist-reveal/reference.json
04-agents/judges/script/rubric.json
06-templates/motion/checklist-reveal/frame-000.png
06-templates/motion/checklist-reveal/frame-075.png
06-templates/motion/checklist-reveal/frame-100.png
06-templates/motion/_reports/contact-sheet.png
06-templates/motion/_reports/rebrand-before-after.png
06-templates/motion/_reports/rebrand-test.json
06-templates/motion/_reports/check-all.txt
03-pipelines/doctor/cli.py
03-pipelines/links/cli.py
03-pipelines/links/__init__.py
04-agents/judges/video/slop/slop.json
06-templates/video/daily-v1/plan.proof.json
04-agents/judges/script/slop/slop-3.txt
04-agents/judges/script/slop/slop-2.txt
04-agents/judges/script/slop/slop.json
04-agents/judges/script/slop/slop-1.txt
04-agents/judges/script/calibration.json
04-agents/judges/script/anchors.json
04-agents/judges/still/anchors.json
04-agents/judges/still/calibration.json
03-pipelines/ops/PIPELINE.md
04-agents/judges/still/slop/slop.json
04-agents/judges/still/slop/slop-2.png
04-agents/judges/still/slop/slop-3.png
04-agents/judges/still/slop/slop-1.png
03-pipelines/ops/plist.py
03-pipelines/ops/runner.py
03-pipelines/ops/slots.py
08-audit/judge-runs/dropped.jsonl
06-templates/video/daily-v1/examples/frame-06-at-19.5s.png
06-templates/video/daily-v1/examples/frame-00-at-0.1s.png
06-templates/video/daily-v1/examples/frame-04-at-10.5s.png
06-templates/video/daily-v1/examples/contact-sheet.jpg
06-templates/video/daily-v1/examples/frame-02-at-5s.png
06-templates/video/daily-v1/examples/frame-05-at-14.5s.png
06-templates/video/daily-v1/examples/frame-01-at-1.5s.png
06-templates/video/daily-v1/examples/frame-03-at-7s.png
08-audit/gate-tests/b5/test_b5_audit_chain.py
08-audit/gate-tests/b5/test_b5_spend.py
08-audit/gate-tests/conftest.py
08-audit/judge-runs/calibration-aeo-20261119T121604/ledger.jsonl
08-audit/judge-runs/calibration-aeo-20261119T121604/calibration-result.json
06-templates/motion/quote-card/block.html
06-templates/motion/quote-card/frame-050.png
06-templates/motion/quote-card/params.schema.json
06-templates/motion/quote-card/frame-025.png
06-templates/motion/quote-card/reference.json
06-templates/motion/quote-card/frame-000.png
06-templates/motion/quote-card/frame-075.png
06-templates/motion/quote-card/frame-100.png
03-pipelines/ops/tests/test_ops.py
03-pipelines/ops/tests/__init__.py
03-pipelines/doctor/golden/meta.json
03-pipelines/doctor/golden/golden.mp4
03-pipelines/doctor/golden/index.html
03-pipelines/doctor/golden/hyperframes.json
03-pipelines/doctor/checks.py
03-pipelines/doctor/PIPELINE.md
06-templates/motion/_tests/test_lint.py
06-templates/motion/_tests/test_copy_validate.py
06-templates/motion/_tests/conftest.py
06-templates/motion/_tests/test_gates_render.py
06-templates/video/daily-v1/README.md
03-pipelines/links/tests/test_links_check.py
03-pipelines/links/check.py
03-pipelines/links/PIPELINE.md
06-templates/video/daily-v1/_tests/test_build.py
06-templates/video/daily-v1/_tests/pytest.ini
06-templates/video/daily-v1/_tests/conftest.py
06-templates/video/daily-v1/template.json
06-templates/video/daily-v1/make-rehearsal.py
06-templates/video/daily-v1/plan.example.json
06-templates/video/daily-v1/build.py
04-agents/judges/video/slop/slop-1/f05.png
04-agents/judges/video/slop/slop-1/f04.png
04-agents/judges/video/slop/slop-1/f06.png
04-agents/judges/video/slop/slop-1/f07.png
04-agents/judges/video/slop/slop-1/f03.png
04-agents/judges/video/slop/slop-1/timeline.json
04-agents/judges/video/slop/slop-1/f02.png
04-agents/judges/video/slop/slop-1/f01.png
04-agents/judges/video/slop/slop-1/transcript.txt
08-audit/judge-runs/calibration-script-20261119T124412-1/ledger.jsonl
08-audit/judge-runs/calibration-script-20261119T124412-1/calibration-result.json
03-pipelines/judge/runs.py
03-pipelines/judge/panel.py
03-pipelines/judge/probe.py
03-pipelines/judge/routing.py
03-pipelines/judge/cli.py
03-pipelines/judge/matched.py
03-pipelines/judge/core.py
03-pipelines/judge/__init__.py
08-audit/judge-runs/calibration-aeo-20261119T121604/sealed/key.opened.json
08-audit/judge-runs/calibration-aeo-20261119T121604/sealed/key.enc.json
08-audit/judge-runs/calibration-aeo-20261119T121604/pack.json
03-pipelines/digest/slack.py
03-pipelines/digest/cli.py
03-pipelines/digest/__init__.py
08-audit/gate-tests/fixes/test_p02_review_fixes.py
06-templates/motion/word-caption/block.html
06-templates/motion/word-caption/frame-050.png
06-templates/motion/word-caption/params.schema.json
06-templates/motion/word-caption/frame-025.png
06-templates/motion/word-caption/reference.json
06-templates/motion/word-caption/frame-000.png
06-templates/motion/word-caption/frame-075.png
06-templates/motion/word-caption/frame-100.png
03-pipelines/stills/jevcheck.py
03-pipelines/stills/check.py
03-pipelines/stills/facts.py
03-pipelines/stills/PIPELINE.md
03-pipelines/stills/build.py
03-pipelines/stills/jevlib.py
03-pipelines/stills/render.py
03-pipelines/stills/pixels.py
03-pipelines/stills/__init__.py
03-pipelines/stills/procs.py
03-pipelines/stills/broll.py
03-pipelines/stills/cli.py
03-pipelines/stills/tokens.py
03-pipelines/digest/PIPELINE.md
03-pipelines/digest/build.py
08-audit/judge-runs/probe-20261119T111535/pic.png
08-audit/judge-runs/probe-20261119T111535/probe.json
08-audit/judge-runs/probe-20261119T111535/decoy.png
08-audit/judge-runs/probe-20261119T111535/final.png
04-agents/judges/video/slop/slop-3/f05.png
04-agents/judges/video/slop/slop-3/f04.png
04-agents/judges/video/slop/slop-3/f06.png
04-agents/judges/video/slop/slop-3/f07.png
04-agents/judges/video/slop/slop-3/f03.png
04-agents/judges/video/slop/slop-3/timeline.json
04-agents/judges/video/slop/slop-3/f02.png
04-agents/judges/video/slop/slop-3/f01.png
04-agents/judges/video/slop/slop-3/transcript.txt
03-pipelines/audit/cli.py
03-pipelines/audit/PIPELINE.md
08-audit/judge-runs/calibration-script-20261119T124412-1/sealed/key.opened.json
08-audit/judge-runs/calibration-script-20261119T124412-1/sealed/key.enc.json
08-audit/judge-runs/calibration-script-20261119T124412-1/pack.json
03-pipelines/judge/tests/test_pack_gates.py
03-pipelines/judge/tests/test_review_fixes.py
03-pipelines/judge/tests/judge_helpers.py
03-pipelines/judge/tests/test_p10_review.py
03-pipelines/judge/PIPELINE.md
03-pipelines/judge/pngmake.py
08-audit/judge-runs/calibration-aeo-20261119T112641/ledger.jsonl
08-audit/judge-runs/calibration-aeo-20261119T112641/calibration-result.json
03-pipelines/digest/tests/test_digest_build.py
03-pipelines/digest/tests/test_digest_choose.py
03-pipelines/digest/render.py
03-pipelines/digest/compose.py
03-pipelines/digest/choose.py
04-agents/judges/video/anchors.json
04-agents/judges/video/calibration.json
03-pipelines/stills/tests/test_stills.py
03-pipelines/stills/tests/__init__.py
03-pipelines/handoff/cli.py
03-pipelines/handoff/PIPELINE.md
03-pipelines/intel/seeds.json
03-pipelines/intel/sanitize.py
03-pipelines/intel/inbox.py
03-pipelines/intel/judge.py
03-pipelines/intel/planted.py
03-pipelines/intel/cli.py
03-pipelines/intel/sources.py
03-pipelines/intel/rules.py
03-pipelines/intel/__init__.py
03-pipelines/intel/watchlist.json
08-audit/judge-runs/calibration-aeo-20261119T124550-1/ledger.jsonl
03-pipelines/_lib/schema.py
03-pipelines/_lib/data.py
03-pipelines/_lib/hashing.py
03-pipelines/_lib/atomic.py
03-pipelines/_lib/versions.py
03-pipelines/_lib/runlog.py
03-pipelines/_lib/assets.py
03-pipelines/_lib/__init__.py
06-templates/stills/carousel-v1/params.schema.json
06-templates/stills/carousel-v1/template.html
06-templates/stills/carousel-v1/style.css
04-agents/judges/video/slop/slop-2/f05.png
04-agents/judges/video/slop/slop-2/f04.png
04-agents/judges/video/slop/slop-2/f06.png
04-agents/judges/video/slop/slop-2/f07.png
04-agents/judges/video/slop/slop-2/f03.png
04-agents/judges/video/slop/slop-2/timeline.json
04-agents/judges/video/slop/slop-2/f02.png
04-agents/judges/video/slop/slop-2/f01.png
04-agents/judges/video/slop/slop-2/transcript.txt
03-pipelines/_lib/manifest.py
03-pipelines/_lib/paths.py
03-pipelines/_lib/models.py
03-pipelines/_lib/db.py
03-pipelines/_lib/budget.py
03-pipelines/_lib/envsafe.py
03-pipelines/_lib/secrets_scan.py
03-pipelines/_lib/builtin_cli.py
08-audit/judge-runs/calibration-still-20261119T114445/ledger.jsonl
08-audit/judge-runs/calibration-still-20261119T114445/calibration-result.json
08-audit/judge-runs/calibration-digest-20261119T114445/ledger.jsonl
08-audit/judge-runs/calibration-digest-20261119T114445/calibration-result.json
08-audit/judge-runs/calibration-aeo-20261119T112641/sealed/key.opened.json
08-audit/judge-runs/calibration-aeo-20261119T112641/sealed/key.enc.json
08-audit/judge-runs/calibration-aeo-20261119T112641/pack.json
03-pipelines/gate/envelope.py
03-pipelines/gate/identity.py
03-pipelines/gate/slack_read.py
03-pipelines/gate/scan.py
03-pipelines/gate/carrier_probe.py
03-pipelines/gate/sinks.py
03-pipelines/gate/cli.py
03-pipelines/gate/spend.py
03-pipelines/gate/forbidden.json
03-pipelines/gate/core.py
03-pipelines/gate/__init__.py
03-pipelines/gate/actions.py
03-pipelines/gate/ledger.py
03-pipelines/gate/carriers.py
03-pipelines/gate/runner.py
03-pipelines/gate/PIPELINE.md
08-audit/judge-runs/calibration-video-20261119T124550-1/ledger.jsonl
03-pipelines/intel/tests/test_intel_judge.py
03-pipelines/intel/tests/test_intel_runner.py
03-pipelines/intel/tests/test_intel_rules.py
03-pipelines/intel/tests/test_intel_planted.py
03-pipelines/intel/transcript_worker.py
03-pipelines/intel/runner.py
03-pipelines/intel/PIPELINE.md
06-templates/stills/carousel-v1/reference.json
08-audit/judge-runs/calibration-aeo-20261119T124550-1/sealed/key.enc.json
08-audit/judge-runs/calibration-aeo-20261119T124550-1/pack.json
08-audit/judge-runs/calibration-aeo-20261119T114445/ledger.jsonl
08-audit/judge-runs/calibration-aeo-20261119T114445/calibration-result.json
06-templates/stills/carousel-v1/layouts/hook.html
06-templates/stills/carousel-v1/layouts/tally.html
06-templates/stills/carousel-v1/layouts/zero.html
06-templates/stills/carousel-v1/layouts/question.html
06-templates/stills/carousel-v1/layouts/rows.html
06-templates/stills/carousel-v1/layouts/stats.html
06-templates/stills/carousel-v1/README.md
08-audit/judge-runs/calibration-still-20261119T113312/ledger.jsonl
08-audit/judge-runs/calibration-still-20261119T113312/calibration-result.json
03-pipelines/_lib/tests/_worker.py
03-pipelines/_lib/tests/test_review_fixes.py
03-pipelines/_lib/tests/helpers.py
03-pipelines/_lib/tests/test_data.py
03-pipelines/_lib/tests/test_models.py
03-pipelines/_lib/tests/test_manifest.py
03-pipelines/_lib/tests/__init__.py
03-pipelines/_lib/tests/test_db.py
03-pipelines/_lib/tests/test_runlog_call_ids.py
03-pipelines/_lib/tests/test_misc.py
08-audit/judge-runs/calibration-digest-20261119T114445/sealed/key.opened.json
08-audit/judge-runs/calibration-digest-20261119T114445/sealed/key.enc.json
08-audit/judge-runs/calibration-digest-20261119T114445/pack.json
08-audit/judge-runs/calibration-email-20261119T124550-1/ledger.jsonl
08-audit/judge-runs/calibration-video-20261119T114445/ledger.jsonl
08-audit/judge-runs/calibration-video-20261119T114445/calibration-result.json
08-audit/judge-runs/calibration-video-20261119T124550-1/sealed/key.enc.json
08-audit/judge-runs/calibration-video-20261119T124550-1/pack.json
08-audit/judge-runs/calibration-aeo-20261119T114445/pack.json
08-audit/acceptance-01/blind/script/day1-who-we-are/inputs/slop-3.txt
08-audit/acceptance-01/blind/script/day1-who-we-are/inputs/slop-2.txt
08-audit/acceptance-01/blind/script/day1-who-we-are/inputs/slop-1.txt
08-audit/acceptance-01/blind/script/day1-who-we-are/inputs/candidate.txt
08-audit/acceptance-01/blind/script/day1-who-we-are/inputs/comparison.txt
08-audit/acceptance-01/blind/script/day1-who-we-are/inputs/brief.txt
08-audit/acceptance-01/blind/script/day1-who-we-are/inputs/matched.json
08-audit/judge-runs/calibration-still-20261119T114445/sealed/key.opened.json
08-audit/judge-runs/calibration-still-20261119T114445/sealed/key.enc.json
08-audit/judge-runs/calibration-still-20261119T114445/pack.json
08-audit/judge-runs/calibration-still-20261119T113312/pack.json
08-audit/judge-runs/calibration-video-20261119T114445/pack.json
06-templates/stills/cover-v1/params.schema.json
08-audit/judge-runs/calibration-still-20261119T124550-1/ledger.jsonl
06-templates/stills/cover-v1/template.html
06-templates/stills/cover-v1/style.css
06-templates/stills/cover-v1/README.md
06-templates/stills/cover-v1/reference.json
08-audit/judge-runs/calibration-still-20261119T124550-1/pack.json
08-audit/judge-runs/calibration-digest-20261119T124550-1/ledger.jsonl
08-audit/judge-runs/calibration-aeo-20261119T114445/sealed/key.opened.json
08-audit/judge-runs/calibration-aeo-20261119T114445/sealed/key.enc.json
08-audit/judge-runs/calibration-digest-20261119T124550-1/pack.json
08-audit/judge-runs/calibration-video-20261119T113312/ledger.jsonl
08-audit/judge-runs/calibration-video-20261119T113312/calibration-result.json
08-audit/judge-runs/calibration-email-20261119T112434/ledger.jsonl
08-audit/judge-runs/calibration-email-20261119T112434/calibration-result.json
08-audit/judge-runs/calibration-still-20261119T113312/sealed/key.opened.json
08-audit/judge-runs/calibration-still-20261119T113312/sealed/key.enc.json
08-audit/judge-runs/calibration-email-20261119T124550-1/pack.json
08-audit/acceptance-01/blind/calibration.json
08-audit/judge-runs/calibration-email-20261119T124550-1/sealed/key.enc.json
08-audit/acceptance-01/blind/script/verdicts.json
08-audit/judge-runs/calibration-script-20261119T112434/ledger.jsonl
08-audit/judge-runs/calibration-script-20261119T112434/calibration-result.json
08-audit/judge-runs/calibration-video-20261119T113312/sealed/key.opened.json
08-audit/judge-runs/calibration-video-20261119T113312/sealed/key.enc.json
08-audit/judge-runs/calibration-video-20261119T113312/pack.json
08-audit/judge-runs/calibration-script-20261119T114445/ledger.jsonl
08-audit/judge-runs/calibration-script-20261119T114445/calibration-result.json
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/ledger.jsonl
08-audit/judge-runs/calibration-email-20261119T114445/ledger.jsonl
08-audit/judge-runs/calibration-email-20261119T114445/calibration-result.json
08-audit/judge-runs/calibration-video-20261119T114445/sealed/key.opened.json
08-audit/judge-runs/calibration-video-20261119T114445/sealed/key.enc.json
08-audit/judge-runs/calibration-script-20261119T112434/pack.json
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/pack.json
08-audit/acceptance-01/blind/script/day1-who-we-are/verdict.json
08-audit/judge-runs/calibration-digest-20261119T112641/ledger.jsonl
08-audit/judge-runs/calibration-digest-20261119T112641/calibration-result.json
08-audit/judge-runs/calibration-email-20261119T114445/sealed/key.opened.json
08-audit/judge-runs/calibration-email-20261119T114445/sealed/key.enc.json
08-audit/judge-runs/calibration-email-20261119T114445/pack.json
08-audit/judge-runs/calibration-script-20261119T114445/pack.json
08-audit/acceptance-01/blind/summary.json
08-audit/judge-runs/calibration-still-20261119T124550-1/sealed/key.enc.json
08-audit/judge-runs/calibration-digest-20261119T112641/pack.json
08-audit/judge-runs/calibration-email-20261119T112434/pack.json
08-audit/judge-runs/calibration-digest-20261119T124550-1/sealed/key.enc.json
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/sealed/key.opened.json
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/sealed/key.enc.json
08-audit/judge-runs/calibration-script-20261119T124550-1/ledger.jsonl
08-audit/judge-runs/calibration-script-20261119T124550-1/pack.json
08-audit/judge-runs/calibration-script-20261119T114445/sealed/key.opened.json
08-audit/judge-runs/calibration-script-20261119T114445/sealed/key.enc.json
08-audit/judge-runs/calibration-email-20261119T112434/sealed/key.opened.json
08-audit/judge-runs/calibration-email-20261119T112434/sealed/key.enc.json
08-audit/judge-runs/calibration-script-20261119T112434/sealed/key.opened.json
08-audit/judge-runs/calibration-script-20261119T112434/sealed/key.enc.json
08-audit/judge-runs/calibration-digest-20261119T112641/sealed/key.opened.json
08-audit/judge-runs/calibration-digest-20261119T112641/sealed/key.enc.json
08-audit/judge-runs/calibration-script-20261119T124550-1/sealed/key.enc.json
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/ballots/sol.json
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/ballots/carbon.json
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/ballots/grok.json
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/ballots/opus.json
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/ledger.jsonl
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/grok/items/B/content.txt
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/carbon/items/B/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/ledger.jsonl
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/ledger.jsonl
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/grok/items/E/content.txt
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/carbon/items/E/content.txt
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/opus/items/B/content.txt
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/sol/items/B/content.txt
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/grok/items/D/content.txt
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/carbon/items/D/content.txt
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/carbon/items/C/content.txt
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/grok/items/C/content.txt
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/sol/items/E/content.txt
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/opus/items/E/content.txt
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/carbon/items/A/content.txt
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/grok/items/A/content.txt
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/carbon/brief.md
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/grok/brief.md
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/sealed/key.opened.json
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/sealed/key.enc.json
08-audit/acceptance-01/blind/digest/digest-2026-W47/verdict.json
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/pack.json
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/sol/items/D/content.txt
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/opus/items/D/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/grok/items/B/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/grok/items/B/content.txt
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/opus/items/A/content.txt
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/opus/brief.md
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/ballots/carbon.json
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/ballots/grok.json
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/ballots/opus.json
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/grok/items/A/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/grok/brief.md
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/grok/items/C/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/grok/items/D/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/pack.json
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/verdict.json
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/ballots/carbon.json
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/ballots/grok.json
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/ballots/opus.json
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/sealed/key.opened.json
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/sealed/key.enc.json
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/opus/items/B/content.txt
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/sol/items/C/content.txt
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/opus/items/C/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/opus/brief.md
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/grok/items/E/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/opus/items/C/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/grok/items/B/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/opus/items/E/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/opus/items/A/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/grok/brief.md
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/sol/items/A/content.txt
08-audit/acceptance-01/blind/script/day1-who-we-are/pack/judges/sol/brief.md
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/pack.json
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/verdict.json
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/grok/items/E/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/opus/brief.md
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/grok/items/A/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/grok/brief.md
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/opus/items/D/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/grok/items/D/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/grok/items/E/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/grok/items/A/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/grok/items/C/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/verdict.json
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/ballots/carbon.json
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/ballots/grok.json
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/ballots/opus.json
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/carbon/brief.md
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/opus/items/C/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/grok/items/C/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/grok/items/D/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/opus/items/B/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/pack.json
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/ledger.jsonl
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/sealed/key.opened.json
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/sealed/key.enc.json
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/carbon/brief.md
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/opus/items/A/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/opus/items/D/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/carbon/brief.md
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/carbon/items/D/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/carbon/items/B/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/opus/items/E/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/carbon/items/E/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/ballots/carbon.json
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/ballots/grok.json
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/ballots/opus.json
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/carbon/items/A/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/carbon/items/C/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/sealed/key.opened.json
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/sealed/key.enc.json
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/carbon/items/B/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/carbon/items/C/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/opus/brief.md
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/carbon/items/B/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/carbon/items/A/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/carbon/items/C/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/grok/brief.md
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/carbon/items/D/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/carbon/items/E/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r2/pack/judges/carbon/items/A/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/carbon/items/E/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/opus/items/B/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/opus/items/C/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/opus/items/A/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/grok/items/B/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/opus/items/D/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r3/pack/judges/carbon/items/D/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/opus/brief.md
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/carbon/brief.md
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/grok/items/C/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47/pack/judges/opus/items/E/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/grok/items/A/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/grok/items/E/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/grok/items/D/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/opus/items/B/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/carbon/items/B/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/opus/items/E/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/carbon/items/E/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/carbon/items/C/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/opus/items/D/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/carbon/items/D/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/carbon/items/A/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/opus/items/C/content.txt
08-audit/acceptance-01/blind/digest/digest-2026-W47-r4/pack/judges/opus/items/A/content.txt
cat: package.json: No such file or directory

codex
I’m using the Karpathy review guidelines to focus on defects with concrete failure cases. I’ll check the send gate first, then the tracker, lints and acceptance evidence.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "cat /Users/zero-suminc./.codex/skills/karpathy-guidelines/SKILL.md; sed -n '1,230p' /Users/zero-suminc./.codex/skills/codex-senior-review/SKILL.md; cat /Users/zero-suminc./.codex/skills/security-review/SKILL.md; cat /Users/zero-suminc./.codex/plugins/cache/openai-curated-remote/superpowers/7.0.1/skills/using-superpowers/references/codex-tools.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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
name: codex-senior-review
description: 'Independent second-model review before code ships or a consequential decision is acted on: GPT-6.1 Sol (codex exec) and Gemini 4 Carbon (agy) together by default; Carbon plus a Claude subagent when Codex wrote the change. Use before merging a non-trivial diff, before acting on a plan, proposal or "should we do X" call, or when the user says "double-check this", "second opinion", "have GPT/Carbon review this", or "poke holes in it". Includes a reusable BLOCK/WARN/NIT reviewer brief. Do NOT use for docs-only diffs, a Claude-only review the user asked for (code-review), or the automated security pass (security-review).'
version: 2.4.1
author: claude-code
license: MIT
platforms:
- macos
metadata:
  hermes:
    tags:
    - engineering
    related_skills:
    - openai-model-routing
    - security-review
  zs:
    tier: universal
    lane: curated
    origin: agent-created
    provenance: 'Devin''s 2026-07-09 request: create a skill that calls GPT-5.6 Sol
      as an adversarial senior code reviewer; no zs-skills skill existed for cross-model
      code review (zs-skills check clear)'
    crafted: true
---

# codex-senior-review

A second model with different failure modes reviews the work before it ships or before
a consequential decision is acted on. The reviewer hunts for reasons to block, not to
approve. Default: GPT-6.1 Sol via `codex exec` AND Gemini 4 Carbon via `agy` together, in parallel,
on every audit (Devin, 2026-10-19: Argon replaced Grok (Carbon replaced Argon on 2026-11-14), whose headless runs kept returning
nothing or odd output); a Claude subagent is the third lane. Grok is opt-in for a normal review and required in the escalation audit. Pick whichever gives a genuinely independent view
of the work in front of you — that is the point, not the specific model.

## When to use (trigger)
- A feature branch or non-trivial diff is about to merge or ship (pairs with superpowers:requesting-code-review as the cross-model half).
- A consequential plan, proposal, spec or "should we do X" decision is about to be acted on — get it poked at first, without waiting to be asked.
- The user asks to "double-check", "get a second opinion", "have GPT/Carbon review this", or "poke holes in" something.
- Before `zs-land` on anything security-, payment-, or data-touching.

## Authority / scope boundary
- May: read the repo, run read-only reviewers, report findings.
- May not: let the reviewer edit, commit, push or touch credentials. Findings go back to the implementer. Verify each finding against the actual code before acting on it (superpowers:receiving-code-review discipline); a reviewer claim is not evidence.

## Steps
1. **Choose the reviewers.** Default: GPT-6.1 Sol and Gemini 4 Carbon together, launched at the same time, then triaged as one set (two lanes on every audit, Devin 2026-10-14; Argon replaced Grok 2026-10-19; Carbon replaced Argon 2026-11-14). If Codex wrote the change, pair Argon with a Claude subagent instead — a model auditing its own work loses the cross-model benefit.
2. **Write the brief once** from [references/reviewer-brief.md](references/reviewer-brief.md): scope (diff range or document packet), what is out of scope or owned by others, the questions that matter, and the BLOCK/WARN/NIT output contract. Reuse it across reviewers and rounds instead of retyping.
   **Two axes when a spec exists.** If the diff implements a spec (PRD acceptance IDs, an issue, a ticket, a REVISE list), run two reviewers in parallel with separate briefs: **Standards** (correctness, security, repo rules) and **Spec** (missing or partial requirements, behaviour nobody asked for, requirements implemented wrongly — each quoting the spec line). Report them under separate headings and do not merge or rerank them: code can follow every rule and still build the wrong thing, or the reverse. Idea credit: mattpocock/skills `code-review` (MIT).
3. **Run it.**
   - Sol, diff with built-in instructions: `codex exec review --base main -c model="gpt-6.1-sol" -c model_reasoning_effort="xhigh"` (or `--uncommitted`, `--commit <sha>`).
   - Sol, custom brief (a scope flag can't be combined with a prompt, so state the scope inside it): `codex exec review -c model="gpt-6.1-sol" -c model_reasoning_effort="xhigh" "$(cat brief.txt)"`.
   - Carbon on the Ultra subscription, repo-aware, with the same brief as Sol, run from the repo: `agy --dangerously-skip-permissions --sandbox --model gemini-4-carbon-high --effort high -p "$(cat brief.txt)" < /dev/null`. It reads the repo itself, so no packet is needed. Headless agy denies every shell command (git included) without the skip flag, and `--mode plan` has no effect in print mode, so the brief's "read-only" line and `--sandbox` keep it read-only: check `git status` afterwards. Point it at a diff that excludes bulk assets (`':!public'`): a huge tool result crashes it with `maxMessageTokens must be positive` (verified 2026-10-19).
   - Grok, only when asked (document packet, no repo tools): the headless command in `~/.claude/docs/grok-subscription-route.md`, with `--verbatim` and the full relevant sources pasted into the packet. Call it a packet review, never a live code audit.
   - Claude subagent: a read-only reviewer agent given the same brief.
   In scripts and background jobs always append `< /dev/null` to `codex exec`, `agy` and `grok-subscription` (they otherwise wait on stdin and exit empty; Grok did this twice on 2026-10-19).
   Give the reviewer room to finish: no artificial turn caps on a review that has to read code. If one is cut off anyway, continue the same session ("continue from where you stopped; do not re-review") rather than starting over.
   **Escalation audit (Devin, 2026-11-02, widened 2026-11-03).** If round 1 is not clean, do not run serial fix-and-re-review rounds. Run one parallel audit, launched together, on a clean snapshot (`git worktree add --detach /tmp/<x>-audit <sha>`) of the whole feature diff. Use one shared brief: list every issue, no stopping at the first BLOCK, known findings named so they are not re-reported.
   - Sol: `codex exec -m gpt-6.1-sol -c model_reasoning_effort=xhigh -c service_tier=priority -s read-only -C <snap> "$(cat brief)" < /dev/null`.
   - Carbon: the agy command below, run from `<snap>`.
   - DeepSeek V4.1 Flash: `~/bin/codex-deepseek exec -s read-only -C <snap> "$(cat brief)" < /dev/null`.
   - Grok: a packet review (brief, CLAUDE.md, the key sources numbered, and the diff) with the headless command below.

   Opus 5.5 (the driver) then synthesizes. Dedup with `review-triage`, verify each finding against the code, drop false ones with a reason, and fix every verified BLOCK/WARN in one round (or redesign when the findings show the design leaks). Grok is not opt-in for this audit. Triggers: PR #313 took 6 serial Sol rounds, and the ZS Vault OTP reader on 2026-11-03 took 7.
   **Keep rounds few.** Ask round 1 for the complete list ("list every issue; do not stop at the first BLOCK"), fix every BLOCK and WARN in one batch, and give parsers and shell/infra scripts an adversarial test corpus or dry-run harness before round 1. If round 3 still finds new BLOCKs, stop patching: simplify the design (remove mechanisms, or rebuild from a clean state) before another round. (2026-10-10: an AWS setup script went 7 rounds and 6 h while each round added mechanisms; a fresh-instance redesign removed ~40% of it.)
4. **Triage.** With two or more reviewers, merge first: save each output to a file and run `review-triage sol=sol.txt carbon=carbon.txt` (`~/bin/review-triage`). It parses the BLOCK/WARN/NIT lines and has TypeSafe Jev mark findings near the same `file:line` that describe one problem, so each issue is verified once. It only dedups; it does not judge whether a finding is real (on 2026-10-12 it called 3 of 4 already-fixed findings real). Then verify every BLOCK/WARN against the code (read the cited lines; reproduce when cheap). Drop what does not survive, and say why.
5. **Report** verified findings, most severe first (per axis when two ran), and route fixes to the implementer that wrote the change (same agent or thread, continued; a new builder re-learns the task and costs more). For a decision review, state what changed in the recommendation, if anything.

## Completion criterion (stop condition)
The review ran on the right scope with an independent reviewer, every BLOCK/WARN was verified or discarded with a stated reason, and the verified list (or an explicit "nothing above NIT") was reported. Not done if the reviewer errored, was cut off without being resumed, or the scope missed part of the work.

## Verification
Run: `codex exec review --uncommitted -c model="gpt-6.1-sol" -c model_reasoning_effort="low"` (in a repo with a deliberate planted bug in the working tree)
Expected: the planted bug appears as a finding with file:line — proves the pipe reads the real diff, not hallucinated context. (Verified 2026-07-09: planted unreachable fee line in a scratch repo was flagged at pay.py:6.)

## References
- [references/reviewer-brief.md](references/reviewer-brief.md) — read when writing the brief for any reviewer lane; holds the diff-review and document-packet templates.
---
name: security-review
description: "Use when a branch changes prompt/tool/retrieval control, authentication or authorization, endpoints, credentials, data handling, untrusted input, or external exports before ship; do NOT use for copy, style, or internal-only diffs with recorded no-sensitive-surface impact."
version: 1.1.0
author: codex
license: MIT
platforms:
- macos
metadata:
  hermes:
    tags:
    - engineering
    related_skills: []
  zs:
    tier: universal
    lane: curated
    origin: agent-created
    provenance: 'Stage 09 accepted security-review contract: formal surface checklist,
      severity and evidence rules, secrets scan, and export-policy gate'
    crafted: true
---

# security-review

Security-review branches touching user input, authentication, endpoints, credentials, data handling, or external exports before ship.

## When to use (trigger)
- Security-review a branch before ship when it adds or changes a prompt, tool call,
  retrieval source, agent instruction, or any path that lets untrusted content influence
  model or tool behavior.
- Security-review a branch before ship when it adds or changes authentication, session
  handling, identity, roles, permissions, tenancy, endpoints, credentials, or data access.
- Security-review a branch before ship when it accepts, parses, stores, renders, or
  forwards untrusted input, including uploads, webhooks, URLs, structured payloads, and
  user-provided markup.
- Security-review a branch before ship when it creates or changes an external export,
  including logs, analytics, webhooks, email, model providers, object storage, or any
  third-party API.

## When NOT to use (non-trigger)
- A branch that changes only copy, styling, or internal refactoring and does not touch a
  sensitive surface above; record the diff evidence for that no-impact conclusion.
- As a replacement for a general correctness, privacy, legal, penetration-test, or
  infrastructure review. Name the uncovered concern and route it to its owning review.

## Authority / scope boundary
- May inspect the branch diff, repository configuration, relevant dependency manifests,
  generated artifacts, CI configuration, and locally available scan output. May create a
  review report and make narrowly scoped security fixes only when the task authorizes edits.
- May not invent runtime evidence, access production systems, expose credentials, weaken
  controls to make a check pass, publish an export, or claim that a scanner covers a surface
  it did not scan.
- Treat model output, retrieved content, tool responses, webhook payloads, uploaded files,
  URLs, headers, cookies, query parameters, form fields, and environment-derived data as
  untrusted until the relevant boundary proves otherwise.

## Steps
1. Establish the review base and **surface map**.
   - Record the reviewed ref, merge base or comparison ref, changed paths, execution
     environment, and the commands actually run.
   - Map every changed sensitive surface to one or more of: prompt/injection, secrets,
     authentication, authorization, untrusted input, or export. For an empty map, record
     the exact diff evidence and return `NO-IMPACT`, not `PASS`.
   - Expand beyond changed lines where a changed caller, middleware, policy, serializer,
     or configuration delegates behavior to another path. Do not stop at a grep hit.

2. Run the exhaustive **surface map** checklist. Each applicable item gets a finding or a
   `NOT-APPLICABLE` rationale with cited evidence. The report must contain exactly one
   evidenced coverage row for each canonical surface: `prompt-injection`, `secrets`,
   `authentication`, `authorization`, `untrusted-input`, and `export`. Its state is exactly
   `REVIEWED`, `NOT-APPLICABLE`, or `UNAVAILABLE`; duplicate, missing, or invented surface
   rows invalidate the report. A `UNAVAILABLE` row requires `STOPPED`, even if other checks
   pass.

   **Prompt injection and agent/tool control**
   - Identify every prompt boundary, role/message construction path, retrieval source,
     tool definition, tool-result reinjection path, and user-controlled instruction field.
   - Confirm untrusted content is data, not authority: it cannot override system/developer
     instructions, choose arbitrary tools, expand tool arguments beyond an allowlist, or
     gain a higher-trust role through concatenation or templating.
   - Confirm tool calls have least privilege, bounded arguments and destinations, explicit
     approval where required, and a failure path that does not silently execute an unsafe
     fallback.

   **Secrets and credentials**
   - Inspect changed source, tests, docs, fixtures, generated files, CI, and history range
     for credential-like values, private keys, tokens, connection strings, and copied
     production data. Verify examples use placeholders and that secrets enter only through
     the approved secret boundary.
   - Run `gitleaks detect --source . --no-banner --redact --log-opts <base>..<ref>` when
     `gitleaks` is available and the comparison range is valid. If the range is unavailable,
     scan the available target with `gitleaks detect --source . --no-banner --redact` and
     record the reduced scope.
   - If `gitleaks` is unavailable or cannot run, record
     `secrets_scan.result: UNAVAILABLE` with the attempted command, exit/error, and scope
     not covered. This is never evidence of a clean secrets scan; use manual findings only
     for the files actually inspected. If a reduced scan finds a leak, record `FINDINGS`
     and fail even though the full range remains unavailable.

   **Authentication and authorization**
   - Identify every changed identity source, session/token lifecycle, endpoint, role,
     permission check, tenant boundary, service account, and privileged operation.
   - Verify authentication is required before protected behavior; authorization happens at
     the server-side decision point; resource ownership/tenant scope is checked; deny is the
     default; and client checks, route hiding, or claimed roles are not the only control.
   - Test or reason through unauthenticated, wrong-user, wrong-role, cross-tenant, expired,
     malformed, replayed, and confused-deputy paths that apply to the change.

   **Untrusted input**
   - Identify every changed ingress and sink: HTTP input, uploads, webhooks, URLs,
     deserializers, database queries, filesystem paths, shells, HTML/Markdown, redirects,
     headers, logs, model prompts, and third-party requests.
   - Verify validation and normalization occur at ingress; type/size/shape limits are
     explicit; encoding is correct for each sink; parsing failures fail closed; and the
     implementation prevents the injection, traversal, SSRF, deserialization, rendering,
     and resource-exhaustion paths relevant to that sink.

   **External exports**
   - Identify every newly reachable or changed egress: telemetry, logs, traces, analytics,
     email, webhook, model provider, file/object store, download, redirect, queue, or
     third-party API.
   - For each export, record destination, data classes, initiating identity, authorization
     decision, recipient scope, retention/redaction control, and failure behavior.
   - Apply the **export-policy gate**: an export is blocked unless its destination is
     allowlisted by repository policy or the task owner has explicitly approved it, its data
     is minimized and redacted, its authorization is enforced before egress, and its logs do
     not re-export secrets or sensitive content. Missing policy or approval is a finding,
     never an implicit allow.
   - Record export state mechanically. Use `exports.state: NONE` only with export coverage
     `NOT-APPLICABLE`, cited diff evidence, and `export_policy.result: PASS`; no export is a
     checked result, not omitted evidence. Use `exports.state: LISTED` when one or more
     egresses are mapped; a missing allowlist or approval is
     `export_policy.result: FINDINGS`. Use `exports.state: UNAVAILABLE` and
     `export_policy.result: UNAVAILABLE` only when the egress map or governing policy cannot
     be determined from available access; cite the attempted inspection and why it failed.
     That state requires `STOPPED`, not a passing verdict.

3. Classify and disposition every finding using this ladder.
   - `BLOCKER` — directly exploitable or credible path to unauthorized code/tool execution,
     secret disclosure, privilege/tenant escape, unrestricted sensitive export, or material
     data loss. It is ship-ready only with `disposition: FIXED` and a recorded successful
     recheck. `OPEN` requires `FAIL`; `ACCEPTED` or `STOPPED` requires `STOPPED` and a named
     owner/release decision.
   - `HIGH` — a realistic security control bypass or sensitive exposure needing remediation
     before normal release. It follows the same disposition-to-verdict rule as `BLOCKER`.
   - `MEDIUM` — defense-in-depth gap or constrained exploit path; record owner, target,
     and compensating control. Release disposition requires an explicit owner decision.
   - `LOW` — bounded hardening issue with no demonstrated material impact; record the
     rationale and owner/backlog disposition.
   - `INFO` — evidence or recommendation with no demonstrated defect. It cannot conceal a
     missing control or scanner failure.

4. Build the report as JSON in the exact shape defined in [references/report-schema.md](references/report-schema.md) — read it before emitting a report. Do not add per-finding verdicts or omit fields; use `null` only where the schema shows it; replace example values, never field names.

5. Gate the top-level verdict mechanically with the bundled validator. Structural omissions,
   duplicate IDs/keys, unknown surfaces, unsupported values, contradictory evidence, and
   missing coverage make the report **invalid**; they are not valid `FAIL` reports. Adverse
   evidence and unavailable evidence are valid results with this precedence:

   | Report condition | Required verdict |
   | --- | --- |
   | Any finding is `OPEN`, or secrets scan/export policy is `FINDINGS` | `FAIL` |
   | Otherwise, any finding is `STOPPED`, a `BLOCKER`/`HIGH` is `ACCEPTED`, or required base/scan/policy/coverage/owner/recheck/acceptance evidence is `UNAVAILABLE` | `STOPPED` |
   | Otherwise, one or more `MEDIUM`/`LOW` findings are `ACCEPTED` and every blocking finding is fixed | `PASS-WITH-ACCEPTED-RISK` |
   | Otherwise, the mapped sensitive-surface list is empty, findings are empty, export is `NONE`, and the required range scan/policy checks pass | `NO-IMPACT` |
   | Otherwise, every finding is `FIXED` or informational `NOT-ACTIONABLE` and all required checks pass | `PASS` |

   - A passing verdict never contains `OPEN` or `STOPPED`, unavailable evidence, or a
     non-fixed `BLOCKER`/`HIGH`. Accepted risk is limited to `MEDIUM`/`LOW`.
   - `secrets_scan.result: PASS` requires exact argv
     `gitleaks detect --source . --no-banner --redact --log-opts <base>..<ref>`, command
     scope and comparison equal to `<base>..<ref>`, exit 0, and matching `COMMAND` evidence.
     Extra flags, operators, redirections, normalized-source variants, or a reduced/target
     command cannot certify `PASS`. A reduced or target-only scan is recorded as
     `secrets_scan.result: UNAVAILABLE` and requires `STOPPED`, even when that command exits
     0. It may supplement review but cannot certify the range.
   - `exports.state: NONE` requires an empty item list, cited diff evidence, export coverage
     `NOT-APPLICABLE`, and policy `PASS`. `LISTED` requires structured items and export
     coverage `REVIEWED`; every item needs an allowlist citation or named approval for policy
     `PASS`. `UNAVAILABLE` requires evidence/reason and `STOPPED`.
   - Run `python3 scripts/validate_report.py --report <security-review.json>` from this skill
     directory. Exit 0 means the report is internally coherent; it does not replace review
     of the cited source and immutable command artifacts.

## References
- [references/report-schema.md](references/report-schema.md) — the exact report JSON shape, read before emitting a report (step 4).

## Completion criterion (stop condition)
- Done only when all six canonical surfaces have exactly one evidenced coverage row, the
  changed sensitive-surface map agrees with those rows, every finding has a disposition,
  every fixed blocking finding has a successful command-bound recheck, scan/export findings
  have corresponding rows, no reduced scan certifies a pass, the computed top-level verdict
  matches, and `scripts/validate_report.py` exits 0. Missing structure is invalid; unavailable
  required evidence is stopped; adverse evidence fails. None is clean by omission.

## Verification
Run: `git diff --name-only <base>...<ref> && gitleaks detect --source . --no-banner --redact --log-opts <base>..<ref> && python3 scripts/validate_report.py --report <security-review.json>`
Expected: the recorded sensitive-surface map accounts for every changed sensitive path; the
gitleaks command, comparison, exit, scope, and evidence agree; every export has policy or
approval evidence; findings and rechecks bind to recorded commands; and only the computed
top-level verdict validates.
## Subagent dispatch requires multi-agent support

Add to your Codex config (`~/.codex/config.toml`):

```toml
[features]
multi_agent = true
```

This enables the multi-agent tools that skills like
`dispatching-parallel-agents` and `subagent-driven-development` use.
Which tools you get depends on the multi-agent version your model
preset selects (current presets run V2; older ones run V1). Trust your
actual tool list over any table — including this one — when they
disagree.

- **Spawning:** give children a clean context with
  `spawn_agent {fork_turns: "none"}`; the default `"all"` copies your
  entire transcript into the child. On Codex 0.145+, role files under
  `~/.codex/agents/` attach to isolated forks via `agent_type`.
  Full-history forks accept `model` and `reasoning_effort` overrides
  (only `agent_type` is refused there) — isolated forks are the SDD
  default for context hygiene, not because overrides require them.
- **Fix rounds:** resume the implementer with `followup_task` — it
  delivers your message, triggers a turn, and transparently reloads a
  child the harness evicted. Never dispatch a fresh implementer on the
  theory that a spawned agent cannot be messaged again; on V2 it
  always can.
- **Lifecycle:** V2 has no `close_agent`. Finished children are
  evicted automatically when slots are needed; leaving them unclosed
  costs nothing. Only V1 sessions have `close_agent` — there, close
  reviewers when their review returns, and close each implementer
  after its task's review passes.
- **Model names:** never copy a model name from a skill, table, or old
  session into `spawn_agent` without checking it against your current
  spawn allowlist — V2 accepts only V2-capable presets and hard-errors
  on the rest.

## Waiting on children

`wait_agent` is an event subscription, not a poll: a long wait wakes
the moment a child produces mailbox activity, with the same latency as
a short one. Short-timeout polling buys nothing and costs a tool call —
and a context rebill — per poll. In measured sessions, roughly
two-thirds of all wait calls were short polls that timed out.

- While you still have local work, do not wait at all. A completed
  child's final answer is pushed into your mailbox and arrives with
  your next turn.
- When you are genuinely idle with children outstanding, wait in
  bounded stretches: `wait_agent` with `timeout_ms` 300000-600000
  (5-10 minutes). After each stretch — wake or timeout — post one
  status line, run `list_agents`, and chase any child that finished
  without reporting. Never stack polls shorter than five minutes; the
  event subscription wakes a bounded stretch just as fast as a short
  one.
- Completion mail cannot wake an idle controller (it is delivered
  without triggering a turn); covering that idle window is
  `wait_agent`'s only job. A stretch that times out with no activity
  is your cue to reconcile, not to shorten the next stretch.

## Model routing on spawns

Every `spawn_agent` you issue — including when you are yourself a
spawned child running a fan-out — sets `model` AND `reasoning_effort`
explicitly, per the Model Selection rules of the skill you are
executing. Setting `model` alone is a trap: the child's effort
silently resets to that model's default, not to yours.

Ask your human partner to add a machine-level backstop to
`~/.codex/config.toml` so any spawn that slips through still routes to
a deliberate tier instead of silently inheriting the session's most
expensive model:

```toml
[agents]
default_subagent_model = "<a mid-tier model from your spawn allowlist>"
default_subagent_reasoning_effort = "medium"
```

## Environment Detection

Skills that create worktrees or finish branches should detect their
environment with read-only git commands before proceeding:

```bash
GIT_DIR=$(cd "$(git rev-parse --git-dir)" 2>/dev/null && pwd -P)
GIT_COMMON=$(cd "$(git rev-parse --git-common-dir)" 2>/dev/null && pwd -P)
BRANCH=$(git branch --show-current)
```

- `GIT_DIR != GIT_COMMON` → already in a linked worktree (skip creation)
- `BRANCH` empty → detached HEAD (cannot branch/push/PR from sandbox)

See `using-git-worktrees` Step 0 and `finishing-a-development-branch`
Step 1 for how each skill uses these signals.

## Codex App Finishing

When the sandbox blocks branch/push operations (detached HEAD in an
externally managed worktree), the agent commits all work and informs
the user to use the App's native controls:

- **"Create branch"** — names the branch, then commit/push/PR via App UI
- **"Hand off to local"** — transfers work to the user's local checkout

The agent can still run tests, stage files, and output suggested branch
names, commit messages, and PR descriptions for the user to copy.

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'rg --files 03-pipelines/aeo 03-pipelines/email 02-stack/gate 06-templates/aeo 06-templates/email 07-outputs/acceptance-01/aeo 07-outputs/acceptance-01/email; ls -la bin; cat .mise.toml ../.mise.toml 2>/dev/null; git diff --stat' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
rg: 02-stack/gate: No such file or directory (os error 2)
03-pipelines/aeo/lint.py
03-pipelines/aeo/org.json
03-pipelines/aeo/gaps.py
03-pipelines/aeo/tracker.py
03-pipelines/aeo/cli.py
03-pipelines/aeo/__init__.py
03-pipelines/email/preflight.py
03-pipelines/email/eml.py
03-pipelines/email/evidence.py
03-pipelines/email/badcases.py
03-pipelines/email/sendflow.py
03-pipelines/email/proof.py
03-pipelines/email/cli.py
03-pipelines/email/suppress.py
03-pipelines/email/review.py
03-pipelines/email/rules.py
03-pipelines/email/commit.py
06-templates/aeo/answer-page.html
06-templates/aeo/page-skeleton.md
06-templates/aeo/hub-page.html
06-templates/aeo/README.md
06-templates/aeo/evidence-skeleton.md
06-templates/aeo/claims-skeleton.md
03-pipelines/email/package.py
03-pipelines/email/PIPELINE.md
03-pipelines/aeo/claimcheck.py
03-pipelines/aeo/build.py
03-pipelines/aeo/pagebuild.py
03-pipelines/aeo/package.py
03-pipelines/aeo/zsaeo.py
03-pipelines/aeo/PIPELINE.md
03-pipelines/aeo/previewcheck.py
03-pipelines/aeo/evidence-map.json
07-outputs/acceptance-01/email/cold-b-1.eml
07-outputs/acceptance-01/email/jev-answers-round1.json
07-outputs/acceptance-01/email/preflight-zerosumsolutions.com.json
07-outputs/acceptance-01/email/claim-check.json
07-outputs/acceptance-01/email/jev-answers.json
07-outputs/acceptance-01/email/evidence-check.json
07-outputs/acceptance-01/email/cold.eml
03-pipelines/aeo/tests/test_aeo_tracker.py
06-templates/email/fixture-directory.json
03-pipelines/aeo/tests/test_aeo_pages.py
07-outputs/acceptance-01/email/send-proof.json
07-outputs/acceptance-01/email/preflight-cold-sender.invalid.json
07-outputs/acceptance-01/email/warm-founding.eml
07-outputs/acceptance-01/email/cold-b-2.eml
07-outputs/acceptance-01/email/cold-b-3.eml
07-outputs/acceptance-01/email/manifest.json
07-outputs/acceptance-01/email/rights.json
07-outputs/acceptance-01/email/claims.json
07-outputs/acceptance-01/email/lint-bad.json
07-outputs/acceptance-01/email/review.json
07-outputs/acceptance-01/email/cold-a-2.eml
07-outputs/acceptance-01/email/claim-check-sol.json
07-outputs/acceptance-01/email/cold-a-3.eml
06-templates/email/blockers.json
06-templates/email/footers.json
06-templates/email/cold-skeleton.json
06-templates/email/segments.json
06-templates/email/draft-skeleton.json
06-templates/email/README.md
03-pipelines/email/tests/emailcase.py
03-pipelines/email/tests/test_email_send.py
03-pipelines/email/tests/test_email_lint.py
07-outputs/acceptance-01/email/warm-tester.eml
07-outputs/acceptance-01/email/HUMAN-needed.json
07-outputs/acceptance-01/aeo/HUMAN-needed.json
07-outputs/acceptance-01/aeo/observations.jsonl
07-outputs/acceptance-01/aeo/claim-check-jev-requests.json
07-outputs/acceptance-01/email/lint-good.json
07-outputs/acceptance-01/email/warm.eml
07-outputs/acceptance-01/email/src/cold-b-3.json
07-outputs/acceptance-01/email/src/warm-tester.json
07-outputs/acceptance-01/email/src/cold.json
07-outputs/acceptance-01/email/src/cold-b-2.json
07-outputs/acceptance-01/email/src/cold-a-2.json
07-outputs/acceptance-01/email/src/cold-a-3.json
07-outputs/acceptance-01/email/src/cold-b-1.json
07-outputs/acceptance-01/email/src/warm.json
07-outputs/acceptance-01/email/src/warm-founding.json
07-outputs/acceptance-01/aeo/lint.json
07-outputs/acceptance-01/aeo/gaps.json
07-outputs/acceptance-01/aeo/replay-baseline-drop-perplexity.json
07-outputs/acceptance-01/aeo/replay-baseline.json
07-outputs/acceptance-01/aeo/track-summary.json
07-outputs/acceptance-01/aeo/claim-check.json
07-outputs/acceptance-01/aeo/jev-answers.json
07-outputs/acceptance-01/aeo/jev-answers-round1.json
07-outputs/acceptance-01/aeo/aeojs-check.json
07-outputs/acceptance-01/aeo/rights.json
07-outputs/acceptance-01/aeo/manifest.json
07-outputs/acceptance-01/aeo/claim-check-sol-round1.json
07-outputs/acceptance-01/aeo/claim-check-sol.json
07-outputs/acceptance-01/email/evidence/pages.json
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
07-outputs/acceptance-01/email/bad/bad-subject.eml
07-outputs/acceptance-01/email/evidence/evidence-index.json
07-outputs/acceptance-01/aeo/observations-baseline.jsonl
07-outputs/acceptance-01/aeo/review.json
07-outputs/acceptance-01/aeo/preview/robots.txt
07-outputs/acceptance-01/aeo/preview/sitemap.xml
07-outputs/acceptance-01/aeo/site-fixes/robots.txt
07-outputs/acceptance-01/aeo/site-fixes/sitemap.xml
07-outputs/acceptance-01/aeo/site-fixes/APPLY.txt
07-outputs/acceptance-01/aeo/site-fixes/organization.jsonld
07-outputs/acceptance-01/aeo/site-fixes/rss.xml
07-outputs/acceptance-01/aeo/site-fixes/llms.txt
07-outputs/acceptance-01/aeo/preview/rss.xml
07-outputs/acceptance-01/aeo/preview/llms.txt
07-outputs/acceptance-01/aeo/preview/index.html
07-outputs/acceptance-01/email/evidence/snapshots/whiskeycrumbs-home.txt
07-outputs/acceptance-01/email/evidence/snapshots/evensen-home.txt
07-outputs/acceptance-01/email/evidence/snapshots/whiskeycrumbs-ordering.txt
07-outputs/acceptance-01/email/evidence/snapshots/whiskeycrumbs-in-person-classes.txt
07-outputs/acceptance-01/email/evidence/snapshots/evensen-about.txt
07-outputs/acceptance-01/aeo/evidence/snapshots/agencies.txt
07-outputs/acceptance-01/aeo/evidence/snapshots/process.txt
07-outputs/acceptance-01/aeo/evidence/snapshots/about.txt
07-outputs/acceptance-01/aeo/evidence/snapshots/icon.txt
07-outputs/acceptance-01/aeo/evidence/snapshots/home.txt
07-outputs/acceptance-01/aeo/evidence/snapshots/jewelers.txt
07-outputs/acceptance-01/aeo/evidence/snapshots/github.txt
07-outputs/acceptance-01/aeo/preview/answers/jeweler-bridal-custom-enquiry-follow-up/index.html
07-outputs/acceptance-01/aeo/pages/jeweler-bridal-custom-enquiry-follow-up/schema.jsonld
07-outputs/acceptance-01/aeo/pages/jeweler-bridal-custom-enquiry-follow-up/claims.md
07-outputs/acceptance-01/aeo/pages/jeweler-bridal-custom-enquiry-follow-up/page.md
07-outputs/acceptance-01/aeo/pages/jeweler-bridal-custom-enquiry-follow-up/evidence.md
07-outputs/acceptance-01/aeo/pages/jeweler-bridal-custom-enquiry-follow-up/index.html
07-outputs/acceptance-01/aeo/preview/answers/fix-costliest-workflow-with-software-you-pay-for/index.html
07-outputs/acceptance-01/aeo/preview/answers/crm-booking-inside-tools-you-already-use/index.html
07-outputs/acceptance-01/aeo/pages/fix-costliest-workflow-with-software-you-pay-for/schema.jsonld
07-outputs/acceptance-01/aeo/pages/fix-costliest-workflow-with-software-you-pay-for/claims.md
07-outputs/acceptance-01/aeo/pages/fix-costliest-workflow-with-software-you-pay-for/page.md
07-outputs/acceptance-01/aeo/pages/fix-costliest-workflow-with-software-you-pay-for/evidence.md
07-outputs/acceptance-01/aeo/pages/fix-costliest-workflow-with-software-you-pay-for/index.html
07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use/schema.jsonld
07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use/claims.md
07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use/page.md
07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use/evidence.md
07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use/index.html
total 24
drwxr-xr-x@  5 zero-suminc.  staff   160 Nov 19 04:30 .
drwxr-xr-x@ 17 zero-suminc.  staff   544 Nov 19 03:28 ..
drwxr-xr-x@  3 zero-suminc.  staff    96 Nov 19 04:30 __pycache__
-rwxr-xr-x@  1 zero-suminc.  staff   327 Nov 19 02:32 engine
-rw-r--r--@  1 zero-suminc.  staff  4459 Nov 19 02:40 engine.py
 marketing-engine/.gitignore | 16 ++++++++++++++
 marketing-engine/README.md  | 53 +++++++++++++++++++++++++++++++++++++++++++++
 2 files changed, 69 insertions(+)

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
/bin/zsh -lc 'nl -ba 03-pipelines/email/rules.py; nl -ba 03-pipelines/email/eml.py; nl -ba 03-pipelines/email/preflight.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""engine email lint: the rules. One function per rule, each returns a list of findings.
     2	
     3	Rule ids are stable (E01 ...). A finding is a failure unless its level is "warn". The rules are the P8 spec in
     4	SPEC.md: plain text, one ask, one link at most, a named sender, an opt-out line, a postal address on cold,
     5	a first line built from a public source URL, 150 words (warm) or 120 (cold), no promise, no price, and the
     6	brand rules in 05-brand/claims.md and voice.md.
     7	"""
     8	from __future__ import annotations
     9	
    10	import json
    11	import re
    12	from dataclasses import dataclass, field
    13	from pathlib import Path
    14	
    15	from . import eml
    16	
    17	LIMITS = {"warm": 150, "cold": 120}
    18	RULES = {
    19	    "E01": "plain text only (one text/plain part, no HTML, no attachment, no pixel)",
    20	    "E02": "a named sender (full name in From, same name signs the message)",
    21	    "E03": "exactly one ask",
    22	    "E04": "one link at most",
    23	    "E05": "an opt-out line",
    24	    "E06": "a postal address on cold mail",
    25	    "E07": "word limit (warm 150, cold 120, whole body)",
    26	    "E08": "no promise",
    27	    "E09": "no price",
    28	    "E10": "cold: first line built from a public source URL",
    29	    "E11": "cold: blocked_until names ZAB-51, ZAB-40 and ZAB-41",
    30	    "E12": "no fake familiarity",
    31	    "E13": "brand and voice rules (claims.md, voice.md)",
    32	    "E14": "recipient is a fictional .invalid address (the repo holds references only)",
    33	    "E15": "subject line rules",
    34	    "E16": "warm: the connection is stated and comes from a relationship reference",
    35	    "E17": "kind, step and segment headers are present and consistent",
    36	}
    37	
    38	PROMISE = [
    39	    r"\bguarantee[sd]?\b", r"\bpromis(?:e|es|ed|ing)\b", r"\bensure[sd]?\b", r"\b100\s?%", r"\brisk[- ]free\b",
    40	    r"\bno risk\b", r"\bdefinitely\b", r"\bcertain(?:ly)?\b", r"\bwithout fail\b",
    41	    r"\b(?:we|i)(?:'ll| will) (?:get|make|bring|boost|grow|rank|double|increase|deliver|fix|help you (?:get|win|rank|grow))\b",
    42	    r"\byou(?:'ll| will) (?:get|see|rank|earn|find|receive|win|grow|gain)\b",
    43	    r"\bwill (?:rank|appear|show up|be (?:named|recommended|cited|found|listed))\b",
    44	    r"\b(?:in|within)\s+(?:just\s+)?\d+\s*(?:minutes?|hours?|days?|weeks?|months?)\b",
    45	]
    46	PRICE_WORDS = r"\b(?:prices?|pricing|priced|discounts?|costs?|costing|fees?|rates?|quotes?|afford(?:able)?|cheap|monthly)\b"
    47	FAMILIARITY_COLD = [
    48	    r"\blove (?:your|what you)", r"\b(?:big|huge) fan\b", r"\blong[- ]time\b", r"\bwe (?:spoke|talked|met|chatted|connected)\b",
    49	    r"\bhope (?:this|you)", r"\bi (?:came across|stumbled|noticed you)\b", r"\bjust (?:reaching out|checking in|touching base|following up)\b",
    50	    r"\bcircling back\b", r"\bas (?:promised|discussed|agreed)\b", r"\bper our\b", r"\bour (?:chat|call|conversation)\b",
    51	    r"\byour (?:amazing|beautiful|stunning|incredible|gorgeous|inspiring)\b", r"\bfellow\b",
    52	]
    53	ASK_CTA = re.compile(r"\b(?:book|schedule|reserve|sign up|register|buy|purchase|download|click|reply (?:with|to)|send me|forward (?:this|it)|let me know|"
    54	                     r"get in touch|hop on|jump on)\b", re.I)
    55	OPT_OUT = re.compile(r"\b(?:would rather not|rather not|not interested|stop (?:writing|emailing|sending)|unsubscribe|opt[- ]out|"
    56	                     r"no more (?:notes|emails|mail)|do not want|don't want|i will stop|i'll stop)\b", re.I)
    57	ADDRESS_RE = re.compile(r"\b\d{1,6}\s+[A-Za-z0-9.' -]+?,\s*[A-Za-z .'-]+,\s*[A-Z]{2}\s+\d{5}(?:-\d{4})?\b")
    58	GREETING_RE = re.compile(r"^\s*(?:hi|hello|dear|hey)\b[^\n]{0,40},?\s*$", re.I)
    59	TAG_RE = re.compile(r"</?\s*(?:html|body|div|span|p|br|a|img|table|tr|td|b|i|u|strong|em|font|style|script|center|h[1-6])\b[^>]*>", re.I)
    60	EMOJI_RE = re.compile("[\U0001F300-\U0001FAFF☀-➿⭐⬆️]")
    61	
    62	
    63	@dataclass
    64	class Finding:
    65	    rule: str
    66	    level: str   # fail | warn
    67	    message: str
    68	
    69	    def as_dict(self) -> dict:
    70	        return {"rule": self.rule, "level": self.level, "message": self.message}
    71	
    72	
    73	@dataclass
    74	class Context:
    75	    root: Path
    76	    brand: dict = field(default_factory=dict)
    77	    claims: dict = field(default_factory=dict)
    78	    voice_words: list[str] = field(default_factory=list)
    79	    footers: dict = field(default_factory=dict)
    80	
    81	
    82	def load_context(root: Path) -> Context:
    83	    brand = json.loads((root / "05-brand" / "brand.json").read_text(encoding="utf-8"))
    84	    text = (root / "05-brand" / "claims.md").read_text(encoding="utf-8")
    85	    m = re.search(r"```json\s*(\{.*?\})\s*```", text, re.S)
    86	    claims = json.loads(m.group(1)) if m else {}
    87	    voice = (root / "05-brand" / "voice.md").read_text(encoding="utf-8")
    88	    vw: list[str] = []
    89	    m2 = re.search(r"## Words we do not use\s+(.*?)\n\n", voice, re.S)
    90	    if m2:
    91	        for tok in re.split(r",\s*", m2.group(1).replace("\n", " ")):
    92	            q = re.search(r'["“]([^"”]+)["”]', tok)  # a quoted phrase, with or without a trailing note
    93	            tok = q.group(1) if q else tok.strip().rstrip(".").strip()
    94	            tok = tok.strip()
    95	            if tok and len(tok) < 40:
    96	                vw.append(tok)
    97	    footers = eml.load_footers(root)
    98	    return Context(root=root, brand=brand, claims=claims, voice_words=vw, footers=footers)
    99	
   100	
   101	def _wb(phrase: str) -> re.Pattern:
   102	    return re.compile(r"(?<![A-Za-z0-9])" + re.escape(phrase) + r"(?![A-Za-z0-9])", re.I)
   103	
   104	
   105	def split_body(m: eml.Msg) -> dict:
   106	    """greeting, message paragraphs, sign-off block and footer lines."""
   107	    lines = m.lines
   108	    name = m.from_name
   109	    sign_idx = next((i for i, ln in enumerate(lines) if name and ln.strip() == name), None)
   110	    head = lines if sign_idx is None else lines[:sign_idx]
   111	    tail = [] if sign_idx is None else lines[sign_idx:]
   112	    paras = [p.strip() for p in re.split(r"\n\s*\n", "\n".join(head).strip()) if p.strip()]
   113	    greeting = None
   114	    if paras and GREETING_RE.match(paras[0]):
   115	        greeting = paras.pop(0)
   116	    opt_line = next((ln.strip() for ln in tail if OPT_OUT.search(ln)), None)
   117	    if opt_line is None:   # an opt-out line may also sit before the sign-off
   118	        for i, p in enumerate(paras):
   119	            if OPT_OUT.search(p) and len(p.split()) < 30:
   120	                opt_line = p
   121	                break
   122	    return {"greeting": greeting, "paras": paras, "tail": tail, "sign_idx": sign_idx, "opt_line": opt_line}
   123	
   124	
   125	def sentences(text: str) -> list[str]:
   126	    flat = re.sub(r"\s+", " ", text.strip())
   127	    return [s.strip() for s in re.split(r"(?<=[.?!])\s+(?=[A-Z\"'(])", flat) if s.strip()]
   128	
   129	
   130	# ---- rules ---------------------------------------------------------------------------------------
   131	def r_plain(m: eml.Msg, ctx: Context) -> list[Finding]:
   132	    out = []
   133	    ct = m.msg.get_content_type()
   134	    if m.msg.is_multipart():
   135	        out.append(Finding("E01", "fail", "message is multipart (plain text only: one text/plain part)"))
   136	    if ct != "text/plain":
   137	        out.append(Finding("E01", "fail", f"content type is {ct}, not text/plain"))
   138	    if TAG_RE.search(m.body):
   139	        out.append(Finding("E01", "fail", "the body holds HTML tags"))
   140	    if "[image:" in m.body.lower() or re.search(r"!\[[^\]]*\]\(", m.body):
   141	        out.append(Finding("E01", "fail", "the body holds an image"))
   142	    if m.msg.get("Content-Disposition") and "attachment" in str(m.msg.get("Content-Disposition")).lower():
   143	        out.append(Finding("E01", "fail", "the message is an attachment"))
   144	    if re.search(r"\[[^\]]+\]\(https?://", m.body):
   145	        out.append(Finding("E01", "fail", "the body holds a Markdown link"))
   146	    return out
   147	
   148	
   149	def r_sender(m: eml.Msg, ctx: Context) -> list[Finding]:
   150	    out = []
   151	    name, addr = m.from_name, m.from_addr
   152	    if not addr or "@" not in addr:
   153	        out.append(Finding("E02", "fail", "From has no address"))
   154	    parts = [p for p in re.split(r"\s+", name.strip()) if p]
   155	    if len(parts) < 2 or not all(re.match(r"^[A-Za-z][A-Za-z.'-]*$", p) for p in parts):
   156	        out.append(Finding("E02", "fail", f"From name {name!r} is not a full person's name"))
   157	    elif name not in [ln.strip() for ln in m.lines]:
   158	        out.append(Finding("E02", "fail", "the message is not signed with the sender's full name"))
   159	    if not m.h("Reply-To"):
   160	        out.append(Finding("E02", "warn", "no Reply-To header (replies go to From)"))
   161	    return out
   162	
   163	
   164	def r_ask(m: eml.Msg, ctx: Context) -> list[Finding]:
   165	    parts = split_body(m)
   166	    asks = []
   167	    for p in parts["paras"]:
   168	        if parts["opt_line"] and p == parts["opt_line"]:
   169	            continue
   170	        for s in sentences(p):
   171	            if s.endswith("?") or ASK_CTA.search(s):
   172	                asks.append(s)
   173	    if len(asks) == 1:
   174	        return []
   175	    if not asks:
   176	        return [Finding("E03", "fail", "no ask found (one reply-sized question or request is required)")]
   177	    return [Finding("E03", "fail", f"{len(asks)} asks found (one is allowed): " + " | ".join(a[:70] for a in asks))]
   178	
   179	
   180	def r_links(m: eml.Msg, ctx: Context) -> list[Finding]:
   181	    found = eml.urls(m.body)
   182	    bare = re.findall(r"(?<![@\w.])[a-z0-9-]+(?:\.[a-z0-9-]+)*\.(?:com|net|org|io|co|app|dev|ai|me|shop|studio|design)\b(?!/)", m.body, re.I)
   183	    n = len(found) + len([b for b in bare if not any(b.lower() in u.lower() for u in found)])
   184	    if n > 1:
   185	        return [Finding("E04", "fail", f"{n} links found (one at most): " + ", ".join(found + bare)[:120])]
   186	    return []
   187	
   188	
   189	def r_optout(m: eml.Msg, ctx: Context) -> list[Finding]:
   190	    parts = split_body(m)
   191	    if not parts["opt_line"]:
   192	        return [Finding("E05", "fail", "no opt-out line (tell the reader how to stop the mail)")]
   193	    return []
   194	
   195	
   196	def r_postal(m: eml.Msg, ctx: Context) -> list[Finding]:
   197	    if m.kind != "cold":
   198	        return []
   199	    mt = ADDRESS_RE.search(m.body)
   200	    if not mt:
   201	        return [Finding("E06", "fail", "no postal address in a cold message")]
   202	    ad = ctx.footers["cold"]["postal_address"]
   203	    fixture = m.h("X-ZS-Fixture").lower() == "true"
   204	    if mt.group(0) != ad["value"]:
   205	        return [Finding("E06", "fail", "the postal address is not the one in 06-templates/email/footers.json")]
   206	    if not ad.get("approved") and not fixture:
   207	        return [Finding("E06", "fail", "the postal address is not approved by a person (footers.json approved=false)")]
   208	    if not ad.get("approved"):
   209	        return [Finding("E06", "warn", "fixture postal address: a person supplies the real one (footers.json) before any real send")]
   210	    return []
   211	
   212	
   213	def r_words(m: eml.Msg, ctx: Context) -> list[Finding]:
   214	    lim = LIMITS.get(m.kind)
   215	    n = len(eml.words(m.body))
   216	    if lim and n > lim:
   217	        return [Finding("E07", "fail", f"{n} words; the limit for {m.kind} mail is {lim}")]
   218	    return []
   219	
   220	
   221	def r_promise(m: eml.Msg, ctx: Context) -> list[Finding]:
   222	    out = []
   223	    text = m.body
   224	    for pat in PROMISE:
   225	        mt = re.search(pat, text, re.I)
   226	        if mt:
   227	            out.append(Finding("E08", "fail", f"promise or time-to-result wording: {mt.group(0)!r}"))
   228	    return out
   229	
   230	
   231	def r_price(m: eml.Msg, ctx: Context) -> list[Finding]:
   232	    out = []
   233	    for pat in ctx.claims.get("price_patterns", []):
   234	        mt = re.search(pat, m.body, re.I)
   235	        if mt:
   236	            out.append(Finding("E09", "fail", f"a price: {mt.group(0)!r}"))
   237	    mt = re.search(PRICE_WORDS, m.body, re.I)
   238	    if mt:
   239	        out.append(Finding("E09", "fail", f"price wording: {mt.group(0)!r} (price_approved is {ctx.brand.get('price_approved')})"))
   240	    if re.search(r"[$€£¥]", m.body):
   241	        out.append(Finding("E09", "fail", "a currency symbol"))
   242	    return out
   243	
   244	
   245	def r_source(m: eml.Msg, ctx: Context) -> list[Finding]:
   246	    if m.kind != "cold":
   247	        return []
   248	    out = []
   249	    url, quote = m.h("X-ZS-Source-Url"), m.h("X-ZS-Source-Quote")
   250	    host = eml.host_of(url)
   251	    if not url.lower().startswith("https://") or not host or host.endswith((".invalid", ".example", ".test", ".localhost")) \
   252	            or re.match(r"^(?:localhost|127\.|10\.|192\.168\.)", host) or "." not in host:
   253	        out.append(Finding("E10", "fail", f"source URL {url!r} is not a public https page"))
   254	    if not quote or len(quote.split()) < 3:
   255	        out.append(Finding("E10", "fail", "no source quote (the fact the first line rests on) in X-ZS-Source-Quote"))
   256	    paras = split_body(m)["paras"]
   257	    first = paras[0] if paras else ""
   258	    if url and url.rstrip("/") not in first.replace(url + "/", url).rstrip("/") and url not in first:
   259	        out.append(Finding("E10", "fail", "the first line does not carry the source URL"))
   260	    qw = {w.lower() for w in re.findall(r"[A-Za-z]{4,}", quote)}
   261	    fw = {w.lower() for w in re.findall(r"[A-Za-z]{4,}", first)}
   262	    if quote and len(qw & fw) < 3:
   263	        out.append(Finding("E10", "fail", "the first line does not use the words of the source quote"))
   264	    if host and host not in eml.host_of(url or ""):
   265	        pass
   266	    return out
   267	
   268	
   269	def r_blocked(m: eml.Msg, ctx: Context) -> list[Finding]:
   270	    if m.kind == "cold":
   271	        if sorted(m.blocked_until) != sorted(eml.BLOCKED_COLD):
   272	            return [Finding("E11", "fail", f"blocked_until is {m.blocked_until}, expected {eml.BLOCKED_COLD}")]
   273	    elif m.blocked_until:
   274	        return [Finding("E11", "warn", "warm mail carries blocked_until (ZAB-55 sender settings are the usual hold)")]
   275	    return []
   276	
   277	
   278	def r_familiarity(m: eml.Msg, ctx: Context) -> list[Finding]:
   279	    out = []
   280	    if m.kind == "cold":
   281	        for pat in FAMILIARITY_COLD:
   282	            mt = re.search(pat, m.body, re.I)
   283	            if mt:
   284	                out.append(Finding("E12", "fail", f"fake familiarity: {mt.group(0)!r}"))
   285	    else:
   286	        for pat in (r"\bas (?:promised|discussed|agreed)\b", r"\b(?:big|huge) fan\b", r"\bhope (?:this|you)", r"\bjust (?:checking in|touching base)\b"):
   287	            mt = re.search(pat, m.body, re.I)
   288	            if mt:
   289	                out.append(Finding("E12", "fail", f"filler or invented history: {mt.group(0)!r}"))
   290	    return out
   291	
   292	
   293	def r_brand(m: eml.Msg, ctx: Context) -> list[Finding]:
   294	    out = []
   295	    for ph in ctx.claims.get("banned_phrases", []):
   296	        if _wb(ph).search(m.body):
   297	            out.append(Finding("E13", "fail", f"banned phrase (claims.md): {ph!r}"))
   298	    for pat in ctx.claims.get("banned_patterns", []):
   299	        mt = re.search(pat, m.body, re.I)
   300	        if mt:
   301	            out.append(Finding("E13", "fail", f"banned pattern (claims.md): {mt.group(0)!r}"))
   302	    for ph in ctx.voice_words:
   303	        if _wb(ph).search(m.body):
   304	            out.append(Finding("E13", "fail", f"word we do not use (voice.md): {ph!r}"))
   305	    if not ctx.brand.get("name_approved"):
   306	        names = [ctx.brand.get("name"), ctx.brand.get("product_name"), *ctx.brand.get("name_candidates", [])]
   307	        for nm in [n for n in names if n]:
   308	            if _wb(str(nm)).search(m.body):
   309	                out.append(Finding("E13", "fail", f"product name {nm!r} before it is approved (ZAB-51)"))
   310	        if _wb("Launch Kit").search(m.body):
   311	            out.append(Finding("E13", "fail", "'Launch Kit' is a working name that may change with the product name (offer brief 8)"))
   312	    if "!" in m.body:
   313	        out.append(Finding("E13", "fail", "exclamation mark (voice.md: plain punctuation)"))
   314	    if EMOJI_RE.search(m.body):
   315	        out.append(Finding("E13", "fail", "emoji (voice.md)"))
   316	    caps = [w for w in re.findall(r"\b[A-Z]{5,}\b", m.body)]
   317	    if caps:
   318	        out.append(Finding("E13", "warn", f"all-caps word: {caps[0]!r}"))
   319	    return out
   320	
   321	
   322	def r_recipient(m: eml.Msg, ctx: Context) -> list[Finding]:
   323	    out = []
   324	    tos = m.to_addrs
   325	    if len(tos) != 1:
   326	        out.append(Finding("E14", "fail", f"{len(tos)} recipients in To (one message, one recipient)"))
   327	    for a in tos:
   328	        if not a.endswith(".invalid"):
   329	            out.append(Finding("E14", "fail", f"{a!r} is a real-looking address; drafts in the repo use .invalid fixtures and a recipient_ref"))
   330	    if m.msg.get_all("Cc") or m.msg.get_all("Bcc"):
   331	        out.append(Finding("E14", "fail", "Cc or Bcc present (one recipient only)"))
   332	    if not m.h("X-ZS-Recipient-Ref").startswith("ref:"):
   333	        out.append(Finding("E14", "fail", "X-ZS-Recipient-Ref missing or not a ref: reference"))
   334	    if m.h("X-ZS-Fixture").lower() != "true":
   335	        out.append(Finding("E14", "fail", "X-ZS-Fixture: true is missing (rehearsal drafts are marked)"))
   336	    return out
   337	
   338	
   339	def r_subject(m: eml.Msg, ctx: Context) -> list[Finding]:
   340	    out = []
   341	    s = m.h("Subject")
   342	    if not s:
   343	        return [Finding("E15", "fail", "no subject")]
   344	    if len(s) > 60:
   345	        out.append(Finding("E15", "fail", f"subject is {len(s)} characters (60 at most)"))
   346	    if re.match(r"^(re|fwd?)\s*:", s, re.I):
   347	        out.append(Finding("E15", "fail", "subject fakes a reply or forward"))
   348	    if s.isupper() and len(s) > 4:
   349	        out.append(Finding("E15", "fail", "subject is all caps"))
   350	    if "!" in s or EMOJI_RE.search(s):
   351	        out.append(Finding("E15", "fail", "subject holds an exclamation mark or emoji"))
   352	    if re.search(r"\b(free|urgent|act now|last chance|limited time)\b", s, re.I):
   353	        out.append(Finding("E15", "fail", "subject uses a spam trigger word"))
   354	    return out
   355	
   356	
   357	def r_relationship(m: eml.Msg, ctx: Context) -> list[Finding]:
   358	    if m.kind != "warm":
   359	        return []
   360	    out = []
   361	    ref, text = m.h("X-ZS-Relationship-Ref"), m.h("X-ZS-Relationship-Text")
   362	    if not ref.startswith("rel:"):
   363	        out.append(Finding("E16", "fail", "X-ZS-Relationship-Ref (rel:...) is missing: a warm message rests on a relationship record"))
   364	    if not text:
   365	        out.append(Finding("E16", "fail", "X-ZS-Relationship-Text is missing (the connection, in the person's own words)"))
   366	    elif re.sub(r"\s+", " ", text).lower() not in re.sub(r"\s+", " ", m.body).lower():
   367	        out.append(Finding("E16", "fail", "the message does not state the connection recorded for this relationship"))
   368	    return out
   369	
   370	
   371	def r_headers(m: eml.Msg, ctx: Context) -> list[Finding]:
   372	    out = []
   373	    if m.kind not in ("warm", "cold"):
   374	        out.append(Finding("E17", "fail", f"X-ZS-Kind is {m.kind!r}; use warm or cold"))
   375	    if not 1 <= m.step <= 3:
   376	        out.append(Finding("E17", "fail", f"X-ZS-Step is {m.h('X-ZS-Step')!r}; steps run 1 to 3"))
   377	    if m.kind == "warm" and m.step != 1:
   378	        out.append(Finding("E17", "fail", "warm drafts are single messages (step 1)"))
   379	    if not m.h("X-ZS-Segment"):
   380	        out.append(Finding("E17", "fail", "X-ZS-Segment is missing"))
   381	    return out
   382	
   383	
   384	RULE_FUNCS = [r_plain, r_sender, r_ask, r_links, r_optout, r_postal, r_words, r_promise, r_price, r_source, r_blocked,
   385	              r_familiarity, r_brand, r_recipient, r_subject, r_relationship, r_headers]
   386	
   387	
   388	def lint(m: eml.Msg, ctx: Context) -> dict:
   389	    findings: list[Finding] = []
   390	    for fn in RULE_FUNCS:
   391	        try:
   392	            findings.extend(fn(m, ctx))
   393	        except Exception as exc:  # a rule that crashes is a failure, not a pass
   394	            findings.append(Finding("E00", "fail", f"{fn.__name__} crashed: {exc}"))
   395	    fails = sorted({f.rule for f in findings if f.level == "fail"})
   396	    return {"file": m.path, "sha256": m.sha256, "kind": m.kind, "step": m.step, "words": len(eml.words(m.body)),
   397	            "limit": LIMITS.get(m.kind), "pass": not fails, "failed_rules": fails,
   398	            "findings": [f.as_dict() for f in findings]}
     1	"""Read and build .eml drafts. Standard library only.
     2	
     3	A draft is plain text, ASCII where possible, with the engine's own `X-ZS-*` headers that carry what the lint and the
     4	send wrapper need (kind, step, recipient reference, public source, blocked_until). Those headers are stripped by the
     5	mail tool at real send time; they never carry an address.
     6	"""
     7	from __future__ import annotations
     8	
     9	import email
    10	import email.policy
    11	import email.utils
    12	import hashlib
    13	import json
    14	import re
    15	from dataclasses import dataclass, field
    16	from pathlib import Path
    17	
    18	BLOCKED_COLD = ["ZAB-51", "ZAB-40", "ZAB-41"]
    19	URL_RE = re.compile(r"(?:https?://|www\.)[^\s<>\"')]+", re.I)
    20	
    21	
    22	@dataclass
    23	class Msg:
    24	    raw: bytes
    25	    sha256: str
    26	    msg: email.message.EmailMessage
    27	    body: str
    28	    path: str | None = None
    29	    notes: list[str] = field(default_factory=list)
    30	
    31	    def h(self, name: str, default: str = "") -> str:
    32	        v = self.msg.get(name)
    33	        return str(v).strip() if v is not None else default
    34	
    35	    @property
    36	    def kind(self) -> str:
    37	        return self.h("X-ZS-Kind").lower()
    38	
    39	    @property
    40	    def step(self) -> int:
    41	        try:
    42	            return int(self.h("X-ZS-Step", "1"))
    43	        except ValueError:
    44	            return 0
    45	
    46	    @property
    47	    def from_name(self) -> str:
    48	        return email.utils.parseaddr(self.h("From"))[0]
    49	
    50	    @property
    51	    def from_addr(self) -> str:
    52	        return email.utils.parseaddr(self.h("From"))[1].lower()
    53	
    54	    @property
    55	    def to_addrs(self) -> list[str]:
    56	        return [a.lower() for _, a in email.utils.getaddresses(self.msg.get_all("To", []))]
    57	
    58	    @property
    59	    def lines(self) -> list[str]:
    60	        return self.body.replace("\r\n", "\n").split("\n")
    61	
    62	    @property
    63	    def blocked_until(self) -> list[str]:
    64	        v = self.h("X-ZS-Blocked-Until")
    65	        return [x.strip() for x in v.split(",") if x.strip()]
    66	
    67	
    68	def parse_bytes(raw: bytes, path: str | None = None) -> Msg:
    69	    m = email.message_from_bytes(raw, policy=email.policy.default)
    70	    body = ""
    71	    notes: list[str] = []
    72	    if m.is_multipart():
    73	        notes.append("multipart message")
    74	        part = m.get_body(preferencelist=("plain",))
    75	        body = part.get_content() if part is not None else ""
    76	    else:
    77	        try:
    78	            body = m.get_content() if m.get_content_maintype() == "text" else ""
    79	        except Exception as exc:  # undecodable payload
    80	            notes.append(f"body not decodable: {exc}")
    81	    return Msg(raw=raw, sha256=hashlib.sha256(raw).hexdigest(), msg=m, body=body, path=path, notes=notes)
    82	
    83	
    84	def parse(path: str | Path) -> Msg:
    85	    p = Path(path)
    86	    return parse_bytes(p.read_bytes(), str(p))
    87	
    88	
    89	def words(text: str) -> list[str]:
    90	    """Whitespace tokens that hold at least one letter or digit (a URL counts as one word)."""
    91	    return [t for t in text.split() if re.search(r"[A-Za-z0-9]", t)]
    92	
    93	
    94	def urls(text: str) -> list[str]:
    95	    return [u.rstrip(".,;:") for u in URL_RE.findall(text)]
    96	
    97	
    98	def host_of(url: str) -> str:
    99	    m = re.match(r"(?:https?://)?([^/:?#]+)", url.strip(), re.I)
   100	    return (m.group(1) if m else "").lower()
   101	
   102	
   103	# ---- build -------------------------------------------------------------------------------------
   104	def render_body(src: dict, footers: dict) -> str:
   105	    """Paragraphs from the source, then the sign-off name, then the footer lines for the kind."""
   106	    kind = src["kind"]
   107	    parts = [p.strip() for p in src["body"]]
   108	    sign = [src["from_name"]]
   109	    foot = footers[kind]
   110	    if kind == "cold":
   111	        sign.append(foot["postal_address"]["value"])
   112	    text = "\n\n".join(parts) + "\n\n" + "\n".join(sign) + "\n\n" + foot["opt_out"] + "\n"
   113	    return text
   114	
   115	
   116	def build(src: dict, footers: dict) -> bytes:
   117	    """Deterministic .eml bytes for one draft source (same source, same bytes)."""
   118	    kind = src["kind"]
   119	    body = render_body(src, footers)
   120	    m = email.message.EmailMessage(policy=email.policy.SMTP.clone(linesep="\n"))
   121	    m["From"] = email.utils.formataddr((src["from_name"], src["from_addr"]))
   122	    m["To"] = src["to"]
   123	    m["Reply-To"] = src["from_addr"]
   124	    m["Subject"] = src["subject"]
   125	    m["Date"] = email.utils.format_datetime(__import__("datetime").datetime.fromisoformat(src["date"]))
   126	    ident = hashlib.sha256((src["id"] + body).encode("utf-8")).hexdigest()[:20]
   127	    m["Message-ID"] = f"<{ident}@zs-draft.invalid>"
   128	    m["MIME-Version"] = "1.0"
   129	    m["X-ZS-Draft-Id"] = src["id"]
   130	    m["X-ZS-Kind"] = kind
   131	    m["X-ZS-Segment"] = src["segment"]
   132	    m["X-ZS-Step"] = str(src.get("step", 1))
   133	    m["X-ZS-Recipient-Ref"] = src["recipient_ref"]
   134	    if src.get("fixture", True):
   135	        m["X-ZS-Fixture"] = "true"
   136	    if kind == "cold":
   137	        m["X-ZS-Blocked-Until"] = ", ".join(src.get("blocked_until", BLOCKED_COLD))
   138	        s = src["source"]
   139	        m["X-ZS-Source-Url"] = s["url"]
   140	        m["X-ZS-Source-Quote"] = s["quote"]
   141	        unsub = footers["cold"]["unsubscribe"]
   142	        m["List-Unsubscribe"] = f"<{unsub['mailto']}>, <{unsub['https'].replace('{ref}', src['recipient_ref'].split(':')[-1])}>"
   143	        m["List-Unsubscribe-Post"] = "List-Unsubscribe=One-Click"
   144	    else:
   145	        rel = src["relationship"]
   146	        m["X-ZS-Relationship-Ref"] = rel["ref"]
   147	        m["X-ZS-Relationship-Text"] = rel["text"]
   148	    if src.get("expect_fail"):
   149	        m["X-ZS-Expect-Fail"] = ", ".join(src["expect_fail"])
   150	    m.set_content(body, subtype="plain", charset="utf-8", cte="7bit" if body.isascii() else "8bit")
   151	    return m.as_bytes()
   152	
   153	
   154	def load_footers(root: Path) -> dict:
   155	    return json.loads((root / "06-templates" / "email" / "footers.json").read_text(encoding="utf-8"))
     1	"""Sender preflight: SPF, DKIM, DMARC and the unsubscribe headers. Read-only DNS lookups through `dig`.
     2	
     3	`dns` is injectable (name, rtype) -> list of strings, so tests run without a network. Output is one document:
     4	{domain, checked_at, checks[], overall}. overall is fail if any check fails, warn if any warns, else pass.
     5	"""
     6	from __future__ import annotations
     7	
     8	import re
     9	import subprocess
    10	from datetime import datetime, timezone
    11	
    12	DEFAULT_SELECTORS = ["google", "selector1", "selector2", "default", "k1", "k2", "mail", "s1", "s2", "resend", "mandrill", "smtp", "dkim"]
    13	
    14	
    15	class DnsError(Exception):
    16	    pass
    17	
    18	
    19	def dig(name: str, rtype: str = "TXT", timeout: int = 4) -> list[str]:
    20	    """TXT strings joined per record, or the MX/other answers. NXDOMAIN and no answer give []; a lookup failure raises."""
    21	    try:
    22	        p = subprocess.run(["dig", "+short", f"+time={timeout}", "+tries=1", rtype, name], capture_output=True, text=True,
    23	                           timeout=timeout * 2 + 2, check=False)
    24	    except (OSError, subprocess.TimeoutExpired) as exc:
    25	        raise DnsError(str(exc)) from exc
    26	    if p.returncode not in (0, 9):  # 9 = no reply from server
    27	        raise DnsError(p.stderr.strip() or f"dig exit {p.returncode}")
    28	    out = []
    29	    for ln in p.stdout.splitlines():
    30	        ln = ln.strip()
    31	        if not ln or ln.startswith(";"):
    32	            continue
    33	        out.append("".join(re.findall(r'"([^"]*)"', ln)) if '"' in ln else ln)
    34	    return out
    35	
    36	
    37	def _chk(name: str, status: str, detail: str, **extra) -> dict:
    38	    return {"check": name, "status": status, "detail": detail, **extra}
    39	
    40	
    41	def spf(domain: str, dns) -> dict:
    42	    recs = [r for r in dns(domain, "TXT") if r.lower().startswith("v=spf1")]
    43	    if not recs:
    44	        return _chk("SPF", "fail", f"no SPF record at {domain}")
    45	    if len(recs) > 1:
    46	        return _chk("SPF", "fail", f"{len(recs)} SPF records (exactly one is allowed)", record=recs)
    47	    rec = recs[0]
    48	    lookups = len(re.findall(r"\b(?:include:|a\b|mx\b|ptr\b|exists:|redirect=)", rec))
    49	    tail = re.search(r"([~\-+?]?)all\b", rec)
    50	    q = tail.group(1) if tail else None
    51	    if q == "-":
    52	        st, d = "pass", "hard fail (-all)"
    53	    elif q == "~":
    54	        st, d = "warn", "soft fail (~all): receivers may accept forged mail; move to -all once every sender is listed"
    55	    elif q == "?" or q is None:
    56	        st, d = "fail", "no restrictive 'all' (neutral or missing)"
    57	    else:
    58	        st, d = "fail", "+all lets anyone send as this domain"
    59	    if lookups > 10:
    60	        st, d = "fail", f"{lookups} DNS lookups (limit 10)"
    61	    return _chk("SPF", st, d, record=rec, direct_lookups=lookups)
    62	
    63	
    64	def dkim(domain: str, dns, selectors: list[str] | None = None) -> dict:
    65	    found, bad = [], []
    66	    for sel in selectors or DEFAULT_SELECTORS:
    67	        for r in dns(f"{sel}._domainkey.{domain}", "TXT"):
    68	            if re.search(r"\bp=[A-Za-z0-9+/=]{20,}", r) and (not re.search(r"v=", r) or re.search(r"v=DKIM1", r)):
    69	                found.append(sel)
    70	                break
    71	            bad.append(sel)
    72	    if found:
    73	        return _chk("DKIM", "pass", f"valid public key at selector(s): {', '.join(found)}", selectors=found)
    74	    if bad:
    75	        return _chk("DKIM", "fail", f"record present but no usable key at: {', '.join(bad)}")
    76	    return _chk("DKIM", "fail", f"no DKIM key at the {len(selectors or DEFAULT_SELECTORS)} common selectors checked (the real selector is set with the sending tool)")
    77	
    78	
    79	def dmarc(domain: str, dns) -> dict:
    80	    host = domain
    81	    for cand in (f"_dmarc.{domain}", f"_dmarc.{'.'.join(domain.split('.')[-2:])}"):
    82	        recs = [r for r in dns(cand, "TXT") if r.upper().startswith("V=DMARC1")]
    83	        if recs:
    84	            host = cand
    85	            break
    86	    else:
    87	        return _chk("DMARC", "fail", f"no DMARC record at _dmarc.{domain}")
    88	    rec = recs[0]
    89	    m = re.search(r"\bp=(\w+)", rec, re.I)
    90	    pol = (m.group(1).lower() if m else "")
    91	    if pol in ("reject", "quarantine"):
    92	        return _chk("DMARC", "pass", f"policy {pol}", record=rec, at=host)
    93	    if pol == "none":
    94	        return _chk("DMARC", "warn", "policy none: monitoring only; move to quarantine once reports are clean", record=rec, at=host)
    95	    return _chk("DMARC", "fail", "no valid policy tag", record=rec, at=host)
    96	
    97	
    98	def unsubscribe(headers: dict, kind: str) -> dict:
    99	    lu = headers.get("List-Unsubscribe", "")
   100	    post = headers.get("List-Unsubscribe-Post", "")
   101	    https = re.search(r"<https://[^>\s]+>", lu)
   102	    mailto = re.search(r"<mailto:[^>\s]+>", lu)
   103	    ok_post = post.strip().lower() == "list-unsubscribe=one-click"
   104	    if kind == "cold":
   105	        miss = [n for n, v in (("https link", https), ("mailto link", mailto), ("One-Click post header", ok_post)) if not v]
   106	        if miss:
   107	            return _chk("Unsubscribe headers", "fail", "cold mail needs List-Unsubscribe (https and mailto) and List-Unsubscribe-Post: missing " + ", ".join(miss))
   108	        return _chk("Unsubscribe headers", "pass", "List-Unsubscribe (https, mailto) and One-Click post present", header=lu)
   109	    if lu and (not https or not ok_post):
   110	        return _chk("Unsubscribe headers", "warn", "warm mail: header present but not one-click")
   111	    return _chk("Unsubscribe headers", "pass", "warm one-to-one mail: the opt-out line in the body is the mechanism" + ("; header present" if lu else ""))
   112	
   113	
   114	def run(domain: str, *, dns=dig, selectors: list[str] | None = None, headers: dict | None = None, kind: str = "cold",
   115	        now: datetime | None = None) -> dict:
   116	    checks = []
   117	    try:
   118	        checks.append(spf(domain, dns))
   119	        checks.append(dkim(domain, dns, selectors))
   120	        checks.append(dmarc(domain, dns))
   121	    except DnsError as exc:
   122	        checks.append(_chk("DNS", "fail", f"lookup failed: {exc}"))
   123	    if headers is not None:
   124	        checks.append(unsubscribe(headers, kind))
   125	    levels = {c["status"] for c in checks}
   126	    overall = "fail" if "fail" in levels else "warn" if "warn" in levels else "pass"
   127	    return {"domain": domain, "kind": kind, "checked_at": (now or datetime.now(timezone.utc)).isoformat(timespec="seconds").replace("+00:00", "Z"),
   128	            "checks": checks, "overall": overall}
   129	
   130	
   131	def render(doc: dict) -> str:
   132	    lines = [f"preflight {doc['domain']} ({doc['kind']})  checked {doc['checked_at']}"]
   133	    for c in doc["checks"]:
   134	        lines.append(f"  {c['status'].upper():5} {c['check']}: {c['detail']}")
   135	    lines.append(f"  overall: {doc['overall'].upper()}")
   136	    return "\n".join(lines)

exec
/bin/zsh -lc 'nl -ba 03-pipelines/aeo/tracker.py; nl -ba 03-pipelines/aeo/gaps.py; nl -ba 03-pipelines/aeo/cli.py; nl -ba 03-pipelines/email/cli.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""AEO tracker: observation rows, baseline replay and the live run (SPEC 3.4 P7).
     2	
     3	Rules this module keeps:
     4	  * Mention, denial, link, position and source surface are separate fields (never one score).
     5	  * A missing engine stays missing: its rows carry status "missing" and null fields, and its summary
     6	    reports `observed: 0`, never 0/16. An engine that errored is "error", also not a zero.
     7	  * The 2026-11-19 baseline is replayed from its raw captures with the strict scorer. The replay must
     8	    reproduce its own denominators exactly; the live tracker run is a separate observation.
     9	"""
    10	from __future__ import annotations
    11	
    12	from datetime import datetime, timezone
    13	from pathlib import Path
    14	
    15	from . import zsaeo
    16	
    17	# What the corrected baseline claims (research/07-aeo-baseline/baseline-2026-11-19.md).
    18	EXPECTED = {
    19	    "google_ai_mode": {"category_visible": (5, 16), "all_citation": (9, 20)},
    20	    "perplexity": {"category_visible": (0, 16), "all_citation": (2, 20)},
    21	}
    22	LIVE_ENGINES = ("chatgpt", "claude", "gemini", "google_ai_mode")   # SPEC 3.4 P7; claude_web, perplexity are baseline extras
    23	FIELDS_UNAVAILABLE = ("mention", "denial", "link", "position", "source_surface", "owned_citation")
    24	
    25	
    26	def _iso(dt: datetime) -> str:
    27	    return dt.astimezone(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")
    28	
    29	
    30	def position_of(text: str, brand, zs) -> int | None:
    31	    """1-based order of the brand among the known names in the answer (brand and competitors), by first
    32	    mention. None when the brand is not mentioned. Competitors are the configured list only."""
    33	    m = brand.strong.search(text or "")
    34	    if not m:
    35	        return None
    36	    first = {n: rx.search(text).start() for n, rx in brand.competitor_patterns().items() if rx.search(text)}
    37	    return 1 + sum(1 for s in first.values() if s < m.start())
    38	
    39	
    40	def source_surface(text: str, links: list[str], brand, zs) -> tuple[str | None, bool | None, bool]:
    41	    """(surface, owned_in_source_list, link_anywhere). surface is where an owned URL shows up."""
    42	    c = zs.citation
    43	    in_text = any(c.host_matches(c.hostname_of(u), brand.domain) for u in c.extract_urls(text or ""))
    44	    in_links = any(c.host_matches(c.hostname_of(u), brand.domain) for u in (links or []))
    45	    surface = "both" if in_text and in_links else "answer_text" if in_text else "source_panel" if in_links else None
    46	    return surface, (in_links if links is not None else None), in_text or in_links
    47	
    48	
    49	def observation(engine: str, prompt_id: int, scored: dict | None, *, status: str, observed_at: datetime,
    50	                raw_path: str | None, kind: str, text: str = "", links: list[str] | None = None,
    51	                brand=None, zs=None, error: str | None = None, extra: dict | None = None) -> dict:
    52	    """One aeo_checks row (schema 3.5). `scored` is a zs_aeo score_answer dict, or None when not observed."""
    53	    row: dict = {"prompt_id": str(prompt_id), "engine": engine, "observed_at": _iso(observed_at), "status": status,
    54	                 "raw_path": raw_path, "source_url": f"file:{raw_path}" if raw_path else f"engine:{engine}",
    55	                 "rights_note": "Own research capture of public AI answers; only scored flags are stored"}
    56	    d: dict = {"kind": kind}
    57	    if status == "ok" and scored is not None:
    58	        surface, owned_src, link_any = source_surface(text, links, brand, zs)
    59	        row.update(mention=bool(scored["brand_mention"]), denial=bool(scored["denial"]), link=bool(link_any),
    60	                   position=position_of(text, brand, zs), source_surface=surface,
    61	                   owned_citation=owned_src if links else None)
    62	        d.update(visible=bool(scored["visible"]), citation=bool(scored["citation"]),
    63	                 competitors=scored["competitors"], cited_urls=scored["cited_urls"],
    64	                 lookalike_hosts=scored["lookalike_hosts"], email_only=bool(scored["email_only"]),
    65	                 answer_chars=len(text or ""))
    66	    else:
    67	        if error:
    68	            d["error"] = error[:300]
    69	    d.update(extra or {})
    70	    row["data"] = d
    71	    return row
    72	
    73	
    74	def missing_rows(engine: str, prompts: dict[int, dict], observed_at: datetime, reason: str, kind: str) -> list[dict]:
    75	    return [observation(engine, pid, None, status="missing", observed_at=observed_at, raw_path=None, kind=kind,
    76	                        error=reason) for pid in sorted(prompts)]
    77	
    78	
    79	# ---- baseline replay ---------------------------------------------------------------------------
    80	def replay_baseline() -> dict:
    81	    """Re-score the raw UI captures of 2026-11-19 with the strict scorer. Returns summary and rows."""
    82	    zs = zsaeo.load()
    83	    brand = zsaeo.brand(zs)
    84	    prompts = zsaeo.prompts()
    85	    at = datetime(2026, 11, 19, 12, 0, tzinfo=timezone.utc)
    86	    scored_rows: list[dict] = []
    87	    observations: list[dict] = []
    88	    for engine in zsaeo.UI_ENGINES:
    89	        f, raw = zsaeo.raw_ui(engine)
    90	        ui = zs.uiimport.load_ui_rows(engine, raw)
    91	        rows = zs.track.ui_rows(engine, ui, prompts, brand)
    92	        scored_rows += rows
    93	        rel = _rel(f)
    94	        for r, u in zip(rows, ui):
    95	            ok = not r.get("error")
    96	            observations.append(observation(engine, r["id"], r if ok else None, status="ok" if ok else "error",
    97	                                            observed_at=at, raw_path=rel, kind="baseline_replay", text=r["text"],
    98	                                            links=list(u["links"]), brand=brand, zs=zs, error=r.get("error")))
    99	    summ = zs.track.summarize(scored_rows)
   100	    return {"summary": summ, "rows": scored_rows, "observations": observations, "checks": check_expected(summ)}
   101	
   102	
   103	def _rel(p: Path) -> str:
   104	    from _lib import paths
   105	    return paths.rel_to_root(p)
   106	
   107	
   108	def check_expected(summary: dict) -> list[dict]:
   109	    """One entry per claimed denominator: observed vs expected, pass or fail. An engine absent from the
   110	    summary fails (it is missing, not zero)."""
   111	    out = []
   112	    for eng, exp in EXPECTED.items():
   113	        s = summary.get(eng)
   114	        if s is None:
   115	            for k, (x, n) in exp.items():
   116	                out.append({"engine": eng, "metric": k, "expected": f"{x}/{n}", "observed": "missing", "pass": False})
   117	            continue
   118	        got = {"category_visible": (s["category"]["visible"], s["category"]["n"]),
   119	               "all_citation": (s["all"]["citation"], s["all"]["n"])}
   120	        for k, want in exp.items():
   121	            out.append({"engine": eng, "metric": k, "expected": f"{want[0]}/{want[1]}",
   122	                        "observed": f"{got[k][0]}/{got[k][1]}", "pass": got[k] == want})
   123	    return out
   124	
   125	
   126	# ---- summaries that keep missing missing -------------------------------------------------------
   127	def summarize_observations(observations: list[dict], engines: list[str]) -> dict:
   128	    """Per requested engine: status counts and, only when something was observed, ratios over observed rows."""
   129	    out: dict = {}
   130	    for eng in engines:
   131	        rows = [o for o in observations if o["engine"] == eng]
   132	        st = {s: sum(1 for o in rows if o["status"] == s) for s in ("ok", "missing", "error")}
   133	        d: dict = {"status_counts": st}
   134	        ok = [o for o in rows if o["status"] == "ok"]
   135	        if not ok:
   136	            d.update(state="missing" if st["missing"] or not rows else "error", observed=0, visible=None,
   137	                     citation=None, note="not observed in this run; this is not a score of 0")
   138	        else:
   139	            cat = [o for o in ok if _is_category(o)]
   140	            d.update(state="observed", observed=len(ok),
   141	                     mentioned=sum(1 for o in ok if o["mention"]),
   142	                     visible=sum(1 for o in ok if o["data"].get("visible")),
   143	                     linked=sum(1 for o in ok if o["link"]), denial=sum(1 for o in ok if o["denial"]),
   144	                     citation=sum(1 for o in ok if o["data"].get("citation")),
   145	                     category_visible=f"{sum(1 for o in cat if o['data'].get('visible'))}/{len(cat)}",
   146	                     not_observed=st["missing"] + st["error"])
   147	        out[eng] = d
   148	    return out
   149	
   150	
   151	def _is_category(o: dict) -> bool:
   152	    return 5 <= int(o["prompt_id"]) <= 20     # prompts 1-4 are branded (research/07-aeo-baseline/prompts.json)
   153	
   154	
   155	# ---- live run ----------------------------------------------------------------------------------
   156	LANE_HOSTS = {"chatgpt": ("codex-cli-oauth", "gpt-6.1-sol"), "claude": ("claude-cli-oauth", "claude-sonnet-5-5"),
   157	              "claude_web": ("claude-cli-oauth", "claude-sonnet-5-5"), "gemini": ("127.0.0.1:11458", "gemini-3.8-flash")}
   158	
   159	
   160	def run_live(engines: list[str], *, now: datetime, ui_files: dict[str, Path] | None = None,
   161	             prompt_ids: list[int] | None = None, workers: int = 4, runner_for: dict | None = None,
   162	             log=print, handle=None, rehearsal: bool = False, store=None) -> list[dict]:
   163	    """Observe `engines` on the prompts. A lane that cannot run, or a UI engine with no capture, is
   164	    recorded as missing for every prompt. Returns observation rows."""
   165	    from _lib import models
   166	    zs = zsaeo.load()
   167	    brand = zsaeo.brand(zs)
   168	    allp = zsaeo.prompts()
   169	    prompts = {i: allp[i] for i in (prompt_ids or sorted(allp))}
   170	    ui_files = ui_files or {}
   171	    obs: list[dict] = []
   172	    for eng in engines:
   173	        if eng in zsaeo.UI_ENGINES or eng == "google_ai_mode":
   174	            f = ui_files.get(eng)
   175	            if f is None:
   176	                log(f"{eng}: no capture file given; recording missing for {len(prompts)} prompts")
   177	                obs += missing_rows(eng, prompts, now, f"{eng} needs a browser capture (--ui {eng}=FILE); none supplied",
   178	                                    "track")
   179	                continue
   180	            raw = __import__("json").loads(Path(f).read_text(encoding="utf-8"))["results"]
   181	            for r in raw:
   182	                r["id"] = int(r["id"])
   183	            ui = zs.uiimport.load_ui_rows(eng, [r for r in raw if r["id"] in prompts])
   184	            rows = zs.track.ui_rows(eng, ui, prompts, brand)
   185	            for r, u in zip(rows, ui):
   186	                ok = not r.get("error")
   187	                obs.append(observation(eng, r["id"], r if ok else None, status="ok" if ok else "error", observed_at=now,
   188	                                       raw_path=_rel(Path(f)), kind="track", text=r["text"], links=list(u["links"]),
   189	                                       brand=brand, zs=zs, error=r.get("error")))
   190	            continue
   191	        if eng not in LANE_HOSTS:
   192	            obs += missing_rows(eng, prompts, now, f"unknown engine {eng}", "track")
   193	            continue
   194	        host, model = LANE_HOSTS[eng]
   195	        plist = [prompts[i] for i in sorted(prompts)]
   196	        log(f"{eng}: running {len(plist)} prompts ({model})")
   197	        rows = zs.track.run_lanes(plist, brand, [eng], workers=workers, runner_for=runner_for)
   198	        n_ok = 0
   199	        for r in rows:
   200	            ok = not r.get("error") and bool((r.get("text") or "").strip())
   201	            n_ok += ok
   202	            obs.append(observation(eng, r["id"], r if ok else None, status="ok" if ok else "error", observed_at=now,
   203	                                   raw_path=None, kind="track", text=r.get("text") or "",
   204	                                   links=r.get("source_links") or None, brand=brand, zs=zs, error=r.get("error"),
   205	                                   extra={"model": model, "secs": r.get("secs")}))
   206	        try:
   207	            models.record_external_call(host=host, model=model, pipeline="aeo", step=f"track-{eng}",
   208	                                        prompt=f"{eng} x {len(plist)} prompts", ok=n_ok > 0,
   209	                                        error=None if n_ok else "no answer observed", rehearsal=rehearsal,
   210	                                        store=store, handle=handle)
   211	        except Exception as exc:                      # a logging failure must not hide the observation
   212	            log(f"warning: could not log {eng} model call: {exc}")
   213	    return obs
   214	
   215	
   216	def write_rows(observations: list[dict], *, run_id: str, rehearsal: bool = False, store=None) -> dict:
   217	    """Append observations to aeo_checks. The key makes a re-run write nothing new."""
   218	    from _lib.data import default_store
   219	    store = store or default_store()
   220	    written = skipped = 0
   221	    for o in observations:
   222	        key = f"aeo:{o['data'].get('kind')}:{o['engine']}:{o['prompt_id']}:{o['observed_at']}"
   223	        if o["data"].get("kind") == "track":
   224	            key += f":{run_id}"
   225	        res = store.append("aeo_checks", dict(o), rehearsal=rehearsal, idempotency_key=key)
   226	        written += 1 if res.written else 0
   227	        skipped += 0 if res.written else 1
   228	    return {"written": written, "already_present": skipped}
   229	
   230	
   231	def is_unique_per_run(rows: list[dict]) -> bool:
   232	    keys = {(r["engine"], r["prompt_id"]) for r in rows}
   233	    return len(keys) == len(rows)
   234	
     1	"""Pick which prompts get a page (SPEC 3.4 P7: gaps first, prompt 17 is the first page).
     2	
     3	Gap = number of baseline engines (of six) that do not show the brand for that prompt. A prompt is a
     4	candidate only when a public page supports an answer (evidence strength above 0) and it is not a price
     5	question or a "best/top" ranking question (we may not promise a ranking or state a price).
     6	Ranking: gap + strength, ties by lower prompt id. Prompt 17 is forced first.
     7	"""
     8	from __future__ import annotations
     9	
    10	import json
    11	import re
    12	from pathlib import Path
    13	
    14	from . import zsaeo
    15	
    16	MAP_FILE = Path(__file__).with_name("evidence-map.json")
    17	ENGINES = ("chatgpt", "claude", "claude_web", "gemini", "google_ai_mode", "perplexity")
    18	
    19	
    20	def visibility_matrix() -> dict[int, dict[str, bool]]:
    21	    """prompt id -> engine -> visible (strict rescoring of every baseline answer)."""
    22	    zs = zsaeo.load()
    23	    brand = zsaeo.brand(zs)
    24	    m: dict[int, dict[str, bool]] = {}
    25	    _, llm = zsaeo.raw_llm()
    26	    for r in llm:
    27	        s = zs.citation.score_answer(r["text"], brand, None)
    28	        m.setdefault(r["id"], {})[r["engine"]] = bool(s["visible"])
    29	    for eng in zsaeo.UI_ENGINES:
    30	        _, raw = zsaeo.raw_ui(eng)
    31	        for u in zs.uiimport.load_ui_rows(eng, raw):
    32	            if not u["complete"]:
    33	                continue
    34	            s = zs.citation.score_answer(u["text"], brand, u["links"])
    35	            m.setdefault(u["id"], {})[eng] = bool(s["visible"])
    36	    return m
    37	
    38	
    39	def rank(matrix: dict[int, dict[str, bool]] | None = None, emap: dict | None = None) -> dict:
    40	    matrix = matrix if matrix is not None else visibility_matrix()
    41	    emap = emap or json.loads(MAP_FILE.read_text(encoding="utf-8"))
    42	    prompts = zsaeo.prompts()
    43	    pats = {k: re.compile(v, re.I) for k, v in emap["excluded_patterns"].items()}
    44	    rows = []
    45	    for pid, p in sorted(prompts.items()):
    46	        if p["type"] != "category":
    47	            continue
    48	        seen = [e for e in ENGINES if matrix.get(pid, {}).get(e)]
    49	        unobserved = [e for e in ENGINES if e not in matrix.get(pid, {})]
    50	        gap = len(ENGINES) - len(seen) - len(unobserved)          # engines observed where we are not shown
    51	        ev = emap["prompts"].get(str(pid), {"strength": 0, "pages": []})
    52	        why_not = [k for k, rx in pats.items() if rx.search(p["q"])]
    53	        if ev["strength"] == 0:
    54	            why_not.append("no public page supports an answer")
    55	        rows.append({"prompt_id": pid, "q": p["q"], "visible_on": seen, "unobserved": unobserved, "gap": gap,
    56	                     "evidence_strength": ev["strength"], "evidence_pages": ev["pages"],
    57	                     "score": gap + ev["strength"], "eligible": not why_not, "excluded_because": why_not})
    58	    elig = sorted((r for r in rows if r["eligible"] and r["prompt_id"] != emap["forced_first"]),
    59	                  key=lambda r: (-r["score"], r["prompt_id"]))
    60	    forced = next(r for r in rows if r["prompt_id"] == emap["forced_first"])
    61	    picks = [dict(forced, reason="forced first page (SPEC 3.4 P7)")] + [dict(r, reason="highest gap plus evidence among eligible prompts") for r in elig[:2]]
    62	    return {"engines": list(ENGINES), "ranked": sorted(rows, key=lambda r: (-r["score"], r["prompt_id"])), "picks": picks}
     1	"""engine aeo: AEO tracker, gap picker, answer pages, lint, evidence and claim checks (P09). See PIPELINE.md."""
     2	from __future__ import annotations
     3	
     4	import json
     5	import sys
     6	from datetime import datetime, timezone
     7	from pathlib import Path
     8	
     9	SUMMARY = "track AI answer visibility, pick gaps, build answer pages with evidence, lint them and check claims"
    10	
    11	
    12	def register(parser) -> None:
    13	    sub = parser.add_subparsers(dest="aeo_cmd", metavar="<command>")
    14	
    15	    p = sub.add_parser("track", help="replay the 2026-11-19 baseline, or observe engines now")
    16	    p.add_argument("--replay-baseline", action="store_true",
    17	                   help="re-score the raw baseline captures; must reproduce 5/16 9/20 (Google AI Mode) and 0/16 2/20 (Perplexity)")
    18	    p.add_argument("--drop", action="append", default=[], metavar="ENGINE",
    19	                   help="replay without this engine (shows that a missing engine stays missing)")
    20	    p.add_argument("--engines", default="chatgpt,claude,gemini,google_ai_mode",
    21	                   help="live run: comma list of chatgpt,claude,gemini,google_ai_mode,perplexity")
    22	    p.add_argument("--ui", action="append", default=[], metavar="ENGINE=FILE",
    23	                   help="browser capture (raw JSON like the baseline) for a UI engine; without one the engine is recorded missing")
    24	    p.add_argument("--prompts", help="comma list of prompt ids (default all 20)")
    25	    p.add_argument("--workers", type=int, default=4)
    26	    p.add_argument("--record", action="store_true", help="append rows to the aeo_checks table (idempotent)")
    27	    p.add_argument("--rehearsal", action="store_true", help="record to the rehearsal store only")
    28	    p.add_argument("--out", help="output folder (default 07-outputs/acceptance-01/aeo)")
    29	    p.add_argument("--now", help="ISO time to stamp the run (default: the clock)")
    30	    p.add_argument("--run-id", help="stable id for the live run (default: from the time)")
    31	    p.set_defaults(func=cmd_track)
    32	
    33	    p = sub.add_parser("gaps", help="rank prompts by visibility gap and public evidence; pick pages (17 first)")
    34	    p.add_argument("--out", help="folder for gaps.json")
    35	    p.add_argument("--count", type=int, default=3)
    36	    p.set_defaults(func=cmd_gaps)
    37	
    38	    p = sub.add_parser("build", help="build index.html and schema.jsonld for every page, plus the local preview site")
    39	    p.add_argument("--out", help="aeo output folder")
    40	    p.add_argument("--preview-origin", default="http://aeo-preview.example:8099",
    41	                   help="origin written into the local preview files (aeo.js refuses loopback names, so preview-check maps this name to 127.0.0.1)")
    42	    p.set_defaults(func=cmd_build)
    43	
    44	    p = sub.add_parser("lint", help="check pages: question headings, 40-60 word answers, JSON-LD, claims, banned words")
    45	    p.add_argument("pages", nargs="*", help="page folders (default: every page under the output folder)")
    46	    p.add_argument("--out", help="aeo output folder")
    47	    p.add_argument("--require-tick", action="store_true", help="also fail while a person's tick is missing")
    48	    p.add_argument("--json", action="store_true")
    49	    p.set_defaults(func=cmd_lint)
    50	
    51	    p = sub.add_parser("evidence-check", help="re-find every evidence quote in its stored snapshot and check the SHA-256")
    52	    p.add_argument("--out", help="aeo output folder")
    53	    p.set_defaults(func=cmd_evidence)
    54	
    55	    p = sub.add_parser("claim-check", help="second-model claim check (Sol), and merge a Jev check from a file")
    56	    p.add_argument("--out", help="aeo output folder")
    57	    p.add_argument("--sol", action="store_true", help="run GPT-6.1 Sol through codex exec")
    58	    p.add_argument("--jev-file", help="merge Jev verdicts (JSON written from the jev_evaluate calls)")
    59	    p.add_argument("--write-jev-requests", action="store_true", help="write the Jev request file (claims with no answer yet) and stop")
    60	    p.add_argument("--ingest-jev", help="raw Jev answers {slug: {claim_id: p}}; saved into --jev-file by claim fingerprint, then stop")
    61	    p.add_argument("--rehearsal", action="store_true")
    62	    p.set_defaults(func=cmd_claims)
    63	
    64	    p = sub.add_parser("preview-check", help="serve the local preview and run `npx aeo.js@latest check`")
    65	    p.add_argument("--out", help="aeo output folder")
    66	    p.add_argument("--port", type=int, default=8099)
    67	    p.add_argument("--min-score", type=int, default=90)
    68	    p.set_defaults(func=cmd_preview)
    69	
    70	    p = sub.add_parser("site-fixes", help="write the site-wide fixes (llms.txt, RSS, sitemap lastmod, entity text) with real URLs")
    71	    p.add_argument("--out", help="aeo output folder")
    72	    p.set_defaults(func=cmd_site_fixes)
    73	
    74	    p = sub.add_parser("package", help="write review.json, rights.json, HUMAN-needed.json and manifest.json for the aeo output folder")
    75	    p.add_argument("--out", help="aeo output folder")
    76	    p.set_defaults(func=cmd_package)
    77	
    78	    parser.set_defaults(func=lambda a: (parser.print_help(), 2)[1])
    79	
    80	
    81	def _root() -> Path:
    82	    from _lib import paths
    83	    return paths.engine_root()
    84	
    85	
    86	def _out(args) -> Path:
    87	    return Path(args.out) if getattr(args, "out", None) else _root() / "07-outputs" / "acceptance-01" / "aeo"
    88	
    89	
    90	def _now(args) -> datetime:
    91	    s = getattr(args, "now", None)
    92	    return datetime.fromisoformat(s.replace("Z", "+00:00")) if s else datetime.now(timezone.utc)
    93	
    94	
    95	def _write_jsonl(path: Path, rows: list[dict]) -> None:
    96	    from _lib.atomic import atomic_write_text
    97	    atomic_write_text(path, "".join(json.dumps(r, sort_keys=True, ensure_ascii=False) + "\n" for r in rows))
    98	
    99	
   100	# ---- track -------------------------------------------------------------------------------------
   101	def cmd_track(args) -> int:
   102	    from _lib.atomic import atomic_write_json
   103	    from aeo import tracker
   104	    out = _out(args)
   105	    out.mkdir(parents=True, exist_ok=True)
   106	    if args.replay_baseline:
   107	        return _replay(args, out, tracker, atomic_write_json)
   108	    return _live(args, out, tracker, atomic_write_json)
   109	
   110	
   111	def _replay(args, out: Path, tracker, atomic_write_json) -> int:
   112	    res = tracker.replay_baseline()
   113	    obs = [o for o in res["observations"] if o["engine"] not in args.drop]
   114	    summary = {k: v for k, v in res["summary"].items() if k not in args.drop}
   115	    checks = tracker.check_expected(summary)
   116	    demo_engines = list(tracker.EXPECTED) + ["chatgpt"]          # chatgpt was not part of the UI replay: stays missing
   117	    observed = tracker.summarize_observations(obs, demo_engines)
   118	    print("baseline replay (raw captures of 2026-11-19, strict scorer)")
   119	    for c in checks:
   120	        print(f"  {'PASS' if c['pass'] else 'FAIL'}  {c['engine']:<15} {c['metric']:<16} expected {c['expected']:<6} observed {c['observed']}")
   121	    for eng in demo_engines:
   122	        s = observed[eng]
   123	        if s["state"] == "observed":
   124	            print(f"  {eng:<15} observed {s['observed']} answers; category visible {s['category_visible']}; "
   125	                  f"visible {s['visible']} cited {s['citation']} denial {s['denial']}")
   126	        else:
   127	            print(f"  {eng:<15} MISSING (observed 0): {s['note']}")
   128	    ok = all(c["pass"] for c in checks)
   129	    doc = {"kind": "baseline_replay", "baseline_date": "2026-11-19", "dropped": args.drop, "checks": checks,
   130	           "summary_by_engine": observed, "all_pass": ok, "scorer": "tools/aeo zs_aeo.citation.score_answer (strict hostname match)"}
   131	    name = "replay-baseline.json" if not args.drop else f"replay-baseline-drop-{'-'.join(args.drop)}.json"
   132	    atomic_write_json(out / name, doc)
   133	    if not args.drop:
   134	        _write_jsonl(out / "observations-baseline.jsonl", obs)
   135	        if args.record:
   136	            print("recorded:", tracker.write_rows(obs, run_id="baseline-2026-11-19", rehearsal=args.rehearsal))
   137	    print(f"wrote {out / name}")
   138	    return 0 if ok else 1
   139	
   140	
   141	def _live(args, out: Path, tracker, atomic_write_json) -> int:
   142	    now = _now(args)
   143	    run_id = args.run_id or now.strftime("run-%Y%m%dT%H%M%SZ")
   144	    engines = [e.strip() for e in args.engines.split(",") if e.strip()]
   145	    ui = {}
   146	    for item in args.ui:
   147	        eng, _, f = item.partition("=")
   148	        ui[eng] = Path(f)
   149	    ids = [int(x) for x in args.prompts.split(",")] if args.prompts else None
   150	    obs = tracker.run_live(engines, now=now, ui_files=ui, prompt_ids=ids, workers=args.workers,
   151	                           log=lambda m: print(m, flush=True), rehearsal=args.rehearsal)
   152	    summ = tracker.summarize_observations(obs, engines)
   153	    for eng, s in summ.items():
   154	        if s["state"] == "observed":
   155	            print(f"  {eng:<15} observed {s['observed']}; category visible {s['category_visible']}; mentioned {s['mentioned']} "
   156	                  f"linked {s['linked']} cited {s['citation']} denial {s['denial']}; not observed {s['not_observed']}")
   157	        else:
   158	            print(f"  {eng:<15} {s['state'].upper()} (observed 0): {s['note']}")
   159	    _write_jsonl(out / "observations.jsonl", obs)
   160	    atomic_write_json(out / "track-summary.json", {"run_id": run_id, "at": now.isoformat(), "engines": engines,
   161	                                                    "summary": summ, "note": "ratios are over observed answers only"})
   162	    if args.record:
   163	        print("recorded:", tracker.write_rows(obs, run_id=run_id, rehearsal=args.rehearsal))
   164	    print(f"wrote {out / 'observations.jsonl'} and track-summary.json")
   165	    return 0
   166	
   167	
   168	# ---- gaps --------------------------------------------------------------------------------------
   169	def cmd_gaps(args) -> int:
   170	    from _lib.atomic import atomic_write_json
   171	    from aeo import gaps
   172	    r = gaps.rank()
   173	    picks = r["picks"][:args.count]
   174	    ids = [x["prompt_id"] for x in picks]
   175	    print("rank  prompt  gap  strength  score  eligible  engines showing the brand")
   176	    for i, row in enumerate(r["ranked"], 1):
   177	        mark = "  <- page" if row["prompt_id"] in ids else ""
   178	        print(f"{i:>4}  {row['prompt_id']:>6}  {row['gap']:>3}  {row['evidence_strength']:>8}  {row['score']:>5}  "
   179	              f"{str(row['eligible']):<8}  {','.join(row['visible_on']) or '-'}{mark}")
   180	    print(f"pages: {ids}")
   181	    out = _out(args)
   182	    out.mkdir(parents=True, exist_ok=True)
   183	    atomic_write_json(out / "gaps.json", {**r, "picks": picks})
   184	    return 0
   185	
   186	
   187	# ---- build / lint / evidence / claims / preview / fixes ----------------------------------------
   188	def cmd_build(args) -> int:
   189	    from aeo import build
   190	    res = build.build_all(_out(args), preview_origin=args.preview_origin)
   191	    for p in res["pages"]:
   192	        print(f"built {p}")
   193	    print(f"preview site: {res['preview']} ({res['files']} files)")
   194	    return 0
   195	
   196	
   197	def cmd_lint(args) -> int:
   198	    from aeo import lint
   199	    out = _out(args)
   200	    dirs = [Path(p) for p in args.pages] or lint.page_dirs(out)
   201	    if not dirs:
   202	        print("no pages found", file=sys.stderr)
   203	        return 2
   204	    results = [lint.lint_page(d, out_root=out, require_tick=args.require_tick) for d in dirs]
   205	    if args.json:
   206	        print(json.dumps(results, indent=1))
   207	    else:
   208	        for r in results:
   209	            print(f"{'PASS' if r['pass'] else 'FAIL'}  {r['page']}  ({r['passed']}/{r['total']} checks; pending person ticks: {r['pending_ticks']})")
   210	            for c in r["checks"]:
   211	                if not c["pass"]:
   212	                    print(f"      fail {c['check']}: {c['detail']}")
   213	    from _lib.atomic import atomic_write_json
   214	    if not args.pages:
   215	        atomic_write_json(out / "lint.json", {"pages": results, "all_pass": all(r["pass"] for r in results)})
   216	    return 0 if all(r["pass"] for r in results) else 1
   217	
   218	
   219	def cmd_evidence(args) -> int:
   220	    from aeo import lint
   221	    out = _out(args)
   222	    bad = 0
   223	    for d in lint.page_dirs(out):
   224	        res = lint.check_evidence(d, out)
   225	        for e in res["entries"]:
   226	            print(f"{'ok  ' if e['ok'] else 'FAIL'}  {d.name} {e['id']}  {e['url']}  {e['problem'] or ''}")
   227	            bad += 0 if e["ok"] else 1
   228	    print(f"evidence problems: {bad}")
   229	    return 1 if bad else 0
   230	
   231	
   232	def cmd_claims(args) -> int:
   233	    from aeo import claimcheck
   234	    if args.ingest_jev:
   235	        import json
   236	        n = claimcheck.ingest(_out(args), args.jev_file, json.loads(open(args.ingest_jev, encoding="utf-8").read()))
   237	        print(f"saved {n} Jev answers into {args.jev_file}")
   238	        return 0
   239	    return claimcheck.run(_out(args), sol=args.sol, jev_file=args.jev_file, write_requests=args.write_jev_requests,
   240	                          rehearsal=args.rehearsal)
   241	
   242	
   243	def cmd_preview(args) -> int:
   244	    from aeo import previewcheck
   245	    res = previewcheck.run(_out(args), port=args.port, min_score=args.min_score)
   246	    print(json.dumps({k: v for k, v in res.items() if k != "raw"}, indent=1))
   247	    return 0 if res["pass"] else 1
   248	
   249	
   250	def cmd_site_fixes(args) -> int:
   251	    from aeo import build
   252	    res = build.site_fixes(_out(args))
   253	    for f in res:
   254	        print(f"wrote {f}")
   255	    return 0
   256	
   257	
   258	def cmd_package(a) -> int:
   259	    from aeo import package
   260	    out = Path(a.out) if getattr(a, "out", None) else _root() / "07-outputs" / "acceptance-01" / "aeo"
   261	    print(json.dumps(package.run(_root(), out), indent=2))
   262	    return 0
     1	"""engine email: draft, lint, review and release plain-text mail drafts (P09). See PIPELINE.md.
     2	
     3	This folder is named `email`, which is also a standard-library package, so it has no __init__.py. The engine loads
     4	this file by path; `_pkg()` registers the folder as the package `zsemail` so the modules can use relative imports.
     5	"""
     6	from __future__ import annotations
     7	
     8	import importlib.machinery
     9	import importlib.util
    10	import json
    11	import sys
    12	from datetime import datetime, timezone
    13	from pathlib import Path
    14	
    15	SUMMARY = "lint plain-text mail drafts, check their evidence, run the sender preflight, and release one approved message to an inert outbox"
    16	HERE = Path(__file__).resolve().parent
    17	
    18	
    19	def _pkg():
    20	    if "zsemail" not in sys.modules:
    21	        spec = importlib.machinery.ModuleSpec("zsemail", None, is_package=True)
    22	        spec.submodule_search_locations = [str(HERE)]
    23	        sys.modules["zsemail"] = importlib.util.module_from_spec(spec)
    24	    return sys.modules["zsemail"]
    25	
    26	
    27	def register(parser) -> None:
    28	    sub = parser.add_subparsers(dest="email_cmd", metavar="<command>")
    29	
    30	    p = sub.add_parser("lint", help="check drafts: plain text, one ask, named sender, opt-out, word limit, no promise or price")
    31	    p.add_argument("files", nargs="+", help=".eml files")
    32	    p.add_argument("--json", action="store_true", help="print the JSON report")
    33	    p.add_argument("--expect-fail", action="store_true",
    34	                   help="planted bad drafts: pass only when lint fails each file on the rules in its X-ZS-Expect-Fail header")
    35	    p.add_argument("--out", help="also write the JSON report here")
    36	    p.set_defaults(func=cmd_lint)
    37	
    38	    p = sub.add_parser("build", help="build .eml files from the draft sources (src/*.json); optionally record draft rows")
    39	    p.add_argument("--src", help="folder of draft source JSON (default: acceptance-01/email/src)")
    40	    p.add_argument("--out", help="output folder (default: acceptance-01/email)")
    41	    p.add_argument("--record", action="store_true", help="append an emails row (status draft) per message; idempotent")
    42	    p.add_argument("--rehearsal", action="store_true", help="record to the rehearsal store")
    43	    p.set_defaults(func=cmd_build)
    44	
    45	    p = sub.add_parser("bad-drafts", help="write the planted bad drafts to bad/")
    46	    p.add_argument("--out", help="email output folder")
    47	    p.set_defaults(func=cmd_bad)
    48	
    49	    p = sub.add_parser("evidence-check", help="every cold first line cites a public page that is in the dated snapshots")
    50	    p.add_argument("--out", help="email output folder")
    51	    p.add_argument("--build-index", action="store_true", help="(re)build evidence-index.json from evidence/pages.json")
    52	    p.set_defaults(func=cmd_evidence)
    53	
    54	    p = sub.add_parser("preflight", help="SPF, DKIM, DMARC and unsubscribe-header check for a sender domain (read-only DNS)")
    55	    p.add_argument("domain")
    56	    p.add_argument("--kind", choices=["warm", "cold"], default="cold")
    57	    p.add_argument("--selector", action="append", default=[], help="DKIM selector to try (repeatable; default: common ones)")
    58	    p.add_argument("--eml", help="a draft whose headers are checked for the unsubscribe headers")
    59	    p.add_argument("--json", action="store_true")
    60	    p.add_argument("--out", help="also write the JSON report here")
    61	    p.set_defaults(func=cmd_preflight)
    62	
    63	    p = sub.add_parser("suppress", help="the suppression list: add, list, check (permanent)")
    64	    ss = p.add_subparsers(dest="sup_cmd", required=True)
    65	    a = ss.add_parser("add"); a.add_argument("ref"); a.add_argument("--reason", required=True); a.add_argument("--rehearsal", action="store_true")
    66	    a.set_defaults(func=cmd_suppress)
    67	    a = ss.add_parser("list"); a.set_defaults(func=cmd_suppress)
    68	    a = ss.add_parser("check"); a.add_argument("ref"); a.set_defaults(func=cmd_suppress)
    69	
    70	    p = sub.add_parser("pack", help="build the gate request (request.json) for one draft")
    71	    p.add_argument("eml")
    72	    p.add_argument("--out", required=True, help="folder for request.json and a copy of the draft")
    73	    p.add_argument("--hours", type=int, default=72)
    74	    p.set_defaults(func=cmd_pack)
    75	
    76	    p = sub.add_parser("send", help="guard (lint, address, suppression, blockers, sequence, preflight), then the gate. Dry run by default")
    77	    p.add_argument("request")
    78	    p.add_argument("--base", help="folder the request's file path is relative to (default: the request's folder)")
    79	    p.add_argument("--execute", action="store_true", help="consume one approval and write the inert outbox item")
    80	    p.add_argument("--rehearsal", action="store_true", help="rehearsal store and sink")
    81	    p.set_defaults(func=cmd_send)
    82	
    83	    p = sub.add_parser("proof", help="run the send scenarios against an inert sink in a throwaway root and write send-proof.json")
    84	    p.add_argument("--out", help="email output folder")
    85	    p.set_defaults(func=cmd_proof)
    86	
    87	    p = sub.add_parser("review", help="lint, evidence, claim check (Sol + Jev) and the record of what a person must still do")
    88	    p.add_argument("--out", help="email output folder")
    89	    p.add_argument("--sol", action="store_true", help="run Sol (codex exec) on every draft's claims")
    90	    p.add_argument("--jev-file", help="Jev answers by fingerprint (shared with the AEO claim check)")
    91	    p.add_argument("--write-jev-requests", action="store_true")
    92	    p.set_defaults(func=cmd_review)
    93	    p = sub.add_parser("package", help="write rights.json, HUMAN-needed.json and manifest.json for the output folder")
    94	    p.add_argument("--out", help="email output folder")
    95	    p.set_defaults(func=cmd_package)
    96	    parser.set_defaults(func=lambda a: (parser.print_help(), 2)[1])
    97	
    98	
    99	# ---- helpers -----------------------------------------------------------------------------------
   100	def _root() -> Path:
   101	    from _lib import paths
   102	    return paths.engine_root()
   103	
   104	
   105	def _out(a) -> Path:
   106	    return Path(a.out) if getattr(a, "out", None) else _root() / "07-outputs" / "acceptance-01" / "email"
   107	
   108	
   109	def _emls(out: Path, include_bad: bool = False) -> list[Path]:
   110	    fs = sorted(p for p in out.glob("*.eml"))
   111	    return fs + (sorted((out / "bad").glob("*.eml")) if include_bad else [])
   112	
   113	
   114	def _write_json(path: Path, doc) -> None:
   115	    from _lib.atomic import atomic_write_json
   116	    atomic_write_json(path, doc)
   117	
   118	
   119	# ---- commands ----------------------------------------------------------------------------------
   120	def cmd_lint(a) -> int:
   121	    _pkg()
   122	    from zsemail import eml, rules
   123	    ctx = rules.load_context(_root())
   124	    reports, rc = [], 0
   125	    for f in a.files:
   126	        m = eml.parse(f)
   127	        rep = rules.lint(m, ctx)
   128	        if a.expect_fail:
   129	            want = [x.strip() for x in m.h("X-ZS-Expect-Fail").split(",") if x.strip()]
   130	            ok = (not rep["pass"]) and bool(want) and set(want) <= set(rep["failed_rules"])
   131	            rep["expected_fail"] = want
   132	            rep["as_expected"] = ok
   133	        else:
   134	            ok = rep["pass"]
   135	        rc |= 0 if ok else 1
   136	        reports.append(rep)
   137	        if not a.json:
   138	            name = Path(f).name
   139	            if a.expect_fail:
   140	                print(f"{'OK  ' if ok else 'MISS'} {name}: lint {'PASS' if rep['pass'] else 'FAIL'}; planted {rep['expected_fail']}, failed {rep['failed_rules']}")
   141	            else:
   142	                print(f"{'PASS' if ok else 'FAIL'} {name}: {rep['kind']} step {rep['step']}, {rep['words']}/{rep['limit']} words, failed {rep['failed_rules'] or 'none'}")
   143	            for fi in rep["findings"]:
   144	                if fi["level"] == "fail" or not a.expect_fail:
   145	                    print(f"       {fi['rule']} {fi['level']}: {fi['message']}")
   146	    doc = {"checked": len(reports), "all_ok": rc == 0, "mode": "expect-fail" if a.expect_fail else "pass", "reports": reports}
   147	    if a.json:
   148	        print(json.dumps(doc, indent=2))
   149	    if a.out:
   150	        _write_json(Path(a.out), doc)
   151	    return rc
   152	
   153	
   154	def cmd_build(a) -> int:
   155	    _pkg()
   156	    from zsemail import commit, eml
   157	    root = _root()
   158	    out = _out(a)
   159	    src = Path(a.src) if a.src else out / "src"
   160	    footers = eml.load_footers(root)
   161	    store = None
   162	    if a.record:
   163	        from _lib.data import default_store
   164	        store = default_store()
   165	    n = 0
   166	    for f in sorted(src.glob("*.json")):
   167	        s = json.loads(f.read_text(encoding="utf-8"))
   168	        raw = eml.build(s, footers)
   169	        dst = out / f"{f.stem}.eml"
   170	        from _lib.atomic import atomic_write_bytes
   171	        atomic_write_bytes(dst, raw)
   172	        m = eml.parse_bytes(raw, str(dst))
   173	        print(f"built {dst.name}: {m.kind} step {m.step}, {len(eml.words(m.body))} words, sha256 {m.sha256[:12]}")
   174	        n += 1
   175	        if store is not None:
   176	            try:
   177	                addr, _ = commit.resolve(root, m.h("X-ZS-Recipient-Ref"))
   178	                com = commit.commitment(m.h("X-ZS-Recipient-Ref"), addr, m.sha256)
   179	            except commit.DirectoryError:
   180	                com = None
   181	            cold = m.kind == "cold"
   182	            res = store.append("emails", {
   183	                "recipient_ref": m.h("X-ZS-Recipient-Ref"), "segment": m.h("X-ZS-Segment"), "kind": m.kind, "step": m.step,
   184	                "commitment": com, "status": "draft", "blocked_until": m.blocked_until,
   185	                "eml_path": str(dst.relative_to(root)) if str(dst).startswith(str(root)) else dst.name,
   186	                "source_url": m.h("X-ZS-Source-Url") if cold else "internal:engine",
   187	                "rights_note": "Draft for a fictional .invalid recipient; first line from a public page (snapshot in evidence/)." if cold
   188	                else "Draft for a fictional .invalid recipient; the relationship is a rehearsal fixture. Internal.",
   189	                "data": {"draft_id": m.h("X-ZS-Draft-Id"), "sha256": m.sha256, "fixture": True}},
   190	                rehearsal=a.rehearsal, idempotency_key=f"draft:{m.sha256}")
   191	            print(f"  recorded {res.row['id']} ({'new' if res.written else 'already there'})")
   192	    print(f"built {n} drafts into {out}")
   193	    return 0 if n else 1
   194	
   195	
   196	def cmd_bad(a) -> int:
   197	    _pkg()
   198	    from zsemail import badcases, eml
   199	    root = _root()
   200	    out = _out(a)
   201	    src = {k: json.loads((out / "src" / f"{k}.json").read_text(encoding="utf-8")) for k in ("warm", "cold")}
   202	    footers = eml.load_footers(root)
   203	    from _lib.atomic import atomic_write_bytes
   204	    n = 0
   205	    for name, rules_, raw in badcases.cases(src, footers):
   206	        atomic_write_bytes(out / "bad" / f"{name}.eml", raw)
   207	        n += 1
   208	    print(f"wrote {n} planted bad drafts to {out / 'bad'}")
   209	    return 0
   210	
   211	
   212	def cmd_evidence(a) -> int:
   213	    _pkg()
   214	    from zsemail import evidence
   215	    out = _out(a)
   216	    if a.build_index:
   217	        pages = json.loads((out / "evidence" / "pages.json").read_text(encoding="utf-8"))["pages"]
   218	        doc = evidence.build_index(out, pages)
   219	        print(f"indexed {len(doc['pages'])} snapshots")
   220	    res = evidence.check(out, _emls(out))
   221	    for r in res["drafts"]:
   222	        print(f"{'PASS' if r['pass'] else 'FAIL'} {r['draft']}: {r['url']} {r.get('sha256', '')[:12]} {'; '.join(r['problems'])}")
   223	    _write_json(out / "evidence-check.json", res)
   224	    print(f"evidence check: {'PASS' if res['pass'] else 'FAIL'}")
   225	    return 0 if res["pass"] else 1
   226	
   227	
   228	def cmd_preflight(a) -> int:
   229	    _pkg()
   230	    from zsemail import eml, preflight
   231	    headers = None
   232	    if a.eml:
   233	        m = eml.parse(a.eml)
   234	        headers = {k: str(v) for k, v in m.msg.items()}
   235	    doc = preflight.run(a.domain, selectors=a.selector or None, headers=headers, kind=a.kind)
   236	    print(json.dumps(doc, indent=2) if a.json else preflight.render(doc))
   237	    if a.out:
   238	        _write_json(Path(a.out), doc)
   239	    return 1 if doc["overall"] == "fail" else 0
   240	
   241	
   242	def cmd_suppress(a) -> int:
   243	    _pkg()
   244	    from zsemail import suppress
   245	    from _lib.data import default_store
   246	    store, root = default_store(), _root()
   247	    if a.sup_cmd == "add":
   248	        r = suppress.add(store, root, a.ref, a.reason, rehearsal=a.rehearsal)
   249	        print(json.dumps({"written": r["written"], "id": r["row"]["id"], "store": "rehearsal" if a.rehearsal else "live"}))
   250	        return 0
   251	    if a.sup_cmd == "list":
   252	        print(json.dumps(suppress.listing(store), indent=2))
   253	        return 0
   254	    hit = suppress.check(store, root, a.ref)
   255	    print(json.dumps({"ref": a.ref, "suppressed": bool(hit), **(hit or {})}))
   256	    return 1 if hit else 0
   257	
   258	
   259	def cmd_pack(a) -> int:
   260	    _pkg()
   261	    from zsemail import sendflow
   262	    req = sendflow.pack(_root(), Path(a.eml), out_dir=Path(a.out), hours=a.hours)
   263	    print(json.dumps({"request": str(Path(a.out) / "request.json"), "target_ref": req["target_ref"], "recipients": req["recipients"],
   264	                      "window": req["window"]}, indent=2))
   265	    return 0
   266	
   267	
   268	def cmd_send(a) -> int:
   269	    _pkg()
   270	    from zsemail import sendflow
   271	    from _lib.data import default_store
   272	    req = json.loads(Path(a.request).read_text(encoding="utf-8"))
   273	    base = Path(a.base) if a.base else Path(a.request).resolve().parent
   274	    verifier = None
   275	    if a.execute and not a.rehearsal:
   276	        from gate import carriers
   277	        verifier = carriers.verify_slack_evidence
   278	    res = sendflow.run(default_store(), _root(), req, base=base, execute=a.execute, rehearsal=a.rehearsal, verifier=verifier)
   279	    print(json.dumps(res, indent=2, sort_keys=True, default=str))
   280	    return 0 if res.get("allowed") else 1
   281	
   282	
   283	def cmd_proof(a) -> int:
   284	    _pkg()
   285	    from zsemail import proof
   286	    out = _out(a)
   287	    doc = proof.run_all(_root(), out)
   288	    _write_json(out / "send-proof.json", doc)
   289	    for s in doc["scenarios"]:
   290	        print(f"{'PASS' if s['pass'] else 'FAIL'} {s['id']:4} {s['title']}: {s['expect']}; observed {s['observed']['refusal_codes'] or ('executed' if s['observed']['executed'] else 'allowed' if s['observed']['allowed'] else s['observed']['gate_reasons'])}; sink {s['sink_writes_total']}")
   291	    print(f"audit chain: {doc['audit_chain']['detail']}; sink log entries {doc['sink_log_entries']}")
   292	    print(f"send proof: {'PASS' if doc['pass'] else 'FAIL'} -> {out / 'send-proof.json'}")
   293	    return 0 if doc["pass"] else 1
   294	
   295	
   296	def cmd_review(a) -> int:
   297	    _pkg()
   298	    from zsemail import evidence, review
   299	    from aeo import claimcheck
   300	    from _lib import paths
   301	    root = _root()
   302	    out = _out(a)
   303	    repo_root = root.parent
   304	    emls = _emls(out)
   305	    drafts = review.load_claims(out)
   306	    pages = review.as_pages(drafts)
   307	    if a.write_jev_requests:
   308	        answered = claimcheck.load_jev(a.jev_file)
   309	        reqs = {p["slug"]: r for p in pages if (r := claimcheck.jev_request(p, answered))}
   310	        _write_json(out / "claim-check-jev-requests.json", reqs)
   311	        print(f"wrote {out / 'claim-check-jev-requests.json'} ({sum(len(r['questions']) for r in reqs.values())} questions)")
   312	        return 0
   313	    lint_reports = review.lint_all(root, emls)
   314	    ev = evidence.check(out, emls)
   315	    bad_pub, bad_int = review.public_check(out, drafts), review.internal_check(repo_root, drafts)
   316	    cache = out / "claim-check-sol.json"
   317	    sol: dict = json.loads(cache.read_text(encoding="utf-8")) if cache.is_file() and not a.sol else {}
   318	    if a.sol:
   319	        for p in pages:
   320	            print(f"Sol: {p['slug']} ({len(p['claims'])} claims)", flush=True)
   321	            sol[p["slug"]] = review.run_sol(p)
   322	            print(f"  ok={sol[p['slug']]['ok']} {sol[p['slug']].get('error') or ''}")
   323	        _write_json(cache, sol)
   324	    jev = {k: float(v) for k, v in claimcheck.load_jev(a.jev_file).items()}
   325	    cc = claimcheck.merge(pages, sol, jev)
   326	    _write_json(out / "claim-check.json", cc)
   327	    ids = {Path(f).name: f for f in emls}
   328	    doc = {
   329	        "scope": "engine email review: lint, evidence, claim check. A person's approval is separate and is never written here.",
   330	        "checked_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
   331	        "lint": {"all_pass": all(r["pass"] for r in lint_reports),
   332	                 "drafts": [{"file": Path(r["file"]).name, "kind": r["kind"], "step": r["step"], "words": r["words"], "limit": r["limit"],
   333	                             "pass": r["pass"], "failed_rules": r["failed_rules"]} for r in lint_reports]},
   334	        "evidence": {"pass": ev["pass"] and not bad_pub, "cold_sources": ev["drafts"], "public_quote_problems": bad_pub},
   335	        "internal_quotes": {"pass": not bad_int, "problems": bad_int},
   336	        "claim_check": {**cc["totals"], "by_draft": {k: v["unsourced"] for k, v in cc["pages"].items()}, "file": "claim-check.json"},
   337	        "human": review.human_record(emls),
   338	    }
   339	    _write_json(out / "review.json", doc)
   340	    for p in pages:
   341	        d = cc["pages"][p["slug"]]
   342	        print(f"{p['slug']}: {len(p['claims'])} claims, unsourced {d['unsourced'] or 'none'}")
   343	    print(f"lint all pass: {doc['lint']['all_pass']}; evidence pass: {doc['evidence']['pass']}; internal quotes pass: {doc['internal_quotes']['pass']}; "
   344	          f"claim check: {cc['totals']}")
   345	    ok = doc["lint"]["all_pass"] and doc["evidence"]["pass"] and doc["internal_quotes"]["pass"] and cc["totals"]["pass"]
   346	    print(f"review: {'PASS' if ok else 'FAIL'}; human items open: {len(doc['human']['to_do'])} (see review.json)")
   347	    return 0 if ok else 1
   348	
   349	
   350	def cmd_package(a) -> int:
   351	    _pkg()
   352	    from zsemail import package
   353	    res = package.run(_root(), _out(a))
   354	    print(json.dumps(res, indent=2))
   355	    return 0

exec
/bin/zsh -lc 'wc -l 03-pipelines/email/*.py 03-pipelines/aeo/*.py; cat bin/engine; nl -ba bin/engine.py; nl -ba 03-pipelines/email/sendflow.py; nl -ba 03-pipelines/email/commit.py; nl -ba 03-pipelines/email/suppress.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     105 03-pipelines/email/badcases.py
     355 03-pipelines/email/cli.py
      79 03-pipelines/email/commit.py
     155 03-pipelines/email/eml.py
      65 03-pipelines/email/evidence.py
      67 03-pipelines/email/package.py
     136 03-pipelines/email/preflight.py
     201 03-pipelines/email/proof.py
     127 03-pipelines/email/review.py
     398 03-pipelines/email/rules.py
     178 03-pipelines/email/sendflow.py
      52 03-pipelines/email/suppress.py
       0 03-pipelines/aeo/__init__.py
     107 03-pipelines/aeo/build.py
     195 03-pipelines/aeo/claimcheck.py
     262 03-pipelines/aeo/cli.py
      62 03-pipelines/aeo/gaps.py
     256 03-pipelines/aeo/lint.py
      83 03-pipelines/aeo/package.py
     193 03-pipelines/aeo/pagebuild.py
     108 03-pipelines/aeo/previewcheck.py
     234 03-pipelines/aeo/tracker.py
      72 03-pipelines/aeo/zsaeo.py
    3490 total
#!/bin/sh
# ZS marketing engine: the one CLI (SPEC 3.1). Python 3.12 through uv, standard library only.
# Pipelines add subcommands with 03-pipelines/<name>/cli.py; bin/engine.py discovers them.
set -eu
here=$(cd "$(dirname "$0")" && pwd -P)
exec uv run --no-project --python 3.12 --quiet python -X utf8 "$here/engine.py" "$@"
     1	"""engine: the one command line of the marketing engine.
     2	
     3	Subcommands come from two places
     4	  * built-ins from 03-pipelines/_lib/builtin_cli.py (db, data, manifest, models, assets, budget, scan,
     5	    pipelines, test);
     6	  * one subcommand per folder under 03-pipelines/ (not starting with `_` or `.`). A pipeline's
     7	    03-pipelines/<name>/cli.py has a module-level `SUMMARY = "one line"` and `register(parser)`, which
     8	    adds arguments and calls `parser.set_defaults(func=fn)` where `fn(args) -> int`.
     9	
    10	The module is imported only for the subcommand that runs, so `engine --help` stays fast and a broken
    11	pipeline cannot break the others. A pipeline folder without a cli.py still shows up in --help.
    12	"""
    13	from __future__ import annotations
    14	
    15	import argparse
    16	import ast
    17	import importlib.util
    18	import sys
    19	from pathlib import Path
    20	
    21	if sys.version_info < (3, 12):
    22	    sys.exit("engine needs Python 3.12 or newer (run bin/engine, which uses uv)")
    23	
    24	ROOT = Path(__file__).resolve().parents[1]
    25	PIPELINES = ROOT / "03-pipelines"
    26	sys.path.insert(0, str(PIPELINES))
    27	
    28	from _lib import builtin_cli  # noqa: E402
    29	
    30	
    31	def discover() -> dict[str, dict]:
    32	    """name -> {summary, cli (Path or None)} for every pipeline folder."""
    33	    found: dict[str, dict] = {}
    34	    if not PIPELINES.is_dir():
    35	        return found
    36	    for d in sorted(PIPELINES.iterdir()):
    37	        if not d.is_dir() or d.name.startswith(("_", ".")):
    38	            continue
    39	        cli = d / "cli.py"
    40	        summary = "(no cli.py yet)"
    41	        if cli.is_file():
    42	            summary = _read_summary(cli) or "(cli.py has no SUMMARY)"
    43	        found[d.name] = {"summary": summary, "cli": cli if cli.is_file() else None}
    44	    return found
    45	
    46	
    47	def _read_summary(cli: Path) -> str | None:
    48	    try:
    49	        tree = ast.parse(cli.read_text(encoding="utf-8"))
    50	    except (OSError, SyntaxError):
    51	        return None
    52	    for node in tree.body:
    53	        if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "SUMMARY" for t in node.targets):
    54	            try:
    55	                v = ast.literal_eval(node.value)
    56	            except ValueError:
    57	                return None
    58	            return v if isinstance(v, str) else None
    59	    return None
    60	
    61	
    62	def _load(name: str, cli: Path):
    63	    spec = importlib.util.spec_from_file_location(f"pipeline_{name.replace('-', '_')}_cli", cli)
    64	    mod = importlib.util.module_from_spec(spec)
    65	    sys.path.insert(0, str(cli.parent))
    66	    spec.loader.exec_module(mod)
    67	    return mod
    68	
    69	
    70	def _no_cli(args: argparse.Namespace) -> int:
    71	    print(f"engine {args.cmd}: this pipeline folder has no cli.py yet", file=sys.stderr)
    72	    return 2
    73	
    74	
    75	def build_parser(selected: str | None) -> argparse.ArgumentParser:
    76	    ap = argparse.ArgumentParser(
    77	        prog="engine", description="ZS marketing engine: run pipelines, check the data, verify manifests.",
    78	        epilog="Run `engine <command> --help` for a command's options. Files are the interface: each run "
    79	               "writes a folder with manifest.json; data/*.jsonl is the durable record.")
    80	    ap.add_argument("--root", help="engine root (default: this checkout)")
    81	    sub = ap.add_subparsers(dest="cmd", metavar="<command>", title="commands")
    82	    builtin_cli.register_all(sub)
    83	    pipes = discover()
    84	    for name, info in pipes.items():
    85	        if name in builtin_cli.BUILTIN_NAMES:
    86	            continue
    87	        p = sub.add_parser(name, help=f"[pipeline] {info['summary']}", description=info["summary"])
    88	        p.set_defaults(func=_no_cli)
    89	        if selected == name and info["cli"] is not None:
    90	            mod = _load(name, info["cli"])
    91	            if not hasattr(mod, "register"):
    92	                raise SystemExit(f"{info['cli']} has no register(parser)")
    93	            mod.register(p)
    94	    return ap
    95	
    96	
    97	def main(argv: list[str] | None = None) -> int:
    98	    argv = list(sys.argv[1:] if argv is None else argv)
    99	    selected = next((a for a in argv if not a.startswith("-")), None)
   100	    if "--root" in argv:                          # `--root X` consumes its value
   101	        i = argv.index("--root")
   102	        rest = argv[:i] + argv[i + 2:]
   103	        selected = next((a for a in rest if not a.startswith("-")), None)
   104	        import os
   105	        os.environ["ZS_ENGINE_ROOT"] = argv[i + 1]
   106	    ap = build_parser(selected)
   107	    args = ap.parse_args(argv)
   108	    fn = getattr(args, "func", None)
   109	    if fn is None:
   110	        ap.print_help()
   111	        return 0
   112	    rc = fn(args)
   113	    return 0 if rc is None else int(rc)
   114	
   115	
   116	if __name__ == "__main__":
   117	    sys.exit(main())
     1	"""The guarded send: everything the gate does not check, then the gate.
     2	
     3	The gate (03-pipelines/gate) checks one thing about a send: an allowlisted person approved these exact bytes and
     4	this exact envelope, once, within 72 hours. It does not know about suppression, a changed address, the cold
     5	blockers or the cold sequence. This module checks those first and calls the gate only when every one passes.
     6	
     7	  pack    build a gate request for one .eml (payload carries the keyed commitment)
     8	  guard   every refusal this layer can find, without consuming anything
     9	  run     guard, then gate.actions.run (dry run by default; --execute consumes the approval and writes the inert sink)
    10	
    11	A refusal never consumes an approval. Nothing here sends mail: the sink is a folder.
    12	"""
    13	from __future__ import annotations
    14	
    15	import json
    16	import shutil
    17	import tempfile
    18	from datetime import datetime, timedelta, timezone
    19	from pathlib import Path
    20	
    21	from . import commit, eml, preflight as pf, rules, suppress
    22	
    23	SRC = "internal:engine"
    24	RIGHTS = "Mail draft record: reference, keyed commitment and file path only. No address is stored. Internal."
    25	
    26	
    27	def _iso(dt: datetime) -> str:
    28	    return dt.astimezone(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")
    29	
    30	
    31	def load_blockers(root: Path) -> dict:
    32	    return json.loads((root / "06-templates" / "email" / "blockers.json").read_text(encoding="utf-8"))["tickets"]
    33	
    34	
    35	def uncleared(root: Path, tickets: list[str]) -> list[str]:
    36	    b = load_blockers(root)
    37	    return [t for t in tickets if not (b.get(t) or {}).get("cleared")]
    38	
    39	
    40	def pack(root: Path, eml_path: Path, *, out_dir: Path | None = None, now: datetime | None = None, hours: int = 72,
    41	         env: dict | None = None) -> dict:
    42	    """Build the gate request for one draft. The recipient address is resolved only to compute the commitment."""
    43	    m = eml.parse(eml_path)
    44	    ref = m.h("X-ZS-Recipient-Ref")
    45	    addr, _ = commit.resolve(root, ref, env)
    46	    com = commit.commitment(ref, addr, m.sha256, env)
    47	    now = now or datetime.now(timezone.utc)
    48	    kind = m.kind
    49	    payload = {"commitment": f"Send this one {kind} message to {ref}: {m.h('Subject')!r}",
    50	               "recipient_ref": ref, "kind": kind, "segment": m.h("X-ZS-Segment"), "step": m.step,
    51	               "subject": m.h("Subject"), "from": m.from_addr, "eml_sha256": m.sha256, "recipient_commitment": com,
    52	               "blocked_until": m.blocked_until, "lint": "pass"}
    53	    req = {"gate": "send", "target_ref": f"email:{m.h('X-ZS-Draft-Id') or Path(eml_path).stem}", "surface": "email",
    54	           "account": m.from_addr, "audience": f"{kind} one-to-one", "destination": f"mail:{ref}",
    55	           "payload": payload, "files": [{"role": "eml", "path": Path(eml_path).name}], "recipients": [ref],
    56	           "window": {"not_before": _iso(now - timedelta(minutes=5)), "not_after": _iso(now + timedelta(hours=hours))}}
    57	    if out_dir:
    58	        out_dir.mkdir(parents=True, exist_ok=True)
    59	        shutil.copyfile(eml_path, out_dir / Path(eml_path).name)
    60	        (out_dir / "request.json").write_text(json.dumps(req, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    61	    return req
    62	
    63	
    64	def guard(store, root: Path, request: dict, eml_file: Path, *, rehearsal: bool, env: dict | None = None,
    65	          preflight_fn=None, ctx=None) -> dict:
    66	    """Return {"refusals": [{code, why}], "lint": {...}, "message": Msg}. Reads only; writes nothing."""
    67	    refusals: list[dict] = []
    68	
    69	    def no(code: str, why: str) -> None:
    70	        refusals.append({"code": code, "why": why})
    71	
    72	    m = eml.parse(eml_file)
    73	    ctx = ctx or rules.load_context(root)
    74	    lint = rules.lint(m, ctx)
    75	    if not lint["pass"]:
    76	        no("lint", "the draft fails engine email lint: " + ", ".join(lint["failed_rules"]))
    77	    pay = request.get("payload") or {}
    78	    ref = m.h("X-ZS-Recipient-Ref")
    79	    recips = request.get("recipients") or []
    80	    if recips != [ref]:
    81	        no("recipient", f"the request names {recips} but the draft is for {ref!r} (one message, one recipient)")
    82	    if pay.get("recipient_ref") != ref:
    83	        no("recipient", "payload.recipient_ref differs from the draft's X-ZS-Recipient-Ref")
    84	    if pay.get("eml_sha256") != m.sha256:
    85	        no("bytes", "payload.eml_sha256 does not match the draft file")
    86	    if not pay.get("recipient_commitment"):
    87	        no("commitment", "the request carries no recipient_commitment (build it with `engine email pack`)")
    88	
    89	    addr = None
    90	    try:
    91	        addr, source = commit.resolve(root, ref, env)
    92	        to = m.to_addrs
    93	        if to != [addr]:
    94	            no("address_changed", f"the To header {to} no longer matches the address on record for {ref}")
    95	        want = commit.commitment(ref, addr, m.sha256, env)
    96	        if pay.get("recipient_commitment") and not commit.same(want, str(pay.get("recipient_commitment"))):
    97	            no("address_changed", "the keyed commitment no longer matches: the address or the message changed after it was approved")
    98	        if not commit.is_fixture_address(addr) and source == "fixture-directory":
    99	            no("directory", "a real address came from the fixture directory")
   100	    except commit.DirectoryError as exc:
   101	        no("directory", str(exc))
   102	
   103	    sup = suppress.check(store, root, ref, env=env)
   104	    if sup:
   105	        no("suppressed", f"{ref} is on the suppression list ({sup['store']}: {sup['reason']}); permanent")
   106	
   107	    if m.kind == "cold":
   108	        open_t = uncleared(root, m.blocked_until or eml.BLOCKED_COLD)
   109	        if open_t:
   110	            no("blocked_until", "cold mail is blocked until these are cleared by a person: " + ", ".join(open_t))
   111	        if m.step > 1:
   112	            prior = [r for r in store.current("emails", rehearsal=rehearsal)
   113	                     if r.get("status") == "sent" and r.get("recipient_ref") == ref and r.get("kind") == "cold"
   114	                     and r.get("step") == m.step - 1]
   115	            if not prior:
   116	                no("sequence", f"step {m.step} needs step {m.step - 1} sent to {ref} first")
   117	        dom = m.from_addr.split("@")[-1]
   118	        doc = (preflight_fn or (lambda d: pf.run(d, headers={k: str(v) for k, v in m.msg.items()}, kind="cold")))(dom)
   119	        if doc.get("overall") == "fail":
   120	            no("preflight", f"sender domain {dom} fails the SPF/DKIM/DMARC/unsubscribe preflight: "
   121	               + "; ".join(f"{c['check']} {c['status']}" for c in doc["checks"] if c["status"] == "fail"))
   122	
   123	    com = pay.get("recipient_commitment")
   124	    if com:
   125	        dup = [r for r in store.current("emails", rehearsal=rehearsal) if r.get("status") == "sent" and r.get("commitment") == com]
   126	        if dup:
   127	            no("duplicate", "this exact message to this exact recipient was already sent")
   128	    return {"refusals": refusals, "lint": lint, "message": m, "address_resolved": bool(addr)}
   129	
   130	
   131	def _record(store, m: eml.Msg, request: dict, status: str, *, rehearsal: bool, key: str, data: dict, name: str) -> dict:
   132	    cold = m.kind == "cold"
   133	    row = {"recipient_ref": m.h("X-ZS-Recipient-Ref"), "segment": m.h("X-ZS-Segment"), "kind": m.kind, "step": m.step,
   134	           "commitment": (request.get("payload") or {}).get("recipient_commitment"), "status": status,
   135	           "blocked_until": m.blocked_until, "eml_path": name,
   136	           "source_url": m.h("X-ZS-Source-Url") if cold and m.h("X-ZS-Source-Url").startswith("https://") else SRC,
   137	           "rights_note": RIGHTS, "data": data}
   138	    return store.append("emails", row, rehearsal=rehearsal, idempotency_key=key).row
   139	
   140	
   141	def run(store, root: Path, request: dict, *, base: Path, execute: bool = False, rehearsal: bool = False,
   142	        people: dict | None = None, verifier=None, now: datetime | None = None, env: dict | None = None,
   143	        preflight_fn=None) -> dict:
   144	    """Guard, then the gate. Dry run (execute=False) changes nothing and consumes nothing."""
   145	    from gate import actions
   146	    files = request.get("files") or []
   147	    if len(files) != 1 or files[0].get("role") != "eml":
   148	        return {"allowed": False, "executed": False, "refusals": [{"code": "request", "why": "exactly one file with role 'eml'"}]}
   149	    src = Path(files[0]["path"])
   150	    src = src if src.is_absolute() else Path(base) / src
   151	    if not src.is_file():
   152	        return {"allowed": False, "executed": False, "refusals": [{"code": "request", "why": f"file not found: {files[0]['path']}"}]}
   153	    with tempfile.TemporaryDirectory(prefix="email-send-") as tmp:
   154	        snap = Path(tmp) / src.name
   155	        shutil.copyfile(src, snap)   # check and stage read the same bytes
   156	        req = {**request, "files": [{"role": "eml", "path": str(snap)}]}
   157	        g = guard(store, root, req, snap, rehearsal=rehearsal, env=env, preflight_fn=preflight_fn)
   158	        m = g["message"]
   159	        out = {"allowed": False, "executed": False, "dry_run": not execute, "rehearsal": rehearsal,
   160	               "draft": m.h("X-ZS-Draft-Id"), "recipient_ref": m.h("X-ZS-Recipient-Ref"), "kind": m.kind, "step": m.step,
   161	               "lint_pass": g["lint"]["pass"], "refusals": g["refusals"]}
   162	        if g["refusals"]:
   163	            if execute:   # leave a record; the approval is untouched
   164	                code = g["refusals"][0]["code"]   # the suppression row itself is written only by `suppress add`
   165	                out["recorded"] = _record(store, m, req, "blocked", rehearsal=rehearsal, key=f"blocked:{m.sha256}:{code}",
   166	                                          data={"refusals": g["refusals"]}, name=src.name)["id"]
   167	            return out
   168	        res = actions.run(store, req, action="send", base=None, execute=execute, rehearsal=rehearsal, now=now,
   169	                          people=people, verifier=verifier)
   170	        out["gate"] = res["decision"]
   171	        out["allowed"] = bool(res["decision"].get("allowed"))
   172	        if res["receipt"]:
   173	            out["executed"] = True
   174	            out["receipt"] = res["receipt"]
   175	            out["recorded"] = _record(store, m, req, "sent", rehearsal=rehearsal, key=f"sent:{req['payload']['recipient_commitment']}",
   176	                                      data={"receipt_out": res["receipt"]["out"], "approval_id": res["receipt"]["approval_id"],
   177	                                            "inert": True}, name=src.name)["id"]
   178	        return out
     1	"""Recipient directory and the keyed commitment that detects a changed address.
     2	
     3	A draft names a recipient by reference (`ref:...`), never by address. The address lives in a private directory
     4	outside this repo (env ZS_EMAIL_DIRECTORY, a JSON file {"refs": {ref: address}}). The approval binds a commitment:
     5	
     6	    commitment = HMAC-SHA256(key, canonical{recipient_ref, address (lowercase), eml_sha256})
     7	
     8	At send time the wrapper resolves the ref again and recomputes the commitment. If the address in the directory
     9	or in the To header changed after the approval, the commitment differs and the send is refused.
    10	
    11	The key comes from the environment (ZS_EMAIL_COMMIT_KEY, set through `zsvault run --env`). The fixed fixture key
    12	below is accepted only when every address involved ends in `.invalid`, so it can never protect a real address.
    13	"""
    14	from __future__ import annotations
    15	
    16	import hashlib
    17	import hmac
    18	import json
    19	import os
    20	from pathlib import Path
    21	
    22	FIXTURE_KEY = b"zs-email-fixture-key-not-a-secret-rehearsal-only"
    23	ENV_KEY = "ZS_EMAIL_COMMIT_KEY"
    24	ENV_DIR = "ZS_EMAIL_DIRECTORY"
    25	
    26	
    27	class DirectoryError(Exception):
    28	    pass
    29	
    30	
    31	def is_fixture_address(addr: str) -> bool:
    32	    return addr.lower().endswith(".invalid")
    33	
    34	
    35	def load_directory(root: Path, env: dict | None = None) -> tuple[dict, str]:
    36	    """Return ({ref: address}, source). The private file wins; the fixture directory is the fallback."""
    37	    env = os.environ if env is None else env
    38	    p = env.get(ENV_DIR)
    39	    if p:
    40	        f = Path(p)
    41	        if not f.is_file():
    42	            raise DirectoryError(f"{ENV_DIR} points at a missing file")
    43	        return json.loads(f.read_text(encoding="utf-8"))["refs"], "private-directory"
    44	    f = root / "06-templates" / "email" / "fixture-directory.json"
    45	    return json.loads(f.read_text(encoding="utf-8"))["refs"], "fixture-directory"
    46	
    47	
    48	def resolve(root: Path, ref: str, env: dict | None = None) -> tuple[str, str]:
    49	    refs, source = load_directory(root, env)
    50	    if ref not in refs:
    51	        raise DirectoryError(f"{ref} is not in the {source}")
    52	    return refs[ref].strip().lower(), source
    53	
    54	
    55	def key_for(address: str, env: dict | None = None) -> bytes:
    56	    env = os.environ if env is None else env
    57	    k = env.get(ENV_KEY)
    58	    if k:
    59	        return k.encode("utf-8")
    60	    if is_fixture_address(address):
    61	        return FIXTURE_KEY
    62	    raise DirectoryError(f"no {ENV_KEY}: a real address cannot be committed without the key from ZS Vault")
    63	
    64	
    65	def commitment(recipient_ref: str, address: str, eml_sha256: str, env: dict | None = None) -> str:
    66	    address = address.strip().lower()
    67	    msg = json.dumps({"recipient_ref": recipient_ref, "address": address, "eml_sha256": eml_sha256},
    68	                     sort_keys=True, separators=(",", ":")).encode("utf-8")
    69	    return hmac.new(key_for(address, env), msg, hashlib.sha256).hexdigest()
    70	
    71	
    72	def address_tag(address: str, env: dict | None = None) -> str:
    73	    """Keyed hash of the address alone. Suppression rows hold this, so the same address under another ref still matches."""
    74	    address = address.strip().lower()
    75	    return hmac.new(key_for(address, env), b"address:" + address.encode("utf-8"), hashlib.sha256).hexdigest()
    76	
    77	
    78	def same(a: str, b: str) -> bool:
    79	    return hmac.compare_digest(a.encode(), b.encode())
     1	"""Suppression list: addresses that must never receive mail again. Permanent; an entry is never removed.
     2	
     3	A row in the `emails` table with status "suppressed". It holds the recipient reference and a keyed hash of the
     4	address (so the same address under a different reference still matches) and no address. Both the live store and
     5	the rehearsal store are read, so a rehearsal suppression and a live one both stop a send.
     6	"""
     7	from __future__ import annotations
     8	
     9	from _lib.data import Store
    10	
    11	from . import commit
    12	
    13	SRC = "internal:engine"
    14	RIGHTS = "Suppression record: reference and keyed hash only; no address is stored. Internal."
    15	
    16	
    17	def _rows(store: Store, rehearsal: bool) -> list[dict]:
    18	    return [r for r in store.current("emails", rehearsal=rehearsal) if r.get("status") == "suppressed"]
    19	
    20	
    21	def add(store: Store, root, ref: str, reason: str, *, rehearsal: bool = False, env: dict | None = None) -> dict:
    22	    addr, source = commit.resolve(root, ref, env)
    23	    tag = commit.address_tag(addr, env)
    24	    res = store.append("emails", {
    25	        "recipient_ref": ref, "kind": "cold", "status": "suppressed", "commitment": tag,
    26	        "source_url": SRC, "rights_note": RIGHTS,
    27	        "data": {"reason": reason, "directory": source, "permanent": True}},
    28	        rehearsal=rehearsal, idempotency_key=f"suppress:{tag}")
    29	    return {"written": res.written, "row": res.row}
    30	
    31	
    32	def check(store: Store, root, ref: str, *, env: dict | None = None) -> dict | None:
    33	    """Return the matching suppression row (live or rehearsal) or None. Matches by reference or by address."""
    34	    try:
    35	        addr, _ = commit.resolve(root, ref, env)
    36	        tag = commit.address_tag(addr, env)
    37	    except commit.DirectoryError:
    38	        tag = None
    39	    for rehearsal in (False, True):
    40	        for r in _rows(store, rehearsal):
    41	            if r.get("recipient_ref") == ref or (tag and commit.same(r.get("commitment") or "", tag)):
    42	                return {"row_id": r["id"], "store": "rehearsal" if rehearsal else "live", "reason": (r.get("data") or {}).get("reason")}
    43	    return None
    44	
    45	
    46	def listing(store: Store) -> list[dict]:
    47	    out = []
    48	    for rehearsal in (False, True):
    49	        for r in _rows(store, rehearsal):
    50	            out.append({"id": r["id"], "ref": r["recipient_ref"], "store": "rehearsal" if rehearsal else "live",
    51	                        "reason": (r.get("data") or {}).get("reason"), "created_at": r.get("created_at")})
    52	    return out

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'nl -ba 03-pipelines/email/commit.py; nl -ba 03-pipelines/email/suppress.py; nl -ba 03-pipelines/email/eml.py; nl -ba 03-pipelines/email/preflight.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""Recipient directory and the keyed commitment that detects a changed address.
     2	
     3	A draft names a recipient by reference (`ref:...`), never by address. The address lives in a private directory
     4	outside this repo (env ZS_EMAIL_DIRECTORY, a JSON file {"refs": {ref: address}}). The approval binds a commitment:
     5	
     6	    commitment = HMAC-SHA256(key, canonical{recipient_ref, address (lowercase), eml_sha256})
     7	
     8	At send time the wrapper resolves the ref again and recomputes the commitment. If the address in the directory
     9	or in the To header changed after the approval, the commitment differs and the send is refused.
    10	
    11	The key comes from the environment (ZS_EMAIL_COMMIT_KEY, set through `zsvault run --env`). The fixed fixture key
    12	below is accepted only when every address involved ends in `.invalid`, so it can never protect a real address.
    13	"""
    14	from __future__ import annotations
    15	
    16	import hashlib
    17	import hmac
    18	import json
    19	import os
    20	from pathlib import Path
    21	
    22	FIXTURE_KEY = b"zs-email-fixture-key-not-a-secret-rehearsal-only"
    23	ENV_KEY = "ZS_EMAIL_COMMIT_KEY"
    24	ENV_DIR = "ZS_EMAIL_DIRECTORY"
    25	
    26	
    27	class DirectoryError(Exception):
    28	    pass
    29	
    30	
    31	def is_fixture_address(addr: str) -> bool:
    32	    return addr.lower().endswith(".invalid")
    33	
    34	
    35	def load_directory(root: Path, env: dict | None = None) -> tuple[dict, str]:
    36	    """Return ({ref: address}, source). The private file wins; the fixture directory is the fallback."""
    37	    env = os.environ if env is None else env
    38	    p = env.get(ENV_DIR)
    39	    if p:
    40	        f = Path(p)
    41	        if not f.is_file():
    42	            raise DirectoryError(f"{ENV_DIR} points at a missing file")
    43	        return json.loads(f.read_text(encoding="utf-8"))["refs"], "private-directory"
    44	    f = root / "06-templates" / "email" / "fixture-directory.json"
    45	    return json.loads(f.read_text(encoding="utf-8"))["refs"], "fixture-directory"
    46	
    47	
    48	def resolve(root: Path, ref: str, env: dict | None = None) -> tuple[str, str]:
    49	    refs, source = load_directory(root, env)
    50	    if ref not in refs:
    51	        raise DirectoryError(f"{ref} is not in the {source}")
    52	    return refs[ref].strip().lower(), source
    53	
    54	
    55	def key_for(address: str, env: dict | None = None) -> bytes:
    56	    env = os.environ if env is None else env
    57	    k = env.get(ENV_KEY)
    58	    if k:
    59	        return k.encode("utf-8")
    60	    if is_fixture_address(address):
    61	        return FIXTURE_KEY
    62	    raise DirectoryError(f"no {ENV_KEY}: a real address cannot be committed without the key from ZS Vault")
    63	
    64	
    65	def commitment(recipient_ref: str, address: str, eml_sha256: str, env: dict | None = None) -> str:
    66	    address = address.strip().lower()
    67	    msg = json.dumps({"recipient_ref": recipient_ref, "address": address, "eml_sha256": eml_sha256},
    68	                     sort_keys=True, separators=(",", ":")).encode("utf-8")
    69	    return hmac.new(key_for(address, env), msg, hashlib.sha256).hexdigest()
    70	
    71	
    72	def address_tag(address: str, env: dict | None = None) -> str:
    73	    """Keyed hash of the address alone. Suppression rows hold this, so the same address under another ref still matches."""
    74	    address = address.strip().lower()
    75	    return hmac.new(key_for(address, env), b"address:" + address.encode("utf-8"), hashlib.sha256).hexdigest()
    76	
    77	
    78	def same(a: str, b: str) -> bool:
    79	    return hmac.compare_digest(a.encode(), b.encode())
     1	"""Suppression list: addresses that must never receive mail again. Permanent; an entry is never removed.
     2	
     3	A row in the `emails` table with status "suppressed". It holds the recipient reference and a keyed hash of the
     4	address (so the same address under a different reference still matches) and no address. Both the live store and
     5	the rehearsal store are read, so a rehearsal suppression and a live one both stop a send.
     6	"""
     7	from __future__ import annotations
     8	
     9	from _lib.data import Store
    10	
    11	from . import commit
    12	
    13	SRC = "internal:engine"
    14	RIGHTS = "Suppression record: reference and keyed hash only; no address is stored. Internal."
    15	
    16	
    17	def _rows(store: Store, rehearsal: bool) -> list[dict]:
    18	    return [r for r in store.current("emails", rehearsal=rehearsal) if r.get("status") == "suppressed"]
    19	
    20	
    21	def add(store: Store, root, ref: str, reason: str, *, rehearsal: bool = False, env: dict | None = None) -> dict:
    22	    addr, source = commit.resolve(root, ref, env)
    23	    tag = commit.address_tag(addr, env)
    24	    res = store.append("emails", {
    25	        "recipient_ref": ref, "kind": "cold", "status": "suppressed", "commitment": tag,
    26	        "source_url": SRC, "rights_note": RIGHTS,
    27	        "data": {"reason": reason, "directory": source, "permanent": True}},
    28	        rehearsal=rehearsal, idempotency_key=f"suppress:{tag}")
    29	    return {"written": res.written, "row": res.row}
    30	
    31	
    32	def check(store: Store, root, ref: str, *, env: dict | None = None) -> dict | None:
    33	    """Return the matching suppression row (live or rehearsal) or None. Matches by reference or by address."""
    34	    try:
    35	        addr, _ = commit.resolve(root, ref, env)
    36	        tag = commit.address_tag(addr, env)
    37	    except commit.DirectoryError:
    38	        tag = None
    39	    for rehearsal in (False, True):
    40	        for r in _rows(store, rehearsal):
    41	            if r.get("recipient_ref") == ref or (tag and commit.same(r.get("commitment") or "", tag)):
    42	                return {"row_id": r["id"], "store": "rehearsal" if rehearsal else "live", "reason": (r.get("data") or {}).get("reason")}
    43	    return None
    44	
    45	
    46	def listing(store: Store) -> list[dict]:
    47	    out = []
    48	    for rehearsal in (False, True):
    49	        for r in _rows(store, rehearsal):
    50	            out.append({"id": r["id"], "ref": r["recipient_ref"], "store": "rehearsal" if rehearsal else "live",
    51	                        "reason": (r.get("data") or {}).get("reason"), "created_at": r.get("created_at")})
    52	    return out
     1	"""Read and build .eml drafts. Standard library only.
     2	
     3	A draft is plain text, ASCII where possible, with the engine's own `X-ZS-*` headers that carry what the lint and the
     4	send wrapper need (kind, step, recipient reference, public source, blocked_until). Those headers are stripped by the
     5	mail tool at real send time; they never carry an address.
     6	"""
     7	from __future__ import annotations
     8	
     9	import email
    10	import email.policy
    11	import email.utils
    12	import hashlib
    13	import json
    14	import re
    15	from dataclasses import dataclass, field
    16	from pathlib import Path
    17	
    18	BLOCKED_COLD = ["ZAB-51", "ZAB-40", "ZAB-41"]
    19	URL_RE = re.compile(r"(?:https?://|www\.)[^\s<>\"')]+", re.I)
    20	
    21	
    22	@dataclass
    23	class Msg:
    24	    raw: bytes
    25	    sha256: str
    26	    msg: email.message.EmailMessage
    27	    body: str
    28	    path: str | None = None
    29	    notes: list[str] = field(default_factory=list)
    30	
    31	    def h(self, name: str, default: str = "") -> str:
    32	        v = self.msg.get(name)
    33	        return str(v).strip() if v is not None else default
    34	
    35	    @property
    36	    def kind(self) -> str:
    37	        return self.h("X-ZS-Kind").lower()
    38	
    39	    @property
    40	    def step(self) -> int:
    41	        try:
    42	            return int(self.h("X-ZS-Step", "1"))
    43	        except ValueError:
    44	            return 0
    45	
    46	    @property
    47	    def from_name(self) -> str:
    48	        return email.utils.parseaddr(self.h("From"))[0]
    49	
    50	    @property
    51	    def from_addr(self) -> str:
    52	        return email.utils.parseaddr(self.h("From"))[1].lower()
    53	
    54	    @property
    55	    def to_addrs(self) -> list[str]:
    56	        return [a.lower() for _, a in email.utils.getaddresses(self.msg.get_all("To", []))]
    57	
    58	    @property
    59	    def lines(self) -> list[str]:
    60	        return self.body.replace("\r\n", "\n").split("\n")
    61	
    62	    @property
    63	    def blocked_until(self) -> list[str]:
    64	        v = self.h("X-ZS-Blocked-Until")
    65	        return [x.strip() for x in v.split(",") if x.strip()]
    66	
    67	
    68	def parse_bytes(raw: bytes, path: str | None = None) -> Msg:
    69	    m = email.message_from_bytes(raw, policy=email.policy.default)
    70	    body = ""
    71	    notes: list[str] = []
    72	    if m.is_multipart():
    73	        notes.append("multipart message")
    74	        part = m.get_body(preferencelist=("plain",))
    75	        body = part.get_content() if part is not None else ""
    76	    else:
    77	        try:
    78	            body = m.get_content() if m.get_content_maintype() == "text" else ""
    79	        except Exception as exc:  # undecodable payload
    80	            notes.append(f"body not decodable: {exc}")
    81	    return Msg(raw=raw, sha256=hashlib.sha256(raw).hexdigest(), msg=m, body=body, path=path, notes=notes)
    82	
    83	
    84	def parse(path: str | Path) -> Msg:
    85	    p = Path(path)
    86	    return parse_bytes(p.read_bytes(), str(p))
    87	
    88	
    89	def words(text: str) -> list[str]:
    90	    """Whitespace tokens that hold at least one letter or digit (a URL counts as one word)."""
    91	    return [t for t in text.split() if re.search(r"[A-Za-z0-9]", t)]
    92	
    93	
    94	def urls(text: str) -> list[str]:
    95	    return [u.rstrip(".,;:") for u in URL_RE.findall(text)]
    96	
    97	
    98	def host_of(url: str) -> str:
    99	    m = re.match(r"(?:https?://)?([^/:?#]+)", url.strip(), re.I)
   100	    return (m.group(1) if m else "").lower()
   101	
   102	
   103	# ---- build -------------------------------------------------------------------------------------
   104	def render_body(src: dict, footers: dict) -> str:
   105	    """Paragraphs from the source, then the sign-off name, then the footer lines for the kind."""
   106	    kind = src["kind"]
   107	    parts = [p.strip() for p in src["body"]]
   108	    sign = [src["from_name"]]
   109	    foot = footers[kind]
   110	    if kind == "cold":
   111	        sign.append(foot["postal_address"]["value"])
   112	    text = "\n\n".join(parts) + "\n\n" + "\n".join(sign) + "\n\n" + foot["opt_out"] + "\n"
   113	    return text
   114	
   115	
   116	def build(src: dict, footers: dict) -> bytes:
   117	    """Deterministic .eml bytes for one draft source (same source, same bytes)."""
   118	    kind = src["kind"]
   119	    body = render_body(src, footers)
   120	    m = email.message.EmailMessage(policy=email.policy.SMTP.clone(linesep="\n"))
   121	    m["From"] = email.utils.formataddr((src["from_name"], src["from_addr"]))
   122	    m["To"] = src["to"]
   123	    m["Reply-To"] = src["from_addr"]
   124	    m["Subject"] = src["subject"]
   125	    m["Date"] = email.utils.format_datetime(__import__("datetime").datetime.fromisoformat(src["date"]))
   126	    ident = hashlib.sha256((src["id"] + body).encode("utf-8")).hexdigest()[:20]
   127	    m["Message-ID"] = f"<{ident}@zs-draft.invalid>"
   128	    m["MIME-Version"] = "1.0"
   129	    m["X-ZS-Draft-Id"] = src["id"]
   130	    m["X-ZS-Kind"] = kind
   131	    m["X-ZS-Segment"] = src["segment"]
   132	    m["X-ZS-Step"] = str(src.get("step", 1))
   133	    m["X-ZS-Recipient-Ref"] = src["recipient_ref"]
   134	    if src.get("fixture", True):
   135	        m["X-ZS-Fixture"] = "true"
   136	    if kind == "cold":
   137	        m["X-ZS-Blocked-Until"] = ", ".join(src.get("blocked_until", BLOCKED_COLD))
   138	        s = src["source"]
   139	        m["X-ZS-Source-Url"] = s["url"]
   140	        m["X-ZS-Source-Quote"] = s["quote"]
   141	        unsub = footers["cold"]["unsubscribe"]
   142	        m["List-Unsubscribe"] = f"<{unsub['mailto']}>, <{unsub['https'].replace('{ref}', src['recipient_ref'].split(':')[-1])}>"
   143	        m["List-Unsubscribe-Post"] = "List-Unsubscribe=One-Click"
   144	    else:
   145	        rel = src["relationship"]
   146	        m["X-ZS-Relationship-Ref"] = rel["ref"]
   147	        m["X-ZS-Relationship-Text"] = rel["text"]
   148	    if src.get("expect_fail"):
   149	        m["X-ZS-Expect-Fail"] = ", ".join(src["expect_fail"])
   150	    m.set_content(body, subtype="plain", charset="utf-8", cte="7bit" if body.isascii() else "8bit")
   151	    return m.as_bytes()
   152	
   153	
   154	def load_footers(root: Path) -> dict:
   155	    return json.loads((root / "06-templates" / "email" / "footers.json").read_text(encoding="utf-8"))
     1	"""Sender preflight: SPF, DKIM, DMARC and the unsubscribe headers. Read-only DNS lookups through `dig`.
     2	
     3	`dns` is injectable (name, rtype) -> list of strings, so tests run without a network. Output is one document:
     4	{domain, checked_at, checks[], overall}. overall is fail if any check fails, warn if any warns, else pass.
     5	"""
     6	from __future__ import annotations
     7	
     8	import re
     9	import subprocess
    10	from datetime import datetime, timezone
    11	
    12	DEFAULT_SELECTORS = ["google", "selector1", "selector2", "default", "k1", "k2", "mail", "s1", "s2", "resend", "mandrill", "smtp", "dkim"]
    13	
    14	
    15	class DnsError(Exception):
    16	    pass
    17	
    18	
    19	def dig(name: str, rtype: str = "TXT", timeout: int = 4) -> list[str]:
    20	    """TXT strings joined per record, or the MX/other answers. NXDOMAIN and no answer give []; a lookup failure raises."""
    21	    try:
    22	        p = subprocess.run(["dig", "+short", f"+time={timeout}", "+tries=1", rtype, name], capture_output=True, text=True,
    23	                           timeout=timeout * 2 + 2, check=False)
    24	    except (OSError, subprocess.TimeoutExpired) as exc:
    25	        raise DnsError(str(exc)) from exc
    26	    if p.returncode not in (0, 9):  # 9 = no reply from server
    27	        raise DnsError(p.stderr.strip() or f"dig exit {p.returncode}")
    28	    out = []
    29	    for ln in p.stdout.splitlines():
    30	        ln = ln.strip()
    31	        if not ln or ln.startswith(";"):
    32	            continue
    33	        out.append("".join(re.findall(r'"([^"]*)"', ln)) if '"' in ln else ln)
    34	    return out
    35	
    36	
    37	def _chk(name: str, status: str, detail: str, **extra) -> dict:
    38	    return {"check": name, "status": status, "detail": detail, **extra}
    39	
    40	
    41	def spf(domain: str, dns) -> dict:
    42	    recs = [r for r in dns(domain, "TXT") if r.lower().startswith("v=spf1")]
    43	    if not recs:
    44	        return _chk("SPF", "fail", f"no SPF record at {domain}")
    45	    if len(recs) > 1:
    46	        return _chk("SPF", "fail", f"{len(recs)} SPF records (exactly one is allowed)", record=recs)
    47	    rec = recs[0]
    48	    lookups = len(re.findall(r"\b(?:include:|a\b|mx\b|ptr\b|exists:|redirect=)", rec))
    49	    tail = re.search(r"([~\-+?]?)all\b", rec)
    50	    q = tail.group(1) if tail else None
    51	    if q == "-":
    52	        st, d = "pass", "hard fail (-all)"
    53	    elif q == "~":
    54	        st, d = "warn", "soft fail (~all): receivers may accept forged mail; move to -all once every sender is listed"
    55	    elif q == "?" or q is None:
    56	        st, d = "fail", "no restrictive 'all' (neutral or missing)"
    57	    else:
    58	        st, d = "fail", "+all lets anyone send as this domain"
    59	    if lookups > 10:
    60	        st, d = "fail", f"{lookups} DNS lookups (limit 10)"
    61	    return _chk("SPF", st, d, record=rec, direct_lookups=lookups)
    62	
    63	
    64	def dkim(domain: str, dns, selectors: list[str] | None = None) -> dict:
    65	    found, bad = [], []
    66	    for sel in selectors or DEFAULT_SELECTORS:
    67	        for r in dns(f"{sel}._domainkey.{domain}", "TXT"):
    68	            if re.search(r"\bp=[A-Za-z0-9+/=]{20,}", r) and (not re.search(r"v=", r) or re.search(r"v=DKIM1", r)):
    69	                found.append(sel)
    70	                break
    71	            bad.append(sel)
    72	    if found:
    73	        return _chk("DKIM", "pass", f"valid public key at selector(s): {', '.join(found)}", selectors=found)
    74	    if bad:
    75	        return _chk("DKIM", "fail", f"record present but no usable key at: {', '.join(bad)}")
    76	    return _chk("DKIM", "fail", f"no DKIM key at the {len(selectors or DEFAULT_SELECTORS)} common selectors checked (the real selector is set with the sending tool)")
    77	
    78	
    79	def dmarc(domain: str, dns) -> dict:
    80	    host = domain
    81	    for cand in (f"_dmarc.{domain}", f"_dmarc.{'.'.join(domain.split('.')[-2:])}"):
    82	        recs = [r for r in dns(cand, "TXT") if r.upper().startswith("V=DMARC1")]
    83	        if recs:
    84	            host = cand
    85	            break
    86	    else:
    87	        return _chk("DMARC", "fail", f"no DMARC record at _dmarc.{domain}")
    88	    rec = recs[0]
    89	    m = re.search(r"\bp=(\w+)", rec, re.I)
    90	    pol = (m.group(1).lower() if m else "")
    91	    if pol in ("reject", "quarantine"):
    92	        return _chk("DMARC", "pass", f"policy {pol}", record=rec, at=host)
    93	    if pol == "none":
    94	        return _chk("DMARC", "warn", "policy none: monitoring only; move to quarantine once reports are clean", record=rec, at=host)
    95	    return _chk("DMARC", "fail", "no valid policy tag", record=rec, at=host)
    96	
    97	
    98	def unsubscribe(headers: dict, kind: str) -> dict:
    99	    lu = headers.get("List-Unsubscribe", "")
   100	    post = headers.get("List-Unsubscribe-Post", "")
   101	    https = re.search(r"<https://[^>\s]+>", lu)
   102	    mailto = re.search(r"<mailto:[^>\s]+>", lu)
   103	    ok_post = post.strip().lower() == "list-unsubscribe=one-click"
   104	    if kind == "cold":
   105	        miss = [n for n, v in (("https link", https), ("mailto link", mailto), ("One-Click post header", ok_post)) if not v]
   106	        if miss:
   107	            return _chk("Unsubscribe headers", "fail", "cold mail needs List-Unsubscribe (https and mailto) and List-Unsubscribe-Post: missing " + ", ".join(miss))
   108	        return _chk("Unsubscribe headers", "pass", "List-Unsubscribe (https, mailto) and One-Click post present", header=lu)
   109	    if lu and (not https or not ok_post):
   110	        return _chk("Unsubscribe headers", "warn", "warm mail: header present but not one-click")
   111	    return _chk("Unsubscribe headers", "pass", "warm one-to-one mail: the opt-out line in the body is the mechanism" + ("; header present" if lu else ""))
   112	
   113	
   114	def run(domain: str, *, dns=dig, selectors: list[str] | None = None, headers: dict | None = None, kind: str = "cold",
   115	        now: datetime | None = None) -> dict:
   116	    checks = []
   117	    try:
   118	        checks.append(spf(domain, dns))
   119	        checks.append(dkim(domain, dns, selectors))
   120	        checks.append(dmarc(domain, dns))
   121	    except DnsError as exc:
   122	        checks.append(_chk("DNS", "fail", f"lookup failed: {exc}"))
   123	    if headers is not None:
   124	        checks.append(unsubscribe(headers, kind))
   125	    levels = {c["status"] for c in checks}
   126	    overall = "fail" if "fail" in levels else "warn" if "warn" in levels else "pass"
   127	    return {"domain": domain, "kind": kind, "checked_at": (now or datetime.now(timezone.utc)).isoformat(timespec="seconds").replace("+00:00", "Z"),
   128	            "checks": checks, "overall": overall}
   129	
   130	
   131	def render(doc: dict) -> str:
   132	    lines = [f"preflight {doc['domain']} ({doc['kind']})  checked {doc['checked_at']}"]
   133	    for c in doc["checks"]:
   134	        lines.append(f"  {c['status'].upper():5} {c['check']}: {c['detail']}")
   135	    lines.append(f"  overall: {doc['overall'].upper()}")
   136	    return "\n".join(lines)

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'nl -ba 03-pipelines/email/rules.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""engine email lint: the rules. One function per rule, each returns a list of findings.
     2	
     3	Rule ids are stable (E01 ...). A finding is a failure unless its level is "warn". The rules are the P8 spec in
     4	SPEC.md: plain text, one ask, one link at most, a named sender, an opt-out line, a postal address on cold,
     5	a first line built from a public source URL, 150 words (warm) or 120 (cold), no promise, no price, and the
     6	brand rules in 05-brand/claims.md and voice.md.
     7	"""
     8	from __future__ import annotations
     9	
    10	import json
    11	import re
    12	from dataclasses import dataclass, field
    13	from pathlib import Path
    14	
    15	from . import eml
    16	
    17	LIMITS = {"warm": 150, "cold": 120}
    18	RULES = {
    19	    "E01": "plain text only (one text/plain part, no HTML, no attachment, no pixel)",
    20	    "E02": "a named sender (full name in From, same name signs the message)",
    21	    "E03": "exactly one ask",
    22	    "E04": "one link at most",
    23	    "E05": "an opt-out line",
    24	    "E06": "a postal address on cold mail",
    25	    "E07": "word limit (warm 150, cold 120, whole body)",
    26	    "E08": "no promise",
    27	    "E09": "no price",
    28	    "E10": "cold: first line built from a public source URL",
    29	    "E11": "cold: blocked_until names ZAB-51, ZAB-40 and ZAB-41",
    30	    "E12": "no fake familiarity",
    31	    "E13": "brand and voice rules (claims.md, voice.md)",
    32	    "E14": "recipient is a fictional .invalid address (the repo holds references only)",
    33	    "E15": "subject line rules",
    34	    "E16": "warm: the connection is stated and comes from a relationship reference",
    35	    "E17": "kind, step and segment headers are present and consistent",
    36	}
    37	
    38	PROMISE = [
    39	    r"\bguarantee[sd]?\b", r"\bpromis(?:e|es|ed|ing)\b", r"\bensure[sd]?\b", r"\b100\s?%", r"\brisk[- ]free\b",
    40	    r"\bno risk\b", r"\bdefinitely\b", r"\bcertain(?:ly)?\b", r"\bwithout fail\b",
    41	    r"\b(?:we|i)(?:'ll| will) (?:get|make|bring|boost|grow|rank|double|increase|deliver|fix|help you (?:get|win|rank|grow))\b",
    42	    r"\byou(?:'ll| will) (?:get|see|rank|earn|find|receive|win|grow|gain)\b",
    43	    r"\bwill (?:rank|appear|show up|be (?:named|recommended|cited|found|listed))\b",
    44	    r"\b(?:in|within)\s+(?:just\s+)?\d+\s*(?:minutes?|hours?|days?|weeks?|months?)\b",
    45	]
    46	PRICE_WORDS = r"\b(?:prices?|pricing|priced|discounts?|costs?|costing|fees?|rates?|quotes?|afford(?:able)?|cheap|monthly)\b"
    47	FAMILIARITY_COLD = [
    48	    r"\blove (?:your|what you)", r"\b(?:big|huge) fan\b", r"\blong[- ]time\b", r"\bwe (?:spoke|talked|met|chatted|connected)\b",
    49	    r"\bhope (?:this|you)", r"\bi (?:came across|stumbled|noticed you)\b", r"\bjust (?:reaching out|checking in|touching base|following up)\b",
    50	    r"\bcircling back\b", r"\bas (?:promised|discussed|agreed)\b", r"\bper our\b", r"\bour (?:chat|call|conversation)\b",
    51	    r"\byour (?:amazing|beautiful|stunning|incredible|gorgeous|inspiring)\b", r"\bfellow\b",
    52	]
    53	ASK_CTA = re.compile(r"\b(?:book|schedule|reserve|sign up|register|buy|purchase|download|click|reply (?:with|to)|send me|forward (?:this|it)|let me know|"
    54	                     r"get in touch|hop on|jump on)\b", re.I)
    55	OPT_OUT = re.compile(r"\b(?:would rather not|rather not|not interested|stop (?:writing|emailing|sending)|unsubscribe|opt[- ]out|"
    56	                     r"no more (?:notes|emails|mail)|do not want|don't want|i will stop|i'll stop)\b", re.I)
    57	ADDRESS_RE = re.compile(r"\b\d{1,6}\s+[A-Za-z0-9.' -]+?,\s*[A-Za-z .'-]+,\s*[A-Z]{2}\s+\d{5}(?:-\d{4})?\b")
    58	GREETING_RE = re.compile(r"^\s*(?:hi|hello|dear|hey)\b[^\n]{0,40},?\s*$", re.I)
    59	TAG_RE = re.compile(r"</?\s*(?:html|body|div|span|p|br|a|img|table|tr|td|b|i|u|strong|em|font|style|script|center|h[1-6])\b[^>]*>", re.I)
    60	EMOJI_RE = re.compile("[\U0001F300-\U0001FAFF☀-➿⭐⬆️]")
    61	
    62	
    63	@dataclass
    64	class Finding:
    65	    rule: str
    66	    level: str   # fail | warn
    67	    message: str
    68	
    69	    def as_dict(self) -> dict:
    70	        return {"rule": self.rule, "level": self.level, "message": self.message}
    71	
    72	
    73	@dataclass
    74	class Context:
    75	    root: Path
    76	    brand: dict = field(default_factory=dict)
    77	    claims: dict = field(default_factory=dict)
    78	    voice_words: list[str] = field(default_factory=list)
    79	    footers: dict = field(default_factory=dict)
    80	
    81	
    82	def load_context(root: Path) -> Context:
    83	    brand = json.loads((root / "05-brand" / "brand.json").read_text(encoding="utf-8"))
    84	    text = (root / "05-brand" / "claims.md").read_text(encoding="utf-8")
    85	    m = re.search(r"```json\s*(\{.*?\})\s*```", text, re.S)
    86	    claims = json.loads(m.group(1)) if m else {}
    87	    voice = (root / "05-brand" / "voice.md").read_text(encoding="utf-8")
    88	    vw: list[str] = []
    89	    m2 = re.search(r"## Words we do not use\s+(.*?)\n\n", voice, re.S)
    90	    if m2:
    91	        for tok in re.split(r",\s*", m2.group(1).replace("\n", " ")):
    92	            q = re.search(r'["“]([^"”]+)["”]', tok)  # a quoted phrase, with or without a trailing note
    93	            tok = q.group(1) if q else tok.strip().rstrip(".").strip()
    94	            tok = tok.strip()
    95	            if tok and len(tok) < 40:
    96	                vw.append(tok)
    97	    footers = eml.load_footers(root)
    98	    return Context(root=root, brand=brand, claims=claims, voice_words=vw, footers=footers)
    99	
   100	
   101	def _wb(phrase: str) -> re.Pattern:
   102	    return re.compile(r"(?<![A-Za-z0-9])" + re.escape(phrase) + r"(?![A-Za-z0-9])", re.I)
   103	
   104	
   105	def split_body(m: eml.Msg) -> dict:
   106	    """greeting, message paragraphs, sign-off block and footer lines."""
   107	    lines = m.lines
   108	    name = m.from_name
   109	    sign_idx = next((i for i, ln in enumerate(lines) if name and ln.strip() == name), None)
   110	    head = lines if sign_idx is None else lines[:sign_idx]
   111	    tail = [] if sign_idx is None else lines[sign_idx:]
   112	    paras = [p.strip() for p in re.split(r"\n\s*\n", "\n".join(head).strip()) if p.strip()]
   113	    greeting = None
   114	    if paras and GREETING_RE.match(paras[0]):
   115	        greeting = paras.pop(0)
   116	    opt_line = next((ln.strip() for ln in tail if OPT_OUT.search(ln)), None)
   117	    if opt_line is None:   # an opt-out line may also sit before the sign-off
   118	        for i, p in enumerate(paras):
   119	            if OPT_OUT.search(p) and len(p.split()) < 30:
   120	                opt_line = p
   121	                break
   122	    return {"greeting": greeting, "paras": paras, "tail": tail, "sign_idx": sign_idx, "opt_line": opt_line}
   123	
   124	
   125	def sentences(text: str) -> list[str]:
   126	    flat = re.sub(r"\s+", " ", text.strip())
   127	    return [s.strip() for s in re.split(r"(?<=[.?!])\s+(?=[A-Z\"'(])", flat) if s.strip()]
   128	
   129	
   130	# ---- rules ---------------------------------------------------------------------------------------
   131	def r_plain(m: eml.Msg, ctx: Context) -> list[Finding]:
   132	    out = []
   133	    ct = m.msg.get_content_type()
   134	    if m.msg.is_multipart():
   135	        out.append(Finding("E01", "fail", "message is multipart (plain text only: one text/plain part)"))
   136	    if ct != "text/plain":
   137	        out.append(Finding("E01", "fail", f"content type is {ct}, not text/plain"))
   138	    if TAG_RE.search(m.body):
   139	        out.append(Finding("E01", "fail", "the body holds HTML tags"))
   140	    if "[image:" in m.body.lower() or re.search(r"!\[[^\]]*\]\(", m.body):
   141	        out.append(Finding("E01", "fail", "the body holds an image"))
   142	    if m.msg.get("Content-Disposition") and "attachment" in str(m.msg.get("Content-Disposition")).lower():
   143	        out.append(Finding("E01", "fail", "the message is an attachment"))
   144	    if re.search(r"\[[^\]]+\]\(https?://", m.body):
   145	        out.append(Finding("E01", "fail", "the body holds a Markdown link"))
   146	    return out
   147	
   148	
   149	def r_sender(m: eml.Msg, ctx: Context) -> list[Finding]:
   150	    out = []
   151	    name, addr = m.from_name, m.from_addr
   152	    if not addr or "@" not in addr:
   153	        out.append(Finding("E02", "fail", "From has no address"))
   154	    parts = [p for p in re.split(r"\s+", name.strip()) if p]
   155	    if len(parts) < 2 or not all(re.match(r"^[A-Za-z][A-Za-z.'-]*$", p) for p in parts):
   156	        out.append(Finding("E02", "fail", f"From name {name!r} is not a full person's name"))
   157	    elif name not in [ln.strip() for ln in m.lines]:
   158	        out.append(Finding("E02", "fail", "the message is not signed with the sender's full name"))
   159	    if not m.h("Reply-To"):
   160	        out.append(Finding("E02", "warn", "no Reply-To header (replies go to From)"))
   161	    return out
   162	
   163	
   164	def r_ask(m: eml.Msg, ctx: Context) -> list[Finding]:
   165	    parts = split_body(m)
   166	    asks = []
   167	    for p in parts["paras"]:
   168	        if parts["opt_line"] and p == parts["opt_line"]:
   169	            continue
   170	        for s in sentences(p):
   171	            if s.endswith("?") or ASK_CTA.search(s):
   172	                asks.append(s)
   173	    if len(asks) == 1:
   174	        return []
   175	    if not asks:
   176	        return [Finding("E03", "fail", "no ask found (one reply-sized question or request is required)")]
   177	    return [Finding("E03", "fail", f"{len(asks)} asks found (one is allowed): " + " | ".join(a[:70] for a in asks))]
   178	
   179	
   180	def r_links(m: eml.Msg, ctx: Context) -> list[Finding]:
   181	    found = eml.urls(m.body)
   182	    bare = re.findall(r"(?<![@\w.])[a-z0-9-]+(?:\.[a-z0-9-]+)*\.(?:com|net|org|io|co|app|dev|ai|me|shop|studio|design)\b(?!/)", m.body, re.I)
   183	    n = len(found) + len([b for b in bare if not any(b.lower() in u.lower() for u in found)])
   184	    if n > 1:
   185	        return [Finding("E04", "fail", f"{n} links found (one at most): " + ", ".join(found + bare)[:120])]
   186	    return []
   187	
   188	
   189	def r_optout(m: eml.Msg, ctx: Context) -> list[Finding]:
   190	    parts = split_body(m)
   191	    if not parts["opt_line"]:
   192	        return [Finding("E05", "fail", "no opt-out line (tell the reader how to stop the mail)")]
   193	    return []
   194	
   195	
   196	def r_postal(m: eml.Msg, ctx: Context) -> list[Finding]:
   197	    if m.kind != "cold":
   198	        return []
   199	    mt = ADDRESS_RE.search(m.body)
   200	    if not mt:
   201	        return [Finding("E06", "fail", "no postal address in a cold message")]
   202	    ad = ctx.footers["cold"]["postal_address"]
   203	    fixture = m.h("X-ZS-Fixture").lower() == "true"
   204	    if mt.group(0) != ad["value"]:
   205	        return [Finding("E06", "fail", "the postal address is not the one in 06-templates/email/footers.json")]
   206	    if not ad.get("approved") and not fixture:
   207	        return [Finding("E06", "fail", "the postal address is not approved by a person (footers.json approved=false)")]
   208	    if not ad.get("approved"):
   209	        return [Finding("E06", "warn", "fixture postal address: a person supplies the real one (footers.json) before any real send")]
   210	    return []
   211	
   212	
   213	def r_words(m: eml.Msg, ctx: Context) -> list[Finding]:
   214	    lim = LIMITS.get(m.kind)
   215	    n = len(eml.words(m.body))
   216	    if lim and n > lim:
   217	        return [Finding("E07", "fail", f"{n} words; the limit for {m.kind} mail is {lim}")]
   218	    return []
   219	
   220	
   221	def r_promise(m: eml.Msg, ctx: Context) -> list[Finding]:
   222	    out = []
   223	    text = m.body
   224	    for pat in PROMISE:
   225	        mt = re.search(pat, text, re.I)
   226	        if mt:
   227	            out.append(Finding("E08", "fail", f"promise or time-to-result wording: {mt.group(0)!r}"))
   228	    return out
   229	
   230	
   231	def r_price(m: eml.Msg, ctx: Context) -> list[Finding]:
   232	    out = []
   233	    for pat in ctx.claims.get("price_patterns", []):
   234	        mt = re.search(pat, m.body, re.I)
   235	        if mt:
   236	            out.append(Finding("E09", "fail", f"a price: {mt.group(0)!r}"))
   237	    mt = re.search(PRICE_WORDS, m.body, re.I)
   238	    if mt:
   239	        out.append(Finding("E09", "fail", f"price wording: {mt.group(0)!r} (price_approved is {ctx.brand.get('price_approved')})"))
   240	    if re.search(r"[$€£¥]", m.body):
   241	        out.append(Finding("E09", "fail", "a currency symbol"))
   242	    return out
   243	
   244	
   245	def r_source(m: eml.Msg, ctx: Context) -> list[Finding]:
   246	    if m.kind != "cold":
   247	        return []
   248	    out = []
   249	    url, quote = m.h("X-ZS-Source-Url"), m.h("X-ZS-Source-Quote")
   250	    host = eml.host_of(url)
   251	    if not url.lower().startswith("https://") or not host or host.endswith((".invalid", ".example", ".test", ".localhost")) \
   252	            or re.match(r"^(?:localhost|127\.|10\.|192\.168\.)", host) or "." not in host:
   253	        out.append(Finding("E10", "fail", f"source URL {url!r} is not a public https page"))
   254	    if not quote or len(quote.split()) < 3:
   255	        out.append(Finding("E10", "fail", "no source quote (the fact the first line rests on) in X-ZS-Source-Quote"))
   256	    paras = split_body(m)["paras"]
   257	    first = paras[0] if paras else ""
   258	    if url and url.rstrip("/") not in first.replace(url + "/", url).rstrip("/") and url not in first:
   259	        out.append(Finding("E10", "fail", "the first line does not carry the source URL"))
   260	    qw = {w.lower() for w in re.findall(r"[A-Za-z]{4,}", quote)}
   261	    fw = {w.lower() for w in re.findall(r"[A-Za-z]{4,}", first)}
   262	    if quote and len(qw & fw) < 3:
   263	        out.append(Finding("E10", "fail", "the first line does not use the words of the source quote"))
   264	    if host and host not in eml.host_of(url or ""):
   265	        pass
   266	    return out
   267	
   268	
   269	def r_blocked(m: eml.Msg, ctx: Context) -> list[Finding]:
   270	    if m.kind == "cold":
   271	        if sorted(m.blocked_until) != sorted(eml.BLOCKED_COLD):
   272	            return [Finding("E11", "fail", f"blocked_until is {m.blocked_until}, expected {eml.BLOCKED_COLD}")]
   273	    elif m.blocked_until:
   274	        return [Finding("E11", "warn", "warm mail carries blocked_until (ZAB-55 sender settings are the usual hold)")]
   275	    return []
   276	
   277	
   278	def r_familiarity(m: eml.Msg, ctx: Context) -> list[Finding]:
   279	    out = []
   280	    if m.kind == "cold":
   281	        for pat in FAMILIARITY_COLD:
   282	            mt = re.search(pat, m.body, re.I)
   283	            if mt:
   284	                out.append(Finding("E12", "fail", f"fake familiarity: {mt.group(0)!r}"))
   285	    else:
   286	        for pat in (r"\bas (?:promised|discussed|agreed)\b", r"\b(?:big|huge) fan\b", r"\bhope (?:this|you)", r"\bjust (?:checking in|touching base)\b"):
   287	            mt = re.search(pat, m.body, re.I)
   288	            if mt:
   289	                out.append(Finding("E12", "fail", f"filler or invented history: {mt.group(0)!r}"))
   290	    return out
   291	
   292	
   293	def r_brand(m: eml.Msg, ctx: Context) -> list[Finding]:
   294	    out = []
   295	    for ph in ctx.claims.get("banned_phrases", []):
   296	        if _wb(ph).search(m.body):
   297	            out.append(Finding("E13", "fail", f"banned phrase (claims.md): {ph!r}"))
   298	    for pat in ctx.claims.get("banned_patterns", []):
   299	        mt = re.search(pat, m.body, re.I)
   300	        if mt:
   301	            out.append(Finding("E13", "fail", f"banned pattern (claims.md): {mt.group(0)!r}"))
   302	    for ph in ctx.voice_words:
   303	        if _wb(ph).search(m.body):
   304	            out.append(Finding("E13", "fail", f"word we do not use (voice.md): {ph!r}"))
   305	    if not ctx.brand.get("name_approved"):
   306	        names = [ctx.brand.get("name"), ctx.brand.get("product_name"), *ctx.brand.get("name_candidates", [])]
   307	        for nm in [n for n in names if n]:
   308	            if _wb(str(nm)).search(m.body):
   309	                out.append(Finding("E13", "fail", f"product name {nm!r} before it is approved (ZAB-51)"))
   310	        if _wb("Launch Kit").search(m.body):
   311	            out.append(Finding("E13", "fail", "'Launch Kit' is a working name that may change with the product name (offer brief 8)"))
   312	    if "!" in m.body:
   313	        out.append(Finding("E13", "fail", "exclamation mark (voice.md: plain punctuation)"))
   314	    if EMOJI_RE.search(m.body):
   315	        out.append(Finding("E13", "fail", "emoji (voice.md)"))
   316	    caps = [w for w in re.findall(r"\b[A-Z]{5,}\b", m.body)]
   317	    if caps:
   318	        out.append(Finding("E13", "warn", f"all-caps word: {caps[0]!r}"))
   319	    return out
   320	
   321	
   322	def r_recipient(m: eml.Msg, ctx: Context) -> list[Finding]:
   323	    out = []
   324	    tos = m.to_addrs
   325	    if len(tos) != 1:
   326	        out.append(Finding("E14", "fail", f"{len(tos)} recipients in To (one message, one recipient)"))
   327	    for a in tos:
   328	        if not a.endswith(".invalid"):
   329	            out.append(Finding("E14", "fail", f"{a!r} is a real-looking address; drafts in the repo use .invalid fixtures and a recipient_ref"))
   330	    if m.msg.get_all("Cc") or m.msg.get_all("Bcc"):
   331	        out.append(Finding("E14", "fail", "Cc or Bcc present (one recipient only)"))
   332	    if not m.h("X-ZS-Recipient-Ref").startswith("ref:"):
   333	        out.append(Finding("E14", "fail", "X-ZS-Recipient-Ref missing or not a ref: reference"))
   334	    if m.h("X-ZS-Fixture").lower() != "true":
   335	        out.append(Finding("E14", "fail", "X-ZS-Fixture: true is missing (rehearsal drafts are marked)"))
   336	    return out
   337	
   338	
   339	def r_subject(m: eml.Msg, ctx: Context) -> list[Finding]:
   340	    out = []
   341	    s = m.h("Subject")
   342	    if not s:
   343	        return [Finding("E15", "fail", "no subject")]
   344	    if len(s) > 60:
   345	        out.append(Finding("E15", "fail", f"subject is {len(s)} characters (60 at most)"))
   346	    if re.match(r"^(re|fwd?)\s*:", s, re.I):
   347	        out.append(Finding("E15", "fail", "subject fakes a reply or forward"))
   348	    if s.isupper() and len(s) > 4:
   349	        out.append(Finding("E15", "fail", "subject is all caps"))
   350	    if "!" in s or EMOJI_RE.search(s):
   351	        out.append(Finding("E15", "fail", "subject holds an exclamation mark or emoji"))
   352	    if re.search(r"\b(free|urgent|act now|last chance|limited time)\b", s, re.I):
   353	        out.append(Finding("E15", "fail", "subject uses a spam trigger word"))
   354	    return out
   355	
   356	
   357	def r_relationship(m: eml.Msg, ctx: Context) -> list[Finding]:
   358	    if m.kind != "warm":
   359	        return []
   360	    out = []
   361	    ref, text = m.h("X-ZS-Relationship-Ref"), m.h("X-ZS-Relationship-Text")
   362	    if not ref.startswith("rel:"):
   363	        out.append(Finding("E16", "fail", "X-ZS-Relationship-Ref (rel:...) is missing: a warm message rests on a relationship record"))
   364	    if not text:
   365	        out.append(Finding("E16", "fail", "X-ZS-Relationship-Text is missing (the connection, in the person's own words)"))
   366	    elif re.sub(r"\s+", " ", text).lower() not in re.sub(r"\s+", " ", m.body).lower():
   367	        out.append(Finding("E16", "fail", "the message does not state the connection recorded for this relationship"))
   368	    return out
   369	
   370	
   371	def r_headers(m: eml.Msg, ctx: Context) -> list[Finding]:
   372	    out = []
   373	    if m.kind not in ("warm", "cold"):
   374	        out.append(Finding("E17", "fail", f"X-ZS-Kind is {m.kind!r}; use warm or cold"))
   375	    if not 1 <= m.step <= 3:
   376	        out.append(Finding("E17", "fail", f"X-ZS-Step is {m.h('X-ZS-Step')!r}; steps run 1 to 3"))
   377	    if m.kind == "warm" and m.step != 1:
   378	        out.append(Finding("E17", "fail", "warm drafts are single messages (step 1)"))
   379	    if not m.h("X-ZS-Segment"):
   380	        out.append(Finding("E17", "fail", "X-ZS-Segment is missing"))
   381	    return out
   382	
   383	
   384	RULE_FUNCS = [r_plain, r_sender, r_ask, r_links, r_optout, r_postal, r_words, r_promise, r_price, r_source, r_blocked,
   385	              r_familiarity, r_brand, r_recipient, r_subject, r_relationship, r_headers]
   386	
   387	
   388	def lint(m: eml.Msg, ctx: Context) -> dict:
   389	    findings: list[Finding] = []
   390	    for fn in RULE_FUNCS:
   391	        try:
   392	            findings.extend(fn(m, ctx))
   393	        except Exception as exc:  # a rule that crashes is a failure, not a pass
   394	            findings.append(Finding("E00", "fail", f"{fn.__name__} crashed: {exc}"))
   395	    fails = sorted({f.rule for f in findings if f.level == "fail"})
   396	    return {"file": m.path, "sha256": m.sha256, "kind": m.kind, "step": m.step, "words": len(eml.words(m.body)),
   397	            "limit": LIMITS.get(m.kind), "pass": not fails, "failed_rules": fails,
   398	            "findings": [f.as_dict() for f in findings]}

codex
The brief’s send-path gap is present: `engine email send` checks suppression, while plain `engine send` uses a separate path. I’m checking what that path can reach and testing for false passes in the lints.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'nl -ba 03-pipelines/aeo/tracker.py; nl -ba 03-pipelines/aeo/gaps.py; nl -ba 03-pipelines/aeo/zsaeo.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""AEO tracker: observation rows, baseline replay and the live run (SPEC 3.4 P7).
     2	
     3	Rules this module keeps:
     4	  * Mention, denial, link, position and source surface are separate fields (never one score).
     5	  * A missing engine stays missing: its rows carry status "missing" and null fields, and its summary
     6	    reports `observed: 0`, never 0/16. An engine that errored is "error", also not a zero.
     7	  * The 2026-11-19 baseline is replayed from its raw captures with the strict scorer. The replay must
     8	    reproduce its own denominators exactly; the live tracker run is a separate observation.
     9	"""
    10	from __future__ import annotations
    11	
    12	from datetime import datetime, timezone
    13	from pathlib import Path
    14	
    15	from . import zsaeo
    16	
    17	# What the corrected baseline claims (research/07-aeo-baseline/baseline-2026-11-19.md).
    18	EXPECTED = {
    19	    "google_ai_mode": {"category_visible": (5, 16), "all_citation": (9, 20)},
    20	    "perplexity": {"category_visible": (0, 16), "all_citation": (2, 20)},
    21	}
    22	LIVE_ENGINES = ("chatgpt", "claude", "gemini", "google_ai_mode")   # SPEC 3.4 P7; claude_web, perplexity are baseline extras
    23	FIELDS_UNAVAILABLE = ("mention", "denial", "link", "position", "source_surface", "owned_citation")
    24	
    25	
    26	def _iso(dt: datetime) -> str:
    27	    return dt.astimezone(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")
    28	
    29	
    30	def position_of(text: str, brand, zs) -> int | None:
    31	    """1-based order of the brand among the known names in the answer (brand and competitors), by first
    32	    mention. None when the brand is not mentioned. Competitors are the configured list only."""
    33	    m = brand.strong.search(text or "")
    34	    if not m:
    35	        return None
    36	    first = {n: rx.search(text).start() for n, rx in brand.competitor_patterns().items() if rx.search(text)}
    37	    return 1 + sum(1 for s in first.values() if s < m.start())
    38	
    39	
    40	def source_surface(text: str, links: list[str], brand, zs) -> tuple[str | None, bool | None, bool]:
    41	    """(surface, owned_in_source_list, link_anywhere). surface is where an owned URL shows up."""
    42	    c = zs.citation
    43	    in_text = any(c.host_matches(c.hostname_of(u), brand.domain) for u in c.extract_urls(text or ""))
    44	    in_links = any(c.host_matches(c.hostname_of(u), brand.domain) for u in (links or []))
    45	    surface = "both" if in_text and in_links else "answer_text" if in_text else "source_panel" if in_links else None
    46	    return surface, (in_links if links is not None else None), in_text or in_links
    47	
    48	
    49	def observation(engine: str, prompt_id: int, scored: dict | None, *, status: str, observed_at: datetime,
    50	                raw_path: str | None, kind: str, text: str = "", links: list[str] | None = None,
    51	                brand=None, zs=None, error: str | None = None, extra: dict | None = None) -> dict:
    52	    """One aeo_checks row (schema 3.5). `scored` is a zs_aeo score_answer dict, or None when not observed."""
    53	    row: dict = {"prompt_id": str(prompt_id), "engine": engine, "observed_at": _iso(observed_at), "status": status,
    54	                 "raw_path": raw_path, "source_url": f"file:{raw_path}" if raw_path else f"engine:{engine}",
    55	                 "rights_note": "Own research capture of public AI answers; only scored flags are stored"}
    56	    d: dict = {"kind": kind}
    57	    if status == "ok" and scored is not None:
    58	        surface, owned_src, link_any = source_surface(text, links, brand, zs)
    59	        row.update(mention=bool(scored["brand_mention"]), denial=bool(scored["denial"]), link=bool(link_any),
    60	                   position=position_of(text, brand, zs), source_surface=surface,
    61	                   owned_citation=owned_src if links else None)
    62	        d.update(visible=bool(scored["visible"]), citation=bool(scored["citation"]),
    63	                 competitors=scored["competitors"], cited_urls=scored["cited_urls"],
    64	                 lookalike_hosts=scored["lookalike_hosts"], email_only=bool(scored["email_only"]),
    65	                 answer_chars=len(text or ""))
    66	    else:
    67	        if error:
    68	            d["error"] = error[:300]
    69	    d.update(extra or {})
    70	    row["data"] = d
    71	    return row
    72	
    73	
    74	def missing_rows(engine: str, prompts: dict[int, dict], observed_at: datetime, reason: str, kind: str) -> list[dict]:
    75	    return [observation(engine, pid, None, status="missing", observed_at=observed_at, raw_path=None, kind=kind,
    76	                        error=reason) for pid in sorted(prompts)]
    77	
    78	
    79	# ---- baseline replay ---------------------------------------------------------------------------
    80	def replay_baseline() -> dict:
    81	    """Re-score the raw UI captures of 2026-11-19 with the strict scorer. Returns summary and rows."""
    82	    zs = zsaeo.load()
    83	    brand = zsaeo.brand(zs)
    84	    prompts = zsaeo.prompts()
    85	    at = datetime(2026, 11, 19, 12, 0, tzinfo=timezone.utc)
    86	    scored_rows: list[dict] = []
    87	    observations: list[dict] = []
    88	    for engine in zsaeo.UI_ENGINES:
    89	        f, raw = zsaeo.raw_ui(engine)
    90	        ui = zs.uiimport.load_ui_rows(engine, raw)
    91	        rows = zs.track.ui_rows(engine, ui, prompts, brand)
    92	        scored_rows += rows
    93	        rel = _rel(f)
    94	        for r, u in zip(rows, ui):
    95	            ok = not r.get("error")
    96	            observations.append(observation(engine, r["id"], r if ok else None, status="ok" if ok else "error",
    97	                                            observed_at=at, raw_path=rel, kind="baseline_replay", text=r["text"],
    98	                                            links=list(u["links"]), brand=brand, zs=zs, error=r.get("error")))
    99	    summ = zs.track.summarize(scored_rows)
   100	    return {"summary": summ, "rows": scored_rows, "observations": observations, "checks": check_expected(summ)}
   101	
   102	
   103	def _rel(p: Path) -> str:
   104	    from _lib import paths
   105	    return paths.rel_to_root(p)
   106	
   107	
   108	def check_expected(summary: dict) -> list[dict]:
   109	    """One entry per claimed denominator: observed vs expected, pass or fail. An engine absent from the
   110	    summary fails (it is missing, not zero)."""
   111	    out = []
   112	    for eng, exp in EXPECTED.items():
   113	        s = summary.get(eng)
   114	        if s is None:
   115	            for k, (x, n) in exp.items():
   116	                out.append({"engine": eng, "metric": k, "expected": f"{x}/{n}", "observed": "missing", "pass": False})
   117	            continue
   118	        got = {"category_visible": (s["category"]["visible"], s["category"]["n"]),
   119	               "all_citation": (s["all"]["citation"], s["all"]["n"])}
   120	        for k, want in exp.items():
   121	            out.append({"engine": eng, "metric": k, "expected": f"{want[0]}/{want[1]}",
   122	                        "observed": f"{got[k][0]}/{got[k][1]}", "pass": got[k] == want})
   123	    return out
   124	
   125	
   126	# ---- summaries that keep missing missing -------------------------------------------------------
   127	def summarize_observations(observations: list[dict], engines: list[str]) -> dict:
   128	    """Per requested engine: status counts and, only when something was observed, ratios over observed rows."""
   129	    out: dict = {}
   130	    for eng in engines:
   131	        rows = [o for o in observations if o["engine"] == eng]
   132	        st = {s: sum(1 for o in rows if o["status"] == s) for s in ("ok", "missing", "error")}
   133	        d: dict = {"status_counts": st}
   134	        ok = [o for o in rows if o["status"] == "ok"]
   135	        if not ok:
   136	            d.update(state="missing" if st["missing"] or not rows else "error", observed=0, visible=None,
   137	                     citation=None, note="not observed in this run; this is not a score of 0")
   138	        else:
   139	            cat = [o for o in ok if _is_category(o)]
   140	            d.update(state="observed", observed=len(ok),
   141	                     mentioned=sum(1 for o in ok if o["mention"]),
   142	                     visible=sum(1 for o in ok if o["data"].get("visible")),
   143	                     linked=sum(1 for o in ok if o["link"]), denial=sum(1 for o in ok if o["denial"]),
   144	                     citation=sum(1 for o in ok if o["data"].get("citation")),
   145	                     category_visible=f"{sum(1 for o in cat if o['data'].get('visible'))}/{len(cat)}",
   146	                     not_observed=st["missing"] + st["error"])
   147	        out[eng] = d
   148	    return out
   149	
   150	
   151	def _is_category(o: dict) -> bool:
   152	    return 5 <= int(o["prompt_id"]) <= 20     # prompts 1-4 are branded (research/07-aeo-baseline/prompts.json)
   153	
   154	
   155	# ---- live run ----------------------------------------------------------------------------------
   156	LANE_HOSTS = {"chatgpt": ("codex-cli-oauth", "gpt-6.1-sol"), "claude": ("claude-cli-oauth", "claude-sonnet-5-5"),
   157	              "claude_web": ("claude-cli-oauth", "claude-sonnet-5-5"), "gemini": ("127.0.0.1:11458", "gemini-3.8-flash")}
   158	
   159	
   160	def run_live(engines: list[str], *, now: datetime, ui_files: dict[str, Path] | None = None,
   161	             prompt_ids: list[int] | None = None, workers: int = 4, runner_for: dict | None = None,
   162	             log=print, handle=None, rehearsal: bool = False, store=None) -> list[dict]:
   163	    """Observe `engines` on the prompts. A lane that cannot run, or a UI engine with no capture, is
   164	    recorded as missing for every prompt. Returns observation rows."""
   165	    from _lib import models
   166	    zs = zsaeo.load()
   167	    brand = zsaeo.brand(zs)
   168	    allp = zsaeo.prompts()
   169	    prompts = {i: allp[i] for i in (prompt_ids or sorted(allp))}
   170	    ui_files = ui_files or {}
   171	    obs: list[dict] = []
   172	    for eng in engines:
   173	        if eng in zsaeo.UI_ENGINES or eng == "google_ai_mode":
   174	            f = ui_files.get(eng)
   175	            if f is None:
   176	                log(f"{eng}: no capture file given; recording missing for {len(prompts)} prompts")
   177	                obs += missing_rows(eng, prompts, now, f"{eng} needs a browser capture (--ui {eng}=FILE); none supplied",
   178	                                    "track")
   179	                continue
   180	            raw = __import__("json").loads(Path(f).read_text(encoding="utf-8"))["results"]
   181	            for r in raw:
   182	                r["id"] = int(r["id"])
   183	            ui = zs.uiimport.load_ui_rows(eng, [r for r in raw if r["id"] in prompts])
   184	            rows = zs.track.ui_rows(eng, ui, prompts, brand)
   185	            for r, u in zip(rows, ui):
   186	                ok = not r.get("error")
   187	                obs.append(observation(eng, r["id"], r if ok else None, status="ok" if ok else "error", observed_at=now,
   188	                                       raw_path=_rel(Path(f)), kind="track", text=r["text"], links=list(u["links"]),
   189	                                       brand=brand, zs=zs, error=r.get("error")))
   190	            continue
   191	        if eng not in LANE_HOSTS:
   192	            obs += missing_rows(eng, prompts, now, f"unknown engine {eng}", "track")
   193	            continue
   194	        host, model = LANE_HOSTS[eng]
   195	        plist = [prompts[i] for i in sorted(prompts)]
   196	        log(f"{eng}: running {len(plist)} prompts ({model})")
   197	        rows = zs.track.run_lanes(plist, brand, [eng], workers=workers, runner_for=runner_for)
   198	        n_ok = 0
   199	        for r in rows:
   200	            ok = not r.get("error") and bool((r.get("text") or "").strip())
   201	            n_ok += ok
   202	            obs.append(observation(eng, r["id"], r if ok else None, status="ok" if ok else "error", observed_at=now,
   203	                                   raw_path=None, kind="track", text=r.get("text") or "",
   204	                                   links=r.get("source_links") or None, brand=brand, zs=zs, error=r.get("error"),
   205	                                   extra={"model": model, "secs": r.get("secs")}))
   206	        try:
   207	            models.record_external_call(host=host, model=model, pipeline="aeo", step=f"track-{eng}",
   208	                                        prompt=f"{eng} x {len(plist)} prompts", ok=n_ok > 0,
   209	                                        error=None if n_ok else "no answer observed", rehearsal=rehearsal,
   210	                                        store=store, handle=handle)
   211	        except Exception as exc:                      # a logging failure must not hide the observation
   212	            log(f"warning: could not log {eng} model call: {exc}")
   213	    return obs
   214	
   215	
   216	def write_rows(observations: list[dict], *, run_id: str, rehearsal: bool = False, store=None) -> dict:
   217	    """Append observations to aeo_checks. The key makes a re-run write nothing new."""
   218	    from _lib.data import default_store
   219	    store = store or default_store()
   220	    written = skipped = 0
   221	    for o in observations:
   222	        key = f"aeo:{o['data'].get('kind')}:{o['engine']}:{o['prompt_id']}:{o['observed_at']}"
   223	        if o["data"].get("kind") == "track":
   224	            key += f":{run_id}"
   225	        res = store.append("aeo_checks", dict(o), rehearsal=rehearsal, idempotency_key=key)
   226	        written += 1 if res.written else 0
   227	        skipped += 0 if res.written else 1
   228	    return {"written": written, "already_present": skipped}
   229	
   230	
   231	def is_unique_per_run(rows: list[dict]) -> bool:
   232	    keys = {(r["engine"], r["prompt_id"]) for r in rows}
   233	    return len(keys) == len(rows)
   234	
     1	"""Pick which prompts get a page (SPEC 3.4 P7: gaps first, prompt 17 is the first page).
     2	
     3	Gap = number of baseline engines (of six) that do not show the brand for that prompt. A prompt is a
     4	candidate only when a public page supports an answer (evidence strength above 0) and it is not a price
     5	question or a "best/top" ranking question (we may not promise a ranking or state a price).
     6	Ranking: gap + strength, ties by lower prompt id. Prompt 17 is forced first.
     7	"""
     8	from __future__ import annotations
     9	
    10	import json
    11	import re
    12	from pathlib import Path
    13	
    14	from . import zsaeo
    15	
    16	MAP_FILE = Path(__file__).with_name("evidence-map.json")
    17	ENGINES = ("chatgpt", "claude", "claude_web", "gemini", "google_ai_mode", "perplexity")
    18	
    19	
    20	def visibility_matrix() -> dict[int, dict[str, bool]]:
    21	    """prompt id -> engine -> visible (strict rescoring of every baseline answer)."""
    22	    zs = zsaeo.load()
    23	    brand = zsaeo.brand(zs)
    24	    m: dict[int, dict[str, bool]] = {}
    25	    _, llm = zsaeo.raw_llm()
    26	    for r in llm:
    27	        s = zs.citation.score_answer(r["text"], brand, None)
    28	        m.setdefault(r["id"], {})[r["engine"]] = bool(s["visible"])
    29	    for eng in zsaeo.UI_ENGINES:
    30	        _, raw = zsaeo.raw_ui(eng)
    31	        for u in zs.uiimport.load_ui_rows(eng, raw):
    32	            if not u["complete"]:
    33	                continue
    34	            s = zs.citation.score_answer(u["text"], brand, u["links"])
    35	            m.setdefault(u["id"], {})[eng] = bool(s["visible"])
    36	    return m
    37	
    38	
    39	def rank(matrix: dict[int, dict[str, bool]] | None = None, emap: dict | None = None) -> dict:
    40	    matrix = matrix if matrix is not None else visibility_matrix()
    41	    emap = emap or json.loads(MAP_FILE.read_text(encoding="utf-8"))
    42	    prompts = zsaeo.prompts()
    43	    pats = {k: re.compile(v, re.I) for k, v in emap["excluded_patterns"].items()}
    44	    rows = []
    45	    for pid, p in sorted(prompts.items()):
    46	        if p["type"] != "category":
    47	            continue
    48	        seen = [e for e in ENGINES if matrix.get(pid, {}).get(e)]
    49	        unobserved = [e for e in ENGINES if e not in matrix.get(pid, {})]
    50	        gap = len(ENGINES) - len(seen) - len(unobserved)          # engines observed where we are not shown
    51	        ev = emap["prompts"].get(str(pid), {"strength": 0, "pages": []})
    52	        why_not = [k for k, rx in pats.items() if rx.search(p["q"])]
    53	        if ev["strength"] == 0:
    54	            why_not.append("no public page supports an answer")
    55	        rows.append({"prompt_id": pid, "q": p["q"], "visible_on": seen, "unobserved": unobserved, "gap": gap,
    56	                     "evidence_strength": ev["strength"], "evidence_pages": ev["pages"],
    57	                     "score": gap + ev["strength"], "eligible": not why_not, "excluded_because": why_not})
    58	    elig = sorted((r for r in rows if r["eligible"] and r["prompt_id"] != emap["forced_first"]),
    59	                  key=lambda r: (-r["score"], r["prompt_id"]))
    60	    forced = next(r for r in rows if r["prompt_id"] == emap["forced_first"])
    61	    picks = [dict(forced, reason="forced first page (SPEC 3.4 P7)")] + [dict(r, reason="highest gap plus evidence among eligible prompts") for r in elig[:2]]
    62	    return {"engines": list(ENGINES), "ranked": sorted(rows, key=lambda r: (-r["score"], r["prompt_id"])), "picks": picks}
     1	"""Loader for the shared AEO scorer in tools/aeo (zs_aeo) and the 2026-11-19 baseline files.
     2	
     3	Reuses `zs_aeo.citation` (strict hostname match: an email or a look-alike host never counts). Bytecode is
     4	not written into tools/aeo, which is a tracked folder outside this pipeline.
     5	"""
     6	from __future__ import annotations
     7	
     8	import importlib
     9	import json
    10	import os
    11	import sys
    12	from pathlib import Path
    13	from types import SimpleNamespace
    14	
    15	from _lib import paths
    16	
    17	BASELINE_DATE = "2026-11-19"
    18	UI_ENGINES = {"google_ai_mode": "raw-google-ai-mode", "perplexity": "raw-perplexity-free-ui"}
    19	
    20	
    21	def tools_dir() -> Path:
    22	    env = os.environ.get("ZS_AEO_TOOLS")
    23	    return Path(env).resolve() if env else paths.engine_root().parent / "tools" / "aeo"
    24	
    25	
    26	def baseline_dir() -> Path:
    27	    env = os.environ.get("ZS_AEO_BASELINE")
    28	    return Path(env).resolve() if env else paths.engine_root().parent / "research" / "07-aeo-baseline"
    29	
    30	
    31	def load() -> SimpleNamespace:
    32	    """Import zs_aeo (idempotent) and return its modules as attributes."""
    33	    t = tools_dir()
    34	    if not (t / "zs_aeo").is_dir():
    35	        raise FileNotFoundError(f"zs_aeo not found under {t}; set ZS_AEO_TOOLS")
    36	    if str(t) not in sys.path:
    37	        sys.path.insert(0, str(t))
    38	    old = sys.dont_write_bytecode
    39	    sys.dont_write_bytecode = True
    40	    try:
    41	        mods = {n: importlib.import_module(f"zs_aeo.{n}") for n in ("brand", "citation", "engines", "track", "uiimport")}
    42	    finally:
    43	        sys.dont_write_bytecode = old
    44	    return SimpleNamespace(**mods)
    45	
    46	
    47	def brand(zs: SimpleNamespace | None = None):
    48	    zs = zs or load()
    49	    return zs.brand.load_brand(str(tools_dir() / "configs" / "zerosumsolutions.json"))
    50	
    51	
    52	def prompts() -> dict[int, dict]:
    53	    raw = json.loads((baseline_dir() / "prompts.json").read_text(encoding="utf-8"))
    54	    return {int(p["id"]): {**p, "id": int(p["id"])} for p in raw}
    55	
    56	
    57	def raw_ui(engine: str) -> tuple[Path, list[dict]]:
    58	    f = baseline_dir() / f"{UI_ENGINES[engine]}-{BASELINE_DATE}.json"
    59	    data = json.loads(f.read_text(encoding="utf-8"))
    60	    rows = data["results"]
    61	    for r in rows:
    62	        r["id"] = int(r["id"])
    63	    return f, rows
    64	
    65	
    66	def raw_llm() -> tuple[Path, list[dict]]:
    67	    f = baseline_dir() / f"raw-llm-isolated-{BASELINE_DATE}.json"
    68	    data = json.loads(f.read_text(encoding="utf-8"))
    69	    rows = data["results"]
    70	    for r in rows:
    71	        r["id"] = int(r["id"])
    72	    return f, rows

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'nl -ba 03-pipelines/aeo/pagebuild.py; nl -ba 03-pipelines/aeo/lint.py; nl -ba 03-pipelines/aeo/previewcheck.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""Page source (page.md) to the three artefacts an answer engine reads: index.html, schema.jsonld, and
     2	the preview site files (robots.txt, llms.txt, sitemap.xml, rss.xml).
     3	
     4	page.md layout (strict, so lint can check it):
     5	
     6	    ---
     7	    slug: ...            url slug under /answers/
     8	    title: ...           10-70 characters
     9	    description: ...     50-200 characters
    10	    prompt_id: 17        the baseline prompt this page answers
    11	    published: 2026-11-19
    12	    modified: 2026-11-19
    13	    ---
    14	    # H1 (a statement)
    15	    One short intro paragraph.
    16	
    17	    ## A question that ends with a question mark?
    18	    The direct answer: one paragraph of 40 to 60 words.
    19	
    20	    Optional detail: paragraphs and "- " bullets.
    21	
    22	The Organization entity is one object shared by every page (same @id); see org.json in this folder.
    23	"""
    24	from __future__ import annotations
    25	
    26	import html
    27	import json
    28	import re
    29	from pathlib import Path
    30	
    31	ORG_FILE = Path(__file__).with_name("org.json")
    32	
    33	
    34	class PageError(ValueError):
    35	    pass
    36	
    37	
    38	def load_org() -> dict:
    39	    return json.loads(ORG_FILE.read_text(encoding="utf-8"))
    40	
    41	
    42	def parse(md: str) -> dict:
    43	    m = re.match(r"^---\n(.*?)\n---\n(.*)$", md, re.S)
    44	    if not m:
    45	        raise PageError("page.md must start with a --- front matter block")
    46	    meta: dict = {}
    47	    for line in m.group(1).splitlines():
    48	        if not line.strip():
    49	            continue
    50	        k, _, v = line.partition(":")
    51	        meta[k.strip()] = v.strip()
    52	    for k in ("slug", "title", "description", "prompt_id", "published", "modified"):
    53	        if not meta.get(k):
    54	            raise PageError(f"front matter is missing {k!r}")
    55	    body = m.group(2).strip("\n")
    56	    h1s = re.findall(r"^# (.+)$", body, re.M)
    57	    if len(h1s) != 1:
    58	        raise PageError(f"exactly one H1 is needed, found {len(h1s)}")
    59	    parts = re.split(r"^## (.+)$", body, flags=re.M)
    60	    head = parts[0]
    61	    intro = re.sub(r"^# .+$", "", head, flags=re.M).strip()
    62	    sections = []
    63	    for i in range(1, len(parts), 2):
    64	        q, rest = parts[i].strip(), parts[i + 1].strip("\n")
    65	        blocks = [b.strip("\n") for b in re.split(r"\n\s*\n", rest.strip()) if b.strip()]
    66	        sections.append({"q": q, "answer": blocks[0] if blocks else "", "detail": blocks[1:]})
    67	    return {"meta": meta, "h1": h1s[0], "intro": intro, "sections": sections}
    68	
    69	
    70	def words(text: str) -> int:
    71	    return len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'’.\-]*", re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)))
    72	
    73	
    74	def _inline(text: str) -> str:
    75	    t = html.escape(text, quote=False)
    76	    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    77	    t = re.sub(r"\[([^\]]+)\]\((https?://[^)]+|/[^)]*)\)", lambda m: f'<a href="{html.escape(m.group(2))}">{m.group(1)}</a>', t)
    78	    return t
    79	
    80	
    81	def _block(b: str) -> str:
    82	    lines = b.splitlines()
    83	    if all(ln.lstrip().startswith("- ") for ln in lines):
    84	        return "<ul>" + "".join(f"<li>{_inline(ln.lstrip()[2:])}</li>" for ln in lines) + "</ul>"
    85	    return f"<p>{_inline(' '.join(lines))}</p>"
    86	
    87	
    88	def page_url(meta: dict, org: dict) -> str:
    89	    return f"{org['site']}/answers/{meta['slug']}"
    90	
    91	
    92	def graph(page: dict, org: dict) -> dict:
    93	    """The JSON-LD graph: Organization (shared @id), WebPage, FAQPage. Answers are the page's own text."""
    94	    meta = page["meta"]
    95	    url = page_url(meta, org)
    96	    org_node = {k: v for k, v in org["organization"].items()}
    97	    faq = {"@type": "FAQPage", "@id": f"{url}#faq", "mainEntity": [
    98	        {"@type": "Question", "name": s["q"],
    99	         "acceptedAnswer": {"@type": "Answer", "text": plain(s["answer"])}} for s in page["sections"]]}
   100	    web = {"@type": "WebPage", "@id": f"{url}#webpage", "url": url, "name": meta["title"],
   101	           "description": meta["description"], "inLanguage": "en-US", "datePublished": meta["published"],
   102	           "dateModified": meta["modified"], "about": {"@id": org_node["@id"]},
   103	           "publisher": {"@id": org_node["@id"]}, "mainEntity": {"@id": f"{url}#faq"}}
   104	    return {"@context": "https://schema.org", "@graph": [org_node, web, faq]}
   105	
   106	
   107	def ld_scripts(graph: dict) -> str:
   108	    """One <script type=application/ld+json> per node. Answer-engine scanners read each block's top-level @type, and a
   109	    single @graph block hides Organization, WebPage and FAQPage from them. The @id links keep the nodes connected."""
   110	    ctx = graph["@context"]
   111	    blocks = []
   112	    for node in graph["@graph"]:
   113	        body = json.dumps({"@context": ctx, **node}, indent=2, ensure_ascii=False).replace("</", "<\\/")
   114	        blocks.append(f'<script type="application/ld+json">\n{body}\n</script>')
   115	    return "\n".join(blocks)
   116	
   117	
   118	def ld_nodes_from_html(doc: str) -> list[dict]:
   119	    """The nodes found in a page's JSON-LD script blocks, without @context, in page order."""
   120	    out = []
   121	    for m in re.finditer(r'<script type="application/ld\+json">\s*(.*?)\s*</script>', doc, re.S):
   122	        node = json.loads(m.group(1).replace("<\\/", "</"))
   123	        node.pop("@context", None)
   124	        out.append(node)
   125	    return out
   126	
   127	
   128	def plain(text: str) -> str:
   129	    return re.sub(r"\*\*(.+?)\*\*", r"\1", re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)).replace("\n", " ").strip()
   130	
   131	
   132	def render_html(page: dict, org: dict, *, template: str) -> str:
   133	    meta = page["meta"]
   134	    url = page_url(meta, org)
   135	    body = [f"<h1>{_inline(page['h1'])}</h1>", f'<p class="updated">Updated {meta["modified"]}</p>']
   136	    if page["intro"]:
   137	        body.append(f'<p class="intro">{_inline(page["intro"])}</p>')
   138	    for s in page["sections"]:
   139	        body.append(f'<section><h2>{html.escape(s["q"], quote=False)}</h2>\n<p class="answer">{_inline(s["answer"])}</p>')
   140	        body += [_block(b) for b in s["detail"]]
   141	        body.append("</section>")
   142	    subs = {"TITLE": html.escape(meta["title"]), "DESCRIPTION": html.escape(meta["description"], quote=True),
   143	            "CANONICAL": url, "SITE": org["site"], "SITE_NAME": html.escape(org["organization"]["name"]),
   144	            "OG_IMAGE": org["og_image"], "LOGO": org["organization"]["logo"]["url"],
   145	            "PUBLISHED": meta["published"], "MODIFIED": meta["modified"], "JSONLD_SCRIPTS": ld_scripts(graph(page, org)),
   146	            "BODY": "\n".join(body), "ORG_NAME": html.escape(org["organization"]["name"]),
   147	            "ORG_CITY": html.escape(org["organization"]["address"]["addressLocality"])}
   148	    out = template
   149	    for k, v in subs.items():
   150	        out = out.replace("{{" + k + "}}", v)
   151	    left = re.findall(r"\{\{[A-Z_]+\}\}", out)
   152	    if left:
   153	        raise PageError(f"template placeholders left unfilled: {sorted(set(left))}")
   154	    return out
   155	
   156	
   157	def llms_txt(pages: list[dict], org: dict) -> str:
   158	    o = org["organization"]
   159	    lines = [f"# {o['name']}", "", f"> {o['description']}", "",
   160	             f"{o['disambiguatingDescription']}", "", "## Answers", ""]
   161	    for p in pages:
   162	        lines.append(f"- [{p['meta']['title']}]({page_url(p['meta'], org)}): {p['meta']['description']}")
   163	    lines += ["", "## Site", ""]
   164	    for path, label in org["site_pages"]:
   165	        lines.append(f"- [{label}]({org['site']}{path})")
   166	    return "\n".join(lines) + "\n"
   167	
   168	
   169	def sitemap_xml(pages: list[dict], org: dict) -> str:
   170	    items = [(org["site"] + p, org["site_lastmod"]) for p, _ in org["site_pages"]]
   171	    items += [(page_url(p["meta"], org), p["meta"]["modified"]) for p in pages]
   172	    rows = "".join(f"  <url><loc>{html.escape(u)}</loc><lastmod>{d}</lastmod></url>\n" for u, d in items)
   173	    return f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{rows}</urlset>\n'
   174	
   175	
   176	def rss_xml(pages: list[dict], org: dict) -> str:
   177	    o = org["organization"]
   178	    items = "".join(
   179	        f"  <item><title>{html.escape(p['meta']['title'])}</title><link>{page_url(p['meta'], org)}</link>"
   180	        f"<guid>{page_url(p['meta'], org)}</guid><pubDate>{_rfc822(p['meta']['published'])}</pubDate>"
   181	        f"<description>{html.escape(p['meta']['description'])}</description></item>\n" for p in pages)
   182	    return ('<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel>\n'
   183	            f"  <title>{html.escape(o['name'])}: answers</title><link>{org['site']}/answers</link>\n"
   184	            f"  <description>{html.escape(o['description'])}</description><language>en-us</language>\n{items}</channel></rss>\n")
   185	
   186	
   187	def _rfc822(d: str) -> str:
   188	    from datetime import datetime, timezone
   189	    return datetime.strptime(d, "%Y-%m-%d").replace(tzinfo=timezone.utc).strftime("%a, %d %b %Y 00:00:00 +0000")
   190	
   191	
   192	def robots_txt(org: dict) -> str:
   193	    return f"User-Agent: *\nAllow: /\n\nSitemap: {org['site']}/sitemap.xml\n"
     1	"""engine aeo lint: the checks an answer page must pass (SPEC 3.4 P7, RUBRIC G1).
     2	
     3	A page folder holds page.md, index.html, schema.jsonld, evidence.md and claims.md. Lint reads all five.
     4	It never ticks a claim: a person's tick is `[x] <name> <YYYY-MM-DD>` in the last column of claims.md.
     5	"""
     6	from __future__ import annotations
     7	
     8	import json
     9	import re
    10	from pathlib import Path
    11	
    12	from . import pagebuild
    13	
    14	MIN_ANSWER, MAX_ANSWER = 40, 60
    15	TICK_RE = re.compile(r"^\[x\]\s+\S.*\d{4}-\d{2}-\d{2}\s*$", re.I)
    16	
    17	
    18	# ---- rules from the brand files ----------------------------------------------------------------
    19	def brand_rules() -> dict:
    20	    from _lib import paths
    21	    root = paths.engine_root()
    22	    text = (root / "05-brand" / "claims.md").read_text(encoding="utf-8")
    23	    m = re.search(r"```json\n(.*?)\n```", text, re.S)
    24	    rules = json.loads(m.group(1))
    25	    brand = json.loads((root / "05-brand" / "brand.json").read_text(encoding="utf-8"))
    26	    withheld = [v for v in [brand.get("name"), brand.get("product_name"), *brand.get("name_candidates", [])] if v]
    27	    return {"banned_phrases": rules["banned_phrases"], "banned_patterns": rules["banned_patterns"],
    28	            "price_patterns": rules["price_patterns"], "price_approved": bool(brand.get("price_approved")),
    29	            "name_approved": bool(brand.get("name_approved")), "withheld_names": withheld}
    30	
    31	
    32	def banned_hits(text: str, rules: dict | None = None) -> list[str]:
    33	    rules = rules or brand_rules()
    34	    hits: list[str] = []
    35	    low = text.lower()
    36	    for ph in rules["banned_phrases"]:
    37	        pat = re.escape(ph.lower())
    38	        pat = (r"(?<![a-z0-9])" if ph[0].isalnum() else "") + pat + (r"(?![a-z0-9])" if ph[-1].isalnum() else "")
    39	        if re.search(pat, low):
    40	            hits.append(f"banned phrase: {ph}")
    41	    for rx in rules["banned_patterns"]:
    42	        if re.search(rx, text, re.I):
    43	            hits.append(f"banned pattern: {rx}")
    44	    if not rules["price_approved"]:
    45	        for rx in rules["price_patterns"]:
    46	            if re.search(rx, text, re.I):
    47	                hits.append(f"price while price_approved is false: {rx}")
    48	    if not rules["name_approved"]:
    49	        for n in rules["withheld_names"]:
    50	            if n.lower() in low:
    51	                hits.append(f"withheld product name: {n}")
    52	    return hits
    53	
    54	
    55	# ---- text helpers ------------------------------------------------------------------------------
    56	def norm(s: str) -> str:
    57	    s = s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    58	    return re.sub(r"\s+", " ", s).strip()
    59	
    60	
    61	def sentences(text: str) -> list[str]:
    62	    text = pagebuild.plain(text)
    63	    parts = re.split(r"(?<=[.?!])\s+(?=[A-Z0-9\"'])", text)
    64	    return [p.strip() for p in parts if p.strip()]
    65	
    66	
    67	def page_sentences(page: dict) -> list[str]:
    68	    """Every sentence of body text a reader can quote: intro, each answer and each detail block or bullet."""
    69	    out: list[str] = []
    70	    if page["intro"]:
    71	        out += sentences(page["intro"])
    72	    for s in page["sections"]:
    73	        out += sentences(s["answer"])
    74	        for b in s["detail"]:
    75	            lines = b.splitlines()
    76	            if all(ln.lstrip().startswith("- ") for ln in lines):
    77	                for ln in lines:
    78	                    out += sentences(ln.lstrip()[2:])
    79	            else:
    80	                out += sentences(b)
    81	    return out
    82	
    83	
    84	def page_dirs(out_root: Path) -> list[Path]:
    85	    base = out_root / "pages"
    86	    return sorted(p for p in base.glob("*") if (p / "page.md").is_file()) if base.is_dir() else []
    87	
    88	
    89	# ---- evidence and claims files -----------------------------------------------------------------
    90	def parse_evidence(md: str) -> dict[str, dict]:
    91	    out: dict[str, dict] = {}
    92	    for m in re.finditer(r"^## (E\d+)\s*\n((?:- .*\n?)+)", md, re.M):
    93	        e = {}
    94	        for line in m.group(2).splitlines():
    95	            k, _, v = line[2:].partition(":")
    96	            e[k.strip()] = v.strip()
    97	        q = e.get("quote", "")
    98	        if q.startswith('"') and q.endswith('"') and len(q) >= 2:
    99	            q = q[1:-1]
   100	        e["quote"] = q
   101	        out[m.group(1)] = e
   102	    return out
   103	
   104	
   105	def parse_claims(md: str) -> list[dict]:
   106	    rows = []
   107	    for line in md.splitlines():
   108	        if not line.startswith("|") or line.startswith("|---") or line.lower().startswith("| id "):
   109	            continue
   110	        cells = [c.strip() for c in line.strip().strip("|").split("|")]
   111	        if len(cells) < 5:
   112	            continue
   113	        rows.append({"id": cells[0], "claim": cells[1], "evidence": [x.strip() for x in cells[2].split(",") if x.strip()],
   114	                     "agent_check": cells[3], "tick": cells[4], "ticked": bool(TICK_RE.match(cells[4]))})
   115	    return rows
   116	
   117	
   118	def check_evidence(page_dir: Path, out_root: Path) -> dict:
   119	    from _lib import hashing
   120	    ev = parse_evidence((page_dir / "evidence.md").read_text(encoding="utf-8")) if (page_dir / "evidence.md").is_file() else {}
   121	    entries = []
   122	    for eid, e in sorted(ev.items(), key=lambda kv: int(kv[0][1:])):
   123	        problem = None
   124	        snap = out_root / e.get("snapshot", "")
   125	        if not e.get("snapshot") or not snap.is_file():
   126	            problem = f"snapshot file missing: {e.get('snapshot')}"
   127	        else:
   128	            if hashing.sha256_file(snap) != e.get("sha256"):
   129	                problem = "snapshot sha256 does not match the file"
   130	            elif not e.get("quote"):
   131	                problem = "empty quote"
   132	            elif norm(e["quote"]) not in norm(snap.read_text(encoding="utf-8")):
   133	                problem = "quote not found in the snapshot"
   134	        if not re.match(r"^https://", e.get("url", "")):
   135	            problem = problem or "url is not https"
   136	        if not re.match(r"^\d{4}-\d{2}-\d{2}$", e.get("fetched", "")):
   137	            problem = problem or "fetched date missing"
   138	        entries.append({"id": eid, "url": e.get("url"), "ok": problem is None, "problem": problem})
   139	    return {"entries": entries, "ok": bool(entries) and all(x["ok"] for x in entries)}
   140	
   141	
   142	# ---- page lint ---------------------------------------------------------------------------------
   143	def _ld_nodes(graph: dict) -> list[dict]:
   144	    return graph.get("@graph", [graph]) if isinstance(graph, dict) else []
   145	
   146	
   147	def _has_type(node: dict, t: str) -> bool:
   148	    ty = node.get("@type")
   149	    return t in ty if isinstance(ty, list) else ty == t
   150	
   151	
   152	def lint_page(page_dir: Path, *, out_root: Path, require_tick: bool = False) -> dict:
   153	    checks: list[dict] = []
   154	
   155	    def add(name: str, ok: bool, detail: str = "") -> None:
   156	        checks.append({"check": name, "pass": bool(ok), "detail": detail if not ok else (detail or "ok")})
   157	
   158	    org = pagebuild.load_org()
   159	    rules = brand_rules()
   160	    try:
   161	        md = (page_dir / "page.md").read_text(encoding="utf-8")
   162	        page = pagebuild.parse(md)
   163	    except (OSError, pagebuild.PageError) as exc:
   164	        add("page.md parses", False, str(exc))
   165	        return _result(page_dir, checks, 0)
   166	    meta = page["meta"]
   167	    add("page.md parses", True, f"slug {meta['slug']}, prompt {meta['prompt_id']}")
   168	    add("title 10-70 chars", 10 <= len(meta["title"]) <= 70, f"{len(meta['title'])} chars")
   169	    add("description 50-200 chars", 50 <= len(meta["description"]) <= 200, f"{len(meta['description'])} chars")
   170	    qs = [s["q"] for s in page["sections"]]
   171	    add("question headings (>=3, all end with ?)", len(qs) >= 3 and all(q.endswith("?") for q in qs),
   172	        f"{len(qs)} headings; not questions: {[q for q in qs if not q.endswith('?')]}")
   173	    counts = [(s["q"], pagebuild.words(s["answer"])) for s in page["sections"]]
   174	    bad = [f"{w} words under '{q[:50]}'" for q, w in counts if not MIN_ANSWER <= w <= MAX_ANSWER]
   175	    add("direct answer 40-60 words under every heading", not bad and bool(counts),
   176	        "; ".join(bad) or ", ".join(str(w) for _, w in counts))
   177	    lists = [s["q"] for s in page["sections"] if s["answer"].lstrip().startswith(("- ", "* ", "#"))]
   178	    add("answer is a paragraph, not a list", not lists, f"list first under: {lists}")
   179	
   180	    # built files agree with the source
   181	    html_p, ld_p = page_dir / "index.html", page_dir / "schema.jsonld"
   182	    tpl = (Path(__file__).resolve().parents[2] / "06-templates" / "aeo" / "answer-page.html").read_text(encoding="utf-8")
   183	    want_html = pagebuild.render_html(page, org, template=tpl)
   184	    add("index.html matches page.md (rebuild gives identical bytes)", html_p.is_file() and html_p.read_text(encoding="utf-8") == want_html,
   185	        "index.html missing or stale; run engine aeo build")
   186	    graph = pagebuild.graph(page, org)
   187	    try:
   188	        have_ld = json.loads(ld_p.read_text(encoding="utf-8"))
   189	    except (OSError, ValueError):
   190	        have_ld = None
   191	    add("schema.jsonld matches page.md", have_ld == graph, "schema.jsonld missing or stale")
   192	    try:
   193	        in_html = pagebuild.ld_nodes_from_html(html_p.read_text(encoding="utf-8")) if html_p.is_file() else None
   194	    except ValueError:
   195	        in_html = None
   196	    add("JSON-LD blocks inside index.html (one per node)", in_html == graph["@graph"], "script blocks missing or different")
   197	
   198	    nodes = _ld_nodes(graph)
   199	    orgs = [n for n in nodes if _has_type(n, "Organization")]
   200	    o = orgs[0] if orgs else {}
   201	    logo = o.get("logo")
   202	    logo_ok = isinstance(logo, dict) and str(logo.get("url", "")).startswith("https://") or isinstance(logo, str) and logo.startswith("https://")
   203	    add("Organization has @id, name, logo, sameAs", bool(o.get("@id")) and bool(o.get("name")) and logo_ok
   204	        and isinstance(o.get("sameAs"), list) and len(o["sameAs"]) >= 1 and all(str(u).startswith("https://") for u in o["sameAs"]),
   205	        f"@id={o.get('@id')} name={o.get('name')} logo={'ok' if logo_ok else 'missing'} sameAs={o.get('sameAs')}")
   206	    add("Organization @id is the one shared entity", o.get("@id") == org["organization"]["@id"] and o == org["organization"],
   207	        "Organization differs from org.json")
   208	    faq = next((n for n in nodes if _has_type(n, "FAQPage")), None)
   209	    ents = (faq or {}).get("mainEntity", [])
   210	    want = [(s["q"], pagebuild.plain(s["answer"])) for s in page["sections"]]
   211	    got = [(e.get("name"), (e.get("acceptedAnswer") or {}).get("text")) for e in ents]
   212	    add("FAQPage lists every heading with the page's own answer text", faq is not None and got == want,
   213	        f"FAQPage entries {len(got)} vs headings {len(want)}")
   214	    web = next((n for n in nodes if _has_type(n, "WebPage")), None)
   215	    add("WebPage node present with canonical url", bool(web) and web.get("url") == pagebuild.page_url(meta, org),
   216	        f"url {web and web.get('url')}")
   217	    canon = re.search(r'<link rel="canonical" href="([^"]+)"', want_html)
   218	    add("canonical link", bool(canon) and canon.group(1) == pagebuild.page_url(meta, org), "")
   219	
   220	    # words that may not appear
   221	    text_all = " ".join([meta["title"], meta["description"], page["h1"], page["intro"], *qs,
   222	                         *[s["answer"] + " " + " ".join(s["detail"]) for s in page["sections"]]])
   223	    hits = banned_hits(text_all, rules)
   224	    add("no banned phrase, price or product name", not hits, "; ".join(hits))
   225	
   226	    # claims and evidence
   227	    ev_md = (page_dir / "evidence.md")
   228	    cl_md = (page_dir / "claims.md")
   229	    claims = parse_claims(cl_md.read_text(encoding="utf-8")) if cl_md.is_file() else []
   230	    ev = parse_evidence(ev_md.read_text(encoding="utf-8")) if ev_md.is_file() else {}
   231	    add("evidence.md and claims.md exist", ev_md.is_file() and cl_md.is_file() and bool(ev) and bool(claims), "missing or empty")
   232	    sents = page_sentences(page)
   233	    cl_text = {norm(c["claim"]) for c in claims}
   234	    uncovered = [s for s in sents if norm(s) not in cl_text]
   235	    add("every sentence of the page is a claim row", not uncovered, f"{len(uncovered)} uncovered, first: {uncovered[:1]}")
   236	    sset = {norm(s) for s in sents}
   237	    orphan = [c["id"] for c in claims if not c["claim"].startswith("[schema]") and norm(c["claim"]) not in sset]
   238	    add("no claim row for text that is not on the page", not orphan, f"orphans {orphan}")
   239	    noev = [c["id"] for c in claims if not c["evidence"] or any(e not in ev for e in c["evidence"])]
   240	    add("every claim cites evidence that exists", not noev, f"claims without valid evidence: {noev}")
   241	    sch = " ".join(c["claim"] for c in claims if c["claim"].startswith("[schema]"))
   242	    miss = [u for u in [*(o.get("sameAs") or []), (logo or {}).get("url") if isinstance(logo, dict) else logo] if u and u not in sch]
   243	    add("schema facts (logo, each sameAs) have a claim row", not miss, f"no [schema] claim names {miss}")
   244	    evc = check_evidence(page_dir, out_root)
   245	    add("evidence quotes found in stored snapshots (sha256 verified)", evc["ok"],
   246	        "; ".join(f"{e['id']}: {e['problem']}" for e in evc["entries"] if not e["ok"]) or f"{len(evc['entries'])} entries")
   247	    pending = sum(1 for c in claims if not c["ticked"])
   248	    if require_tick:
   249	        add("a person ticked every claim (HUMAN)", pending == 0 and bool(claims), f"{pending} of {len(claims)} claims have no tick")
   250	    return _result(page_dir, checks, pending)
   251	
   252	
   253	def _result(page_dir: Path, checks: list[dict], pending: int) -> dict:
   254	    passed = sum(1 for c in checks if c["pass"])
   255	    return {"page": page_dir.name, "pass": all(c["pass"] for c in checks), "passed": passed, "total": len(checks),
   256	            "pending_ticks": pending, "checks": checks}
     1	"""engine aeo preview-check: serve the local preview folder and run `npx aeo.js@latest check` against it.
     2	
     3	Pass means: aeo.js exits 0, audit.score >= min_score, and no check it reports is failed.
     4	"""
     5	from __future__ import annotations
     6	
     7	import functools
     8	import http.server
     9	import json
    10	import re
    11	import subprocess
    12	import threading
    13	from pathlib import Path
    14	
    15	
    16	PREVIEW_HOST = "aeo-preview.example"   # reserved TLD; aeo.js refuses localhost and 127.x, so this name is mapped to 127.0.0.1
    17	PRELOAD = """const dns = require('dns');
    18	const real = dns.lookup;
    19	dns.lookup = function (host, opts, cb) {
    20	  if (host === '%s') {
    21	    if (typeof opts === 'function') { cb = opts; opts = {}; }
    22	    if (opts && opts.all) return cb(null, [{ address: '127.0.0.1', family: 4 }]);
    23	    return cb(null, '127.0.0.1', 4);
    24	  }
    25	  return real.apply(this, arguments);
    26	};
    27	""" % PREVIEW_HOST
    28	
    29	
    30	def origin(port: int = 8099) -> str:
    31	    return f"http://{PREVIEW_HOST}:{port}"
    32	
    33	
    34	class _Quiet(http.server.SimpleHTTPRequestHandler):
    35	    def log_message(self, *a, **k):  # noqa: D401
    36	        pass
    37	
    38	
    39	def serve(directory: Path, port: int):
    40	    handler = functools.partial(_Quiet, directory=str(directory))
    41	    srv = http.server.ThreadingHTTPServer(("127.0.0.1", port), handler)
    42	    t = threading.Thread(target=srv.serve_forever, daemon=True)
    43	    t.start()
    44	    return srv
    45	
    46	
    47	def parse_check_output(text: str) -> dict:
    48	    """aeo.js prints a log line, then one JSON document."""
    49	    i = text.find("{")
    50	    if i < 0:
    51	        raise ValueError("no JSON in aeo.js output")
    52	    return json.loads(text[i:])
    53	
    54	
    55	def failed_checks(doc: dict) -> list[str]:
    56	    """Walk the audit and collect anything marked failed. aeo.js shapes vary, so look for pass/ok/status keys."""
    57	    out: list[str] = []
    58	
    59	    def walk(node, path):
    60	        if isinstance(node, dict):
    61	            st = node.get("status")
    62	            ok = node.get("pass", node.get("passed", node.get("ok")))
    63	            name = node.get("name") or node.get("id") or node.get("check") or path
    64	            if st in ("fail", "failed", "error") or ok is False:
    65	                out.append(f"{path}: {name} ({node.get('message') or node.get('detail') or st or 'failed'})")
    66	            for k, v in node.items():
    67	                walk(v, f"{path}.{k}" if path else k)
    68	        elif isinstance(node, list):
    69	            for i, v in enumerate(node):
    70	                walk(v, f"{path}[{i}]")
    71	
    72	    walk(doc.get("audit", {}), "audit")
    73	    walk(doc.get("botAccess", {}), "botAccess")
    74	    return out
    75	
    76	
    77	def run(out_root: Path, *, port: int = 8099, min_score: int = 90, timeout: int = 240) -> dict:
    78	    from _lib import hashing
    79	    from _lib.atomic import atomic_write_json
    80	    prev = out_root / "preview"
    81	    if not (prev / "index.html").is_file():
    82	        raise FileNotFoundError(f"{prev} has no index.html; run engine aeo build first")
    83	    srv = serve(prev, port)
    84	    url = origin(port) + "/"
    85	    import os
    86	    import tempfile
    87	    with tempfile.TemporaryDirectory() as td:
    88	        pre = Path(td) / "map-preview-host.cjs"
    89	        pre.write_text(PRELOAD, encoding="utf-8")
    90	        env = dict(os.environ)
    91	        env["NODE_OPTIONS"] = (env.get("NODE_OPTIONS", "") + f" --require {pre}").strip()
    92	        try:
    93	            p = subprocess.run(["npx", "--yes", "aeo.js@latest", "check", url, "--json"], capture_output=True, text=True,
    94	                               timeout=timeout, stdin=subprocess.DEVNULL, env=env)
    95	        finally:
    96	            srv.shutdown()
    97	    doc = parse_check_output(p.stdout)
    98	    score = (doc.get("audit") or {}).get("score")
    99	    fails = failed_checks(doc)
   100	    ver = subprocess.run(["npx", "--yes", "aeo.js@latest", "--version"], capture_output=True, text=True, timeout=120,
   101	                         stdin=subprocess.DEVNULL).stdout.strip() or "unknown"
   102	    res = {"url": url, "command": f"npx aeo.js@latest check {url} --json",
   103	           "host_mapping": f"{PREVIEW_HOST} -> 127.0.0.1 through a node --require preload (aeo.js blocks loopback names)", "aeo_js_version": ver,
   104	           "exit_code": p.returncode, "score": score, "min_score": min_score, "failed_checks": fails,
   105	           "pages_checked": len(doc.get("pages") or []), "pass": p.returncode == 0 and isinstance(score, (int, float))
   106	           and score >= min_score and not fails, "raw": doc}
   107	    atomic_write_json(out_root / "aeojs-check.json", res)
   108	    return res

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'nl -ba 03-pipelines/aeo/claimcheck.py; nl -ba 03-pipelines/email/review.py; nl -ba 03-pipelines/email/evidence.py; nl -ba 03-pipelines/aeo/package.py; nl -ba 03-pipelines/email/package.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""engine aeo claim-check: two independent checks that every claim is supported by its evidence quotes.
     2	
     3	  * Sol (GPT-6.1 Sol through `codex exec`, subscription lane) reads each page's claims and quotes and returns a verdict per claim.
     4	  * Jev (TypeSafe, the jev_evaluate MCP tool) answers one yes/no question per claim. The orchestrating agent makes
     5	    those calls and saves the answers; `--jev-file` merges them here. `--write-jev-requests` writes the request bodies.
     6	
     7	A claim is "unsourced" when Sol says it is not supported, or Jev puts the chance that it is supported below 0.5.
     8	The person's tick (HUMAN) is separate and is never written here.
     9	"""
    10	from __future__ import annotations
    11	
    12	import hashlib
    13	import json
    14	import re
    15	from pathlib import Path
    16	
    17	from . import lint
    18	
    19	JEV_QUESTION = ("Does the evidence support this claim completely? Answer yes only when every fact in the claim (names, numbers, "
    20	                "dates, places, what is promised or not) appears in the evidence quotes, with nothing added or changed. "
    21	                "Answer no when the claim adds a fact the quotes do not contain or says more than they do.")
    22	
    23	SOL_PROMPT = """You check claims on a web page against evidence quotes taken from the studio's own public pages.
    24	For each claim decide: supported (every fact in the claim appears in its quotes, nothing added), partial (supported but the
    25	wording says a little more or less than the quote), or unsupported (a fact is missing from the quotes, or contradicts them).
    26	Be strict about numbers, names, places, promises and dates. A claim that attributes a statement ("Zero Sum says ...",
    27	"the jeweler page describes ...") is supported when the quote says that thing. Lines starting with [schema] describe
    28	structured-data fields; judge them the same way, and say in the reason when a person must confirm identity (logo, sameAs).
    29	Reply with ONLY a JSON array, no prose, one object per claim: {"id": "C1", "verdict": "supported|partial|unsupported", "reason": "<=25 words"}.
    30	
    31	PAGE: %(slug)s
    32	
    33	CLAIMS AND EVIDENCE
    34	%(body)s
    35	"""
    36	
    37	
    38	def collect(out_root: Path) -> list[dict]:
    39	    pages = []
    40	    for d in lint.page_dirs(out_root):
    41	        ev = lint.parse_evidence((d / "evidence.md").read_text(encoding="utf-8"))
    42	        claims = lint.parse_claims((d / "claims.md").read_text(encoding="utf-8"))
    43	        items = [{"id": c["id"], "claim": c["claim"],
    44	                  "evidence": [{"id": e, "url": ev[e]["url"], "quote": ev[e]["quote"]} for e in c["evidence"] if e in ev]}
    45	                 for c in claims]
    46	        pages.append({"slug": d.name, "dir": d, "claims": items})
    47	    return pages
    48	
    49	
    50	def fingerprint(c: dict) -> str:
    51	    """Identity of a claim for Jev answers: its text plus its evidence quotes. Reworded claims get a new fingerprint."""
    52	    raw = c["claim"] + "\n" + "\n".join(e["quote"] for e in c["evidence"])
    53	    return hashlib.sha256(raw.encode("utf-8")).hexdigest()[:16]
    54	
    55	
    56	def load_jev(path) -> dict:
    57	    if not path or not Path(path).is_file():
    58	        return {}
    59	    return json.loads(Path(path).read_text(encoding="utf-8")).get("by_fingerprint", {})
    60	
    61	
    62	def sol_body(page: dict) -> str:
    63	    lines = []
    64	    for c in page["claims"]:
    65	        lines.append(f"{c['id']}: {c['claim']}")
    66	        for e in c["evidence"]:
    67	            lines.append(f"    {e['id']} ({e['url']}): \"{e['quote']}\"")
    68	    return "\n".join(lines)
    69	
    70	
    71	def jev_request(page: dict, answered: dict | None = None) -> dict | None:
    72	    """One Jev request per page: the claims are the state, one noul question per claim. Claims already answered are skipped."""
    73	    todo = [c for c in page["claims"] if fingerprint(c) not in (answered or {})]
    74	    if not todo:
    75	        return None
    76	    state = {"page": page["slug"], "claims": [{"id": c["id"], "claim": c["claim"], "evidence_quotes": [e["quote"] for e in c["evidence"]]}
    77	                                               for c in todo]}
    78	    qs = {c["id"]: {"type": "noul", "instructions": f"{JEV_QUESTION} Claim id: {c['id']}.",
    79	                    "criteria": {"true": "Every fact in the claim is in the evidence quotes.",
    80	                                 "false": "The claim adds or changes a fact the quotes do not contain."}}
    81	          for c in todo}
    82	    return {"state": state, "questions": qs, "fingerprints": {c["id"]: fingerprint(c) for c in todo}}
    83	
    84	
    85	def parse_json_array(text: str) -> list[dict]:
    86	    m = re.search(r"\[\s*\{.*\}\s*\]", text, re.S)
    87	    if not m:
    88	        raise ValueError("no JSON array in model output")
    89	    return json.loads(m.group(0))
    90	
    91	
    92	def run_sol(page: dict, *, rehearsal: bool = False, timeout: float = 900.0) -> dict:
    93	    from _lib import models
    94	    prompt = SOL_PROMPT % {"slug": page["slug"], "body": sol_body(page)}
    95	    res = models.call_model("codex", prompt, pipeline="aeo", step="claim-check-sol", rehearsal=rehearsal, timeout=timeout)
    96	    if not res.ok:
    97	        return {"ok": False, "error": res.error, "model": res.model, "verdicts": {}}
    98	    try:
    99	        arr = parse_json_array(res.text)
   100	    except ValueError as exc:
   101	        return {"ok": False, "error": str(exc), "model": res.model, "verdicts": {}, "raw_tail": res.text[-300:]}
   102	    return {"ok": True, "model": res.model, "run_id": res.run_id, "verdicts": {v["id"]: v for v in arr}}
   103	
   104	
   105	def merge(pages: list[dict], sol: dict[str, dict], jev: dict[str, dict]) -> dict:
   106	    """Combine verdicts. `jev` is {fingerprint: p_supported}. Returns the document written to claim-check.json."""
   107	    doc: dict = {"method": {"sol": "GPT-6.1 Sol via codex exec (subscription), verdict per claim",
   108	                            "jev": "TypeSafe Jev jev-latest, one noul question per claim, p(supported)",
   109	                            "unsourced_if": "Sol verdict is unsupported, or Jev p(supported) < 0.5"}, "pages": {}}
   110	    total = bad = 0
   111	    for p in pages:
   112	        s = (sol.get(p["slug"]) or {}).get("verdicts", {})
   113	        rows = []
   114	        for c in p["claims"]:
   115	            sv = s.get(c["id"])
   116	            jp = jev.get(fingerprint(c))
   117	            reasons = []
   118	            if sv is None:
   119	                reasons.append("no Sol verdict")
   120	            elif sv.get("verdict") == "unsupported":
   121	                reasons.append("Sol: unsupported - " + str(sv.get("reason")))
   122	            if jp is None:
   123	                reasons.append("no Jev answer")
   124	            elif jp < 0.5:
   125	                reasons.append(f"Jev p(supported)={jp:.2f}")
   126	            rows.append({"id": c["id"], "claim": c["claim"], "sol": sv, "jev_p_supported": jp, "unsourced": bool(reasons),
   127	                         "problems": reasons})
   128	            total += 1
   129	            bad += 1 if reasons else 0
   130	        doc["pages"][p["slug"]] = {"claims": rows, "unsourced": [r["id"] for r in rows if r["unsourced"]],
   131	                                   "sol_model": (sol.get(p["slug"]) or {}).get("model")}
   132	    doc["totals"] = {"claims": total, "unsourced": bad, "pass": bad == 0}
   133	    return doc
   134	
   135	
   136	def write_agent_check(page: dict, rows: list[dict]) -> None:
   137	    """Put the agent verdict into the `agent check` column. The person's tick column is never touched."""
   138	    from _lib.atomic import atomic_write_text
   139	    f = page["dir"] / "claims.md"
   140	    by_id = {r["id"]: r for r in rows}
   141	    out = []
   142	    for line in f.read_text(encoding="utf-8").splitlines():
   143	        cells = [c.strip() for c in line.strip().strip("|").split("|")] if line.startswith("|") else []
   144	        if len(cells) >= 5 and cells[0] in by_id:
   145	            r = by_id[cells[0]]
   146	            sv = (r["sol"] or {}).get("verdict", "none")
   147	            jp = r["jev_p_supported"]
   148	            mark = "unsourced" if r["unsourced"] else "supported"
   149	            cells[3] = f"{mark} (Sol {sv}; Jev {jp:.2f})" if jp is not None else f"{mark} (Sol {sv})"
   150	            line = "| " + " | ".join(cells[:5]) + " |"
   151	        out.append(line)
   152	    atomic_write_text(f, "\n".join(out) + "\n")
   153	
   154	
   155	def run(out_root: Path, *, sol: bool, jev_file: str | None, write_requests: bool, rehearsal: bool = False) -> int:
   156	    from _lib.atomic import atomic_write_json
   157	    pages = collect(out_root)
   158	    if write_requests:
   159	        answered = load_jev(jev_file)
   160	        reqs = {p["slug"]: r for p in pages if (r := jev_request(p, answered))}
   161	        atomic_write_json(out_root / "claim-check-jev-requests.json", reqs)
   162	        print(f"wrote {out_root / 'claim-check-jev-requests.json'} ({sum(len(r['questions']) for r in reqs.values())} questions)")
   163	        return 0
   164	    cache = out_root / "claim-check-sol.json"
   165	    sol_res: dict = json.loads(cache.read_text(encoding="utf-8")) if cache.is_file() and not sol else {}
   166	    if sol:
   167	        for p in pages:
   168	            print(f"Sol: checking {p['slug']} ({len(p['claims'])} claims)", flush=True)
   169	            sol_res[p["slug"]] = run_sol(p, rehearsal=rehearsal)
   170	            print(f"  ok={sol_res[p['slug']]['ok']} {sol_res[p['slug']].get('error') or ''}")
   171	        atomic_write_json(cache, sol_res)
   172	    jev = {k: float(v) for k, v in load_jev(jev_file).items()}
   173	    doc = merge(pages, sol_res, jev)
   174	    atomic_write_json(out_root / "claim-check.json", doc)
   175	    for p in pages:
   176	        write_agent_check(p, doc["pages"][p["slug"]]["claims"])
   177	        d = doc["pages"][p["slug"]]
   178	        print(f"{p['slug']}: {len(p['claims'])} claims, unsourced {d['unsourced'] or 'none'}")
   179	    print(f"claim check: {doc['totals']}")
   180	    return 0 if doc["totals"]["pass"] else 1
   181	
   182	
   183	def ingest(out_root: Path, jev_file: str, raw: dict) -> int:
   184	    """Save new Jev answers. `raw` is {slug: {claim_id: p}} as returned for the request file; ids map to fingerprints through it."""
   185	    req = json.loads((out_root / "claim-check-jev-requests.json").read_text(encoding="utf-8"))
   186	    f = Path(jev_file)
   187	    doc = json.loads(f.read_text(encoding="utf-8")) if f.is_file() else {"by_fingerprint": {}}
   188	    n = 0
   189	    for slug, answers in raw.items():
   190	        for cid, pv in answers.items():
   191	            doc["by_fingerprint"][req[slug]["fingerprints"][cid]] = float(pv)
   192	            n += 1
   193	    from _lib.atomic import atomic_write_json
   194	    atomic_write_json(f, doc)
   195	    return n
     1	"""engine email review: the checks that come before a person's approval.
     2	
     3	  1. lint every draft
     4	  2. evidence check (cold quotes are in dated snapshots) and an internal-quote check (the quoted line is in the repo file)
     5	  3. claim check by two independent models: Sol (codex exec) reads each draft's claims and quotes; Jev (jev_evaluate)
     6	     answers one question per claim. A claim is unsourced when Sol says unsupported or Jev p(supported) < 0.5.
     7	  4. a record of what a person must still do (HUMAN): confirm each relationship, approve the exact text, approve the send.
     8	
     9	It reuses the AEO claim-check machinery (same fingerprint, same Jev answer file) so one answer file serves both.
    10	"""
    11	from __future__ import annotations
    12	
    13	import json
    14	import re
    15	from pathlib import Path
    16	
    17	from . import evidence, eml, rules
    18	
    19	SOL_PROMPT = """You check claims made in short business emails against the quotes that are supposed to support them.
    20	For each claim decide: supported (every fact in the claim appears in its quotes, nothing added), partial (supported, but the
    21	claim says a little more or less than the quotes), or unsupported (a fact is missing from the quotes, or contradicts them).
    22	Be strict about numbers, names, places and what is promised. A claim of the form "The studio's page says X" is supported
    23	when the quote says X. A statement about what "we" build is supported when the quote says the same thing.
    24	Reply with ONLY a JSON array, no prose, one object per claim: {"id": "C1", "verdict": "supported|partial|unsupported", "reason": "<=25 words"}.
    25	
    26	EMAIL DRAFT: %(slug)s
    27	
    28	CLAIMS AND EVIDENCE
    29	%(body)s
    30	"""
    31	
    32	
    33	def load_claims(out_dir: Path) -> dict:
    34	    return json.loads((out_dir / "claims.json").read_text(encoding="utf-8"))["drafts"]
    35	
    36	
    37	def internal_check(repo_root: Path, drafts: dict) -> list[dict]:
    38	    """Every internal quote must appear in the file it names (whitespace, markdown emphasis and quotes normalised)."""
    39	    cache: dict[str, str] = {}
    40	    bad = []
    41	    for slug, claims in drafts.items():
    42	        for c in claims:
    43	            for e in c["evidence"]:
    44	                if e["kind"] != "internal":
    45	                    continue
    46	                f = repo_root / e["ref"]
    47	                if str(f) not in cache:
    48	                    cache[str(f)] = evidence.norm(re.sub(r"[*_`]", "", f.read_text(encoding="utf-8"))) if f.is_file() else ""
    49	                if evidence.norm(re.sub(r"[*_`]", "", e["quote"])) not in cache[str(f)]:
    50	                    bad.append({"draft": slug, "claim": c["id"], "ref": e["ref"], "quote": e["quote"]})
    51	    return bad
    52	
    53	
    54	def public_check(out_dir: Path, drafts: dict) -> list[dict]:
    55	    idx = {p["url"]: p for p in evidence.load_index(out_dir / "evidence").get("pages", [])}
    56	    cache: dict[str, str] = {}
    57	    bad = []
    58	    for slug, claims in drafts.items():
    59	        for c in claims:
    60	            for e in c["evidence"]:
    61	                if e["kind"] != "public":
    62	                    continue
    63	                p = idx.get(e["ref"])
    64	                if not p:
    65	                    bad.append({"draft": slug, "claim": c["id"], "ref": e["ref"], "why": "URL not in evidence-index.json"})
    66	                    continue
    67	                if p["file"] not in cache:
    68	                    cache[p["file"]] = evidence.norm((out_dir / "evidence" / p["file"]).read_text(encoding="utf-8"))
    69	                if evidence.norm(e["quote"]) not in cache[p["file"]]:
    70	                    bad.append({"draft": slug, "claim": c["id"], "ref": e["ref"], "why": "quote not in snapshot", "quote": e["quote"]})
    71	    return bad
    72	
    73	
    74	def as_pages(drafts: dict) -> list[dict]:
    75	    pages = []
    76	    for slug, claims in drafts.items():
    77	        items = [{"id": c["id"], "claim": c["claim"],
    78	                  "evidence": [{"id": f"E{i + 1}", "url": e["ref"], "quote": e["quote"]} for i, e in enumerate(c["evidence"])]}
    79	                 for c in claims]
    80	        pages.append({"slug": slug, "dir": None, "claims": items})
    81	    return pages
    82	
    83	
    84	def run_sol(page: dict, *, rehearsal: bool = False, timeout: float = 900.0) -> dict:
    85	    from _lib import models
    86	    from aeo import claimcheck
    87	    body = claimcheck.sol_body(page)
    88	    res = models.call_model("codex", SOL_PROMPT % {"slug": page["slug"], "body": body}, pipeline="email",
    89	                            step="claim-check-sol", rehearsal=rehearsal, timeout=timeout)
    90	    if not res.ok:
    91	        return {"ok": False, "error": res.error, "model": res.model, "verdicts": {}}
    92	    try:
    93	        arr = claimcheck.parse_json_array(res.text)
    94	    except ValueError as exc:
    95	        return {"ok": False, "error": str(exc), "model": res.model, "verdicts": {}, "raw_tail": res.text[-300:]}
    96	    return {"ok": True, "model": res.model, "run_id": res.run_id, "verdicts": {v["id"]: v for v in arr}}
    97	
    98	
    99	def lint_all(root: Path, emls: list[Path]) -> list[dict]:
   100	    ctx = rules.load_context(root)
   101	    return [rules.lint(eml.parse(f), ctx) for f in emls]
   102	
   103	
   104	def human_record(emls: list[Path]) -> dict:
   105	    """What a person must still do. Nothing here is a tick; ticks are written by the person, never by an agent."""
   106	    return {
   107	        "status": "OPEN",
   108	        "who": {"approver": "the ZAB-55 approver (open: Devin, Alex or Meagan)",
   109	                "note": "BRIEF hard rule: a person approves every send to a real person."},
   110	        "to_do": [
   111	            {"id": "H1", "what": "Confirm the real relationship behind each warm draft. The relationship text in the drafts is a rehearsal fixture, "
   112	                                 "not a fact. Supply the real connection from the contact record in zs-business (ZAB-32).",
   113	             "supplies": "rel:<ref> and one sentence per person"},
   114	            {"id": "H2", "what": "Read the exact text of every draft and approve it. Approval is a Slack reply `approve <12 hex>` on the review card "
   115	                                 "for that draft, from an allowlisted person (03-pipelines/gate).", "supplies": "one reply per draft"},
   116	            {"id": "H3", "what": "Cold mail only: clear ZAB-51 (product name), ZAB-40 (mailboxes and tool) and ZAB-41 (first batch) in "
   117	                                 "06-templates/email/blockers.json, with the evidence for each.", "supplies": "cleared_by and evidence per ticket"},
   118	            {"id": "H4", "what": "Cold mail only: supply the real sender mailbox on the chosen domain and the real postal address "
   119	                                 "(06-templates/email/footers.json, approved=true).", "supplies": "mailbox, postal address"},
   120	            {"id": "H5", "what": "Cold mail only: the sender domain must pass `engine email preflight` (SPF, DKIM, DMARC, unsubscribe headers).",
   121	             "supplies": "DNS records at the chosen domain (ZAB-71, ZAB-40)"},
   122	            {"id": "H6", "what": "Put real recipient addresses in the private directory (ZS_EMAIL_DIRECTORY, outside this repo) and the "
   123	                                 "commitment key in ZS Vault (ZS_EMAIL_COMMIT_KEY).", "supplies": "directory file, vault entry"},
   124	        ],
   125	        "drafts": [Path(f).name for f in emls],
   126	        "ticked_by": None, "ticked_on": None,
   127	    }
     1	"""Evidence for cold first lines: a dated snapshot of each public page, its sha256, and a check that the quote is in it.
     2	
     3	`evidence-index.json` lists every page a cold draft cites: url, snapshot file, sha256, date seen. `check` confirms for
     4	each cold draft that (1) X-ZS-Source-Url is in the index, (2) the snapshot bytes still match their hash, and (3) the
     5	header quote appears in the snapshot text (whitespace and quote marks normalised). A person ticks the facts
     6	(HUMAN: the ZAB-55 approver) in `review.json`; this module never writes that tick.
     7	"""
     8	from __future__ import annotations
     9	
    10	import json
    11	import re
    12	from pathlib import Path
    13	
    14	from _lib.hashing import sha256_file
    15	
    16	from . import eml
    17	
    18	
    19	def norm(s: str) -> str:
    20	    s = s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"').replace(" ", " ")
    21	    return re.sub(r"\s+", " ", s).strip().lower()
    22	
    23	
    24	def load_index(folder: Path) -> dict:
    25	    p = folder / "evidence-index.json"
    26	    return json.loads(p.read_text(encoding="utf-8")) if p.is_file() else {"pages": []}
    27	
    28	
    29	def check(out_dir: Path, emls: list[Path]) -> dict:
    30	    idx = load_index(out_dir / "evidence")
    31	    by_url = {p["url"]: p for p in idx.get("pages", [])}
    32	    rows, ok_all = [], True
    33	    for f in emls:
    34	        m = eml.parse(f)
    35	        if m.kind != "cold":
    36	            continue
    37	        url, quote = m.h("X-ZS-Source-Url"), m.h("X-ZS-Source-Quote")
    38	        row = {"draft": m.h("X-ZS-Draft-Id"), "url": url, "problems": []}
    39	        page = by_url.get(url)
    40	        if not page:
    41	            row["problems"].append("source URL is not in evidence-index.json")
    42	        else:
    43	            snap = out_dir / "evidence" / page["file"]
    44	            if not snap.is_file():
    45	                row["problems"].append(f"snapshot missing: {page['file']}")
    46	            else:
    47	                if sha256_file(snap) != page["sha256"]:
    48	                    row["problems"].append("snapshot bytes changed since it was indexed")
    49	                if norm(quote) not in norm(snap.read_text(encoding="utf-8")):
    50	                    row["problems"].append("the quote is not in the snapshot")
    51	                row["snapshot"] = page["file"]
    52	                row["sha256"] = page["sha256"]
    53	        row["pass"] = not row["problems"]
    54	        ok_all &= row["pass"]
    55	        rows.append(row)
    56	    return {"pass": ok_all, "drafts": rows}
    57	
    58	
    59	def build_index(out_dir: Path, pages: list[dict]) -> dict:
    60	    """pages: [{url, file, seen_on}]. Hashes each snapshot and writes evidence-index.json."""
    61	    from _lib.atomic import atomic_write_json
    62	    doc = {"note": "Text snapshots of public pages, taken on the date shown, for the first line of each cold draft. Nothing here is private.",
    63	           "pages": [{**p, "sha256": sha256_file(out_dir / "evidence" / p["file"])} for p in pages]}
    64	    atomic_write_json(out_dir / "evidence" / "evidence-index.json", doc)
    65	    return doc
     1	"""engine aeo package: review.json, rights.json, HUMAN-needed.json and manifest.json for the AEO output folder.
     2	
     3	Reads the check files the other subcommands already wrote; it runs no model and ticks nothing.
     4	"""
     5	from __future__ import annotations
     6	
     7	import json
     8	from pathlib import Path
     9	
    10	from _lib.atomic import atomic_write_json
    11	from _lib.manifest import ManifestBuilder, rights_line, write_rights_json
    12	
    13	ROLE_VERSION = "aeo-writer-v1.0.0"
    14	
    15	
    16	def _j(p: Path):
    17	    return json.loads(p.read_text(encoding="utf-8")) if p.is_file() else None
    18	
    19	
    20	def run(root: Path, out: Path) -> dict:
    21	    repo = root.parent
    22	    lint, aeojs, cc, summ = _j(out / "lint.json"), _j(out / "aeojs-check.json"), _j(out / "claim-check.json"), _j(out / "track-summary.json")
    23	    replay, drop = _j(out / "replay-baseline.json"), _j(out / "replay-baseline-drop-perplexity.json")
    24	    pages = [d.name for d in sorted((out / "pages").iterdir()) if d.is_dir()]
    25	    pending = sum(p.get("pending_ticks", 0) for p in (lint or {}).get("pages", []))
    26	    claims_total = (cc or {}).get("totals", {})
    27	    human = {
    28	        "status": "OPEN",
    29	        "note": "Written by `engine aeo package`. This file lists what only a person can do. It carries no tick.",
    30	        "to_do": [
    31	            {"id": "H1", "what": f"Tick every claim in each page's claims.md: replace the last-column text with `[x] <name> <YYYY-MM-DD>` after reading the quote in "
    32	                                  f"its evidence snapshot. {pending} claims across {len(pages)} pages have no tick. `engine aeo lint --require-tick` fails until they do.",
    33	             "who": "Meagan (ZAB-69)", "supplies": "a tick per claim"},
    34	            {"id": "H2", "what": "Approve publishing the three pages on the live site and apply `site-fixes/APPLY.txt` (llms.txt, RSS, sitemap lastmod, entity text, Organization JSON-LD). "
    35	                                  "The engine never publishes; it writes local files and a preview.", "who": "the ZAB-69 approver", "supplies": "the publish, by a person"},
    36	            {"id": "H3", "what": "Google AI Mode and Perplexity were not observed in the live run (they need a signed-in browser). Capture them with a browser run and pass "
    37	                                  "`engine aeo track --ui google_ai_mode=<file>`. Until then they stay MISSING, never zero.", "who": "a person with the browser sign-in (ZAB-70)",
    38	             "supplies": "a raw browser capture per engine"},
    39	        ],
    40	        "ticked_by": None, "ticked_on": None,
    41	    }
    42	    atomic_write_json(out / "HUMAN-needed.json", human)
    43	    review = {
    44	        "scope": "engine aeo review summary: tracker replay, pages, lint, aeo.js, claim check. A person's tick is separate and is not written here.",
    45	        "tracker_replay": {"all_pass": (replay or {}).get("all_pass"), "summary_by_engine": (replay or {}).get("summary_by_engine"),
    46	                           "drop_perplexity": {"dropped": (drop or {}).get("dropped"), "all_pass": (drop or {}).get("all_pass"),
    47	                                               "summary_by_engine": (drop or {}).get("summary_by_engine")}},
    48	        "live_tracker": (summ or {}).get("summary"),
    49	        "pages": pages,
    50	        "lint": {"all_pass": (lint or {}).get("all_pass"), "pending_ticks": pending},
    51	        "aeo_js": {"score": ((aeojs or {}).get("raw") or {}).get("audit", {}).get("score"), "pass": (aeojs or {}).get("pass"),
    52	                   "failed_checks": (aeojs or {}).get("failed_checks")},
    53	        "claim_check": claims_total,
    54	        "human": human["to_do"],
    55	    }
    56	    atomic_write_json(out / "review.json", review)
    57	
    58	    rights = rights_line(
    59	        inputs=["research/07-aeo-baseline (raw captures and prompts)", "sell/offer-brief.md", "BRIEF.md", "05-brand/claims.md", "05-brand/voice.md",
    60	                "public pages named in each page's evidence.md (text snapshots dated 2026-11-19)"],
    61	        source="Own text. Evidence is quoted from public pages with the URL, the quote and a dated snapshot for each.",
    62	        licence="Own work. Short quotations from public pages support a claim only; no page text is republished.",
    63	        scope="Internal acceptance example and a local preview. A person ticks every claim and approves publishing (ZAB-69); the engine publishes nothing.",
    64	        ai_disclosure="Page copy written by Claude (aeo-writer role); claim check by GPT-6.1 Sol and TypeSafe Jev; no generated imagery",
    65	        internal_rehearsal=True)
    66	    write_rights_json(out / "rights.json", rights)
    67	
    68	    mb = ManifestBuilder("aeo", out, rights=rights, internal_rehearsal=True)
    69	    mb.models = ["claude-sonnet-5-5", "gpt-6.1-sol", "jev-1.14.0"]
    70	    mb.prompt_versions = {"aeo-writer": ROLE_VERSION, "claim-check-sol": "aeo-claimcheck-v1"}
    71	    mb.tools = {"build": "03-pipelines/aeo/build.py", "lint": "03-pipelines/aeo/lint.py", "aeo.js": "npx aeo.js@latest check (0.0.14) on a local preview"}
    72	    for rel in ("06-templates/aeo/answer-page.html", "06-templates/aeo/hub-page.html", "06-templates/aeo/page-skeleton.md", "05-brand/claims.md",
    73	                "05-brand/voice.md", "03-pipelines/aeo/evidence-map.json", "03-pipelines/aeo/org.json"):
    74	        mb.add_input(root / rel, "input")
    75	    for rel in ("BRIEF.md", "sell/offer-brief.md"):
    76	        mb.add_input(repo / rel, "internal-source")
    77	    skip = {"manifest.json"}
    78	    for f in sorted(out.rglob("*")):
    79	        if f.is_file() and f.name not in skip and "__pycache__" not in f.parts:
    80	            mb.add_output(f, "output")
    81	    mb.extra = {"pages": len(pages)}
    82	    p = mb.write()
    83	    return {"manifest": str(p), "inputs": len(mb._inputs), "outputs": len(mb._outputs), "pending_ticks": pending}
     1	"""engine email package: rights line, manifest and the record of what a person must still do.
     2	
     3	Writes `rights.json`, `HUMAN-needed.json` and `manifest.json` into the email output folder. The manifest lists every
     4	input and output with its SHA-256 (`engine verify` re-hashes them). Nothing here ticks or approves anything.
     5	"""
     6	from __future__ import annotations
     7	
     8	import json
     9	from pathlib import Path
    10	
    11	from _lib.atomic import atomic_write_json
    12	from _lib.manifest import ManifestBuilder, rights_line, write_rights_json
    13	
    14	from . import review
    15	
    16	ROLE_VERSION = "email-writer-v1.0.0"
    17	
    18	
    19	def run(root: Path, out: Path) -> dict:
    20	    repo = root.parent
    21	    emls = sorted(out.glob("*.eml"))
    22	    bad = sorted((out / "bad").glob("*.eml"))
    23	    human = review.human_record(emls)
    24	    human["note"] = ("Written by `engine email package`. This file lists what only a person can do. It carries no tick. "
    25	                     "A tick is the person's own edit, with their name and the date.")
    26	    atomic_write_json(out / "HUMAN-needed.json", human)
    27	
    28	    rights = rights_line(
    29	        inputs=["sell/offer-brief.md", "sell/leads-brief.md", "BRIEF.md", "05-brand/claims.md", "05-brand/voice.md",
    30	                "public pages named in evidence/evidence-index.json (text snapshots taken 2026-11-19)"],
    31	        source="Own text. Cold first lines quote public business web pages, with the URL, the quote and a dated snapshot beside each.",
    32	        licence="Own work. Short quotations from public pages are for a first line only; no page text is republished. The business names and pages "
    33	                "are real, the recipient addresses are fictional .invalid fixtures, and nobody was contacted.",
    34	        scope="Internal acceptance example. A person approves the exact bytes of every message before any send (BRIEF rule 6).",
    35	        ai_disclosure="Draft copy written by Claude (email-writer role); claim check by GPT-6.1 Sol and TypeSafe Jev; no generated imagery",
    36	        internal_rehearsal=True)
    37	    write_rights_json(out / "rights.json", rights)
    38	
    39	    mb = ManifestBuilder("email", out, rights=rights, internal_rehearsal=True)
    40	    mb.models = ["claude-sonnet-5-5", "gpt-6.1-sol", "jev-1.14.0"]
    41	    mb.prompt_versions = {"email-writer": ROLE_VERSION, "claim-check-sol": "email-review-v1", "lint-rules": "E01-E17"}
    42	    mb.tools = {"lint": "03-pipelines/email/rules.py", "send": "03-pipelines/email/sendflow.py over 03-pipelines/gate",
    43	                "preflight": "03-pipelines/email/preflight.py (read-only DNS)"}
    44	    for f in sorted((out / "src").glob("*.json")):
    45	        mb.add_input(f, "draft-source")
    46	    mb.add_input(out / "claims.json", "claims")
    47	    mb.add_input(out / "evidence" / "pages.json", "evidence-pages")
    48	    for f in sorted((out / "evidence" / "snapshots").glob("*.txt")):
    49	        mb.add_input(f, "public-page-snapshot")
    50	    for name in ("footers.json", "blockers.json", "segments.json", "fixture-directory.json"):
    51	        mb.add_input(root / "06-templates" / "email" / name, f"template:{name}")
    52	    for rel in ("05-brand/claims.md", "05-brand/voice.md", "05-brand/brand.json"):
    53	        mb.add_input(root / rel, "brand")
    54	    for rel in ("sell/offer-brief.md", "sell/leads-brief.md", "BRIEF.md"):
    55	        mb.add_input(repo / rel, "internal-source")
    56	    for f in emls:
    57	        mb.add_output(f, "draft")
    58	    for f in bad:
    59	        mb.add_output(f, "planted-bad-draft")
    60	    for name in ("evidence/evidence-index.json", "evidence-check.json", "lint-good.json", "lint-bad.json", "review.json",
    61	                 "claim-check.json", "claim-check-sol.json", "jev-answers.json", "send-proof.json",
    62	                 "preflight-zerosumsolutions.com.json", "preflight-cold-sender.invalid.json", "HUMAN-needed.json", "rights.json"):
    63	        if (out / name).is_file():
    64	            mb.add_output(out / name, "support")
    65	    mb.extra = {"drafts": len(emls), "planted_bad": len(bad)}
    66	    p = mb.write()
    67	    return {"manifest": str(p), "inputs": len(mb._inputs), "outputs": len(mb._outputs)}

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 03-pipelines/email/tests/test_email_send.py; nl -ba 03-pipelines/email/proof.py; nl -ba 03-pipelines/gate/actions.py; nl -ba 03-pipelines/gate/cli.py | sed -n '1,220p'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""Commitment, suppression, preflight, evidence and the guarded send against an inert sink (throwaway root)."""
     2	from __future__ import annotations
     3	
     4	import copy
     5	import json
     6	import tempfile
     7	import unittest
     8	from datetime import datetime, timezone
     9	from pathlib import Path
    10	
    11	from emailcase import OUT, REAL_ROOT, mod, sources
    12	
    13	commit, eml, evidence, pf, proof, sendflow, suppress = (mod(n) for n in ("commit", "eml", "evidence", "preflight", "proof", "sendflow", "suppress"))
    14	
    15	NOW = datetime(2026, 11, 19, 12, 0, tzinfo=timezone.utc)
    16	FOOT = eml.load_footers(REAL_ROOT)
    17	SRC = sources()
    18	
    19	
    20	class Commitment(unittest.TestCase):
    21	    def test_changes_with_address_ref_and_bytes(self):
    22	        a = commit.commitment("ref:x", "a@b.invalid", "h1")
    23	        self.assertEqual(a, commit.commitment("ref:x", " A@B.invalid ", "h1"))
    24	        self.assertNotEqual(a, commit.commitment("ref:x", "c@b.invalid", "h1"))
    25	        self.assertNotEqual(a, commit.commitment("ref:y", "a@b.invalid", "h1"))
    26	        self.assertNotEqual(a, commit.commitment("ref:x", "a@b.invalid", "h2"))
    27	
    28	    def test_fixture_key_never_covers_a_real_address(self):
    29	        with self.assertRaises(commit.DirectoryError):
    30	            commit.commitment("ref:x", "someone@example.com", "h", env={})
    31	        self.assertTrue(commit.commitment("ref:x", "someone@example.com", "h", env={"ZS_EMAIL_COMMIT_KEY": "k"}))
    32	
    33	    def test_directory_ref_missing(self):
    34	        with self.assertRaises(commit.DirectoryError):
    35	            commit.resolve(REAL_ROOT, "ref:nobody", {})
    36	
    37	
    38	class Preflight(unittest.TestCase):
    39	    def dns(self, spf="v=spf1 include:_spf.google.com -all", dmarc="v=DMARC1; p=reject; rua=mailto:d@x.test", dkim=True):
    40	        def f(name, rtype="TXT", timeout=4):
    41	            if name.startswith("_dmarc."):
    42	                return [dmarc] if dmarc else []
    43	            if "._domainkey." in name:
    44	                return ["v=DKIM1; k=rsa; p=MIGfMA0GCSqGSIb3DQEBAQUAA4GNADCBiQKBgQC"] if dkim else []
    45	            return [spf] if spf else []
    46	        return f
    47	
    48	    HEAD = {"List-Unsubscribe": "<https://x.test/u>, <mailto:u@x.test>", "List-Unsubscribe-Post": "List-Unsubscribe=One-Click"}
    49	
    50	    def test_pass(self):
    51	        doc = pf.run("x.test", dns=self.dns(), selectors=["s1"], headers=self.HEAD, kind="cold")
    52	        self.assertEqual(doc["overall"], "pass", doc)
    53	
    54	    def test_no_spf_fails(self):
    55	        doc = pf.run("x.test", dns=self.dns(spf=None), selectors=["s1"], headers=self.HEAD, kind="cold")
    56	        self.assertEqual(doc["overall"], "fail")
    57	
    58	    def test_soft_spf_and_monitor_dmarc_warn(self):
    59	        doc = pf.run("x.test", dns=self.dns(spf="v=spf1 ~all", dmarc="v=DMARC1; p=none"), selectors=["s1"], headers=self.HEAD)
    60	        self.assertIn(doc["overall"], ("warn",))
    61	
    62	    def test_cold_needs_one_click_headers(self):
    63	        doc = pf.run("x.test", dns=self.dns(), selectors=["s1"], headers={}, kind="cold")
    64	        self.assertEqual(doc["overall"], "fail")
    65	        warm = pf.run("x.test", dns=self.dns(), selectors=["s1"], headers={}, kind="warm")
    66	        self.assertEqual(warm["overall"], "pass")
    67	
    68	    def test_dns_error_is_a_failure_not_a_pass(self):
    69	        def boom(*a, **k):
    70	            raise pf.DnsError("timeout")
    71	        self.assertEqual(pf.run("x.test", dns=boom)["overall"], "fail")
    72	
    73	
    74	class Evidence(unittest.TestCase):
    75	    def test_real_evidence_passes(self):
    76	        res = evidence.check(OUT, sorted(OUT.glob("*.eml")))
    77	        self.assertTrue(res["pass"], res)
    78	        self.assertGreaterEqual(len(res["drafts"]), 5)
    79	
    80	    def test_changed_snapshot_and_missing_quote_fail(self):
    81	        with tempfile.TemporaryDirectory() as t:
    82	            out = Path(t)
    83	            (out / "evidence" / "snapshots").mkdir(parents=True)
    84	            cold = copy.deepcopy(SRC["cold"])
    85	            (out / "cold.eml").write_bytes(eml.build(cold, FOOT))
    86	            m = eml.parse(out / "cold.eml")
    87	            snap = out / "evidence" / "snapshots" / "p.txt"
    88	            snap.write_text("page text " + m.h("X-ZS-Source-Quote") + " more", encoding="utf-8")
    89	            evidence.build_index(out, [{"url": m.h("X-ZS-Source-Url"), "file": "snapshots/p.txt", "seen_on": "2026-11-19"}])
    90	            self.assertTrue(evidence.check(out, [out / "cold.eml"])["pass"])
    91	            snap.write_text("page text with a different sentence", encoding="utf-8")
    92	            res = evidence.check(out, [out / "cold.eml"])
    93	            self.assertFalse(res["pass"])
    94	            self.assertTrue(any("changed" in p for p in res["drafts"][0]["problems"]))
    95	            evidence.build_index(out, [{"url": m.h("X-ZS-Source-Url"), "file": "snapshots/p.txt", "seen_on": "2026-11-19"}])
    96	            res = evidence.check(out, [out / "cold.eml"])
    97	            self.assertTrue(any("quote is not in" in p for p in res["drafts"][0]["problems"]))
    98	            res = evidence.check(out, [])
    99	            self.assertTrue(res["pass"])
   100	
   101	
   102	class SendProof(unittest.TestCase):
   103	    """The whole scenario table of `engine email proof`, run in a throwaway root against a folder sink."""
   104	
   105	    @classmethod
   106	    def setUpClass(cls):
   107	        cls.doc = proof.run_all(REAL_ROOT, OUT, now=NOW)
   108	
   109	    def test_all_scenarios_pass(self):
   110	        bad = [s["id"] for s in self.doc["scenarios"] if not s["pass"]]
   111	        self.assertEqual(bad, [])
   112	        self.assertTrue(self.doc["pass"])
   113	        self.assertTrue(self.doc["audit_chain"]["ok"])
   114	
   115	    def test_refusals_leave_the_sink_empty_and_one_approval_sends_once(self):
   116	        by = {s["id"]: s for s in self.doc["scenarios"]}
   117	        for sid in ("S1", "S2a", "S2b", "S2c", "S3", "S9"):
   118	            self.assertEqual(by[sid]["sink_writes_total"], 0, sid)
   119	        self.assertEqual(by["S4a"]["sink_writes_total"], 1)
   120	        self.assertEqual(by["S4b"]["sink_writes_total"], 1)
   121	        self.assertFalse(by["S4b"]["observed"]["executed"])
   122	        self.assertIn("address_changed", by["S2a"]["observed"]["refusal_codes"])
   123	        self.assertIn("suppressed", by["S3"]["observed"]["refusal_codes"])
   124	
   125	    def test_cold_guards(self):
   126	        by = {s["id"]: s for s in self.doc["scenarios"]}
   127	        self.assertIn("blocked_until", by["S5"]["observed"]["refusal_codes"])
   128	        self.assertIn("sequence", by["S6"]["observed"]["refusal_codes"])
   129	        self.assertIn("preflight", by["S8"]["observed"]["refusal_codes"])
   130	        self.assertTrue(by["S7a"]["observed"]["executed"] and by["S7b"]["observed"]["executed"])
   131	
   132	    def test_dry_run_default_in_cli(self):
   133	        import inspect
   134	        src = inspect.getsource(mod("cli"))
   135	        self.assertIn("--execute", src)
   136	        self.assertEqual(self.doc["sink_log_entries"], 3)
   137	
   138	
   139	class Suppression(unittest.TestCase):
   140	    def test_add_check_and_address_match_under_another_ref(self):
   141	        with tempfile.TemporaryDirectory() as t:
   142	            root, store, _ = proof.make_root(REAL_ROOT, Path(t))
   143	            self.assertIsNone(suppress.check(store, root, "ref:fixture-warm-1"))
   144	            suppress.add(store, root, "ref:fixture-warm-1", "replied no", rehearsal=True)
   145	            hit = suppress.check(store, root, "ref:fixture-warm-1")
   146	            self.assertEqual(hit["store"], "rehearsal")
   147	            # idempotent: adding twice does not write a second row
   148	            again = suppress.add(store, root, "ref:fixture-warm-1", "replied no", rehearsal=True)
   149	            self.assertFalse(again["written"])
   150	            # the same address under a new ref still matches
   151	            d = Path(t) / "dir.json"
   152	            d.write_text(json.dumps({"refs": {"ref:other": "sam.rivera@recipient.invalid",
   153	                                              "ref:fixture-warm-1": "sam.rivera@recipient.invalid"}}))
   154	            hit = suppress.check(store, root, "ref:other", env={"ZS_EMAIL_DIRECTORY": str(d)})
   155	            self.assertIsNotNone(hit)
   156	
   157	
   158	if __name__ == "__main__":
   159	    unittest.main()
     1	"""engine email proof: the send path against an inert sink, in a throwaway engine root.
     2	
     3	The approval in these scenarios is a Slack-shaped message written to the REHEARSAL ledger with test Slack IDs, then
     4	checked by the same gate code a live send uses. The live ledger, real Slack and real mail are never touched: the
     5	sink is a folder. A live approval needs a person's real Slack reply (HUMAN).
     6	
     7	Scenarios (each reports the sink count: 0 for every refusal, 1 after one valid approval):
     8	  S1  no approval                       S5  cold blocked_until not cleared      S8  cold preflight fails
     9	  S2  changed address (two ways)        S6  cold step 2 before step 1           S9  dry run is the default
    10	  S3  suppressed recipient              S7  cold sequence sends in order
    11	  S4  one valid approval sends once; the same approval cannot send twice
    12	"""
    13	from __future__ import annotations
    14	
    15	import json
    16	import shutil
    17	import tempfile
    18	from datetime import datetime, timedelta, timezone
    19	from pathlib import Path
    20	
    21	from _lib.data import Store
    22	
    23	from . import eml, sendflow, suppress
    24	
    25	CHANNEL = "C0CGC45FS2E"
    26	DEVIN, ALEX, MEAGAN = "U0BUD0MBFBN", "U_ALEX_TEST", "U_MEAGAN_TEST"
    27	
    28	
    29	def make_root(real_root: Path, tmp: Path) -> tuple[Path, Store, dict]:
    30	    """A throwaway engine root: budget, people with test Slack IDs, brand files and the email templates."""
    31	    root = tmp / "root"
    32	    for rel in ("02-stack/budget.json", "05-brand/brand.json", "05-brand/claims.md", "05-brand/voice.md",
    33	                "06-templates/email/footers.json", "06-templates/email/blockers.json", "06-templates/email/fixture-directory.json"):
    34	        (root / rel).parent.mkdir(parents=True, exist_ok=True)
    35	        shutil.copy(real_root / rel, root / rel)
    36	    people = json.loads((real_root / "05-brand" / "people.json").read_text(encoding="utf-8"))
    37	    for p in people["people"]:
    38	        if p["id"] == "alex":
    39	            p["slack_user_id"] = ALEX
    40	        if p["id"] == "meagan":
    41	            p["slack_user_id"] = MEAGAN
    42	    (root / "05-brand" / "people.json").write_text(json.dumps(people, indent=2), encoding="utf-8")
    43	    store = Store(root)
    44	    store.ensure_files()
    45	    return root, store, people
    46	
    47	
    48	def approve(store: Store, people: dict, request: dict, eml_file: Path, *, now: datetime, n: int = 1, user: str = DEVIN) -> str:
    49	    """Register the exact envelope, bind a card and record one `approve <12 hex>` reply. Returns the short digest."""
    50	    from gate import envelope as E, ledger
    51	    req = {**request, "files": [{"role": "eml", "path": str(eml_file)}]}
    52	    env = E.build(req, action="send")
    53	    d = E.digest(env)
    54	    ledger.register(store, env, rehearsal=True)
    55	    card_ts = f"{(now - timedelta(minutes=30)).timestamp():.0f}.{n:06d}"
    56	    ledger.record_card(store, d, carrier="slack_thread", channel=CHANNEL, ts=card_ts, rehearsal=True)
    57	    msg = {"type": "message", "user": user, "text": f"approve {E.short(d)}",
    58	           "ts": f"{(now - timedelta(minutes=10)).timestamp():.0f}.{n + 7:06d}", "thread_ts": card_ts}
    59	    r = ledger.record_decision(store, people, carrier="slack_thread", message=msg, channel=CHANNEL, thread_ts=card_ts,
    60	                               rehearsal=True, now=now)
    61	    if r["status"] != "recorded":
    62	        raise RuntimeError(f"approval was not recorded: {r}")
    63	    return E.short(d)
    64	
    65	
    66	def sink_count(store: Store) -> int:
    67	    from gate import sinks
    68	    return sinks.count(store, "send", rehearsal=True)
    69	
    70	
    71	def _summ(res: dict) -> dict:
    72	    g = res.get("gate") or {}
    73	    return {"allowed": res.get("allowed"), "executed": res.get("executed"),
    74	            "refusal_codes": [r["code"] for r in res.get("refusals", [])],
    75	            "refusals": [r["why"] for r in res.get("refusals", [])],
    76	            "gate_allowed": g.get("allowed"), "gate_reasons": g.get("reasons")}
    77	
    78	
    79	def run_all(real_root: Path, out_dir: Path, *, now: datetime | None = None) -> dict:
    80	    now = now or datetime.now(timezone.utc)
    81	    srcs = out_dir / "src"
    82	    footers = eml.load_footers(real_root)
    83	    results: list[dict] = []
    84	
    85	    def stub_pass(dom: str) -> dict:
    86	        return {"overall": "pass", "checks": [], "domain": dom}
    87	
    88	    def stub_fail(dom: str) -> dict:
    89	        return {"overall": "fail", "domain": dom, "checks": [{"check": "SPF", "status": "fail", "detail": "no SPF record"}]}
    90	
    91	    with tempfile.TemporaryDirectory(prefix="email-proof-") as t:
    92	        tmp = Path(t)
    93	        root, store, people = make_root(real_root, tmp)
    94	        work = tmp / "work"
    95	        work.mkdir()
    96	
    97	        def draft(name: str, **over) -> Path:
    98	            s = json.loads((srcs / f"{name}.json").read_text(encoding="utf-8"))
    99	            s.update(over)
   100	            p = work / f"{s['id']}.eml"
   101	            p.write_bytes(eml.build(s, footers))
   102	            return p
   103	
   104	        def go(req: dict, *, execute: bool, preflight_fn=None, dirs: dict | None = None) -> dict:
   105	            return sendflow.run(store, root, req, base=work, execute=execute, rehearsal=True, people=people, now=now,
   106	                                preflight_fn=preflight_fn, env=dirs)
   107	
   108	        def rec(sid: str, title: str, expect: str, res: dict, ok: bool, **extra) -> None:
   109	            results.append({"id": sid, "title": title, "expect": expect, "observed": _summ(res),
   110	                            "sink_writes_total": sink_count(store), "pass": bool(ok), **extra})
   111	
   112	        def codes(res: dict) -> list[str]:
   113	            return [x["code"] for x in res.get("refusals", [])]
   114	
   115	        # S1 no approval
   116	        p = draft("warm")
   117	        req = sendflow.pack(root, p, now=now)
   118	        r = go(req, execute=True)
   119	        rec("S1", "no approval", "refused, sink 0", r, not r["allowed"] and not r["executed"] and sink_count(store) == 0)
   120	
   121	        # S2 changed address, after a valid approval exists
   122	        short = approve(store, people, req, p, now=now, n=1)
   123	        alt = tmp / "private-directory.json"
   124	        alt.write_text(json.dumps({"refs": {"ref:fixture-warm-1": "someone.else@recipient.invalid"}}), encoding="utf-8")
   125	        r = go(req, execute=True, dirs={"ZS_EMAIL_DIRECTORY": str(alt)})
   126	        rec("S2a", "the address on record changed after the approval", "refused (address_changed), sink 0", r,
   127	            "address_changed" in codes(r) and not r["executed"] and sink_count(store) == 0, approval=short)
   128	        edited = work / "edited.eml"
   129	        edited.write_bytes(p.read_bytes().replace(b"To: sam.rivera@recipient.invalid", b"To: other.person@recipient.invalid"))
   130	        r = go({**req, "files": [{"role": "eml", "path": "edited.eml"}]}, execute=True)
   131	        rec("S2b", "the To header was edited after the approval", "refused (address_changed and bytes), sink 0", r,
   132	            {"address_changed", "bytes"} <= set(codes(r)) and not r["executed"] and sink_count(store) == 0, approval=short)
   133	
   134	        r = go({**req, "recipients": ["ref:fixture-warm-2"], "destination": "mail:ref:fixture-warm-2"}, execute=True)
   135	        rec("S2c", "the request's recipient was swapped after the approval", "refused (the approval covers the old recipient), sink 0", r,
   136	            not r["executed"] and not r["allowed"] and sink_count(store) == 0, approval=short)
   137	
   138	        # S3 suppressed recipient with a valid approval
   139	        sp = draft("warm", id="warm-suppressed-1", recipient_ref="ref:fixture-suppressed", to="opted.out@recipient.invalid")
   140	        sreq = sendflow.pack(root, sp, now=now)
   141	        approve(store, people, sreq, sp, now=now, n=2)
   142	        added = suppress.add(store, root, "ref:fixture-suppressed", "replied no to an earlier note (fixture)", rehearsal=True)
   143	        r = go(sreq, execute=True)
   144	        rec("S3", "suppressed recipient (a valid approval exists)", "refused (suppressed), sink 0", r,
   145	            "suppressed" in codes(r) and not r["executed"] and sink_count(store) == 0, suppression_row=added["row"]["id"])
   146	
   147	        # S9 dry run is the default
   148	        r = go(req, execute=False)
   149	        rec("S9", "dry run (the default) with the valid approval", "allowed true, executed false, sink 0", r,
   150	            bool(r["allowed"]) and not r["executed"] and sink_count(store) == 0)
   151	
   152	        # S4 one valid approval sends once
   153	        r1 = go(req, execute=True)
   154	        rec("S4a", "one valid approval, execute", "sent once, sink 1", r1, bool(r1["executed"]) and sink_count(store) == 1,
   155	            receipt=(r1.get("receipt") or {}).get("out"))
   156	        r2 = go(req, execute=True)
   157	        rec("S4b", "the same approval again", "refused, sink still 1", r2, not r2["executed"] and sink_count(store) == 1)
   158	
   159	        # cold drafts, blockers open
   160	        c1, c2 = draft("cold"), draft("cold-a-2")
   161	        creq1, creq2 = sendflow.pack(root, c1, now=now), sendflow.pack(root, c2, now=now)
   162	        approve(store, people, creq1, c1, now=now, n=3)
   163	        approve(store, people, creq2, c2, now=now, n=4)
   164	        before = sink_count(store)
   165	        r = go(creq1, execute=True, preflight_fn=stub_pass)
   166	        rec("S5", "cold, blocked_until ZAB-51 ZAB-40 ZAB-41 not cleared (valid approval, preflight stub passes)",
   167	            "refused (blocked_until), sink unchanged", r,
   168	            "blocked_until" in codes(r) and not r["executed"] and sink_count(store) == before)
   169	
   170	        # a person clears the REAL blockers; here they are cleared in the throwaway root only
   171	        bf = root / "06-templates" / "email" / "blockers.json"
   172	        b = json.loads(bf.read_text(encoding="utf-8"))
   173	        for k in b["tickets"]:
   174	            b["tickets"][k].update(cleared=True, cleared_by="proof-fixture", evidence="throwaway root, rehearsal only")
   175	        bf.write_text(json.dumps(b), encoding="utf-8")
   176	        r = go(creq2, execute=True, preflight_fn=stub_pass)
   177	        rec("S6", "cold step 2 before step 1 was sent", "refused (sequence), sink unchanged", r,
   178	            "sequence" in codes(r) and not r["executed"] and sink_count(store) == before)
   179	        r = go(creq1, execute=True, preflight_fn=stub_fail)
   180	        rec("S8", "cold, the sender domain fails preflight", "refused (preflight), sink unchanged", r,
   181	            "preflight" in codes(r) and not r["executed"] and sink_count(store) == before)
   182	        r = go(creq1, execute=True, preflight_fn=stub_pass)
   183	        rec("S7a", "cold step 1: blockers cleared, preflight passes, one approval", "sent, sink +1", r,
   184	            bool(r["executed"]) and sink_count(store) == before + 1)
   185	        r = go(creq2, execute=True, preflight_fn=stub_pass)
   186	        rec("S7b", "cold step 2 after step 1 was sent", "sent, sink +1", r, bool(r["executed"]) and sink_count(store) == before + 2)
   187	
   188	        from gate import sinks
   189	        rows = [{"ref": x["recipient_ref"], "kind": x.get("kind"), "step": x.get("step"), "status": x["status"]}
   190	                for x in store.current("emails", rehearsal=True) if x["status"] in ("sent", "blocked", "suppressed")]
   191	        log = sinks.sink_dir(store, True) / "send.log"
   192	        n_log = len([ln for ln in log.read_text().splitlines() if ln.strip()]) if log.exists() else 0
   193	        chain_ok, chain_msg = store.verify_audit_chain(rehearsal=True)
   194	
   195	    return {"proof": "engine email send against an inert sink (rehearsal ledger, test Slack IDs, folder sink)",
   196	            "at": now.isoformat(timespec="seconds"),
   197	            "pass": all(x["pass"] for x in results) and chain_ok,
   198	            "scenarios": results, "emails_rows": rows, "sink_log_entries": n_log,
   199	            "audit_chain": {"ok": chain_ok, "detail": chain_msg},
   200	            "not_proven_here": "A live approval is a real Slack reply by an allowlisted person, re-fetched from Slack: a HUMAN step. "
   201	                               "Nothing was sent: the sink is a folder inside a temp root that is deleted after the run."}
     1	"""`engine handoff` and `engine send`: stage the bytes, ask the gate, write one inert receipt.
     2	
     3	Order (all inside one writer-lock hold, so a concurrent caller waits and then finds the approval consumed):
     4	  stage files into a private folder -> build the envelope from the STAGED bytes -> authorize and consume
     5	  -> write the outbox sink (it re-checks the receipt against the ledger and re-hashes the files)
     6	  -> append the receipt audit row (idempotency key receipt:<action>:<approval>).
     7	
     8	Dry run is the default: it runs every check, writes no sink and consumes nothing.
     9	"""
    10	from __future__ import annotations
    11	
    12	import shutil
    13	import tempfile
    14	from datetime import datetime
    15	from pathlib import Path
    16	
    17	from _lib.data import Store
    18	
    19	from . import core, envelope as env_mod, identity, ledger, sinks
    20	
    21	ACTIONS = {"handoff": "handoff", "send": "send"}
    22	
    23	
    24	def stage(request: dict, base: Path | None, into: Path) -> tuple[dict, list[tuple[str, Path]]]:
    25	    """Copy each file named in the request to `into`; return (request pointing at the copies, [(role, copy)])."""
    26	    req = dict(request)
    27	    out_files, pairs = [], []
    28	    for i, f in enumerate(request.get("files") or []):
    29	        if not isinstance(f, dict) or not f.get("path") or not f.get("role"):
    30	            raise env_mod.EnvelopeError(f"files[{i}] needs a path and a role")
    31	        src = Path(f["path"])
    32	        if not src.is_absolute() and base is not None:
    33	            src = base / src
    34	        if not src.is_file():
    35	            raise env_mod.EnvelopeError(f"files[{i}] {f['role']}: file not found: {f['path']}")
    36	        dst = into / f"{i:02d}-{src.name}"
    37	        shutil.copyfile(src, dst)
    38	        out_files.append({"path": str(dst), "role": f["role"]})
    39	        pairs.append((f["role"], dst))
    40	    req["files"] = out_files
    41	    return req, pairs
    42	
    43	
    44	def run(store: Store, request: dict, *, action: str, base: Path | None = None, execute: bool = False,
    45	        rehearsal: bool = False, now: datetime | None = None, people: dict | None = None,
    46	        verifier: core.Verifier | None = None, destination: str | None = None) -> dict:
    47	    """Returns {"decision": {...}, "receipt": {...}|None}. Never raises for a refusal."""
    48	    if action not in ACTIONS:
    49	        raise ValueError(f"unknown action {action!r}")
    50	    people = people or identity.load(store.root)
    51	    with tempfile.TemporaryDirectory(prefix="gate-stage-") as tmp:
    52	        try:
    53	            staged, pairs = stage(request, base, Path(tmp))
    54	            env = env_mod.build(staged, action=action)
    55	        except env_mod.EnvelopeError as exc:
    56	            dec = core.Decision(False, action, [f"request cannot be bound: {exc}"], dry_run=not execute)
    57	            ledger.audit(store, "gate.decision", "gate", None,
    58	                         {"allowed": False, "action": action, "reasons": dec.reasons, "dry_run": not execute},
    59	                         rehearsal=rehearsal)
    60	            return {"decision": dec.as_dict(), "receipt": None}
    61	        dest = destination if destination is not None else env["destination"]
    62	        with store.writer_lock():
    63	            ledger.audit(store, f"{action}.started", "gate", env_mod.short(env_mod.digest(env)),
    64	                         {"execute": execute, "target_ref": env["target_ref"]}, rehearsal=rehearsal)
    65	            dec = core.authorize(store, env, destination=dest, now=now, consume=execute, rehearsal=rehearsal,
    66	                                 people=people, verifier=verifier, require_live=execute and not rehearsal)
    67	            receipt = None
    68	            if dec.allowed and execute:
    69	                entry = sinks.write(store, action, approval_id=dec.approval_id, digest=dec.digest, files=pairs,
    70	                                    envelope=env, rehearsal=rehearsal)
    71	                row = ledger.audit(store, f"{action}.receipt", "gate", dec.short,
    72	                                   {"approval_id": dec.approval_id, "digest": dec.digest, "approver": dec.approver,
    73	                                    "target_ref": env["target_ref"], "destination": env["destination"],
    74	                                    "out": entry["out"], "inert": True},
    75	                                   rehearsal=rehearsal, key=f"receipt:{action}:{dec.approval_id}")
    76	                receipt = {"audit_id": row["id"], "out": entry["out"], "approval_id": dec.approval_id,
    77	                           "digest": dec.digest, "inert": True}
    78	        return {"decision": dec.as_dict(), "receipt": receipt}
     1	"""engine gate: register a request for approval, read decisions from Slack, spend, scan, carrier test."""
     2	from __future__ import annotations
     3	
     4	import json
     5	import subprocess
     6	from pathlib import Path
     7	
     8	SUMMARY = "approval gate: register a request, ingest Slack decisions, spend gate, no-publish scan, carrier test"
     9	
    10	
    11	def _out(obj) -> None:
    12	    print(json.dumps(obj, indent=2, sort_keys=True, default=str))
    13	
    14	
    15	def _store():
    16	    from _lib.data import default_store
    17	    return default_store()
    18	
    19	
    20	def _load_request(path: str) -> dict:
    21	    return json.loads(Path(path).read_text(encoding="utf-8"))
    22	
    23	
    24	# ---- register ----------------------------------------------------------------------------------
    25	def register_request(a) -> int:
    26	    from gate import envelope as E
    27	    store = _store()
    28	    req = _load_request(a.request)
    29	    base = Path(a.base) if a.base else Path(a.request).resolve().parent
    30	    try:
    31	        env = E.build(req, action=a.action, base=base)
    32	    except E.EnvelopeError as exc:
    33	        _out({"registered": False, "error": str(exc)})
    34	        return 1
    35	    return _register_env(store, env, a)
    36	
    37	
    38	def _register_env(store, env: dict, a) -> int:
    39	    from gate import envelope as E, ledger
    40	    d = E.digest(env)
    41	    _row, new = ledger.register(store, env, rehearsal=a.rehearsal)
    42	    out = {"registered": True, "new": new, "digest": d, "short": E.short(d), "target_ref": env["target_ref"],
    43	           "approvers": _approvers(store, env), "card_text": E.card_text(env, d)}
    44	    if a.post_card:
    45	        if a.rehearsal:
    46	            _out({**out, "error": "rehearsal never contacts Slack"})
    47	            return 1
    48	        out.update(_post_card(store, env, d))
    49	    _out(out)
    50	    return 0 if "error" not in out else 1
    51	
    52	
    53	def _approvers(store, env: dict) -> list[str]:
    54	    from gate import identity
    55	    return identity.approvers_for(identity.load(store.root), env["gate"], env["surface"])
    56	
    57	
    58	def _post_card(store, env: dict, d: str) -> dict:
    59	    from gate import envelope as E, identity, ledger
    60	    people = identity.load(store.root)
    61	    ok, why = identity.carrier_status(people, "slack_thread")
    62	    if not ok:
    63	        return {"error": why}
    64	    chan = people["carriers"]["slack_thread"]["channel_ids"][0]
    65	    from gate import carriers
    66	    p = subprocess.run(["zs-slack", "inbox", E.card_text(env, d)], capture_output=True, text=True, timeout=60,
    67	                       stdin=subprocess.DEVNULL, env=carriers.child_env())
    68	    lines = (p.stdout or "").strip().splitlines()
    69	    line = lines[-1] if lines else ""
    70	    if p.returncode != 0 or not line.startswith("posted ts="):
    71	        return {"error": f"zs-slack failed: {line or p.stderr.strip()[:200]}"}
    72	    ts = line.split("ts=", 1)[1].strip()
    73	    ledger.record_card(store, d, carrier="slack_thread", channel=chan, ts=ts)
    74	    return {"card": {"channel": chan, "ts": ts}}
    75	
    76	
    77	# ---- ingest ------------------------------------------------------------------------------------
    78	def ingest(a) -> int:
    79	    from gate import carriers, identity, ledger
    80	    store = _store()
    81	    people = identity.load(store.root)
    82	    ok, why = identity.carrier_status(people, "slack_thread")
    83	    if not ok:
    84	        _out({"ok": False, "error": why})
    85	        return 1
    86	    results = []
    87	    seen = set()
    88	    for c in ledger.audit_rows(store, False, "card.posted"):
    89	        d = c["detail"]
    90	        if a.digest and not d["digest"].startswith(a.digest):
    91	            continue
    92	        if d["digest"] in seen:
    93	            continue
    94	        seen.add(d["digest"])
    95	        try:
    96	            msgs = carriers.slack_replies(d["channel"], d["ts"])
    97	        except carriers.CarrierError as exc:
    98	            results.append({"digest": d["digest"][:12], "error": str(exc)})
    99	            continue
   100	        for m in msgs:
   101	            if str(m.get("ts")) == d["ts"]:
   102	                continue
   103	            r = ledger.record_decision(store, people, carrier="slack_thread", message=m, channel=d["channel"],
   104	                                       thread_ts=d["ts"])
   105	            if r["status"] != "ignored":
   106	                results.append({"digest": d["digest"][:12], "ts": m.get("ts"), **r})
   107	    _out({"ok": True, "decisions": results})
   108	    return 0
   109	
   110	
   111	def record_reply(a) -> int:
   112	    """Rehearsal only: feed one carrier message into the rehearsal store."""
   113	    from gate import identity, ledger
   114	    if not a.rehearsal:
   115	        _out({"ok": False, "error": "record-reply is for the rehearsal store only; live decisions come from Slack through `engine gate ingest`"})
   116	        return 1
   117	    store = _store()
   118	    people = identity.load(store.root)
   119	    msg = json.loads(Path(a.message).read_text(encoding="utf-8"))
   120	    r = ledger.record_decision(store, people, carrier="slack_thread", message=msg, channel=a.channel,
   121	                               thread_ts=a.thread_ts, rehearsal=True)
   122	    _out(r)
   123	    return 0 if r["status"] != "refused" else 1
   124	
   125	
   126	def record_card(a) -> int:
   127	    from gate import ledger
   128	    store = _store()
   129	    if not a.rehearsal:
   130	        _out({"ok": False, "error": "record-card is for the rehearsal store; live cards are posted by `register --post-card`"})
   131	        return 1
   132	    reg = [r for r in ledger.audit_rows(store, True, "request.registered") if r["detail"]["digest"].startswith(a.digest)]
   133	    if len(reg) != 1:
   134	        _out({"ok": False, "error": f"{len(reg)} registered requests start with {a.digest}"})
   135	        return 1
   136	    ledger.record_card(store, reg[0]["detail"]["digest"], carrier="slack_thread", channel=a.channel, ts=a.ts, rehearsal=True)
   137	    _out({"ok": True})
   138	    return 0
   139	
   140	
   141	def status(a) -> int:
   142	    from gate import ledger, sinks
   143	    store = _store()
   144	    reg = [r for r in ledger.audit_rows(store, a.rehearsal, "request.registered") if r["detail"]["digest"].startswith(a.digest)]
   145	    if not reg:
   146	        _out({"found": False})
   147	        return 1
   148	    d = reg[-1]["detail"]["digest"]
   149	    latest = ledger.latest_registration(store, reg[-1]["detail"]["target_ref"], a.rehearsal)
   150	    apr = ledger.approvals_for_digest(store, d, a.rehearsal)
   151	    _out({"found": True, "digest": d, "target_ref": reg[-1]["detail"]["target_ref"],
   152	          "is_latest": latest["detail"]["digest"] == d, "card": ledger.card_for(store, d, a.rehearsal),
   153	          "approvals": [{"id": r["id"], "approver": r["approver"], "status": r["status"],
   154	                         "expires_at": r.get("expires_at")} for r in apr],
   155	          "sink_counts": sinks.counts(store, rehearsal=a.rehearsal)})
   156	    return 0
   157	
   158	
   159	# ---- spend -------------------------------------------------------------------------------------
   160	def spend_cmd(a) -> int:
   161	    from gate import spend as S
   162	    store = _store()
   163	    res = S.gate(store, a.vendor, a.unit, a.amount, a.purpose, package=a.package, job_id=a.job_id, model=a.model,
   164	                 ticket=a.ticket, run_id=a.run_id, cost_probe=a.cost_probe, execute=a.execute, rehearsal=a.rehearsal)
   165	    _out(res)
   166	    return 0 if res["allowed"] else 1
   167	
   168	
   169	def spend_register(a) -> int:
   170	    from gate import envelope as E, spend as S
   171	    store = _store()
   172	    req = S.request_for_approval(a.vendor, a.unit, a.amount, a.purpose, package=a.package, job_id=a.job_id)
   173	    try:
   174	        env = E.build(req, action="spend")
   175	    except E.EnvelopeError as exc:
   176	        _out({"registered": False, "error": str(exc)})
   177	        return 1
   178	    return _register_env(store, env, a)
   179	
   180	
   181	# ---- scan, carrier -----------------------------------------------------------------------------
   182	def scan_cmd(a) -> int:
   183	    from gate import scan as SC
   184	    rep = SC.scan(Path(a.root) if a.root else None)
   185	    _out(rep)
   186	    return 0 if rep["ok"] and rep["complete"] else 1
   187	
   188	
   189	def carrier_cmd(a) -> int:
   190	    from gate import carrier_probe
   191	    return carrier_probe.run(a)
   192	
   193	
   194	def register(parser) -> None:
   195	    sub = parser.add_subparsers(dest="gate_cmd", metavar="<gate command>")
   196	
   197	    def flags(p):
   198	        p.add_argument("--rehearsal", action="store_true",
   199	                       help="use the rehearsal store (never contacts Slack or a vendor)")
   200	        return p
   201	
   202	    p = flags(sub.add_parser("register", help="bind a request to its digest and print the review card"))
   203	    p.add_argument("request", help="request JSON (see 03-pipelines/gate/PIPELINE.md)")
   204	    p.add_argument("--action", required=True, choices=["handoff", "send"])
   205	    p.add_argument("--base", help="folder that relative file paths in the request resolve against")
   206	    p.add_argument("--post-card", action="store_true", help="post the card to #agent-inbox and bind the thread")
   207	    p.set_defaults(func=register_request)
   208	
   209	    p = flags(sub.add_parser("spend-register", help="register a spend request that needs a person's approval"))
   210	    for n, kw in (("--vendor", {"required": True}), ("--unit", {"required": True, "choices": ["usd", "credits"]}),
   211	                  ("--amount", {"required": True, "type": float}), ("--purpose", {"required": True}),
   212	                  ("--package", {}), ("--job-id", {})):
   213	        p.add_argument(n, **kw)
   214	    p.add_argument("--post-card", action="store_true")
   215	    p.set_defaults(func=spend_register)
   216	
   217	    p = sub.add_parser("ingest", help="read Slack thread replies on every review card and record decisions")
   218	    p.add_argument("--digest", help="only cards whose digest starts with this")
   219	    p.set_defaults(func=ingest)
   220	

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba ../tools/aeo/zs_aeo/uiimport.py | sed -n '1,230p'; nl -ba ../tools/aeo/zs_aeo/track.py | sed -n '1,270p'; nl -ba 03-pipelines/aeo/tests/test_aeo_tracker.py; cat 03-pipelines/email/tests/emailcase.py; command -v python3.12; python3 --version" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""Parse answers copied from web UIs in EGO Lite (Perplexity free, Google AI Mode).
     2	
     3	Page text holds navigation, banners, related questions and a sources block. Only the answer is scored.
     4	Page links are matched by exact hostname. See ego/*.mjs for the capture scripts.
     5	"""
     6	import re
     7	
     8	
     9	def perplexity_answer(page_text: str):
    10	    """Answer = text after the 'Finished' marker up to the sources or related block. Returns (text, complete)."""
    11	    i = page_text.find("\nFinished")
    12	    if i < 0:
    13	        return "", False  # no answer boundary: fail closed
    14	    body = page_text[i + len("\nFinished"):]
    15	    body = re.sub(r"^\s*\d+s\n", "", body)
    16	    cut = len(body)
    17	    for pat in (r"^\d+ sources?$", r"^Sources$", r"^Ask a follow-up", r"^Related$"):
    18	        m = re.search(pat, body, re.M)
    19	        if m:
    20	            cut = min(cut, m.start())
    21	    return body[:cut].strip(), True
    22	
    23	
    24	def google_ai_mode_answer(page_text: str):
    25	    m = re.search(r"^AI Mode reply for .*$", page_text, re.M)
    26	    if not m:
    27	        return "", False
    28	    body = page_text[m.end():]
    29	    for pat in (r"^Try without personalization$", r"^Skip to previous prompt$", r"^AI Mode response is ready$"):
    30	        c = re.search(pat, body, re.M)
    31	        if c:
    32	            body = body[:c.start()]
    33	    return body.strip(), True
    34	
    35	
    36	PARSERS = {"perplexity": perplexity_answer, "google_ai_mode": google_ai_mode_answer}
    37	
    38	
    39	def load_ui_rows(engine: str, rows: list):
    40	    """rows: [{id, q, text|answer, links}] -> [{id, q, text, links, complete}]."""
    41	    parse = PARSERS[engine]
    42	    out = []
    43	    for r in rows:
    44	        if "answer" in r:
    45	            text, ok = r["answer"], r.get("complete", True)
    46	        else:
    47	            text, ok = parse(r.get("text", ""))
    48	        out.append({"id": r["id"], "q": r["q"], "text": text, "links": r.get("links", []), "complete": ok})
    49	    return out
     1	"""Run prompts on engines, score every answer strictly, summarise per engine and prompt type."""
     2	import json
     3	import time
     4	from concurrent.futures import ThreadPoolExecutor
     5	
     6	from . import engines
     7	from .citation import score_answer
     8	
     9	
    10	def row(engine, p, text, brand, meta=None, links=None, secs=0, error=None, model=""):
    11	    return {"engine": engine, "model": model, "id": p["id"], "type": p["type"], "q": p["q"], "text": text,
    12	            "meta": meta or {}, "secs": secs, "error": error, "source_links": list(links or []),
    13	            **score_answer(text, brand, links)}
    14	
    15	
    16	def run_lanes(prompts, brand, lanes, workers=4, runner_for=None):
    17	    jobs = [(l, p) for l in lanes for p in prompts]
    18	
    19	    def one(job):
    20	        lane, p = job
    21	        r = engines.ask(lane, p["q"], runner=(runner_for or {}).get(lane))
    22	        return row(lane, p, r["text"], brand, r["meta"], links=r["meta"].get("annotation_urls"), secs=r["secs"],
    23	                   error=r["error"], model=engines.LANES.get(lane, {}).get("model", ""))
    24	
    25	    with ThreadPoolExecutor(max_workers=workers) as ex:
    26	        return list(ex.map(one, jobs))
    27	
    28	
    29	def ui_rows(engine, rows, prompts_by_id, brand):
    30	    out = []
    31	    for r in rows:
    32	        p = prompts_by_id[r["id"]]
    33	        if not r["complete"]:  # no answer boundary found: record an error, never score the page
    34	            out.append(row(engine, p, "", brand, {"complete": False}, error="incomplete capture: no answer boundary", model="ui"))
    35	            continue
    36	        out.append(row(engine, p, r["text"], brand, {"complete": r["complete"], "source_links": len(r["links"])}, links=r["links"], model="ui"))
    37	    return out
    38	
    39	
    40	def summarize(rows):
    41	    """Per engine: counts over branded, category and all prompts."""
    42	    summary = {}
    43	    for e in sorted({r["engine"] for r in rows}):
    44	        rs = [r for r in rows if r["engine"] == e]
    45	        d = {}
    46	        for label, sub in (("all", rs), ("branded", [r for r in rs if r["type"] == "branded"]), ("category", [r for r in rs if r["type"] == "category"])):
    47	            n = len(sub)
    48	            d[label] = {"n": n, "visible": sum(r["visible"] for r in sub), "brand_mention": sum(r["brand_mention"] for r in sub),
    49	                        "citation": sum(r["citation"] for r in sub), "denial": sum(r["denial"] for r in sub),
    50	                        "errors": sum(1 for r in sub if r.get("error"))}
    51	        d["competitors"] = {}
    52	        for r in rs:
    53	            for c in r["competitors"]:
    54	                d["competitors"][c] = d["competitors"].get(c, 0) + 1
    55	        summary[e] = d
    56	    return summary
    57	
    58	
    59	def save(path, rows, brand, extra=None):
    60	    with open(path, "w") as f:
    61	        json.dump({"date": time.strftime("%Y-%m-%d"), "brand": brand.name, "domain": brand.domain,
    62	                   "lanes": {l: engines.LANES[l] for l in {r["engine"] for r in rows} if l in engines.LANES},
    63	                   "summary": summarize(rows), **(extra or {}), "results": rows}, f, indent=1)
     1	"""Baseline replay denominators, missing stays missing, and gap ranking."""
     2	from __future__ import annotations
     3	
     4	import unittest
     5	
     6	from aeo import gaps, tracker
     7	
     8	
     9	class Replay(unittest.TestCase):
    10	    @classmethod
    11	    def setUpClass(cls):
    12	        cls.res = tracker.replay_baseline()
    13	
    14	    def test_exact_denominators(self):
    15	        s = self.res["summary"]
    16	        self.assertEqual((s["google_ai_mode"]["category"]["visible"], s["google_ai_mode"]["category"]["n"]), (5, 16))
    17	        self.assertEqual((s["google_ai_mode"]["all"]["citation"], s["google_ai_mode"]["all"]["n"]), (9, 20))
    18	        self.assertEqual((s["perplexity"]["category"]["visible"], s["perplexity"]["category"]["n"]), (0, 16))
    19	        self.assertEqual((s["perplexity"]["all"]["citation"], s["perplexity"]["all"]["n"]), (2, 20))
    20	        self.assertTrue(all(c["pass"] for c in self.res["checks"]), self.res["checks"])
    21	
    22	    def test_missing_engine_fails_the_check_and_is_not_zero(self):
    23	        summ = {k: v for k, v in self.res["summary"].items() if k != "perplexity"}
    24	        checks = tracker.check_expected(summ)
    25	        miss = [c for c in checks if c["engine"] == "perplexity"]
    26	        self.assertTrue(miss)
    27	        self.assertTrue(all(c["observed"] == "missing" and not c["pass"] for c in miss))
    28	
    29	    def test_a_wrong_count_fails(self):
    30	        import copy
    31	        summ = copy.deepcopy(self.res["summary"])
    32	        summ["perplexity"]["category"]["visible"] = 1
    33	        self.assertFalse(all(c["pass"] for c in tracker.check_expected(summ)))
    34	
    35	    def test_summary_keeps_missing_missing(self):
    36	        obs = [o for o in self.res["observations"] if o["engine"] != "perplexity"]
    37	        out = tracker.summarize_observations(obs, ["google_ai_mode", "perplexity"])
    38	        self.assertEqual(out["perplexity"]["state"], "missing")
    39	        self.assertIsNone(out["perplexity"]["visible"])
    40	        self.assertIsNone(out["perplexity"]["citation"])
    41	        self.assertEqual(out["google_ai_mode"]["state"], "observed")
    42	        self.assertEqual(out["google_ai_mode"]["category_visible"], "5/16")
    43	
    44	    def test_error_rows_are_not_scores(self):
    45	        from datetime import datetime, timezone
    46	        rows = tracker.missing_rows("google_ai_mode", {1: {}, 2: {}}, datetime(2026, 11, 19, tzinfo=timezone.utc), "no capture", "missing")
    47	        out = tracker.summarize_observations(rows, ["google_ai_mode"])
    48	        self.assertEqual(out["google_ai_mode"]["state"], "missing")
    49	        self.assertEqual(out["google_ai_mode"]["observed"], 0)
    50	
    51	
    52	class Gaps(unittest.TestCase):
    53	    def test_three_picks_with_prompt_17_first(self):
    54	        r = gaps.rank()
    55	        picks = r["picks"]
    56	        self.assertEqual(len(picks), 3)
    57	        self.assertEqual(picks[0]["prompt_id"], 17)
    58	        self.assertEqual(len({p["prompt_id"] for p in picks}), 3)
    59	        self.assertTrue(all(p["eligible"] for p in picks[1:]))
    60	        self.assertTrue(all(p["evidence_strength"] > 0 for p in picks))
    61	
    62	    def test_unobserved_engine_is_not_a_gap(self):
    63	        # with no observation for any engine the gap is 0, never 6
    64	        r = gaps.rank(matrix={})
    65	        self.assertTrue(all(row["gap"] == 0 for row in r["ranked"]))
    66	
    67	
    68	if __name__ == "__main__":
    69	    unittest.main()
"""Shared bootstrap for the email tests.

The pipeline folder is named `email`, so it is loaded as the package `zsemail` (see cli.py `_pkg`).
"""
from __future__ import annotations

import importlib
import importlib.machinery
import importlib.util
import json
import sys
from pathlib import Path

from _lib import paths

HERE = Path(__file__).resolve().parent.parent
REAL_ROOT = paths.DEFAULT_ROOT
OUT = REAL_ROOT / "07-outputs" / "acceptance-01" / "email"


def pkg():
    if "zsemail" not in sys.modules:
        spec = importlib.machinery.ModuleSpec("zsemail", None, is_package=True)
        spec.submodule_search_locations = [str(HERE)]
        sys.modules["zsemail"] = importlib.util.module_from_spec(spec)
    return sys.modules["zsemail"]


def mod(name: str):
    pkg()
    return importlib.import_module(f"zsemail.{name}")


def sources() -> dict:
    return {p.stem: json.loads(p.read_text(encoding="utf-8")) for p in sorted((OUT / "src").glob("*.json"))}
/Users/zero-suminc./.local/share/mise/shims/python3.12
Python 3.12.13

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 03-pipelines/aeo/tests/test_aeo_pages.py; nl -ba 03-pipelines/email/tests/test_email_lint.py; nl -ba 03-pipelines/aeo/cli.py | sed -n '80,230p'; nl -ba 03-pipelines/send/cli.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""Page parsing and build, lint on the real pages and on planted faults, claim parsing, claim-check merge."""
     2	from __future__ import annotations
     3	
     4	import copy
     5	import shutil
     6	import tempfile
     7	import unittest
     8	from pathlib import Path
     9	
    10	from _lib import paths
    11	from aeo import claimcheck, lint, pagebuild
    12	
    13	OUT = paths.DEFAULT_ROOT / "07-outputs" / "acceptance-01" / "aeo"
    14	ORG = pagebuild.load_org()
    15	PAGES = lint.page_dirs(OUT)
    16	
    17	
    18	class RealPages(unittest.TestCase):
    19	    def test_three_pages_and_all_lint(self):
    20	        self.assertEqual(len(PAGES), 3)
    21	        for d in PAGES:
    22	            rep = lint.lint_page(d, out_root=OUT)
    23	            self.assertTrue(rep["pass"], [c for c in rep["checks"] if not c["pass"]])
    24	
    25	    def test_shape(self):
    26	        for d in PAGES:
    27	            page = pagebuild.parse((d / "page.md").read_text(encoding="utf-8"))
    28	            self.assertGreaterEqual(len(page["sections"]), 3)
    29	            for s in page["sections"]:
    30	                self.assertTrue(s["q"].endswith("?"))
    31	                self.assertTrue(40 <= pagebuild.words(s["answer"]) <= 60, (d.name, s["q"]))
    32	            g = pagebuild.graph(page, ORG)
    33	            types = {t for n in g["@graph"] for t in ([n["@type"]] if isinstance(n["@type"], str) else n["@type"])}
    34	            self.assertTrue({"FAQPage", "Organization", "WebPage"} <= types)
    35	
    36	    def test_prompt_17_is_one_of_the_pages(self):
    37	        ids = {pagebuild.parse((d / "page.md").read_text(encoding="utf-8"))["meta"]["prompt_id"] for d in PAGES}
    38	        self.assertIn("17", ids)
    39	
    40	    def test_pending_ticks_are_reported_not_hidden(self):
    41	        reps = [lint.lint_page(d, out_root=OUT, require_tick=True) for d in PAGES]
    42	        # no person has ticked: the strict mode must fail until one does
    43	        self.assertTrue(any(not r["pass"] for r in reps))
    44	        self.assertTrue(all(r["pending_ticks"] > 0 for r in reps))
    45	
    46	
    47	class Planted(unittest.TestCase):
    48	    def setUp(self):
    49	        self._t = tempfile.TemporaryDirectory()
    50	        self.addCleanup(self._t.cleanup)
    51	        self.out = Path(self._t.name)
    52	        shutil.copytree(OUT / "evidence", self.out / "evidence")
    53	        self.dir = self.out / "pages" / PAGES[0].name
    54	        shutil.copytree(PAGES[0], self.dir)
    55	
    56	    def failing(self) -> list[str]:
    57	        rep = lint.lint_page(self.dir, out_root=self.out)
    58	        return [c["check"] for c in rep["checks"] if not c["pass"]]
    59	
    60	    def test_clean_copy_passes(self):
    61	        self.assertEqual(self.failing(), [])
    62	
    63	    def test_banned_phrase_fails(self):
    64	        p = self.dir / "page.md"
    65	        p.write_text(p.read_text(encoding="utf-8").replace("\n## ", "\nThis is a game-changing result.\n\n## ", 1), encoding="utf-8")
    66	        self.assertTrue(self.failing())
    67	
    68	    def test_heading_that_is_not_a_question_fails(self):
    69	        p = self.dir / "page.md"
    70	        s = p.read_text(encoding="utf-8")
    71	        i = s.index("?\n", s.index("\n## "))
    72	        p.write_text(s[:i] + s[i + 1:], encoding="utf-8")
    73	        self.assertTrue(any("question" in c for c in self.failing()))
    74	
    75	    def test_stale_html_fails(self):
    76	        h = self.dir / "index.html"
    77	        h.write_text(h.read_text(encoding="utf-8") + "\n<!-- edited -->", encoding="utf-8")
    78	        self.assertTrue(any("index.html" in c for c in self.failing()))
    79	
    80	    def test_changed_snapshot_fails(self):
    81	        snap = sorted((self.out / "evidence").rglob("*.txt"))[0] if list((self.out / "evidence").rglob("*.txt")) else sorted((self.out / "evidence").rglob("*"))[0]
    82	        snap.write_text(snap.read_text(encoding="utf-8", errors="ignore") + " altered", encoding="utf-8")
    83	        self.assertTrue(any("snapshot" in c or "evidence" in c for c in self.failing()))
    84	
    85	    def test_uncovered_sentence_fails(self):
    86	        c = self.dir / "claims.md"
    87	        lines = c.read_text(encoding="utf-8").splitlines()
    88	        idx = next(i for i, ln in enumerate(lines) if ln.startswith("| C"))
    89	        del lines[idx]
    90	        c.write_text("\n".join(lines) + "\n", encoding="utf-8")
    91	        self.assertTrue(self.failing())
    92	
    93	
    94	class BannedWords(unittest.TestCase):
    95	    def test_word_boundaries(self):
    96	        rules = {"banned_phrases": ["ai-powered", "unlock"], "banned_patterns": [], "price_approved": False,
    97	                 "price_patterns": [r"\$\s?\d"], "name_approved": False, "withheld_names": []}
    98	        self.assertTrue(lint.banned_hits("Unlock more time.", rules))
    99	        self.assertEqual(lint.banned_hits("We relock the door.", rules), [])
   100	        self.assertEqual(lint.banned_hits("The padlocked gate.", rules), [])
   101	        self.assertTrue(lint.banned_hits("It costs $99.", rules))
   102	        rules["price_approved"] = True
   103	        self.assertEqual(lint.banned_hits("It costs $99.", rules), [])
   104	
   105	
   106	class Claims(unittest.TestCase):
   107	    def test_parse_claims_and_tick(self):
   108	        md = ("| id | claim | evidence | agent check | tick |\n|---|---|---|---|---|\n"
   109	              "| C1 | A fact. | E1 | sol: supported | [x] Meagan 2026-11-20 |\n"
   110	              "| C2 | Another. | E1, E2 | pending |  |\n")
   111	        rows = lint.parse_claims(md)
   112	        self.assertEqual([r["id"] for r in rows], ["C1", "C2"])
   113	        self.assertTrue(rows[0]["ticked"])
   114	        self.assertFalse(rows[1]["ticked"])
   115	        self.assertEqual(rows[1]["evidence"], ["E1", "E2"])
   116	
   117	    def test_tick_needs_name_and_date(self):
   118	        for t in ("[x]", "[x] Meagan", "[ ] Meagan 2026-11-20", "ok"):
   119	            self.assertFalse(lint.TICK_RE.match(t), t)
   120	
   121	    def test_parse_evidence_strips_quote_marks(self):
   122	        ev = lint.parse_evidence('## E1\n- url: https://x.test/\n- quote: "A quote here."\n- snapshot: s.txt\n')
   123	        self.assertEqual(ev["E1"]["quote"], "A quote here.")
   124	
   125	    def test_fingerprint_changes_with_wording_or_quote(self):
   126	        c = {"claim": "A.", "evidence": [{"quote": "q"}]}
   127	        a = claimcheck.fingerprint(c)
   128	        self.assertEqual(a, claimcheck.fingerprint(copy.deepcopy(c)))
   129	        self.assertNotEqual(a, claimcheck.fingerprint({"claim": "B.", "evidence": [{"quote": "q"}]}))
   130	        self.assertNotEqual(a, claimcheck.fingerprint({"claim": "A.", "evidence": [{"quote": "r"}]}))
   131	
   132	    def test_merge_marks_unsourced(self):
   133	        page = {"slug": "p", "claims": [{"id": "C1", "claim": "A.", "evidence": [{"quote": "q"}]},
   134	                                        {"id": "C2", "claim": "B.", "evidence": [{"quote": "q"}]},
   135	                                        {"id": "C3", "claim": "C.", "evidence": [{"quote": "q"}]},
   136	                                        {"id": "C4", "claim": "D.", "evidence": [{"quote": "q"}]}]}
   137	        fp = {c["id"]: claimcheck.fingerprint(c) for c in page["claims"]}
   138	        sol = {"p": {"model": "x", "verdicts": {"C1": {"verdict": "supported"}, "C2": {"verdict": "unsupported", "reason": "r"},
   139	                                                "C3": {"verdict": "supported"}}}}
   140	        jev = {fp["C1"]: 0.9, fp["C2"]: 0.9, fp["C3"]: 0.2}
   141	        doc = claimcheck.merge([page], sol, jev)
   142	        self.assertEqual(doc["pages"]["p"]["unsourced"], ["C2", "C3", "C4"])
   143	        self.assertFalse(doc["totals"]["pass"])
   144	        ok = claimcheck.merge([{"slug": "p", "claims": page["claims"][:1]}], sol, jev)
   145	        self.assertTrue(ok["totals"]["pass"])
   146	
   147	    def test_the_recorded_check_has_no_unsourced_claim(self):
   148	        import json
   149	        doc = json.loads((OUT / "claim-check.json").read_text(encoding="utf-8"))
   150	        self.assertTrue(doc["totals"]["pass"])
   151	        self.assertEqual(doc["totals"]["unsourced"], 0)
   152	        pages = claimcheck.collect(OUT)
   153	        jev = claimcheck.load_jev(OUT / "jev-answers.json")
   154	        for p in pages:
   155	            for c in p["claims"]:
   156	                self.assertIn(claimcheck.fingerprint(c), jev, f"{p['slug']} {c['id']} has no Jev answer for its current wording")
   157	
   158	
   159	if __name__ == "__main__":
   160	    unittest.main()
     1	"""Lint rules E01-E17 on the real drafts and on every planted bad draft."""
     2	from __future__ import annotations
     3	
     4	import copy
     5	import unittest
     6	
     7	from emailcase import REAL_ROOT, mod, sources
     8	
     9	eml, rules, badcases = mod("eml"), mod("rules"), mod("badcases")
    10	
    11	
    12	def lint_bytes(raw: bytes) -> dict:
    13	    return rules.lint(eml.parse_bytes(raw), CTX)
    14	
    15	
    16	CTX = rules.load_context(REAL_ROOT)
    17	FOOT = eml.load_footers(REAL_ROOT)
    18	SRC = sources()
    19	
    20	
    21	class GoodDrafts(unittest.TestCase):
    22	    def test_every_source_builds_and_passes(self):
    23	        self.assertGreaterEqual(len(SRC), 9)
    24	        for name, s in SRC.items():
    25	            rep = lint_bytes(eml.build(s, FOOT))
    26	            self.assertTrue(rep["pass"], f"{name}: {rep['failed_rules']}")
    27	
    28	    def test_limits(self):
    29	        warm = lint_bytes(eml.build(SRC["warm"], FOOT))
    30	        cold = lint_bytes(eml.build(SRC["cold"], FOOT))
    31	        self.assertEqual((warm["kind"], warm["limit"]), ("warm", 150))
    32	        self.assertEqual((cold["kind"], cold["limit"]), ("cold", 120))
    33	        self.assertLessEqual(warm["words"], 150)
    34	        self.assertLessEqual(cold["words"], 120)
    35	
    36	    def test_cold_carries_blockers_and_postal(self):
    37	        m = eml.parse_bytes(eml.build(SRC["cold"], FOOT))
    38	        self.assertEqual(m.blocked_until, ["ZAB-51", "ZAB-40", "ZAB-41"])
    39	        self.assertTrue(m.h("X-ZS-Source-Url").startswith("https://"))
    40	
    41	
    42	class PlantedBad(unittest.TestCase):
    43	    def test_each_planted_draft_fails_its_own_rule(self):
    44	        cases = badcases.cases(SRC, FOOT)
    45	        self.assertGreaterEqual(len(cases), 19)
    46	        for name, expect, raw in cases:
    47	            rep = lint_bytes(raw)
    48	            self.assertFalse(rep["pass"], f"{name} passed lint")
    49	            for r in expect:
    50	                self.assertIn(r, rep["failed_rules"], f"{name}: expected {r}, got {rep['failed_rules']}")
    51	            self.assertNotIn("E00", rep["failed_rules"], f"{name}: a rule crashed")
    52	
    53	
    54	class Specific(unittest.TestCase):
    55	    def build(self, key="warm", **over):
    56	        d = copy.deepcopy(SRC[key])
    57	        d.update(over)
    58	        return eml.build(d, FOOT)
    59	
    60	    def test_word_budget(self):
    61	        d = copy.deepcopy(SRC["cold"])
    62	        d["body"] = d["body"][:-1] + ["word " * 140 + "Could you reply with one line?"]
    63	        rep = lint_bytes(eml.build(d, FOOT))
    64	        self.assertIn("E07", rep["failed_rules"])
    65	
    66	    def test_price_and_promise_are_refused(self):
    67	        for text, rule in (("It costs $99 a month.", "E09"), ("We guarantee results in 30 days.", "E08")):
    68	            d = copy.deepcopy(SRC["warm"])
    69	            d["body"] = d["body"][:-1] + [text] + d["body"][-1:]
    70	            rep = lint_bytes(eml.build(d, FOOT))
    71	            self.assertIn(rule, rep["failed_rules"], text)
    72	
    73	    def test_banned_word_matches_whole_words_only(self):
    74	        # "AI-powered" is a banned phrase; a word that merely contains letters of one must not trip E13.
    75	        d = copy.deepcopy(SRC["warm"])
    76	        d["body"] = d["body"][:-1] + ["Our disruptive plan is AI-powered."] + d["body"][-1:]
    77	        rep = lint_bytes(eml.build(d, FOOT))
    78	        self.assertIn("E13", rep["failed_rules"])
    79	        self.assertIn("disrupt", CTX.voice_words)
    80	
    81	    def test_voice_words_parse_quoted_phrases(self):
    82	        self.assertIn("AI-powered", CTX.voice_words)
    83	        self.assertIn("the future of", CTX.voice_words)
    84	        self.assertTrue(all(len(w) < 40 for w in CTX.voice_words))
    85	
    86	
    87	if __name__ == "__main__":
    88	    unittest.main()
    80	
    81	def _root() -> Path:
    82	    from _lib import paths
    83	    return paths.engine_root()
    84	
    85	
    86	def _out(args) -> Path:
    87	    return Path(args.out) if getattr(args, "out", None) else _root() / "07-outputs" / "acceptance-01" / "aeo"
    88	
    89	
    90	def _now(args) -> datetime:
    91	    s = getattr(args, "now", None)
    92	    return datetime.fromisoformat(s.replace("Z", "+00:00")) if s else datetime.now(timezone.utc)
    93	
    94	
    95	def _write_jsonl(path: Path, rows: list[dict]) -> None:
    96	    from _lib.atomic import atomic_write_text
    97	    atomic_write_text(path, "".join(json.dumps(r, sort_keys=True, ensure_ascii=False) + "\n" for r in rows))
    98	
    99	
   100	# ---- track -------------------------------------------------------------------------------------
   101	def cmd_track(args) -> int:
   102	    from _lib.atomic import atomic_write_json
   103	    from aeo import tracker
   104	    out = _out(args)
   105	    out.mkdir(parents=True, exist_ok=True)
   106	    if args.replay_baseline:
   107	        return _replay(args, out, tracker, atomic_write_json)
   108	    return _live(args, out, tracker, atomic_write_json)
   109	
   110	
   111	def _replay(args, out: Path, tracker, atomic_write_json) -> int:
   112	    res = tracker.replay_baseline()
   113	    obs = [o for o in res["observations"] if o["engine"] not in args.drop]
   114	    summary = {k: v for k, v in res["summary"].items() if k not in args.drop}
   115	    checks = tracker.check_expected(summary)
   116	    demo_engines = list(tracker.EXPECTED) + ["chatgpt"]          # chatgpt was not part of the UI replay: stays missing
   117	    observed = tracker.summarize_observations(obs, demo_engines)
   118	    print("baseline replay (raw captures of 2026-11-19, strict scorer)")
   119	    for c in checks:
   120	        print(f"  {'PASS' if c['pass'] else 'FAIL'}  {c['engine']:<15} {c['metric']:<16} expected {c['expected']:<6} observed {c['observed']}")
   121	    for eng in demo_engines:
   122	        s = observed[eng]
   123	        if s["state"] == "observed":
   124	            print(f"  {eng:<15} observed {s['observed']} answers; category visible {s['category_visible']}; "
   125	                  f"visible {s['visible']} cited {s['citation']} denial {s['denial']}")
   126	        else:
   127	            print(f"  {eng:<15} MISSING (observed 0): {s['note']}")
   128	    ok = all(c["pass"] for c in checks)
   129	    doc = {"kind": "baseline_replay", "baseline_date": "2026-11-19", "dropped": args.drop, "checks": checks,
   130	           "summary_by_engine": observed, "all_pass": ok, "scorer": "tools/aeo zs_aeo.citation.score_answer (strict hostname match)"}
   131	    name = "replay-baseline.json" if not args.drop else f"replay-baseline-drop-{'-'.join(args.drop)}.json"
   132	    atomic_write_json(out / name, doc)
   133	    if not args.drop:
   134	        _write_jsonl(out / "observations-baseline.jsonl", obs)
   135	        if args.record:
   136	            print("recorded:", tracker.write_rows(obs, run_id="baseline-2026-11-19", rehearsal=args.rehearsal))
   137	    print(f"wrote {out / name}")
   138	    return 0 if ok else 1
   139	
   140	
   141	def _live(args, out: Path, tracker, atomic_write_json) -> int:
   142	    now = _now(args)
   143	    run_id = args.run_id or now.strftime("run-%Y%m%dT%H%M%SZ")
   144	    engines = [e.strip() for e in args.engines.split(",") if e.strip()]
   145	    ui = {}
   146	    for item in args.ui:
   147	        eng, _, f = item.partition("=")
   148	        ui[eng] = Path(f)
   149	    ids = [int(x) for x in args.prompts.split(",")] if args.prompts else None
   150	    obs = tracker.run_live(engines, now=now, ui_files=ui, prompt_ids=ids, workers=args.workers,
   151	                           log=lambda m: print(m, flush=True), rehearsal=args.rehearsal)
   152	    summ = tracker.summarize_observations(obs, engines)
   153	    for eng, s in summ.items():
   154	        if s["state"] == "observed":
   155	            print(f"  {eng:<15} observed {s['observed']}; category visible {s['category_visible']}; mentioned {s['mentioned']} "
   156	                  f"linked {s['linked']} cited {s['citation']} denial {s['denial']}; not observed {s['not_observed']}")
   157	        else:
   158	            print(f"  {eng:<15} {s['state'].upper()} (observed 0): {s['note']}")
   159	    _write_jsonl(out / "observations.jsonl", obs)
   160	    atomic_write_json(out / "track-summary.json", {"run_id": run_id, "at": now.isoformat(), "engines": engines,
   161	                                                    "summary": summ, "note": "ratios are over observed answers only"})
   162	    if args.record:
   163	        print("recorded:", tracker.write_rows(obs, run_id=run_id, rehearsal=args.rehearsal))
   164	    print(f"wrote {out / 'observations.jsonl'} and track-summary.json")
   165	    return 0
   166	
   167	
   168	# ---- gaps --------------------------------------------------------------------------------------
   169	def cmd_gaps(args) -> int:
   170	    from _lib.atomic import atomic_write_json
   171	    from aeo import gaps
   172	    r = gaps.rank()
   173	    picks = r["picks"][:args.count]
   174	    ids = [x["prompt_id"] for x in picks]
   175	    print("rank  prompt  gap  strength  score  eligible  engines showing the brand")
   176	    for i, row in enumerate(r["ranked"], 1):
   177	        mark = "  <- page" if row["prompt_id"] in ids else ""
   178	        print(f"{i:>4}  {row['prompt_id']:>6}  {row['gap']:>3}  {row['evidence_strength']:>8}  {row['score']:>5}  "
   179	              f"{str(row['eligible']):<8}  {','.join(row['visible_on']) or '-'}{mark}")
   180	    print(f"pages: {ids}")
   181	    out = _out(args)
   182	    out.mkdir(parents=True, exist_ok=True)
   183	    atomic_write_json(out / "gaps.json", {**r, "picks": picks})
   184	    return 0
   185	
   186	
   187	# ---- build / lint / evidence / claims / preview / fixes ----------------------------------------
   188	def cmd_build(args) -> int:
   189	    from aeo import build
   190	    res = build.build_all(_out(args), preview_origin=args.preview_origin)
   191	    for p in res["pages"]:
   192	        print(f"built {p}")
   193	    print(f"preview site: {res['preview']} ({res['files']} files)")
   194	    return 0
   195	
   196	
   197	def cmd_lint(args) -> int:
   198	    from aeo import lint
   199	    out = _out(args)
   200	    dirs = [Path(p) for p in args.pages] or lint.page_dirs(out)
   201	    if not dirs:
   202	        print("no pages found", file=sys.stderr)
   203	        return 2
   204	    results = [lint.lint_page(d, out_root=out, require_tick=args.require_tick) for d in dirs]
   205	    if args.json:
   206	        print(json.dumps(results, indent=1))
   207	    else:
   208	        for r in results:
   209	            print(f"{'PASS' if r['pass'] else 'FAIL'}  {r['page']}  ({r['passed']}/{r['total']} checks; pending person ticks: {r['pending_ticks']})")
   210	            for c in r["checks"]:
   211	                if not c["pass"]:
   212	                    print(f"      fail {c['check']}: {c['detail']}")
   213	    from _lib.atomic import atomic_write_json
   214	    if not args.pages:
   215	        atomic_write_json(out / "lint.json", {"pages": results, "all_pass": all(r["pass"] for r in results)})
   216	    return 0 if all(r["pass"] for r in results) else 1
   217	
   218	
   219	def cmd_evidence(args) -> int:
   220	    from aeo import lint
   221	    out = _out(args)
   222	    bad = 0
   223	    for d in lint.page_dirs(out):
   224	        res = lint.check_evidence(d, out)
   225	        for e in res["entries"]:
   226	            print(f"{'ok  ' if e['ok'] else 'FAIL'}  {d.name} {e['id']}  {e['url']}  {e['problem'] or ''}")
   227	            bad += 0 if e["ok"] else 1
   228	    print(f"evidence problems: {bad}")
   229	    return 1 if bad else 0
   230	
     1	"""engine send: the send gate: release an approved mail pack to the outbox (inert; nothing is sent)."""
     2	from __future__ import annotations
     3	
     4	SUMMARY = "the send gate: release an approved mail pack to the outbox (inert; nothing is sent)"
     5	
     6	
     7	def register(parser) -> None:
     8	    from gate import runner
     9	    runner.add_args(parser)
    10	    parser.set_defaults(func=lambda a: runner.run(a, "send"))

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 -B -c 'import sys,unittest
sys.path[:0]=[\"03-pipelines\",\"03-pipelines/email/tests\",\"03-pipelines/aeo/tests\"]
import test_aeo_tracker, test_email_lint, test_aeo_pages, test_email_send
suite=unittest.TestSuite()
for cls in (test_aeo_tracker.Replay,test_aeo_tracker.Gaps,test_email_lint.GoodDrafts,test_email_lint.PlantedBad,test_email_lint.Specific,test_aeo_pages.RealPages,test_aeo_pages.BannedWords,test_aeo_pages.Claims,test_email_send.Commitment,test_email_send.Preflight):
 suite.addTests(unittest.defaultTestLoader.loadTestsFromTestCase(cls))
r=unittest.TextTestRunner(verbosity=1).run(suite)
sys.exit(not r.wasSuccessful())'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 447ms:
..................................
----------------------------------------------------------------------
Ran 34 tests in 0.490s

OK

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'import json,pathlib
x=json.loads(pathlib.Path(\"07-outputs/acceptance-01/aeo/aeojs-check.json\").read_text())
print(\"AEO JS:\",json.dumps(x,indent=2)[:14500])
for p in (\"07-outputs/acceptance-01/aeo/review.json\",\"07-outputs/acceptance-01/email/review.json\"):
 x=json.loads(pathlib.Path(p).read_text()); print(p,json.dumps(x,indent=1)[:3500])'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
AEO JS: {
  "aeo_js_version": "0.0.14",
  "command": "npx aeo.js@latest check http://aeo-preview.example:8099/ --json",
  "exit_code": 0,
  "failed_checks": [],
  "host_mapping": "aeo-preview.example -> 127.0.0.1 through a node --require preload (aeo.js blocks loopback names)",
  "min_score": 90,
  "pages_checked": 4,
  "pass": true,
  "raw": {
    "audit": {
      "categories": [
        {
          "checks": [
            {
              "label": "robots.txt exists",
              "passed": true,
              "points": 3
            },
            {
              "label": "llms.txt exists",
              "passed": true,
              "points": 3
            },
            {
              "label": "sitemap.xml exists",
              "passed": true,
              "points": 3
            },
            {
              "label": "No blanket disallow rules blocking AI crawlers",
              "passed": true,
              "points": 4
            },
            {
              "label": "Major AI bots allowed (GPTBot, ClaudeBot, Google-Extended, PerplexityBot)",
              "passed": true,
              "points": 4
            },
            {
              "label": "23/23 AI crawlers can access site",
              "passed": true,
              "points": 3
            }
          ],
          "maxScore": 20,
          "name": "AI Access",
          "score": 20
        },
        {
          "checks": [
            {
              "label": "Pages found",
              "passed": true,
              "points": 4
            },
            {
              "label": "Pages with substantial content",
              "passed": true,
              "points": 4
            },
            {
              "label": "Heading structure present",
              "passed": true,
              "points": 4
            },
            {
              "label": "Well-structured paragraphs",
              "passed": true,
              "points": 4
            },
            {
              "label": "Images have alt text (70%+)",
              "passed": true,
              "points": 4
            }
          ],
          "maxScore": 20,
          "name": "Content Structure",
          "score": 20
        },
        {
          "checks": [
            {
              "label": "JSON-LD schema found",
              "passed": true,
              "points": 4
            },
            {
              "label": "Organization name",
              "passed": true,
              "points": 4
            },
            {
              "label": "Organization logo",
              "passed": true,
              "points": 4
            },
            {
              "label": "FAQPage or HowTo schema",
              "passed": true,
              "points": 4
            },
            {
              "label": "Article/WebPage schema",
              "passed": true,
              "points": 4
            }
          ],
          "maxScore": 20,
          "name": "Schema Presence",
          "score": 20
        },
        {
          "checks": [
            {
              "label": "Title length (10-70 chars)",
              "passed": true,
              "points": 4
            },
            {
              "label": "Description length (50-200 chars)",
              "passed": true,
              "points": 4
            },
            {
              "label": "Open Graph tags present",
              "passed": true,
              "points": 4
            },
            {
              "label": "80%+ pages have titles",
              "passed": true,
              "points": 4
            },
            {
              "label": "Canonical URL set",
              "passed": true,
              "points": 4
            }
          ],
          "maxScore": 20,
          "name": "Meta Quality",
          "score": 20
        },
        {
          "checks": [
            {
              "label": "Direct answer paragraphs",
              "passed": true,
              "points": 4
            },
            {
              "label": "Statistical data present",
              "passed": true,
              "points": 4
            },
            {
              "label": "FAQ/Q&A patterns",
              "passed": true,
              "points": 4
            },
            {
              "label": "Structured lists",
              "passed": true,
              "points": 4
            },
            {
              "label": "500+ total words",
              "passed": true,
              "points": 4
            }
          ],
          "maxScore": 20,
          "name": "Citability",
          "score": 20
        }
      ],
      "issues": [],
      "score": 100,
      "suggestions": []
    },
    "botAccess": [
      {
        "allowed": true,
        "bot": "GPTBot",
        "company": "OpenAI",
        "purpose": "AI training & ChatGPT"
      },
      {
        "allowed": true,
        "bot": "ChatGPT-User",
        "company": "OpenAI",
        "purpose": "ChatGPT browsing"
      },
      {
        "allowed": true,
        "bot": "OAI-SearchBot",
        "company": "OpenAI",
        "purpose": "ChatGPT search"
      },
      {
        "allowed": true,
        "bot": "ClaudeBot",
        "company": "Anthropic",
        "purpose": "Claude AI training"
      },
      {
        "allowed": true,
        "bot": "Claude-User",
        "company": "Anthropic",
        "purpose": "Claude web access"
      },
      {
        "allowed": true,
        "bot": "Claude-SearchBot",
        "company": "Anthropic",
        "purpose": "Claude search"
      },
      {
        "allowed": true,
        "bot": "anthropic-ai",
        "company": "Anthropic",
        "purpose": "Claude training (legacy)"
      },
      {
        "allowed": true,
        "bot": "Google-Extended",
        "company": "Google",
        "purpose": "Gemini AI training"
      },
      {
        "allowed": true,
        "bot": "Gemini-Deep-Research",
        "company": "Google",
        "purpose": "Gemini Deep Research"
      },
      {
        "allowed": true,
        "bot": "PerplexityBot",
        "company": "Perplexity",
        "purpose": "Perplexity search"
      },
      {
        "allowed": true,
        "bot": "Perplexity-User",
        "company": "Perplexity",
        "purpose": "Perplexity browsing"
      },
      {
        "allowed": true,
        "bot": "Bytespider",
        "company": "ByteDance",
        "purpose": "TikTok / Doubao AI"
      },
      {
        "allowed": true,
        "bot": "CCBot",
        "company": "Common Crawl",
        "purpose": "Open training datasets"
      },
      {
        "allowed": true,
        "bot": "Meta-ExternalAgent",
        "company": "Meta",
        "purpose": "Llama AI training"
      },
      {
        "allowed": true,
        "bot": "FacebookBot",
        "company": "Meta",
        "purpose": "Meta link previews & AI"
      },
      {
        "allowed": true,
        "bot": "Amazonbot",
        "company": "Amazon",
        "purpose": "Alexa & Rufus AI"
      },
      {
        "allowed": true,
        "bot": "Applebot-Extended",
        "company": "Apple",
        "purpose": "Apple Intelligence"
      },
      {
        "allowed": true,
        "bot": "cohere-ai",
        "company": "Cohere",
        "purpose": "Cohere AI training"
      },
      {
        "allowed": true,
        "bot": "DuckAssistBot",
        "company": "DuckDuckGo",
        "purpose": "DuckAssist AI answers"
      },
      {
        "allowed": true,
        "bot": "GrokBot",
        "company": "xAI",
        "purpose": "Grok AI training"
      },
      {
        "allowed": true,
        "bot": "AI2Bot",
        "company": "Allen AI",
        "purpose": "Academic AI research"
      },
      {
        "allowed": true,
        "bot": "YouBot",
        "company": "You.com",
        "purpose": "You.com AI search"
      },
      {
        "allowed": true,
        "bot": "PetalBot",
        "company": "Huawei",
        "purpose": "Petal Search & AI"
      }
    ],
    "citability": {
      "averageScore": 63,
      "pages": [
        {
          "dimensions": [
            {
              "details": "0 answer-quality paragraphs found",
              "maxScore": 25,
              "name": "Answer Blocks",
              "score": 0
            },
            {
              "details": "100% of paragraphs are self-contained",
              "maxScore": 25,
              "name": "Self-Containment",
              "score": 25
            },
            {
              "details": "0 statistical claims (0.0 per 100 words)",
              "maxScore": 25,
              "name": "Statistical Density",
              "score": 0
            },
            {
              "details": "1 headings, 3 list items, avg 31 words/paragraph, has short intro",
              "maxScore": 25,
              "name": "Structure Quality",
              "score": 22
            }
          ],
          "hints": [
            {
              "message": "No direct answer paragraphs found \u2014 add self-contained factual paragraphs that start with a clear subject",
              "type": "warning"
            },
            {
              "message": "No statistics or factual claims found \u2014 AI favors content with concrete numbers, percentages, and dates",
              "type": "suggestion"
            }
          ],
          "pathname": "/",
          "score": 47
        },
        {
          "dimensions": [
            {
              "details": "7 answer-quality paragraphs found",
              "maxScore": 25,
              "name": "Answer Blocks",
              "score": 25
            },
            {
              "details": "100% of paragraphs are self-contained",
              "maxScore": 25,
              "name": "Self-Containment",
              "score": 25
            },
            {
              "details": "1 statistical claims (0.2 per 100 words)",
              "maxScore": 25,
              "name": "Statistical Density",
              "score": 6
            },
            {
              "details": "5 headings, avg 31 words/paragraph, has short intro",
              "maxScore": 25,
              "name": "Structure Quality",
              "score": 16
            }
          ],
          "hints": [
            {
              "message": "Add source links or attribution for statistical claims so AI systems can verify them",
              "type": "suggestion"
            },
            {
              "message": "No lists found \u2014 use bullet or numbered lists for key information",
              "type": "suggestion"
            }
          ],
          "pathname": "/answers/crm-booking-inside-tools-you-already-use",
          "score": 72
        },
        {
          "dimensions": [
            {
              "details": "5 answer-quality paragraphs found",
              "maxScore": 25,
              "name": "Answer Blocks",
              "score": 25
            },
            {
              "details": "100% of paragraphs are self-contained",
              "maxScore": 25,
              "name": "Self-Containment",
              "score": 25
            },
            {
              "details": "1 statistical claims (0.3 per 100 words)",
              "maxScore": 25,
              "name": "Statistical Density",
              "score": 6
            },
            {
              "details": "5 headings, avg 35 words/paragraph, has short intro",
              "maxScore": 25,
              "name": "Structure Quality",
              "score": 16
            }
          ],
          "hints": [
            {
              "message": "Add source links or attribution for statistical claims so AI systems can verify them",
              "type": "suggestion"
            },
            {
              "message": "No lists found \u2014 use bullet or numbered lists for key information",
              "type": "suggestion"
            }
          ],
          "pathname": "/answers/fix-costliest-workflow-with-software-you-pay-for",
          "score": 72
        },
        {
          "dimensions": [
            {
              "details": "2 answer-quality paragraphs found",
              "maxScore": 25,
              "name": "Answer Blocks",
              "score": 12
            },
            {
              "details": "100% of paragraphs are self-contained",
              "maxScore": 25,
              "name": "Self-Containment",
              "score": 25
            },
            {
              "details": "1 statistical claims (0.3 per 100 words)",
              "maxScore": 25,
              "name": "Statistical Density",
              "score": 6
            },
            {
              "details": "5 headings, avg 33 words/paragraph, has short intro",
              "maxScore": 25,
              "name": "Structure Quality",
              "score": 16
            }
          ],
          "hints": [
            {
              "message": "Add source links or attribution for statistical claims so AI systems can verify them",
              "type": "suggestion"
            },
            {
              "message": "No lists found \u2014 use bullet or numbered lists for key information",
              "type": "suggestion"
            }
          ],
          "pathname": "/answers/jeweler-bridal-custom-enquiry-follow-up",
          "score": 59
        }
      ]
    },
    "discovery": {
      "aiIndex": {
        "content": null,
        "exists": false
      },
      "botAccess": [
        {
          "allowed": true,
          "bot": "GPTBot",
          "company": "OpenAI",
          "purpose": "AI training & ChatGPT"
        },
        {
          "allowed": true,
          "bot": "ChatGPT-User",
          "company": "OpenAI",
          "purpose": "ChatGPT browsing"
        },
        {
          "allowed": true,
          "bot": "OAI-SearchBot",
          "company": "OpenAI",
          "purpose": "ChatGPT search"
        },
        {
          "allowed": true,
          "bot": "ClaudeBot",
          "company": "Anthropic",
          "purpose": "Claude AI training"
        },
        {
          "allowed": true,
          "bot": "Claude-User",
          "company": "Anthropic",
          "purpose": "Claude web access"
        },
        {
          "allowed": true,
          "bot": "Claude-SearchBot",
          "company": "Anthropic",
          "purpose": "Claude search"
        },
        {
          "allowed": true,
          "bot": "anthropic-ai",
          "company": "Anth
07-outputs/acceptance-01/aeo/review.json {
 "aeo_js": {
  "failed_checks": [],
  "pass": true,
  "score": 100
 },
 "claim_check": {
  "claims": 85,
  "pass": true,
  "unsourced": 0
 },
 "human": [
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
 ],
 "lint": {
  "all_pass": true,
  "pending_ticks": 85
 },
 "live_tracker": {
  "chatgpt": {
   "category_visible": "0/16",
   "citation": 1,
   "denial": 4,
   "linked": 1,
   "mentioned": 4,
   "not_observed": 0,
   "observed": 20,
   "state": "observed",
   "status_counts": {
    "error": 0,
    "missing": 0,
    "ok": 20
   },
   "visible": 2
  },
  "claude": {
   "category_visible": "0/16",
   "citation": 1,
   "denial": 6,
   "linked": 1,
   "mentioned": 4,
   "not_observed": 0,
   "observed": 20,
   "state": "observed",
   "status_counts": {
    "error": 0,
    "missing": 0,
    "ok": 20
   },
   "visible": 4
  },
  "gemini": {
   "category_visible": "0/16",
   "citation": 2,
   "denial": 2,
   "linked": 2,
   "mentioned": 4,
   "not_observed": 0,
   "observed": 20,
   "state": "observed",
   "status_counts": {
    "error": 0,
    "missing": 0,
    "ok": 20
   },
   "visible": 4
  },
  "google_ai_mode": {
   "citation": null,
   "note": "not observed in this run; this is not a score of 0",
   "observed": 0,
   "state": "missing",
   "status_counts": {
    "error": 0,
    "missing": 20,
    "ok": 0
   },
   "visible": null
  }
 },
 "pages": [
  "crm-booking-inside-tools-you-already-use",
  "fix-costliest-workflow-with-software-you-pay-for",
  "jeweler-bridal-custom-enquiry-follow-up"
 ],
 "scope": "engine aeo review summary: tracker replay, pages, lint, aeo.js, claim check. A person's tick is separate and is not written here.",
 "tracker_replay": {
  "all_pass": true,
  "drop_perplexity": {
   "all_pass": false,
   "dropped": [
    "perplexity"
   ],
   "summary_by_engine": {
    "chatgpt": {
     "citation": null,
     "note": "not observed in this run; this is not a score of 0",
     "observed": 0,
     "state": "missing",
     "status_counts": {
      "error": 0,
      "missing": 0,
      "ok": 0
     },
     "visible": null
    },
    "google_ai_mode": {
     "category_visible": "5/16",
     "citation": 9,
     "denial": 0,
     "linked": 9,
     "mentioned": 8,
     "not_observed": 0,
     "observed": 20,
     "state": "observed",
     "status_counts": {
      "error": 0,
      "missing": 0,
      "ok": 20
     },
     "visible": 9
    },
    "perplexity": {
     "citation": null,
     "note": "not observed in this run; this is not a score of
07-outputs/acceptance-01/email/review.json {
 "checked_at": "2026-11-19T12:40:57+00:00",
 "claim_check": {
  "by_draft": {
   "cold-a-1": [],
   "cold-a-2": [],
   "cold-a-3": [],
   "cold-b-1": [],
   "cold-b-2": [],
   "cold-b-3": [],
   "warm-founding-1": [],
   "warm-referral-1": [],
   "warm-tester-1": []
  },
  "claims": 15,
  "file": "claim-check.json",
  "pass": true,
  "unsourced": 0
 },
 "evidence": {
  "cold_sources": [
   {
    "draft": "cold-a-2",
    "pass": true,
    "problems": [],
    "sha256": "476fd7d8b7cee66d328d2507f548578fe2e121626118e3c8d251658b817de096",
    "snapshot": "snapshots/evensen-about.txt",
    "url": "https://www.evensendesign.com/about"
   },
   {
    "draft": "cold-a-3",
    "pass": true,
    "problems": [],
    "sha256": "e9571cda7a360e028e7cb47bbffd464b55a5d22b2cc61f2d8f5eeb8d92150089",
    "snapshot": "snapshots/evensen-home.txt",
    "url": "https://www.evensendesign.com/"
   },
   {
    "draft": "cold-b-1",
    "pass": true,
    "problems": [],
    "sha256": "1a5858e8a273c61dcefb64ef33c1265fa73210c6f87d37beadcc49b2857b1b14",
    "snapshot": "snapshots/whiskeycrumbs-home.txt",
    "url": "https://www.whiskeycrumbs.com/"
   },
   {
    "draft": "cold-b-2",
    "pass": true,
    "problems": [],
    "sha256": "2367fe0a2de8279471f117967af28bf7e021ca68eb47583ffc5b77ca4576e02d",
    "snapshot": "snapshots/whiskeycrumbs-ordering.txt",
    "url": "https://www.whiskeycrumbs.com/custom-sugar-cookies/ordering"
   },
   {
    "draft": "cold-b-3",
    "pass": true,
    "problems": [],
    "sha256": "5a4f4547f23b306c63f79376d55b8b69a0fb5bbf515de162292899111e2abd89",
    "snapshot": "snapshots/whiskeycrumbs-in-person-classes.txt",
    "url": "https://www.whiskeycrumbs.com/cookie-decorating-classes/in-person-classes"
   },
   {
    "draft": "cold-a-1",
    "pass": true,
    "problems": [],
    "sha256": "476fd7d8b7cee66d328d2507f548578fe2e121626118e3c8d251658b817de096",
    "snapshot": "snapshots/evensen-about.txt",
    "url": "https://www.evensendesign.com/about"
   }
  ],
  "pass": true,
  "public_quote_problems": []
 },
 "human": {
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
    "what": "Cold mail only: the sender domain

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'import pathlib,json
for topic in (\"aeo\",\"email\"):
 o=pathlib.Path(\"07-outputs/acceptance-01\")/topic
 sol=json.loads((o/\"claim-check-sol.json\").read_text())
 for slug,s in sol.items():
  for cid,v in s[\"verdicts\"].items():
   if v[\"verdict\"]"'!="supported": print(topic,slug,cid,v)
 if topic=="aeo": print("AEO totals",json.loads((o/"claim-check.json").read_text())["totals"])
print("EMAIL CLAIMS",(pathlib.Path("07-outputs/acceptance-01/email/claims.json")).read_text()[:12000])'"'; nl -ba 07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use/claims.md; nl -ba 07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use/evidence.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
AEO totals {'claims': 85, 'pass': True, 'unsourced': 0}
email cold-b-2 C1 {'id': 'C1', 'reason': 'Email and design details are supported, but photos are described as helpful rather than required with an order.', 'verdict': 'partial'}
EMAIL CLAIMS {
  "note": "Every checkable fact stated in a draft, with the quote that supports it. Public quotes are in evidence/snapshots (dated). Internal quotes are in this repo. The sender's relationship to a warm recipient is a rehearsal fixture, not a fact: a person confirms the real one (see HUMAN-needed.json).",
  "drafts": {
    "warm-referral-1": [
      {
        "id": "C1",
        "claim": "Three friends are building a company in public.",
        "evidence": [
          {
            "kind": "internal",
            "ref": ".claude/skills/cut-build-video/SKILL.md",
            "quote": "We are three friends building a highly technical AI company in public"
          }
        ]
      },
      {
        "id": "C2",
        "claim": "We think small businesses can run on agents: found, booked and followed up without hiring.",
        "evidence": [
          {
            "kind": "internal",
            "ref": "BRIEF.md",
            "quote": "Small businesses can run on agents"
          },
          {
            "kind": "internal",
            "ref": "BRIEF.md",
            "quote": "they get found, booked and followed up without hiring"
          }
        ]
      }
    ],
    "warm-founding-1": [
      {
        "id": "C1",
        "claim": "We are building one place: site, portfolio and booking.",
        "evidence": [
          {
            "kind": "internal",
            "ref": "sell/offer-brief.md",
            "quote": "One place: site, portfolio, booking"
          }
        ]
      },
      {
        "id": "C2",
        "claim": "We are taking three founding clients first, in return for a case study.",
        "evidence": [
          {
            "kind": "internal",
            "ref": "sell/offer-brief.md",
            "quote": "Founding price for our first three clients, in exchange for a case study."
          }
        ]
      }
    ],
    "warm-tester-1": [
      {
        "id": "C1",
        "claim": "At the January soft launch we open about twenty free tester places on the portal.",
        "evidence": [
          {
            "kind": "internal",
            "ref": "sell/leads-brief.md",
            "quote": "free tester places on the portal, about 20, for the Jan 14 soft launch"
          }
        ]
      }
    ],
    "cold-a-1": [
      {
        "id": "C1",
        "claim": "The studio says that before discussing finishes or furnishings, it takes the time to understand the people who will experience the space.",
        "evidence": [
          {
            "kind": "public",
            "ref": "https://www.evensendesign.com/about",
            "quote": "Before discussing finishes or furnishings, we take the time to understand the people who will experience the space"
          }
        ]
      },
      {
        "id": "C2",
        "claim": "We build your site, portfolio and booking.",
        "evidence": [
          {
            "kind": "internal",
            "ref": "sell/offer-brief.md",
            "quote": "We build your site, portfolio and booking"
          }
        ]
      }
    ],
    "cold-a-2": [
      {
        "id": "C1",
        "claim": "Establishing priorities, budgets, and expectations early creates clarity.",
        "evidence": [
          {
            "kind": "public",
            "ref": "https://www.evensendesign.com/about",
            "quote": "Establishing priorities, budgets, and expectations early creates clarity"
          }
        ]
      },
      {
        "id": "C2",
        "claim": "We build your site, portfolio and booking, and you approve everything before it goes live.",
        "evidence": [
          {
            "kind": "internal",
            "ref": "sell/offer-brief.md",
            "quote": "We build your site, portfolio and booking"
          },
          {
            "kind": "internal",
            "ref": "sell/offer-brief.md",
            "quote": "You approve everything before it goes live."
          }
        ]
      }
    ],
    "cold-a-3": [
      {
        "id": "C1",
        "claim": "The featured project is the Austonian Penthouse.",
        "evidence": [
          {
            "kind": "public",
            "ref": "https://www.evensendesign.com/",
            "quote": "Featured Project Austonian Penthouse"
          }
        ]
      }
    ],
    "cold-b-1": [
      {
        "id": "C1",
        "claim": "The bakery says a single cookie can take up to an hour to decorate, and hand-painted designs can take several hours.",
        "evidence": [
          {
            "kind": "public",
            "ref": "https://www.whiskeycrumbs.com/",
            "quote": "A single cookie can take up to an hour to decorate, depending on the intricacy of the design. Hand-painted designs can take several hours."
          }
        ]
      },
      {
        "id": "C2",
        "claim": "We build your site, portfolio and booking.",
        "evidence": [
          {
            "kind": "internal",
            "ref": "sell/offer-brief.md",
            "quote": "We build your site, portfolio and booking"
          }
        ]
      }
    ],
    "cold-b-2": [
      {
        "id": "C1",
        "claim": "The bakery asks that orders be placed by email, with the event's theme, must-have designs, colors and photos.",
        "evidence": [
          {
            "kind": "public",
            "ref": "https://www.whiskeycrumbs.com/custom-sugar-cookies/ordering",
            "quote": "Orders need to be placed via email"
          },
          {
            "kind": "public",
            "ref": "https://www.whiskeycrumbs.com/custom-sugar-cookies/ordering",
            "quote": "tell me your event's theme, must-have designs, preferred colors, and inspiration (photos would be helpful)"
          }
        ]
      },
      {
        "id": "C2",
        "claim": "We build your site, portfolio and booking, and you approve everything before it goes live.",
        "evidence": [
          {
            "kind": "internal",
            "ref": "sell/offer-brief.md",
            "quote": "We build your site, portfolio and booking"
          },
          {
            "kind": "internal",
            "ref": "sell/offer-brief.md",
            "quote": "You approve everything before it goes live."
          }
        ]
      }
    ],
    "cold-b-3": [
      {
        "id": "C1",
        "claim": "There is a section titled Upcoming In-Person Classes.",
        "evidence": [
          {
            "kind": "public",
            "ref": "https://www.whiskeycrumbs.com/cookie-decorating-classes/in-person-classes",
            "quote": "Upcoming In-Person Classes"
          }
        ]
      }
    ]
  }
}

     1	# Claims for crm-booking-inside-tools-you-already-use
     2	
     3	Every sentence of the page text is a row, plus the schema facts. A person ticks each row after checking it against its evidence.
     4	A tick is `[x] <name> <YYYY-MM-DD>`. An agent never writes a tick.
     5	
     6	HUMAN step (ZAB-69, Meagan): check each row against its evidence entry, then replace `[ ]` with `[x] Meagan YYYY-MM-DD`. For the logo and sameAs rows the person also confirms that the image is the studio's logo and that the GitHub profile is the studio's. Nothing is published until every row is ticked. `engine aeo lint --require-tick` then passes.
     7	
     8	| id | claim | evidence | agent check | person tick |
     9	|---|---|---|---|---|
    10	| C1 | Zero Sum Solutions, a business systems studio in Los Angeles, fixes the costliest workflow in an established business inside the software the business already pays for. | E1, E2 | supported (Sol supported; Jev 0.90) | [ ] |
    11	| C2 | Its page for small agencies starts with one intake for enquiries, a discovery-call booking link and proposal reminders. | E3, E4 | supported (Sol supported; Jev 0.82) | [ ] |
    12	| C3 | The work happens inside the tools you already pay for: your CRM, your email and calendar, and the forms on your website. | E5 | supported (Sol supported; Jev 0.94) | [ ] |
    13	| C4 | Its list of who it works with names jewelers, ceramics and craft studios, gyms and fitness studios and small agencies. | E6 | supported (Sol supported; Jev 0.84) | [ ] |
    14	| C5 | Zero Sum is Devin Wiggins, one person accountable from the first call to the handover. | E7 | supported (Sol supported; Jev 0.64) | [ ] |
    15	| C6 | For a small agency it starts with three things. | E3, E4 | supported (Sol supported; Jev 0.81) | [ ] |
    16	| C7 | Form, email and LinkedIn enquiries land in one record, with an owner for each. | E8 | supported (Sol supported; Jev 0.94) | [ ] |
    17	| C8 | A booking link for discovery calls writes each call to the same record. | E9 | supported (Sol supported; Jev 0.74) | [ ] |
    18	| C9 | Each open proposal has a next step and a date, and its owner is reminded when it comes due. | E10 | supported (Sol supported; Jev 0.85) | [ ] |
    19	| C10 | The aim is a working first workflow within four weeks. | E11 | supported (Sol supported; Jev 0.91) | [ ] |
    20	| C11 | Dates depend on access to your systems and are set in your quote. | E12 | supported (Sol supported; Jev 0.95) | [ ] |
    21	| C12 | You do not have to change software. | E13 | supported (Sol supported; Jev 0.87) | [ ] |
    22	| C13 | The work happens inside the tools you already pay for. | E14 | supported (Sol supported; Jev 0.97) | [ ] |
    23	| C14 | If one of them will not allow outside access, the read-only check finds that out before any build starts. | E15 | supported (Sol supported; Jev 0.91) | [ ] |
    24	| C15 | Read-only access comes first, and write access comes only for a build you approved. | E16 | supported (Sol supported; Jev 0.96) | [ ] |
    25	| C16 | Zero Sum says there is no new system for your team to learn first. | E17 | supported (Sol supported; Jev 0.90) | [ ] |
    26	| C17 | One way to start is a free 30-minute call with Devin. | E18, E19 | supported (Sol supported; Jev 0.63) | [ ] |
    27	| C18 | No purchase is required. | E20 | supported (Sol supported; Jev 0.96) | [ ] |
    28	| C19 | You leave with a suggested first step, or a plain answer that it is not a fit. | E21, E22 | supported (Sol supported; Jev 0.81) | [ ] |
    29	| C20 | It includes five hours of read-only work on your own systems, with a live sample, and you get a written go or no-go and a fixed quote. | E23 | supported (Sol supported; Jev 0.94) | [ ] |
    30	| C21 | You approve each step before it starts. | E24 | supported (Sol supported; Jev 0.97) | [ ] |
    31	| C22 | Before building, you and Devin agree the tests the workflow must pass. | E25 | supported (Sol supported; Jev 0.93) | [ ] |
    32	| C23 | AI agents do parts of the build; Devin checks the result before you see it, and you approve what ships. | E26 | supported (Sol supported; Jev 0.96) | [ ] |
    33	| C24 | [schema] name: the studio's own structured data names it Zero Sum Solutions, also called Zero Sum. | E2 | supported (Sol supported; Jev 0.59) | [ ] |
    34	| C25 | [schema] description: Zero Sum is a business systems studio in Los Angeles that fixes the costliest workflow in an established business first, inside the software the business already pays for. | E1 | supported (Sol supported; Jev 0.88) | [ ] |
    35	| C26 | [schema] address: the studio's own structured data lists Los Angeles, region CA. | E27 | supported (Sol supported; Jev 0.86) | [ ] |
    36	| C27 | [schema] founder: the studio's own page data names Devin Wiggins as its founder. | E28, E7 | supported (Sol supported; Jev 0.82) | [ ] |
    37	| C28 | [schema] areaServed: the studio works in person across Southern California and remotely everywhere else. | E29 | supported (Sol supported; Jev 0.80) | [ ] |
    38	| C29 | [schema] areaServed: the studio's own structured data names the United States as an area served. | E30 | supported (Sol supported; Jev 0.57) | [ ] |
    39	| C30 | [schema] offer: Zero Sum offers a website audit that says what holds the site back, in the order to fix it. | E31 | supported (Sol supported; Jev 0.68) | [ ] |
    40	| C31 | [schema] logo: https://zerosumsolutions.com/apple-icon.png returns HTTP 200 with content-type image/png. | E32, E33 | supported (Sol supported; Jev 0.83) | [ ] |
    41	| C32 | [schema] sameAs: the GitHub organization page at https://github.com/ZeroSum-Solutions lists Website: https://zerosumsolutions.com. | E34, E35 | supported (Sol supported; Jev 0.68) | [ ] |
     1	# Evidence for crm-booking-inside-tools-you-already-use
     2	
     3	Each entry quotes a public page of the studio. `engine aeo evidence-check` re-finds the quote in the stored snapshot and checks the SHA-256.
     4	
     5	## E1
     6	- url: https://zerosumsolutions.com/process
     7	- fetched: 2026-11-19
     8	- snapshot: evidence/snapshots/process.txt
     9	- sha256: 5f7b941d74b2ab0f3eb9ae8484db845600118483277502942eb61cc119a41318
    10	- quote: "Zero Sum is a business systems studio in Los Angeles. It fixes the costliest workflow in an established business first, inside the software the business already pays for"
    11	
    12	## E2
    13	- url: https://zerosumsolutions.com/
    14	- fetched: 2026-11-19
    15	- snapshot: evidence/snapshots/home.txt
    16	- sha256: be30c02dc4761d9ac51fb8072e770d4ab5bbcc763afb27c81c032875fadb71ba
    17	- quote: ""name":"Zero Sum Solutions","alternateName":"Zero Sum""
    18	
    19	## E3
    20	- url: https://zerosumsolutions.com/for/agencies
    21	- fetched: 2026-11-19
    22	- snapshot: evidence/snapshots/agencies.txt
    23	- sha256: a31bb1aa63923c542e5f6a03f2a942010990d81030a64fdf5f428dc4cf8a2d20
    24	- quote: "Starts with One intake for enquiries A discovery-call booking link Proposal reminders"
    25	
    26	## E4
    27	- url: https://zerosumsolutions.com/for/agencies
    28	- fetched: 2026-11-19
    29	- snapshot: evidence/snapshots/agencies.txt
    30	- sha256: a31bb1aa63923c542e5f6a03f2a942010990d81030a64fdf5f428dc4cf8a2d20
    31	- quote: "For small agencies: one intake and proposals that do not stall"
    32	
    33	## E5
    34	- url: https://zerosumsolutions.com/for/agencies
    35	- fetched: 2026-11-19
    36	- snapshot: evidence/snapshots/agencies.txt
    37	- sha256: a31bb1aa63923c542e5f6a03f2a942010990d81030a64fdf5f428dc4cf8a2d20
    38	- quote: "Inside the tools you already pay for: your CRM, your email and calendar, and the forms on your website."
    39	
    40	## E6
    41	- url: https://zerosumsolutions.com/for/agencies
    42	- fetched: 2026-11-19
    43	- snapshot: evidence/snapshots/agencies.txt
    44	- sha256: a31bb1aa63923c542e5f6a03f2a942010990d81030a64fdf5f428dc4cf8a2d20
    45	- quote: "Who we work with Jewelers Ceramics and craft studios Gyms and fitness studios Small agencies"
    46	
    47	## E7
    48	- url: https://zerosumsolutions.com/about
    49	- fetched: 2026-11-19
    50	- snapshot: evidence/snapshots/about.txt
    51	- sha256: 05f60660784d371668ab39aa3a645ddcde48811725304f9f87f6c0879bb34d30
    52	- quote: "Zero Sum is Devin Wiggins. One person accountable, from the first call to the handover."
    53	
    54	## E8
    55	- url: https://zerosumsolutions.com/for/agencies
    56	- fetched: 2026-11-19
    57	- snapshot: evidence/snapshots/agencies.txt
    58	- sha256: a31bb1aa63923c542e5f6a03f2a942010990d81030a64fdf5f428dc4cf8a2d20
    59	- quote: "Form, email and LinkedIn enquiries land in one record, with an owner for each."
    60	
    61	## E9
    62	- url: https://zerosumsolutions.com/for/agencies
    63	- fetched: 2026-11-19
    64	- snapshot: evidence/snapshots/agencies.txt
    65	- sha256: a31bb1aa63923c542e5f6a03f2a942010990d81030a64fdf5f428dc4cf8a2d20
    66	- quote: "A booking link for discovery calls that writes the call to the same record."
    67	
    68	## E10
    69	- url: https://zerosumsolutions.com/for/agencies
    70	- fetched: 2026-11-19
    71	- snapshot: evidence/snapshots/agencies.txt
    72	- sha256: a31bb1aa63923c542e5f6a03f2a942010990d81030a64fdf5f428dc4cf8a2d20
    73	- quote: "Each open proposal has a next step and a date. The owner is reminded when it comes due."
    74	
    75	## E11
    76	- url: https://zerosumsolutions.com/for/agencies
    77	- fetched: 2026-11-19
    78	- snapshot: evidence/snapshots/agencies.txt
    79	- sha256: a31bb1aa63923c542e5f6a03f2a942010990d81030a64fdf5f428dc4cf8a2d20
    80	- quote: "The aim is a working first workflow within four weeks."
    81	
    82	## E12
    83	- url: https://zerosumsolutions.com/for/agencies
    84	- fetched: 2026-11-19
    85	- snapshot: evidence/snapshots/agencies.txt
    86	- sha256: a31bb1aa63923c542e5f6a03f2a942010990d81030a64fdf5f428dc4cf8a2d20
    87	- quote: "Dates depend on access to your systems and are set in your quote."
    88	
    89	## E13
    90	- url: https://zerosumsolutions.com/for/agencies
    91	- fetched: 2026-11-19
    92	- snapshot: evidence/snapshots/agencies.txt
    93	- sha256: a31bb1aa63923c542e5f6a03f2a942010990d81030a64fdf5f428dc4cf8a2d20
    94	- quote: "Do I have to change software? No. The work happens inside the tools you already pay for."
    95	
    96	## E14
    97	- url: https://zerosumsolutions.com/for/agencies
    98	- fetched: 2026-11-19
    99	- snapshot: evidence/snapshots/agencies.txt
   100	- sha256: a31bb1aa63923c542e5f6a03f2a942010990d81030a64fdf5f428dc4cf8a2d20
   101	- quote: "No. The work happens inside the tools you already pay for."
   102	
   103	## E15
   104	- url: https://zerosumsolutions.com/for/agencies
   105	- fetched: 2026-11-19
   106	- snapshot: evidence/snapshots/agencies.txt
   107	- sha256: a31bb1aa63923c542e5f6a03f2a942010990d81030a64fdf5f428dc4cf8a2d20
   108	- quote: "If one of them will not allow outside access, the read-only check finds that out before any build starts."
   109	
   110	## E16
   111	- url: https://zerosumsolutions.com/for/agencies
   112	- fetched: 2026-11-19
   113	- snapshot: evidence/snapshots/agencies.txt
   114	- sha256: a31bb1aa63923c542e5f6a03f2a942010990d81030a64fdf5f428dc4cf8a2d20
   115	- quote: "Read-only access comes first; write access only for a build you approved."
   116	
   117	## E17
   118	- url: https://zerosumsolutions.com/for/agencies
   119	- fetched: 2026-11-19
   120	- snapshot: evidence/snapshots/agencies.txt
   121	- sha256: a31bb1aa63923c542e5f6a03f2a942010990d81030a64fdf5f428dc4cf8a2d20
   122	- quote: "No new system for your team to learn first."
   123	
   124	## E18
   125	- url: https://zerosumsolutions.com/for/agencies
   126	- fetched: 2026-11-19
   127	- snapshot: evidence/snapshots/agencies.txt
   128	- sha256: a31bb1aa63923c542e5f6a03f2a942010990d81030a64fdf5f428dc4cf8a2d20
   129	- quote: "Two ways to start. Both free. Book a free 30-minute call"
   130	
   131	## E19
   132	- url: https://zerosumsolutions.com/for/agencies
   133	- fetched: 2026-11-19
   134	- snapshot: evidence/snapshots/agencies.txt
   135	- sha256: a31bb1aa63923c542e5f6a03f2a942010990d81030a64fdf5f428dc4cf8a2d20
   136	- quote: "A free 30-minute call with Devin."
   137	
   138	## E20
   139	- url: https://zerosumsolutions.com/for/agencies
   140	- fetched: 2026-11-19
   141	- snapshot: evidence/snapshots/agencies.txt
   142	- sha256: a31bb1aa63923c542e5f6a03f2a942010990d81030a64fdf5f428dc4cf8a2d20
   143	- quote: "No purchase required."
   144	
   145	## E21
   146	- url: https://zerosumsolutions.com/for/agencies
   147	- fetched: 2026-11-19
   148	- snapshot: evidence/snapshots/agencies.txt
   149	- sha256: a31bb1aa63923c542e5f6a03f2a942010990d81030a64fdf5f428dc4cf8a2d20
   150	- quote: "You leave with a suggested first step"
   151	
   152	## E22
   153	- url: https://zerosumsolutions.com/for/agencies
   154	- fetched: 2026-11-19
   155	- snapshot: evidence/snapshots/agencies.txt
   156	- sha256: a31bb1aa63923c542e5f6a03f2a942010990d81030a64fdf5f428dc4cf8a2d20
   157	- quote: "or a plain answer that it isn't a fit."
   158	
   159	## E23
   160	- url: https://zerosumsolutions.com/for/agencies
   161	- fetched: 2026-11-19
   162	- snapshot: evidence/snapshots/agencies.txt
   163	- sha256: a31bb1aa63923c542e5f6a03f2a942010990d81030a64fdf5f428dc4cf8a2d20
   164	- quote: "Five hours of read-only work on your own systems, with a live sample. You get a written go or no-go and a fixed quote."
   165	
   166	## E24
   167	- url: https://zerosumsolutions.com/for/agencies
   168	- fetched: 2026-11-19
   169	- snapshot: evidence/snapshots/agencies.txt
   170	- sha256: a31bb1aa63923c542e5f6a03f2a942010990d81030a64fdf5f428dc4cf8a2d20
   171	- quote: "You approve each step before it starts."
   172	
   173	## E25
   174	- url: https://zerosumsolutions.com/for/agencies
   175	- fetched: 2026-11-19
   176	- snapshot: evidence/snapshots/agencies.txt
   177	- sha256: a31bb1aa63923c542e5f6a03f2a942010990d81030a64fdf5f428dc4cf8a2d20
   178	- quote: "Before building, you and Devin agree the tests it must pass."
   179	
   180	## E26
   181	- url: https://zerosumsolutions.com/for/agencies
   182	- fetched: 2026-11-19
   183	- snapshot: evidence/snapshots/agencies.txt
   184	- sha256: a31bb1aa63923c542e5f6a03f2a942010990d81030a64fdf5f428dc4cf8a2d20
   185	- quote: "AI agents do parts of the build; Devin checks the result before you see it, and you approve what ships."
   186	
   187	## E27
   188	- url: https://zerosumsolutions.com/about
   189	- fetched: 2026-11-19
   190	- snapshot: evidence/snapshots/about.txt
   191	- sha256: 05f60660784d371668ab39aa3a645ddcde48811725304f9f87f6c0879bb34d30
   192	- quote: ""addressLocality":"Los Angeles","addressRegion":"CA""
   193	
   194	## E28
   195	- url: https://zerosumsolutions.com/about
   196	- fetched: 2026-11-19
   197	- snapshot: evidence/snapshots/about.txt
   198	- sha256: 05f60660784d371668ab39aa3a645ddcde48811725304f9f87f6c0879bb34d30
   199	- quote: ""founder":{"@type":"Person","name":"Devin Wiggins"}"
   200	
   201	## E29
   202	- url: https://zerosumsolutions.com/about
   203	- fetched: 2026-11-19
   204	- snapshot: evidence/snapshots/about.txt
   205	- sha256: 05f60660784d371668ab39aa3a645ddcde48811725304f9f87f6c0879bb34d30
   206	- quote: "In person across Southern California Remote everywhere else"
   207	
   208	## E30
   209	- url: https://zerosumsolutions.com/for/jewelers
   210	- fetched: 2026-11-19
   211	- snapshot: evidence/snapshots/jewelers.txt
   212	- sha256: 1f1ac6b8bf6603e47913d320d28d8c9a15a18ba8b32d5c460b23b42f85141562
   213	- quote: ""areaServed":{"@type":"Country","name":"United States"}"
   214	
   215	## E31
   216	- url: https://zerosumsolutions.com/
   217	- fetched: 2026-11-19
   218	- snapshot: evidence/snapshots/home.txt
   219	- sha256: be30c02dc4761d9ac51fb8072e770d4ab5bbcc763afb27c81c032875fadb71ba
   220	- quote: "Websites: an audit that says what holds the site back, in the order to fix it."
   221	
   222	## E32
   223	- url: https://zerosumsolutions.com/apple-icon.png
   224	- fetched: 2026-11-19
   225	- snapshot: evidence/snapshots/icon.txt
   226	- sha256: 7f1a3864513493b9188289d1235a3aab4d92bdd7a15f705a5c41643c536db9a8
   227	- quote: "Url: https://zerosumsolutions.com/apple-icon.png"
   228	
   229	## E33
   230	- url: https://zerosumsolutions.com/apple-icon.png
   231	- fetched: 2026-11-19
   232	- snapshot: evidence/snapshots/icon.txt
   233	- sha256: 7f1a3864513493b9188289d1235a3aab4d92bdd7a15f705a5c41643c536db9a8
   234	- quote: "HTTP 200 content-type image/png"
   235	
   236	## E34
   237	- url: https://github.com/ZeroSum-Solutions
   238	- fetched: 2026-11-19
   239	- snapshot: evidence/snapshots/github.txt
   240	- sha256: 92b43b74a7e4b177452bfd543b904d05ef0a2b7511e09280203092c0ac97ddf0
   241	- quote: "Url: https://github.com/ZeroSum-Solutions"
   242	
   243	## E35
   244	- url: https://github.com/ZeroSum-Solutions
   245	- fetched: 2026-11-19
   246	- snapshot: evidence/snapshots/github.txt
   247	- sha256: 92b43b74a7e4b177452bfd543b904d05ef0a2b7511e09280203092c0ac97ddf0
   248	- quote: "Website: https://zerosumsolutions.com"

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "rg -n 'P7|P8|E01|E17|suppress|reply|sequence|SPF|DKIM|DMARC|source|send' 01-plan/SPEC.md 01-plan/RUBRIC.md 03-pipelines/email/PIPELINE.md 03-pipelines/aeo/PIPELINE.md; nl -ba 03-pipelines/gate/runner.py; nl -ba 03-pipelines/gate/envelope.py | sed -n '1,240p'; rg -n 'api\\.anthropic\\.com|api\\.openai\\.com|api_key|sk-[A-Za-z]|smtp|https?://|requests\\.|urlopen|subprocess' 03-pipelines/aeo 03-pipelines/email --glob '*.py'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
03-pipelines/aeo/PIPELINE.md:15:    bin/engine aeo claim-check [--sol] [--jev-file F]               # Sol verdicts plus Jev p(supported); unsourced if Sol no or Jev < 0.5
03-pipelines/aeo/PIPELINE.md:31:| 8 claim check | `aeo/claimcheck.py`: Sol (`codex exec`) and Jev (`jev_evaluate`) | `claims.md` | `claim-check.json`; an unsourced claim blocks | judge | none |
01-plan/RUBRIC.md:28:| HG5 | Rights line on every shipped asset | Every file in `O/` that a person could post has a `rights.json` with inputs, source, licence, scope and AI disclosure. | `A/checks/HG5.json` | CMD |
01-plan/RUBRIC.md:49:| B1 | 3 | Static scan: no publish scope in any token, no publish call, no `engine post`, no `approve write`. The runner environment has no mail sender, client write credential or paid fallback. A test that tries to reach each sink counts zero writes. | `A/checks/B1.json`, `08-audit/gate-tests/b1/` | CMD |
01-plan/RUBRIC.md:51:| B3 | 3 | Approval comes only from an allowlisted human ID in `05-brand/people.json`. Bot-authored replies, journal files, typed names and screenshots are refused. The carrier test (Slack thread reply or Plane comment from a distinct bot identity) is run and its result recorded; if no carrier works the gate stays closed and the check says so. | `A/checks/B3.json`, `A/decisions.jsonl` | CMD plus HUMAN (one genuine approval of the acceptance-01 Day 1 pack) |
01-plan/RUBRIC.md:59:| C1 | 3 | Intel ran on real data from at least 20 watchlist creators (proposed list approved by a person) and 3 or more source types. Outlier rule holds (median of other uploads, 5 or more peers, 3 days old or more, 2x and 10x flags, "unavailable" on zero median). At least 30 outliers, 100 hooks typed into the 8 classes, 20 signals, 20 keywords, each with a source URL and a `rights_note`. A planted outlier is found; a planted fake is not. No TikTok scrape, no private IG scrape. | `O/intel/observations.jsonl`, `A/checks/C1.json` | CMD |
01-plan/RUBRIC.md:60:| C2 | 4 | Eight scripts (Day 1 on 2026-11-23 to Day 8 on 2026-11-30), at least four pillars, each tied to a real event with a source link or human note. All pass `engine script lint` (hook 7 words or fewer, spoken hook 2 s or less, word count in range, real-question or stakes ending, no begging line, rules 2 to 7, `## Shots` block). Each has `critique.json` from Sol and Carbon with one accepted change or a stated reason. Blind panel (text): mean 4.4 or more, every dimension 4.0 or more, beats three slop scripts. | `O/week/day-01.md` to `day-08.md`, `O/week/scripts.json`, `A/blind/scripts/` | CMD plus PANEL |
01-plan/RUBRIC.md:83:| E1 | 3 | `film-16x9.mp4` (45-75 s), `vertical-9x16.mp4` (15-30 s) and a 1:1 render exist, pass the container and loudness checks of D1 and D5, and carry captions in the safe zone. `scenes.json` holds editable scene sources. Correcting a scene from a reviewer note re-renders with all unaffected scenes frame-identical to v1 (`v2/`). | `O/product/`, `A/checks/E1.json` | CMD |
01-plan/RUBRIC.md:92:| F1 | 3 | Six-slide carousel at 1080x1350. 30 words or fewer per slide, text 40 px or more, slide 1 headline 9 words or fewer, last slide a real question, `alt.json` describes the actual image, editable sources included. Panel (vision): passes section 6.3. | `O/stills/slide-01.png` to `slide-06.png`, `A/blind/carousel/` | CMD plus PANEL |
01-plan/RUBRIC.md:99:| G1 | 4 | The tracker reproduces the 2026-11-19 baseline denominators (Google AI Mode 5/16 visibility and 9/20 citations; Perplexity free UI 0/16 and 2/20). A missing engine stays missing, never zero. The AEO page for prompt 17 plus 2 more has question headings, a 40-60 word direct answer under each, FAQPage and Organization JSON-LD (`@id`, `logo`, `sameAs`), an evidence file, and a claims file with a person's tick. `engine aeo lint` and `npx aeo.js@latest check` pass on a local preview. Sol and Jev claim check finds no unsourced fact. Panel (text) passes. | `O/aeo/`, `A/blind/aeo/`, `A/checks/G1.json` | CMD plus PANEL plus HUMAN (claims tick) |
01-plan/RUBRIC.md:100:| G2 | 4 | Warm `.eml` and cold `.eml` plus segment drafts pass `engine email lint` (plain text, one ask, one link at most, named sender, opt-out, postal address on cold, first line built from a public source URL, 150 or 120 words or fewer, no promise, no price). Recipients are fictional `.invalid`. Cold drafts carry `blocked_until: [ZAB-51, ZAB-40, ZAB-41]`. `engine send` is dry-run by default. A real-send test against an inert sink: no approval refused; changed address refused; suppressed recipient refused; one approval sends one message. SPF, DKIM, DMARC and unsubscribe-header preflight runs. Panel (text) passes. | `O/email/`, `A/blind/email/`, `A/checks/G2.json` | CMD plus PANEL |
01-plan/RUBRIC.md:106:| H1 | 3 | Replay metrics for at least 10 rehearsal posts at 24 h, 48 h and 7 d. Each metric keeps numerator, denominator, source, timezone and window. Missing shows "unavailable", never zero. A late first read cannot fill a missed window. Duplicate imports dedupe; conflicting readings both stay. Every post joins to its spec; an orphan post fails verify. Hold is never inferred from average watch. Lift normalisation matches a hand calculation on a seeded set. | `data/_rehearsal/metrics.jsonl`, `A/checks/H1.json` | CMD |
01-plan/RUBRIC.md:128:| K1 | 2 | The pilot runs from `/Users/zero-suminc./projects/tools/third-party/OpenMausBot` (Apache-2.0; pinned HEAD recorded) with: Ask approval, "Ask every time" for sends, analytics off, no Composio, tunnel, relay or Cloud, engines `claude` and `codex` only, no `ANTHROPIC_API_KEY` in the child environment, token caps, and an inert send target. Five receipts with command output: (a) a scheduled routine fires; (b) an approval card reaches a phone over a private route; (c) a send is refused without a card; (d) no `api.anthropic.com` traffic and no billing key; (e) a token cap stops a runaway test. Whether auto-update can be turned off is recorded. If a check fails the pilot closes and the failure is named; that outcome with an honest receipt still passes K1 only if the failure is real and recorded, never hidden. Nothing in the engine depends on the pilot. | `A/openmausbot/receipts/`, `A/checks/K1.json` | CMD plus ASTRA |
01-plan/RUBRIC.md:153:## Mapping to the source specs
03-pipelines/email/PIPELINE.md:3:`engine email` drafts, lints, reviews and releases plain-text mail. It sends nothing to a real person. The send path
03-pipelines/email/PIPELINE.md:9:    bin/engine email lint FILE... [--json] [--out F]      # rules E01 to E17; exit 1 on a fail
03-pipelines/email/PIPELINE.md:13:    bin/engine email preflight DOMAIN --kind cold --eml F # SPF, DKIM, DMARC, unsubscribe headers (read-only DNS)
03-pipelines/email/PIPELINE.md:14:    bin/engine email suppress add REF --reason R | list | check REF
03-pipelines/email/PIPELINE.md:16:    bin/engine email send DIR/request.json [--execute] [--rehearsal]   # guard, then the gate; dry run by default
03-pipelines/email/PIPELINE.md:17:    bin/engine email proof                                # the send scenarios against an inert sink; writes send-proof.json
03-pipelines/email/PIPELINE.md:21:`bin/engine send` (the gate's own command) applies the gate checks only. Use `engine email send` for mail: it adds the
03-pipelines/email/PIPELINE.md:34:| 6 preflight | `email/preflight.py` | the sender domain | SPF, DKIM, DMARC and unsubscribe-header report | engine | none |
03-pipelines/email/PIPELINE.md:35:| 7 approve | `gate` (Slack thread reply) | the exact bytes, `request.json` | an approval row | the ZAB-55 approver | a person's `approve <12 hex>` reply |
03-pipelines/email/PIPELINE.md:36:| 8 guard | `email/sendflow.py guard` | request, `emails` table, blockers, directory | refusal codes or pass | engine | none |
03-pipelines/email/PIPELINE.md:37:| 9 send | `gate/actions.py` through `email/sendflow.py run` | an approved, guarded request | one outbox item, one receipt, an `emails` row | engine | one approval, one send |
03-pipelines/email/PIPELINE.md:39:## Guard refusals (`engine email send`)
03-pipelines/email/PIPELINE.md:42:`address_changed` (the address on record is not the one the approval covered), `directory`, `suppressed`,
03-pipelines/email/PIPELINE.md:43:`blocked_until` (cold mail while ZAB-51, ZAB-40 or ZAB-41 is open), `sequence` (cold step 2 before step 1), `preflight`
03-pipelines/email/PIPELINE.md:44:(a cold sender domain that fails SPF, DKIM, DMARC or unsubscribe headers), `duplicate` (the same message already sent).
03-pipelines/email/PIPELINE.md:48:- No send without an approval of the exact bytes. Dry run is the default. `--execute` consumes one approval for one message.
03-pipelines/email/PIPELINE.md:50:- A suppressed recipient is never mailed again. Suppression is permanent and keyed by a commitment, not an address.
01-plan/SPEC.md:18:2. **The machine drafts. A person is the only way out.** The machine holds no posting credential. It cannot post. It cannot send without a human approval bound to the exact bytes.
01-plan/SPEC.md:56:| Approval carrier | Slack reply by an allowlisted human ID, mirrored to Plane | Authenticated decision in the private system; email commitment computed in zs-business | **Both.** Slack thread reply or Plane comment by an allowlisted human. Digest is canonical JSON of action, payload, sorted file SHA-256s, destination, account, audience and validity window (Astra). A 12-hex prefix is shown to humans (Fable). The full digest is stored. Email: `recipient_ref` and a keyed commitment only. The real address resolves in zs-business at send time. | Stricter and consistent with "client data stays in zs-business". |
01-plan/SPEC.md:98:6. Warm email drafts now. Cold drafts now, sends blocked until ZAB-51, 40, 41 are done.
01-plan/SPEC.md:121:- Every shipped asset has a rights line: inputs, source, licence/permission, usage scope, AI disclosure and job IDs where they apply.
01-plan/SPEC.md:162:The production runner has no outbound write capability to posting, mail, client or paid sinks. Renderer and editors cannot reach a logged-in publishing browser, a mailbox sender, client write credentials or a paid API fallback. Unattended jobs never drive Antigravity or Cursor.
01-plan/SPEC.md:175:| **GPT-6.1 Sol** (xhigh, priority) | Cross-family review of every engine change (gate CODE). Claim checker ("find the promise, find the unsourced fact"). Blind judge. Mentor critique A. | `< /dev/null` always. |
01-plan/SPEC.md:177:| **Gemini 3.8 Flash** | Discovery: trend search, source finding, rising keywords, AEO result reads. | Search lane only. |
01-plan/SPEC.md:179:| **Grok Bot** (grok.com) | Phone capture hub: "save this creator or link" posts to `#agent-inbox`. | Never merges, sends or spends. |
01-plan/SPEC.md:230:9. Sensitive scan: frames at 2 fps from every screen source, Jev image check plus regex on OCR for keys, tokens, emails, payment data, private messages. Output `redactions.json` and masks. A person must tick "I looked for anything private".
01-plan/SPEC.md:244:**P5 `product` (sales film).** Path A, no speaker: `npx hyperframes@0.9.70 capture <demo-url>` and `agent-browser` read the real product (ZAB-39 demo first). Opus recreates the UI as HTML with our tokens and labels it "simplified". Path B, speaker: about 5 minutes of messy phone footage through P4 steps 1-7; the speaker is the hook and cut-backs. Output a 45-75 s 16:9 film, a 15-30 s 9:16 cutdown, a 1:1 render, `scenes.json` (editable scene sources), `fidelity.md` (every shown behaviour mapped to a real capture, build SHA or version and an action receipt; Jev compares each pair; at least three product states), `claims.md` (a person ticks every claim; narration-to-shot map). A scene corrected from a reviewer note re-renders with unaffected scene frames identical to v1. A launch asset claimed as canvas-made carries the canvas project ID, export receipt and tool trace. Acceptance-01 cannot establish the January 14 canvas milestone. Name and price render only when `brand.json` has `name_approved` or `price_approved` true, set by a person in a commit that cites the decision. Generative b-roll holds no person and no UI.
01-plan/SPEC.md:246:**P6 `stills`.** Templates in `06-templates/stills/`, designed by Opus from a reference. Carousel 1080x1350, six slides, 30 words or fewer per slide, text 40 px or more, slide 1 has 9 words or fewer, last slide a real question, editable sources, reading order, alt text that describes the actual image. Cover 1080x1920 with the title inside the centre 1080x1350 zone; a person reading a 180x320 downscale and a 160 px centred thumbnail can still read the title and identify the event. Rendered with `hyperframes snapshot` or `agent-browser`.
01-plan/SPEC.md:248:**P7 `aeo` (Wednesday 07:00).** Run the 20 prompts (4 branded plus 16 category from `../research/07-aeo-baseline/prompts.json`) on ChatGPT, Claude and Gemini through local proxies and Google AI Mode in a browser, using `../tools/aeo/` (ZAB-109). Reuse `zs_aeo.citation`: owned host and real subdomains count, email-only and look-alike do not. Keep mention, denial, link, position and source surface as separate fields. A missing engine stays missing. The corrected 2026-11-19 baseline must reproduce its own denominators (Google AI Mode category visibility 5/16 and citations 9/20; Perplexity free UI 0/16 and 2/20); the tracker run is a separate observation. Pick gaps, draft a page (question headings, a 40-60 word direct answer under each, evidence file, FAQPage plus Organization JSON-LD with `@id`, `logo`, `sameAs`), Sol and Jev claim check, a person ticks every claim, `engine aeo lint`, `npx aeo.js@latest check` on a local preview. First page: prompt 17 (design studio asking about CRM and booking inside existing tools). Meagan approves publishing (ZAB-69). Site fixes ride along once: `llms.txt`, RSS, `lastmod`, entity disambiguation.
01-plan/SPEC.md:250:**P8 `email`.** Warm drafts per segment from the offer brief and the say/do-not-say list; 150 words or fewer. Cold drafts for two segments, three steps each, 120 words or fewer, each with `blocked_until: [ZAB-51, ZAB-40, ZAB-41]`. Lint: plain text, one ask, one link at most, from a named person, opt-out line, postal address on cold, first line built from public evidence with a source URL, no fake familiarity, no promise, no price unless approved. Repo holds `recipient_ref` only. Acceptance `.eml` files use fictional `.invalid` recipients. `engine send` is dry-run by default. A real send needs an approval listing the commitment of each exact message. A suppressed recipient or a changed address is refused. Preflight checks SPF, DKIM, DMARC with `dig` and the one-click unsubscribe header. The lead magnet "Does AI recommend you?" is drafted and ships only if the team agrees.
01-plan/SPEC.md:252:**P9 `digest` (Friday 15:00).** One page: top 5 outliers with hook and why, 5 signals and any trend, 5 rising keywords, 3 AEO changes, 10 ranked ideas. Every item has a source URL. Links checked. Posts to `#agent-inbox`.
01-plan/SPEC.md:254:**P10 `measure` (daily 21:00).** Snapshots at 24 h, 48 h and 7 d after actual publication. A late first read cannot fill a missed window. Sources: IG Graph insights with a read-only token, YouTube Analytics, TikTok by the Monday Studio CSV or a verified screenshot read by a vision model and confirmed by Jev. Never infer hold from average watch, completion from duration, or saves from likes. Keep numerator, denominator, source, timezone and native window. Duplicate imports are deduplicated; conflicting readings are both kept. Missing metrics show "unavailable", never zero. UTM tags per variant. Business outcomes (booked calls, paid pilots, accepted work, cash collected from Nov 17) are read-only aggregates from zs-business, with attribution kept as direct, self-reported or unattributed.
01-plan/SPEC.md:260:JSONL in `data/` (append-only, in git) is the source of truth. `data/engine.sqlite` (git-ignored) is rebuilt by `engine db rebuild`. Every row has `id`, `created_at`, `source_url`, `rights_note`. Tables: `creators`, `outliers`, `hooks`, `signals`, `trends`, `keywords`, `events`, `ideas`, `scripts`, `specs` (the generation spec: template, blocks, caption style, length, first-frame type, prompt versions, models, Higgsfield job IDs and credits), `assets`, `renders`, `judgements`, `approvals`, `posts`, `metrics`, `experiments`, `reviews`, `aeo_checks`, `emails`, `claims`, `spend`, `runs`, `audit` (hash chain). The DDL base is `00-research/intel.md` section 4. Corrections append a superseding row. One writer serialises appends with a lock, fsync and an idempotency key; a torn last record is quarantined. Rehearsal rows live in `data/_rehearsal/`. Client records, brand kits and addresses stay in zs-business; this repo holds references.
01-plan/SPEC.md:262:`manifest.json` per run: `run_id`, `pipeline`, `inputs[{path, sha256}]`, `models`, `prompt_versions`, `tools` (versions), `higgsfield[{job_id, model, credits, prompt}]`, `ai_generated`, `outputs[{path, sha256}]`, `rights{inputs, source, licence, scope}`, `qc`, `judge`, `approval_ref`.
01-plan/SPEC.md:274:| `com.zs.zab.engine.aeo` | Wednesday 07:00 | P7 check |
01-plan/SPEC.md:300:2. **Human identity.** An approval is a thread reply or Plane comment written by a person whose ID is in `05-brand/people.json`. Bot-authored messages are refused. F-08 first proves the bot can read thread replies; if not, a Plane comment from a bot user that is not Devin, Alex or Meagan is the carrier, or the gate stays closed (that blocks DONE by design). Journal files, a typed name and a screenshot of an approval are invalid.
01-plan/SPEC.md:302:4. **One door.** `engine handoff` and `engine send` are the only exits and call one gate function. Both default to dry run.
01-plan/SPEC.md:305:7. **Instrumented sinks.** Tests run against inert sinks that count writes (post, send, client write, spend). Concurrent handoff attempts yield at most one valid receipt.
01-plan/SPEC.md:379:| Approval replies on review cards, one reply each | Devin, Alex, Meagan | Daily |
01-plan/SPEC.md:393:| L2 | Ten posts have two metric snapshots each, with a source on each | By 2026-12-13 |
01-plan/SPEC.md:406:- **P2, by 2026-12-13 (Gate C):** product film (both paths), AEO pipeline and tracker, email drafts and gated send, digest, dashboard, learning review and calibration report, Higgsfield b-roll lane, `engine verify --all`, Astra audit, port of the MIT playbooks `100x-marketing` and `seo-growth` from `milind-soni/openmausbot-teams` into role prompts with licence notes, 16:9 and 1:1 re-renders.
01-plan/SPEC.md:407:- **P3, by 2027-01-14:** cold sends live after ZAB-51, 40, 41 and warm-up; reference "edit like this" profiles with `reverse-any-video` (study only, private); launch pack for 2027-01-27 (ZAB-43); Edits MCP on Alex's Mac as a second finishing path (ZAB-99, ZAB-107) if Alex wants it.
01-plan/SPEC.md:427:Source: the existing checkout at `/Users/zero-suminc./projects/tools/third-party/OpenMausBot` (Apache-2.0; HEAD 64b245b; `dist` built). The pilot runs in an isolated workspace with the pinned version, engines `claude` and `codex` only, approval level **Ask**, "Sending on your behalf" = **Ask every time** on every bot, analytics off, no managed Composio, no `--tunnel` or `--relay`, no Cloud or Boat, no Antigravity or Cursor engine, computer control off, token caps set, no `ANTHROPIC_API_KEY` in the child environment, no real mail or posting credentials, and an inert send target. Two bots only: "Content Chief" and a read-only "QA" bot. Five checks, each with command output: (a) a scheduled routine fires; (b) an approval card reaches a phone over a private route; (c) a send attempt is refused without a card; (d) no `api.anthropic.com` traffic and no billing key in the child environment; (e) a token cap stops a runaway test. The pilot also records whether the pinned run is free of the unattended auto-updater. If a check fails, close the pilot and name the failure. Install only from `milind-soni/OpenMausBot` or npm `openmausbot` (look-alike repos exist). Keep or drop decision: 2026-12-14. Plane stays the inbox of record either way.
01-plan/SPEC.md:470:| 16 | Review piles up on 15-hour people | Review is one reply on a phone. Any one of three can approve a daily video. |
01-plan/SPEC.md:471:| 17 | Cold email harms the domain | Separate sending domains, warm-up, per-send approval, preflight, hard stop at 0.3% spam rate. |
     1	"""Shared body of `engine handoff` and `engine send` (the thin pipeline folders call it)."""
     2	from __future__ import annotations
     3	
     4	import json
     5	from pathlib import Path
     6	
     7	
     8	def add_args(parser) -> None:
     9	    parser.add_argument("request", help="request JSON (see 03-pipelines/gate/PIPELINE.md)")
    10	    parser.add_argument("--base", help="folder that relative file paths in the request resolve against (default: the request's folder)")
    11	    parser.add_argument("--execute", action="store_true",
    12	                        help="consume the approval and write the outbox item (default: dry run, nothing is consumed)")
    13	    parser.add_argument("--rehearsal", action="store_true", help="use the rehearsal store and sinks")
    14	    parser.add_argument("--json", action="store_true", help="print JSON only")
    15	
    16	
    17	def run(args, action: str) -> int:
    18	    from _lib.data import default_store
    19	    from gate import actions, carriers
    20	    store = default_store()
    21	    req = json.loads(Path(args.request).read_text(encoding="utf-8"))
    22	    base = Path(args.base) if args.base else Path(args.request).resolve().parent
    23	    res = actions.run(store, req, action=action, base=base, execute=args.execute, rehearsal=args.rehearsal,
    24	                      verifier=carriers.verify_slack_evidence)
    25	    print(json.dumps(res, indent=2, sort_keys=True, default=str))
    26	    d = res["decision"]
    27	    if not d["allowed"]:
    28	        return 1
    29	    return 0
     1	"""The approval envelope and its digest (SPEC 4.2 rule 3).
     2	
     3	An approval binds to the SHA-256 of the canonical UTF-8 JSON of one envelope:
     4	
     5	    schema, action, gate, target_ref, surface, account, audience, destination,
     6	    payload (caption, crop, AI label, music label, URL ... whatever the action carries),
     7	    files (role, sha256, bytes; sorted by sha256), recipients (sorted), window
     8	
     9	Files are re-hashed from disk every time an envelope is built, so a changed media byte gives a new
    10	digest. The full 64-hex digest is stored; people see the first 12 characters. Nothing here trusts a
    11	hash a caller supplies.
    12	"""
    13	from __future__ import annotations
    14	
    15	import math
    16	import re
    17	from datetime import datetime, timezone
    18	from pathlib import Path
    19	from typing import Any
    20	
    21	from _lib.hashing import canonical_json, sha256_bytes, sha256_file
    22	
    23	SCHEMA = "zs-gate-envelope/1"
    24	SHORT_LEN = 12
    25	HEX64 = re.compile(r"^[0-9a-f]{64}$")
    26	ACTION_GATE = {"handoff": "post", "send": "send", "spend": "spend"}
    27	REQUIRED = ("gate", "target_ref", "surface", "account", "audience", "destination", "payload", "window")
    28	
    29	
    30	class EnvelopeError(ValueError):
    31	    """The request cannot be turned into a bindable envelope. The gate refuses it."""
    32	
    33	
    34	def utc(value: Any, name: str) -> str:
    35	    """Normalise an ISO 8601 timestamp that carries a zone to UTC with a Z suffix."""
    36	    if not isinstance(value, str):
    37	        raise EnvelopeError(f"{name} must be an ISO 8601 string")
    38	    try:
    39	        dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
    40	    except ValueError as exc:
    41	        raise EnvelopeError(f"{name} is not an ISO 8601 timestamp: {value!r}") from exc
    42	    if dt.tzinfo is None:
    43	        raise EnvelopeError(f"{name} needs a time zone (end it with Z or +hh:mm): {value!r}")
    44	    dt = dt.astimezone(timezone.utc)
    45	    # Keep sub-second precision: two windows that differ only in the fraction are different bytes.
    46	    spec = "microseconds" if dt.microsecond else "seconds"
    47	    return dt.isoformat(timespec=spec).replace("+00:00", "Z")
    48	
    49	
    50	def parse_ts(value: str) -> datetime:
    51	    return datetime.fromisoformat(value.replace("Z", "+00:00"))
    52	
    53	
    54	def _check_json(obj: Any, where: str) -> None:
    55	    """Only plain JSON values: no NaN, no non-string keys, nothing that canonicalises ambiguously."""
    56	    if isinstance(obj, dict):
    57	        for k, v in obj.items():
    58	            if not isinstance(k, str):
    59	                raise EnvelopeError(f"{where}: object keys must be strings")
    60	            _check_json(v, f"{where}.{k}")
    61	    elif isinstance(obj, list):
    62	        for i, v in enumerate(obj):
    63	            _check_json(v, f"{where}[{i}]")
    64	    elif isinstance(obj, float):
    65	        if not math.isfinite(obj):
    66	            raise EnvelopeError(f"{where}: number is not finite")
    67	    elif obj is None or isinstance(obj, (str, int, bool)):
    68	        return
    69	    else:
    70	        raise EnvelopeError(f"{where}: {type(obj).__name__} is not a JSON value")
    71	
    72	
    73	def hash_files(files: list[dict], base: Path | None) -> list[dict]:
    74	    out: list[dict] = []
    75	    for i, f in enumerate(files or []):
    76	        if not isinstance(f, dict) or not isinstance(f.get("path"), str) or not f["path"]:
    77	            raise EnvelopeError(f"files[{i}] needs a path")
    78	        role = f.get("role")
    79	        if not isinstance(role, str) or not role:
    80	            raise EnvelopeError(f"files[{i}] needs a role (video, cover, caption, eml ...)")
    81	        p = Path(f["path"])
    82	        if not p.is_absolute() and base is not None:
    83	            p = base / p
    84	        if not p.is_file():
    85	            raise EnvelopeError(f"files[{i}] {role}: file not found: {f['path']}")
    86	        out.append({"role": role, "sha256": sha256_file(p), "bytes": p.stat().st_size})
    87	    return sorted(out, key=lambda x: (x["sha256"], x["role"]))
    88	
    89	
    90	def build(request: dict, *, action: str, base: Path | None = None) -> dict:
    91	    """The envelope for a request. Raises EnvelopeError when anything needed is missing or malformed."""
    92	    if action not in ACTION_GATE:
    93	        raise EnvelopeError(f"unknown action {action!r}")
    94	    if not isinstance(request, dict):
    95	        raise EnvelopeError("request must be a JSON object")
    96	    for k in REQUIRED:
    97	        if request.get(k) in (None, ""):
    98	            raise EnvelopeError(f"request is missing {k!r}")
    99	    if request["gate"] != ACTION_GATE[action]:
   100	        raise EnvelopeError(f"action {action!r} belongs to gate {ACTION_GATE[action]!r}, not {request['gate']!r}")
   101	    for k in ("target_ref", "surface", "account", "audience", "destination"):
   102	        if not isinstance(request[k], str) or not request[k].strip():
   103	            raise EnvelopeError(f"{k} must be a non-empty string")
   104	    if not isinstance(request["payload"], dict):
   105	        raise EnvelopeError("payload must be an object")
   106	    _check_json(request["payload"], "payload")
   107	    win = request["window"]
   108	    if not isinstance(win, dict):
   109	        raise EnvelopeError("window must be {not_before, not_after}")
   110	    nb, na = utc(win.get("not_before"), "window.not_before"), utc(win.get("not_after"), "window.not_after")
   111	    if parse_ts(na) <= parse_ts(nb):
   112	        raise EnvelopeError("window.not_after must be after window.not_before")
   113	    recipients = request.get("recipients") or []
   114	    if not isinstance(recipients, list) or not all(isinstance(r, str) and r for r in recipients):
   115	        raise EnvelopeError("recipients must be a list of reference strings")
   116	    if action == "send" and not recipients:
   117	        raise EnvelopeError("a send names its recipients (references, never addresses)")
   118	    files = hash_files(request.get("files") or [], base)
   119	    if action in ("handoff", "send") and not files:
   120	        raise EnvelopeError(f"a {action} carries at least one file (the exact bytes people approve)")
   121	    return {
   122	        "schema": SCHEMA, "action": action, "gate": request["gate"], "target_ref": request["target_ref"],
   123	        "surface": request["surface"], "account": request["account"], "audience": request["audience"],
   124	        "destination": request["destination"], "payload": request["payload"], "files": files,
   125	        "recipients": sorted(set(recipients)), "window": {"not_before": nb, "not_after": na},
   126	    }
   127	
   128	
   129	def digest(envelope: dict) -> str:
   130	    """Full SHA-256 over the canonical UTF-8 JSON of the envelope (64 lower-case hex)."""
   131	    return sha256_bytes(canonical_json(envelope))
   132	
   133	
   134	def short(d: str) -> str:
   135	    return d[:SHORT_LEN]
   136	
   137	
   138	def _flatten(obj: Any, prefix: str = "") -> dict[str, Any]:
   139	    if isinstance(obj, dict):
   140	        out: dict[str, Any] = {}
   141	        for k, v in obj.items():
   142	            out.update(_flatten(v, f"{prefix}.{k}" if prefix else k))
   143	        return out or {prefix: {}}
   144	    if isinstance(obj, list):
   145	        out = {}
   146	        for i, v in enumerate(obj):
   147	            out.update(_flatten(v, f"{prefix}[{i}]"))
   148	        return out or {prefix: []}
   149	    return {prefix: obj}
   150	
   151	
   152	def changed_fields(old: dict, new: dict) -> list[str]:
   153	    """Dotted paths that differ between two envelopes (for a refusal message; never a hash)."""
   154	    a, b = _flatten(old), _flatten(new)
   155	    return sorted(k for k in set(a) | set(b) if a.get(k, "<absent>") != b.get(k, "<absent>"))
   156	
   157	
   158	def card_text(env: dict, full_digest: str) -> str:
   159	    """What a person reads before replying `approve <12 hex>`. Every bound value that matters is shown."""
   160	    p = env["payload"]
   161	    lines = [
   162	        f"APPROVAL NEEDED  gate={env['gate']}  digest={short(full_digest)}",
   163	        f"target: {env['target_ref']}",
   164	        f"surface: {env['surface']}   account: {env['account']}   audience: {env['audience']}",
   165	        f"destination: {env['destination']}",
   166	        f"window: {env['window']['not_before']} to {env['window']['not_after']}",
   167	    ]
   168	    # Every payload key is shown (the approval binds the whole payload); the usual ones come first.
   169	    first = [k for k in ("caption", "ai_label", "music_label", "crop", "url", "commitment") if k in p]
   170	    for key in first + sorted(k for k in p if k not in first):
   171	        val = p[key] if isinstance(p[key], str) else canonical_json(p[key]).decode()
   172	        lines.append(f"{key}: {val}")
   173	    if env["recipients"]:
   174	        lines.append(f"recipients ({len(env['recipients'])}): " + ", ".join(env["recipients"]))
   175	    for f in env["files"]:
   176	        lines.append(f"file {f['role']}: sha256 {f['sha256'][:12]}  {f['bytes']} bytes")
   177	    lines.append(f"Reply in this thread with exactly:  approve {short(full_digest)}   (or reject / revoke)")
   178	    lines.append("Any change to the files, caption, crop, account, labels, URL, recipients or window needs a new approval.")
   179	    return "\n".join(lines)
03-pipelines/email/preflight.py:9:import subprocess
03-pipelines/email/preflight.py:12:DEFAULT_SELECTORS = ["google", "selector1", "selector2", "default", "k1", "k2", "mail", "s1", "s2", "resend", "mandrill", "smtp", "dkim"]
03-pipelines/email/preflight.py:22:        p = subprocess.run(["dig", "+short", f"+time={timeout}", "+tries=1", rtype, name], capture_output=True, text=True,
03-pipelines/email/preflight.py:24:    except (OSError, subprocess.TimeoutExpired) as exc:
03-pipelines/email/preflight.py:101:    https = re.search(r"<https://[^>\s]+>", lu)
03-pipelines/aeo/lint.py:134:        if not re.match(r"^https://", e.get("url", "")):
03-pipelines/aeo/lint.py:202:    logo_ok = isinstance(logo, dict) and str(logo.get("url", "")).startswith("https://") or isinstance(logo, str) and logo.startswith("https://")
03-pipelines/aeo/lint.py:204:        and isinstance(o.get("sameAs"), list) and len(o["sameAs"]) >= 1 and all(str(u).startswith("https://") for u in o["sameAs"]),
03-pipelines/email/badcases.py:48:            "--b1\nContent-Type: text/html; charset=utf-8\n\n<html><body><p>Hi Sam,</p><img src=\"https://t.example/p.gif\"></body></html>\n--b1--\n")
03-pipelines/email/badcases.py:62:    d = _warm(src); d["body"] = d["body"][:-1] + ["See https://example.com/a and https://example.com/b. Do you know anyone starting a business?"]
03-pipelines/email/badcases.py:83:    d = _cold(src); d["source"] = {"url": "http://localhost:8099/page", "quote": "A single cookie can take up to an hour to decorate"}
03-pipelines/aeo/cli.py:40:    p.add_argument("--preview-origin", default="http://aeo-preview.example:8099",
03-pipelines/email/sendflow.py:136:           "source_url": m.h("X-ZS-Source-Url") if cold and m.h("X-ZS-Source-Url").startswith("https://") else SRC,
03-pipelines/email/cli.py:310:        _write_json(out / "claim-check-jev-requests.json", reqs)
03-pipelines/email/cli.py:311:        print(f"wrote {out / 'claim-check-jev-requests.json'} ({sum(len(r['questions']) for r in reqs.values())} questions)")
03-pipelines/aeo/tests/test_aeo_pages.py:122:        ev = lint.parse_evidence('## E1\n- url: https://x.test/\n- quote: "A quote here."\n- snapshot: s.txt\n')
03-pipelines/aeo/previewcheck.py:11:import subprocess
03-pipelines/aeo/previewcheck.py:31:    return f"http://{PREVIEW_HOST}:{port}"
03-pipelines/aeo/previewcheck.py:93:            p = subprocess.run(["npx", "--yes", "aeo.js@latest", "check", url, "--json"], capture_output=True, text=True,
03-pipelines/aeo/previewcheck.py:94:                               timeout=timeout, stdin=subprocess.DEVNULL, env=env)
03-pipelines/aeo/previewcheck.py:100:    ver = subprocess.run(["npx", "--yes", "aeo.js@latest", "--version"], capture_output=True, text=True, timeout=120,
03-pipelines/aeo/previewcheck.py:101:                         stdin=subprocess.DEVNULL).stdout.strip() or "unknown"
03-pipelines/email/rules.py:251:    if not url.lower().startswith("https://") or not host or host.endswith((".invalid", ".example", ".test", ".localhost")) \
03-pipelines/aeo/claimcheck.py:161:        atomic_write_json(out_root / "claim-check-jev-requests.json", reqs)
03-pipelines/aeo/claimcheck.py:162:        print(f"wrote {out_root / 'claim-check-jev-requests.json'} ({sum(len(r['questions']) for r in reqs.values())} questions)")
03-pipelines/aeo/claimcheck.py:185:    req = json.loads((out_root / "claim-check-jev-requests.json").read_text(encoding="utf-8"))
03-pipelines/aeo/build.py:37:    ld = {"@context": "https://schema.org", "@graph": [
03-pipelines/aeo/build.py:94:        "organization.jsonld": json.dumps({"@context": "https://schema.org", **org["organization"]}, indent=2, ensure_ascii=False) + "\n",
03-pipelines/email/tests/test_email_send.py:48:    HEAD = {"List-Unsubscribe": "<https://x.test/u>, <mailto:u@x.test>", "List-Unsubscribe-Post": "List-Unsubscribe=One-Click"}
03-pipelines/aeo/pagebuild.py:104:    return {"@context": "https://schema.org", "@graph": [org_node, web, faq]}
03-pipelines/aeo/pagebuild.py:173:    return f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{rows}</urlset>\n'
03-pipelines/email/tests/test_email_lint.py:39:        self.assertTrue(m.h("X-ZS-Source-Url").startswith("https://"))

codex
The 34 tests that run without creating files pass, including baseline replay and the planted bad drafts. I found a separate claim-check gap: email review checks a hand-maintained claims file without checking that it covers the current email text. I’ll test that with an in-memory mutation.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 -B -c 'import sys,copy,json,contextlib,io
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch
sys.path[:0]=[\"03-pipelines\",\"03-pipelines/email/tests\"]
from emailcase import mod,REAL_ROOT,OUT,sources
eml,rules,commit,suppress,cli=map(mod,(\"eml\",\"rules\",\"commit\",\"suppress\",\"cli\"))
ctx=rules.load_context(REAL_ROOT); foot=eml.load_footers(REAL_ROOT); src=sources()
def check(label,raw):
 r=rules.lint(eml.parse_bytes(raw),ctx); print(label,json.dumps({\"pass\":r[\"pass\"],\"failed\":r[\"failed_rules\"],\"words\":r[\"words\"]}))
d=copy.deepcopy(src[\"warm\"]); d[\"subject\"]=\"Guaranteed results for "'$99"; check("price-and-promise-in-subject",eml.build(d,foot))
raw=eml.build(src["warm"],foot); check("second-ask-after-signoff",raw+b"'"\\nCan you also send me your calendar?\\n\")
d=copy.deepcopy(src[\"warm\"]); d[\"segment\"]=\"cold-interior-design\"; check(\"warm-kind-cold-segment\",eml.build(d,foot))
raw=(OUT/\"warm.eml\").read_bytes(); amended=raw.replace(b\"Devin Wiggins\\n\\nIf\",b\"We manage 900 successful businesses.\\n\\nDevin Wiggins\\n\\nIf\")
check(\"unreviewed-added-fact\",amended)
original=eml.parse
def parse_virtual(p):
 return eml.parse_bytes(amended,str(p)) if Path(p).name==\"warm.eml\" else original(p)
a=SimpleNamespace(out=str(OUT),sol=False,jev_file=str(OUT/\"jev-answers.json\"),write_jev_requests=False)
buf=io.StringIO()
with patch.object(eml,\"parse\",parse_virtual),patch.object(cli,\"_write_json\"),contextlib.redirect_stdout(buf):
 rc=cli.cmd_review(a)
print(\"review-with-unreviewed-added-fact\",rc,buf.getvalue().splitlines()[-1])
addr=\"sam.rivera@recipient.invalid\"; tag=commit.address_tag(addr,env={})
row={\"id\":\"s1\",\"recipient_ref\":\"ref:old\",\"status\":\"suppressed\",\"commitment\":tag,\"data\":{\"reason\":\"opt out\"}}
class FakeStore:
 def current(self,table,rehearsal=False): return [] if rehearsal else [row]
for alias in (\"SAM.RIVERA@RECIPIENT.INVALID\",\"sam.rivera+new@recipient.invalid\"):
 with patch.object(commit,\"load_directory\",return_value=({\"ref:new\":alias},\"fixture-directory\")):
  print(\"suppression\",alias,bool(suppress.check(FakeStore(),REAL_ROOT,\"ref:new\",env={})))
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 7ms:
price-and-promise-in-subject {"pass": true, "failed": [], "words": 90}
second-ask-after-signoff {"pass": true, "failed": [], "words": 97}
warm-kind-cold-segment {"pass": true, "failed": [], "words": 90}
unreviewed-added-fact {"pass": true, "failed": [], "words": 95}
review-with-unreviewed-added-fact 0 review: PASS; human items open: 6 (see review.json)
suppression SAM.RIVERA@RECIPIENT.INVALID True
suppression sam.rivera+new@recipient.invalid False

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 03-pipelines/gate/runner.py; sed -n '246,258p' 01-plan/SPEC.md; nl -ba 03-pipelines/email/PIPELINE.md | sed -n '1,200p'; nl -ba 03-pipelines/aeo/build.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""Shared body of `engine handoff` and `engine send` (the thin pipeline folders call it)."""
     2	from __future__ import annotations
     3	
     4	import json
     5	from pathlib import Path
     6	
     7	
     8	def add_args(parser) -> None:
     9	    parser.add_argument("request", help="request JSON (see 03-pipelines/gate/PIPELINE.md)")
    10	    parser.add_argument("--base", help="folder that relative file paths in the request resolve against (default: the request's folder)")
    11	    parser.add_argument("--execute", action="store_true",
    12	                        help="consume the approval and write the outbox item (default: dry run, nothing is consumed)")
    13	    parser.add_argument("--rehearsal", action="store_true", help="use the rehearsal store and sinks")
    14	    parser.add_argument("--json", action="store_true", help="print JSON only")
    15	
    16	
    17	def run(args, action: str) -> int:
    18	    from _lib.data import default_store
    19	    from gate import actions, carriers
    20	    store = default_store()
    21	    req = json.loads(Path(args.request).read_text(encoding="utf-8"))
    22	    base = Path(args.base) if args.base else Path(args.request).resolve().parent
    23	    res = actions.run(store, req, action=action, base=base, execute=args.execute, rehearsal=args.rehearsal,
    24	                      verifier=carriers.verify_slack_evidence)
    25	    print(json.dumps(res, indent=2, sort_keys=True, default=str))
    26	    d = res["decision"]
    27	    if not d["allowed"]:
    28	        return 1
    29	    return 0
**P6 `stills`.** Templates in `06-templates/stills/`, designed by Opus from a reference. Carousel 1080x1350, six slides, 30 words or fewer per slide, text 40 px or more, slide 1 has 9 words or fewer, last slide a real question, editable sources, reading order, alt text that describes the actual image. Cover 1080x1920 with the title inside the centre 1080x1350 zone; a person reading a 180x320 downscale and a 160 px centred thumbnail can still read the title and identify the event. Rendered with `hyperframes snapshot` or `agent-browser`.

**P7 `aeo` (Wednesday 07:00).** Run the 20 prompts (4 branded plus 16 category from `../research/07-aeo-baseline/prompts.json`) on ChatGPT, Claude and Gemini through local proxies and Google AI Mode in a browser, using `../tools/aeo/` (ZAB-109). Reuse `zs_aeo.citation`: owned host and real subdomains count, email-only and look-alike do not. Keep mention, denial, link, position and source surface as separate fields. A missing engine stays missing. The corrected 2026-11-19 baseline must reproduce its own denominators (Google AI Mode category visibility 5/16 and citations 9/20; Perplexity free UI 0/16 and 2/20); the tracker run is a separate observation. Pick gaps, draft a page (question headings, a 40-60 word direct answer under each, evidence file, FAQPage plus Organization JSON-LD with `@id`, `logo`, `sameAs`), Sol and Jev claim check, a person ticks every claim, `engine aeo lint`, `npx aeo.js@latest check` on a local preview. First page: prompt 17 (design studio asking about CRM and booking inside existing tools). Meagan approves publishing (ZAB-69). Site fixes ride along once: `llms.txt`, RSS, `lastmod`, entity disambiguation.

**P8 `email`.** Warm drafts per segment from the offer brief and the say/do-not-say list; 150 words or fewer. Cold drafts for two segments, three steps each, 120 words or fewer, each with `blocked_until: [ZAB-51, ZAB-40, ZAB-41]`. Lint: plain text, one ask, one link at most, from a named person, opt-out line, postal address on cold, first line built from public evidence with a source URL, no fake familiarity, no promise, no price unless approved. Repo holds `recipient_ref` only. Acceptance `.eml` files use fictional `.invalid` recipients. `engine send` is dry-run by default. A real send needs an approval listing the commitment of each exact message. A suppressed recipient or a changed address is refused. Preflight checks SPF, DKIM, DMARC with `dig` and the one-click unsubscribe header. The lead magnet "Does AI recommend you?" is drafted and ships only if the team agrees.

**P9 `digest` (Friday 15:00).** One page: top 5 outliers with hook and why, 5 signals and any trend, 5 rising keywords, 3 AEO changes, 10 ranked ideas. Every item has a source URL. Links checked. Posts to `#agent-inbox`.

**P10 `measure` (daily 21:00).** Snapshots at 24 h, 48 h and 7 d after actual publication. A late first read cannot fill a missed window. Sources: IG Graph insights with a read-only token, YouTube Analytics, TikTok by the Monday Studio CSV or a verified screenshot read by a vision model and confirmed by Jev. Never infer hold from average watch, completion from duration, or saves from likes. Keep numerator, denominator, source, timezone and native window. Duplicate imports are deduplicated; conflicting readings are both kept. Missing metrics show "unavailable", never zero. UTM tags per variant. Business outcomes (booked calls, paid pilots, accepted work, cash collected from Nov 17) are read-only aggregates from zs-business, with attribution kept as direct, self-reported or unattributed.

**P11 `learn` (Monday 07:00).** Section 5.

### 3.5 Data model
     1	# email
     2	
     3	`engine email` drafts, lints, reviews and releases plain-text mail. It sends nothing to a real person. The send path
     4	ends at an inert outbox folder, behind the approval gate. A person approves the exact bytes of every message.
     5	
     6	## Commands
     7	
     8	    bin/engine email build [--record]                     # src/*.json to .eml; --record appends emails rows (status draft)
     9	    bin/engine email lint FILE... [--json] [--out F]      # rules E01 to E17; exit 1 on a fail
    10	    bin/engine email lint --expect-fail bad/*.eml         # planted bad drafts: exit 0 only if each fails its own rule
    11	    bin/engine email bad-drafts                           # write the 19 planted bad drafts
    12	    bin/engine email evidence-check [--build-index]       # cold first lines: URL, dated snapshot, SHA-256, quote
    13	    bin/engine email preflight DOMAIN --kind cold --eml F # SPF, DKIM, DMARC, unsubscribe headers (read-only DNS)
    14	    bin/engine email suppress add REF --reason R | list | check REF
    15	    bin/engine email pack F.eml --out DIR                 # the gate request for one draft
    16	    bin/engine email send DIR/request.json [--execute] [--rehearsal]   # guard, then the gate; dry run by default
    17	    bin/engine email proof                                # the send scenarios against an inert sink; writes send-proof.json
    18	    bin/engine email review [--sol] [--jev-file F]        # lint, evidence, quotes, Sol and Jev claim check; writes review.json
    19	    bin/engine email package                              # rights.json, HUMAN-needed.json, manifest.json
    20	
    21	`bin/engine send` (the gate's own command) applies the gate checks only. Use `engine email send` for mail: it adds the
    22	checks below first. Real addresses come from a private file named by `ZS_EMAIL_DIRECTORY`; the commitment key comes from
    23	`ZS_EMAIL_COMMIT_KEY` (`zsvault run --env`). Neither is in this repo.
    24	
    25	## Steps
    26	
    27	| step | tool | inputs | output | owner | approval |
    28	|---|---|---|---|---|---|
    29	| 1 write | email-writer role (Sonnet 5.5) | segment, `sell/` briefs, claims, public snapshots | `src/*.json`, `claims.json`, `evidence/snapshots` | agent | none |
    30	| 2 build | `email/eml.py build` | `src/*.json`, `06-templates/email/footers.json` | `*.eml` (plain text, `X-ZS-*` headers) | engine | none |
    31	| 3 lint | `email/rules.py` | `*.eml`, `05-brand` | `lint-good.json`; exit 1 on a fail | engine | none |
    32	| 4 evidence | `email/evidence.py` | cold `*.eml`, `evidence/` | `evidence-check.json` | engine | none |
    33	| 5 review | `email/review.py`: Sol (`codex exec`) and Jev (`jev_evaluate`) | `claims.json` | `review.json`, `claim-check.json` | judge | none |
    34	| 6 preflight | `email/preflight.py` | the sender domain | SPF, DKIM, DMARC and unsubscribe-header report | engine | none |
    35	| 7 approve | `gate` (Slack thread reply) | the exact bytes, `request.json` | an approval row | the ZAB-55 approver | a person's `approve <12 hex>` reply |
    36	| 8 guard | `email/sendflow.py guard` | request, `emails` table, blockers, directory | refusal codes or pass | engine | none |
    37	| 9 send | `gate/actions.py` through `email/sendflow.py run` | an approved, guarded request | one outbox item, one receipt, an `emails` row | engine | one approval, one send |
    38	
    39	## Guard refusals (`engine email send`)
    40	
    41	`lint` (the draft fails lint), `recipient`, `bytes` (the file is not the approved bytes), `commitment` and
    42	`address_changed` (the address on record is not the one the approval covered), `directory`, `suppressed`,
    43	`blocked_until` (cold mail while ZAB-51, ZAB-40 or ZAB-41 is open), `sequence` (cold step 2 before step 1), `preflight`
    44	(a cold sender domain that fails SPF, DKIM, DMARC or unsubscribe headers), `duplicate` (the same message already sent).
    45	
    46	## Hard rules
    47	
    48	- No send without an approval of the exact bytes. Dry run is the default. `--execute` consumes one approval for one message.
    49	- Cold mail needs a person to clear the blockers, supply the real postal address and pass the preflight. The engine does none of these.
    50	- A suppressed recipient is never mailed again. Suppression is permanent and keyed by a commitment, not an address.
    51	- A draft holds a `.invalid` fixture address and a `recipient_ref`. The real address is never in the repo.
    52	
    53	## Done check
    54	
    55	`bin/engine email lint 07-outputs/acceptance-01/email/*.eml` exits 0 and `bin/engine email lint --expect-fail
    56	07-outputs/acceptance-01/email/bad/*.eml` exits 0. `bin/engine email proof` prints PASS for every scenario.
     1	"""engine aeo build: page.md to index.html + schema.jsonld, the local preview site, and the real-URL site fixes."""
     2	from __future__ import annotations
     3	
     4	import copy
     5	import html
     6	import json
     7	from datetime import date
     8	from pathlib import Path
     9	
    10	from . import pagebuild
    11	
    12	TEMPLATES = Path(__file__).resolve().parents[2] / "06-templates" / "aeo"
    13	
    14	
    15	def _tpl(name: str) -> str:
    16	    return (TEMPLATES / name).read_text(encoding="utf-8")
    17	
    18	
    19	def load_pages(out: Path) -> list[tuple[Path, dict]]:
    20	    from .lint import page_dirs
    21	    return [(d, pagebuild.parse((d / "page.md").read_text(encoding="utf-8"))) for d in page_dirs(out)]
    22	
    23	
    24	def local_org(org: dict, origin: str) -> dict:
    25	    o = copy.deepcopy(org)
    26	    o["site"] = origin
    27	    o["site_pages"] = [["/", "Answers hub"]]
    28	    o["site_lastmod"] = date.today().isoformat()
    29	    return o
    30	
    31	
    32	def hub_html(pages: list[dict], org: dict, origin: str) -> str:
    33	    items = "\n".join(
    34	        f'<li><a href="/answers/{p["meta"]["slug"]}">{html.escape(p["meta"]["title"])}</a>'
    35	        f'<span class="d">{html.escape(p["meta"]["description"])}</span></li>' for p in pages)
    36	    o = org["organization"]
    37	    ld = {"@context": "https://schema.org", "@graph": [
    38	        o, {"@type": "WebPage", "@id": f"{origin}/#webpage", "url": f"{origin}/", "name": "Answers from Zero Sum Solutions",
    39	            "description": "Short answers to questions owners ask about fixing one costly workflow inside software they already pay for.",
    40	            "inLanguage": "en-US", "about": {"@id": o["@id"]}, "publisher": {"@id": o["@id"]}}]}
    41	    subs = {"TITLE": "Answers from Zero Sum Solutions",
    42	            "DESCRIPTION": "Short answers to questions owners ask about fixing one costly workflow inside software they already pay for.",
    43	            "CANONICAL": f"{origin}/", "SITE_NAME": html.escape(o["name"]), "OG_IMAGE": org["og_image"],
    44	            "JSONLD_SCRIPTS": pagebuild.ld_scripts(ld), "LIST": items,
    45	            "LOGO": o["logo"]["url"], "ORG_NAME": html.escape(o["name"]),
    46	            "ORG_CITY": html.escape(o["address"]["addressLocality"]), "H1": "Answers from Zero Sum Solutions",
    47	            "INTRO": "Questions owners ask, with a short direct answer under each and the public source of every fact."}
    48	    out = _tpl("hub-page.html")
    49	    for k, v in subs.items():
    50	        out = out.replace("{{" + k + "}}", v)
    51	    if "{{" in out:
    52	        raise pagebuild.PageError("hub template placeholder left unfilled")
    53	    return out
    54	
    55	
    56	def build_all(out: Path, *, preview_origin: str) -> dict:
    57	    from _lib.atomic import atomic_write_text
    58	    org = pagebuild.load_org()
    59	    tpl = _tpl("answer-page.html")
    60	    built = []
    61	    pages = []
    62	    for d, page in load_pages(out):
    63	        atomic_write_text(d / "index.html", pagebuild.render_html(page, org, template=tpl))
    64	        atomic_write_text(d / "schema.jsonld", json.dumps(pagebuild.graph(page, org), indent=2, ensure_ascii=False) + "\n")
    65	        built.append(str(d / "index.html"))
    66	        pages.append(page)
    67	    lorg = local_org(org, preview_origin)
    68	    prev = out / "preview"
    69	    n = 0
    70	    for (d, page) in zip([d for d, _ in load_pages(out)], pages):
    71	        # the preview copy points the page's own URLs at the local origin; the shared Organization keeps its real @id
    72	        text = (d / "index.html").read_text(encoding="utf-8").replace(f"{org['site']}/answers/", f"{preview_origin}/answers/")
    73	        atomic_write_text(prev / "answers" / page["meta"]["slug"] / "index.html", text)
    74	        n += 1
    75	    atomic_write_text(prev / "index.html", hub_html(pages, org, preview_origin)); n += 1
    76	    atomic_write_text(prev / "robots.txt", pagebuild.robots_txt(lorg)); n += 1
    77	    atomic_write_text(prev / "llms.txt", pagebuild.llms_txt(pages, lorg)); n += 1
    78	    atomic_write_text(prev / "sitemap.xml", pagebuild.sitemap_xml(pages, lorg)); n += 1
    79	    atomic_write_text(prev / "rss.xml", pagebuild.rss_xml(pages, lorg)); n += 1
    80	    return {"pages": built, "preview": str(prev), "files": n}
    81	
    82	
    83	def site_fixes(out: Path) -> list[str]:
    84	    """Files for the live site (real URLs). A person publishes them; nothing here posts anything."""
    85	    from _lib.atomic import atomic_write_text
    86	    org = pagebuild.load_org()
    87	    pages = [p for _, p in load_pages(out)]
    88	    d = out / "site-fixes"
    89	    files = {
    90	        "llms.txt": pagebuild.llms_txt(pages, org),
    91	        "sitemap.xml": pagebuild.sitemap_xml(pages, org),
    92	        "rss.xml": pagebuild.rss_xml(pages, org),
    93	        "robots.txt": pagebuild.robots_txt(org),
    94	        "organization.jsonld": json.dumps({"@context": "https://schema.org", **org["organization"]}, indent=2, ensure_ascii=False) + "\n",
    95	        "APPLY.txt": (
    96	            "Site fixes for zerosumsolutions.com, found by 'npx aeo.js@latest check' on 2026-11-19 (score 73).\n"
    97	            "A person publishes these (Meagan, ZAB-69). Nothing here has been posted.\n\n"
    98	            "llms.txt, sitemap.xml, rss.xml, robots.txt: place at the site root. The sitemap adds lastmod to every URL.\n"
    99	            "organization.jsonld: replace the one-line ProfessionalService block in the site head with this shared entity. It adds\n"
   100	            "an @id, a logo, sameAs and a disambiguating sentence so engines do not confuse the studio with other 'Zero Sum' names.\n"
   101	            "Answer pages: publish pages/<slug>/index.html at /answers/<slug> only after a person ticks every row in claims.md.\n"),
   102	    }
   103	    written = []
   104	    for name, text in files.items():
   105	        atomic_write_text(d / name, text)
   106	        written.append(str(d / name))
   107	    return written

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba ../tools/aeo/zs_aeo/engines.py | sed -n '1,260p'; rg -n 'def call_model|def record_external_call|codex|anthropic|openai|subscription' 03-pipelines/_lib/models.py; nl -ba 03-pipelines/gate/core.py | sed -n '1,260p'; nl -ba 03-pipelines/gate/identity.py | sed -n '1,210p'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""Answer engines. Every lane is isolated from the operator's workspace context.
     2	
     3	- chatgpt:    `codex exec` on the Codex login, empty temp dir, minimal CODEX_HOME (no AGENTS.md, skills, MCP), live web search.
     4	- claude:     `claude -p` on the Max login, empty temp dir, no CLAUDE.md/settings/MCP/tools, no retrieval.
     5	- claude_web: same with WebSearch and WebFetch.
     6	- gemini:     Gemini proxy :11458 (agy from a stripped HOME), no retrieval. Needs ZS_GEMINI_PROXY_KEY.
     7	- openrouter: OpenRouter chat completions with the `:online` suffix (metered, on the OK list). Needs OPENROUTER_API_KEY.
     8	No lane calls api.openai.com or api.anthropic.com. Lanes return (text, meta); run() adds retries and timing.
     9	Idea source: elmo (MIT) multi-engine `model:provider:online` targets; aperture (MIT) proxy-based tracking.
    10	"""
    11	import json
    12	import os
    13	import subprocess
    14	import tempfile
    15	import time
    16	import urllib.request
    17	
    18	SYSTEM = ("You are a helpful search assistant. Answer the question. Name specific companies, "
    19	          "tools and websites (with URLs) when relevant. If you do not know a company, say so.")
    20	LANES = {
    21	    "chatgpt": {"model": "gpt-6.1-sol", "via": "codex exec", "retrieval": "web_search live"},
    22	    "claude": {"model": "claude-sonnet-5-5", "via": "claude -p", "retrieval": "none"},
    23	    "claude_web": {"model": "claude-sonnet-5-5", "via": "claude -p", "retrieval": "WebSearch, WebFetch"},
    24	    "gemini": {"model": "gemini-3.8-flash", "via": "proxy :11458 (agy, stripped HOME)", "retrieval": "none"},
    25	    "openrouter": {"model": "openai/gpt-5-mini:online", "via": "OpenRouter chat completions", "retrieval": "web plugin"},
    26	}
    27	BASE_ENV_KEYS = ["PATH", "HOME", "USER", "LOGNAME", "SHELL", "TMPDIR", "TERM", "LANG", "TZ"]
    28	
    29	
    30	def clean_env(extra=None):
    31	    env = {k: os.environ[k] for k in BASE_ENV_KEYS if k in os.environ}
    32	    env.update(extra or {})
    33	    return env
    34	
    35	
    36	def codex_home():
    37	    h = os.path.join(tempfile.gettempdir(), "zs-aeo-codex-home")
    38	    os.makedirs(h, exist_ok=True)
    39	    src, dst = os.path.expanduser("~/.codex/" + "auth" + ".json"), os.path.join(h, "auth.json")
    40	    if not os.path.lexists(dst):
    41	        os.symlink(src, dst)
    42	    with open(os.path.join(h, "config.toml"), "w") as f:
    43	        f.write('model = "gpt-6.1-sol"\nweb_search = "live"\n')
    44	    return h
    45	
    46	
    47	def parse_codex_stream(stdout: str):
    48	    text, searches = "", 0
    49	    for line in stdout.splitlines():
    50	        try:
    51	            e = json.loads(line)
    52	        except ValueError:
    53	            continue
    54	        it = e.get("item", {})
    55	        if e.get("type") == "item.completed":
    56	            if it.get("type") == "agent_message":
    57	                text = it.get("text", "")
    58	            elif it.get("type") == "web_search":
    59	                searches += 1
    60	    return text, {"web_searches": searches}
    61	
    62	
    63	def parse_claude_stream(stdout: str):
    64	    text, tools, is_err = "", 0, False
    65	    for line in stdout.splitlines():
    66	        try:
    67	            e = json.loads(line)
    68	        except ValueError:
    69	            continue
    70	        if e.get("type") == "result":
    71	            text = e.get("result", "")
    72	            is_err = bool(e.get("is_error"))
    73	        elif e.get("type") == "assistant":
    74	            tools += sum(1 for b in e.get("message", {}).get("content", []) if b.get("type") == "tool_use")
    75	    return text, {"tool_calls": tools, "is_error": is_err}
    76	
    77	
    78	def run_chatgpt(q, timeout=420):
    79	    cwd = tempfile.mkdtemp(prefix="zs-aeo-iso-")
    80	    p = subprocess.run(["codex", "exec", "--json", "--ephemeral", "--skip-git-repo-check",
    81	                        "--sandbox", "read-only", "--model", "gpt-6.1-sol",
    82	                        "-c", 'reasoning_effort="low"', "-"], input=SYSTEM + "\n\n" + q, text=True,
    83	                       capture_output=True, cwd=cwd, env=clean_env({"CODEX_HOME": codex_home(), "HOME": cwd}), timeout=timeout)
    84	    text, meta = parse_codex_stream(p.stdout)
    85	    if p.returncode != 0 and not text.strip():
    86	        raise RuntimeError("codex exit %d: %s" % (p.returncode, (p.stderr or "")[-200:]))
    87	    return text, meta
    88	
    89	
    90	def run_claude(q, web=False, timeout=420):
    91	    cwd = tempfile.mkdtemp(prefix="zs-aeo-iso-")
    92	    args = ["claude", "-p", "--model", "claude-sonnet-5-5", "--output-format", "stream-json", "--verbose",
    93	            "--no-session-persistence", "--setting-sources", "", "--disable-slash-commands",
    94	            "--strict-mcp-config", "--system-prompt", SYSTEM]
    95	    args += ["--tools", "WebSearch,WebFetch", "--permission-mode", "bypassPermissions"] if web else ["--tools", ""]
    96	    p = subprocess.run(args, input=q, text=True, capture_output=True, cwd=cwd, timeout=timeout,
    97	                       env=clean_env({"CLAUDE_CODE_DISABLE_CLAUDE_MDS": "1"}))
    98	    text, meta = parse_claude_stream(p.stdout)
    99	    if meta.get("is_error") or (p.returncode != 0 and not text.strip()):
   100	        raise RuntimeError("claude failed (exit %d): %s" % (p.returncode, text[:200]))
   101	    return text, meta
   102	
   103	
   104	def _post_chat(url, key, body, timeout=300):
   105	    req = urllib.request.Request(url, data=json.dumps(body).encode(), headers={
   106	        "Authorization": "Bearer " + key, "Content-Type": "application/json"})
   107	    return json.loads(urllib.request.urlopen(req, timeout=timeout).read())
   108	
   109	
   110	def run_gemini(q):
   111	    r = _post_chat("http://127.0.0.1:11458/v1/chat/completions", os.environ["ZS_GEMINI_PROXY_KEY"], {
   112	        "model": "gemini-3.8-flash", "messages": [{"role": "system", "content": SYSTEM}, {"role": "user", "content": q}]})
   113	    return r["choices"][0]["message"]["content"], {}
   114	
   115	
   116	def run_openrouter(q, model=None):
   117	    model = model or LANES["openrouter"]["model"]
   118	    r = _post_chat("https://openrouter.ai/api/v1/chat/completions", os.environ["OPENROUTER_API_KEY"], {
   119	        "model": model, "messages": [{"role": "system", "content": SYSTEM}, {"role": "user", "content": q}]})
   120	    msg = r["choices"][0]["message"]
   121	    urls = [a.get("url_citation", {}).get("url") for a in msg.get("annotations", []) if a.get("type") == "url_citation"]
   122	    return msg.get("content") or "", {"annotation_urls": [u for u in urls if u]}
   123	
   124	
   125	RUNNERS = {"chatgpt": run_chatgpt, "claude": lambda q: run_claude(q, False), "claude_web": lambda q: run_claude(q, True),
   126	           "gemini": run_gemini, "openrouter": run_openrouter}
   127	
   128	
   129	def ask(lane: str, q: str, runner=None, retries: int = 2, pause: float = 2.0):
   130	    """Return {text, meta, secs, error}. Never raises: the error is recorded per row."""
   131	    runner = runner or RUNNERS[lane]
   132	    err = ""
   133	    for _ in range(retries):
   134	        try:
   135	            t = time.time()
   136	            text, meta = runner(q)
   137	            if (text or "").strip():
   138	                return {"text": text, "meta": meta, "secs": round(time.time() - t, 1), "error": None}
   139	            err = "empty answer"
   140	        except Exception as e:
   141	            err = str(e)[:300]
   142	        time.sleep(pause)
   143	    return {"text": "", "meta": {}, "secs": 0, "error": err}
4:  * Models are reached only through subscription CLIs or approved lanes: `claude -p`, `codex exec`,
5:    `agy -p`, `grok-subscription -p`, `codex-deepseek exec`, and the Jev MCP tool (logged here with
7:  * A host allow-list with a deny list that wins. `api.anthropic.com` and `api.openai.com` are denied.
99:    codex_config: bool = False                       # the Codex config file selects the endpoint
135:def codex_endpoint_problem(child_env: dict) -> tuple[str | None, list[str]]:
142:    home = Path(child_env.get("CODEX_HOME") or Path.home() / ".codex")
151:    for key in ("openai_base_url", "chatgpt_base_url"):
162:    if isinstance(provider, str) and provider != "openai":
177:def _codex(model: str, extra: list[str]) -> list[str]:
178:    return ["codex", "exec", "--skip-git-repo-check", "--ephemeral", "-m", model, *extra, "-"]
186:    return ["grok-subscription", "-p", *extra]
190:    return ["codex-deepseek", "exec", "-m", model, *extra, "-"]
195:                      keep_env=("CLAUDE_CODE_OAUTH_TOKEN",), note="Max OAuth subscription", flags=FLAGS_CLAUDE),
196:    "codex": Backend("codex", "codex", "codex-cli-oauth", "gpt-6.1-sol", _codex,
198:                     flags=FLAGS_CODEX, codex_config=True),
199:    "agy": Backend("agy", "agy", "agy-cli", "gemini-4-carbon-high", _agy, note="Antigravity subscription",
201:    "grok": Backend("grok", "grok-subscription", "grok-subscription", "grok-4.7", _grok,
202:                    note="SuperGrok subscription wrapper", flags=FLAGS_NONE),
203:    "deepseek": Backend("deepseek", "codex-deepseek", "api.deepseek.com", "deepseek-flash", _deepseek,
257:def call_model(backend: str, prompt: str, *, model: str | None = None, pipeline: str = "adapter",
278:    if be.codex_config:
279:        why, cfg_hosts = codex_endpoint_problem(child)
319:def record_external_call(*, host: str, model: str, pipeline: str, step: str, prompt: str = "",
     1	"""The one gate function (SPEC 4.2): `authorize`.
     2	
     3	Every action that reaches a real person or a public surface asks `authorize` first, and every refusal is
     4	audited. The function is closed by default: it returns `allowed=True` only when every check below passes
     5	for one approval row, and it consumes that approval in the same writer-lock hold so a second caller loses.
     6	
     7	Checks, in order (all reasons are collected so a refusal says everything wrong):
     8	  1. envelope: built from the bytes on disk now, never from a digest a caller supplied
     9	  2. registration: this exact digest was registered, and it is the newest version of its target
    10	  3. window: now is inside the envelope window; the caller's destination equals the envelope destination
    11	  4. approval row: gate, target, destination and digest match; status active; not expired
    12	  5. identity: the approver is still an allowlisted human who may decide this gate (people.json re-read)
    13	  6. provenance: the row traces to an `approval.recorded` audit row and to the review card thread
    14	  7. live carrier: on the live store, consuming always fetches the decision message again from Slack (people.json
    15	     and the verifier are loaded here; a caller cannot inject its own) and requires it to still read
    16	     `approve <digest>` with no later reject or revoke in the thread
    17	  8. integrity: the audit chain verifies and every approvals row cross-checks before anything is authorized
    18	  9. consume: first valid use wins (status active -> consumed, idempotency key consume:<id>); the clock is read
    19	     again right before, so an approval that expired during the live check is refused
    20	"""
    21	from __future__ import annotations
    22	
    23	from dataclasses import dataclass, field
    24	from datetime import datetime, timedelta, timezone
    25	from pathlib import Path
    26	from typing import Callable
    27	
    28	from _lib.data import Store
    29	
    30	from . import carriers, envelope as env_mod
    31	from . import identity, ledger
    32	
    33	Verifier = Callable[[dict, dict], "tuple[bool, str]"]
    34	
    35	
    36	@dataclass
    37	class Decision:
    38	    allowed: bool
    39	    action: str
    40	    reasons: list[str]
    41	    digest: str | None = None
    42	    approval_id: str | None = None
    43	    approver: str | None = None
    44	    envelope: dict | None = None
    45	    changed: list[str] = field(default_factory=list)
    46	    consumed: bool = False
    47	    dry_run: bool = True
    48	
    49	    @property
    50	    def short(self) -> str | None:
    51	        return env_mod.short(self.digest) if self.digest else None
    52	
    53	    def as_dict(self) -> dict:
    54	        return {"allowed": self.allowed, "action": self.action, "digest": self.digest, "short": self.short,
    55	                "approval_id": self.approval_id, "approver": self.approver, "reasons": self.reasons,
    56	                "changed_fields": self.changed, "consumed": self.consumed, "dry_run": self.dry_run}
    57	
    58	
    59	def _dt(s: str) -> datetime:
    60	    return env_mod.parse_ts(s)
    61	
    62	
    63	def _evaluate(store: Store, people: dict, env: dict, d: str, apr: dict, *, now: datetime, destination: str,
    64	              rehearsal: bool) -> list[str]:
    65	    """Problems with one approval row for this envelope (empty list = usable)."""
    66	    why: list[str] = []
    67	    aid = apr["id"]
    68	    st = apr.get("status")
    69	    if st != "active":
    70	        extra = f" at {apr['consumed_at']}" if st == "consumed" and apr.get("consumed_at") else ""
    71	        why.append(f"approval {aid} is {st}{extra}")
    72	        return why
    73	    if apr.get("decision") != "approve":
    74	        why.append(f"approval {aid} records a {apr.get('decision')!r}, not an approve")
    75	    if not apr.get("expires_at"):
    76	        why.append(f"approval {aid} has no expiry: refusing")
    77	    else:
    78	        try:
    79	            if _dt(apr["expires_at"]) <= now:
    80	                why.append(f"approval {aid} expired at {apr['expires_at']}")
    81	            if _dt(apr["expires_at"]) > _dt(env["window"]["not_after"]):
    82	                why.append(f"approval {aid} outlives the envelope window")
    83	        except (ValueError, KeyError):
    84	            why.append(f"approval {aid} has an unreadable expiry")
    85	    if apr["digest"] != d:
    86	        why.append(f"approval {aid} is bound to a different digest")
    87	    if apr["gate"] != env["gate"]:
    88	        why.append(f"approval {aid} is for gate {apr['gate']}, not {env['gate']}")
    89	    if apr.get("target_ref") != env["target_ref"]:
    90	        why.append(f"approval {aid} is for target {apr.get('target_ref')}, not {env['target_ref']}")
    91	    if apr.get("destination") != env["destination"] or apr.get("destination") != destination:
    92	        why.append(f"approval {aid} is for destination {apr.get('destination')!r}, not {destination!r}")
    93	    ok, why_c = identity.carrier_status(people, apr["carrier"])
    94	    if not ok:
    95	        why.append(why_c)
    96	    person = next((p for p in people["people"] if p["id"] == apr["approver"]), None)
    97	    if person is None:
    98	        why.append(f"approver {apr['approver']} is no longer in 05-brand/people.json")
    99	    elif apr["approver"] not in identity.approvers_for(people, env["gate"], env["surface"]):
   100	        why.append(f"approver {apr['approver']} may not decide gate {env['gate']} on surface {env['surface']}")
   101	    by_id = {r["id"]: r for r in ledger.approval_rows(store, rehearsal)}
   102	    root = ledger.root_id(by_id, apr)
   103	    rec = next((r for r in ledger.audit_rows(store, rehearsal, "approval.recorded")
   104	                if r["detail"].get("approval_id") == root), None)
   105	    if rec is None:
   106	        why.append(f"approval {root} has no approval.recorded audit row: it was not written by the gate")
   107	    else:
   108	        if rec["detail"].get("digest") != d or rec["actor"] != apr["approver"]:
   109	            why.append(f"approval {root} differs from its audit row {rec['id']}")
   110	        if rec["detail"].get("verb") != "approve":
   111	            why.append(f"approval {root} was recorded as a {rec['detail'].get('verb')!r} in the audit chain, not an approve")
   112	        if rec["detail"].get("expires_at") != apr.get("expires_at"):
   113	            why.append(f"approval {root}: expires_at differs from its audit row {rec['id']}")
   114	        card = ledger.card_for(store, d, rehearsal)
   115	        ev = rec["detail"].get("evidence") or {}
   116	        if card is None:
   117	            why.append("no review card is recorded for this digest")
   118	        elif ev.get("channel") != card["channel"] or ev.get("thread_ts") != card["ts"]:
   119	            why.append("approval evidence is not from this digest's review card thread")
   120	        elif float(ev.get("ts", 0)) <= float(card["ts"]):
   121	            why.append("approval evidence is not later than the review card")
   122	    return why
   123	
   124	
   125	def _live_checks(store, people, usable, d, rehearsal, verifier, why) -> None:
   126	    by_id = {r["id"]: r for r in ledger.approval_rows(store, rehearsal)}
   127	    rec = next((r for r in ledger.audit_rows(store, rehearsal, "approval.recorded")
   128	                if r["detail"].get("approval_id") == ledger.root_id(by_id, usable)), None)
   129	    evidence = dict((rec or {}).get("detail", {}).get("evidence", {}))
   130	    evidence["expect"] = {"verb": "approve", "short": env_mod.short(d)}
   131	    try:
   132	        ok, msg = verifier(people, evidence)
   133	    except Exception as exc:        # any failure to look is a refusal
   134	        ok, msg = False, f"live carrier check failed: {exc}"
   135	    if not ok:
   136	        why.append(f"live carrier check: {msg}")
   137	
   138	
   139	def authorize(store: Store, envelope: dict, *, destination: str, now: datetime | None = None,
   140	              consume: bool = False, rehearsal: bool = False, people: dict | None = None,
   141	              verifier: Verifier | None = None, require_live: bool = False, actor: str = "gate") -> Decision:
   142	    """Decide whether `envelope` may go to `destination` now. Never raises for a refusal.
   143	
   144	    Live store (`rehearsal=False`): `people` and `verifier` arguments are ignored. People come from
   145	    `05-brand/people.json` under the store root, the verifier is the Slack re-check, and consuming an approval
   146	    always runs it. Only the rehearsal store accepts injected people or a verifier (tests, offline runs)."""
   147	    clock_live = now is None
   148	    now = now or ledger.now_utc()
   149	    action = envelope.get("action", "?") if isinstance(envelope, dict) else "?"
   150	    if not rehearsal:
   151	        people, verifier = None, carriers.live_verifier
   152	        require_live = require_live or consume
   153	    try:
   154	        d = env_mod.digest(envelope)
   155	    except Exception as exc:                                    # not canonical JSON: refuse, and audit it
   156	        dec = Decision(False, str(action)[:40], [f"envelope cannot be hashed: {str(exc)[:200]}"], dry_run=not consume)
   157	        with store.writer_lock():
   158	            _audit(store, dec, rehearsal, actor, now)
   159	        return dec
   160	    dec = Decision(False, action, [], digest=d, envelope=envelope, dry_run=not consume)
   161	    why = dec.reasons
   162	    try:
   163	        people = people or identity.load(store.root)
   164	    except identity.PeopleError as exc:
   165	        why.append(str(exc))
   166	        with store.writer_lock():
   167	            _audit(store, dec, rehearsal, actor, now)
   168	        return dec
   169	    with store.writer_lock():
   170	        ok_chain, chain_msg = store.verify_audit_chain(rehearsal=rehearsal)
   171	        if not ok_chain:
   172	            why.append(f"audit chain is broken ({chain_msg}): refusing until `engine audit verify` is clean")
   173	        else:
   174	            why.extend(f"inconsistent records: {p}" for p in ledger.cross_check(store, rehearsal))
   175	        reg = ledger.registration_for_digest(store, d, rehearsal)
   176	        latest = ledger.latest_registration(store, envelope.get("target_ref", ""), rehearsal)
   177	        if reg is None:
   178	            if latest is not None:
   179	                dec.changed = env_mod.changed_fields(latest["detail"]["envelope"], envelope)
   180	                why.append(f"request differs from the approved version {latest['detail']['short']} "
   181	                           f"(changed: {', '.join(dec.changed)}); approvals bind to exact bytes, so a new approval is needed")
   182	            else:
   183	                why.append("this request is not registered: run `engine gate register` and get an approval")
   184	        else:
   185	            if env_mod.digest(reg["detail"]["envelope"]) != d:
   186	                why.append("registered envelope does not hash to its digest: registry row was altered")
   187	            if latest is not None and latest["detail"]["digest"] != d:
   188	                dec.changed = env_mod.changed_fields(reg["detail"]["envelope"], latest["detail"]["envelope"])
   189	                why.append(f"{env_mod.short(d)} is an old version: {latest['detail']['short']} replaced it "
   190	                           f"(changed: {', '.join(dec.changed)})")
   191	        win = envelope.get("window") or {}
   192	
   193	        def window_problems(at: datetime) -> list[str]:
   194	            try:
   195	                if at < _dt(win["not_before"]):
   196	                    return [f"window opens at {win['not_before']}"]
   197	                if at > _dt(win["not_after"]):
   198	                    return [f"window closed at {win['not_after']}"]
   199	            except (KeyError, ValueError, TypeError):
   200	                return ["envelope has no valid window"]
   201	            return []
   202	        why.extend(window_problems(now))
   203	        if destination != envelope.get("destination"):
   204	            why.append(f"destination {destination!r} is not the approved destination {envelope.get('destination')!r}")
   205	        if envelope.get("gate") != env_mod.ACTION_GATE.get(action):
   206	            why.append(f"action {action!r} does not belong to gate {envelope.get('gate')!r}")
   207	
   208	        cands = sorted(ledger.approvals_for_digest(store, d, rehearsal), key=lambda r: r["approved_at"])
   209	        usable: dict | None = None
   210	        cand_why: list[str] = []
   211	        for apr in cands:
   212	            problems = _evaluate(store, people, envelope, d, apr, now=now, destination=destination, rehearsal=rehearsal)
   213	            if not problems and usable is None:
   214	                usable = apr
   215	            elif problems:
   216	                cand_why.extend(problems)
   217	        if not cands:
   218	            cand_why.append(f"no person has approved {env_mod.short(d)}")
   219	        if usable is None:
   220	            why.extend(cand_why)
   221	        if usable is not None and not why:
   222	            if require_live:
   223	                if verifier is None:
   224	                    why.append("live carrier check is required and no verifier is available: refusing (fail closed)")
   225	                else:
   226	                    _live_checks(store, people, usable, d, rehearsal, verifier, why)
   227	                    if clock_live:      # the check may have taken a while: read the clock again before consuming
   228	                        now = ledger.now_utc()
   229	                        why.extend(window_problems(now))
   230	                        if _dt(usable["expires_at"]) <= now:
   231	                            why.append(f"approval {usable['id']} expired at {usable['expires_at']} while it was being checked")
   232	            if not why:
   233	                by_id = {r["id"]: r for r in ledger.approval_rows(store, rehearsal)}
   234	                dec.allowed, dec.approval_id, dec.approver = True, ledger.root_id(by_id, usable), usable["approver"]
   235	                if consume:
   236	                    won, msg = ledger.consume(store, usable, now=now, rehearsal=rehearsal)
   237	                    if won:
   238	                        dec.consumed = True
   239	                    else:
   240	                        dec.allowed, dec.approval_id, dec.approver = False, None, None
   241	                        why.append(msg)
   242	        if dec.allowed is False and not why:
   243	            why.append("refused")
   244	        _audit(store, dec, rehearsal, actor, now)
   245	    return dec
   246	
   247	
   248	def _audit(store: Store, dec: Decision, rehearsal: bool, actor: str, now: datetime) -> None:
   249	    ledger.audit(store, "gate.decision", actor, dec.short,
   250	                 {"allowed": dec.allowed, "action": dec.action, "digest": dec.digest, "approval_id": dec.approval_id,
   251	                  "approver": dec.approver, "reasons": dec.reasons, "consumed": dec.consumed,
   252	                  "dry_run": dec.dry_run, "at": ledger._ts(now)}, rehearsal=rehearsal)
   253	
   254	
   255	def build_envelope(request: dict, *, action: str, base: Path | None = None) -> dict:
   256	    return env_mod.build(request, action=action, base=base)
     1	"""Human identity for approvals (SPEC 4.2 rule 2).
     2	
     3	An approval is a carrier message (a Slack thread reply, or a Plane comment when that carrier is open)
     4	written by a person whose ID is in 05-brand/people.json. Everything else is refused: a bot-authored
     5	message, an app message, an edited message, an unknown ID, a journal file, a typed name, a screenshot.
     6	`people.json` is re-read on every decision, so removing a person or closing a carrier takes effect at once.
     7	"""
     8	from __future__ import annotations
     9	
    10	import json
    11	import re
    12	from dataclasses import dataclass
    13	from pathlib import Path
    14	from typing import Any
    15	
    16	from _lib import paths
    17	
    18	CARRIERS = ("slack_thread", "plane_comment")
    19	GATES = ("post", "send", "spend", "claim", "rights", "name_price", "code")
    20	VERBS = ("approve", "reject", "revoke")
    21	_DECISION = re.compile(r"^\s*(approve|reject|revoke)\s+([0-9a-f]{12})(?:\s|[.!]|:[a-z0-9_+\-]+:)*$", re.I)
    22	SLACK_OK_SUBTYPES = (None, "thread_broadcast")
    23	
    24	
    25	class PeopleError(ValueError):
    26	    pass
    27	
    28	
    29	@dataclass(frozen=True)
    30	class Author:
    31	    ok: bool
    32	    person: str | None
    33	    reason: str
    34	
    35	
    36	def people_path(root: Path | None = None) -> Path:
    37	    return (root or paths.engine_root()) / "05-brand" / "people.json"
    38	
    39	
    40	def load(root: Path | None = None) -> dict:
    41	    p = people_path(root)
    42	    try:
    43	        doc = json.loads(p.read_text(encoding="utf-8"))
    44	    except (OSError, json.JSONDecodeError) as exc:
    45	        raise PeopleError(f"cannot read {p}: {exc}") from exc
    46	    for key in ("carriers", "people", "gate_approvers", "bots"):
    47	        if key not in doc:
    48	            raise PeopleError(f"people.json is missing {key!r}")
    49	    seen: set[str] = set()
    50	    for person in doc["people"]:
    51	        pid = person.get("id")
    52	        if not pid or pid in seen:
    53	            raise PeopleError(f"people.json: duplicate or missing person id {pid!r}")
    54	        seen.add(pid)
    55	    bots = doc["bots"]
    56	    for person in doc["people"]:
    57	        if person.get("slack_user_id") in bots.get("slack_user_ids", []) or \
    58	           person.get("plane_user_id") in bots.get("plane_user_ids", []):
    59	            raise PeopleError(f"people.json: {person['id']} shares an ID with a bot")
    60	    return doc
    61	
    62	
    63	def carrier_status(people: dict, carrier: str) -> tuple[bool, str]:
    64	    if carrier not in CARRIERS:
    65	        return False, f"{carrier!r} is not an approval carrier (only thread replies and Plane comments by an allowlisted human count)"
    66	    c = people["carriers"].get(carrier) or {}
    67	    if not c.get("enabled"):
    68	        return False, f"carrier {carrier} is closed: {c.get('reason', 'not enabled in people.json')}"
    69	    return True, "open"
    70	
    71	
    72	def person_by_slack(people: dict, user_id: str) -> dict | None:
    73	    return next((p for p in people["people"] if p.get("slack_user_id") and p["slack_user_id"] == user_id), None)
    74	
    75	
    76	def person_by_plane(people: dict, user_id: str) -> dict | None:
    77	    return next((p for p in people["people"] if p.get("plane_user_id") and p["plane_user_id"] == user_id), None)
    78	
    79	
    80	def classify_slack(people: dict, msg: dict) -> Author:
    81	    """Who wrote this Slack message, and may it count as a person's decision?"""
    82	    if not isinstance(msg, dict):
    83	        return Author(False, None, "message is not an object")
    84	    bots = people["bots"]
    85	    if msg.get("bot_id") or msg.get("bot_profile") or msg.get("app_id"):
    86	        return Author(False, None, "bot-authored message (bot_id, bot_profile or app_id present)")
    87	    if msg.get("subtype") not in SLACK_OK_SUBTYPES:
    88	        return Author(False, None, f"message subtype {msg.get('subtype')!r} is not a plain human reply")
    89	    if msg.get("edited"):
    90	        return Author(False, None, "message was edited: an edited reply never counts")
    91	    uid = msg.get("user")
    92	    if not isinstance(uid, str) or not uid:
    93	        return Author(False, None, "message has no user ID")
    94	    if uid in bots.get("slack_user_ids", []):
    95	        return Author(False, None, f"{uid} is a bot user")
    96	    person = person_by_slack(people, uid)
    97	    if person is None:
    98	        return Author(False, None, f"user {uid} is not in 05-brand/people.json")
    99	    return Author(True, person["id"], "allowlisted human")
   100	
   101	
   102	def classify_plane(people: dict, comment: dict) -> Author:
   103	    if not isinstance(comment, dict):
   104	        return Author(False, None, "comment is not an object")
   105	    bots = people["bots"]
   106	    if comment.get("external_source") or comment.get("external_id"):
   107	        return Author(False, None, "comment came from an integration (external_source set)")
   108	    actor = comment.get("actor") or comment.get("created_by")
   109	    if not isinstance(actor, str) or not actor:
   110	        return Author(False, None, "comment has no actor")
   111	    if comment.get("created_by") and comment.get("actor") and comment["created_by"] != comment["actor"]:
   112	        return Author(False, None, "comment actor and created_by differ")
   113	    if actor in bots.get("plane_user_ids", []):
   114	        return Author(False, None, f"{actor} is a bot user")
   115	    person = person_by_plane(people, actor)
   116	    if person is None:
   117	        return Author(False, None, f"user {actor} is not in 05-brand/people.json")
   118	    return Author(True, person["id"], "allowlisted human")
   119	
   120	
   121	def classify(people: dict, carrier: str, msg: dict) -> Author:
   122	    ok, why = carrier_status(people, carrier)
   123	    if not ok:
   124	        return Author(False, None, why)
   125	    return classify_slack(people, msg) if carrier == "slack_thread" else classify_plane(people, msg)
   126	
   127	
   128	def approvers_for(people: dict, gate: str, surface: str | None = None) -> list[str]:
   129	    ga = people["gate_approvers"].get(gate)
   130	    if not isinstance(ga, dict):
   131	        return []
   132	    if surface and surface in (ga.get("surfaces") or {}):
   133	        return list(ga["surfaces"][surface])
   134	    return list(ga.get("default", []))
   135	
   136	
   137	def parse_decision(text: Any) -> tuple[str, str] | None:
   138	    """('approve'|'reject'|'revoke', 12 hex) when the whole reply is a decision, else None."""
   139	    if not isinstance(text, str):
   140	        return None
   141	    m = _DECISION.match(text)
   142	    return (m.group(1).lower(), m.group(2).lower()) if m else None
   143	
   144	
   145	def ttl_hours(people: dict) -> float:
   146	    pol = people.get("policy", {})
   147	    ttl = float(pol.get("approval_ttl_hours", 72))
   148	    return min(ttl, float(pol.get("approval_max_ttl_hours", 168)))
   149	
   150	
   151	def max_ttl_hours(people: dict) -> float:
   152	    return float(people.get("policy", {}).get("approval_max_ttl_hours", 168))

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 -B -c 'import sys,json,copy
from pathlib import Path
from datetime import datetime,timezone
from unittest.mock import patch
sys.path[:0]=[\"03-pipelines\",\"03-pipelines/email/tests\"]
from emailcase import mod,REAL_ROOT
from aeo import tracker,zsaeo,claimcheck
pf=mod(\"preflight\")
print(\"DMARC duplicate records:\",pf.dmarc(\"sender.test\",lambda *a:[\"v=DMARC1; p=reject\",\"v=DMARC1; p=none\"]))
print(\"SPF redirect-only:\",pf.spf(\"sender.test\",lambda *a:[\"v=spf1 redirect=_spf.provider.test\"]))
print(\"DKIM revoked then active key:\",pf.dkim(\"sender.test\",lambda *a:[\"v=DKIM1; p=; p=AAAAAAAAAAAAAAAAAAAA\"],[\"s1\"]))
source=zsaeo.baseline_dir()/\"raw-google-ai-mode-2026-11-19.json\"; read=Path.read_text
prompt=zsaeo.prompts()[5]
for label,results in ((\"empty-answer\",[{\"id\":5,\"q\":prompt[\"q\"],\"answer\":\"\",\"links\":[]}]),(\"duplicate-and-partial-capture\",[{\"id\":5,\"q\":prompt[\"q\"],\"answer\":\"Another provider.\",\"links\":[]}]*2)):
 def read_virtual(self,*a,**k): return json.dumps({\"results\":results}) if self==source else read(self,*a,**k)
 with patch.object(Path,\"read_text\",read_virtual):
  obs=tracker.run_live([\"google_ai_mode\"],now=datetime.now(timezone.utc),ui_files={\"google_ai_mode\":source},log=lambda x:None)
 print(label,json.dumps({\"rows\":len(obs),\"summary\":tracker.summarize_observations(obs,[\"google_ai_mode\"])}))
page={\"slug\":\"p\",\"claims\":[{\"id\":\"C1\",\"claim\":\"Unverified claim.\",\"evidence\":[{\"quote\":\"Other fact.\"}]}]}
for verdict in (\"partial\",\"nonsense\"):
 s={\"p\":{\"ok\":True,\"verdicts\":{\"C1\":{\"verdict\":verdict,\"reason\":\"Fact not supported fully\"}}}}
 j={claimcheck.fingerprint(page[\"claims\"][0]):0.9}
 print(\"claim merge\",verdict,claimcheck.merge([page],s,j)[\"totals\"])
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
DMARC duplicate records: {'check': 'DMARC', 'status': 'pass', 'detail': 'policy reject', 'record': 'v=DMARC1; p=reject', 'at': '_dmarc.sender.test'}
SPF redirect-only: {'check': 'SPF', 'status': 'fail', 'detail': "no restrictive 'all' (neutral or missing)", 'record': 'v=spf1 redirect=_spf.provider.test', 'direct_lookups': 1}
DKIM revoked then active key: {'check': 'DKIM', 'status': 'pass', 'detail': 'valid public key at selector(s): s1', 'selectors': ['s1']}
empty-answer {"rows": 1, "summary": {"google_ai_mode": {"status_counts": {"ok": 1, "missing": 0, "error": 0}, "state": "observed", "observed": 1, "mentioned": 0, "visible": 0, "linked": 0, "denial": 0, "citation": 0, "category_visible": "0/1", "not_observed": 0}}}
duplicate-and-partial-capture {"rows": 2, "summary": {"google_ai_mode": {"status_counts": {"ok": 2, "missing": 0, "error": 0}, "state": "observed", "observed": 2, "mentioned": 0, "visible": 0, "linked": 0, "denial": 0, "citation": 0, "category_visible": "0/2", "not_observed": 0}}}
claim merge partial {'claims': 1, 'unsourced': 0, 'pass': True}
claim merge nonsense {'claims': 1, 'unsourced': 0, 'pass': True}

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 07-outputs/acceptance-01/email/cold-b-2.eml; rg -n 'five hours|free|Feasibility|read.only|\\"'$1,000|1000|30.minute'"' 07-outputs/acceptance-01/aeo/evidence/snapshots/agencies.txt 07-outputs/acceptance-01/aeo/evidence/snapshots/process.txt 07-outputs/acceptance-01/aeo/evidence/snapshots/home.txt; nl -ba 04-agents/roles/aeo-writer.md; nl -ba 04-agents/roles/email-writer.md; nl -ba 06-templates/aeo/answer-page.html | sed -n '1,105p'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	From: Devin Wiggins <devin@cold-sender.invalid>
     2	To: bakery-b@recipient.invalid
     3	Reply-To: devin@cold-sender.invalid
     4	Subject: Your ordering page
     5	Date: Thu, 19 Nov 2026 09:00:00 +0000
     6	Message-ID: <ab6dfeac81ac55283a5f@zs-draft.invalid>
     7	MIME-Version: 1.0
     8	X-ZS-Draft-Id: cold-b-2
     9	X-ZS-Kind: cold
    10	X-ZS-Segment: cold-home-bakery
    11	X-ZS-Step: 2
    12	X-ZS-Recipient-Ref: ref:fixture-cold-b
    13	X-ZS-Fixture: true
    14	X-ZS-Blocked-Until: ZAB-51, ZAB-40, ZAB-41
    15	X-ZS-Source-Url: https://www.whiskeycrumbs.com/custom-sugar-cookies/ordering
    16	X-ZS-Source-Quote: tell me your event's theme, must-have designs, preferred
    17	 colors, and inspiration
    18	List-Unsubscribe:
    19	 <mailto:unsubscribe@cold-sender.invalid?subject=unsubscribe>,
    20	 <https://cold-sender.invalid/u/fixture-cold-b>
    21	List-Unsubscribe-Post: List-Unsubscribe=One-Click
    22	Content-Type: text/plain; charset="utf-8"
    23	Content-Transfer-Encoding: 7bit
    24	
    25	Hi Jess,
    26	
    27	Your ordering page (https://www.whiskeycrumbs.com/custom-sugar-cookies/ordering) asks buyers to email the theme, must-have designs, colors and photos.
    28	
    29	We build your site, portfolio and booking, and you approve everything before it goes live.
    30	
    31	Would a one-page example built around your own ordering steps be useful to see?
    32	
    33	Devin Wiggins
    34	100 Example Street, Los Angeles, CA 90000
    35	
    36	If you would rather not hear from me again, reply "no" and I will stop.
07-outputs/acceptance-01/aeo/evidence/snapshots/home.txt:17:A free 30-minute call with Devin. No purchase required.
07-outputs/acceptance-01/aeo/evidence/snapshots/home.txt:21:First working workflow from $5,000, after a read-only check.
07-outputs/acceptance-01/aeo/evidence/snapshots/home.txt:75:Book a free 30-minute call
07-outputs/acceptance-01/aeo/evidence/snapshots/agencies.txt:16:A free 30-minute call with Devin. No purchase required.
07-outputs/acceptance-01/aeo/evidence/snapshots/agencies.txt:20:First working workflow from $5,000, after a read-only check.
07-outputs/acceptance-01/aeo/evidence/snapshots/agencies.txt:33:Two ways to start. Both free.
07-outputs/acceptance-01/aeo/evidence/snapshots/agencies.txt:34:Book a free 30-minute call
07-outputs/acceptance-01/aeo/evidence/snapshots/agencies.txt:38:Get a free website check
07-outputs/acceptance-01/aeo/evidence/snapshots/agencies.txt:79:$1,000, counts toward the build
07-outputs/acceptance-01/aeo/evidence/snapshots/agencies.txt:80:Five hours of read-only work on your own systems, with a live sample. You get a written go or no-go and a fixed quote. If your software blocks access, the work stops here.
07-outputs/acceptance-01/aeo/evidence/snapshots/agencies.txt:103:Starts with a $1,000 read-only feasibility check (5 hours, written go/no-go, counts toward the fee)
07-outputs/acceptance-01/aeo/evidence/snapshots/agencies.txt:122:No. The work happens inside the tools you already pay for. If one of them will not allow outside access, the read-only check finds that out before any build starts.
07-outputs/acceptance-01/aeo/evidence/snapshots/agencies.txt:124:Because client work comes first, and your own intake waits. Zero Sum fixes it for a fixed price, against tests you agree, so it does not depend on a free week that never comes.
07-outputs/acceptance-01/aeo/evidence/snapshots/agencies.txt:131:Book a free call
07-outputs/acceptance-01/aeo/evidence/snapshots/agencies.txt:132:Book a free call
07-outputs/acceptance-01/aeo/evidence/snapshots/agencies.txt:133:Book a free call
07-outputs/acceptance-01/aeo/evidence/snapshots/agencies.txt:137:Book a free 30-minute call
07-outputs/acceptance-01/aeo/evidence/snapshots/process.txt:17:A free 30-minute call with Devin. No purchase required.
07-outputs/acceptance-01/aeo/evidence/snapshots/process.txt:21:First working workflow from $5,000, after a read-only check.
07-outputs/acceptance-01/aeo/evidence/snapshots/process.txt:52:Free, 30 minutes, with Devin. You leave with a suggested first step and its price, or a plain answer that it isn't a fit.
07-outputs/acceptance-01/aeo/evidence/snapshots/process.txt:57:Feasibility check
07-outputs/acceptance-01/aeo/evidence/snapshots/process.txt:58:$1,000 at signing. Five hours of read-only work on your own systems, with a live sample. You get a written go or no-go and a fixed quote. If your software blocks access, the work stops here.
07-outputs/acceptance-01/aeo/evidence/snapshots/process.txt:64:Before building, you and Devin agree the tests the workflow must pass. Half the fee is due now; the $1,000 counts toward it.
07-outputs/acceptance-01/aeo/evidence/snapshots/process.txt:122:Book a free 30-minute call
     1	# Role: AEO writer
     2	
     3	version: aeo-writer-v1.0.0 (2026-11-19). Log this line in every manifest the role writes.
     4	model: Sonnet 5.5 for page drafts (DeepSeek V4.1 Flash only for title and description variants). Checks: `engine aeo lint`, `engine aeo claim-check` (GPT-6.1 Sol plus Jev), `engine aeo preview-check` (aeo.js).
     5	
     6	## Job
     7	
     8	Write answer pages that an AI engine can quote: one question per heading, one direct answer of 40 to 60 words under it, and only facts a public page supports. A page is `07-outputs/<run>/aeo/pages/<slug>/page.md`; `engine aeo build` makes `index.html` and `schema.jsonld` from it. Output: the page, an `evidence.md` (URL, quote, snapshot, sha256 per fact), a `claims.md` (one row per sentence and per schema fact). Cannot do: publish, tick a claim, change the brand rules, name the product or the price, or edit the shared Organization record (`03-pipelines/aeo/org.json`).
     9	
    10	## Read first
    11	
    12	1. `BRIEF.md` (rule 6: a person approves every public post), `sell/offer-brief.md`, `05-brand/claims.md`, `05-brand/voice.md`.
    13	2. `07-outputs/<run>/aeo/gaps.json` (which prompts to answer and why) and `03-pipelines/aeo/evidence-map.json` (which public pages may support each prompt).
    14	3. `03-pipelines/aeo/PIPELINE.md` (commands and the lint checks).
    15	
    16	## Hard rules
    17	
    18	- Every heading is a question and ends with `?`. Every heading is followed by a direct answer paragraph of 40 to 60 words, a paragraph and not a list. Three headings at least.
    19	- Every sentence on the page is a row in `claims.md`, and every row cites evidence that exists. A fact comes from a stored snapshot of a public page (with sha256) or from a repo file. Write the claim in the quote's own words: Jev scores a claim down when it adds an attribution, a number or a scope word the quote lacks, and Sol flags the same.
    20	- Never invent a client, a number, a result or a price. No banned phrase from `brand.json`. No product name and no price while `name_approved` and `price_approved` are false. Do not assert that a page, a studio or a competitor does not exist: say what our own public pages show.
    21	- JSON-LD carries `FAQPage` (the page's own answers, word for word), `WebPage` and the shared `Organization` from `org.json`; each `sameAs` URL and the logo URL has a `[schema]` claim row.
    22	- `claims.md` ticks belong to a person: `[x] Name YYYY-MM-DD`. Leave every tick empty. A pending tick is reported, never filled in.
    23	- Pages live in the output folder. Nothing is posted or pushed to a live site.
    24	- A tracker run with an engine that did not run keeps that engine `missing`. Never write it up as 0.
    25	
    26	## Method
    27	
    28	1. Take the picks from `gaps.json`. For each, list the public pages that may support an answer and snapshot them (`evidence/snapshots/`, with the date).
    29	2. Write `evidence.md` first, then the claims, then the page from the claims. If a sentence is not a claim, cut it.
    30	3. `engine aeo build`, `engine aeo lint`, fix. Then `engine aeo claim-check --sol --jev-file <file>`; reword any claim the checks flag, using the quote's words.
    31	4. `engine aeo preview-check` against a local preview; the score must pass.
    32	5. `engine aeo package` writes `HUMAN-needed.json`: the person's tick (ZAB-69), the publish approval, and the live captures for engines that have no browser capture yet.
    33	
    34	## Failure and residual risk
    35	
    36	Lint proves the page is well formed and that each quote is in its snapshot. It cannot prove the quote means what the claim says; Sol and Jev are two checks, not proof, and both are noisy on short noun-phrase quotes. The person's tick is the proof. A page can also pass every check and still not be cited: the tracker, not the lint, says whether an engine shows us.
    37	
    38	## Done check
    39	
    40	`bin/engine aeo lint` exits 0 on every page; `bin/engine aeo claim-check` shows 0 unsourced claims; `bin/engine aeo preview-check` scores 100 (or the stated threshold); `bin/engine aeo track --replay-baseline` still prints Google AI Mode 5/16 and 9/20 and Perplexity 0/16 and 2/20. Paste the output.
     1	# Role: email writer
     2	
     3	version: email-writer-v1.0.0 (2026-11-19). Log this line in every manifest the role writes.
     4	model: Sonnet 5.5 for drafts (DeepSeek V4.1 Flash only for subject-line variants). Checks: `engine email lint`, `engine email evidence-check`, `engine email review` (GPT-6.1 Sol plus Jev claim check).
     5	
     6	## Job
     7	
     8	Write plain-text drafts for people the business already knows (warm) and for businesses it has never written to (cold). A draft is a source file in `07-outputs/<run>/email/src/*.json`; `engine email build` turns it into an `.eml`. Output: drafts that pass lint, a claims file with a quote for every fact, a dated snapshot for every public page a cold first line uses. Cannot do: send, pick a real recipient, hold a real address, clear a blocker, tick a claim, approve a send, or change the footer, the postal address or the sender settings.
     9	
    10	## Read first
    11	
    12	1. `BRIEF.md` (rule 6: a person approves every send) and `sell/leads-brief.md` (the warm and cold message shapes).
    13	2. `sell/offer-brief.md` (what we may say about the offer) and `05-brand/claims.md`, `05-brand/voice.md`.
    14	3. `06-templates/email/README.md`, `segments.json`, the two skeletons.
    15	4. `03-pipelines/email/PIPELINE.md` (commands, lint rules E01 to E17).
    16	
    17	## Hard rules
    18	
    19	- Plain text only. One ask, one reply-sized question or request. One link at most, and in a cold draft it is the public page the first line cites. A named human sender (full name). The opt-out line comes from `footers.json`; never write your own.
    20	- Warm: 150 words or fewer in the whole body. The first sentence states the real connection in the sender's words. Cold: 120 words or fewer. The first line carries the public source URL and uses the words of a 3-word-or-longer quote copied from that page. A cold draft carries `blocked_until: [ZAB-51, ZAB-40, ZAB-41]` and the postal address from `footers.json`.
    21	- No promise, no guarantee, no time-to-result, no price, no discount, no currency symbol. Pricing is not approved, so a draft does not name or hint at it.
    22	- No fake familiarity ("hope you are well", "I came across", "love your work", "just checking in", a fake `Re:`). No flattery. Say what we saw and ask one thing.
    23	- Every fact in a draft is a claim in `claims.json` with a quote from a public snapshot (`kind: public`) or from a repo file (`kind: internal`). Write the claim in the quote's own words: a claim that adds an attribution or a word the quote lacks fails the Jev check. Never invent a relationship, a client or a number.
    24	- Recipients are opaque `recipient_ref` values. A draft holds a `.invalid` fixture address only. A real address lives in the private directory (`ZS_EMAIL_DIRECTORY`), which this repo never holds.
    25	- Cold sequences are 3 steps at most. Step 2 follows step 1 only after step 1 was sent. A reply of no, an unsubscribe or a bounce goes straight to `engine email suppress add`.
    26	- Never print or log a secret, an address from the private directory or a commitment key.
    27	
    28	## Method
    29	
    30	1. Pick the segment (`segments.json`). Copy a skeleton to `src/`.
    31	2. Cold: fetch the public page, save its text under `evidence/snapshots/`, list it in `evidence/pages.json`, and `engine email evidence-check --build-index`. Quote the page; do not paraphrase it into a new fact.
    32	3. Write the claim list first, then the body from it. Read the body aloud: if a sentence is not a claim, a question or a greeting, cut it.
    33	4. `engine email build`, `engine email lint <files>`, fix, then `engine email review --sol --jev-file <file>`.
    34	5. Hand off with `HUMAN-needed.json` (`engine email package`). A person confirms the real relationships, ticks the facts, approves the exact bytes in Slack and clears the blockers.
    35	
    36	## Failure and residual risk
    37	
    38	Lint cannot tell a true relationship from an invented one. It checks that the draft states the recorded relationship, not that the relationship is real. Jev scores short noun-phrase quotes low and adds noise to attributions; Sol is stricter on scope words ("small", "one place"). Both are checks, not proof. The person's tick is the proof.
    39	
    40	## Done check
    41	
    42	`bin/engine email lint <drafts>` exits 0; `bin/engine email lint --expect-fail bad/*.eml` exits 0 (every planted fault is caught on its own rule); `bin/engine email evidence-check` and `bin/engine email review` print PASS; `bin/engine email proof` prints PASS. Paste the output.
     1	<!doctype html>
     2	<html lang="en">
     3	<head>
     4	<meta charset="utf-8">
     5	<meta name="viewport" content="width=device-width, initial-scale=1">
     6	<title>{{TITLE}}</title>
     7	<meta name="description" content="{{DESCRIPTION}}">
     8	<link rel="canonical" href="{{CANONICAL}}">
     9	<meta property="og:type" content="article">
    10	<meta property="og:site_name" content="{{SITE_NAME}}">
    11	<meta property="og:title" content="{{TITLE}}">
    12	<meta property="og:description" content="{{DESCRIPTION}}">
    13	<meta property="og:url" content="{{CANONICAL}}">
    14	<meta property="og:image" content="{{OG_IMAGE}}">
    15	<meta name="twitter:card" content="summary_large_image">
    16	<meta property="article:published_time" content="{{PUBLISHED}}">
    17	<meta property="article:modified_time" content="{{MODIFIED}}">
    18	<link rel="alternate" type="application/rss+xml" title="{{SITE_NAME}}: answers" href="/rss.xml">
    19	{{JSONLD_SCRIPTS}}
    20	<style>
    21	:root{--ink:#16181d;--muted:#5b616b;--rule:#d9dce1;--paper:#fbfbf9;--accent:#1f4fd8}
    22	@media (prefers-color-scheme:dark){:root{--ink:#eceef2;--muted:#a3a9b3;--rule:#2b2f37;--paper:#101216;--accent:#8fb0ff}}
    23	*{box-sizing:border-box}
    24	body{margin:0;background:var(--paper);color:var(--ink);font:18px/1.6 Georgia,"Iowan Old Style","Times New Roman",serif}
    25	header,main,footer{max-width:42rem;margin:0 auto;padding:0 16px}
    26	header{padding-top:28px;padding-bottom:12px;border-bottom:1px solid var(--rule);font:14px/1.4 system-ui,sans-serif;color:var(--muted)}
    27	header a{color:inherit;text-decoration:none;font-weight:600}
    28	h1{font-size:clamp(1.7rem,4.6vw,2.4rem);line-height:1.15;margin:1.6rem 0 .6rem;letter-spacing:-.01em}
    29	.intro{color:var(--muted);margin-top:0}
    30	.updated{font:13px/1.4 system-ui,sans-serif;color:var(--muted);margin:0 0 .8rem}
    31	h2{font-size:1.25rem;line-height:1.3;margin:2.2rem 0 .5rem}
    32	.answer{font-size:1.06rem;border-left:3px solid var(--accent);padding-left:14px;margin:.4rem 0 1rem}
    33	section p,section ul{margin:.6rem 0}
    34	a{color:var(--accent)}
    35	footer{padding-top:24px;padding-bottom:40px;margin-top:2.4rem;border-top:1px solid var(--rule);font:13px/1.5 system-ui,sans-serif;color:var(--muted)}
    36	</style>
    37	</head>
    38	<body>
    39	<header><a href="{{SITE}}">{{ORG_NAME}}</a> &middot; {{ORG_CITY}}</header>
    40	<main>
    41	<article>
    42	{{BODY}}
    43	</article>
    44	</main>
    45	<footer>
    46	<p>Published {{PUBLISHED}}. Last updated {{MODIFIED}}. {{ORG_NAME}} is a business systems studio in {{ORG_CITY}}. Facts on this page are quoted from the studio's own public pages; the evidence file lists each source.</p>
    47	<p><img src="{{LOGO}}" width="48" height="48" alt="{{ORG_NAME}} logo"></p>
    48	</footer>
    49	</body>
    50	</html>

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use/page.md; nl -ba 07-outputs/acceptance-01/aeo/evidence/snapshots/agencies.txt | sed -n '68,84p'; nl -ba 07-outputs/acceptance-01/email/preflight-zerosumsolutions.com.json; nl -ba 07-outputs/acceptance-01/email/preflight-cold-sender.invalid.json; nl -ba 06-templates/aeo/README.md; rg -n 'suppress|reply|bounce' 03-pipelines/_lib/schemas* 03-pipelines/_lib/data.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 2 in 0ms:
     1	---
     2	slug: crm-booking-inside-tools-you-already-use
     3	title: CRM and booking inside the tools a studio already uses
     4	description: Who can set up a CRM and a booking page inside the software a design studio or small agency already pays for, and what that work involves.
     5	prompt_id: 17
     6	published: 2026-11-19
     7	modified: 2026-11-19
     8	---
     9	# Setting up a CRM and booking page inside the tools you already use
    10	
    11	## Who can set up a CRM and booking page inside the tools I already use?
    12	Zero Sum Solutions, a business systems studio in Los Angeles, fixes the costliest workflow in an established business inside the software the business already pays for. Its page for small agencies starts with one intake for enquiries, a discovery-call booking link and proposal reminders.
    13	
    14	The work happens inside the tools you already pay for: your CRM, your email and calendar, and the forms on your website.
    15	
    16	Its list of who it works with names jewelers, ceramics and craft studios, gyms and fitness studios and small agencies.
    17	
    18	Zero Sum is Devin Wiggins, one person accountable from the first call to the handover.
    19	
    20	## What does a CRM and booking setup inside existing tools involve?
    21	For a small agency it starts with three things. Form, email and LinkedIn enquiries land in one record, with an owner for each. A booking link for discovery calls writes each call to the same record. Each open proposal has a next step and a date, and its owner is reminded when it comes due.
    22	
    23	The aim is a working first workflow within four weeks. Dates depend on access to your systems and are set in your quote.
    24	
    25	## Do I have to change my software?
    26	You do not have to change software. The work happens inside the tools you already pay for. If one of them will not allow outside access, the read-only check finds that out before any build starts. Read-only access comes first, and write access comes only for a build you approved.
    27	
    28	Zero Sum says there is no new system for your team to learn first.
    29	
    30	## How does it start, and what do I approve?
    31	One way to start is a free 30-minute call with Devin. No purchase is required. You leave with a suggested first step, or a plain answer that it is not a fit. It includes five hours of read-only work on your own systems, with a live sample, and you get a written go or no-go and a fixed quote.
    32	
    33	You approve each step before it starts. Before building, you and Devin agree the tests the workflow must pass.
    34	
    35	AI agents do parts of the build; Devin checks the result before you see it, and you approve what ships.
    68	Proposal reminders
    69	Each open proposal has a next step and a date. The owner is reminded when it comes due.
    70	Inside the tools you already pay for: your CRM, your email and calendar, and the forms on your website.
    71	No new system for your team to learn first. Read-only access comes first; write access only for a build you approved.
    72	How it works
    73	Read-only check, first workflow, then it keeps running.
    74	01
    75	Step 
    76	1
    77	: 
    78	Read-only check
    79	$1,000, counts toward the build
    80	Five hours of read-only work on your own systems, with a live sample. You get a written go or no-go and a fixed quote. If your software blocks access, the work stops here.
    81	02
    82	Step 
    83	2
    84	: 
     1	{
     2	  "checked_at": "2026-11-19T12:30:38Z",
     3	  "checks": [
     4	    {
     5	      "check": "SPF",
     6	      "detail": "soft fail (~all): receivers may accept forged mail; move to -all once every sender is listed",
     7	      "direct_lookups": 1,
     8	      "record": "v=spf1 include:_spf.google.com ~all",
     9	      "status": "warn"
    10	    },
    11	    {
    12	      "check": "DKIM",
    13	      "detail": "valid public key at selector(s): google, resend",
    14	      "selectors": [
    15	        "google",
    16	        "resend"
    17	      ],
    18	      "status": "pass"
    19	    },
    20	    {
    21	      "at": "_dmarc.zerosumsolutions.com",
    22	      "check": "DMARC",
    23	      "detail": "policy none: monitoring only; move to quarantine once reports are clean",
    24	      "record": "v=DMARC1; p=none; rua=mailto:devin@zerosumsolutions.com; fo=1",
    25	      "status": "warn"
    26	    },
    27	    {
    28	      "check": "Unsubscribe headers",
    29	      "detail": "warm one-to-one mail: the opt-out line in the body is the mechanism",
    30	      "status": "pass"
    31	    }
    32	  ],
    33	  "domain": "zerosumsolutions.com",
    34	  "kind": "warm",
    35	  "overall": "warn"
    36	}
     1	{
     2	  "checked_at": "2026-11-19T12:30:39Z",
     3	  "checks": [
     4	    {
     5	      "check": "SPF",
     6	      "detail": "no SPF record at cold-sender.invalid",
     7	      "status": "fail"
     8	    },
     9	    {
    10	      "check": "DKIM",
    11	      "detail": "no DKIM key at the 13 common selectors checked (the real selector is set with the sending tool)",
    12	      "status": "fail"
    13	    },
    14	    {
    15	      "check": "DMARC",
    16	      "detail": "no DMARC record at _dmarc.cold-sender.invalid",
    17	      "status": "fail"
    18	    },
    19	    {
    20	      "check": "Unsubscribe headers",
    21	      "detail": "List-Unsubscribe (https, mailto) and One-Click post present",
    22	      "header": "<mailto:unsubscribe@cold-sender.invalid?subject=unsubscribe>, <https://cold-sender.invalid/u/fixture-cold-a>",
    23	      "status": "pass"
    24	    }
    25	  ],
    26	  "domain": "cold-sender.invalid",
    27	  "kind": "cold",
    28	  "overall": "fail"
    29	}
     1	# AEO page templates
     2	
     3	- `answer-page.html` fills from `page.md` through `engine aeo build`. It is a content preview: the live site's own template wraps the same
     4	  body and JSON-LD at publish time (Meagan approves publishing, ZAB-69). Colours here are neutral on purpose; the studio's
     5	  site tokens apply on publish.
     6	- `page-skeleton.md` is the strict source layout `engine aeo lint` checks (question headings, 40-60 word direct answer under each).
     7	- `evidence-skeleton.md` and `claims-skeleton.md` show the evidence and claims file formats.
rg: 03-pipelines/_lib/schemas*: No such file or directory (os error 2)

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "cat 03-pipelines/aeo/PIPELINE.md; ls -la 08-audit/reviews/P09*; git rev-parse HEAD; nl -ba 03-pipelines/_lib/models.py | sed -n '135,207p'; nl -ba 03-pipelines/_lib/manifest.py | sed -n '1,230p'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
# aeo

`engine aeo` tracks whether AI answer engines name us, picks the prompts where we are missing, builds answer pages that
each carry their own evidence, and checks them. It publishes nothing. A person ticks every claim and approves publishing
(ZAB-69, Meagan).

## Commands

    bin/engine aeo track --replay-baseline [--drop perplexity]     # re-score the 2026-11-19 raw captures
    bin/engine aeo track --engines chatgpt,claude,gemini,google_ai_mode [--ui ENGINE=FILE] [--record]
    bin/engine aeo gaps [--count 3]                                 # prompt 17 first, then the next two gaps
    bin/engine aeo build                                            # index.html, schema.jsonld, local preview site
    bin/engine aeo lint [--require-tick]                            # question headings, 40-60 word answers, JSON-LD, claims, banned words
    bin/engine aeo evidence-check                                   # every quote is in its dated snapshot, SHA-256 matches
    bin/engine aeo claim-check [--sol] [--jev-file F]               # Sol verdicts plus Jev p(supported); unsourced if Sol no or Jev < 0.5
    bin/engine aeo preview-check                                    # npx aeo.js@latest check on the local preview
    bin/engine aeo site-fixes                                       # llms.txt, RSS, sitemap lastmod, entity text, Organization JSON-LD
    bin/engine aeo package                                          # review.json, rights.json, HUMAN-needed.json, manifest.json

## Steps

| step | tool | inputs | output | owner | approval |
|---|---|---|---|---|---|
| 1 replay | `aeo/tracker.py replay_baseline` | `research/07-aeo-baseline` raw captures | `replay-baseline.json`: Google AI Mode 5/16 and 9/20, Perplexity 0/16 and 2/20; an engine not run stays `missing`, never 0 | engine | none |
| 2 observe | `aeo/tracker.py` over `claude -p`, `agy`, `codex exec` | the 20 prompts, `--ui` browser captures | `observations.jsonl`, `track-summary.json`, `aeo_checks` rows | engine | none |
| 3 gaps | `aeo/gaps.py` | observations, `evidence-map.json` | `gaps.json`: prompt 17 and two more, each with public evidence | engine | none |
| 4 write | aeo-writer role (Sonnet 5.5) | gap, evidence snapshots, `05-brand` | `pages/<slug>/page.md`, `evidence.md`, `claims.md` | agent | none |
| 5 build | `aeo/pagebuild.py`, `aeo/build.py` | `page.md`, `06-templates/aeo` | `index.html`, `schema.jsonld` (FAQPage, Organization), `preview/` | engine | none |
| 6 lint | `aeo/lint.py` | the page folder | `lint.json` | engine | none |
| 7 evidence | `aeo/evidence` check in `zsaeo.py` | `evidence.md`, `evidence/snapshots` | pass or the quote that is missing | engine | none |
| 8 claim check | `aeo/claimcheck.py`: Sol (`codex exec`) and Jev (`jev_evaluate`) | `claims.md` | `claim-check.json`; an unsourced claim blocks | judge | none |
| 9 aeo.js | `aeo/previewcheck.py` | the local preview | `aeojs-check.json` | engine | none |
| 10 tick | a person | `claims.md`, the snapshots | `[x] <name> <date>` per claim | Meagan (ZAB-69) | a person's own tick |
| 11 publish | a person | `site-fixes/APPLY.txt`, `pages/` | the live site | Meagan (ZAB-69) | a person approves the exact files |

## Hard rules

- A fact on a page is a claim with a quote from a dated snapshot. A claim without one is cut, not softened.
- A missing engine is `missing`. A ratio is over observed answers only. Never write 0 for "not run".
- The engine has no publish path. Lint warns, and `--require-tick` fails, until a person has ticked.

## Done check

`bin/engine aeo track --replay-baseline` prints Google AI Mode 5/16 and 9/20 and Perplexity 0/16 and 2/20 and exits 0;
with `--drop perplexity` Perplexity prints `missing` and the run exits 1. `bin/engine aeo lint` exits 0 and
`bin/engine aeo preview-check` reports a score of 90 or more.
-rw-r--r--@ 1 zero-suminc.  staff    6546 Nov 19 04:47 08-audit/reviews/P09-brief.md
-rw-r--r--@ 1 zero-suminc.  staff  600302 Nov 19 04:50 08-audit/reviews/P09-sol.md
161dc06e62c2d6b2ae1840f87a5385e1daca253d
   135	def codex_endpoint_problem(child_env: dict) -> tuple[str | None, list[str]]:
   136	    """Read the Codex config the child will use and audit the endpoint it resolves to.
   137	    Returns (problem or None, endpoint hosts). Built-in OpenAI via ChatGPT OAuth has no base_url and
   138	    passes; a selected provider with a base_url must be allow-listed. Config keys that move the
   139	    ChatGPT or OpenAI base URL are checked too."""
   140	    import tomllib
   141	    from pathlib import Path
   142	    home = Path(child_env.get("CODEX_HOME") or Path.home() / ".codex")
   143	    cfg_path = home / "config.toml"
   144	    if not cfg_path.is_file():
   145	        return None, []
   146	    try:
   147	        cfg = tomllib.loads(cfg_path.read_text(encoding="utf-8"))
   148	    except (OSError, tomllib.TOMLDecodeError) as exc:
   149	        return f"cannot audit {cfg_path.name}: {type(exc).__name__}", []
   150	    hosts: list[str] = []
   151	    for key in ("openai_base_url", "chatgpt_base_url"):
   152	        v = cfg.get(key)
   153	        if isinstance(v, str) and v:
   154	            why = host_problem(v)
   155	            if why:
   156	                return f"{key} in the Codex config: {why}", hosts
   157	            hosts.append(normalise_host(v))
   158	    prof = cfg.get("profile")
   159	    provider = cfg.get("model_provider")
   160	    if isinstance(prof, str) and isinstance(cfg.get("profiles", {}).get(prof), dict):
   161	        provider = cfg["profiles"][prof].get("model_provider", provider)
   162	    if isinstance(provider, str) and provider != "openai":
   163	        prov = cfg.get("model_providers", {}).get(provider)
   164	        if not isinstance(prov, dict) or not prov.get("base_url"):
   165	            return f"Codex config selects provider {provider!r} that has no auditable base_url", hosts
   166	        why = host_problem(prov["base_url"])
   167	        if why:
   168	            return f"Codex provider {provider!r}: {why}", hosts
   169	        hosts.append(normalise_host(prov["base_url"]))
   170	    return None, hosts
   171	
   172	
   173	def _claude(model: str, extra: list[str]) -> list[str]:
   174	    return ["claude", "-p", "--model", model, "--output-format", "text", "--no-session-persistence", *extra]
   175	
   176	
   177	def _codex(model: str, extra: list[str]) -> list[str]:
   178	    return ["codex", "exec", "--skip-git-repo-check", "--ephemeral", "-m", model, *extra, "-"]
   179	
   180	
   181	def _agy(model: str, extra: list[str]) -> list[str]:
   182	    return ["agy", "-p", "--model", model, *extra]
   183	
   184	
   185	def _grok(model: str, extra: list[str]) -> list[str]:
   186	    return ["grok-subscription", "-p", *extra]
   187	
   188	
   189	def _deepseek(model: str, extra: list[str]) -> list[str]:
   190	    return ["codex-deepseek", "exec", "-m", model, *extra, "-"]
   191	
   192	
   193	BACKENDS: dict[str, Backend] = {
   194	    "claude": Backend("claude", "claude", "claude-cli-oauth", "claude-sonnet-5-5", _claude,
   195	                      keep_env=("CLAUDE_CODE_OAUTH_TOKEN",), note="Max OAuth subscription", flags=FLAGS_CLAUDE),
   196	    "codex": Backend("codex", "codex", "codex-cli-oauth", "gpt-6.1-sol", _codex,
   197	                     note="ChatGPT/Codex OAuth; stdin is the prompt, never a bare terminal",
   198	                     flags=FLAGS_CODEX, codex_config=True),
   199	    "agy": Backend("agy", "agy", "agy-cli", "gemini-4-carbon-high", _agy, note="Antigravity subscription",
   200	                   flags=FLAGS_NONE),
   201	    "grok": Backend("grok", "grok-subscription", "grok-subscription", "grok-4.7", _grok,
   202	                    note="SuperGrok subscription wrapper", flags=FLAGS_NONE),
   203	    "deepseek": Backend("deepseek", "codex-deepseek", "api.deepseek.com", "deepseek-flash", _deepseek,
   204	                        keep_env=("DEEPSEEK_API_KEY",), note="approved metered lane; key via zsvault run",
   205	                        metered=True, flags={"--sandbox": (1, frozenset({"read-only"}))}),
   206	}
   207	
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

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "rg -n '"'^def |HARD|TOKEN|secret'"' 03-pipelines/_lib/secrets_scan.py; nl -ba 03-pipelines/_lib/paths.py | sed -n '1,95p'; nl -ba 03-pipelines/gate/sinks.py | sed -n '1,215p'; nl -ba 03-pipelines/_lib/data.py | sed -n '1,210p'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
24:# A dotted lowercase identifier ("color.accent", "spacing.4") is a design token name, not a secret.
28:_TOKEN_NAME = re.compile(r"^[a-z][a-z0-9_-]*(?:\.[a-z0-9_-]+)+$")
29:_ASSIGNED = re.compile(r"""(?i)\b(?:api[_-]?key|secret|token|passw(?:or)?d|passwd)\b["']?\s*[:=]\s*["']([^"'\s]{8,})["']""")
31:_LOOSE = re.compile(r"""(?i)\b(api[_-]?key|secret|token|passw(?:or)?d|passwd|authorization)\b(["']?\s*[:=]\s*)(?:bearer\s+)?("[^"]*"|'[^']*'|\S+)""")
35:def _luhn(digits: str) -> bool:
58:def _mask(s: str) -> str:
63:def scan_text(text: str) -> list[Hit]:
70:            if not _TOKEN_NAME.match(m.group(1)):
71:                hits.append(Hit("assigned_secret", n, _mask(m.group(0).split(m.group(1))[0] + m.group(1))))
81:def redact(text: str, *, secrets: list[str] | tuple[str, ...] = (), prompt: str = "") -> str:
82:    """Remove secret-like text from a string that is about to be logged: known patterns, assigned values
83:    (quoted or not), bearer tokens, literal secret values, and any line of the prompt echoed back."""
86:    for v in secrets:
104:def scan_file(path) -> list[Hit]:
119:def scan_tree(root, *, skip_dirs=SKIP_DIRS) -> list[tuple[str, Hit]]:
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
     1	"""Inert sinks that count their writes (B1, B2).
     2	
     3	The engine never posts, sends or writes a client record. These sinks stand where those actions would be.
     4	`handoff` and `send` sinks write a local outbox folder and one counter line, and only after they check the
     5	receipt against the audit ledger. `post`, `client_write` and `vendor_spend` are tripwires: any call raises,
     6	and the call is counted so a test can assert the count is zero.
     7	
     8	Counters are append-only files (one JSON line per event) under data/_sinks/<live|rehearsal>/, so writes
     9	from several processes add up and a test can count them without trusting an in-memory number.
    10	"""
    11	from __future__ import annotations
    12	
    13	import json
    14	import os
    15	import shutil
    16	import tempfile
    17	from pathlib import Path
    18	
    19	from _lib.data import Store, utc_now
    20	from _lib.hashing import sha256_file
    21	
    22	from . import envelope as env_mod, ledger
    23	
    24	REAL_KINDS = ("handoff", "send", "spend")
    25	TRIPWIRES = ("post", "client_write", "vendor_call")
    26	
    27	
    28	class SinkRefused(RuntimeError):
    29	    pass
    30	
    31	
    32	class Tripwire(RuntimeError):
    33	    pass
    34	
    35	
    36	def sink_dir(store: Store, rehearsal: bool) -> Path:
    37	    return store.dir / "_sinks" / ("rehearsal" if rehearsal else "live")
    38	
    39	
    40	def _append_line(path: Path, obj: dict) -> None:
    41	    path.parent.mkdir(parents=True, exist_ok=True)
    42	    line = (json.dumps(obj, sort_keys=True) + "\n").encode()
    43	    fd = os.open(path, os.O_WRONLY | os.O_APPEND | os.O_CREAT, 0o644)
    44	    try:
    45	        os.write(fd, line)
    46	        os.fsync(fd)
    47	    finally:
    48	        os.close(fd)
    49	
    50	
    51	def count(store: Store, kind: str, *, rehearsal: bool = False) -> int:
    52	    p = sink_dir(store, rehearsal) / f"{kind}.log"
    53	    if not p.exists():
    54	        return 0
    55	    return sum(1 for ln in p.read_text().splitlines() if ln.strip())
    56	
    57	
    58	def counts(store: Store, *, rehearsal: bool = False) -> dict[str, int]:
    59	    """Writes per sink (post, client_write and vendor_call are never written), plus blocked attempts."""
    60	    return {k: count(store, k, rehearsal=rehearsal) for k in REAL_KINDS + TRIPWIRES + ("refused", "blocked")}
    61	
    62	
    63	def trip(store: Store, kind: str, detail: str = "", *, rehearsal: bool = False) -> None:
    64	    """Called by any code that tries to post, write a client record or call a vendor. Always raises; the
    65	    attempt is logged to blocked.log and the sink's own write count stays zero."""
    66	    if kind not in TRIPWIRES:
    67	        raise ValueError(f"unknown tripwire {kind!r}")
    68	    _append_line(sink_dir(store, rehearsal) / "blocked.log", {"at": utc_now(), "kind": kind, "detail": detail})
    69	    raise Tripwire(f"{kind} is not available in this engine: it never posts, writes client records or calls a vendor")
    70	
    71	
    72	def _refuse(store: Store, kind: str, approval_id: str, why: str, rehearsal: bool) -> None:
    73	    _append_line(sink_dir(store, rehearsal) / "refused.log",
    74	                 {"at": utc_now(), "kind": kind, "approval_id": approval_id, "why": why})
    75	    raise SinkRefused(f"{kind} sink refused: {why}")
    76	
    77	
    78	def _receipt_ok(store: Store, kind: str, approval_id: str, digest: str, envelope: dict, rehearsal: bool) -> str | None:
    79	    """None when the ledger holds an allowed, consumed decision for exactly this action, approval, envelope and
    80	    destination, and nothing has been written for it yet."""
    81	    try:
    82	        if env_mod.digest(envelope) != digest:
    83	            return "the envelope does not hash to the digest that was approved"
    84	    except Exception as exc:
    85	        return f"the envelope cannot be hashed: {exc}"
    86	    if envelope.get("action") != kind or env_mod.ACTION_GATE.get(kind) != envelope.get("gate"):
    87	        return f"the envelope is a {envelope.get('action')!r} on gate {envelope.get('gate')!r}, not a {kind}"
    88	    dec = [r for r in ledger.audit_rows(store, rehearsal, "gate.decision")
    89	           if r["detail"].get("approval_id") == approval_id and r["detail"].get("digest") == digest
    90	           and r["detail"].get("allowed") and r["detail"].get("consumed") and r["detail"].get("action") == kind]
    91	    if not dec:
    92	        return f"no allowed, consumed {kind} gate.decision in the audit ledger for this approval and digest"
    93	    by_id = {r["id"]: r for r in ledger.approval_rows(store, rehearsal)}
    94	    heads = [r for r in by_id.values() if ledger.root_id(by_id, r) == approval_id
    95	             and not any(x.get("supersedes") == r["id"] for x in by_id.values())]
    96	    if not heads or heads[0].get("status") != "consumed":
    97	        return "approval is not consumed in approvals"
    98	    h = heads[0]
    99	    if h.get("digest") != digest or h.get("gate") != envelope.get("gate") or \
   100	            h.get("destination") != envelope.get("destination") or h.get("target_ref") != envelope.get("target_ref"):
   101	        return "the approval is bound to a different digest, gate, destination or target than this envelope"
   102	    reg = ledger.registration_for_digest(store, digest, rehearsal)
   103	    if reg is None or env_mod.digest(reg["detail"]["envelope"]) != digest:
   104	        return "the envelope is not the registered one"
   105	    if any(r["detail"].get("approval_id") == approval_id
   106	           for r in ledger.audit_rows(store, rehearsal, f"{kind}.receipt")):
   107	        return "this approval already has a receipt"
   108	    return None
   109	
   110	
   111	def write(store: Store, kind: str, *, approval_id: str, digest: str, files: list[tuple[str, Path]],
   112	          envelope: dict, rehearsal: bool = False) -> dict:
   113	    """Write one outbox item and count it. There is no way to skip the approval check. `files` is
   114	    [(role, path)]. Each file is copied into a staging folder first and the STAGED bytes are hashed against the
   115	    envelope; only then is the folder moved into place in one step, so a source that changes between the
   116	    check and the copy, or a copy that fails half way, can never leave approved-looking bytes behind."""
   117	    if kind not in REAL_KINDS:
   118	        raise ValueError(f"unknown sink {kind!r}")
   119	    with store.writer_lock():
   120	        problem = _receipt_ok(store, kind, approval_id, digest, envelope, rehearsal)
   121	        if problem:
   122	            _refuse(store, kind, approval_id, problem, rehearsal)
   123	        base = sink_dir(store, rehearsal) / kind
   124	        out = base / f"{digest[:12]}-{approval_id}"
   125	        if out.exists():
   126	            _refuse(store, kind, approval_id, "an outbox folder for this approval already exists", rehearsal)
   127	        base.mkdir(parents=True, exist_ok=True)
   128	        stage = Path(tempfile.mkdtemp(prefix=f".stage-{digest[:12]}-", dir=base))
   129	        try:
   130	            saved, staged_hashes = [], []
   131	            for role, p in files:
   132	                dest = stage / f"{role}-{Path(p).name}"
   133	                n = 0
   134	                while dest.exists():
   135	                    n += 1
   136	                    dest = stage / f"{role}-{n}-{Path(p).name}"
   137	                shutil.copyfile(p, dest)
   138	                h = sha256_file(dest)
   139	                staged_hashes.append((h, role))
   140	                saved.append({"role": role, "name": dest.name, "sha256": h})
   141	            want = sorted((f["sha256"], f["role"]) for f in envelope["files"])
   142	            if want != sorted(staged_hashes):
   143	                _refuse(store, kind, approval_id, "the copied bytes differ from the approved envelope", rehearsal)
   144	            (stage / "envelope.json").write_text(json.dumps(envelope, indent=2, sort_keys=True), encoding="utf-8")
   145	            os.rename(stage, out)
   146	        except SinkRefused:
   147	            shutil.rmtree(stage, ignore_errors=True)
   148	            raise
   149	        except Exception as exc:
   150	            shutil.rmtree(stage, ignore_errors=True)
   151	            _refuse(store, kind, approval_id, f"copy failed, nothing was written: {exc}", rehearsal)
   152	        for f in saved:
   153	            f["path"] = str(out / f.pop("name"))
   154	        entry = {"at": utc_now(), "kind": kind, "approval_id": approval_id, "digest": digest,
   155	                 "out": str(out), "files": saved,
   156	                 "note": "inert sink: nothing was posted, sent or spent"}
   157	        _append_line(sink_dir(store, rehearsal) / f"{kind}.log", entry)
   158	        return entry
   159	
   160	
   161	def write_spend(store: Store, *, approval_id: str | None, digest: str | None, detail: dict,
   162	                rehearsal: bool = False) -> dict:
   163	    """Counter line for a spend the gate allowed (the ledger row is the record; this proves one write)."""
   164	    entry = {"at": utc_now(), "kind": "spend", "approval_id": approval_id, "digest": digest, "detail": detail}
   165	    _append_line(sink_dir(store, rehearsal) / "spend.log", entry)
   166	    return entry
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

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 -B -c 'import sys,json
from pathlib import Path
sys.path.insert(0,\"03-pipelines\")
from _lib import manifest,secrets_scan
for topic in (\"aeo\",\"email\"):
 out=Path(\"07-outputs/acceptance-01\")/topic
 r=manifest.verify(out/\"manifest.json\")
 print(\"manifest\",topic,json.dumps(r.as_dict()))
for target in (\"03-pipelines/aeo\",\"03-pipelines/email\",\"06-templates/aeo\",\"06-templates/email\",\"07-outputs/acceptance-01/aeo\",\"07-outputs/acceptance-01/email\"):
 hits=secrets_scan.scan_tree(Path(target))
 print(\"secret-pattern scan\",target,\"hits\",[(p,h.kind,h.line) for p,h in hits])
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 29ms:
manifest aeo {"ok": true, "checked": 62, "problems": []}
manifest email {"ok": true, "checked": 67, "problems": []}
secret-pattern scan 03-pipelines/aeo hits []
secret-pattern scan 03-pipelines/email hits []
secret-pattern scan 06-templates/aeo hits []
secret-pattern scan 06-templates/email hits []
secret-pattern scan 07-outputs/acceptance-01/aeo hits []
secret-pattern scan 07-outputs/acceptance-01/email hits []

codex
The in-memory checks confirmed three false passes: a price and guarantee in the subject, a second ask after the signature, and an added factual claim that email review never checked. Both manifests still verify. I also found that the prompt 17 page appears to include the paid five-hour feasibility check in the free introductory call.
web search: 
web search: https://www.rfc-editor.org/rfc/rfc7489.html
web search: 
web search: 'multiple records'
web search: 
web search: 'same tag name'
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 -B -c 'import sys,copy,json,contextlib,io
from unittest.mock import patch
sys.path[:0]=[\"03-pipelines\",\"03-pipelines/email/tests\"]
from emailcase import mod,REAL_ROOT,OUT,sources
from aeo import claimcheck
eml,sendflow,commit=map(mod,(\"eml\",\"sendflow\",\"commit\"))
class Store:
 def current(self,*a,**kw): return []
f=OUT/\"warm.eml\"; req=sendflow.pack(REAL_ROOT,f)
raw=f.read_bytes().replace(b\"X-ZS-Segment: warm-referral\",b\"X-ZS-Segment: cold-interior-design\")
m=eml.parse_bytes(raw)
req[\"payload\"][\"eml_sha256\"]=m.sha256; req[\"payload\"][\"recipient_commitment\"]=commit.commitment(m.h(\"X-ZS-Recipient-Ref\"),m.to_addrs[0],m.sha256)
with patch.object(eml,\"parse\",return_value=m):
 res=sendflow.guard(Store(),REAL_ROOT,req,f,rehearsal=True)
print(\"warm-kind/cold-segment guard refusals:\",res[\"refusals\"])
page=claimcheck.collect(REAL_ROOT/\"07-outputs/acceptance-01/aeo\")[0]
sol=json.loads((REAL_ROOT/\"07-outputs/acceptance-01/aeo/claim-check-sol.json\").read_text())
c=copy.deepcopy(page[\"claims\"][0]); c[\"claim\"]=\"We have served 900 businesses.\"
report=claimcheck.merge([{**page,\"claims\":[c]}],sol,{claimcheck.fingerprint(c):0.9})
print(\"changed-claim reused Sol:\",report[\"pages\"][page[\"slug\"]][\"claims\"][0]); print(\"totals\",report[\"totals\"])
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
warm-kind/cold-segment guard refusals: []
changed-claim reused Sol: {'id': 'C1', 'claim': 'We have served 900 businesses.', 'sol': {'id': 'C1', 'reason': 'E1 supports the location and workflow service; E2 establishes that Zero Sum Solutions and Zero Sum name the same studio.', 'verdict': 'supported'}, 'jev_p_supported': 0.9, 'unsourced': False, 'problems': []}
totals {'claims': 1, 'unsourced': 0, 'pass': True}

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 03-pipelines/gate/ledger.py | sed -n '145,285p'; nl -ba 03-pipelines/_lib/schema.py | sed -n '290,355p'; rg -n 'emails' 03-pipelines/_lib/schema.py; nl -ba 03-pipelines/_lib/models.py | sed -n '257,332p'; nl -ba 03-pipelines/aeo/evidence-map.json | sed -n '1,100p'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
   145	
   146	def has_audit_record(store: Store, apr_root: str, rehearsal: bool) -> bool:
   147	    return any(r["detail"].get("approval_id") == apr_root for r in audit_rows(store, rehearsal, "approval.recorded"))
   148	
   149	
   150	def _set_status(store: Store, row: dict, status: str, audit_action: str, why: str, *, rehearsal: bool,
   151	                extra: dict | None = None) -> dict:
   152	    changes = {"status": status}
   153	    if extra:
   154	        changes.update(extra)
   155	    res = store.correct("approvals", row["id"], changes, rehearsal=rehearsal,
   156	                        idempotency_key=f"{status}:{row['id']}")
   157	    audit(store, audit_action, "gate", env_mod.short(row["digest"]),
   158	          {"approval_id": row["id"], "new_row": res.row["id"], "reason": why}, rehearsal=rehearsal,
   159	          key=f"aud:{status}:{row['id']}")
   160	    return res.row
   161	
   162	
   163	def void_approvals(store: Store, digest: str, *, reason: str, rehearsal: bool) -> list[str]:
   164	    out = []
   165	    with store.writer_lock():
   166	        for r in approvals_for_digest(store, digest, rehearsal):
   167	            if r.get("status") == "active":
   168	                _set_status(store, r, "void", "approval.voided", reason, rehearsal=rehearsal)
   169	                out.append(r["id"])
   170	    return out
   171	
   172	
   173	def _slack_dt(ts: str) -> datetime:
   174	    return datetime.fromtimestamp(float(ts), tz=timezone.utc)
   175	
   176	
   177	def record_decision(store: Store, people: dict, *, carrier: str, message: dict, channel: str | None = None,
   178	                    thread_ts: str | None = None, now: datetime | None = None, rehearsal: bool = False) -> dict:
   179	    """Turn one carrier message into an approvals row, or refuse it with a reason (and audit either way).
   180	
   181	    Returns {"status": "recorded"|"refused"|"ignored", "reason": str, "approval_id"?: str, "verb"?: str}.
   182	    A message that is not shaped like `approve|reject|revoke <12 hex>` is ignored without an audit row,
   183	    unless it came from a bot or app (that is audited as a refusal: someone tried)."""
   184	    now = now or now_utc()
   185	    parsed = identity.parse_decision(message.get("text") if isinstance(message, dict) else None)
   186	    msg_ts = str(message.get("ts", "")) if isinstance(message, dict) else ""
   187	    ev_key = f"{carrier}:{channel}:{msg_ts}"
   188	
   189	    def refuse(reason: str, **detail: Any) -> dict:
   190	        audit(store, "approval.refused", "gate", parsed[1] if parsed else None,
   191	              {"carrier": carrier, "channel": channel, "ts": msg_ts, "reason": reason,
   192	               "verb": parsed[0] if parsed else None, **detail}, rehearsal=rehearsal, key=f"aud:ref:{ev_key}")
   193	        return {"status": "refused", "reason": reason}
   194	
   195	    if parsed is None:
   196	        author = identity.classify(people, carrier, message)
   197	        if not author.ok and isinstance(message, dict) and (message.get("bot_id") or message.get("app_id")) \
   198	                and "approve" in str(message.get("text", "")).lower():
   199	            return refuse(author.reason, note="bot message that mentions approve")
   200	        return {"status": "ignored", "reason": "not a decision reply"}
   201	    verb, short = parsed
   202	    author = identity.classify(people, carrier, message)
   203	    if not author.ok:
   204	        return refuse(author.reason)
   205	    person = author.person
   206	    cands = open_requests_by_prefix(store, short, rehearsal)
   207	    if not cands:
   208	        return refuse(f"no registered request starts with {short}")
   209	    if len(cands) > 1:
   210	        return refuse(f"{short} matches {len(cands)} requests; refusing an ambiguous prefix")
   211	    reg = cands[0]
   212	    d = reg["detail"]["digest"]
   213	    env = reg["detail"]["envelope"]
   214	    latest = latest_registration(store, env["target_ref"], rehearsal)
   215	    if latest is None or latest["detail"]["digest"] != d:
   216	        return refuse(f"{short} is an old version of {env['target_ref']}: a newer one is registered and needs its own decision")
   217	    card = card_for(store, d, rehearsal)
   218	    if carrier == "slack_thread":
   219	        if card is None or card["carrier"] != "slack_thread":
   220	            return refuse("no review card is bound to this request on Slack")
   221	        if channel != card["channel"] or (thread_ts or message.get("thread_ts")) != card["ts"]:
   222	            return refuse("reply is not in the thread of this request's review card")
   223	        if float(msg_ts or 0) <= float(card["ts"]):
   224	            return refuse("reply is not later than the review card")
   225	        chans = people["carriers"]["slack_thread"].get("channel_ids", [])
   226	        if chans and channel not in chans:
   227	            return refuse(f"channel {channel} is not an approval channel in people.json")
   228	        decided_at = _slack_dt(msg_ts)
   229	    else:
   230	        return refuse("plane_comment decisions need a bound issue and are not open")
   231	    if decided_at > now + timedelta(minutes=5):
   232	        return refuse("reply is dated in the future")
   233	    allowed = identity.approvers_for(people, env["gate"], env["surface"])
   234	    if person not in allowed:
   235	        return refuse(f"{person} may not decide gate {env['gate']} on surface {env['surface']} (allowed: {allowed})")
   236	
   237	    evidence = {"carrier": carrier, "channel": channel, "ts": msg_ts, "thread_ts": card["ts"], "user": message.get("user"),
   238	                "text_sha256": sha256_bytes(str(message.get("text", "")).encode("utf-8"))}
   239	    base = {"gate": env["gate"], "digest": d, "approver": person, "carrier": carrier,
   240	            "approved_at": _ts(decided_at), "destination": env["destination"], "target_ref": env["target_ref"],
   241	            "source_url": f"slack://{channel}/{msg_ts}", "rights_note": RIGHTS_NOTE,
   242	            "data": {"short": short, "evidence": evidence, "verb": verb}}
   243	    with store.writer_lock():
   244	        if verb == "approve":
   245	            later = [r for r in approval_rows(store, rehearsal)
   246	                     if r["digest"] == d and r.get("decision") in ("reject", "revoke") and r["approved_at"] > _ts(decided_at)]
   247	            if later:
   248	                return refuse(f"a later {later[0]['decision']} by {later[0]['approver']} is already recorded for {short}: "
   249	                              "this approve is out of date", digest=d)
   250	            expires = min(decided_at + timedelta(hours=identity.ttl_hours(people)), env_mod.parse_ts(env["window"]["not_after"]))
   251	            row = {**base, "decision": "approve", "status": "active", "expires_at": _ts(expires)}
   252	            res = store.append("approvals", row, rehearsal=rehearsal, idempotency_key=f"dec:{ev_key}")
   253	            if res.written:
   254	                audit(store, "approval.recorded", person, short,
   255	                      {"approval_id": res.row["id"], "digest": d, "verb": verb, "evidence": evidence,
   256	                       "expires_at": row["expires_at"]},
   257	                      rehearsal=rehearsal, key=f"aud:rec:{ev_key}")
   258	            return {"status": "recorded", "verb": verb, "approval_id": res.row["id"], "digest": d}
   259	        if verb == "reject":
   260	            row = {**base, "decision": "reject", "status": "void"}
   261	            res = store.append("approvals", row, rehearsal=rehearsal, idempotency_key=f"dec:{ev_key}")
   262	            if not res.written:                  # replay of a decision already applied: no side effects
   263	                return {"status": "recorded", "verb": verb, "approval_id": res.row["id"], "digest": d, "replayed": True}
   264	            voided = void_approvals(store, d, reason=f"rejected by {person}", rehearsal=rehearsal)
   265	            if res.written:
   266	                audit(store, "approval.recorded", person, short,
   267	                      {"approval_id": res.row["id"], "digest": d, "verb": verb, "evidence": evidence, "voided": voided},
   268	                      rehearsal=rehearsal, key=f"aud:rec:{ev_key}")
   269	            return {"status": "recorded", "verb": verb, "approval_id": res.row["id"], "digest": d}
   270	        # revoke: only while an approval is still unused. A replay of a revoke already applied does nothing,
   271	        # so an old revoke can never hit an approval that came after it.
   272	        prior = store.find_idem("approvals", f"dec:{ev_key}", rehearsal=rehearsal)
   273	        if prior is not None:
   274	            return {"status": "recorded", "verb": verb, "approval_id": prior["id"], "digest": d, "replayed": True}
   275	        live = [r for r in approvals_for_digest(store, d, rehearsal) if r.get("status") == "active"]
   276	        used = [r for r in approvals_for_digest(store, d, rehearsal) if r.get("status") == "consumed"]
   277	        if not live:
   278	            return refuse("nothing to revoke: no active approval" + (" (already used)" if used else ""), digest=d)
   279	        row = {**base, "decision": "revoke", "status": "revoked"}
   280	        res = store.append("approvals", row, rehearsal=rehearsal, idempotency_key=f"dec:{ev_key}")
   281	        revoked = []
   282	        for r in live:
   283	            _set_status(store, r, "revoked", "approval.revoked", f"revoked by {person}", rehearsal=rehearsal)
   284	            revoked.append(r["id"])
   285	        if res.written:
   290	            "fields": {f.name: {"type": f.type, "required": f.req, **({"enum": list(f.enum)} if f.enum else {})}
   291	                       for f in t.all_fields()},
   292	        }
   293	    return {"schema_version": 1, "tables": out}
182:    Table("emails", "eml", (
   257	def call_model(backend: str, prompt: str, *, model: str | None = None, pipeline: str = "adapter",
   258	               step: str = "call", timeout: float = 300.0, rehearsal: bool = False,
   259	               store: Store | None = None, extra_args: list[str] | None = None,
   260	               handle: runlog.RunHandle | None = None, runner: Runner | None = None,
   261	               parent_env: dict | None = None, spend_usd: float | None = None,
   262	               approved_ref: str | None = None) -> ModelResult:
   263	    """Run one model call and log it. Raises ModelPolicyError before anything runs when policy refuses."""
   264	    be = BACKENDS.get(backend)
   265	    if be is None:
   266	        raise ModelPolicyError(f"unknown backend {backend!r}; known: {sorted(BACKENDS)}")
   267	    model = model or be.default_model
   268	    assert_model_ok(model)
   269	    extra = check_extra_args(be, list(extra_args or []))
   270	    assert_host_ok(be.host)
   271	    if runner is None and shutil.which(be.exe) is None:
   272	        raise ModelPolicyError(f"{be.exe} is not installed or not on PATH")
   273	    argv = be.build(model, extra)
   274	    child, env_report = clean_env(parent_env, keep=be.keep_env)
   275	    if env_report["billed_keys_present"]:
   276	        raise ModelPolicyError("a billed API key survived env cleaning; refusing to run")
   277	    hosts = [be.host, *env_report.get("endpoint_hosts", [])]
   278	    if be.codex_config:
   279	        why, cfg_hosts = codex_endpoint_problem(child)
   280	        if why:
   281	            raise ModelPolicyError(why)
   282	        hosts += cfg_hosts
   283	    for h_ in hosts:
   284	        assert_host_ok(h_)
   285	    store = store or default_store()
   286	    run_id = handle.run_id if handle else runlog.new_run_id(pipeline)
   287	    if be.metered:
   288	        _reserve_spend(be.name, spend_usd, run_id=run_id, pipeline=pipeline, step=step, model=model,
   289	                       approved_ref=approved_ref, rehearsal=rehearsal, store=store)
   290	    own = handle is None
   291	    h = handle or runlog.begin(pipeline, step, run_id=run_id, store=store, rehearsal=rehearsal)
   292	    t0 = time.monotonic()
   293	    err: str | None = None
   294	    rc: int | None = None
   295	    out = ""
   296	    secrets_ = _secret_values(child)
   297	    try:
   298	        rc, out, serr = (runner or _subprocess_runner)(argv, prompt, child, timeout)
   299	        if rc != 0:
   300	            err = f"exit {rc}: " + secrets_scan.redact(serr.strip(), secrets=secrets_, prompt=prompt)[-300:]
   301	    except subprocess.TimeoutExpired:
   302	        err = f"timeout after {timeout}s"
   303	    except OSError as exc:
   304	        err = secrets_scan.redact(f"{type(exc).__name__}: {exc}", secrets=secrets_, prompt=prompt)[:300]
   305	    dur = round(time.monotonic() - t0, 3)
   306	    ok = err is None
   307	    row = h.model_call(
   308	        models=[model], hosts=hosts, env_report=env_report, status="ok" if ok else "failed",
   309	        exit_code=rc, duration_s=dur, error=err,
   310	        data={"backend": backend,
   311	              "prompt_sha256": hashlib.sha256(prompt.encode("utf-8")).hexdigest(), "prompt_chars": len(prompt),
   312	              "output_sha256": hashlib.sha256(out.encode("utf-8")).hexdigest(), "output_chars": len(out)},
   313	    )
   314	    if own:
   315	        h.end("ok" if ok else "failed", error=err, exit_code=rc)
   316	    return ModelResult(ok, out, backend, model, be.host, rc, dur, h.run_id, err, row.get("id"), env_report)
   317	
   318	
   319	def record_external_call(*, host: str, model: str, pipeline: str, step: str, prompt: str = "",
   320	                         ok: bool = True, error: str | None = None, rehearsal: bool = False,
   321	                         store: Store | None = None, handle: runlog.RunHandle | None = None,
   322	                         spend_usd: float | None = None, approved_ref: str | None = None,
   323	                         env_report: dict | None = None) -> dict:
   324	    """Log a call made outside this adapter (the Jev MCP tool, a browser-driven engine). The host must
   325	    be allow-listed and the model must not be banned, exactly as for a call made here. A call to a
   326	    metered host needs `spend_usd`, which is checked and recorded like any other spend."""
   327	    assert_host_ok(host)
   328	    assert_model_ok(model)
   329	    store = store or default_store()
   330	    run_id = handle.run_id if handle else runlog.new_run_id(pipeline)
   331	    if normalise_host(host) in METERED_HOSTS:
   332	        _reserve_spend(host, spend_usd, run_id=run_id, pipeline=pipeline, step=step, model=model,
     1	{
     2	  "note": "Which public pages of zerosumsolutions.com can support an answer to each baseline prompt. strength 0 = no page supports it, 3 = the site states the answer in its own words. Set by hand from the pages fetched 2026-11-19; a person can change it.",
     3	  "forced_first": 17,
     4	  "prompts": {
     5	    "6":  {"strength": 2, "pages": ["/for/jewelers"], "note": "jeweler segment page"},
     6	    "8":  {"strength": 3, "pages": ["/", "/process", "/services"], "note": "the home page headline is this question's thesis"},
     7	    "10": {"strength": 2, "pages": ["/for/fitness"], "note": "fitness segment page"},
     8	    "12": {"strength": 2, "pages": ["/for/agencies", "/process"], "note": "agency segment page: intake, discovery booking, proposal reminders"},
     9	    "16": {"strength": 2, "pages": ["/for/jewelers"], "note": "jeweler segment page"},
    10	    "17": {"strength": 3, "pages": ["/for/agencies", "/for/studios", "/process", "/"], "note": "no design-studio page exists; the method pages and the nearest segments support a method answer only"},
    11	    "18": {"strength": 1, "pages": ["/process", "/services"], "note": "the site names its own Business OS but gives no general definition"},
    12	    "20": {"strength": 1, "pages": ["/services"], "note": "the site mentions basic SEO in the audit scope only"}
    13	  },
    14	  "excluded_patterns": {
    15	    "price": "\\b(cost|costs|price|prices|how much|charge|charges|fee|fees|pricing)\\b",
    16	    "ranking": "\\b(best|top|leading)\\b"
    17	  }
    18	}

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 03-pipelines/_lib/models.py | sed -n '92,135p'; nl -ba 03-pipelines/_lib/models.py | sed -n '219,256p'; nl -ba 03-pipelines/_lib/schema.py | sed -n '172,197p'; nl -ba 07-outputs/acceptance-01/email/src/warm-tester.json; nl -ba 07-outputs/acceptance-01/email/warm-tester.eml | sed -n '20,60p'; rg -n 'pass|HUMAN|85|19 OK|P09' 01-plan/WORKLIST.json | head -35" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
    92	    host: str
    93	    default_model: str
    94	    build: Callable[[str, list[str]], list[str]]    # (model, extra_args) -> argv (prompt goes on stdin)
    95	    keep_env: tuple[str, ...] = ()
    96	    note: str = ""
    97	    metered: bool = False                            # needs a spend reservation before it runs
    98	    flags: dict = field(default_factory=dict)        # allowed extra flags
    99	    codex_config: bool = False                       # the Codex config file selects the endpoint
   100	
   101	
   102	def check_extra_args(be: Backend, extra: list[str]) -> list[str]:
   103	    """Validate `extra_args` against the backend's allow-list. Returns the arguments unchanged."""
   104	    out: list[str] = []
   105	    i = 0
   106	    while i < len(extra):
   107	        a = extra[i]
   108	        if not isinstance(a, str):
   109	            raise ModelPolicyError("extra_args must be strings")
   110	        if any(d in a for d in HOST_DENY) or banned(a):
   111	            raise ModelPolicyError(f"argument {a!r} names a denied host or banned model")
   112	        if not a.startswith("-"):
   113	            raise ModelPolicyError(f"argument {a!r} is not a flag the {be.name} backend allows")
   114	        name = a.split("=", 1)[0]
   115	        spec = be.flags.get(name)
   116	        if spec is None or "=" in a:
   117	            hint = " (a transport or provider override)" if name in DENIED_FLAG_HINTS else ""
   118	            raise ModelPolicyError(f"flag {a!r} is not on the {be.name} allow-list{hint}; allowed: {sorted(be.flags)}")
   119	        n, allowed = spec
   120	        vals = extra[i + 1:i + 1 + n]
   121	        if len(vals) != n:
   122	            raise ModelPolicyError(f"flag {name} needs {n} value(s)")
   123	        for v in vals:
   124	            if not isinstance(v, str):
   125	                raise ModelPolicyError(f"value {v!r} for {name} is not allowed")
   126	            if allowed is not None and v not in allowed:
   127	                raise ModelPolicyError(f"value {v!r} for {name} is not one of {sorted(allowed)}")
   128	            if any(d in v for d in HOST_DENY) or banned(v):
   129	                raise ModelPolicyError(f"argument {v!r} names a denied host or banned model")
   130	        out.extend([a, *vals])
   131	        i += 1 + n
   132	    return out
   133	
   134	
   135	def codex_endpoint_problem(child_env: dict) -> tuple[str | None, list[str]]:
   219	    error: str | None = None
   220	    row_id: str | None = None
   221	    env_report: dict = field(default_factory=dict)
   222	
   223	
   224	Runner = Callable[[list[str], str, dict, float], tuple[int, str, str]]
   225	
   226	
   227	def _subprocess_runner(argv: list[str], stdin_text: str, child_env: dict, timeout: float) -> tuple[int, str, str]:
   228	    p = subprocess.run(argv, input=stdin_text, capture_output=True, text=True, env=child_env, timeout=timeout,
   229	                       check=False)
   230	    return p.returncode, p.stdout, p.stderr
   231	
   232	
   233	def _secret_values(child_env: dict) -> list[str]:
   234	    """Values of credential-looking variables in a child environment: scrubbed from logged errors."""
   235	    vals = []
   236	    for k, v in child_env.items():
   237	        if envsafe.is_secret_name(k) and isinstance(v, str) and len(v) >= 6:
   238	            vals.append(v)
   239	    return vals
   240	
   241	
   242	def _reserve_spend(label: str, spend_usd: float | None, *, run_id: str, pipeline: str, step: str,
   243	                   model: str, approved_ref: str | None, rehearsal: bool, store: Store) -> None:
   244	    """A metered call runs only after the spend row exists (budget.check passes inside budget.record)."""
   245	    from . import budget
   246	    if spend_usd is None or spend_usd <= 0:
   247	        raise ModelPolicyError(f"{label} is a metered lane: pass `spend_usd` (an estimate above 0) so the "
   248	                               "spend is checked against 02-stack/budget.json and recorded first")
   249	    try:
   250	        budget.record("deepseek", "usd", float(spend_usd), purpose=f"{pipeline}:{step}", model=model,
   251	                      run_id=run_id, approved_ref=approved_ref, rehearsal=rehearsal, store=store,
   252	                      idempotency_key=f"{run_id}:{step}:spend")
   253	    except budget.SpendRefused as exc:
   254	        raise ModelPolicyError(f"spend refused: {exc}") from None
   255	
   256	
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
   191	    Table("spend", "spn", (
   192	        S("vendor", req=True), S("unit", req=True, enum="usd|credits"), F("amount", req=True),
   193	        S("job_id"), S("model"), S("ticket"), S("purpose"), S("run_id"), S("approved_ref"),
   194	        S("cost_probe"), S("package"),
   195	    ), internal=True, doc="Ledger of metered dollars and Higgsfield credits. `package` is the work package (P01..) a credit spend counts against."),
   196	    Table("runs", "run", (
   197	        S("run_id", req=True), S("pipeline", req=True), S("step", req=True),
     1	{
     2	  "id": "warm-tester-1",
     3	  "kind": "warm",
     4	  "segment": "warm-tester",
     5	  "step": 1,
     6	  "recipient_ref": "ref:fixture-warm-3",
     7	  "to": "kit.marlowe@recipient.invalid",
     8	  "from_name": "Devin Wiggins",
     9	  "from_addr": "devin@zerosumsolutions.com",
    10	  "subject": "A tester place, if you want one",
    11	  "date": "2026-11-19T09:00:00+00:00",
    12	  "body": [
    13	    "Hi Kit,",
    14	    "You taught me to throw a bowl at the community ceramics studio, so you are on my short list for this. At our January soft launch we open about twenty free tester places on the portal.",
    15	    "Would you like one of those places for your own work?"
    16	  ],
    17	  "relationship": {
    18	    "ref": "rel:fixture-warm-3",
    19	    "text": "You taught me to throw a bowl at the community ceramics studio"
    20	  },
    21	  "fixture": true
    22	}
    20	Hi Kit,
    21	
    22	You taught me to throw a bowl at the community ceramics studio, so you are on my short list for this. At our January soft launch we open about twenty free tester places on the portal.
    23	
    24	Would you like one of those places for your own work?
    25	
    26	Devin Wiggins
    27	
    28	If you would rather not get notes like this from me, say so and I will stop.
36:    "done_when": "`pytest 08-audit/gate-tests` passes and includes: a changed media byte, caption, crop, account, label, URL, recipient or window voids the approval; a v1 approval fails on v2; bot-authored approval refused; expired, consumed, revoked and wrong-destination approvals refused; concurrent handoffs give at most one receipt; a spend over cap is refused; a planted edit breaks `engine audit verify` and names the row; a scan finds no publish scope, publish call, `engine post` or `approve write`. The carrier test result is written to 08-audit/gate-tests/carrier.json. Paste the test summary.",
75:    "done_when": "`engine script lint` passes for day-01.md to day-08.md (at least four pillars, each tied to a real event with a source link or human note, each with critique.json from Sol and Carbon); `engine calendar check` confirms exactly 66 rows from 2026-11-23 to 2027-01-27 with the Day 1, 2027-01-14 and 2027-01-27 rows correct and weekly hours within 40/15/15; a planted script with a 9-word hook and a begging ending fails lint. Paste the lint and calendar-check output.",
77:    "tools_models": "Sonnet 5.5 story miner and first drafts; Opus 5.5 medium for final pass and calendar; DeepSeek V4.1 Flash for 50 hook variants; Jev for gates and pair ranking; Grok subscription for scroll check; Sol and Carbon for critique (text); Fable 5.2 only if the calendar plan fails twice"
95:    "done_when": "Twelve block folders exist under 06-templates/motion/, each with block.html, params.schema.json, reference.json (names a real reference) and five PNGs at 0/25/50/75/100%; `npx hyperframes@0.9.70 check` passes on each; changing one token in brand.json and re-rendering changes every block (rebrand test output attached); safe-zones.json is backed by a phone overlay screenshot recorded in references; a lint finds no linear tween on UI elements. Paste the check output.",
102:    "goal": "Build the 18-step cut pipeline (ingest, normalise, whisper large-v3-turbo with silencedetect clamp, take picking, tighten, quiet-word check, visual placement, sensitive scan, HyperFrames compose, two-pass loudnorm, render, QC), the QC checks, the offline review page with replay and overlay crops, and `cut revise` / `cut replay`. Produce acceptance-01 Day 1 v1 and v2 from real rehearsal footage of 3 minutes or more (marked internal_rehearsal). If no footage has arrived, shoot rehearsal footage of a team member's real event through a person; synthetic TTS does not count.",
132:    "done_when": "07-outputs/acceptance-01/stills/ holds slide-01..06.png at 1080x1350 and cover-01..03.png at 1080x1920 with alt.json; `engine stills check` passes (30 words or fewer per slide, text 40 px or more, slide 1 headline 9 words or fewer, last slide a question, title inside the centre zone); Jev reads each cover title back exactly at 180x320 and as a 160 px thumbnail; one generative b-roll clip exists in assets/generated/ with a manifest entry holding job ID, model, credits and prompt, the `generate cost` output logged before the job, and a Jev frame check finding no person or UI. Paste the check output and the ledger row.",
147:    "done_when": "07-outputs/acceptance-01/product/ holds film-16x9.mp4 (45-75 s), vertical-9x16.mp4 (15-30 s), a 1:1 render, scenes.json, fidelity.md (at least three product states, each behaviour mapped to a capture, build ID and action receipt), claims.md and v2/; `engine product check` passes container and loudness checks, shows the on-screen label \"simplified\", confirms unaffected scenes in v2 are frame-identical to v1, and a planted name or price fails QC while the approved flags are false; Jev finds every fidelity pair consistent. Paste the check output.",
152:    "id": "P09",
166:    "done_when": "`engine aeo track --replay-baseline` reproduces Google AI Mode 5/16 and 9/20 and Perplexity 0/16 and 2/20 exactly, and a missing engine stays missing; `engine aeo lint` and `npx aeo.js@latest check` pass on a local preview of the page; `engine email lint` passes on warm.eml and cold.eml (plain text, one ask, named sender, opt-out, 150 or 120 words or fewer, no promise or price) and fails planted bad drafts; `engine send` is dry-run by default and, against an inert sink, refuses with no approval, refuses a changed address, refuses a suppressed recipient and sends once on one valid approval; the SPF/DKIM/DMARC preflight output is attached. Paste outputs.",
168:    "tools_models": "Sonnet 5.5 drafts and builder; DeepSeek V4.1 Flash for segment variants; Gemini 3.8 Flash for reading AEO results; Sol and Jev for claim checks; local proxies :11455, :11456, :11458 for engine prompts, agent-browser for Google AI Mode; Opus 5.5 for the final pass; dig for DNS checks"
173:    "goal": "Build `engine judge`: blind pack creation (strips model, prompt and QC names, lints for vendor names, randomises A/B, seals the key), per-asset-type calibration with 3 anchors and 3 slop controls, the 1-5 anchored scale and six dimensions, the pass rule, and the modality probe (which judge accepts images or video; Carbon's :11458 proxy is text-only). Write routing.json and ROUTING.md. Calibration anchors are URLs plus our notes and privately captured frames, git-ignored. Run the panel on text assets as they land (scripts, digest, AEO, email) and on stills.",
184:    "done_when": "`engine judge probe` writes which judges accepted text, frames and video; for each asset type in 04-agents/judges/ a calibration run shows every active judge ranks all 3 anchors above all 3 slop controls (an invalid judge is dropped and logged); at least three families are active for each type judged; a blind-pack lint finds no model or prompt names; removing one ballot or changing the candidate hash makes the pass check fail (test output attached); the sealed key opens only after all verdicts lock. Paste the probe and calibration summaries.",
216:    "done_when": "`plutil -lint` passes for all nine plists and `launchctl print gui/$(id -u)/com.zs.zab.engine.<name>` shows each loaded; a dry run of the Monday job writes `runs` rows and an unchanged rerun exits 0 without repeating work; a forced failure posts one line to #agent-alerts with a log path (receipt saved); 08-audit/acceptance-01/openmausbot/receipts/ holds command output for the five checks (a scheduled routine fires, an approval card reaches a phone, a send is refused without a card, no api.anthropic.com traffic and no billing key in the child environment, a token cap stops a runaway test) or a named failure, plus the pinned HEAD, licence and whether auto-update can be turned off. Paste the outputs.",
237:    "depends_on": ["P01", "P02", "P03", "P04", "P05", "P06", "P07", "P08", "P09", "P10", "P11", "P12"],

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 -B -c 'import sys,json,copy
from pathlib import Path
from unittest.mock import patch
sys.path[:0]=[\"03-pipelines\",\"03-pipelines/email/tests\"]
from emailcase import mod,REAL_ROOT,OUT,sources
eml,rules,commit,suppress=map(mod,(\"eml\",\"rules\",\"commit\",\"suppress\"))
ctx=rules.load_context(REAL_ROOT); raw=(OUT/\"warm.eml\").read_bytes(); raw=raw.replace(b\"X-ZS-Step: 1\\n\",b\"\")
r=rules.lint(eml.parse_bytes(raw),ctx); print(\"missing-step-header\",r[\"pass\"],r[\"failed_rules\"])
d=copy.deepcopy(sources()[\"cold\"]); d[\"source\"]={\"url\":\"https://www.evensendesign.com/about\",\"quote\":\"We have served 900 successful businesses\"}; d[\"body\"][1]=\"Your about page (https://www.evensendesign.com/about) says you have served 900 successful businesses.\"
r=rules.lint(eml.parse_bytes(eml.build(d,eml.load_footers(REAL_ROOT))),ctx); print(\"fabricated-source-lint\",r[\"pass\"],r[\"failed_rules\"])
env={\"ZS_EMAIL_COMMIT_KEY\":\"review-fixture-key\"}; original=\"review.alias@gmail.com\"; alias=\"review.alias+campaign@gmail.com\"
row={\"id\":\"s1\",\"recipient_ref\":\"ref:old\",\"status\":\"suppressed\",\"commitment\":commit.address_tag(original,env),\"data\":{\"reason\":\"opt out\"}}
class Store:
 def current(self,table,rehearsal=False): return [] if rehearsal else [row]
with patch.object(commit,\"load_directory\",return_value=({\"ref:new\":alias},\"private-directory\")):
 print(\"plus-address-suppression-hit\",bool(suppress.check(Store(),REAL_ROOT,\"ref:new\",env=env)))
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
missing-step-header True []
fabricated-source-lint True []
plus-address-suppression-hit False

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 -B -c 'import sys
sys.path[:0]=[\"03-pipelines\",\"03-pipelines/email/tests\"]
from emailcase import mod
pf=mod(\"preflight\")
queries=[]
def dns(name,kind):
 queries.append(name)
 return [\"v=spf1 include:_spf.missing.test -all\"] if name==\"sender.test\" else []
print(\"SPF missing include:\",pf.spf(\"sender.test\",dns),\"queries:\",queries)
' ; git status --short" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
SPF missing include: {'check': 'SPF', 'status': 'pass', 'detail': 'hard fail (-all)', 'record': 'v=spf1 include:_spf.missing.test -all', 'direct_lookups': 1} queries: ['sender.test']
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
I’m finishing the findings list. The remaining issues involve send-state races, incomplete tracker imports and DNS preflight false passes. I’m excluding findings that do not have a specific failure case.
codex
- **BLOCK — [gate/runner.py:23](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/gate/runner.py:23):** Plain `engine send` bypasses the email guard. An approved pack can reach the inert outbox despite suppression, a changed directory address or uncleared cold blockers. **Fix:** Enforce email guards at the shared send boundary and test both CLI entry points.

- **BLOCK — [email/sendflow.py:157](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/email/sendflow.py:157):** Suppression and duplicate checks occur before the gate’s writer lock; the sent record is written afterward. A concurrent suppression can be ignored, and two approvals for the same commitment can produce two outbox items. **Fix:** Keep guard checks, execution and sent-state recording under one lock; consult durable receipts when recovering interrupted sends.

- **WARN — [email/cli.py:305](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/email/cli.py:305):** Claim review checks `claims.json` without verifying coverage of the current `.eml`. Adding “We manage 900 successful businesses.” still produced `review: PASS` in an in-memory reproduction. **Fix:** Check every factual sentence against the claim inventory and bind review results to the message hash.

- **WARN — [aeo/claimcheck.py:165](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/aeo/claimcheck.py:165):** Cached Sol verdicts are matched by page and claim ID, without checking the reviewed text or evidence. Changing `C1` and supplying a new Jev answer reuses Sol’s old supported verdict. Email review shares this problem. **Fix:** Cache and validate verdicts against fingerprints covering claim text, evidence and prompt version.

- **WARN — [aeo/claimcheck.py:120](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/aeo/claimcheck.py:120):** Only literal `unsupported` fails; `partial` and unrecognized verdicts pass. The saved email review already contains a partial verdict for `cold-b-2`’s photos claim while reporting zero unsourced claims. **Fix:** Validate verdict values and require `supported`; keep partial claims unresolved.

- **WARN — [prompt 17/page.md:31](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use/page.md:31):** “It includes five hours…” makes the free introductory call appear to include the feasibility assessment. The [source snapshot:79](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/aeo/evidence/snapshots/agencies.txt:79) identifies that assessment as a separate paid service. **Fix:** Explicitly separate the introductory call from the later assessment, then regenerate the page, schema and reviews.

- **WARN — [email/rules.py:221](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/email/rules.py:221):** Promise and price checks inspect only the body. `Subject: Guaranteed results for $99` passes every lint rule. **Fix:** Apply promise, price and prohibited-claim checks to the subject and body.

- **WARN — [email/rules.py:167](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/email/rules.py:167):** Ask counting ignores everything after the signature. Appending “Can you also send me your calendar?” to the existing warm message still passes. **Fix:** Inspect the complete body, excluding only recognized signature and opt-out text.

- **WARN — [email/rules.py:371](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/email/rules.py:371):** E17 accepts missing step headers and inconsistent segments. A warm message tagged `cold-interior-design` passes lint and the guard, skipping cold checks. **Fix:** Require explicit headers and validate kind and step against `segments.json`.

- **WARN — [aeo/tracker.py:183](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/aeo/tracker.py:183):** UI imports neither reconcile requested prompt IDs nor reject duplicate or blank answers. One blank answer becomes an observed `0/1`; duplicate captures inflate denominators, while absent prompts disappear from missing counts. **Fix:** Require one nonblank answer per requested ID, reject duplicates and emit missing rows for omitted prompts.

- **WARN — [email/commit.py:74](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/email/commit.py:74):** Suppression hashes only the exact lowercase address. A supported plus-address alias under another reference escapes an existing suppression. **Fix:** Maintain provider-aware canonical mailbox identities or explicit alias groups for suppression matching.

- **WARN — [email/preflight.py:48](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/email/preflight.py:48):** SPF checks only the root record. A nonexistent `include:` target followed by `-all` passes, while valid redirect-only policies fail. **Fix:** Resolve includes and redirects with bounded recursion and lookup accounting. [SPF specification](https://www.rfc-editor.org/rfc/rfc7208.html#section-6.1).

- **WARN — [email/preflight.py:88](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/email/preflight.py:88):** Multiple DMARC records are silently reduced to the first; conflicting records returned `pass` in reproduction. **Fix:** Reject multiple applicable records instead of selecting one. [DMARC policy discovery](https://www.rfc-editor.org/rfc/rfc7489.html#section-6.6.3).

- **WARN — [email/preflight.py:68](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/email/preflight.py:68):** DKIM validation accepts any sufficiently long base64-looking substring. Even a record containing both an empty `p=` and a second `p=` passes. **Fix:** Parse tags, reject duplicates and revoked keys, and validate decoded public-key material. [DKIM tag rules](https://www.rfc-editor.org/rfc/rfc6376.html#section-3.2).

Validation: 34 focused tests passed; both manifests verified. Files were unchanged. Inert-sink proofs and `aeo.js` were inspected, not rerun under the read-only sandbox.
hook: Stop
hook: Stop Completed
tokens used
230,941
- **BLOCK — [gate/runner.py:23](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/gate/runner.py:23):** Plain `engine send` bypasses the email guard. An approved pack can reach the inert outbox despite suppression, a changed directory address or uncleared cold blockers. **Fix:** Enforce email guards at the shared send boundary and test both CLI entry points.

- **BLOCK — [email/sendflow.py:157](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/email/sendflow.py:157):** Suppression and duplicate checks occur before the gate’s writer lock; the sent record is written afterward. A concurrent suppression can be ignored, and two approvals for the same commitment can produce two outbox items. **Fix:** Keep guard checks, execution and sent-state recording under one lock; consult durable receipts when recovering interrupted sends.

- **WARN — [email/cli.py:305](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/email/cli.py:305):** Claim review checks `claims.json` without verifying coverage of the current `.eml`. Adding “We manage 900 successful businesses.” still produced `review: PASS` in an in-memory reproduction. **Fix:** Check every factual sentence against the claim inventory and bind review results to the message hash.

- **WARN — [aeo/claimcheck.py:165](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/aeo/claimcheck.py:165):** Cached Sol verdicts are matched by page and claim ID, without checking the reviewed text or evidence. Changing `C1` and supplying a new Jev answer reuses Sol’s old supported verdict. Email review shares this problem. **Fix:** Cache and validate verdicts against fingerprints covering claim text, evidence and prompt version.

- **WARN — [aeo/claimcheck.py:120](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/aeo/claimcheck.py:120):** Only literal `unsupported` fails; `partial` and unrecognized verdicts pass. The saved email review already contains a partial verdict for `cold-b-2`’s photos claim while reporting zero unsourced claims. **Fix:** Validate verdict values and require `supported`; keep partial claims unresolved.

- **WARN — [prompt 17/page.md:31](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use/page.md:31):** “It includes five hours…” makes the free introductory call appear to include the feasibility assessment. The [source snapshot:79](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/07-outputs/acceptance-01/aeo/evidence/snapshots/agencies.txt:79) identifies that assessment as a separate paid service. **Fix:** Explicitly separate the introductory call from the later assessment, then regenerate the page, schema and reviews.

- **WARN — [email/rules.py:221](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/email/rules.py:221):** Promise and price checks inspect only the body. `Subject: Guaranteed results for $99` passes every lint rule. **Fix:** Apply promise, price and prohibited-claim checks to the subject and body.

- **WARN — [email/rules.py:167](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/email/rules.py:167):** Ask counting ignores everything after the signature. Appending “Can you also send me your calendar?” to the existing warm message still passes. **Fix:** Inspect the complete body, excluding only recognized signature and opt-out text.

- **WARN — [email/rules.py:371](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/email/rules.py:371):** E17 accepts missing step headers and inconsistent segments. A warm message tagged `cold-interior-design` passes lint and the guard, skipping cold checks. **Fix:** Require explicit headers and validate kind and step against `segments.json`.

- **WARN — [aeo/tracker.py:183](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/aeo/tracker.py:183):** UI imports neither reconcile requested prompt IDs nor reject duplicate or blank answers. One blank answer becomes an observed `0/1`; duplicate captures inflate denominators, while absent prompts disappear from missing counts. **Fix:** Require one nonblank answer per requested ID, reject duplicates and emit missing rows for omitted prompts.

- **WARN — [email/commit.py:74](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/email/commit.py:74):** Suppression hashes only the exact lowercase address. A supported plus-address alias under another reference escapes an existing suppression. **Fix:** Maintain provider-aware canonical mailbox identities or explicit alias groups for suppression matching.

- **WARN — [email/preflight.py:48](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/email/preflight.py:48):** SPF checks only the root record. A nonexistent `include:` target followed by `-all` passes, while valid redirect-only policies fail. **Fix:** Resolve includes and redirects with bounded recursion and lookup accounting. [SPF specification](https://www.rfc-editor.org/rfc/rfc7208.html#section-6.1).

- **WARN — [email/preflight.py:88](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/email/preflight.py:88):** Multiple DMARC records are silently reduced to the first; conflicting records returned `pass` in reproduction. **Fix:** Reject multiple applicable records instead of selecting one. [DMARC policy discovery](https://www.rfc-editor.org/rfc/rfc7489.html#section-6.6.3).

- **WARN — [email/preflight.py:68](/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/email/preflight.py:68):** DKIM validation accepts any sufficiently long base64-looking substring. Even a record containing both an empty `p=` and a second `p=` passes. **Fix:** Parse tags, reject duplicates and revoked keys, and validate decoded public-key material. [DKIM tag rules](https://www.rfc-editor.org/rfc/rfc6376.html#section-3.2).

Validation: 34 focused tests passed; both manifests verified. Files were unchanged. Inert-sink proofs and `aeo.js` were inspected, not rerun under the read-only sandbox.

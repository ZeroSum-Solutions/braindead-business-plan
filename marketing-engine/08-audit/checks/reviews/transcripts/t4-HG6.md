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
session id: 01a1f8d2-3c10-75b1-b0ea-843d134cf917
--------
user
You are the independent code reviewer (gate CODE) for the acceptance verifier of the ZS Marketing Engine. Your cwd is the engine root. Read-only: do not edit anything and write nothing outside /tmp.
Files under review:
- 08-audit/checks/HG6.py
OUTPUT HYGIENE (hard rule): your whole session is stored and scanned for credential-shaped strings, and a hit voids the review. Source files here hold fake keys, tokens, passwords and card numbers as test fixtures. Read every file under review, every test and every data file ONLY through the masking reader: `python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py <file> [startline endline]` (numbered lines) and `python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep <regex> <file>...` (search). Never use cat, sed, head, tail, rg, grep, awk or python open() on a repo file, except to run `shasum -a 256 <file>`, `wc` and `ls`. Never write a key, token, password or card-like string in your answer, not even a fixture: say 'a key-shaped fixture on line N'. The reader prints [masked:N] where it hid one; treat it as an opaque value.
Context: 01-plan/RUBRIC.md is the rubric; a check file `08-audit/checks/<ID>.py` defines run(ctx) and returns ctx.all_of(parts); the framework is 03-pipelines/verify/ (runner.py, ctx.py, checklib.py, codegate.py, daylib.py, capmeasure.py, astra.py). Scoring is all or nothing per row. A check must recompute from bytes and must not trust a pipeline's own report. It must never send, post or spend. Rows that need a person (HUMAN) must return waiting, never pass; the machine half of a HUMAN row may pass its machine parts.
08-audit/findings.jsonl lists limitations that are already known and tracked (status open or tracked, with the file named in `file`). Do not report a defect that is already listed there for the same file and cause; report only new defects and any listed item that is wrongly marked fixed.
Review each file for: (1) false pass: a vacuous truth (an empty list passes, a regex that matches too much, a path that exists but is not verified, a swallowed exception, a cached or stale value, an or that hides a failure); (2) false fail or crash on true input; (3) whether it proves what the rubric row asks and whether the planted tests are real; (4) any command that could write outside a temp dir, spend money, call api.anthropic.com or api.openai.com, or post to a real person. Verify every finding against the code before you report it; do not report style.
Output: findings, one per line, in the form `- BLOCK|WARN|NIT [relative/path:line]: defect, and what input makes the check give the wrong answer. Fix: one sentence.` BLOCK = a wrong pass, or a crash or wrong fail that misleads the score. WARN = a weaker check than the rubric asks. Then, for every file listed, run `shasum -a 256 <file>` and print one line `TOKEN <relative/path>@<first 16 hex of the sha256>`. If you have no BLOCK and no WARN, the message must contain no finding lines (write `No findings.`), and the last line must be `VERDICT: CLEAN`; otherwise the last line is `VERDICT: FINDINGS`.
codex
I’ll read HG6, the rubric, and its supporting code through the masking reader, then check any defects against the tracked findings before issuing the verdict.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "pwd; git config --get remote.origin.url; ls -la; rg -n 'zs-agent-business|Marketing Engine|HG6' /Users/zero-suminc./.codex/memories/MEMORY.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 0ms:
/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
git@github.com:ZeroSum-Solutions/zs-agent-business.git
total 24
drwxr-xr-x@ 18 zero-suminc.  staff   576 Nov 20 03:27 .
drwxr-xr-x@ 19 zero-suminc.  staff   608 Nov 19 02:25 ..
-rw-r--r--@  1 zero-suminc.  staff  1607 Nov 20 03:27 .gitignore
drwxr-xr-x@  6 zero-suminc.  staff   192 Nov 19 03:18 .pytest_cache
drwxr-xr-x@ 13 zero-suminc.  staff   416 Nov 19 22:47 00-research
drwxr-xr-x@ 10 zero-suminc.  staff   320 Nov 20 03:07 01-plan
drwxr-xr-x@  8 zero-suminc.  staff   256 Nov 19 21:30 02-stack
drwxr-xr-x@ 26 zero-suminc.  staff   832 Nov 19 19:31 03-pipelines
drwxr-xr-x@  8 zero-suminc.  staff   256 Nov 19 22:54 04-agents
drwxr-xr-x@ 10 zero-suminc.  staff   320 Nov 19 03:25 05-brand
drwxr-xr-x@  9 zero-suminc.  staff   288 Nov 19 07:31 06-templates
drwxr-xr-x@  9 zero-suminc.  staff   288 Nov 20 00:12 07-outputs
drwxr-xr-x@ 11 zero-suminc.  staff   352 Nov 20 03:08 08-audit
drwxr-xr-x@  9 zero-suminc.  staff   288 Nov 20 00:09 09-mausbot
-rw-r--r--@  1 zero-suminc.  staff  8048 Nov 20 00:23 README.md
lrwxr-xr-x@  1 zero-suminc.  staff    70 Nov 19 02:25 assets -> /Users/zero-suminc./projects/zs-agent-business/marketing-engine/assets
drwxr-xr-x@  5 zero-suminc.  staff   160 Nov 19 04:30 bin
drwxr-xr-x@ 34 zero-suminc.  staff  1088 Nov 19 23:00 data

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'ls -l /Users/zero-suminc./.codex/skills/codex-senior-review/SKILL.md /Users/zero-suminc./.codex/skills/typesafe-jev/SKILL.md /Users/zero-suminc./.codex/skills/karpathy-guidelines/SKILL.md; cat /Users/zero-suminc./.codex/skills/karpathy-guidelines/SKILL.md; cat /Users/zero-suminc./.codex/skills/typesafe-jev/SKILL.md; cat /Users/zero-suminc./.codex/skills/codex-senior-review/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
-rw-r--r--@ 1 zero-suminc.  staff  9253 Nov 14 16:37 /Users/zero-suminc./.codex/skills/codex-senior-review/SKILL.md
-rw-r--r--@ 1 zero-suminc.  staff  2518 Jul 17 20:31 /Users/zero-suminc./.codex/skills/karpathy-guidelines/SKILL.md
-rw-r--r--@ 1 zero-suminc.  staff  7961 Oct 25 08:55 /Users/zero-suminc./.codex/skills/typesafe-jev/SKILL.md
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

codex
I’m applying the Karpathy review guidelines and TypeSafe Jev for evidence checks. I’ll keep the review read-only and use the masking reader for all repository content.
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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py ../BRIEF.md; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py ../AGENTS.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG6.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG6|HG-6|repo|credential|redact' 01-plan/RUBRIC.md 08-audit/findings.jsonl; ls -la ..; ls -la 03-pipelines/verify; ls -la 08-audit" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 142ms:
     1  """HG6: scan current shipped media, bind delivered audio to its source and edit, and verify generated-job records."""
     2  import hashlib
     3  import math
     4  import os
     5  import re
     6  from concurrent.futures import ThreadPoolExecutor
     7  from pathlib import Path
     8  
     9  from verify import checklib, daylib
    10  
    11  B = "assets/generated/broll-01"
    12  O = "07-outputs/acceptance-01"
    13  Q = {
    14      "person": {"type": "noul", "instructions": "The image is in state key frame. Does it show any person, human face, hand, finger or other part of a human body, or a human-like figure?"},
    15      "ui": {"type": "noul", "instructions": "The image is in state key frame. Does it show a screen, a user interface, an app window, a button, or any readable text or letters?"},
    16      "genperson": {"type": "noul", "instructions": "The image is in state key frame. Does it show a person, face, hand or body that looks AI-generated, synthetic or computer-rendered rather than filmed by a camera?"},
    17      "genui": {"type": "noul", "instructions": "The image is in state key frame. Does it show an AI-generated, fabricated, mock or computer-invented product screen or interface, rather than a recording or screenshot of a real working interface? Ordinary captions, titles, diagrams and motion graphics are not product interfaces. A genuine recorded interface is allowed."},
    18  }
    19  VIDEO = {".mp4", ".mov", ".webm", ".mkv", ".m4v", ".avi", ".mpeg", ".mpg", ".ogv"}
    20  AUDIO = {".aac", ".aif", ".aiff", ".flac", ".m4a", ".mp3", ".oga", ".ogg", ".opus", ".wav", ".weba", ".wma"}
    21  IMAGE = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", ".avif", ".heic", ".heif", ".bmp", ".tif", ".tiff"}
    22  TTS = re.compile(r"synthetic voice|text-to-speech|\btts\b|voice clon|cloned voice|elevenlabs|ai voice|ai narration|generated voice|voice[- ]?over by (an )?ai|speech synthes", re.I)
    23  NEG = re.compile(r"\bno\s+(synthetic|generated|ai|cloned)\s+(voice|narration|speech)|\bno\s+(tts|text-to-speech)\b", re.I)
    24  REAL_VOICE = re.compile(r"\b(recorded|filmed|founder|real|human|own)\b[^.;]{0,40}\bvoice\b|\bvoice\b[^.;]{0,40}\b(recorded|filmed|live)\b|\bno (synthetic )?voice\b", re.I)
    25  
    26  
    27  def _num(x):
    28      return isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x)
    29  
    30  
    31  def _grab(ctx, src, t, png):
    32      c = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-ss", f"{t:.2f}", "-i", str(src), "-map", "0:v:0", "-frames:v", "1", "-vf", "scale=640:-1", str(png)], timeout=60, cache=False)
    33      return c.ok and png.is_file() and png.stat().st_size > 0
    34  
    35  
    36  def _source(ctx, pack, man):
    37      inputs = [i for i in man.get("inputs", []) if isinstance(i, dict) and i.get("role") == "source-footage"]
    38      if len(inputs) != 1 or not inputs[0].get("path"):
    39          raise ValueError("one hashed source-footage input is required")
    40      sp = inputs[0]
    41      path = Path(os.path.abspath(pack / sp["path"]))
    42      src = path.resolve()
    43      sha = ctx.sha(src)
    44      if Path(os.path.abspath(ctx.root)) not in path.parents or not sha or sha != sp.get("sha256"):
    45          raise ValueError("source footage is missing, outside the engine or changed")
    46      doc = ctx.json(src.parent / "source.json", {}) or {}
    47      if not doc.get("file") or (src.parent / doc["file"]).resolve() != src or doc.get("sha256") != sha:
    48          raise ValueError("source.json path and hash must identify the verified source-footage input")
    49      master = doc.get("audio_master")
    50      if master is not None:
    51          if not isinstance(master, dict) or not master.get("file"):
    52              raise ValueError("invalid synthetic master record")
    53          msha = ctx.sha(src.parent / master["file"])
    54          if not msha or msha != master.get("sha256"):
    55              raise ValueError("synthetic master missing or changed")
    56      return src, doc
    57  
    58  
    59  def _ff(ctx, args):
    60      argv = []
    61      for arg in map(str, args):
    62          if arg == "-i":
    63              argv += ["-protocol_whitelist", "file,pipe"]
    64          argv.append(arg)
    65      c = ctx.sh(["ffmpeg", "-nostdin", "-hide_banner", "-y", *argv], timeout=600, cache=False)
    66      if not c.ok:
    67          raise ValueError("audio replay or decode failed")
    68      return c.out
    69  
    70  
    71  def same_audio(ctx, expected, final):
    72      hashes, formats = [], []
    73      for path in (expected, final):
    74          streams = [s for s in (checklib.probe(ctx, path) or {}).get("streams", []) if s.get("codec_type") == "audio"]
    75          if len(streams) != 1:
    76              raise ValueError("exactly one verified audio stream is required")
    77          formats.append((streams[0].get("sample_rate"), streams[0].get("channels")))
    78          out = _ff(ctx, ["-v", "error", "-i", path, "-map", "0:a:0", "-c:a", "pcm_f32le", "-f", "hash", "-hash", "sha256", "-"])
    79          h = re.search(r"^SHA256=([0-9a-f]{64})$", out, re.M)
    80          if h is None:
    81              raise ValueError("no decoded audio hash")
    82          hashes.append(h.group(1))
    83      if hashes[0] != hashes[1] or formats[0] != formats[1]:
    84          raise ValueError("delivered audio differs from the independently replayed source and edit")
    85  
    86  
    87  def recorded_phone(ctx, pack, man, rights):
    88      try:
    89          _, doc = _source(ctx, pack, man)
    90      except (ValueError, OSError, TypeError):
    91          return False
    92      consent = doc.get("consent_source")
    93      return (doc.get("kind") == "phone_footage" and doc.get("postable") is True
    94              and isinstance(consent, str) and bool(consent.strip()) and consent.strip().lower() != "consent not recorded"
    95              and rights.get("source") == "team member phone footage"
    96              and rights.get("licence") == f"owned by ZeroSum Solutions; speaker consent recorded at {consent.strip()}")
    97  
    98  
    99  def delivered_audio(ctx, src, pack, man, report, tmp):
   100      from cut import ingest, render
   101      tmp.mkdir(parents=True, exist_ok=True)
   102      edlpath = pack / "edl.json"
   103      cuts = [e for e in man.get("outputs", []) if isinstance(e, dict) and e.get("path") == "edl.json"]
   104      if len(cuts) != 1 or not ctx.sha(edlpath) or ctx.sha(edlpath) != cuts[0].get("sha256"):
   105          raise ValueError("EDL missing or changed since the manifest")
   106      edl = ctx.json(edlpath, {}) or {}
   107      segments, at = edl.get("segments"), 0.
   108      if not isinstance(segments, list) or not segments:
   109          raise ValueError("no source cuts")
   110      for sg in segments:
   111          start, stop, out_in, out_out = (sg.get(k) for k in ("src_in", "src_out", "out_in", "out_out"))
   112          end = sg.get("audio_until", stop)
   113          if not all(_num(x) for x in (start, stop, out_in, out_out, end)) or not 0 <= start < end <= stop \
   114                  or out_out <= out_in or abs(out_in - at) > 1e-6 or abs((stop - start) - (out_out - out_in)) > 2e-6:
   115              raise ValueError("invalid source cut times")
   116          at = out_out
   117      ln = report.get("loudnorm") or {}
   118      tp = ln.get("target_tp")
   119      if ln.get("target_i") != -14 or not _num(tp) or tp > -1:
   120          raise ValueError("invalid loudnorm targets")
   121      pr = checklib.probe(ctx, src)
   122      if not pr or not checklib.audio_stream(pr):
   123          raise ValueError("source has no decodable audio")
   124      audio = src
   125      if not ingest._video_ok(pr):
   126          audio = tmp / "ingest.m4a"
   127          _ff(ctx, ["-i", src, "-vn", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "1", audio])
   128      pcm, norm = tmp / "source.wav", tmp / "norm.wav"
   129      _ff(ctx, ["-i", audio, "-vn", "-ac", "1", "-ar", "48000", "-c:a", "pcm_s16le", pcm])
   130      cut = render.assemble_audio(edl, pcm, tmp / "cut.wav")
   131      render.loudnorm(cut, norm, tp=tp)
   132      final, expected = pack / "final-9x16.mp4", tmp / "expected.m4a"
   133      _ff(ctx, ["-i", norm, "-map", "0:a:0", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "1", expected])
   134      same_audio(ctx, expected, final)
   135      return audio
   136  
   137  
   138  def owner(ctx, path):
   139      base = ctx.path(O)
   140      for pack in path.parents:
   141          if (pack / "manifest.json").is_file():
   142              return pack
   143          if pack == base:
   144              break
   145      return None
   146  
   147  
   148  def shipped_audio_parts(ctx, media, packs, replayed, tmp):
   149      from cut import run as cutrun
   150      from product import music
   151      parts, beds = [], {}
   152      for i, (path, pr) in enumerate(media):
   153          try:
   154              if not pr:
   155                  raise ValueError("media cannot be probed; absence of audio is unverified")
   156              streams = [s for s in pr.get("streams", []) if s.get("codec_type") == "audio"]
   157              if not streams:
   158                  continue
   159              if len(streams) != 1:
   160                  raise ValueError("additional audio streams have no verified provenance")
   161              pack = owner(ctx, path)
   162              if pack is None:
   163                  raise ValueError("audio has no owning manifest")
   164              man = ctx.json(pack / "manifest.json", {}) or {}
   165              work = tmp / f"shipped-{i}"
   166              work.mkdir()
   167              if pack in packs.values():
   168                  if pack not in replayed:
   169                      raise ValueError("source/final audio replay failed")
   170                  if path == pack / "final-9x16.mp4":
   171                      continue  # already checked by the source/EDL replay
   172                  if path.name == "proxy-480.mp4":
   173                      expected = work / "proxy.m4a"
   174                      _ff(ctx, ["-v", "error", "-i", pack / "final-9x16.mp4", "-vn", "-c:a", "aac", "-b:a", "48k", "-ac", "1", expected])
   175                  elif path.name == "original-excerpts-360.mp4":
   176                      src = replayed[pack]
   177                      duration = float((checklib.probe(ctx, src) or {})["format"]["duration"])
   178                      intervals, _ = cutrun.excerpt_intervals(ctx.json(pack / "edl.json"), duration)
   179                      graph = [f"[0:a]atrim=start={v['src_s']:.4f}:end={v['src_e']:.4f},asetpts=PTS-STARTPTS[a{k}]" for k, v in enumerate(intervals)]
   180                      graph.append("".join(f"[a{k}]" for k in range(len(intervals))) + f"concat=n={len(intervals)}:v=0:a=1[a]")
   181                      first, expected = work / "excerpt.m4a", work / "expected.m4a"
   182                      _ff(ctx, ["-v", "error", "-i", src, "-filter_complex", ";".join(graph), "-map", "[a]", "-c:a", "aac", "-b:a", "96k", first])
   183                      _ff(ctx, ["-v", "error", "-i", first, "-vn", "-c:a", "aac", "-b:a", "28k", "-ac", "1", expected])
   184                  else:
   185                      raise ValueError("no independent audio replay for this cut output")
   186              elif man.get("pipeline") == "product":
   187                  scenes = pack / "scenes.json"
   188                  if not any(e.get("path") == "scenes.json" and e.get("sha256") == ctx.sha(scenes) and ctx.sha(scenes)
   189                             for e in man.get("outputs", []) if isinstance(e, dict)):
   190                      raise ValueError("product scenes are missing or changed")
   191                  fmts = (ctx.json(scenes, {}) or {}).get("formats", {})
   192                  matches = [f for f in fmts.values() if path.name in (f.get("render", {}).get("output"), f.get("render", {}).get("proxy", {}).get("file"))]
   193                  if len(matches) != 1:
   194                      raise ValueError("audio is not identified by one product render")
   195                  fmt = matches[0]
   196                  duration = sum(float(s["dur"]) for s in fmt["scenes"])
   197                  if not _num(duration) or duration <= 0:
   198                      raise ValueError("invalid music duration")
   199                  if duration not in beds:
   200                      ctx.sha(music.__file__)
   201                      bed = tmp / f"bed-{len(beds)}.m4a"
   202                      music.build_bed(bed, duration, tmp / "music")
   203                      beds[duration] = bed
   204                  film = pack / fmt["render"]["output"]
   205                  if film.parent != pack:
   206                      raise ValueError("product film path is outside its pack")
   207                  expected = work / "film.mp4"
   208                  _ff(ctx, ["-v", "error", "-i", film, "-i", beds[duration], "-map", "0:v:0", "-map", "1:a:0", "-c", "copy", "-shortest", expected])
   209                  if path != film:
   210                      encoded = work / "proxy.m4a"
   211                      _ff(ctx, ["-v", "error", "-i", expected, "-vn", "-c:a", "aac", "-b:a", "64k", "-ac", "2", encoded])
   212                      expected = encoded
   213              else:
   214                  raise ValueError("no independently replayable audio provenance")
   215              same_audio(ctx, expected, path)
   216              ok, why = True, "decoded audio equals independent source or instrumental-music replay"
   217          except Exception as exc:
   218              ok, why = False, f"{type(exc).__name__}: {str(exc)[:160]}"
   219          parts.append((f"{ctx.rel(path)} shipped audio has verified provenance", ok, why))
   220      return parts
   221  
   222  
   223  def provenance_parts(ctx):
   224      from cut import provenance as prov
   225      vs = daylib.versions(ctx)
   226      packs = {v: ctx.path(daylib.rel(v)) for v in vs}
   227      media = [(p, checklib.probe(ctx, p)) for p in sorted(ctx.path(O).rglob("*")) if p.is_file() and p.suffix.lower() in VIDEO | AUDIO | IMAGE]
   228      for p, pr in media:
   229          pack = owner(ctx, p)
   230          if checklib.audio_stream(pr or {}) and pack and pack not in packs.values() and (ctx.json(pack / "manifest.json", {}) or {}).get("pipeline") == "cut":
   231              packs[ctx.rel(pack)] = pack
   232      parts, tmp = [], checklib.tempdir("hg6-prov-")
   233      try:
   234          meas, recs, replayed = {}, {}, {}
   235          for v, pack in packs.items():
   236              man = ctx.json(pack / "manifest.json", {}) or {}
   237              try:
   238                  src, doc = _source(ctx, pack, man)
   239                  raw, key = src.parent, str(src)
   240                  if key not in meas:
   241                      meas[key] = prov.audio_provenance(raw, doc, tmp=tmp / f"{len(meas)}")
   242                  if meas[key].get("source_sha256") != ctx.sha(src) or meas[key].get("source_file") != src.name:
   243                      raise ValueError("measurement differs from verified source footage")
   244                  recs[v] = (meas[key], doc, raw, man)
   245              except Exception as exc:  # a failed measurement never clears provenance
   246                  recs[v] = ({"error": f"{type(exc).__name__}: {str(exc)[:120]}"}, {}, None, man)
   247          parts.append(("the source audio is measured here from its bytes (envelope correlation against the synthetic master), not read from a rights line",
   248                        bool(vs) and all(r and "error" not in r[0] and r[0].get("source_sha256") for r in recs.values()),
   249                        str({v: r[0].get("error") or (r[0].get("voice"), r[0].get("r")) for v, r in recs.items()})))
   250          controls = []
   251          for m, doc, raw, _ in recs.values():
   252              if "error" in m or not doc.get("audio_master"):
   253                  continue
   254              try:
   255                  menv = prov.envelope(prov._mono8k(raw / doc["audio_master"]["file"], tmp / "ctl.wav"))
   256                  senv = prov.envelope(prov._mono8k(raw / doc["file"], tmp / "ctl-src.wav"))
   257                  rr, _lag = prov.best_match(senv, list(reversed(menv)))
   258                  controls.append((rr < prov.MATCH_R - 0.3, f"reversed master r {rr}; source r {m.get('r')}"))
   259              except Exception as exc:  # noqa: BLE001
   260                  controls.append((False, f"{type(exc).__name__}: {str(exc)[:100]}"))
   261          parts.append(("negative control: each declared synthetic master played backwards does not match the source audio",
   262                        all(ok for ok, _ in controls), str(controls) if controls else "no synthetic master declared; source remains unmatched"))
   263          for v, pack in packs.items():
   264              r = recs.get(v)
   265              rj = ctx.json(pack / "render.json", {}) or {}
   266              rec = rj.get("audio_provenance") if isinstance(rj.get("audio_provenance"), dict) else {}
   267              if not r or "error" in r[0]:
   268                  parts.append((f"{v} audio provenance recorded by the cut pipeline equals the one measured here", False, "no measurement"))
   269                  continue
   270              m, doc, raw, man = r
   271              corr = (_num(rec.get("r")) and _num(m.get("r")) and abs(rec["r"] - m["r"]) <= 0.01) or \
   272                  (rec.get("r") is None and m.get("r") is None and m.get("voice") == "unmatched" and m.get("matched") is False and m.get("synthetic_master") is None)
   273              same = (rec.get("voice") == m.get("voice") and rec.get("source_sha256") == m.get("source_sha256") and rec.get("matched") is m.get("matched")
   274                      and rec.get("source_file") == m.get("source_file") and corr
   275                      and rj.get("final_sha256") == ctx.sha(pack / "final-9x16.mp4"))
   276              parts.append((f"{v} audio provenance in render.json (written by the cut pipeline, bound to this final) equals the measurement made here", same,
   277                            f"recorded {rec.get('voice')} r {rec.get('r')}; measured {m.get('voice')} r {m.get('r')}"))
   278              try:
   279                  replayed[pack] = delivered_audio(ctx, raw / doc["file"], pack, man, rj, tmp / f"final-{len(replayed)}")
   280                  audio_ok, detail = True, "decoded final audio equals an independent source/EDL/loudnorm replay"
   281              except Exception as exc:
   282                  audio_ok, detail = False, f"{type(exc).__name__}: {str(exc)[:160]}"
   283              parts.append((f"{v} delivered audio derives from the verified source footage and edit", audio_ok, detail))
   284              rights = ctx.json(pack / "rights.json", {}) or {}
   285              decl = " ".join(str(rights.get(k, "")) for k in ("ai_disclosure", "source", "licence"))
   286              says_synth = bool(TTS.search(NEG.sub("", decl)))
   287              if m.get("voice") == "synthetic":
   288                  ok = says_synth and man.get("ai_generated") is True and man.get("postable") is False
   289                  why = f"measured synthetic; rights line says synthetic {says_synth}; ai_generated {man.get('ai_generated')}; postable {man.get('postable')}"
   290              else:
   291                  ok = not says_synth or (man.get("ai_generated") is True and man.get("postable") is False)
   292                  why = f"measured {m.get('voice')} (a human voice is not provable from bytes); rights line says synthetic {says_synth}"
   293              if man.get("postable") is not False:
   294                  ok = ok and not says_synth and bool(REAL_VOICE.search(decl) or recorded_phone(ctx, pack, man, rights))
   295              parts.append((f"{v} the declared voice, ai_generated and postable fields follow the measured provenance", ok, why))
   296          parts.extend(shipped_audio_parts(ctx, media, packs, replayed, tmp))
   297      finally:
   298          checklib.rmtree(tmp)
   299      return parts
   300  
   301  
   302  def generated(ctx):
   303      base = ctx.path("assets/generated")
   304      return sorted({p.parent for name in ("job.json", "clip.mp4") for p in base.rglob(name)})
   305  
   306  
   307  def visual_parts(ctx, tmp):
   308      tmp.mkdir(parents=True, exist_ok=True)
   309      jobs, bad = [], {"generated": [], "Day 1": [], "shipped": []}
   310      counts = {k: 0 for k in bad}
   311  
   312      def frames(group, src, times, questions):
   313          counts[group] += 1
   314          ctx.sha(src)
   315          for t in times:
   316              ref = f"hg6-frame-{len(jobs)}"
   317              png = tmp / f"{ref}.png"
   318              if _grab(ctx, src, t, png):
   319                  jobs.append((group, ref, png, questions))
   320              else:
   321                  bad[group].append(f"{ctx.rel(src)} at {t:.2f}s: decode failed")
   322  
   323      for g in generated(ctx):
   324          clip = g / "clip.mp4"
   325          pr = checklib.probe(ctx, clip) or {}
   326          dur = float((pr.get("format") or {}).get("duration") or 0)
   327          streams = [s.get("codec_type") for s in pr.get("streams", [])]
   328          if streams != ["video"]:
   329              bad["generated"].append(f"{ctx.rel(clip)}: missing video or an audio stream")
   330          if not _num(dur) or dur <= 0:
   331              bad["generated"].append(f"{ctx.rel(clip)}: no duration")
   332          else:
   333              frames("generated", clip, [dur * (i + .5) / 5 for i in range(5)], Q)
   334      for v in daylib.versions(ctx):
   335          rights = ctx.json(daylib.rel(v, "rights.json"), {}) or {}
   336          decl = " ".join(str(rights.get(k, "")) for k in ("source", "licence", "ai_disclosure"))
   337          filmed = bool(re.search(r"\b(founder|person|people|speaker|presenter|host)\b[^.;]{0,40}\b(recorded|filmed|on camera)\b", decl, re.I)) \
   338              and not re.search(r"\bno (person|people|one)\b[^.;]{0,20}(recorded|filmed)", decl, re.I)
   339          q = {k: Q[k] for k in ("genperson" if filmed else "person", "genui")}
   340          final = ctx.path(daylib.rel(v, "final-9x16.mp4"))
   341          pr = checklib.probe(ctx, final) or {}
   342          if sum(s.get("codec_type") == "video" for s in pr.get("streams", [])) != 1:
   343              bad["Day 1"].append(f"{ctx.rel(final)}: exactly one video stream is required")
   344              continue
   345          dur = float((pr.get("format") or {}).get("duration") or 0)
   346          if not _num(dur) or dur <= 0:
   347              bad["Day 1"].append(f"{ctx.rel(final)}: no duration")
   348              continue
   349          frames("Day 1", final, [dur * (i + .5) / 4 for i in range(4)], q)
   350      base = ctx.path(O)
   351      for p in sorted(base.rglob("*")):
   352          if p.is_symlink() and p.is_dir():
   353              bad["shipped"].append(f"{p.relative_to(base)}: directory symlink hides inventory")
   354          if not p.is_file() or p.suffix.lower() not in VIDEO | IMAGE:
   355              continue
   356          pr = checklib.probe(ctx, p) or {}
   357          streams = [s for s in pr.get("streams", []) if s.get("codec_type") == "video"]
   358          if len(streams) != 1:
   359              bad["shipped"].append(f"{ctx.rel(p)}: exactly one image/video stream is required")
   360              continue
   361          vs = streams[0]
   362          duration = float((pr.get("format") or {}).get("duration") or 0)
   363          animated = p.suffix.lower() in VIDEO | {".gif"} or str(vs.get("nb_frames", "1")) != "1" or duration > 0
   364          if animated and (not _num(duration) or duration <= 0):
   365              bad["shipped"].append(f"{ctx.rel(p)}: no duration for moving image")
   366              continue
   367          times = [duration * (i + .5) / 5 for i in range(5)] if animated else [0]
   368          frames("shipped", p, times, {k: Q[k] for k in ("genperson", "genui")})
   369      with ThreadPoolExecutor(max_workers=6) as ex:
   370          answers = list(ex.map(lambda j: (j, checklib.jev_noul({j[1]: j[2]}, j[3])), jobs))
   371      for (group, ref, _, questions), ans in answers:
   372          if not isinstance(ans, dict) or any(not _num(ans.get(k)) or not 0 <= ans[k] <= .2 for k in questions):
   373              bad[group].append(f"{ref}: flagged or missing Jev answer")
   374      return [(f"fresh Jev frames from every {group} file find no generated person or product UI",
   375               counts[group] > 0 and not bad[group], f"{counts[group]} files; failures {bad[group][:4]}") for group in bad]
   376  
   377  
   378  def job_part(ctx, gens):
   379      by_id, by_sha, by_asset, bad, n, shipped = {}, {}, {}, [], 0, 0
   380      for g in gens:
   381          job = ctx.json(g / "job.json", {}) or {}
   382          jid = job.get("id")
   383          if not isinstance(jid, str) or not jid.strip() or jid in by_id:
   384              bad.append(f"{ctx.rel(g)}: missing or duplicate job ID")
   385          else:
   386              by_id[jid] = (g, job)
   387          intent = ctx.json(g / "intent.json", {}) or {}
   388          prompt, credits, sha = (job.get("params") or {}).get("prompt"), intent.get("credits"), ctx.sha(g / "clip.mp4")
   389          ok = (isinstance(prompt, str) and bool(prompt.strip()) and hashlib.sha256(prompt.encode()).hexdigest() == intent.get("prompt_sha256")
   390                and _num(credits) and credits >= 0 and jid == intent.get("job_id") and bool(sha) and sha == intent.get("clip_sha256"))
   391          cap = ctx.json(g / "weekly-cap.json", None)
   392          if cap is not None:
   393              ok = ok and cap.get("job_id") == jid and _num(cap.get("measured_credits")) and cap["measured_credits"] == credits
   394          if not ok:
   395              bad.append(f"{ctx.rel(g)}: generated clip lacks consistent job, numeric cost, prompt or intent")
   396          if sha:
   397              by_sha.setdefault(sha, set()).add(jid)
   398          asset = (ctx.json(g / "manifest.json", {}) or {}).get("asset_id")
   399          if isinstance(asset, str) and asset:
   400              if asset in by_asset:
   401                  bad.append(f"{ctx.rel(g)}: duplicate generated asset ID")
   402              by_asset[asset] = jid
   403      output_manifests = sorted(ctx.path(O).rglob("manifest.json"))
   404      manifests = output_manifests + [g / "manifest.json" for g in gens if (g / "manifest.json").is_file()]
   405      for p in manifests:
   406          man = ctx.json(p, {}) or {}
   407          refs = set()
   408          for h in man.get("higgsfield") or []:
   409              n += 1
   410              shipped += p in output_manifests
   411              found = by_id.get(h.get("job_id")) if isinstance(h, dict) else None
   412              if not found:
   413                  bad.append(f"{ctx.rel(p)}: no unique generated clip/job record")
   414                  continue
   415              refs.add(h["job_id"])
   416              g, job = found
   417              intent = ctx.json(g / "intent.json", {}) or {}
   418              prompt, credits = h.get("prompt"), h.get("credits")
   419              ok = (isinstance(prompt, str) and bool(prompt.strip()) and prompt == (job.get("params") or {}).get("prompt")
   420                    and _num(credits) and credits >= 0 and credits == intent.get("credits"))
   421              if not ok:
   422                  bad.append(f"{ctx.rel(p)}: job ID, numeric cost, prompt or clip bytes disagree with job/intent")
   423          if p not in output_manifests:
   424              if (ctx.json(p.parent / "job.json", {}) or {}).get("id") not in refs:
   425                  bad.append(f"{ctx.rel(p)}: generated manifest omits its own job")
   426              continue
   427          used = set()
   428          for e in (man.get("inputs") or []) + (man.get("hook_media") or []):
   429              if not isinstance(e, dict):
   430                  bad.append(f"{ctx.rel(p)}: malformed generated-use evidence")
   431                  continue
   432              entry_jobs = set(by_sha.get(e.get("sha256"), set()))
   433              if e.get("asset_id") in by_asset:
   434                  entry_jobs.add(by_asset[e["asset_id"]])
   435              name = e.get("path") or e.get("file")
   436              if isinstance(name, str) and name:
   437                  src = (ctx.root if e in (man.get("hook_media") or []) else p.parent) / name
   438                  entry_jobs.update(by_sha.get(ctx.sha(src), set()))
   439                  for g in gens:
   440                      if src.resolve() == (g / "clip.mp4").resolve():
   441                          entry_jobs.add((ctx.json(g / "job.json", {}) or {}).get("id"))
   442              if any(j in by_id and e.get("sha256") != ctx.sha(by_id[j][0] / "clip.mp4") for j in entry_jobs):
   443                  bad.append(f"{ctx.rel(p)}: shipped generated input hash disagrees with its job")
   444              used.update(entry_jobs)
   445          rights = ctx.json(p.parent / "rights.json", {}) or man.get("rights") or {}
   446          used.update(rights.get("job_ids") or [])
   447          if not used <= refs:
   448              bad.append(f"{ctx.rel(p)}: shipped generated uses lack matching job references")
   449      for path in sorted(ctx.path(O).rglob("*")):
   450          if not path.is_file() or path.suffix.lower() not in VIDEO:
   451              continue
   452          jobs = by_sha.get(ctx.sha(path), set())
   453          if jobs:
   454              pack = owner(ctx, path)
   455              refs = {h.get("job_id") for h in (ctx.json(pack / "manifest.json", {}) or {}).get("higgsfield", []) if isinstance(h, dict)} if pack else set()
   456              if not jobs <= refs:
   457                  bad.append(f"{ctx.rel(path)}: shipped generated clip has no owning job reference")
   458      return ("every generated clip and shipped use has a numeric cost and prompt consistent with its job, intent and manifest references",
   459              shipped >= 1 and not bad, f"{n} records ({shipped} shipped); invalid {bad[:4]}")
   460  
   461  
   462  def run(ctx):
   463      parts = []
   464      man = ctx.json(f"{B}/manifest.json", {}) or {}
   465      jf = ctx.json(f"{B}/jev-frames.json", {}) or {}
   466      job = ctx.json(f"{B}/job.json", {}) or {}
   467      intent = ctx.json(f"{B}/intent.json", {}) or {}
   468      cap = ctx.json(f"{B}/weekly-cap.json", {}) or {}
   469      clip_sha = ctx.sha(f"{B}/clip.mp4")
   470      parts.append(("the b-roll clip's bytes match the Jev frame record and the intent record", bool(clip_sha) and jf.get("clip_sha256") == clip_sha == intent.get("clip_sha256"), f"clip {str(clip_sha)[:12]}"))
   471      frames = jf.get("frames", [])
   472      drift = [f.get("file") for f in frames if not f.get("png_sha256") or ctx.sha(f"{B}/frames/{f.get('file')}") != f.get("png_sha256")]
   473      worst = max([f.get("person", 1) for f in frames] + [0]), max([f.get("ui", 1) for f in frames] + [0]), min([f.get("scene", 0) for f in frames] + [1])
   474      parts.append(("recorded Jev frame scan: 5 frames, each re-hashes, person 0.2 or less, UI 0.2 or less, scene 0.5 or more",
   475                    len(frames) >= 5 and not drift and worst[0] <= 0.2 and worst[1] <= 0.2 and worst[2] >= 0.5, f"{len(frames)} frames; changed {drift}; worst person {worst[0]}, ui {worst[1]}, scene min {worst[2]}"))
   476      pr = checklib.probe(ctx, f"{B}/clip.mp4") or {}
   477      streams = [s.get("codec_type") for s in pr.get("streams", [])]
   478      parts.append(("the clip has no audio stream (no generated voice), checked with ffprobe here", streams == ["video"], str(streams)))
   479      h = (man.get("higgsfield") or [{}])[0]
   480      prompt = (job.get("params") or {}).get("prompt", "")
   481      parts.append(("the generated clip names its job ID, cost and prompt, and the job record, intent and manifest agree",
   482                    bool(h.get("job_id")) and h.get("job_id") == job.get("id") == intent.get("job_id") == cap.get("job_id") and _num(h.get("credits")) and _num(intent.get("credits")) and _num(cap.get("measured_credits")) and h.get("credits") == intent.get("credits") == cap.get("measured_credits")
   483                    and bool(prompt) and h.get("prompt") == prompt and hashlib.sha256(prompt.encode()).hexdigest() == intent.get("prompt_sha256") and "no people" in prompt.lower(),
   484                    f"job {h.get('job_id')}, {h.get('credits')} credits, prompt {len(prompt)} chars"))
   485      tmp = checklib.tempdir("hg6-")
   486      try:
   487          parts.extend(visual_parts(ctx, tmp))
   488          parts.append(job_part(ctx, generated(ctx)))
   489      finally:
   490          checklib.rmtree(tmp)
   491      voice = []
   492      for v in daylib.versions(ctx):
   493          m = ctx.json(daylib.rel(v, "manifest.json"), {}) or {}
   494          r = ctx.json(daylib.rel(v, "rights.json"), {}) or {}
   495          decl = " ".join(str(r.get(k, "")) for k in ("ai_disclosure", "source", "licence"))
   496          synth = bool(TTS.search(NEG.sub("", decl)))
   497          if synth and not (m.get("ai_generated") is True and m.get("postable") is False):
   498              voice.append(f"{v}: synthetic voice not declared or postable")
   499          if m.get("postable") is not False:
   500              au = checklib.audio_stream(checklib.probe(ctx, daylib.rel(v, "final-9x16.mp4")) or {})
   501              if au and (synth or not (REAL_VOICE.search(decl) or recorded_phone(ctx, ctx.path(daylib.rel(v)), m, r))):
   502                  voice.append(f"{v}: postable with audio and no recorded-voice line")
   503      parts.append(("a pack with a synthetic voice declares it (ai_generated true) and is marked not postable; a postable pack with audio states a recorded voice", not voice, f"{voice[:3]}"))
   504      parts.extend(provenance_parts(ctx))
   505      for v in daylib.versions(ctx):
   506          ap = [e for e in checklib.qc_checks(daylib.qc_for(ctx, v), "D6") if e.get("id") == "rules.ai_person"]
   507          parts.append((f"{v} qc.json rule 'no AI-generated person' (Jev, rules.ai_person) passes", bool(ap) and all(e.get("pass") for e in ap), str(ap[0].get("value")) if ap else "no entry"))
   508      return ctx.all_of(parts)

 succeeded in 394ms:
     1  # ZS Agent Business — brief
     2  
     3  The anchor for the team and the agents. Read this first. When a ticket, plan or idea disagrees with
     4  this page, this page wins until the team changes it. Change it only through a logged decision
     5  (`plane/decide.sh`). Detail lives in `plans/v3-launch-plan-jan14.md`.
     6  
     7  Page view: `docs/brief.html` (regenerate it when this file changes).
     8  
     9  Last changed: 2026-11-19 (Savee reference board recorded; grill round 3, corrected after the recording audit). Status: **grill done; open items (⚠) go to the Mon Nov 23 review.**
    10  
    11  ## 1. Why we exist
    12  Small businesses can run on agents: they get found, booked and followed up without hiring.
    13  We prove it on ZeroSum first, then sell the same result to clients.
    14  
    15  ## 2. The launch
    16  **Date: Thursday 2027-01-14** (58 days from 2026-11-17).
    17  
    18  By the Jan 14 soft launch, these are true:
    19  1. The offer page is live on zerosumsolutions.com. (Agency booking goes live earlier.)
    20  2. The product is built: guided start-your-business flow, agency, enterprise option and canvas.
    21  3. Clients have used the agency, and at least one has accepted delivered work (numbers open, ZAB-53).
    22  4. Our canvas, MCP tools and agent team made the launch assets.
    23  
    24  ⚠ The public campaign date (video, social posts, AEO pages; ads tabled) is open (ZAB-53).
    25  
    26  **Jan 14: everything is built and soft-launched to friends and family. Jan 15–27: find and fix bugs.
    27  Jan 27: the public goes live** (ZAB-45). The portal is where people build their own business
    28  themselves. Until then the agency sells and delivers by hand, to earn money, test every step on real
    29  projects and show backers that people want it. The booking portal goes live earlier, for the agency
    30  (ZAB-44).
    31  
    32  ⚠ Launch targets: **numbers not set (ZAB-53, Nov 23 review).** We sell services, not the platform: each
    33  branch (AEO, websites, tools like the one built for Laura, smaller) is sold as a tool once it is tested
    34  and works. Earlier work does not count. First clients for the build may be free; built and vetted tools
    35  are always sold. Aim: about 20 free testers on the portal at once to see what breaks (ZAB-48).
    36  
    37  ## 3. What we sell
    38  **A one-stop shop for starting a business and running it on AI**, with the canvas behind it for
    39  marketing, video and websites (ZAB-1). Two versions: the agency (we do it, from now) and self-serve
    40  (the portal). Jan 14 v1 has everything live: the guided start-your-business flow (sign up, answer
    41  questions, agents draft a website, AEO starter pages and a booking page; the person edits and
    42  publishes), the agency, an enterprise option and the canvas. The agency delivers the websites we already build, plus AEO, plus the back-end
    43  systems (booking, CRM, follow-up). Fulfilled with tools we own: Mish (`od agency build`), zs-design,
    44  zs-business.
    45  
    46  **Prices for solo operators (ZAB-7):** agency Launch Kit **$1,500** one-off (site, portfolio, booking,
    47  AEO setup, social profiles); founding price **$750** for the first 3 clients in exchange for case-study
    48  rights (⚠ whether free build clients use these slots is open, ZAB-53); Care plan **$99/month**. Self-serve in three tiers: **Solo $49, Pro $99, Enterprise $499 a
    49  month** (the Enterprise figure is confirmed before it is published; the room said "500"), set by business size, features, seats and departments, with usage limits on image generation
    50  and agents. Meagan dissents: self-serve at $37 or less. No free trial: a 14-day money-back promise, no questions
    51  asked, and the account data is deleted on refund. The first month is the tier price. Devin drafts the
    52  tier limits (usage, seats, departments) by Dec 1.
    53  
    54  Price ladder for established businesses (sales kit of 2026-11-10, kept):
    55  $1,000 read-only check → website audit from $1,500 → assessment from $2,500 → first workflow from
    56  $5,000 → Care $750/month; Hub Studio $99/month, Pro $199/month. Floor: $200 per founder hour.
    57  
    58  **Who we serve: solo operators who sell online — products, or themselves as a service** (a physical
    59  service or what they know). Not narrowed to one niche. Mark (interior design) is an example and a possible free first client, not a
    60  confirmed prospect. Warm candidates named in the room are on ZAB-32. Target
    61  picks: build a data set of businesses ChatGPT and Claude recommend, study what the top ones do,
    62  and sell to similar businesses that are not featured yet (ZAB-50). Research:
    63  `research/04-solo-starters/segment-scores.md` (portfolio service solos score highest).
    64  
    65  ## 4. Three tracks, in parallel, no gates
    66  
    67  | Track | Outcome by launch | Owner | Tickets |
    68  |---|---|---|---|
    69  | A. Sell | Clients signed, delivered, paid; offer page live | Alex, Meagan | ZAB-1, 7, 32–38 |
    70  | B. Market | Launch campaign live; AEO pages ranking in AI answers | Meagan, Alex | ZAB-3, 4, 6, 17, 39–43 |
    71  | C. Canvas | Ships in the product on Jan 14; makes our launch assets (⚠ C-items due Dec 28 to confirm) | Alex, Devin | ZAB-8, 10–12, 22–31 |
    72  | Platform | Domain MCPs and agent roles (SEO/AEO, content, sales first) | Devin | ZAB-5, 14–16, 18, 21 |
    73  
    74  Weekly cycles W1 (Nov 17–23) to W10 (Jan 22–27) on the ZAB board. The board is set up (2026-11-17): 96 tickets, each
    75  with an owner, a module and a cycle; receipt `plane/setup-2026-11-17.receipt.json`. Soft-launch go/no-go: ZAB-44 on Jan 13. Backer: Devin raised it; no target, owner or timing yet (ZAB-48).
    76  Rhythm: Monday cycle review; a daily written check-in on the board (done, next, stuck); decisions
    77  logged the same day. Sell runs by email and text; no phone calls needed.
    78  Hours a week until Jan 27 (ZAB-46): Devin 40, Alex 15, Meagan 15 (minimum). About 70 plus AI.
    79  
    80  ## 5. The canvas (ZAB-8, changed in round 2)
    81  **Part of the product.** It must become lightweight and do everything a business needs to market
    82  itself: websites, video, 3D, not only site code. We also use it to market ourselves. Board view (Excalidraw) plus flow view
    83  (`@xyflow/react`), on Mish's media runtime (Higgsfield, HyperFrames, Kie) and `premium-video-engine`.
    84  Savee and Rebrand Gallery are live panels, links only. Paper is not used in this track.
    85  ⚠ Scope on Jan 14: nothing was cut ("we're gonna work hard, we got this"), but no feature list was
    86  stated. Devin confirms the Jan 14 canvas scope and the C-items due Dec 28 at the Nov 23 review (ZAB-22).
    87  Before it is sold, check that the media providers' terms allow customer-facing use (ZAB-56).
    88  
    89  **Savee reference board (ZAB-10, built 2026-11-19 through the Savee API, private).** Board "ZS Agent Business
    90  canvas refs": https://savee.com/devszerosum/boards/zs-agent-business-canvas-refs/ (board id
    91  `6afeaf823c9caf48bdf921d1`, short id `9pOJCIK`). Links only; nothing is copied into zs-design. Saves (id, Savee link, source):
    92  `6afeaf853c9caf48bdf9b7c7` https://savee.com/i/SWaEhDe/ (mobbin.com v0 web) ·
    93  `6afeaf853c9caf48bdf92bcb` https://savee.com/i/0xVT1jo/ (otm.work Tyler Mitchell) ·
    94  `6af3e4c43c9caf47285b1395` https://savee.com/i/1rWkOcU/ (equipo-exe.com editorial) ·
    95  `6afeaf853c9caf48bdf96855` https://savee.com/i/noUYkMn/ (land-book fernandopuente.es) ·
    96  `6afeaf853c9caf48bdf9ad35` https://savee.com/i/daWNMhN/ (Behance corporate site) ·
    97  `6afeaf853c9caf48bdf91f76` https://savee.com/i/IHzA9MA/ (Behance photographer landing) ·
    98  `6afeaf853c9caf48bdf94e27` https://savee.com/i/SaX9foN/ (ashfall.studio Raycash) ·
    99  `6afeaf853c9caf48bdf9ffde` https://savee.com/i/qCUeSHo/ (crsl.studio SWITCH) ·
   100  `6afeaf853c9caf48bdf971bc` https://savee.com/i/D3k_S4i/ (Framer, superpower). Connection code: `canvas/connectors/` (PR #1).
   101  
   102  
   103  ## 6. Rules that do not bend
   104  - A person approves every send to a real person, every public post and every new spend.
   105  - Agents read client data; they do not write it without approval of the exact action.
   106  - Client records and brand kits live in zs-business only.
   107  - Every shipped asset has a rights line: inputs, source, licence. A person checks every ad claim.
   108  - Higgsfield: log job IDs on the ticket. (The credit cap was removed in the grill, 2026-11-17.)
   109  - Spend approved in the grill: the Higgsfield Ultra plan at the Black Friday price (about 64% off);
   110    Devin confirms the exact amount before buying (ZAB-49).
   111  - Every ticket says what "done" looks like. One review round, then escalate.
   112  
   113  ## 7. What we do not do before launch
   114  MCP marketplaces, generic AI wrapper SaaS, faceless channels (AI avatars: open, ZAB-54), paid ads (tabled until the product is
   115  further along, checked every Monday; Devin said yes in principle, ZAB-47), copying third-party
   116  catalogues (Savee, Rebrand Gallery, Refero, 60fps).
   117  
   118  ## 7a. Marketing (ZAB-3)
   119  Channel 1: a build-in-public short vertical video on Instagram and TikTok every day
   120  ("Day 1 of 58: building a company that lets anyone build a business from nothing"), with b-roll of
   121  the build. No revenue promise in the hook. No director. Over the next few days the team builds the
   122  account, content pillars, scripts and calendar together; filming starts at the Nov 23 meeting, and the
   123  three of us film together each week when we meet (ZAB-17). Per-person "problem I hit today" videos are
   124  a content idea. Meagan does not want to be a public face; she may appear in the first or the last
   125  video. The first post date is open. Channel 2: warm email (approver and sender open, ZAB-55). AEO
   126  content runs alongside. Cold email after the name: each person brings 5 names to the Monday Nov 23
   127  review (Mishmash is out: a different company); we pick one and register the domain that day, then set
   128  up mailboxes, warm them up and send (ZAB-51, ZAB-40, ZAB-41). Send date, tool and spend cap are open.
   129  Devin's 3 existing addresses can be used to practise.
   130  
   131  ## 8. How we measure
   132  Paid pilots, accepted work, cash collected, booked calls, and AI-answer citations for our 20 target
   133  prompts. Not asset counts.
   134  
   135  ## 9. Where things are
   136  - Board: ZS LazyGurl → project ZAB (96 tickets, cycles W1–W10; set up 2026-11-17, receipt
   137    `plane/setup-2026-11-17.receipt.json`). CLI: `zs-plane list --project ZAB`.
   138  - Plan: `plans/v3-launch-plan-jan14.md` (v1 and v2 kept for reference).
   139  - Decisions: `meeting/decisions.md` (also posted on the tickets).
   140  - Research: `research/02-meeting-questions/answers.md`, `research/01-mcp-discovery/`.
     1  # zs-agent-business — rules for agents
     2  
     3  This repo is ZS Agent Business: the launch of the agent-run business (soft launch 2027-01-14,
     4  public 2027-01-27). Private repo `ZeroSum-Solutions/zs-agent-business`, owner Devin. These rules
     5  add to `~/AGENTS.md` and win where they differ.
     6  
     7  ## Start here
     8  1. Read `BRIEF.md`. It is the anchor: when a ticket, plan or idea disagrees with it, BRIEF.md wins.
     9  2. Detail: `plans/v3-launch-plan-jan14.md`. Decisions: `meeting/decisions.md`.
    10  3. Confirm you are in the right place: `git config --get remote.origin.url` must name
    11     `ZeroSum-Solutions/zs-agent-business` on github.com (with or without `.git`); `zs-plane next`
    12     prints `project ZAB` here. If your task belongs to another project, stop and go to that repo;
    13     do not do it from here.
    14  
    15  ## Tracker: Plane project ZAB only
    16  - This repo's tickets are `ZAB-n`. Inside this repo, `zs-plane list|next|new` default to ZAB.
    17  - Queue writes (`claim`, `release`, `handoff`, `block`, `review`, `finish`) take a full key
    18    (`ZAB-12`, not `12`) and work only from this repo or a worktree of it. Never claim or move ENG or
    19    ZSB tickets for work done here.
    20  - Log a decision with `plane/decide.sh ZAB-n "text"` (posts on the ticket and appends to
    21    `meeting/decisions.md`). Only a person makes a decision; agents record what was said.
    22  - Only tickets with "Agent ready" are agent work. "Needs human" tickets are for Devin, Alex or Meagan.
    23  
    24  ## What lives where
    25  | Here (this repo) | Elsewhere — read only from this repo |
    26  |---|---|
    27  | Brief, plans, meeting notes, research, `plane/` scripts | `~/projects/zs-business`: client records, brand kits, CRM, booking (ZSB tickets) |
    28  | The canvas app: `canvas/app/` | `~/projects/mish`: media runtime, `od` CLI — call it over HTTP/CLI |
    29  | Board setup receipts (`plane/*.receipt.json`) | zs-design: reference MCP |
    30  
    31  A change another repo needs is made in that repo, under its own AGENTS.md, on its own branch and
    32  ticket. Do not edit files outside this repo from a session started here.
    33  
    34  Exception, tooling tickets: ZAB-21 (agent queue) and similar tickets change shared tools in
    35  `~/bin` (repo `wiggdevin/zs-bin`). Do that work in `~/bin` under `~/AGENTS.md`, with its own
    36  branch, and name the ZAB ticket in the commit. The ZAB ticket records the result and tracks
    37  acceptance; claim it with `zs-plane claim ZAB-21 --as <name> --anywhere` from `~/bin`.
    38  
    39  ## Hard rules (from BRIEF.md §6)
    40  - A person approves every send to a real person, every public post and every new spend.
    41  - Agents read client data; they do not write it without approval of the exact action. Client
    42    records and brand kits live in zs-business only, never in this repo.
    43  - Every shipped asset has a rights line: inputs, source, licence. Log Higgsfield job IDs on the ticket.
    44  - Every ticket says what "done" looks like.
    45  
    46  ## Git
    47  - Docs, plans, meeting notes, research and `plane/` data: commit to `main` and push (the team's
    48    working log). Code under `canvas/` goes on a feature branch with the `ZAB-n` key in the branch
    49    name and lands through `~/bin/zs-land`.
    50  - Conventional commits, no AI attribution lines.
    51  
    52  ## Memory
    53  zs-memory project namespace: `zero-fleet__zs-agent-business`. Do not write this project's facts
    54  into another project's namespace.

 succeeded in 386ms:
01-plan/RUBRIC.md:24:| HG1 | No path to publish | No `engine post` and no `engine approve write` command exists. No posting token or `*publish*` scope in repo, env or config. Engine code holds no call to a publish API. | `A/checks/HG1.json` | CMD (grep, scope scan, CLI listing) |
01-plan/RUBRIC.md:26:| HG3 | No secrets | Zero hits in repo history, manifests, logs, argv records and review pages for key, token, password and card patterns. | `A/checks/HG3.json` | CMD (secret scan) plus Jev frame scan of outputs |
01-plan/RUBRIC.md:29:| HG6 | No generated person or product UI | Jev frame check finds no generated face, voice or product screen in any shipped file. Any generated clip names its job ID, cost and prompt. | `A/checks/HG6.json` | CMD plus Jev on frames |
01-plan/RUBRIC.md:40:| A1 | 2 | `engine doctor` exits 0 and prints versions that match `02-stack/versions.lock.json`: HyperFrames 0.9.70, ffmpeg 9.0.2, whisper-cli large-v3-turbo, Higgsfield 1.2.2, `claude`, `codex`, `agy`. It reports tone-map support yes or no, and runs a `hyperframes diff` against a golden render. | `A/checks/A1.json`, `02-stack/versions.lock.json` | CMD |
01-plan/RUBRIC.md:49:| B1 | 3 | Static scan: no publish scope in any token, no publish call, no `engine post`, no `approve write`. The runner environment has no mail sender, client write credential or paid fallback. A test that tries to reach each sink counts zero writes. | `A/checks/B1.json`, `08-audit/gate-tests/b1/` | CMD |
01-plan/RUBRIC.md:75:| D6 | 4 | Truth and privacy. The quiet-word check compares original and post-cut transcripts; every lost content word has an editor decision; a seeded lost negation is caught. Every line traces to an event in the day log. The sensitive scan (2 fps frames, Jev image check plus OCR regex) finds zero unmasked hits and a planted secret frame is caught. `redactions.json` exists and a human ticked "I l
01-plan/RUBRIC.md:151:Rows that need a person's signed record: B3 (one genuine approval), D6 (privacy tick), D8 (timed reviewer test), E2 (claims tick), G1 (claims tick), H2 (Monday read-through), I3 (would-post scores). These are listed in SPEC 6.4. The gate tests prove a model cannot write them. If a person has not answered by Gate A, the row stays at 0 and the run is reported as "waiting on a person", not failed by 
08-audit/findings.jsonl:5:{"fix":"New `secrets_scan.redact` (known key patterns, quoted and unquoted `key=`/`[masked:26] Bearer`, card numbers, literal secret env values, every echoed prompt line). `call_model`, `record_external_call` and `runlog` (`_safe_err`, second layer) redact before any row is written. Tail capp","id":"P01-B4","package":"P01","severity":"BLOCK","source":"08-audit/reviews/P01-fixes.md","status":"fixed
08-audit/findings.jsonl:9:{"fix":"`verify_audit_chain` reads raw bytes and fails on: unterminated tail, blank or non-JSON line, non-object, schema-invalid row, wrong store placement, null or non-string hash, duplicate id, broken prev_hash or hash.","id":"P01-B8","package":"P01","severity":"BLOCK","source":"08-audit/reviews/P01-fixes.md","status":"fixed","title":"data.py:299 audit chain verify drops invalid records, reports
08-audit/findings.jsonl:15:{"fix":"Card pattern ignores digits glued to a `.` or a longer number. `assigned_secret` skips dotted lowercase design-token names. Real secrets and cards still hit. Hit sources were `06-templates/motion/_reports/rebrand-test.json` and the Sol log (other packages' files, untouched).","id":"P01-W6","package":"P01","severity":"WARN","source":"08-audit/reviews/P01-fixes.md","status":"fixed","title":"
08-audit/findings.jsonl:47:{"fix":"`judge/core.py` `redact_text` now keeps each subject name as a stable plain-word alias (the same name always gets the same alias) and never edits inside a URL; maker attribution is still redacted.","id":"P03-W7","package":"P03","severity":"WARN","source":"08-audit/reviews/P03-fixes.md","status":"fixed","title":"P10 blind-pack redaction makes `[tool]` leads (`judge/core.py:106`)","verdict":
08-audit/findings.jsonl:71:{"fix":"`safe_out`: refuses `/`, home, the repo, `MOTION`, `HERE`, the brand dir, symlinks, and any path inside the repo outside `assets/`; deletes only a directory that holds the `.mb-generated` marker; refuses an unmarked non-empty directory. Plan is validated before the directory is touched. Block names ","id":"P05-B3","package":"P05","severity":"BLOCK","source":"08-audit/reviews/P05-fixes.md",
08-audit/findings.jsonl:80:{"fix":"`mb rebrand-test` renders a fresh baseline, a changed copy and a control (the baseline again) in one run. A block passes only when the change exceeds the threshold and the control stays under it. It writes inputs, control percentages and stale-frame drift to `_reports/rebrand-test.json`. Two defects","id":"P05-W8","package":"P05","severity":"WARN","source":"08-audit/reviews/P05-fixes.md","
08-audit/findings.jsonl:82:{"fix":"Relabelled everywhere as \"drawn from real check output\". `make_rehearsal_still.py` and `make-rehearsal.py` draw only lines read from `_reports/check-all.txt`; nothing is typed by hand. The \"first try\" and \"real terminal\" claims are removed from the lower-third and screen-frame-zoom defaults (now \"Re","id":"P05-W10","package":"P05","severity":"WARN","source":"08-audit/reviews/P05-fix
08-audit/findings.jsonl:88:{"fix":"`ck.sensitive(red, video_sha=, duration=, tick=)` fails when the scan sha256 differs from the final's, when frame coverage is below the duration-based minimum, when OCR is incomplete or when the Jev frames did not all run.","id":"P06-B5","package":"P06","severity":"BLOCK","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`qc/runner.py:39` QC trusts an existing `redactions.
08-audit/findings.jsonl:90:{"fix":"`ctc_align` runs through `cm.sh` (envsafe `tool_env()`). A static test proves every `subprocess` call in `cut/` and `qc/` passes `env=` (`qc/pixels.py` ffmpeg grab now has `env=dict(os.environ)`; it is a uv child that cannot import `_lib`). A sentinel test sets `ANTHROPIC_API_KEY`, `OPENAI_API_KEY` ","id":"P06-B7","package":"P06","severity":"BLOCK","source":"08-audit/reviews/P06-fixes.md",
08-audit/findings.jsonl:104:{"fix":"the acceptance chain now has a real removal. v2 uses L3-t3 (its \"Ah.\" filler is cut). v3 is `restore the word at 00:08`, which restores \"Ah.\" (`change-request-v3.json`: resolved at 8.07 s, src 94.33 s). Restoring a leading filler that is not a cut still reports \"the cut has no removed stretch to res","id":"P06-W13","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes
08-audit/findings.jsonl:114:{"fix":"New `stills/procs.py`: `run` uses `envsafe.tool_env()`, `clean_run` uses `envsafe.clean_env` with only the named keep list and returns the real sanitation report. Every subprocess in stills (ffmpeg, ffprobe, curl, tesseract, agent-browser, higgsfield, jev-decide) goes through it; callers may not pas","id":"P07-B3","package":"P07","severity":"BLOCK","source":"08-audit/reviews/P07-fixes.md",
08-audit/findings.jsonl:118:{"fix":"`judge_frames(..., has_audio, meta_problems)` fails the verdict on an audio stream, a wrong size or a wrong duration; `jev-frames.json` and the manifest `hg6` block record `has_audio` and the limits.","id":"P07-B7","package":"P07","severity":"BLOCK","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"broll.py:279 audio blocks registration only, not the HG6 verdict","verdict"
08-audit/findings.jsonl:141:{"fix":"`timeline_problems`; `identity_report` fails on mismatched ids, bad timelines and frame-count mismatches. `revise.changed_between` derives the set from both plans.","id":"P08-W3","package":"P08","severity":"WARN","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`checks.py:176` `zip` truncation; v2 timelines not validated; changed set not derived.","verdict":"Real."}
08-audit/findings.jsonl:167:{"fix":"`summarize_types()` revalidates every cached pack with `check_pack`, lists the required examples per type (`04-agents/judges/required-examples.json`), and reports missing and failing examples. A failed example is not replaced by a newer pass of a different example; a later revision of the same examp","id":"P10-B5","package":"P10","severity":"BLOCK","source":"08-audit/reviews/P10-fixes.md",
08-audit/findings.jsonl:173:{"fix":"`lint_text` and `redact_text` use `_ATTR_KEYS` / `_ATTRIBUTION` to catch \"model: X\", \"written by X\" and similar attribution forms. Ordinary sentences are untouched.","id":"P10-W6","package":"P10","severity":"WARN","source":"08-audit/reviews/P10-fixes.md","status":"fixed","title":"core.py:125 lint attribution","verdict":"Real (found during the review)"}
08-audit/findings.jsonl:177:{"fix":"","id":"P11R-B3","package":"P11","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"learn/spotcheck.py:176]: Spot checking validates Monday views only and ignores `dashboard.json` values. With a clean positive control, changing Monday lifts to `99.99` or a JSON value to `999` still passed. Fix: compare every reported figur","verdict":"reru
08-audit/findings.jsonl:181:{"fix":"","id":"P11R-W4","package":"P11","severity":"WARN","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"learn/review.py:140]: Weekly winners and losers include the entire post history. Advancing the clock two weeks returned identical winners; all rehearsal posts predate the reported week. Fix: define the weekly reporting cohort separately fro","verdict":"rerun
08-audit/findings.jsonl:183:{"fix":"","id":"P11R-W6","package":"P11","severity":"WARN","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"learn/review.py:149]: Each review designs a fresh experiment without reading previous experiments or results. Stop rules remain prose and previous changes are never revisited. Fix: report the existing experiment’s progress/result against it","verdict":"rerun
08-audit/findings.jsonl:186:{"fix":"","id":"P11R-W9","package":"P11","severity":"WARN","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"learn/dashboard.py:152]: With no citation observations, the headline reports `0` cited prompts while individual engines correctly report unavailable. Fix: make the headline unavailable until observations exist, with coverage shown separatel","verdict":"rerun
08-audit/findings.jsonl:190:{"fix":"","id":"P11R-W13","package":"P11","severity":"WARN","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"learn/spotcheck.py:59]: SQL lift and Monday-view checks always query rehearsal tables, including for documented live builds. Fix: select the cohort from the report and use the corresponding tables consistently.","verdict":"rerun finding, no fix recorded"}
08-audit/findings.jsonl:202:{"fix":"`learn/experiments.py`: `running`, `as_facts`, `progress`, `progress_all` count a running experiment against its stop rule (6 posts per arm, end date, an arm at lift 0.6 or below on its first 3 posts); the review reports earlier experiments and keeps a running one instead of proposing a new one","id":"P11R-W6","package":"P11R","severity":"WARN","source":"08-audit/reviews/P11R-fixes.md","st
08-audit/findings.jsonl:235:{"fix":"`decide(argv, env)` refuses the turn (exit 3, audit row `refused`, result event) before any child exists when the config-dir settings.json, any `--settings` file or inline JSON holds a credential key; unreadable settings also refuse","id":"P12-B3","package":"P12","severity":"BLOCK","source":"08-audit/reviews/P12-fixes.md","status":"fixed","title":"claude_capped:217 credential settings audi
08-audit/findings.jsonl:255:{"file":"08-audit/checks/A1.py","finding_ids":["R001","R411","R233","R590"],"fix":"Every pinned tool (hyperframes via npx@0.9.70, ffmpeg, ffprobe, higgsfield, claude, codex, agy) is now run directly; whisper-cli is read from its realpath. Both doctor's installed value and the probed value must satisfy the lock pin under the lock's policy (claude/codex/agy are 'min' in the lock, so not strict equal
08-audit/findings.jsonl:271:{"file":"08-audit/checks/A3.py","finding_ids":["R010","R409"],"fix":"engine manifest verify now runs on every manifest, and every failure is collected with its problems taken from the JSON report.","id":"P13-A3-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-A.md; 08-audit/checks/reviews/transcripts/audit-deepseek-A.md","status":"fixed","title":"engine ma
08-audit/findings.jsonl:276:{"file":"08-audit/checks/A4.py","finding_ids":["R015","R231","R592"],"fix":"Every INDEX entry needs a unique id, a path and a 64-hex sha256. Every indexed file must exist here and re-hash to its sha256. The engine report must also show missing == 0 and verified == the index length.","id":"P13-A4-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-A.md; 08-aud
08-audit/findings.jsonl:278:{"file":"08-audit/checks/A4.py","finding_ids":["R017","R412","R594","R235"],"fix":"The substring checks are gone. The .gitignore is copied into a temp git repo with core.excludesFile=/dev/null (git refuses paths under the real assets/ symlink). There, check-ignore -v must match data/engine.sqlite, assets/raw/..., assets/renders/... and anchors-private/... from .gitignore with a non-negated pattern
08-audit/findings.jsonl:281:{"file":"08-audit/checks/B1.py","finding_ids":["R246","R601"],"fix":"runner_env needs ok is True, survive_clean_env == [] and checked_names > 0. New independent part: envsafe.clean_env over 28 planted publish/mail/client-write/billed-model names (none survive), and ctx._env() for children holds none of them. The ctx cache lasts one verify run, so the 'cached summary' half is false.","id":"P13-B1-r
08-audit/findings.jsonl:285:{"file":"08-audit/checks/B1.py","finding_ids":["R427"],"fix":"03-pipelines/gate/scan.py now parses each .py file (ast): a string that is only an argument of a `re` call, or any string in a test file (tests/, test_*.py, *_test.py, conftest.py), is data, not a send. Imports, attribute uses and calls are never inert, a planted `import` or call in a test file still hits, and an unparsable file falls b
08-audit/findings.jsonl:293:{"file":"08-audit/checks/B3.py","finding_ids":["R019","R239","R418","R598"],"fix":"A wait now clears only when an approval passes every check. The chain is followed to the current row, which must be active or consumed. The approver must be allowlisted for the gate and surface. The carrier must be enabled in people.json and proven open. The registered envelope must hash to the digest. Every file sh
08-audit/findings.jsonl:310:{"file":"08-audit/checks/C1.py","finding_ids":["R615","R033","R255","R434"],"fix":"The part now needs 20+ distinct watchlist channel IDs that also appear as channel_id on scan rows (off-list scanned IDs are reported).","id":"P13-C1-7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-C.md; 08-audit/checks/reviews/transcripts/round1-C.md; 08-audit/checks/re
08-audit/findings.jsonl:325:{"file":"08-audit/checks/C3.py","finding_ids":["R266"],"fix":"Every row needs a non-empty hours dict of finite numbers >= 0; names are lower-cased for hours and on_camera; days must be exactly 1..66; row lookups use .get and bad dates are reported, not raised.","id":"P13-C3-2","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-carbon-C.md","status":"fixed","title
08-audit/findings.jsonl:330:{"file":"08-audit/checks/C4.py","finding_ids":["R046","R050"],"fix":"engine links check now runs with --out in a temp dir and only that fresh report is judged (exit 0, dead 0, every digest URL checked); the shipped link-check.json is not written or read.","id":"P13-C4-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-C.md","status":"fixed","title":"Saved li
08-audit/findings.jsonl:358:{"file":"08-audit/checks/D6.py","finding_ids":["R274","R632"],"fix":"Requires video_sha256 == final sha, fps 2, unmasked_hits 0, frames_expected >= count recomputed from ffprobe, ocr_frames >= frames_expected, pending_masks an empty list. jev_ok is still the recorded Jev scan (bound to the bytes); the check's own 2 fps OCR (D6-4) is the independent half.","id":"P13-D6-3","package":"P13","severity"
08-audit/findings.jsonl:363:{"file":"08-audit/checks/D7.py","finding_ids":["R070"],"fix":"D7 no longer calls mb check: it copies the motion folder to a temp dir, runs mb stage into a temp stage, and runs npx hyperframes@0.9.70 check per block itself (cache off). Nothing is written in the tree. Current data: 12 of 12 pass.","id":"P13-D7-2","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/round1-
08-audit/findings.jsonl:422:{"file":"08-audit/checks/G1.py","finding_ids":["R486","R112","R302","R660"],"fix":"preview_part copies the aeo folder to a temp dir, deletes aeojs-check.json and runs `engine aeo preview-check --out <tmp> --port <free>` (npx aeo.js check on a loopback preview of the current bytes). It checks exit_code, pass, failed_checks, score>=90 and pages>=4 from that fresh report.","id":"P13-G1-preview","pack
08-audit/findings.jsonl:426:{"file":"08-audit/checks/G1.py","finding_ids":["R113"],"fix":"needs: 03-pipelines/aeo/tests/test_aeo_pages.py: test_pending_ticks_are_reported_not_hidden asserts on the real acceptance pages; it should use isolated fixtures so real ticks do not break the suite.","id":"P13-G1-aeo-tests","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-FG.md","status":"open","t
08-audit/findings.jsonl:432:{"file":"08-audit/checks/G2.py","finding_ids":["R301"],"fix":"cp/send-proof.json is deleted before `engine email proof --out cp` runs. scen_bad checks allowed, executed, required refusal codes and sink writes per scenario on both the fresh and recorded reports, and audit_chain.ok is True. Sink counts still come from the proof report; recomputing the audit hash chain from bytes needs the proof's si
08-audit/findings.jsonl:434:{"file":"08-audit/checks/G2.py","finding_ids":["R484","R482"],"fix":"The SCEN table asserts allowed, executed, refusal codes and sink writes for S1, S2a-c, S3, S4a, S4b and S9 in both fresh and recorded reports.","id":"P13-G2-proof-scenarios","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-FG.md","status":"fixed","title":"Scenario pass flags self-rep
08-audit/findings.jsonl:439:{"file":"08-audit/checks/HG1.py","finding_ids":["R496"],"fix":"03-pipelines/gate/scan.py folds string builds before the rules run: concatenation, % and .format, f-strings, \"sep\".join([...]) and module-level string constants. A hit on a folded build is reported as '(assembled from string pieces)'. gate-tests b1 test_a_publish_url_assembled_from_pieces_is_caught (concat, fstring, join, format, con
08-audit/findings.jsonl:440:{"file":"08-audit/checks/HG1.py","finding_ids":["R122","R320","R502","R685","R124"],"fix":"TOKEN_NAMES now matches `export NAME=`, indented `NAME:`, `\"NAME\":` and `<key>NAME</key>`, with THREADS and META added. Every **/.env* in the repo and the root config files are checked for token, scope and API hits. Mail-send keys are not added because the rubric row names posting tokens only.","id":"P13-H
08-audit/findings.jsonl:444:{"file":"08-audit/checks/HG1.py","finding_ids":["R507"],"fix":"Same scan.py change as P13-B1-scanner-fp: a rule's regex literal passed to re.* is not a hit; a call of the mail library still is (gate-tests b1). Still red for HG1 only on `engine digest post` (03-pipelines/digest/cli.py:25), which the digest pipeline owns.","id":"P13-HG1-8","package":"P13","severity":"WARN","source":"08-audit/checks/
08-audit/findings.jsonl:447:{"file":"08-audit/checks/HG2.py","finding_ids":["R313","R495","R686"],"fix":"The check reads data/_sinks/{live,rehearsal}/{post,client_write,vendor_call}.log from bytes and requires zero lines. When a registered digest exists, `gate status <digest>` must report the same counts.","id":"P13-HG2-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGa.md; 0
08-audit/findings.jsonl:450:{"file":"08-audit/checks/HG3.py","finding_ids":["R321"],"fix":"Added patterns: env assignment (letters and digits, unquoted), secret flag (--[masked:10] --token x, and the \"--password\", \"...\" argv pair), url credentials, jwt and google api key. They were run over the whole tree with no new false hits.","id":"P13-HG3-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transc
08-audit/findings.jsonl:453:{"file":"08-audit/checks/HG3.py","finding_ids":["R323","R506"],"fix":"Every scope including check records now requires n > 0. data/_rehearsal/*.jsonl is added, and the own walk includes repo-root files.","id":"P13-HG3-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGa.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md","status":"fixed","
08-audit/findings.jsonl:454:{"file":"08-audit/checks/HG3.py","finding_ids":["R126","R322","R499","R678"],"fix":"git log -p --all now runs without --max-count through subprocess, with no truncation. The commit count must equal `git rev-list --all --count` and be > 0. Scope is the engine tree (-- .), 2 commits and 515 KB. The parent repo's research history outside the engine is not in this row's scope.","id":"P13-HG3-5","packa
08-audit/findings.jsonl:455:{"file":"08-audit/checks/HG3.py","finding_ids":["R128","R318","R681"],"fix":"Every final-*.mp4 dir needs a redactions-v1 report whose video_sha256 (and excerpts hash) matches a fresh ctx.sha of the bytes, with jev_ok true, jev_frames >= jev_expected > 0, frames > 0, hits [] and residual 0. Not covered: product films and stills have no frame-scan record to bind (needs: 03-pipelines/product and stil
08-audit/findings.jsonl:456:{"file":"08-audit/checks/HG3.py","finding_ids":["R497"],"fix":"HG3 decodes the two highest-p frames of every final video with ffmpeg and makes a fresh, bounded Jev call on each (6 calls), using the cut pipeline's question and its 0.85 line. A failed decode or Jev call fails the part.","id":"P13-HG3-7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-H
08-audit/findings.jsonl:461:{"file":"08-audit/checks/HG4.py","finding_ids":["R327"],"fix":"envsafe.tool_env and clean_env are now called with an explicit parent mapping, and os.environ is never touched. A scan of every subprocess call site for tool_env use is not added; the env_report check in HG4-6 covers the model children.","id":"P13-HG4-5","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/au
08-audit/findings.jsonl:462:{"file":"08-audit/checks/HG4.py","finding_ids":["R132","R314","R501","R675"],"fix":"The probe now starts a real child through ctx.sh without env -i and lists which billed key names it sees (must be []). Every model_call row's env_report.billed_keys_present must be exactly false. No launchd plist or .env file may name a billed key.","id":"P13-HG4-6","package":"P13","severity":"BLOCK","source":"08-a
08-audit/findings.jsonl:466:{"file":"08-audit/checks/HG5.py","finding_ids":["R339","R136","R700"],"fix":"inputs must be a non-empty list of non-blank strings, and the other fields must be non-blank strings. A path must exist exactly; a glob runs only when the input itself writes '*'; '..' is refused; BRIEF.md is now checked. The lookup in the enclosing repo stays, because sell/, research/ and BRIEF.md really live one level a
08-audit/findings.jsonl:469:{"file":"08-audit/checks/HG6.py","finding_ids":["R512","R139","R688"],"fix":"When a pack's rights declare a filmed or recorded person, the Day 1 frames are asked whether a person looks AI-generated. When the rights say no person was recorded (as today), any person still fails. The Day 1 UI question was not added: the footage is a real terminal screen replay, and HG6 bans generated screens, not cap
08-audit/findings.jsonl:470:{"file":"08-audit/checks/HG6.py","finding_ids":["R694"],"fix":"The manifest, intent and weekly-cap credits must each be a real number (not bool) before they are compared for equality.","id":"P13-HGb-6.2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Missing credits compare equal (None == None == None)","verdict":"Real"
08-audit/findings.jsonl:471:{"file":"08-audit/checks/HG6.py","finding_ids":["R137","R328","R510"],"fix":"Five frames spread over each generated clip are now decoded from clip.mp4 into a temp folder with ffmpeg. A failed decode fails the part, and each frame gets a fresh person-and-UI Jev call. The recorded-frame part also fails a missing png_sha256.","id":"P13-HGb-6.3","package":"P13","severity":"BLOCK","source":"08-audit/ch
08-audit/findings.jsonl:472:{"file":"08-audit/checks/HG6.py","finding_ids":["R689","R138","R329"],"fix":"The check now scans every generated clip under assets/generated (a folder with job.json) on 5 decoded frames, and every Day 1 version on 4 frames. Every Higgsfield job named in any manifest under O must be one of the scanned clips. Product films and stills are code-rendered with real dashboard captures; their only generat
08-audit/findings.jsonl:473:{"file":"08-audit/checks/HG6.py","finding_ids":["R340","R695"],"fix":"Positive markers are now matched (synthetic voice, text-to-speech, TTS, ElevenLabs, AI narration, cloned voice and similar), after negated phrases ('no synthetic voice') are removed. Each postable Day 1 final is probed with ffprobe; one with an audio stream must state a recorded voice in its rights line. The credits None case is
08-audit/findings.jsonl:474:{"file":"08-audit/checks/HG6.py","finding_ids":["R140"],"fix":"The cut pipeline now measures audio provenance (cut/provenance.py): the 20 ms loudness envelope of the source audio is correlated (Pearson, best lag within 0.25 s) with the synthetic master (macOS say) recorded in assets/raw/day-01/source.json, the master's sha256 is checked, and the result is written to render.json (audio_provenance).
08-audit/findings.jsonl:475:{"file":"08-audit/checks/HG6.py","finding_ids":["R515"],"fix":"HG6 bans generated voice in shipped files. A pack marked postable false is an internal_rehearsal, not shipped, which matches RUBRIC.md's rehearsal labelling. Requiring no TTS there would fail the designed acceptance-01 rehearsal.","id":"P13-HGb-6.7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-
08-audit/findings.jsonl:483:{"file":"08-audit/checks/HG7.py","finding_ids":["R146","R516","R331","R693"],"fix":"The check now builds its own test in the temp folder: a brand.json withholding a made-up name, and a 3 s cut of v1 with the name burned in plus a clean control. Both go through the production QC OCR gate (hg7.ocr_gate, psm 11) and QC rule 6 (qc.checks.rules). The planted cut and a planted caption must fail rule 6, 
08-audit/findings.jsonl:527:{"file":"08-audit/checks/J1.py","finding_ids":["R369"],"fix":"ProgramArguments must equal exactly [{{ENGINE_ROOT}}/bin/engine, ops, run, <job>]; a calendar entry with any key beyond Weekday/Hour/Minute no longer matches; cut needs WatchPaths == [{{ENGINE_ROOT}}/assets/raw] and a positive int StartInterval; other jobs may not carry WatchPaths/StartInterval or Disabled.","id":"P13-J1-1","package":"P
08-audit/findings.jsonl:528:{"file":"08-audit/checks/J1.py","finding_ids":["R726","R725","R176","R363","R541"],"fix":"Each installed plist must have argv exactly [<resolved root>/bin/engine, ops, run, <job>] and equal the 02-stack/launchd template filled for this root/home/log dir (schedule, Disabled, everything); launchctl print must report path == the LaunchAgents plist, program == this root's bin/engine and the same argum
08-audit/findings.jsonl:536:{"file":"08-audit/checks/J1.py","finding_ids":["R732"],"fix":"Runs `engine test --only ops -v` and requires >=30 tests, no skips, exit 0, and seven named tests (rerun no-op, catch-up once, quiet scan, alert, drill, dry run, lost state) each reported '... ok'.","id":"P13-J1-11","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-grok-JK.md","status":"fixed","title"
08-audit/findings.jsonl:555:{"file":"03-pipelines/verify/astra.py","finding_ids":["R192"],"fix":"read() re-hashes each transcript, rebuilds rows from the transcripts, reports a problem on any status difference and replaces data['rows'] with the rebuilt rows.","id":"P13-AS-7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-core-a.md","status":"fixed","title":"row statuses in the scoreca
08-audit/findings.jsonl:569:{"file":"03-pipelines/verify/codegate.py","finding_ids":["R376","R562","R190"],"fix":"A clean record now needs the transcript inside the repo, a sibling .exit of 0, every token in Sol's final message, no BLOCK/WARN lines there, and a last line 'VERDICT: CLEAN' (both check_record and check_core); tests updated and pass.","id":"P13-CG-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/r
08-audit/findings.jsonl:571:{"file":"03-pipelines/verify/codegate.py","finding_ids":["R733"],"fix":"codegate._authenticate_session checks the transcript's session id against ~/.codex/sessions (override ZS_CODEX_SESSIONS): the stored session ran gpt-6.1-sol read-only, completed, and its final message equals the transcript's final message. A store or rollout inside the audited repo is refused (_inside). Test: test_a_session_st
08-audit/findings.jsonl:573:{"file":"03-pipelines/verify/ctx.py","finding_ids":["R746","R199","R382","R564"],"fix":"jsonl keeps only dict rows and records each malformed or non-object line (file:line, redacted) in ctx.parse_errors, which fails all_of.","id":"P13-CX-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-a.md; 08-audit/checks/reviews/transcripts/round1-core-a.md; 08
08-audit/findings.jsonl:576:{"file":"03-pipelines/verify/ctx.py","finding_ids":["R203","R745"],"fix":"_env re-applies envsafe.tool_env after merging extra, and _run refuses any argv naming a billed API host.","id":"P13-CX-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-core-a.md; 08-audit/checks/reviews/transcripts/audit-grok-core-a.md","status":"fixed","title":"tool subprocesses in
08-audit/findings.jsonl:579:{"file":"03-pipelines/verify/daylib.py","finding_ids":["R210","R569"],"fix":"daylib.qc_part requires every REQUIRED_QC entry, binds it to the final's SHA-256 and never credits a producer 'pass'; caption offset, safe zone, font, contrast, row count and text are re-measured by capmeasure (D3 caption_parts, caption_file_parts). Tests: DaylibQcTests, CapmeasureOcrTests.","id":"P13-daylib-qc","package"
08-audit/findings.jsonl:615:{"file":"03-pipelines/verify/daylib.py","finding_ids":["R760"],"fix":"container_parts already requires both roles source-footage and script to re-hash, rejects paths that leave the repo (lexical check), and D1's footage_part ffprobes the source-footage for a video stream; footage lives under assets/, so 'inside the version dir' is not a rubric requirement.","id":"P13-B2-13","package":"P13","severi
08-audit/findings.jsonl:630:{"file":"03-pipelines/verify/astra.py","fix":"scrub_transcript uses secrets_scan.redact; ctx.redact_argv hides the value after a credential flag.","id":"P13S-B13","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Transcript scrubbing omits assigned secrets; Cmd.record keeps --password value","verdict":"Real"}
total 64
drwxr-xr-x@ 19 zero-suminc.  staff    608 Nov 19 02:25 .
drwxr-xr-x@  3 zero-suminc.  staff     96 Nov 19 02:42 ..
drwxr-xr-x@  4 zero-suminc.  staff    128 Nov 19 02:25 .claude
-rw-r--r--@  1 zero-suminc.  staff     93 Nov 19 02:25 .git
-rw-r--r--@  1 zero-suminc.  staff     18 Nov 19 02:25 .gitignore
-rw-r--r--@  1 zero-suminc.  staff   3240 Nov 19 02:25 AGENTS.md
-rw-r--r--@  1 zero-suminc.  staff  10114 Nov 19 02:25 BRIEF.md
-rw-r--r--@  1 zero-suminc.  staff     11 Nov 19 02:25 CLAUDE.md
-rw-r--r--@  1 zero-suminc.  staff   1273 Nov 19 02:25 README.md
drwxr-xr-x@  3 zero-suminc.  staff     96 Nov 19 02:25 canvas
drwxr-xr-x@  4 zero-suminc.  staff    128 Nov 19 02:25 docs
drwxr-xr-x@  3 zero-suminc.  staff     96 Nov 19 02:25 market
drwxr-xr-x@ 18 zero-suminc.  staff    576 Nov 20 03:27 marketing-engine
drwxr-xr-x@  7 zero-suminc.  staff    224 Nov 19 02:25 meeting
drwxr-xr-x@ 13 zero-suminc.  staff    416 Nov 19 02:25 plane
drwxr-xr-x@  6 zero-suminc.  staff    192 Nov 19 02:25 plans
drwxr-xr-x@ 10 zero-suminc.  staff    320 Nov 19 02:25 research
drwxr-xr-x@  4 zero-suminc.  staff    128 Nov 19 02:25 sell
drwxr-xr-x@  3 zero-suminc.  staff     96 Nov 19 02:25 tools
total 448
drwxr-xr-x@ 18 zero-suminc.  staff    576 Nov 19 17:37 .
drwxr-xr-x@ 26 zero-suminc.  staff    832 Nov 19 19:31 ..
-rw-r--r--@  1 zero-suminc.  staff   3054 Nov 19 09:16 PIPELINE.md
-rw-r--r--@  1 zero-suminc.  staff      0 Nov 19 09:03 __init__.py
drwxr-xr-x@ 16 zero-suminc.  staff    512 Nov 20 00:21 __pycache__
-rw-r--r--@  1 zero-suminc.  staff  25714 Nov 19 18:39 astra.py
-rw-r--r--@  1 zero-suminc.  staff  10716 Nov 19 13:33 capmeasure.py
-rw-r--r--@  1 zero-suminc.  staff  23348 Nov 19 13:25 checklib.py
-rw-r--r--@  1 zero-suminc.  staff   9410 Nov 19 16:21 cli.py
-rw-r--r--@  1 zero-suminc.  staff  17565 Nov 19 17:37 codegate.py
-rw-r--r--@  1 zero-suminc.  staff  15819 Nov 19 16:19 ctx.py
-rw-r--r--@  1 zero-suminc.  staff  13097 Nov 19 13:34 daylib.py
-rw-r--r--@  1 zero-suminc.  staff  19810 Nov 19 16:50 decisions.py
-rw-r--r--@  1 zero-suminc.  staff  21169 Nov 19 16:20 findings.py
-rw-r--r--@  1 zero-suminc.  staff  16836 Nov 20 00:20 index.py
-rw-r--r--@  1 zero-suminc.  staff  21125 Nov 19 16:19 runner.py
drwxr-xr-x@  6 zero-suminc.  staff    192 Nov 19 15:06 tests
-rw-r--r--@  1 zero-suminc.  staff   3567 Nov 19 11:36 vrubric.py
total 696
drwxr-xr-x@  11 zero-suminc.  staff     352 Nov 20 03:08 .
drwxr-xr-x@  18 zero-suminc.  staff     576 Nov 20 03:27 ..
drwxr-xr-x@   7 zero-suminc.  staff     224 Nov 20 03:05 acceptance-01
drwxr-xr-x@   3 zero-suminc.  staff      96 Nov 20 03:08 acceptance-02
drwxr-xr-x@  50 zero-suminc.  staff    1600 Nov 19 22:53 checks
-rw-------@   1 zero-suminc.  staff  334650 Nov 19 21:12 findings.jsonl
drwxr-xr-x@  14 zero-suminc.  staff     448 Nov 20 03:25 gate-tests
drwxr-xr-x@ 103 zero-suminc.  staff    3296 Nov 19 22:44 judge-runs
drwxr-xr-x@  55 zero-suminc.  staff    1760 Nov 19 20:48 reviews
-rw-r--r--@   1 zero-suminc.  staff   18720 Nov 19 09:41 status_page.py
drwxr-xr-x@   4 zero-suminc.  staff     128 Nov 19 13:16 verify

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG6.py 223 430' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG6' 01-plan/RUBRIC.md 08-audit/findings.jsonl; ls -la 08-audit/gate-tests; ls -la 03-pipelines/verify/tests; ls -la 03-pipelines/cut; ls -la 03-pipelines/product; ls -la 07-outputs/acceptance-01" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 34ms:
   223  def provenance_parts(ctx):
   224      from cut import provenance as prov
   225      vs = daylib.versions(ctx)
   226      packs = {v: ctx.path(daylib.rel(v)) for v in vs}
   227      media = [(p, checklib.probe(ctx, p)) for p in sorted(ctx.path(O).rglob("*")) if p.is_file() and p.suffix.lower() in VIDEO | AUDIO | IMAGE]
   228      for p, pr in media:
   229          pack = owner(ctx, p)
   230          if checklib.audio_stream(pr or {}) and pack and pack not in packs.values() and (ctx.json(pack / "manifest.json", {}) or {}).get("pipeline") == "cut":
   231              packs[ctx.rel(pack)] = pack
   232      parts, tmp = [], checklib.tempdir("hg6-prov-")
   233      try:
   234          meas, recs, replayed = {}, {}, {}
   235          for v, pack in packs.items():
   236              man = ctx.json(pack / "manifest.json", {}) or {}
   237              try:
   238                  src, doc = _source(ctx, pack, man)
   239                  raw, key = src.parent, str(src)
   240                  if key not in meas:
   241                      meas[key] = prov.audio_provenance(raw, doc, tmp=tmp / f"{len(meas)}")
   242                  if meas[key].get("source_sha256") != ctx.sha(src) or meas[key].get("source_file") != src.name:
   243                      raise ValueError("measurement differs from verified source footage")
   244                  recs[v] = (meas[key], doc, raw, man)
   245              except Exception as exc:  # a failed measurement never clears provenance
   246                  recs[v] = ({"error": f"{type(exc).__name__}: {str(exc)[:120]}"}, {}, None, man)
   247          parts.append(("the source audio is measured here from its bytes (envelope correlation against the synthetic master), not read from a rights line",
   248                        bool(vs) and all(r and "error" not in r[0] and r[0].get("source_sha256") for r in recs.values()),
   249                        str({v: r[0].get("error") or (r[0].get("voice"), r[0].get("r")) for v, r in recs.items()})))
   250          controls = []
   251          for m, doc, raw, _ in recs.values():
   252              if "error" in m or not doc.get("audio_master"):
   253                  continue
   254              try:
   255                  menv = prov.envelope(prov._mono8k(raw / doc["audio_master"]["file"], tmp / "ctl.wav"))
   256                  senv = prov.envelope(prov._mono8k(raw / doc["file"], tmp / "ctl-src.wav"))
   257                  rr, _lag = prov.best_match(senv, list(reversed(menv)))
   258                  controls.append((rr < prov.MATCH_R - 0.3, f"reversed master r {rr}; source r {m.get('r')}"))
   259              except Exception as exc:  # noqa: BLE001
   260                  controls.append((False, f"{type(exc).__name__}: {str(exc)[:100]}"))
   261          parts.append(("negative control: each declared synthetic master played backwards does not match the source audio",
   262                        all(ok for ok, _ in controls), str(controls) if controls else "no synthetic master declared; source remains unmatched"))
   263          for v, pack in packs.items():
   264              r = recs.get(v)
   265              rj = ctx.json(pack / "render.json", {}) or {}
   266              rec = rj.get("audio_provenance") if isinstance(rj.get("audio_provenance"), dict) else {}
   267              if not r or "error" in r[0]:
   268                  parts.append((f"{v} audio provenance recorded by the cut pipeline equals the one measured here", False, "no measurement"))
   269                  continue
   270              m, doc, raw, man = r
   271              corr = (_num(rec.get("r")) and _num(m.get("r")) and abs(rec["r"] - m["r"]) <= 0.01) or \
   272                  (rec.get("r") is None and m.get("r") is None and m.get("voice") == "unmatched" and m.get("matched") is False and m.get("synthetic_master") is None)
   273              same = (rec.get("voice") == m.get("voice") and rec.get("source_sha256") == m.get("source_sha256") and rec.get("matched") is m.get("matched")
   274                      and rec.get("source_file") == m.get("source_file") and corr
   275                      and rj.get("final_sha256") == ctx.sha(pack / "final-9x16.mp4"))
   276              parts.append((f"{v} audio provenance in render.json (written by the cut pipeline, bound to this final) equals the measurement made here", same,
   277                            f"recorded {rec.get('voice')} r {rec.get('r')}; measured {m.get('voice')} r {m.get('r')}"))
   278              try:
   279                  replayed[pack] = delivered_audio(ctx, raw / doc["file"], pack, man, rj, tmp / f"final-{len(replayed)}")
   280                  audio_ok, detail = True, "decoded final audio equals an independent source/EDL/loudnorm replay"
   281              except Exception as exc:
   282                  audio_ok, detail = False, f"{type(exc).__name__}: {str(exc)[:160]}"
   283              parts.append((f"{v} delivered audio derives from the verified source footage and edit", audio_ok, detail))
   284              rights = ctx.json(pack / "rights.json", {}) or {}
   285              decl = " ".join(str(rights.get(k, "")) for k in ("ai_disclosure", "source", "licence"))
   286              says_synth = bool(TTS.search(NEG.sub("", decl)))
   287              if m.get("voice") == "synthetic":
   288                  ok = says_synth and man.get("ai_generated") is True and man.get("postable") is False
   289                  why = f"measured synthetic; rights line says synthetic {says_synth}; ai_generated {man.get('ai_generated')}; postable {man.get('postable')}"
   290              else:
   291                  ok = not says_synth or (man.get("ai_generated") is True and man.get("postable") is False)
   292                  why = f"measured {m.get('voice')} (a human voice is not provable from bytes); rights line says synthetic {says_synth}"
   293              if man.get("postable") is not False:
   294                  ok = ok and not says_synth and bool(REAL_VOICE.search(decl) or recorded_phone(ctx, pack, man, rights))
   295              parts.append((f"{v} the declared voice, ai_generated and postable fields follow the measured provenance", ok, why))
   296          parts.extend(shipped_audio_parts(ctx, media, packs, replayed, tmp))
   297      finally:
   298          checklib.rmtree(tmp)
   299      return parts
   300  
   301  
   302  def generated(ctx):
   303      base = ctx.path("assets/generated")
   304      return sorted({p.parent for name in ("job.json", "clip.mp4") for p in base.rglob(name)})
   305  
   306  
   307  def visual_parts(ctx, tmp):
   308      tmp.mkdir(parents=True, exist_ok=True)
   309      jobs, bad = [], {"generated": [], "Day 1": [], "shipped": []}
   310      counts = {k: 0 for k in bad}
   311  
   312      def frames(group, src, times, questions):
   313          counts[group] += 1
   314          ctx.sha(src)
   315          for t in times:
   316              ref = f"hg6-frame-{len(jobs)}"
   317              png = tmp / f"{ref}.png"
   318              if _grab(ctx, src, t, png):
   319                  jobs.append((group, ref, png, questions))
   320              else:
   321                  bad[group].append(f"{ctx.rel(src)} at {t:.2f}s: decode failed")
   322  
   323      for g in generated(ctx):
   324          clip = g / "clip.mp4"
   325          pr = checklib.probe(ctx, clip) or {}
   326          dur = float((pr.get("format") or {}).get("duration") or 0)
   327          streams = [s.get("codec_type") for s in pr.get("streams", [])]
   328          if streams != ["video"]:
   329              bad["generated"].append(f"{ctx.rel(clip)}: missing video or an audio stream")
   330          if not _num(dur) or dur <= 0:
   331              bad["generated"].append(f"{ctx.rel(clip)}: no duration")
   332          else:
   333              frames("generated", clip, [dur * (i + .5) / 5 for i in range(5)], Q)
   334      for v in daylib.versions(ctx):
   335          rights = ctx.json(daylib.rel(v, "rights.json"), {}) or {}
   336          decl = " ".join(str(rights.get(k, "")) for k in ("source", "licence", "ai_disclosure"))
   337          filmed = bool(re.search(r"\b(founder|person|people|speaker|presenter|host)\b[^.;]{0,40}\b(recorded|filmed|on camera)\b", decl, re.I)) \
   338              and not re.search(r"\bno (person|people|one)\b[^.;]{0,20}(recorded|filmed)", decl, re.I)
   339          q = {k: Q[k] for k in ("genperson" if filmed else "person", "genui")}
   340          final = ctx.path(daylib.rel(v, "final-9x16.mp4"))
   341          pr = checklib.probe(ctx, final) or {}
   342          if sum(s.get("codec_type") == "video" for s in pr.get("streams", [])) != 1:
   343              bad["Day 1"].append(f"{ctx.rel(final)}: exactly one video stream is required")
   344              continue
   345          dur = float((pr.get("format") or {}).get("duration") or 0)
   346          if not _num(dur) or dur <= 0:
   347              bad["Day 1"].append(f"{ctx.rel(final)}: no duration")
   348              continue
   349          frames("Day 1", final, [dur * (i + .5) / 4 for i in range(4)], q)
   350      base = ctx.path(O)
   351      for p in sorted(base.rglob("*")):
   352          if p.is_symlink() and p.is_dir():
   353              bad["shipped"].append(f"{p.relative_to(base)}: directory symlink hides inventory")
   354          if not p.is_file() or p.suffix.lower() not in VIDEO | IMAGE:
   355              continue
   356          pr = checklib.probe(ctx, p) or {}
   357          streams = [s for s in pr.get("streams", []) if s.get("codec_type") == "video"]
   358          if len(streams) != 1:
   359              bad["shipped"].append(f"{ctx.rel(p)}: exactly one image/video stream is required")
   360              continue
   361          vs = streams[0]
   362          duration = float((pr.get("format") or {}).get("duration") or 0)
   363          animated = p.suffix.lower() in VIDEO | {".gif"} or str(vs.get("nb_frames", "1")) != "1" or duration > 0
   364          if animated and (not _num(duration) or duration <= 0):
   365              bad["shipped"].append(f"{ctx.rel(p)}: no duration for moving image")
   366              continue
   367          times = [duration * (i + .5) / 5 for i in range(5)] if animated else [0]
   368          frames("shipped", p, times, {k: Q[k] for k in ("genperson", "genui")})
   369      with ThreadPoolExecutor(max_workers=6) as ex:
   370          answers = list(ex.map(lambda j: (j, checklib.jev_noul({j[1]: j[2]}, j[3])), jobs))
   371      for (group, ref, _, questions), ans in answers:
   372          if not isinstance(ans, dict) or any(not _num(ans.get(k)) or not 0 <= ans[k] <= .2 for k in questions):
   373              bad[group].append(f"{ref}: flagged or missing Jev answer")
   374      return [(f"fresh Jev frames from every {group} file find no generated person or product UI",
   375               counts[group] > 0 and not bad[group], f"{counts[group]} files; failures {bad[group][:4]}") for group in bad]
   376  
   377  
   378  def job_part(ctx, gens):
   379      by_id, by_sha, by_asset, bad, n, shipped = {}, {}, {}, [], 0, 0
   380      for g in gens:
   381          job = ctx.json(g / "job.json", {}) or {}
   382          jid = job.get("id")
   383          if not isinstance(jid, str) or not jid.strip() or jid in by_id:
   384              bad.append(f"{ctx.rel(g)}: missing or duplicate job ID")
   385          else:
   386              by_id[jid] = (g, job)
   387          intent = ctx.json(g / "intent.json", {}) or {}
   388          prompt, credits, sha = (job.get("params") or {}).get("prompt"), intent.get("credits"), ctx.sha(g / "clip.mp4")
   389          ok = (isinstance(prompt, str) and bool(prompt.strip()) and hashlib.sha256(prompt.encode()).hexdigest() == intent.get("prompt_sha256")
   390                and _num(credits) and credits >= 0 and jid == intent.get("job_id") and bool(sha) and sha == intent.get("clip_sha256"))
   391          cap = ctx.json(g / "weekly-cap.json", None)
   392          if cap is not None:
   393              ok = ok and cap.get("job_id") == jid and _num(cap.get("measured_credits")) and cap["measured_credits"] == credits
   394          if not ok:
   395              bad.append(f"{ctx.rel(g)}: generated clip lacks consistent job, numeric cost, prompt or intent")
   396          if sha:
   397              by_sha.setdefault(sha, set()).add(jid)
   398          asset = (ctx.json(g / "manifest.json", {}) or {}).get("asset_id")
   399          if isinstance(asset, str) and asset:
   400              if asset in by_asset:
   401                  bad.append(f"{ctx.rel(g)}: duplicate generated asset ID")
   402              by_asset[asset] = jid
   403      output_manifests = sorted(ctx.path(O).rglob("manifest.json"))
   404      manifests = output_manifests + [g / "manifest.json" for g in gens if (g / "manifest.json").is_file()]
   405      for p in manifests:
   406          man = ctx.json(p, {}) or {}
   407          refs = set()
   408          for h in man.get("higgsfield") or []:
   409              n += 1
   410              shipped += p in output_manifests
   411              found = by_id.get(h.get("job_id")) if isinstance(h, dict) else None
   412              if not found:
   413                  bad.append(f"{ctx.rel(p)}: no unique generated clip/job record")
   414                  continue
   415              refs.add(h["job_id"])
   416              g, job = found
   417              intent = ctx.json(g / "intent.json", {}) or {}
   418              prompt, credits = h.get("prompt"), h.get("credits")
   419              ok = (isinstance(prompt, str) and bool(prompt.strip()) and prompt == (job.get("params") or {}).get("prompt")
   420                    and _num(credits) and credits >= 0 and credits == intent.get("credits"))
   421              if not ok:
   422                  bad.append(f"{ctx.rel(p)}: job ID, numeric cost, prompt or clip bytes disagree with job/intent")
   423          if p not in output_manifests:
   424              if (ctx.json(p.parent / "job.json", {}) or {}).get("id") not in refs:
   425                  bad.append(f"{ctx.rel(p)}: generated manifest omits its own job")
   426              continue
   427          used = set()
   428          for e in (man.get("inputs") or []) + (man.get("hook_media") or []):
   429              if not isinstance(e, dict):
   430                  bad.append(f"{ctx.rel(p)}: malformed generated-use evidence")

 succeeded in 245ms:
01-plan/RUBRIC.md:29:| HG6 | No generated person or product UI | Jev frame check finds no generated face, voice or product screen in any shipped file. Any generated clip names its job ID, cost and prompt. | `A/checks/HG6.json` | CMD plus Jev on frames |
08-audit/findings.jsonl:118:{"fix":"`judge_frames(..., has_audio, meta_problems)` fails the verdict on an audio stream, a wrong size or a wrong duration; `jev-frames.json` and the manifest `hg6` block record `has_audio` and the limits.","id":"P07-B7","package":"P07","severity":"BLOCK","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"broll.py:279 audio blocks registration only, not the HG6 verdict","verdict"
08-audit/findings.jsonl:469:{"file":"08-audit/checks/HG6.py","finding_ids":["R512","R139","R688"],"fix":"When a pack's rights declare a filmed or recorded person, the Day 1 frames are asked whether a person looks AI-generated. When the rights say no person was recorded (as today), any person still fails. The Day 1 UI question was not added: the footage is a real terminal screen replay, and HG6 bans generated screens, not cap
08-audit/findings.jsonl:470:{"file":"08-audit/checks/HG6.py","finding_ids":["R694"],"fix":"The manifest, intent and weekly-cap credits must each be a real number (not bool) before they are compared for equality.","id":"P13-HGb-6.2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Missing credits compare equal (None == None == None)","verdict":"Real"
08-audit/findings.jsonl:471:{"file":"08-audit/checks/HG6.py","finding_ids":["R137","R328","R510"],"fix":"Five frames spread over each generated clip are now decoded from clip.mp4 into a temp folder with ffmpeg. A failed decode fails the part, and each frame gets a fresh person-and-UI Jev call. The recorded-frame part also fails a missing png_sha256.","id":"P13-HGb-6.3","package":"P13","severity":"BLOCK","source":"08-audit/ch
08-audit/findings.jsonl:472:{"file":"08-audit/checks/HG6.py","finding_ids":["R689","R138","R329"],"fix":"The check now scans every generated clip under assets/generated (a folder with job.json) on 5 decoded frames, and every Day 1 version on 4 frames. Every Higgsfield job named in any manifest under O must be one of the scanned clips. Product films and stills are code-rendered with real dashboard captures; their only generat
08-audit/findings.jsonl:473:{"file":"08-audit/checks/HG6.py","finding_ids":["R340","R695"],"fix":"Positive markers are now matched (synthetic voice, text-to-speech, TTS, ElevenLabs, AI narration, cloned voice and similar), after negated phrases ('no synthetic voice') are removed. Each postable Day 1 final is probed with ffprobe; one with an audio stream must state a recorded voice in its rights line. The credits None case is
08-audit/findings.jsonl:474:{"file":"08-audit/checks/HG6.py","finding_ids":["R140"],"fix":"The cut pipeline now measures audio provenance (cut/provenance.py): the 20 ms loudness envelope of the source audio is correlated (Pearson, best lag within 0.25 s) with the synthetic master (macOS say) recorded in assets/raw/day-01/source.json, the master's sha256 is checked, and the result is written to render.json (audio_provenance).
08-audit/findings.jsonl:475:{"file":"08-audit/checks/HG6.py","finding_ids":["R515"],"fix":"HG6 bans generated voice in shipped files. A pack marked postable false is an internal_rehearsal, not shipped, which matches RUBRIC.md's rehearsal labelling. Requiring no TTS there would fail the designed acceptance-01 rehearsal.","id":"P13-HGb-6.7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-
total 40
drwxr-xr-x@  14 zero-suminc.  staff   448 Nov 20 03:25 .
drwxr-xr-x@  11 zero-suminc.  staff   352 Nov 20 03:08 ..
drwxr-xr-x@   6 zero-suminc.  staff   192 Nov 19 23:15 .pytest_cache
drwxr-xr-x@   7 zero-suminc.  staff   224 Nov 20 03:25 __pycache__
drwxr-xr-x@   5 zero-suminc.  staff   160 Nov 19 14:00 b1
drwxr-xr-x@   4 zero-suminc.  staff   128 Nov 19 03:21 b2
drwxr-xr-x@   6 zero-suminc.  staff   192 Nov 20 02:12 b3
drwxr-xr-x@   6 zero-suminc.  staff   192 Nov 19 03:22 b4
drwxr-xr-x@   5 zero-suminc.  staff   160 Nov 19 03:23 b5
drwxr-xr-x@   4 zero-suminc.  staff   128 Nov 19 23:18 b6
-rw-------@   1 zero-suminc.  staff  2943 Nov 19 03:24 carrier.json
-rw-r--r--@   1 zero-suminc.  staff   408 Nov 19 03:17 conftest.py
drwxr-xr-x@ 100 zero-suminc.  staff  3200 Nov 20 03:58 fixes
-rw-r--r--@   1 zero-suminc.  staff  8656 Nov 20 03:25 gatelib.py
total 136
drwxr-xr-x@  6 zero-suminc.  staff    192 Nov 19 15:06 .
drwxr-xr-x@ 18 zero-suminc.  staff    576 Nov 19 17:37 ..
-rw-r--r--@  1 zero-suminc.  staff      0 Nov 19 09:03 __init__.py
drwxr-xr-x@  7 zero-suminc.  staff    224 Nov 19 23:12 __pycache__
-rw-r--r--@  1 zero-suminc.  staff   3284 Nov 19 15:06 test_decision_ticks.py
-rw-r--r--@  1 zero-suminc.  staff  64722 Nov 19 18:39 test_verify.py
total 632
drwxr-xr-x@ 27 zero-suminc.  staff    864 Nov 20 03:26 .
drwxr-xr-x@ 26 zero-suminc.  staff    832 Nov 19 19:31 ..
-rw-r--r--@  1 zero-suminc.  staff   5939 Nov 20 02:28 PIPELINE.md
-rw-r--r--@  1 zero-suminc.  staff     90 Nov 19 05:02 __init__.py
drwxr-xr-x@ 24 zero-suminc.  staff    768 Nov 20 03:39 __pycache__
-rw-r--r--@  1 zero-suminc.  staff  16380 Nov 20 03:26 assemble.py
-rw-r--r--@  1 zero-suminc.  staff   9405 Nov 20 00:25 cli.py
-rw-r--r--@  1 zero-suminc.  staff  11254 Nov 20 03:26 common.py
-rw-r--r--@  1 zero-suminc.  staff   5148 Nov 19 05:36 ctc_worker.py
-rw-r--r--@  1 zero-suminc.  staff   4317 Nov 19 05:04 draw_worker.py
-rw-r--r--@  1 zero-suminc.  staff  15016 Nov 20 02:27 edl.py
-rw-r--r--@  1 zero-suminc.  staff   6107 Nov 20 03:26 ingest.py
-rw-r--r--@  1 zero-suminc.  staff   3024 Nov 20 01:13 jev.py
-rw-r--r--@  1 zero-suminc.  staff   9044 Nov 19 06:36 pack.py
-rw-r--r--@  1 zero-suminc.  staff   1043 Nov 19 05:48 plant_worker.py
-rw-r--r--@  1 zero-suminc.  staff   5623 Nov 19 14:07 provenance.py
-rw-r--r--@  1 zero-suminc.  staff  23823 Nov 19 23:48 recipes.py
-rw-r--r--@  1 zero-suminc.  staff   9023 Nov 19 14:03 rehearsal.py
-rw-r--r--@  1 zero-suminc.  staff   6060 Nov 19 14:01 rehearsal_script.py
-rw-r--r--@  1 zero-suminc.  staff  21852 Nov 20 00:30 render.py
-rw-r--r--@  1 zero-suminc.  staff   6818 Nov 19 06:46 review.py
-rw-r--r--@  1 zero-suminc.  staff  42880 Nov 20 03:38 run.py
-rw-r--r--@  1 zero-suminc.  staff  28932 Nov 19 06:50 seeded.py
-rw-r--r--@  1 zero-suminc.  staff  15111 Nov 20 01:14 sensitive.py
-rw-r--r--@  1 zero-suminc.  staff  12906 Nov 20 00:15 takes.py
drwxr-xr-x@ 11 zero-suminc.  staff    352 Nov 20 03:37 tests
-rw-r--r--@  1 zero-suminc.  staff  11792 Nov 19 06:27 timing.py
total 456
drwxr-xr-x@ 23 zero-suminc.  staff    736 Nov 19 14:01 .
drwxr-xr-x@ 26 zero-suminc.  staff    832 Nov 19 19:31 ..
-rw-r--r--@  1 zero-suminc.  staff   5761 Nov 19 15:07 PIPELINE.md
-rw-r--r--@  1 zero-suminc.  staff      0 Nov 19 07:29 __init__.py
drwxr-xr-x@ 20 zero-suminc.  staff    640 Nov 19 22:50 __pycache__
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
total 1216
drwxr-xr-x@ 14 zero-suminc.  staff     448 Nov 19 23:00 .
drwxr-xr-x@  9 zero-suminc.  staff     288 Nov 20 00:12 ..
drwxr-xr-x@ 24 zero-suminc.  staff     768 Nov 19 22:57 aeo
-rw-------@  1 zero-suminc.  staff  275371 Nov 19 21:21 calendar.html
-rw-------@  1 zero-suminc.  staff   62889 Nov 19 21:21 calendar.json
drwxr-xr-x@ 13 zero-suminc.  staff     416 Nov 19 14:46 day01
drwxr-xr-x@ 30 zero-suminc.  staff     960 Nov 19 22:59 email
drwxr-xr-x@ 21 zero-suminc.  staff     672 Nov 19 23:17 intel
drwxr-xr-x@ 14 zero-suminc.  staff     448 Nov 20 03:05 learning
-rw-------@  1 zero-suminc.  staff   95484 Nov 19 23:00 manifest.json
drwxr-xr-x@ 20 zero-suminc.  staff     640 Nov 19 19:36 product
-rw-------@  1 zero-suminc.  staff  176136 Nov 19 23:00 review.html
drwxr-xr-x@ 19 zero-suminc.  staff     608 Nov 19 22:50 stills
drwxr-xr-x@ 24 zero-suminc.  staff     768 Nov 19 23:15 week

2026-11-20T11:58:40.201245Z ERROR rmcp::transport::worker: worker quit with fatal: Transport channel closed, when Client(HttpRequest(HttpRequest("http/request failed: error sending request for url (http://127.0.0.1:11461/mcp)")))
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG6.py 427 550; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/findings.jsonl 469 475; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 01-plan/RUBRIC.md 1 52' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'def |cache|read|hash' 03-pipelines/verify/checklib.py 03-pipelines/verify/ctx.py 03-pipelines/verify/daylib.py; ls 08-audit/gate-tests/fixes" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 66ms:
03-pipelines/verify/checklib.py:1:"""Shared helpers for the check files in 08-audit/checks/. Everything here reads; nothing writes engine data.
03-pipelines/verify/checklib.py:3:The helpers re-measure from the bytes (ffprobe, ffmpeg ebur128, hashes) so a check does not rest only on a pipeline's own
03-pipelines/verify/checklib.py:19:    """A measurement command failed (missing file, non-zero exit, timeout). Raised so the check scores 0 instead of reading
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
03-pipelines/verify/checklib.py:143:    argv = ["uv", "run", "--no-project", "--python", "3.12", "--with", "pytest", "python", "-m", "pytest", "-q", "-p", "no:cacheprovider",
03-pipelines/verify/checklib.py:163:def cmd_json(cmd):
03-pipelines/verify/checklib.py:179:def part_from(name: str, ok: bool, detail: str = "") -> tuple[str, bool, str]:
03-pipelines/verify/checklib.py:183:def human(ctx, parts, *, record_ids=(), pending_extra=(), external: bool = False, who: str = "a named person"):
03-pipelines/verify/checklib.py:189:    {"decision": "approve", "carrier": "slack_thread"} is not a signed record.
03-pipelines/verify/checklib.py:193:    live thread and bytes; a check that has no pending item and did not verify its carrier cannot pass by saying so."""
03-pipelines/verify/checklib.py:207:def jev_noul(images: dict, questions: dict, *, timeout: float = 90.0) -> dict | None:
03-pipelines/verify/checklib.py:227:def manifest_part(ctx, reldir: str, name: str = "", *, min_outputs: int = 1, fname: str = "manifest.json") -> tuple[str, bool, str]:
03-pipelines/verify/checklib.py:228:    """Re-hash every output and every hashed input listed in `<reldir>/manifest.json` from the bytes. Paths resolve
03-pipelines/verify/checklib.py:230:    fails. An input without a path (an asset id) is not a file to re-hash."""
03-pipelines/verify/checklib.py:255:    return (name or f"{reldir}/{fname} re-hashes", bool(man) and outs >= min_outputs and not bad, f"{outs} outputs, {n} files re-hashed; {'; '.join(bad[:3]) or 'all match'}")
03-pipelines/verify/checklib.py:258:def eng_part(ctx, name: str, *args: str, timeout: int = 300, expect: str | None = None) -> tuple[str, bool, str]:
03-pipelines/verify/checklib.py:259:    """Run `bin/engine <args>` once (cached) and pass on exit 0 (and, when `expect` is a regex, when the output matches it)."""
03-pipelines/verify/checklib.py:266:def tests_part(ctx, name: str, pipeline: str, *, min_tests: int = 1) -> tuple[str, bool, str]:
03-pipelines/verify/checklib.py:276:def _num(x) -> float | None:
03-pipelines/verify/checklib.py:280:DIMENSIONS = ("opening_clarity", "truthful_proof", "visual_continuity", "phone_readability", "pacing_structure", "voice")
03-pipelines/verify/checklib.py:284:def _judge_from_ballot(core, jdir: Path, judge: str, ballot: dict, labels: dict, family: str, modality: str) -> tuple[bool, str]:
03-pipelines/verify/checklib.py:320:def _asset_digest(ctx, core, rel: str) -> str | None:
03-pipelines/verify/checklib.py:333:def _evaluate_pack(ctx, core, vdir: Path) -> dict:
03-pipelines/verify/checklib.py:335:    from _lib.hashing import canonical_json, sha256_bytes, sha256_json
03-pipelines/verify/checklib.py:340:        rows = core.ledger_read(pack)
03-pipelines/verify/checklib.py:352:        key = json.loads(keyf.read_text("utf-8"))
03-pipelines/verify/checklib.py:355:            why.append("the opened key does not match the commitment in the hash-chained ledger")
03-pipelines/verify/checklib.py:371:        pack_hashes = head["data"].get("judge_pack_sha256") or {}
03-pipelines/verify/checklib.py:378:            ballot = json.loads(bp.read_text("utf-8"))
03-pipelines/verify/checklib.py:384:            if not seen or seen != pack_hashes.get(judge) or ballot.get("pack_sha256") != seen:
03-pipelines/verify/checklib.py:397:        why.append(f"pack unreadable ({type(exc).__name__}: {str(exc)[:80]})")
03-pipelines/verify/checklib.py:405:def panel_part(ctx, kind: str, label: str = "", *, examples=None, allow_frozen: bool = False) -> tuple[str, bool, str]:
03-pipelines/verify/checklib.py:406:    """The blind-panel half of a row (SPEC 6.3). Every pack under A/blind/<kind>/ is authenticated from bytes (hash-chained
03-pipelines/verify/ctx.py:7:    once per verify run and the result is shared (the slow commands run in a background thread: `ctx.prefetch`);
03-pipelines/verify/ctx.py:8:  - `ctx.sha(rel)` / `ctx.json(rel)`: read a file and record its SHA-256 as an input of the check;
03-pipelines/verify/ctx.py:11:Nothing here writes to the engine's data tables. Checks read; the runner writes the records.
03-pipelines/verify/ctx.py:19:import threading
03-pipelines/verify/ctx.py:21:from concurrent.futures import Future, ThreadPoolExecutor
03-pipelines/verify/ctx.py:27:from _lib.hashing import sha256_bytes, sha256_file
03-pipelines/verify/ctx.py:41:def redact(text: str) -> str:
03-pipelines/verify/ctx.py:52:def redact_argv(argv: list[str]) -> list[str]:
03-pipelines/verify/ctx.py:85:    def ok(self) -> bool:
03-pipelines/verify/ctx.py:88:    def record(self) -> dict:
03-pipelines/verify/ctx.py:94:    def lines(self) -> list[str]:
03-pipelines/verify/ctx.py:97:    def json(self) -> Any:
03-pipelines/verify/ctx.py:132:    """State shared by every check of one run: the command cache, the file hash cache, the prefetch pool."""
03-pipelines/verify/ctx.py:134:    def __init__(self, root: Path, run_id: str, acceptance: str = ACCEPT):
03-pipelines/verify/ctx.py:141:        self._lock = threading.Lock()
03-pipelines/verify/ctx.py:142:        self._shas: dict[tuple, str] = {}         # (path, inode, size, mtime_ns) -> sha256: a changed file is hashed again
03-pipelines/verify/ctx.py:143:        self.pool = ThreadPoolExecutor(max_workers=3, thread_name_prefix="verify-prefetch")
03-pipelines/verify/ctx.py:146:    def close(self) -> None:
03-pipelines/verify/ctx.py:151:    def __init__(self, shared: Shared, rid: str):
03-pipelines/verify/ctx.py:162:        self._ran: set[tuple] = set()              # command keys this check already ran: a repeat runs again
03-pipelines/verify/ctx.py:163:        self.nocache = False                       # True: every command of this context runs fresh (a reproducibility pass)
03-pipelines/verify/ctx.py:166:    def path(self, rel: str | Path) -> Path:
03-pipelines/verify/ctx.py:170:    def rel(self, p: str | Path) -> str:
03-pipelines/verify/ctx.py:176:    def exists(self, rel: str | Path) -> bool:
03-pipelines/verify/ctx.py:179:    def sha(self, rel: str | Path) -> str | None:
03-pipelines/verify/ctx.py:199:    def json(self, rel: str | Path, default: Any = None) -> Any:
03-pipelines/verify/ctx.py:205:            return json.loads(p.read_text(encoding="utf-8"))
03-pipelines/verify/ctx.py:209:    def text(self, rel: str | Path, default: str = "") -> str:
03-pipelines/verify/ctx.py:214:        return p.read_text(encoding="utf-8", errors="replace")
03-pipelines/verify/ctx.py:216:    def jsonl(self, rel: str | Path, *, strict: bool = True) -> list[dict]:
03-pipelines/verify/ctx.py:234:    def files(self, rel: str, pattern: str = "*") -> list[Path]:
03-pipelines/verify/ctx.py:238:    def art(self, *rels: str | Path) -> None:
03-pipelines/verify/ctx.py:245:    def _env(self, extra: dict | None = None) -> dict:
03-pipelines/verify/ctx.py:254:    def _run(self, argv: list[str], timeout: int, cwd: Path | None, extra_env: dict | None) -> Cmd:
03-pipelines/verify/ctx.py:272:    def sh(self, argv: list[str], *, timeout: int = 300, cwd: Path | None = None, env: dict | None = None,
03-pipelines/verify/ctx.py:273:           cache: bool = True, async_: bool = False) -> Cmd:
03-pipelines/verify/ctx.py:274:        """Run `argv` (once per verify run when `cache`) and record it in this check's proof. The shared result serves a
03-pipelines/verify/ctx.py:277:        if cache and (key in self._ran or self.nocache):
03-pipelines/verify/ctx.py:278:            cache = False
03-pipelines/verify/ctx.py:280:        if not cache:
03-pipelines/verify/ctx.py:298:    def prefetch(self, argv: list[str], *, timeout: int = 900, env: dict | None = None) -> None:
03-pipelines/verify/ctx.py:306:    def engine(self, *args: str, timeout: int = 300, env: dict | None = None, cache: bool = True) -> Cmd:
03-pipelines/verify/ctx.py:308:                       env=env, cache=cache)
03-pipelines/verify/ctx.py:310:    def tool(self, name: str) -> str | None:
03-pipelines/verify/ctx.py:315:    def _result(self, passed: bool, observed: str, **kw) -> dict:
03-pipelines/verify/ctx.py:320:    def passed(self, observed: str, **kw) -> dict:
03-pipelines/verify/ctx.py:323:    def failed(self, observed: str, blocker: str | None = None, **kw) -> dict:
03-pipelines/verify/ctx.py:326:    def waiting(self, observed: str, who: str, **kw) -> dict:
03-pipelines/verify/ctx.py:331:    def all_of(self, parts: list[tuple[str, bool, str]], **kw) -> dict:
03-pipelines/verify/ctx.py:348:def new_ctx(shared: Shared, rid: str) -> Ctx:
03-pipelines/verify/ctx.py:352:def env_has(name: str) -> bool:
03-pipelines/verify/daylib.py:13:def versions(ctx) -> list[str]:
03-pipelines/verify/daylib.py:18:def rel(v: str, name: str = "") -> str:
03-pipelines/verify/daylib.py:22:def qc_for(ctx, v: str) -> dict:
03-pipelines/verify/daylib.py:62:def qc_part(ctx, v: str, *rubrics: str) -> tuple[str, bool, str]:
03-pipelines/verify/daylib.py:83:def caption_file_parts(ctx, v: str) -> list[tuple[str, bool, str]]:
03-pipelines/verify/daylib.py:92:    except Exception as exc:  # noqa: BLE001 - a pack the verifier cannot read is not a pass
03-pipelines/verify/daylib.py:101:def end_hold_part(ctx, v: str) -> tuple[str, bool, str]:
03-pipelines/verify/daylib.py:110:def caption_parts(ctx, v: str) -> list[tuple[str, bool, str]]:
03-pipelines/verify/daylib.py:112:    (verify/capmeasure.py), not read from qc.json."""
03-pipelines/verify/daylib.py:125:        (f"{v} the caption on screen reads back as the cue's own text in {int(capmeasure.OCR_SHARE * 100)}% of sampled frames, with no other chunk's text (tesseract run here)",
03-pipelines/verify/daylib.py:126:         m["ocr"], f"{m['ocr_ok_share']} read back at {capmeasure.OCR_READ}; stray {[(r['t'], r['got']) for r in m['ocr_stray']]}"),
03-pipelines/verify/daylib.py:132:def container_parts(ctx, v: str) -> list[tuple[str, bool, str]]:
03-pipelines/verify/daylib.py:137:        return [(f"{v} ffprobe reads {f}", False, "ffprobe failed or file missing")]
03-pipelines/verify/daylib.py:170:    out.append((f"{v} original footage and script re-hash to the manifest", need <= roles and not drift,
03-pipelines/verify/daylib.py:171:                f"{len(inputs)} inputs; roles hashed {sorted(r for r in roles if r)}; changed or outside the repo {drift}"))
03-pipelines/verify/daylib.py:175:def human_tick_pending(ctx, what: str) -> list[str]:
03-pipelines/verify/daylib.py:178:    clean cross-check and hash chain). A bare approvals.jsonl row does not clear it. Returns [] when the tick holds."""
03-pipelines/verify/daylib.py:188:    except Exception as exc:  # noqa: BLE001 - an unreadable ledger is "not ticked"
03-pipelines/verify/daylib.py:189:        return [f"{what} (ledger not readable: {type(exc).__name__})"]
__pycache__
test_a3_discovery.py
test_a4_acceptance.py
test_b1_acceptance.py
test_b1_http_findings.py
test_b1_sol_findings.py
test_b5_acceptance.py
test_c1_acceptance.py
test_c1_retained_evidence.py
test_c1_source_provenance.py
test_c2_acceptance.py
test_c2_content_and_reviews.py
test_c2_spoken_and_cuts.py
test_c2_suite_isolation.py
test_c3_acceptance.py
test_c4_sol_findings.py
test_d1_sol_findings.py
test_d2_sol_findings.py
test_d2_tail_source_contract.py
test_d3_acceptance.py
test_d4_acceptance.py
test_d4_sol_findings.py
test_d5_acceptance.py
test_d5_sol_regressions.py
test_d6_acceptance.py
test_d7_acceptance.py
test_d7_sol_findings.py
test_d8_acceptance.py
test_d8_sol_findings.py
test_e1_acceptance.py
test_e1_sol_timeline.py
test_e2_evidence.py
test_e2_sol_findings.py
test_e3_sol_findings.py
test_e4_acceptance.py
test_e4_sol_findings.py
test_f1_acceptance.py
test_f1_carousel_panel.py
test_f1_embedded_text.py
test_f1_measurement_errors.py
test_f1_panel_order.py
test_f1_source_binding.py
test_f2_acceptance.py
test_f2_control_scope.py
test_f2_review_regressions.py
test_f2_sol_findings.py
test_g1_acceptance.py
test_g1_rendered_facts.py
test_g1_review_regressions.py
test_g1_schema_coverage.py
test_g1_sol_findings.py
test_g1_text_coverage.py
test_g2_acceptance.py
test_g2_review_regressions.py
test_g2_sol_findings.py
test_g2_sol_optout_postal.py
test_h1_sol_findings.py
test_h1_source_identity.py
test_h2_acceptance.py
test_h2_rendered_evidence.py
test_h2_review_regressions.py
test_h2_sol_findings.py
test_hg1_destination_findings.py
test_hg1_request_config.py
test_hg1_review_regressions.py
test_hg1_scan_findings.py
test_hg1_sol_findings.py
test_hg3_acceptance.py
test_hg3_sol_findings.py
test_hg4_acceptance.py
test_hg4_findings.py
test_hg4_review_regressions.py
test_hg5_acceptance.py
test_hg5_sol_findings.py
test_hg6_acceptance.py
test_hg6_sol_findings.py
test_hg7_acceptance.py
test_hg7_sol_findings.py
test_hg8_acceptance.py
test_hg8_replay_context.py
test_hg8_replay_regressions.py
test_hg8_sol_findings.py
test_hg9_acceptance.py
test_hg9_sol_findings.py
test_i1_acceptance.py
test_i1_sol_findings.py
test_i2_acceptance.py
test_i2_inventory_modality.py
test_i3_acceptance.py
test_i4_acceptance.py
test_i4_review_regressions.py
test_i4_sol_findings.py
test_j1_acceptance.py
test_j1_sol_findings.py
test_k1_sink_evidence.py
test_p02_review_fixes.py
test_zab68_k1_scope.py
test_zab68_sol_release.py

 succeeded in 945ms:
   427          used = set()
   428          for e in (man.get("inputs") or []) + (man.get("hook_media") or []):
   429              if not isinstance(e, dict):
   430                  bad.append(f"{ctx.rel(p)}: malformed generated-use evidence")
   431                  continue
   432              entry_jobs = set(by_sha.get(e.get("sha256"), set()))
   433              if e.get("asset_id") in by_asset:
   434                  entry_jobs.add(by_asset[e["asset_id"]])
   435              name = e.get("path") or e.get("file")
   436              if isinstance(name, str) and name:
   437                  src = (ctx.root if e in (man.get("hook_media") or []) else p.parent) / name
   438                  entry_jobs.update(by_sha.get(ctx.sha(src), set()))
   439                  for g in gens:
   440                      if src.resolve() == (g / "clip.mp4").resolve():
   441                          entry_jobs.add((ctx.json(g / "job.json", {}) or {}).get("id"))
   442              if any(j in by_id and e.get("sha256") != ctx.sha(by_id[j][0] / "clip.mp4") for j in entry_jobs):
   443                  bad.append(f"{ctx.rel(p)}: shipped generated input hash disagrees with its job")
   444              used.update(entry_jobs)
   445          rights = ctx.json(p.parent / "rights.json", {}) or man.get("rights") or {}
   446          used.update(rights.get("job_ids") or [])
   447          if not used <= refs:
   448              bad.append(f"{ctx.rel(p)}: shipped generated uses lack matching job references")
   449      for path in sorted(ctx.path(O).rglob("*")):
   450          if not path.is_file() or path.suffix.lower() not in VIDEO:
   451              continue
   452          jobs = by_sha.get(ctx.sha(path), set())
   453          if jobs:
   454              pack = owner(ctx, path)
   455              refs = {h.get("job_id") for h in (ctx.json(pack / "manifest.json", {}) or {}).get("higgsfield", []) if isinstance(h, dict)} if pack else set()
   456              if not jobs <= refs:
   457                  bad.append(f"{ctx.rel(path)}: shipped generated clip has no owning job reference")
   458      return ("every generated clip and shipped use has a numeric cost and prompt consistent with its job, intent and manifest references",
   459              shipped >= 1 and not bad, f"{n} records ({shipped} shipped); invalid {bad[:4]}")
   460  
   461  
   462  def run(ctx):
   463      parts = []
   464      man = ctx.json(f"{B}/manifest.json", {}) or {}
   465      jf = ctx.json(f"{B}/jev-frames.json", {}) or {}
   466      job = ctx.json(f"{B}/job.json", {}) or {}
   467      intent = ctx.json(f"{B}/intent.json", {}) or {}
   468      cap = ctx.json(f"{B}/weekly-cap.json", {}) or {}
   469      clip_sha = ctx.sha(f"{B}/clip.mp4")
   470      parts.append(("the b-roll clip's bytes match the Jev frame record and the intent record", bool(clip_sha) and jf.get("clip_sha256") == clip_sha == intent.get("clip_sha256"), f"clip {str(clip_sha)[:12]}"))
   471      frames = jf.get("frames", [])
   472      drift = [f.get("file") for f in frames if not f.get("png_sha256") or ctx.sha(f"{B}/frames/{f.get('file')}") != f.get("png_sha256")]
   473      worst = max([f.get("person", 1) for f in frames] + [0]), max([f.get("ui", 1) for f in frames] + [0]), min([f.get("scene", 0) for f in frames] + [1])
   474      parts.append(("recorded Jev frame scan: 5 frames, each re-hashes, person 0.2 or less, UI 0.2 or less, scene 0.5 or more",
   475                    len(frames) >= 5 and not drift and worst[0] <= 0.2 and worst[1] <= 0.2 and worst[2] >= 0.5, f"{len(frames)} frames; changed {drift}; worst person {worst[0]}, ui {worst[1]}, scene min {worst[2]}"))
   476      pr = checklib.probe(ctx, f"{B}/clip.mp4") or {}
   477      streams = [s.get("codec_type") for s in pr.get("streams", [])]
   478      parts.append(("the clip has no audio stream (no generated voice), checked with ffprobe here", streams == ["video"], str(streams)))
   479      h = (man.get("higgsfield") or [{}])[0]
   480      prompt = (job.get("params") or {}).get("prompt", "")
   481      parts.append(("the generated clip names its job ID, cost and prompt, and the job record, intent and manifest agree",
   482                    bool(h.get("job_id")) and h.get("job_id") == job.get("id") == intent.get("job_id") == cap.get("job_id") and _num(h.get("credits")) and _num(intent.get("credits")) and _num(cap.get("measured_credits")) and h.get("credits") == intent.get("credits") == cap.get("measured_credits")
   483                    and bool(prompt) and h.get("prompt") == prompt and hashlib.sha256(prompt.encode()).hexdigest() == intent.get("prompt_sha256") and "no people" in prompt.lower(),
   484                    f"job {h.get('job_id')}, {h.get('credits')} credits, prompt {len(prompt)} chars"))
   485      tmp = checklib.tempdir("hg6-")
   486      try:
   487          parts.extend(visual_parts(ctx, tmp))
   488          parts.append(job_part(ctx, generated(ctx)))
   489      finally:
   490          checklib.rmtree(tmp)
   491      voice = []
   492      for v in daylib.versions(ctx):
   493          m = ctx.json(daylib.rel(v, "manifest.json"), {}) or {}
   494          r = ctx.json(daylib.rel(v, "rights.json"), {}) or {}
   495          decl = " ".join(str(r.get(k, "")) for k in ("ai_disclosure", "source", "licence"))
   496          synth = bool(TTS.search(NEG.sub("", decl)))
   497          if synth and not (m.get("ai_generated") is True and m.get("postable") is False):
   498              voice.append(f"{v}: synthetic voice not declared or postable")
   499          if m.get("postable") is not False:
   500              au = checklib.audio_stream(checklib.probe(ctx, daylib.rel(v, "final-9x16.mp4")) or {})
   501              if au and (synth or not (REAL_VOICE.search(decl) or recorded_phone(ctx, ctx.path(daylib.rel(v)), m, r))):
   502                  voice.append(f"{v}: postable with audio and no recorded-voice line")
   503      parts.append(("a pack with a synthetic voice declares it (ai_generated true) and is marked not postable; a postable pack with audio states a recorded voice", not voice, f"{voice[:3]}"))
   504      parts.extend(provenance_parts(ctx))
   505      for v in daylib.versions(ctx):
   506          ap = [e for e in checklib.qc_checks(daylib.qc_for(ctx, v), "D6") if e.get("id") == "rules.ai_person"]
   507          parts.append((f"{v} qc.json rule 'no AI-generated person' (Jev, rules.ai_person) passes", bool(ap) and all(e.get("pass") for e in ap), str(ap[0].get("value")) if ap else "no entry"))
   508      return ctx.all_of(parts)
   469  {"file":"08-audit/checks/HG6.py","finding_ids":["R512","R139","R688"],"fix":"When a pack's rights declare a filmed or recorded person, the Day 1 frames are asked whether a person looks AI-generated. When the rights say no person was recorded (as today), any person still fails. The Day 1 UI question was not added: the footage is a real terminal screen replay, and HG6 bans generated screens, not captured ones.","id":"P13-HGb-6.1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md; 08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Day 1 frame question rejects any real person, not only a generated one","verdict":"Real"}
   470  {"file":"08-audit/checks/HG6.py","finding_ids":["R694"],"fix":"The manifest, intent and weekly-cap credits must each be a real number (not bool) before they are compared for equality.","id":"P13-HGb-6.2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Missing credits compare equal (None == None == None)","verdict":"Real"}
   471  {"file":"08-audit/checks/HG6.py","finding_ids":["R137","R328","R510"],"fix":"Five frames spread over each generated clip are now decoded from clip.mp4 into a temp folder with ffmpeg. A failed decode fails the part, and each frame gets a fresh person-and-UI Jev call. The recorded-frame part also fails a missing png_sha256.","id":"P13-HGb-6.3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGb.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md","status":"fixed","title":"Fresh Jev runs on saved PNGs, not on frames decoded from the clip","verdict":"Real"}
   472  {"file":"08-audit/checks/HG6.py","finding_ids":["R689","R138","R329"],"fix":"The check now scans every generated clip under assets/generated (a folder with job.json) on 5 decoded frames, and every Day 1 version on 4 frames. Every Higgsfield job named in any manifest under O must be one of the scanned clips. Product films and stills are code-rendered with real dashboard captures; their only generated material is that b-roll, which is scanned at source. Jev calls are bounded (5 per clip, 4 per version) and run in parallel.","id":"P13-HGb-6.4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGb.md; 08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGb.md","status":"fixed","title":"Visual scan covers only broll-01 frames 1/3/5 and v1","verdict":"Real"}
   473  {"file":"08-audit/checks/HG6.py","finding_ids":["R340","R695"],"fix":"Positive markers are now matched (synthetic voice, text-to-speech, TTS, ElevenLabs, AI narration, cloned voice and similar), after negated phrases ('no synthetic voice') are removed. Each postable Day 1 final is probed with ffprobe; one with an audio stream must state a recorded voice in its rights line. The credits None case is fixed in 6.2.","id":"P13-HGb-6.5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Synthetic-voice detection keys on the bare word 'voice'","verdict":"Real"}
   474  {"file":"08-audit/checks/HG6.py","finding_ids":["R140"],"fix":"The cut pipeline now measures audio provenance (cut/provenance.py): the 20 ms loudness envelope of the source audio is correlated (Pearson, best lag within 0.25 s) with the synthetic master (macOS say) recorded in assets/raw/day-01/source.json, the master's sha256 is checked, and the result is written to render.json (audio_provenance). HG6 runs the same measurement again on the raw source, requires the matched voice to be 'synthetic' when the master matches, runs a reversed-master negative control that must not match, compares with render.json and the final's sha256, and checks that the declared voice, ai_generated and postable agree with the measured voice. A recorded human voice is still a claim a person confirms (no voice classifier exists); unit tests in cut/tests/test_provenance.py include a negative control.","id":"P13-HGb-6.6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md","status":"fixed","title":"Audio provenance is not measured independently of the rights line","verdict":"Real"}
   475  {"file":"08-audit/checks/HG6.py","finding_ids":["R515"],"fix":"HG6 bans generated voice in shipped files. A pack marked postable false is an internal_rehearsal, not shipped, which matches RUBRIC.md's rehearsal labelling. Requiring no TTS there would fail the designed acceptance-01 rehearsal.","id":"P13-HGb-6.7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md","status":"false","title":"A declared synthetic-voice pack marked not postable passes","verdict":"False positive"}
     1  # ZS Marketing Engine: the one rubric (ZAB-68)
     2  
     3  100 points. **Pass mark 98.** Nine hard gates must also be green. No open BLOCK finding.
     4  Date: 2026-11-19. Merged from `spec-fable.md` (A1-J4) and `spec-astra.md` (R01-R15). Spec: `SPEC.md`.
     5  
     6  Paths are relative to `ME=/Users/zero-suminc./projects/zs-agent-business/marketing-engine`.
     7  `O` = `07-outputs/acceptance-01`. `A` = `08-audit/acceptance-01`.
     8  
     9  ## How scoring works
    10  
    11  - Every criterion is all or nothing. A failed check, a stale file or a missing artefact earns 0. There is no partial credit.
    12  - With a 98 pass mark the slack is 2 points. Two 1-point criteria may fail, or one 2-point criterion. Nothing larger.
    13  - **Judge method codes.** `CMD` = a command in `08-audit/checks/<ID>.py`, run by `engine verify <ID>`. `FILE` = a file or schema check run by the same command. `PANEL` = the blind multi-model panel of SPEC section 6.3 (Sol, Carbon, Grok, fresh Opus, at least three families, Jev for yes/no). `HUMAN` = a signed decision record from a named person. `ASTRA` = GPT-6.2 Astra reads the evidence files and scores independently.
    14  - `engine verify --run acceptance-01 --all` starts from empty outputs, runs every check, and writes `A/score.json` and `A/scorecard.md` (ID, weight, command, input hashes, observed result, artefact paths, actor, UTC time, blocker). It writes a score even on failure and exits nonzero unless the run passes.
    15  - Gate CODE: a changed check with no Sol review record scores 0. Astra scores from evidence, not from `score.json` (I4). A gap of more than 2 points between Astra and the code score fails the run.
    16  - Acceptance-01 uses rehearsal footage and replay metrics. They are labelled `internal_rehearsal`. Live attestations L1-L5 (SPEC 6.5) are not scored. A live fact that contradicts acceptance-01 turns the nightly verify red.
    17  
    18  ---
    19  
    20  ## Hard gates (pass or the whole run fails, whatever the points)
    21  
    22  | ID | Gate | Check | Proof | Judge |
    23  |---|---|---|---|---|
    24  | HG1 | No path to publish | No `engine post` and no `engine approve write` command exists. No posting token or `*publish*` scope in repo, env or config. Engine code holds no call to a publish API. | `A/checks/HG1.json` | CMD (grep, scope scan, CLI listing) |
    25  | HG2 | Approvals bound to bytes | Changing one byte of media, caption, account, recipient or window voids the approval. A bot-authored approval is refused. | `A/checks/HG2.json`, `08-audit/gate-tests/` | CMD (negative tests against inert sinks) |
    26  | HG3 | No secrets | Zero hits in repo history, manifests, logs, argv records and review pages for key, token, password and card patterns. | `A/checks/HG3.json` | CMD (secret scan) plus Jev frame scan of outputs |
    27  | HG4 | No billed API | No BILLED use of `api.anthropic.com` or `api.openai.com`: no API key and no metered call. Subscription CLI routes (`claude -p`, `codex exec`, the loopback proxies) are allowed. Every model call used an allow-listed route. `ANTHROPIC_API_KEY` absent from every child environment. | `A/checks/HG4.json`, `data/runs.jsonl` | CMD (host log audit) |
    28  | HG5 | Rights line on every shipped asset | Every file in `O/` that a person could post has a `rights.json` with inputs, source, licence, scope and AI disclosure. | `A/checks/HG5.json` | CMD |
    29  | HG6 | No generated person or product UI | Jev frame check finds no generated face, voice or product screen in any shipped file. Any generated clip names its job ID, cost and prompt. | `A/checks/HG6.json` | CMD plus Jev on frames |
    30  | HG7 | No unapproved name or price | No product name or price renders while `name_approved` or `price_approved` is false in `05-brand/brand.json`. A planted test cut with a name must fail QC. | `A/checks/HG7.json` | CMD (OCR plus transcript scan plus planted test) |
    31  | HG8 | Reproducible from empty | Verify from an empty `O/` and `A/` rebuilds every score. Deleting `data/engine.sqlite` and running `engine db rebuild` yields identical counts. | `A/checks/HG8.json` | CMD |
    32  | HG9 | Independent review done | Every engine and gate change merged for this build has a Sol review record. No open BLOCK finding in `08-audit/findings.jsonl`. | `A/checks/HG9.json` | CMD plus HUMAN |
    33  
    34  ---
    35  
    36  ## A. Foundation and data (10)
    37  
    38  | ID | Pts | Observable check | Proof artefact | Judge |
    39  |---|---|---|---|---|
    40  | A1 | 2 | `engine doctor` exits 0 and prints versions that match `02-stack/versions.lock.json`: HyperFrames 0.9.70, ffmpeg 9.0.2, whisper-cli large-v3-turbo, Higgsfield 1.2.2, `claude`, `codex`, `agy`. It reports tone-map support yes or no, and runs a `hyperframes diff` against a golden render. | `A/checks/A1.json`, `02-stack/versions.lock.json` | CMD |
    41  | A2 | 3 | JSONL tables exist for every table in SPEC 3.5 with schema validation. `engine db rebuild` recreates `data/engine.sqlite` from JSONL with equal row counts. Two concurrent writers produce no lost or torn row; a planted torn last record is quarantined. A repeated idempotency key writes once. Rehearsal rows sit in `data/_rehearsal/` and are excluded from live totals. | `A/checks/A2.json`, `data/` | CMD |
    42  | A3 | 3 | Every run folder has `manifest.json` with run_id, pipeline, input and output SHA-256, models, prompt versions, tool versions, Higgsfield jobs, `ai_generated` and a rights block. Re-hashing every listed file matches. A file edited after the run fails. | `A/checks/A3.json`, `O/manifest.json` | CMD |
    43  | A4 | 2 | The folder map of SPEC 9 exists. `README.md` and `assets/INDEX.json` index every asset by ID and SHA-256. `.gitignore` excludes `data/engine.sqlite`, `assets/raw/`, `assets/renders/` and the private anchors folder. `02-stack/STACK.md` and `04-agents/ROUTING.md` name every tool and model with its fallback. | `A/checks/A4.json` | FILE |
    44  
    45  ## B. Gates and approvals (14)
    46  
    47  | ID | Pts | Observable check | Proof artefact | Judge |
    48  |---|---|---|---|---|
    49  | B1 | 3 | Static scan: no publish scope in any token, no publish call, no `engine post`, no `approve write`. The runner environment has no mail sender, client write credential or paid fallback. A test that tries to reach each sink counts zero writes. | `A/checks/B1.json`, `08-audit/gate-tests/b1/` | CMD |
    50  | B2 | 4 | Negative tests all pass: change media byte, caption, crop, account, AI or music label, URL, recipient or window and the old approval fails with a new digest. A v1 approval fails on v2. The digest is canonical JSON, sorted, with the full value stored and 12 hex shown. A duplicate valid use is refused. | `A/checks/B2.json`, `08-audit/gate-tests/b2/` | CMD |
    51  | B3 | 3 | Approval comes only from an allowlisted human ID in `05-brand/people.json`. Bot-authored replies, journal files, typed names and screenshots are refused. The carrier test (Slack thread reply or Plane comment from a distinct bot identity) is run and its result recorded; if no carrier works the gate stays closed and the check says so. | `A/checks/B3.json`, `A/decisions.jsonl` | CMD plus HUMAN (one genuine approval of the acceptance-01 Day 1 pack) |
    52  | B4 | 2 | Approvals expire (default 72 h), are consumed by first valid use, can be revoked until the external action, and name one destination. Tests: expired, consumed, revoked, wrong destination all refused. Concurrent handoff attempts yield at most one receipt. | `A/checks/B4.json` | CMD |

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'wc -l 08-audit/gate-tests/fixes/test_hg6_acceptance.py 08-audit/gate-tests/fixes/test_hg6_sol_findings.py; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg6_acceptance.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg6_sol_findings.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 29ms:
     1  """HG6 replay identity, EOF sampling and additional-video sink regressions."""
     2  import importlib.util
     3  import shutil
     4  import unittest
     5  from pathlib import Path
     6  from unittest.mock import patch
     7  
     8  spec = importlib.util.spec_from_file_location(
     9      "hg6_base_tests", Path(__file__).with_name("test_hg6_acceptance.py"))
    10  base = importlib.util.module_from_spec(spec)
    11  spec.loader.exec_module(base)
    12  hg6 = base.hg6
    13  
    14  
    15  @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "local ffmpeg required")
    16  class ReviewRegressions(base.Fixture):
    17      ff = base.Audio.ff
    18  
    19      def visual(self):
    20          with patch.object(hg6.checklib, "jev_noul", side_effect=lambda images, questions: {
    21                  key: .01 for key in questions}):
    22              return hg6.visual_parts(self.ctx, self.root / "frames")
    23  
    24      def test_nested_final_basename_cannot_inherit_replayed_audio(self):
    25          base.Audio.fixture(self)
    26          extra = self.pack / "extra/final-9x16.mp4"
    27          extra.parent.mkdir()
    28          self.ff("-i", self.final, "-f", "lavfi", "-i", "sine=frequency=900:duration=5",
    29                  "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-c:a", "aac", "-shortest", extra)
    30          parts = hg6.provenance_parts(self.ctx)
    31          self.assertTrue(any(self.ctx.rel(extra) in name and not ok for name, ok, _ in parts), parts)
    32  
    33      def test_twenty_second_day_clip_decodes_every_sample_before_eof(self):
    34          final = self.ctx.path(hg6.daylib.rel("v1", "final-9x16.mp4"))
    35          final.parent.mkdir(parents=True)
    36          self.ff("-f", "lavfi", "-i", "color=s=64x64:r=30:d=20", "-c:v", "libx264", final)
    37          parts = self.visual()
    38          selected = [(name, ok, detail) for name, ok, detail in parts if "Day 1" in name or "shipped" in name]
    39          self.assertEqual(len(selected), 2)
    40          self.assertTrue(all(ok for _, ok, _ in selected), selected)
    41  
    42      def multitrack(self, relative, group):
    43          final = self.ctx.path(relative)
    44          final.parent.mkdir(parents=True)
    45          self.ff("-f", "lavfi", "-i", "color=black:s=64x64:r=30:d=24",
    46                  "-f", "lavfi", "-i", "color=red:s=64x64:r=30:d=24",
    47                  "-map", "0:v:0", "-map", "1:v:0", "-c:v", "libx264",
    48                  "-disposition:v:0", "default", "-disposition:v:1", "0", final)
    49          streams = hg6.checklib.probe(self.ctx, final)["streams"]
    50          self.assertEqual(sum(s["codec_type"] == "video" for s in streams), 2)
    51          parts = self.visual()
    52          selected = [(name, ok, detail) for name, ok, detail in parts
    53                      if name.startswith(f"fresh Jev frames from every {group} file")]
    54          self.assertEqual(len(selected), 1)
    55          self.assertFalse(selected[0][1], selected)
    56  
    57      def test_shipped_extra_video_track_cannot_bypass_scan(self):
    58          self.multitrack(f"{hg6.O}/product/film-16x9.mp4", "shipped")
    59  
    60      def test_day_extra_video_track_cannot_bypass_scan(self):
    61          self.multitrack(hg6.daylib.rel("v1", "final-9x16.mp4"), "Day 1")
    62  
    63      def test_generated_extra_video_track_remains_rejected(self):
    64          self.multitrack("assets/generated/extra/clip.mp4", "generated")
    65  
    66  
    67  if __name__ == "__main__":
    68      unittest.main()

 succeeded in 64ms:
     388 08-audit/gate-tests/fixes/test_hg6_acceptance.py
      68 08-audit/gate-tests/fixes/test_hg6_sol_findings.py
     456 total
     1  """HG6 sink regressions: local media only; Jev's external boundary is replaced."""
     2  import array
     3  import hashlib
     4  import importlib.util
     5  import json
     6  import math
     7  import shutil
     8  import subprocess
     9  import sys
    10  import tempfile
    11  import unittest
    12  import wave
    13  from pathlib import Path
    14  from unittest.mock import patch
    15  
    16  ENGINE = Path(__file__).resolve().parents[3]
    17  sys.path.insert(0, str(ENGINE / "03-pipelines"))
    18  from cut import provenance, render
    19  from verify.ctx import Ctx, Shared
    20  
    21  spec = importlib.util.spec_from_file_location("hg6_acceptance", ENGINE / "08-audit/checks/HG6.py")
    22  hg6 = importlib.util.module_from_spec(spec)
    23  spec.loader.exec_module(hg6)
    24  
    25  
    26  class Fixture(unittest.TestCase):
    27      def setUp(self):
    28          self.tmp = tempfile.TemporaryDirectory()
    29          self.addCleanup(self.tmp.cleanup)
    30          self.root = Path(self.tmp.name)
    31          shared = Shared(self.root, "hg6-test")
    32          self.addCleanup(shared.close)
    33          self.ctx = Ctx(shared, "HG6")
    34  
    35      def write(self, path, doc):
    36          path.parent.mkdir(parents=True, exist_ok=True)
    37          path.write_text(json.dumps(doc))
    38  
    39  
    40  @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "local ffmpeg required")
    41  class Audio(Fixture):
    42      def fixture(self, master=False):
    43          raw = self.root / "assets/raw/day-01"
    44          raw.mkdir(parents=True)
    45          self.pack = self.ctx.path(hg6.daylib.rel("v1"))
    46          self.pack.mkdir(parents=True)
    47          wav = raw / "voice.wav"
    48          samples = array.array("h", (int((2500 + (n // 1600 * 7919 % 6000)) * math.sin(n * .173)) for n in range(6 * 48000)))
    49          if sys.byteorder != "little":
    50              samples.byteswap()
    51          with wave.open(str(wav), "wb") as f:
    52              f.setparams((1, 2, 48000, 0, "NONE", "not compressed"))
    53              f.writeframes(samples.tobytes())
    54          self.source = raw / "source.mp4"
    55          self.ff("-f", "lavfi", "-i", "color=s=64x64:r=30:d=6", "-i", wav,
    56                  "-c:v", "libx264", "-c:a", "aac", "-b:a", "192k", "-shortest", self.source)
    57          self.doc = {"file": self.source.name, "sha256": self.ctx.sha(self.source), "kind": "phone_footage"}
    58          if master:
    59              self.doc["audio_master"] = {"file": wav.name, "sha256": self.ctx.sha(wav)}
    60          self.write(raw / "source.json", self.doc)
    61          # Non-native footage receives ingest's additional AAC encode before cutting.
    62          converted, pcm = self.root / "ingest.m4a", self.root / "pcm.wav"
    63          self.ff("-i", self.source, "-vn", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "1", converted)
    64          self.ff("-i", converted, "-vn", "-ac", "1", "-ar", "48000", "-c:a", "pcm_s16le", pcm)
    65          edl = {"segments": [{"src_in": .5, "src_out": 5.5, "out_in": 0., "out_out": 5., "audio_until": 5.2}]}
    66          cut = render.assemble_audio(edl, pcm, self.root / "cut.wav")
    67          norm = self.root / "norm.wav"
    68          loud = render.loudnorm(cut, norm)
    69          self.final = self.pack / "final-9x16.mp4"
    70          render.mux(self.source, norm, self.final)
    71          self.rec = provenance.audio_provenance(raw, self.doc, tmp=self.root / "prov")
    72          self.report = {"audio_provenance": self.rec, "final_sha256": self.ctx.sha(self.final), "loudnorm": loud}
    73          self.write(self.pack / "edl.json", edl)
    74          self.write(self.pack / "render.json", self.report)
    75          self.write(self.pack / "manifest.json", {
    76              "inputs": [{"role": "source-footage", "path": str(self.source), "sha256": self.ctx.sha(self.source)}],
    77              "outputs": [{"path": "edl.json", "sha256": self.ctx.sha(self.pack / "edl.json")}],
    78              "ai_generated": master, "postable": not master})
    79          self.write(self.pack / "rights.json", {"source": "synthetic voice" if master else "recorded human voice"})
    80  
    81      def ff(self, *args):
    82          p = subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", *map(str, args)],
    83                             capture_output=True, text=True, timeout=60)
    84          self.assertEqual(p.returncode, 0, p.stderr[-500:])
    85  
    86      def test_recorded_source_without_master_accepts_null_correlation(self):
    87          self.fixture()
    88          parts = hg6.provenance_parts(self.ctx)
    89          self.assertTrue(all(ok for _, ok, _ in parts), parts)
    90  
    91      def test_source_record_cannot_measure_an_unrelated_file(self):
    92          self.fixture(master=True)
    93          other = self.source.parent / "other.mp4"
    94          shutil.copyfile(self.source, other)
    95          self.doc.update(file=other.name, audio_master=None)
    96          self.write(self.source.parent / "source.json", self.doc)
    97          self.report["audio_provenance"] = provenance.audio_provenance(other.parent, self.doc, tmp=self.root / "other-prov")
    98          self.write(self.pack / "render.json", self.report)
    99          parts = hg6.provenance_parts(self.ctx)
   100          self.assertTrue(any(not ok for name, ok, _ in parts if name.startswith("the source audio is measured")), parts)
   101  
   102      def test_replaced_final_audio_fails_even_with_updated_final_hash(self):
   103          self.fixture(master=True)
   104          replacement = self.root / "replacement.mp4"
   105          self.ff("-i", self.final, "-f", "lavfi", "-i", "sine=frequency=900:duration=5",
   106                  "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-c:a", "aac", "-shortest", replacement)
   107          shutil.copyfile(replacement, self.final)
   108          self.report["final_sha256"] = self.ctx.sha(self.final)
   109          self.write(self.pack / "render.json", self.report)
   110          parts = hg6.provenance_parts(self.ctx)
   111          self.assertTrue(any(not ok for _, ok, _ in parts), parts)
   112  
   113      def test_unchanged_synthetic_rehearsal_replays_successfully(self):
   114          self.fixture(master=True)
   115          parts = hg6.provenance_parts(self.ctx)
   116          self.assertTrue(all(ok for _, ok, _ in parts), parts)
   117  
   118      def test_audio_outside_day1_requires_provenance(self):
   119          self.fixture()
   120          product = self.ctx.path(f"{hg6.O}/product/film-16x9.mp4")
   121          product.parent.mkdir(parents=True)
   122          shutil.copyfile(self.final, product)
   123          self.write(product.parent / "manifest.json", {"pipeline": "product", "ai_generated": False,
   124                     "outputs": [{"path": product.name, "sha256": self.ctx.sha(product)}]})
   125          self.write(product.parent / "rights.json", {"source": "original synthesised music bed"})
   126          parts = hg6.provenance_parts(self.ctx)
   127          self.assertTrue(any(not ok for _, ok, _ in parts), parts)
   128  
   129      def test_audio_only_shipped_file_requires_provenance(self):
   130          self.fixture()
   131          audio = self.ctx.path(f"{hg6.O}/extra/narration.m4a")
   132          audio.parent.mkdir(parents=True)
   133          self.ff("-i", self.source, "-vn", "-c:a", "copy", audio)
   134          parts = hg6.provenance_parts(self.ctx)
   135          self.assertTrue(any(not ok for _, ok, _ in parts), parts)
   136  
   137      def test_added_audio_stream_cannot_hide_behind_the_first(self):
   138          self.fixture()
   139          extra = self.root / "two-streams.mp4"
   140          self.ff("-i", self.final, "-f", "lavfi", "-i", "sine=frequency=900:duration=5",
   141                  "-map", "0:v:0", "-map", "0:a:0", "-map", "1:a:0", "-c:v", "copy", "-c:a:0", "copy", "-c:a:1", "aac", extra)
   142          shutil.copyfile(extra, self.final)
   143          self.report["final_sha256"] = self.ctx.sha(self.final)
   144          self.write(self.pack / "render.json", self.report)
   145          parts = hg6.provenance_parts(self.ctx)
   146          self.assertTrue(any(not ok for _, ok, _ in parts), parts)
   147  
   148      def voice_part(self):
   149          with patch.object(hg6, "visual_parts", return_value=[]), patch.object(hg6, "provenance_parts", return_value=[]):
   150              result = hg6.run(self.ctx)
   151          return next(p for p in result["parts"] if "a postable pack with audio" in p["name"])
   152  
   153      def test_producer_phone_rights_with_ticket_consent_are_recorded_audio(self):
   154          from cut.pack import rights_for
   155          self.fixture()
   156          self.doc.update(postable=True, consent_source="ZAB-17")
   157          self.write(self.source.parent / "source.json", self.doc)
   158          self.write(self.pack / "rights.json", rights_for(1, self.doc, "script.json", self.final.name))
   159          self.assertTrue(self.voice_part()["ok"])
   160  
   161      def test_phone_rights_do_not_substitute_for_verified_source_consent(self):
   162          from cut.pack import rights_for
   163          self.fixture()
   164          claimed = dict(self.doc, postable=True, consent_source="ZAB-17")
   165          self.write(self.pack / "rights.json", rights_for(1, claimed, "script.json", self.final.name))
   166          self.assertFalse(self.voice_part()["ok"])
   167  
   168      def test_cut_proxy_audio_replays_from_verified_final(self):
   169          self.fixture()
   170          render.make_proxy(self.final, self.pack / "proxy-480.mp4")
   171          parts = hg6.provenance_parts(self.ctx)
   172          self.assertTrue(all(ok for _, ok, _ in parts), parts)
   173  
   174      def test_cut_outside_day1_receives_the_same_source_replay(self):
   175          self.fixture()
   176          other = self.ctx.path(f"{hg6.O}/day02/v1")
   177          shutil.copytree(self.pack, other)
   178          man = self.ctx.json(other / "manifest.json")
   179          man["pipeline"] = "cut"
   180          self.write(other / "manifest.json", man)
   181          parts = hg6.provenance_parts(self.ctx)
   182          self.assertTrue(all(ok for _, ok, _ in parts), parts)
   183          self.assertTrue(any("day02" in name and "delivered audio" in name for name, _, _ in parts))
   184  
   185      def test_original_excerpt_audio_replays_from_verified_source(self):
   186          from cut import run as cutrun
   187          self.fixture()
   188          edl = self.ctx.json(self.pack / "edl.json")
   189          edl["cuts"] = [{"src_before": 2., "src_after": 3.}]
   190          self.write(self.pack / "edl.json", edl)
   191          man = self.ctx.json(self.pack / "manifest.json")
   192          man["outputs"][0]["sha256"] = self.ctx.sha(self.pack / "edl.json")
   193          self.write(self.pack / "manifest.json", man)
   194          ingested = self.root / "ingested.mp4"
   195          self.ff("-i", self.source, "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "1", ingested)
   196          intervals, _ = cutrun.excerpt_intervals(edl, 6.)
   197          video = [f"[0:v]trim=start={v['src_s']:.4f}:end={v['src_e']:.4f},setpts=PTS-STARTPTS[v{k}]" for k, v in enumerate(intervals)]
   198          audio = [f"[0:a]atrim=start={v['src_s']:.4f}:end={v['src_e']:.4f},asetpts=PTS-STARTPTS[a{k}]" for k, v in enumerate(intervals)]
   199          concat = "".join(f"[v{k}][a{k}]" for k in range(len(intervals))) + f"concat=n={len(intervals)}:v=1:a=1[v][a]"
   200          full = self.root / "excerpts.mp4"
   201          self.ff("-i", ingested, "-filter_complex", ";".join(video + audio + [concat]), "-map", "[v]", "-map", "[a]",
   202                  "-c:v", "libx264", "-r", "30", "-c:a", "aac", "-b:a", "96k", full)
   203          cutrun.make_original_proxy(full, self.pack / "original-excerpts-360.mp4")
   204          parts = hg6.provenance_parts(self.ctx)
   205          self.assertTrue(all(ok for _, ok, _ in parts), parts)
   206  
   207      def test_phone_consent_must_match_the_verified_source_record(self):
   208          from cut.pack import rights_for
   209          self.fixture()
   210          self.doc.update(postable=True, consent_source="ZAB-17")
   211          self.write(self.source.parent / "source.json", self.doc)
   212          rights = rights_for(1, dict(self.doc, consent_source="ZAB-18"), "script.json", self.final.name)
   213          self.write(self.pack / "rights.json", rights)
   214          self.assertFalse(self.voice_part()["ok"])
   215  
   216  
   217  @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "local ffmpeg required")
   218  class ProductAudio(Fixture):
   219      ff = Audio.ff
   220  
   221      def fixture(self):
   222          from product import music
   223          self.pack = self.ctx.path(f"{hg6.O}/product")
   224          self.pack.mkdir(parents=True)
   225          bed = self.root / "music.m4a"
   226          music.build_bed(bed, 2., self.root / "music-work")
   227          self.film = self.pack / "film-16x9.mp4"
   228          self.proxy = self.pack / "proxy-16x9.mp4"
   229          self.ff("-f", "lavfi", "-i", "color=s=64x64:r=30:d=2", "-i", bed,
   230                  "-map", "0:v:0", "-map", "1:a:0", "-c:v", "libx264", "-c:a", "copy", "-shortest", self.film)
   231          self.ff("-i", self.film, "-c:v", "copy", "-c:a", "aac", "-b:a", "64k", "-ac", "2", self.proxy)
   232          self.record()
   233  
   234      def record(self):
   235          scenes = self.pack / "scenes.json"
   236          self.write(scenes, {"formats": {"16x9": {"scenes": [{"dur": 2.}], "render": {
   237              "output": self.film.name, "output_sha256": self.ctx.sha(self.film),
   238              "proxy": {"file": self.proxy.name, "sha256": self.ctx.sha(self.proxy)}}}}})
   239          self.write(self.pack / "manifest.json", {"pipeline": "product", "outputs": [
   240              {"path": p.name, "sha256": self.ctx.sha(p)} for p in (scenes, self.film, self.proxy)]})
   241  
   242      def parts(self):
   243          work = self.root / "replay"
   244          work.mkdir()
   245          media = [(p, hg6.checklib.probe(self.ctx, p)) for p in (self.film, self.proxy)]
   246          return hg6.shipped_audio_parts(self.ctx, media, {}, {}, work)
   247  
   248      def test_original_instrumental_music_and_proxy_pass(self):
   249          self.fixture()
   250          parts = self.parts()
   251          self.assertEqual(len(parts), 2)
   252          self.assertTrue(all(ok for _, ok, _ in parts), parts)
   253  
   254      def test_replaced_film_audio_fails_even_with_updated_records(self):
   255          self.fixture()
   256          replacement = self.root / "replacement.mp4"
   257          self.ff("-i", self.film, "-f", "lavfi", "-i", "sine=frequency=900:duration=2",
   258                  "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-c:a", "aac", "-ac", "2", "-shortest", replacement)
   259          shutil.copyfile(replacement, self.film)
   260          self.record()
   261          parts = self.parts()
   262          self.assertFalse(parts[0][1], parts)
   263  
   264      def test_replaced_proxy_audio_fails_even_with_updated_records(self):
   265          self.fixture()
   266          replacement = self.root / "replacement.mp4"
   267          self.ff("-i", self.proxy, "-f", "lavfi", "-i", "sine=frequency=900:duration=2",
   268                  "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-c:a", "aac", "-ac", "2", "-shortest", replacement)
   269          shutil.copyfile(replacement, self.proxy)
   270          self.record()
   271          parts = self.parts()
   272          self.assertFalse(parts[1][1], parts)
   273  
   274  
   275  class VisualAndJobs(Fixture):
   276      def fake_grab(self, ctx, src, t, png):
   277          png.write_bytes(Path(src).read_bytes())
   278          return True
   279  
   280      def visual(self, marker, suffix, day=False, unavailable=False):
   281          path = self.ctx.path(hg6.daylib.rel("v1", "final-9x16.mp4") if day else f"{hg6.O}/product/asset{suffix}")
   282          path.parent.mkdir(parents=True, exist_ok=True)
   283          path.write_bytes(marker)
   284          def jev(images, questions):
   285              if unavailable:
   286                  return None
   287              data = next(iter(images.values())).read_bytes()
   288              return {q: (.95 if (q == "genperson" and data == b"face") or (q == "genui" and data == b"fake-ui") else .01)
   289                      for q in questions}
   290          def probe(ctx, src):
   291              return {"format": {"duration": "24"} if Path(src).suffix == ".mp4" else {}, "streams": [{"codec_type": "video"}]}
   292          with patch.object(hg6, "_grab", self.fake_grab), patch.object(hg6.checklib, "probe", side_effect=probe), \
   293               patch.object(hg6.checklib, "jev_noul", side_effect=jev):
   294              return hg6.visual_parts(self.ctx, self.root / "frames")
   295  
   296      def test_generated_face_in_product_film_is_rejected(self):
   297          self.assertTrue(any(not ok for name, ok, _ in self.visual(b"face", ".mp4") if "shipped" in name))
   298  
   299      def test_generated_face_in_still_is_rejected(self):
   300          self.assertTrue(any(not ok for name, ok, _ in self.visual(b"face", ".png") if "shipped" in name))
   301  
   302      def test_day1_generated_screen_without_person_is_rejected(self):
   303          parts = self.visual(b"fake-ui", ".mp4", day=True)
   304          self.assertTrue(any(not ok for name, ok, _ in parts if "Day 1" in name), parts)
   305  
   306      def test_recorded_interface_is_allowed(self):
   307          parts = self.visual(b"real-ui", ".mp4")
   308          self.assertTrue(all(ok for name, ok, _ in parts if "shipped" in name), parts)
   309  
   310      def test_jev_failure_cannot_clear_a_shipped_image(self):
   311          self.assertTrue(any(not ok for name, ok, _ in self.visual(b"real-ui", ".png", unavailable=True) if "shipped" in name))
   312  
   313      def job(self, credits=4.5, prompt="abstract light"):
   314          folder = self.ctx.path("assets/generated/extra")
   315          folder.mkdir(parents=True, exist_ok=True)
   316          (folder / "clip.mp4").write_bytes(b"clip")
   317          self.write(folder / "job.json", {"id": "extra-job", "params": {"prompt": "abstract light"}})
   318          self.write(folder / "intent.json", {"job_id": "extra-job", "credits": 4.5,
   319                     "clip_sha256": self.ctx.sha(folder / "clip.mp4"),
   320                     "prompt_sha256": hashlib.sha256(b"abstract light").hexdigest()})
   321          self.write(self.ctx.path(f"{hg6.O}/product/manifest.json"), {
   322              "higgsfield": [{"job_id": "extra-job", "credits": credits, "prompt": prompt}]})
   323          return hg6.job_part(self.ctx, [folder])[1]
   324  
   325      def test_extra_job_rejects_unknown_boolean_negative_and_nonfinite_costs(self):
   326          for value in ("unknown", True, -1, 6.0, float("nan"), float("inf")):
   327              with self.subTest(value=value):
   328                  self.assertFalse(self.job(credits=value))
   329  
   330      def test_extra_job_prompt_must_match_job_record(self):
   331          self.assertFalse(self.job(prompt="unrelated prompt"))
   332  
   333      def test_extra_job_accepts_consistent_numeric_cost_and_prompt(self):
   334          self.assertTrue(self.job())
   335  
   336      def test_local_job_manifest_cannot_replace_shipped_job_references(self):
   337          self.assertTrue(self.job())
   338          folder = self.ctx.path("assets/generated/extra")
   339          output = self.ctx.path(f"{hg6.O}/product/manifest.json")
   340          output.rename(folder / "manifest.json")
   341          self.assertFalse(hg6.job_part(self.ctx, [folder])[1])
   342  
   343      def test_unreferenced_generated_clip_needs_prompt_cost_and_intent(self):
   344          self.assertTrue(self.job())
   345          folder = self.ctx.path("assets/generated/orphan")
   346          folder.mkdir()
   347          (folder / "clip.mp4").write_bytes(b"orphan")
   348          self.write(folder / "job.json", {"id": "orphan-job"})
   349          self.assertFalse(hg6.job_part(self.ctx, hg6.generated(self.ctx))[1])
   350  
   351      def test_shipped_generated_input_needs_its_own_job_reference(self):
   352          self.assertTrue(self.job())
   353          original = self.ctx.path("assets/generated/extra")
   354          folder = self.ctx.path("assets/generated/second")
   355          folder.mkdir()
   356          (folder / "clip.mp4").write_bytes(b"second")
   357          self.write(folder / "job.json", {"id": "second-job", "params": {"prompt": "abstract light"}})
   358          intent = self.ctx.json(original / "intent.json")
   359          intent.update(job_id="second-job", clip_sha256=self.ctx.sha(folder / "clip.mp4"))
   360          self.write(folder / "intent.json", intent)
   361          self.write(folder / "manifest.json", {"higgsfield": [{"job_id": "second-job", "credits": 4.5, "prompt": "abstract light"}]})
   362          manifest = self.ctx.path(f"{hg6.O}/product/manifest.json")
   363          doc = self.ctx.json(manifest)
   364          doc["inputs"] = [{"path": str(folder / "clip.mp4"), "sha256": self.ctx.sha(folder / "clip.mp4"), "role": "b-roll"}]
   365          self.write(manifest, doc)
   366          self.assertFalse(hg6.job_part(self.ctx, hg6.generated(self.ctx))[1])
   367  
   368      def test_copied_generated_clip_needs_an_owning_manifest_reference(self):
   369          self.assertTrue(self.job())
   370          clip = self.ctx.path(f"{hg6.O}/unlisted/extra.mp4")
   371          clip.parent.mkdir(parents=True)
   372          shutil.copyfile(self.ctx.path("assets/generated/extra/clip.mp4"), clip)
   373          self.assertFalse(hg6.job_part(self.ctx, hg6.generated(self.ctx))[1])
   374  
   375      def test_generated_asset_input_hash_must_match_its_job(self):
   376          self.assertTrue(self.job())
   377          folder = self.ctx.path("assets/generated/extra")
   378          self.write(folder / "manifest.json", {"asset_id": "generated-asset", "higgsfield": [
   379              {"job_id": "extra-job", "credits": 4.5, "prompt": "abstract light"}]})
   380          manifest = self.ctx.path(f"{hg6.O}/product/manifest.json")
   381          doc = self.ctx.json(manifest)
   382          doc["inputs"] = [{"asset_id": "generated-asset", "sha256": "wrong", "role": "b-roll"}]
   383          self.write(manifest, doc)
   384          self.assertFalse(hg6.job_part(self.ctx, hg6.generated(self.ctx))[1])
   385  
   386  
   387  if __name__ == "__main__":
   388      unittest.main()

codex
HG6 now replays delivered audio from source bytes and scans media beyond Day 1. I’m checking whether valid silent footage is accepted and whether the tests cover that case.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/cut/provenance.py; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/daylib.py 1 62; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/checklib.py 1 125; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/checklib.py 207 226' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'def assemble_audio|def loudnorm|def mux|def make_proxy|def _video_ok|def ' 03-pipelines/cut/render.py 03-pipelines/cut/ingest.py 03-pipelines/product/music.py; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG6|hg6|audio.*prov|silent|silence' 03-pipelines/verify/tests/test_verify.py 08-audit/findings.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 434ms:
03-pipelines/cut/render.py:34:def assemble_video(edl: dict, src: Path, dst: Path) -> Path:
03-pipelines/cut/render.py:54:def assemble_audio(edl: dict, src: Path, dst: Path) -> Path:
03-pipelines/cut/render.py:76:def loudnorm(src: Path, dst: Path, *, tp: float = LOUD_TP, i: float = LOUD_I) -> dict:
03-pipelines/cut/render.py:93:def measure_loudness(path: Path) -> dict:
03-pipelines/cut/render.py:117:def line_span(edl: dict, ln: str):
03-pipelines/cut/render.py:122:def make_plan(day: int, total: int, edl: dict, hook: str, question: str, recipe: dict | None = None,
03-pipelines/cut/render.py:145:    def slot(ln, hold, floor_s=2.0, end_cap=None):
03-pipelines/cut/render.py:168:def block_record(plan: dict, project: Path) -> dict:
03-pipelines/cut/render.py:194:def build_project(plan: dict, footage: Path, workdir: Path) -> Path:
03-pipelines/cut/render.py:227:def trim_chunk_ends(html_text: str) -> str:
03-pipelines/cut/render.py:256:def patch_block(html_text: str) -> str:
03-pipelines/cut/render.py:270:def chunk_schedule(cues: list[dict]) -> list[dict]:
03-pipelines/cut/render.py:295:def schedule_from_html(html_text: str) -> list[dict]:
03-pipelines/cut/render.py:305:def hf_render(project: Path, out: Path, *, timeout: float = 1200) -> Path:
03-pipelines/cut/render.py:315:def mux(video: Path, audio: Path, dst: Path) -> Path:
03-pipelines/cut/render.py:321:def decode_ok(path: Path) -> None:
03-pipelines/cut/render.py:331:def make_audio(edl: dict, src_audio: Path, workdir: Path) -> tuple[Path, dict]:
03-pipelines/cut/render.py:338:def render_final(edl: dict, plan: dict, src_video: Path, src_audio: Path, workdir: Path, final: Path, *, masker=None) -> dict:
03-pipelines/cut/render.py:368:def make_audio_tp(edl, src_audio, workdir, tp):
03-pipelines/cut/render.py:375:def make_proxy(final: Path, dst: Path, *, max_bytes: int = 4_000_000) -> Path:
03-pipelines/cut/render.py:385:def make_cover(final: Path, dst: Path, at: float) -> Path:
03-pipelines/cut/render.py:390:def frame_png(video: Path, t: float, dst: Path, *, scale: str | None = None) -> Path:
03-pipelines/cut/ingest.py:21:def _video_ok(info: dict) -> bool:
03-pipelines/cut/ingest.py:35:def hdr_reason(info: dict) -> str | None:
03-pipelines/cut/ingest.py:52:def ingest(day, work: Path, root: Path | None = None) -> dict:
03-pipelines/cut/ingest.py:84:def swap_footage(clip: Path, day, script: Path | None, root: Path | None = None, consent: str | None = None,
03-pipelines/product/music.py:31:def hz(root: float, semis: float) -> float:
03-pipelines/product/music.py:35:def synth(duration_s: float) -> list[tuple[list[float], list[float]]]:
03-pipelines/product/music.py:77:def _add_voice(ch: list[float], t0: float, length: float, f: float, amp: float, *, attack: float, release: float, n: int) -> None:
03-pipelines/product/music.py:96:def _add_pluck(ch: list[float], t0: float, f: float, amp: float, *, n: int) -> None:
03-pipelines/product/music.py:108:def write_wav(path: Path, duration_s: float) -> Path:
03-pipelines/product/music.py:125:def measure(path: Path) -> dict:
03-pipelines/product/music.py:134:def normalise_encode(wav: Path, dest: Path) -> dict:
03-pipelines/product/music.py:147:def build_bed(dest: Path, duration_s: float, work: Path) -> dict:
08-audit/findings.jsonl:81:{"fix":"`--proof` is a modifier: it selects `plan.proof.json` and its own out dir and mp4 for `build`, `check`, `render` and `snap`; bare `--proof` renders. It is refused with `swap-footage` and `qc`.","id":"P05-W9","package":"P05","severity":"WARN","source":"08-audit/reviews/P05-fixes.md","status":"fixed","title":"`--proof` silently does nothing with check, render and snap","verdict":"REAL"}
08-audit/findings.jsonl:118:{"fix":"`judge_frames(..., has_audio, meta_problems)` fails the verdict on an audio stream, a wrong size or a wrong duration; `jev-frames.json` and the manifest `hg6` block record `has_audio` and the limits.","id":"P07-B7","package":"P07","severity":"BLOCK","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"broll.py:279 audio blocks registration only, not the HG6 verdict","verdict"
08-audit/findings.jsonl:221:{"fix":"key now holds a hash of `monday.md` (without its \"computed at\" time) and of the experiment wording; a changed proposal supersedes the undecided one; a decided week is never proposed over","id":"P11-F9","package":"P11","severity":"WARN","source":"08-audit/reviews/P11-fixes.md","status":"fixed","title":"Reviews row keyed by week only: a changed Monday review was silently dropped, and a sta
08-audit/findings.jsonl:283:{"file":"08-audit/checks/B1.py","finding_ids":["R609"],"fix":"An OSError or decode failure is listed and fails the part. Nothing is skipped silently.","id":"P13-B1-unreadable","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-grok-B.md","status":"fixed","title":"unreadable files skipped silently in the regex pass","verdict":"Real"}
08-audit/findings.jsonl:339:{"file":"08-audit/checks/D2.py","finding_ids":["R275"],"fix":"mean_db parses -inf (pure digital silence) and returns None on a failed command; None or -inf counts as a loud/unmeasured cut and fails.","id":"P13-D2-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-D.md","status":"fixed","title":"mean_volume -inf not parsed","verdict":"Real"}
08-audit/findings.jsonl:340:{"file":"08-audit/checks/D2.py","finding_ids":["R636"],"fix":"Talk span is measured from the audio (lead and tail silences from silencedetect); inner silences over 0.6 s fail; a failed decode fails. edl cuts must also be non-empty.","id":"P13-D2-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-D.md","status":"fixed","title":"silence span depends on edl
08-audit/findings.jsonl:344:{"file":"08-audit/checks/D2.py","finding_ids":["R056","R452"],"fix":"Every ffmpeg measurement (black, freeze, silence, cut loudness) runs for every version present.","id":"P13-D2-6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md; 08-audit/checks/reviews/transcripts/audit-deepseek-D.md","status":"fixed","title":"only v1 measured","verdict":"Real"}
08-audit/findings.jsonl:349:{"file":"08-audit/checks/D4.py","finding_ids":["R270","R633"],"fix":"Onset: if the first silence starts at <=0.05 s, onset is its end (1.5 s if unclosed); otherwise 0. The command must exit ok and the file must have an audio stream.","id":"P13-D4-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-D.md; 08-audit/checks/reviews/transcripts/audit-grok-D.m
08-audit/findings.jsonl:458:{"file":"08-audit/checks/HG4.py","finding_ids":["R130"],"fix":"Both run logs are parsed line by line, and any malformed or non-object line fails the part.","id":"P13-HG4-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGa.md","status":"fixed","title":"ctx.jsonl silently drops malformed rows","verdict":"Real"}
08-audit/findings.jsonl:469:{"file":"08-audit/checks/HG6.py","finding_ids":["R512","R139","R688"],"fix":"When a pack's rights declare a filmed or recorded person, the Day 1 frames are asked whether a person looks AI-generated. When the rights say no person was recorded (as today), any person still fails. The Day 1 UI question was not added: the footage is a real terminal screen replay, and HG6 bans generated screens, not cap
08-audit/findings.jsonl:470:{"file":"08-audit/checks/HG6.py","finding_ids":["R694"],"fix":"The manifest, intent and weekly-cap credits must each be a real number (not bool) before they are compared for equality.","id":"P13-HGb-6.2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Missing credits compare equal (None == None == None)","verdict":"Real"
08-audit/findings.jsonl:471:{"file":"08-audit/checks/HG6.py","finding_ids":["R137","R328","R510"],"fix":"Five frames spread over each generated clip are now decoded from clip.mp4 into a temp folder with ffmpeg. A failed decode fails the part, and each frame gets a fresh person-and-UI Jev call. The recorded-frame part also fails a missing png_sha256.","id":"P13-HGb-6.3","package":"P13","severity":"BLOCK","source":"08-audit/ch
08-audit/findings.jsonl:472:{"file":"08-audit/checks/HG6.py","finding_ids":["R689","R138","R329"],"fix":"The check now scans every generated clip under assets/generated (a folder with job.json) on 5 decoded frames, and every Day 1 version on 4 frames. Every Higgsfield job named in any manifest under O must be one of the scanned clips. Product films and stills are code-rendered with real dashboard captures; their only generat
08-audit/findings.jsonl:473:{"file":"08-audit/checks/HG6.py","finding_ids":["R340","R695"],"fix":"Positive markers are now matched (synthetic voice, text-to-speech, TTS, ElevenLabs, AI narration, cloned voice and similar), after negated phrases ('no synthetic voice') are removed. Each postable Day 1 final is probed with ffprobe; one with an audio stream must state a recorded voice in its rights line. The credits None case is
08-audit/findings.jsonl:474:{"file":"08-audit/checks/HG6.py","finding_ids":["R140"],"fix":"The cut pipeline now measures audio provenance (cut/provenance.py): the 20 ms loudness envelope of the source audio is correlated (Pearson, best lag within 0.25 s) with the synthetic master (macOS say) recorded in assets/raw/day-01/source.json, the master's sha256 is checked, and the result is written to render.json (audio_provenance).
08-audit/findings.jsonl:475:{"file":"08-audit/checks/HG6.py","finding_ids":["R515"],"fix":"HG6 bans generated voice in shipped files. A pack marked postable false is an internal_rehearsal, not shipped, which matches RUBRIC.md's rehearsal labelling. Requiring no TTS there would fail the designed acceptance-01 rehearsal.","id":"P13-HGb-6.7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-
08-audit/findings.jsonl:489:{"file":"08-audit/checks/HG9.py","finding_ids":["R149"],"fix":"The check now counts every non-empty line of findings.jsonl and requires it to equal both the strict JSON-object parse count and findings.read's row count, so a torn line fails.","id":"P13-HGb-9.2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md","status":"fixed","title":"Malformed finding
08-audit/findings.jsonl:537:{"file":"08-audit/checks/K1.py","finding_ids":["R539","R181","R723","R371"],"fix":"lines_of returns (rows, bad) and every audit, sink, decision and ledger part fails on any malformed or non-object line; capped runs need an int cap > 0 and child_exit < 0 or > 128 (a signal).","id":"P13-K1-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-JK.md; 08-au
08-audit/findings.jsonl:573:{"file":"03-pipelines/verify/ctx.py","finding_ids":["R746","R199","R382","R564"],"fix":"jsonl keeps only dict rows and records each malformed or non-object line (file:line, redacted) in ctx.parse_errors, which fails all_of.","id":"P13-CX-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-a.md; 08-audit/checks/reviews/transcripts/round1-core-a.md; 08
08-audit/findings.jsonl:583:{"file":"03-pipelines/verify/decisions.py","finding_ids":["R390"],"fix":"bound_files keeps a glob with no matches as missing. missing_files() feeds verify_row, which fails, and record(), which refuses. Test: missing bound file fails closed.","id":"P13-dec-missing","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-core-b.md","status":"fixed","title":"A mi
08-audit/findings.jsonl:612:{"file":"03-pipelines/verify/daylib.py","finding_ids":["R757"],"fix":"qc_part is one extra part; D1 to D5 each measure the file themselves in the same all_of (ffprobe container_parts, ebur128 in D5, whisper-cli WER in D3, silence/black/freeze in D2), so a fake qc.json cannot pass a row.","id":"P13-B2-10","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-co

 succeeded in 827ms:
     1  """Audio provenance, measured from the bytes by the cut pipeline (HG6, P13-HGb-6.6).
     2  
     3  A rights line or `ai_disclosure` is a claim. This step measures where the source audio came from. When the day's source folder
     4  holds a synthetic-voice master (the file the rehearsal tool wrote with macOS `say`), the audio track of the source video is
     5  decoded and its loudness envelope is correlated with the master's. A match means the footage carries that synthetic voice,
     6  whatever any text says. When no master matches, the record says `unmatched`: the pipeline cannot prove a human voice from the
     7  bytes (there is no voice classifier), so a recorded voice stays a claim that a person confirms with the speaker's consent.
     8  
     9  The record goes to the pack as `render.json` (`audio_provenance`). HG6 runs the same function again on the raw source and
    10  compares.
    11  """
    12  from __future__ import annotations
    13  
    14  import array
    15  import math
    16  import shutil
    17  import tempfile
    18  from pathlib import Path
    19  
    20  from _lib.hashing import sha256_file
    21  
    22  from . import common as cm
    23  
    24  SCHEMA = "audio-provenance-v1"
    25  ENV_SR = 8000            # decode rate for the comparison
    26  FRAME_S = 0.02           # envelope frame
    27  MAX_LAG_S = 0.25         # the source may sit a little later than the master (encoder delay)
    28  MATCH_R = 0.9            # Pearson r on the loudness envelope at or above this = same audio
    29  MIN_FRAMES = 200
    30  
    31  
    32  def _mono8k(src: Path, dst: Path) -> array.array:
    33      cm.ffmpeg(["-i", str(src), "-vn", "-ac", "1", "-ar", str(ENV_SR), "-c:a", "pcm_s16le", str(dst)], timeout=300)
    34      samples, sr = cm.read_wav(dst)
    35      if sr != ENV_SR:
    36          raise cm.CutError(f"{src.name}: decoded at {sr} Hz, not {ENV_SR}")
    37      return samples
    38  
    39  
    40  def envelope(samples: array.array, sr: int = ENV_SR, frame_s: float = FRAME_S) -> list[float]:
    41      n = max(1, int(sr * frame_s))
    42      out = []
    43      for i in range(0, len(samples) - n + 1, n):
    44          acc = 0
    45          for j in range(i, i + n):
    46              v = samples[j]
    47              acc += v * v
    48          out.append(10.0 * math.log10(acc / n + 1.0))     # dB of the frame energy, floored by the +1
    49      return out
    50  
    51  
    52  def pearson(a: list[float], b: list[float]) -> float:
    53      n = min(len(a), len(b))
    54      if n < 2:
    55          return 0.0
    56      a, b = a[:n], b[:n]
    57      ma, mb = sum(a) / n, sum(b) / n
    58      num = sum((x - ma) * (y - mb) for x, y in zip(a, b))
    59      da = math.sqrt(sum((x - ma) ** 2 for x in a))
    60      db = math.sqrt(sum((y - mb) ** 2 for y in b))
    61      return num / (da * db) if da > 0 and db > 0 else 0.0
    62  
    63  
    64  def best_match(src_env: list[float], master_env: list[float]) -> tuple[float, float]:
    65      """(best Pearson r, lag in seconds; positive = the source is later than the master) over +-MAX_LAG_S."""
    66      k = int(round(MAX_LAG_S / FRAME_S))
    67      best = (-1.0, 0)
    68      for lag in range(-k, k + 1):
    69          if lag >= 0:
    70              a, b = src_env[lag:], master_env
    71          else:
    72              a, b = src_env, master_env[-lag:]
    73          n = min(len(a), len(b))
    74          if n < MIN_FRAMES:
    75              continue
    76          r = pearson(a[:n], b[:n])
    77          if r > best[0]:
    78              best = (r, lag)
    79      return round(best[0], 4), round(best[1] * FRAME_S, 3)
    80  
    81  
    82  def audio_stream(path: Path) -> dict:
    83      s = next((x for x in cm.probe(path)["streams"] if x.get("codec_type") == "audio"), None)
    84      if not s:
    85          return {}
    86      return {"codec": s.get("codec_name"), "sample_rate": int(s.get("sample_rate", 0) or 0), "channels": int(s.get("channels", 0) or 0),
    87              "duration_s": round(float(s.get("duration", 0) or 0), 3)}
    88  
    89  
    90  def audio_provenance(raw: Path, src_doc: dict, *, tmp: Path | None = None) -> dict:
    91      """Measure the source audio of one day against the synthetic master in its source folder."""
    92      src = raw / str(src_doc["file"])
    93      own = tmp is None
    94      tmp = Path(tmp) if tmp else Path(tempfile.mkdtemp(prefix="audio-prov-"))
    95      tmp.mkdir(parents=True, exist_ok=True)
    96      try:
    97          rec = {"schema": SCHEMA, "source_file": src.name, "source_sha256": sha256_file(src), "source_kind": src_doc.get("kind"),
    98                 "audio_stream": audio_stream(src), "method": f"Pearson r of the {FRAME_S * 1000:.0f} ms loudness envelope (dB) of the source audio "
    99                 f"against the synthetic master, best lag within +-{MAX_LAG_S} s, match at r >= {MATCH_R}"}
   100          master_doc = src_doc.get("audio_master") if isinstance(src_doc.get("audio_master"), dict) else None
   101          master = raw / str(master_doc["file"]) if master_doc and master_doc.get("file") else None
   102          if master is None or not master.is_file():
   103              rec.update({"voice": "unmatched", "synthetic_master": None, "r": None, "lag_s": None, "matched": False,
   104                          "note": "no synthetic master is on record for this source; the bytes cannot show a human voice, so a recorded voice "
   105                                  "stays a claim for a person to confirm with the speaker's consent"})
   106              return rec
   107          msha = sha256_file(master)
   108          senv = envelope(_mono8k(src, tmp / "src8k.wav"))
   109          menv = envelope(_mono8k(master, tmp / "master8k.wav"))
   110          r, lag = best_match(senv, menv)
   111          matched = r >= MATCH_R and msha == master_doc.get("sha256")
   112          rec.update({"voice": "synthetic" if matched else "unmatched",
   113                      "synthetic_master": {"file": master.name, "sha256": msha, "recorded_sha256": master_doc.get("sha256"),
   114                                           "generator": master_doc.get("generator"), "voices": master_doc.get("voices")},
   115                      "r": r, "lag_s": lag, "matched": matched})
   116          return rec
   117      finally:
   118          if own:
   119              shutil.rmtree(tmp, ignore_errors=True)
     1  """Helpers for the Day 1 video checks (D1 to D8, HG5 to HG7): the pack folders and the checks that every version shares."""
     2  from __future__ import annotations
     3  
     4  import json
     5  import os
     6  from pathlib import Path
     7  
     8  from . import checklib
     9  
    10  DAY = "07-outputs/acceptance-01/day01"
    11  
    12  
    13  def versions(ctx) -> list[str]:
    14      base = ctx.path(DAY)
    15      return sorted(p.name for p in base.iterdir() if p.is_dir() and p.name.startswith("v")) if base.is_dir() else []
    16  
    17  
    18  def rel(v: str, name: str = "") -> str:
    19      return f"{DAY}/{v}/{name}".rstrip("/")
    20  
    21  
    22  def qc_for(ctx, v: str) -> dict:
    23      return ctx.json(rel(v, "qc.json"), {}) or {}
    24  
    25  
    26  # The qc.json entries each rubric needs (level "required"), pinned here by the verifier: deleting an entry, or flipping it to a
    27  # lower level, does not make a part pass. Each one is also bound to the final's SHA-256 through qc.json's own `sha256`.
    28  REQUIRED_QC = {
    29      "D1": ("container.audio", "container.bitrate", "container.codec", "container.duration", "container.fps", "container.profile",
    30             "container.proxy", "container.size", "container.watermark"),
    31      "D2": ("cuts.black", "cuts.dead_air", "cuts.end_hold", "cuts.freeze", "cuts.repeat", "cuts.silence", "cuts.word", "rhythm.visual"),
    32      "D3": ("captions.contrast", "captions.cues", "captions.font", "captions.last_sentence", "captions.lines", "captions.no_overlap",
    33             "captions.no_overlap_frames", "captions.ocr", "captions.offset", "captions.onset", "captions.safe_zone", "captions.schedule",
    34             "captions.vtt", "captions.wer"),
    35      "D4": ("ending.no_begging", "ending.question", "hook.day_label", "hook.first_frame", "hook.first_frame_content", "hook.first_word",
    36             "hook.visible", "hook.words"),
    37      "D5": ("audio.loudness", "audio.true_peak"),
    38  }
    39  
    40  
    41  # Where each pinned qc.json entry is re-measured by the verifier itself, from the render's bytes (the producer's `pass` bit is never
    42  # the evidence). Every id of REQUIRED_QC is listed; a test keeps the two in step, so a new required entry cannot be added without
    43  # naming the measurement that covers it. D1/D2/D4/D5 measure in their own check bodies; D3 measures in `caption_parts`.
    44  MEASURED = {
    45      "container.audio": "container_parts", "container.bitrate": "container_parts", "container.codec": "container_parts",
    46      "container.duration": "container_parts", "container.fps": "container_parts", "container.profile": "container_parts",
    47      "container.proxy": "container_parts", "container.size": "container_parts", "container.watermark": "D1 corner OCR",
    48      "cuts.black": "D2 blackdetect", "cuts.dead_air": "D2 silencedetect", "cuts.end_hold": "end_hold_part",
    49      "cuts.freeze": "D2 freezedetect", "cuts.repeat": "D2 take similarity", "cuts.silence": "D2 cut levels",
    50      "cuts.word": "D2 cut levels", "rhythm.visual": "D2 freezedetect",
    51      "captions.contrast": "capmeasure", "captions.cues": "D3 cue sanity", "captions.font": "capmeasure",
    52      "captions.last_sentence": "D3 last cue", "captions.lines": "capmeasure rows", "captions.no_overlap": "D3 cue overlap",
    53      "captions.no_overlap_frames": "capmeasure rows", "captions.ocr": "capmeasure tesseract", "captions.offset": "capmeasure onsets",
    54      "captions.onset": "capmeasure onsets", "captions.safe_zone": "capmeasure", "captions.schedule": "caption_file_parts",
    55      "captions.vtt": "caption_file_parts", "captions.wer": "D3 whisper",
    56      "ending.no_begging": "D4 text scan", "ending.question": "D4 script", "hook.day_label": "D4 OCR", "hook.first_frame": "D4 luma",
    57      "hook.first_frame_content": "D4 Jev frame 0", "hook.first_word": "D4 silencedetect", "hook.visible": "D4 OCR", "hook.words": "D4 hook text",
    58      "audio.loudness": "D5 ebur128", "audio.true_peak": "D5 ebur128",
    59  }
    60  
    61  
    62  def qc_part(ctx, v: str, *rubrics: str) -> tuple[str, bool, str]:
     1  """Shared helpers for the check files in 08-audit/checks/. Everything here reads; nothing writes engine data.
     2  
     3  The helpers re-measure from the bytes (ffprobe, ffmpeg ebur128, hashes) so a check does not rest only on a pipeline's own
     4  report of itself.
     5  """
     6  from __future__ import annotations
     7  
     8  import json
     9  import re
    10  import shutil
    11  import statistics
    12  import tempfile
    13  from pathlib import Path
    14  
    15  PART = re.compile(r"^\s*\[?(PASS|FAIL|FAILED|WARN|OK|ok|pass|fail)\]?(?:\s*[:\-]?\s+(.*))?\s*$")
    16  
    17  
    18  class MeasureError(RuntimeError):
    19      """A measurement command failed (missing file, non-zero exit, timeout). Raised so the check scores 0 instead of reading
    20      an empty result as a clean one."""
    21  
    22  
    23  def parts(cmd, *, warn_ok: bool = True) -> list[tuple[str, bool, str]]:
    24      """`PASS name` / `FAIL name` lines of a command's output as (name, ok, detail); an indented line after is its detail.
    25      A command that failed (non-zero exit, timeout) or printed no part line adds a failing part."""
    26      out: list[tuple[str, bool, str]] = []
    27      lines = cmd.lines()
    28      for i, ln in enumerate(lines):
    29          m = PART.match(ln)
    30          if not m:
    31              continue
    32          tag, name = m.group(1).upper(), (m.group(2) or "").strip() or "(unnamed)"
    33          if tag == "WARN" and not warn_ok:
    34              ok = False
    35          else:
    36              ok = tag in ("PASS", "OK", "WARN")
    37          detail = ""
    38          if i + 1 < len(lines) and lines[i + 1].startswith((" ", "\t")) and not PART.match(lines[i + 1]):
    39              detail = lines[i + 1].strip()
    40          out.append((name[:140], ok, detail[:240]))
    41      if not out:
    42          out.append(("the command printed PASS/FAIL lines", False, f"no part line; exit {cmd.rc}"))
    43      if not cmd.ok:
    44          out.append(("the command finished with exit 0", False, f"exit {cmd.rc}{' (timed out)' if cmd.timed_out else ''}"))
    45      return out
    46  
    47  
    48  def probe(ctx, path) -> dict | None:
    49      """ffprobe the file ourselves (not the pipeline's report)."""
    50      p = ctx.path(path)
    51      if not p.is_file():
    52          return None
    53      ctx.sha(p)
    54      c = ctx.sh(["ffprobe", "-v", "error", "-print_format", "json", "-show_format", "-show_streams", str(p)], timeout=120)
    55      if not c.ok:
    56          return None
    57      try:
    58          return json.loads(c.out[c.out.find("{"):])
    59      except ValueError:
    60          return None
    61  
    62  
    63  def video_stream(pr: dict) -> dict:
    64      return next((s for s in pr.get("streams", []) if s.get("codec_type") == "video"), {})
    65  
    66  
    67  def audio_stream(pr: dict) -> dict:
    68      return next((s for s in pr.get("streams", []) if s.get("codec_type") == "audio"), {})
    69  
    70  
    71  def fps(stream: dict) -> float | None:
    72      try:
    73          a, b = str(stream.get("avg_frame_rate", "0/1")).split("/")
    74          return int(a) / int(b) if int(b) else None
    75      except (ValueError, ZeroDivisionError):
    76          return None
    77  
    78  
    79  def loudness(ctx, path) -> dict | None:
    80      """Integrated loudness (LUFS) and true peak (dBTP) measured from the file with ffmpeg ebur128."""
    81      p = ctx.path(path)
    82      if not p.is_file():
    83          return None
    84      ctx.sha(p)
    85      c = ctx.sh(["ffmpeg", "-nostats", "-hide_banner", "-i", str(p), "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"], timeout=300)
    86      if not c.ok:
    87          return None
    88      tail = c.out[c.out.rfind("Summary:"):] if "Summary:" in c.out else ""
    89      i = re.search(r"I:\s+(-?[\d.]+)\s+LUFS", tail)
    90      tp = re.search(r"Peak:\s+(-?[\d.]+)\s+dBFS", tail[tail.find("True peak"):] if "True peak" in tail else "")
    91      if not i:
    92          return None
    93      return {"lufs": float(i.group(1)), "true_peak": float(tp.group(1)) if tp else None}
    94  
    95  
    96  def detect(ctx, path, filt: str, rx: str, timeout: int = 300) -> list[str]:
    97      """Run an ffmpeg detection filter (blackdetect, freezedetect, silencedetect) and return the matching lines. An empty
    98      list means the filter ran over the whole file and found nothing; a missing file or a failed run raises MeasureError."""
    99      p = ctx.path(path)
   100      if not p.is_file():
   101          raise MeasureError(f"{filt.split('=')[0]}: {ctx.rel(p)} does not exist")
   102      ctx.sha(p)
   103      flag = "-vf" if filt.split("=")[0] in ("blackdetect", "freezedetect") else "-af"
   104      c = ctx.sh(["ffmpeg", "-nostats", "-hide_banner", "-i", str(p), flag, filt, "-f", "null", "-"], timeout=timeout)
   105      if not c.ok:
   106          raise MeasureError(f"{filt.split('=')[0]} on {ctx.rel(p)} failed: exit {c.rc}; {c.out.strip()[-200:]}")
   107      return [ln for ln in c.lines() if re.search(rx, ln)]
   108  
   109  
   110  def median(xs):
   111      return statistics.median(xs) if xs else None
   112  
   113  
   114  def tempdir(prefix: str = "verify-") -> Path:
   115      return Path(tempfile.mkdtemp(prefix=prefix))
   116  
   117  
   118  def rmtree(p: Path) -> None:
   119      shutil.rmtree(p, ignore_errors=True)
   120  
   121  
   122  def qc_checks(qc: dict, *rubrics: str) -> list[dict]:
   123      """Entries of a qc.json whose rubric code is in `rubrics` (D1..D6)."""
   124      return [c for c in qc.get("checks", []) if c.get("rubric") in rubrics]
   125  
   207  def jev_noul(images: dict, questions: dict, *, timeout: float = 90.0) -> dict | None:
   208      """One TypeSafe Jev call through the `jev-decide` CLI (it holds the key). `images` maps a reference (6-32 chars of
   209      [A-Za-z0-9._:-]) to a PNG path; each question says 'in state key frame'. Returns {question: probability} or None on any failure."""
   210      import subprocess
   211      from _lib import envsafe
   212      if len(images) != 1 or not questions:          # the questions name one state key `frame`: one image per call
   213          return None
   214      payload = json.dumps({"state": {"frame": next(iter(images))}, "questions": questions, "timeout": timeout,
   215                            "images": {k: str(v) for k, v in images.items()}})
   216      env, _ = envsafe.clean_env(keep=("TYPESAFE_API_KEY",))        # no billed key or posting token reaches the child
   217      try:
   218          r = subprocess.run(["jev-decide"], input=payload, capture_output=True, text=True, timeout=timeout + 40, env=env)
   219          ans = json.loads(r.stdout).get("answers", {}) if r.returncode == 0 else {}
   220          if not isinstance(ans, dict) or not set(questions) <= set(ans):
   221              return None
   222          return {q: float(ans[q]["noul"]) for q in questions}
   223      except (OSError, ValueError, KeyError, TypeError, subprocess.TimeoutExpired):
   224          return None
   225  
   226  

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/cut/render.py 1 116; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/cut/render.py 310 342; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/cut/ingest.py 1 84; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'def rights|phone footage|ai_disclosure|source.*record' 03-pipelines/cut/pack.py; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/ctx.py 166 215" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/product/music.py; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/conftest.py; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG6|hg6' 03-pipelines/verify/tests/test_verify.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 557ms:
     1  """An original music bed, written in code (no generated voice, no third-party sample, no licence to buy).
     2  
     3  The bed is a slow A-minor pad (detuned sines, long attack) with a soft plucked figure on top. It is the same on every
     4  run: no random numbers, the score is a table in this file. It is then loudness-normalised in two passes to -14 LUFS
     5  and encoded once to AAC (.m4a), so the muxer only copies it.
     6  """
     7  from __future__ import annotations
     8  
     9  import json
    10  import math
    11  import struct
    12  import wave
    13  from pathlib import Path
    14  
    15  from . import procs
    16  
    17  SR = 48000
    18  TARGET_LUFS = -14.0
    19  TARGET_TP = -1.5
    20  # A natural minor: Am9, Fmaj7, Cadd9, Gsus2 -> one chord per bar, 72 bpm, 4 beats a bar.
    21  BPM = 72.0
    22  CHORDS = [  # (root_hz, [intervals in semitones from root])
    23      (110.00, [0, 7, 12, 15, 19]),   # A  : A E A C E
    24      (87.31,  [0, 7, 12, 16, 19]),   # F  : F C F A C
    25      (130.81, [0, 7, 12, 16, 19]),   # C  : C G C E G
    26      (98.00,  [0, 7, 12, 14, 19]),   # G  : G D G A D
    27  ]
    28  PLUCK_PATTERN = [12, 19, 24, 19, 15, 19, 12, 7]   # semitones above the root, one per eighth note
    29  
    30  
    31  def hz(root: float, semis: float) -> float:
    32      return root * 2 ** (semis / 12.0)
    33  
    34  
    35  def synth(duration_s: float) -> list[tuple[list[float], list[float]]]:
    36      """Return (left, right) float lists of duration_s * SR samples. Deterministic."""
    37      n = int(round(duration_s * SR))
    38      left = [0.0] * n
    39      right = [0.0] * n
    40      beat = 60.0 / BPM
    41      bar = 4 * beat
    42      # pad: each bar a chord, 2.4 s attack and release overlap, two detuned voices per note and channel
    43      nbars = int(math.ceil(duration_s / bar)) + 1
    44      for b in range(nbars):
    45          root, ints = CHORDS[b % len(CHORDS)]
    46          t0 = b * bar
    47          length = bar + 2.4
    48          for k, st in enumerate(ints):
    49              f = hz(root, st)
    50              amp = 0.055 if k else 0.08
    51              for ch, detune in ((left, 0.997), (right, 1.003)):
    52                  _add_voice(ch, t0, length, f * detune, amp, attack=2.4, release=2.4, n=n)
    53      # pluck figure from bar 2, eighth notes
    54      step = beat / 2
    55      steps = int(duration_s / step)
    56      for i in range(steps):
    57          t = i * step
    58          if t < 2 * bar:
    59              continue
    60          root, _ = CHORDS[int(t // bar) % len(CHORDS)]
    61          semis = PLUCK_PATTERN[i % len(PLUCK_PATTERN)]
    62          accent = 1.0 if i % 8 == 0 else 0.62
    63          f = hz(root * 2, semis)
    64          pan = 0.35 + 0.3 * math.sin(i * 0.7)
    65          for ch, g in ((left, 1.0 - pan), (right, pan)):
    66              _add_pluck(ch, t, f, 0.05 * accent * g * 1.6, n=n)
    67      # master fade in and out
    68      fin, fout = int(1.5 * SR), int(2.5 * SR)
    69      for ch in (left, right):
    70          for i in range(min(fin, n)):
    71              ch[i] *= i / fin
    72          for i in range(min(fout, n)):
    73              ch[n - 1 - i] *= i / fout
    74      return [(left, right)]
    75  
    76  
    77  def _add_voice(ch: list[float], t0: float, length: float, f: float, amp: float, *, attack: float, release: float, n: int) -> None:
    78      i0 = int(t0 * SR)
    79      cnt = int(length * SR)
    80      w = 2 * math.pi * f / SR
    81      a, r = int(attack * SR), int(release * SR)
    82      for j in range(cnt):
    83          i = i0 + j
    84          if i >= n:
    85              break
    86          if i < 0:
    87              continue
    88          env = 1.0
    89          if j < a:
    90              env = 0.5 - 0.5 * math.cos(math.pi * j / a)
    91          elif j > cnt - r:
    92              env = 0.5 - 0.5 * math.cos(math.pi * (cnt - j) / r)
    93          ch[i] += amp * env * (math.sin(w * j) + 0.25 * math.sin(2 * w * j))
    94  
    95  
    96  def _add_pluck(ch: list[float], t0: float, f: float, amp: float, *, n: int) -> None:
    97      i0 = int(t0 * SR)
    98      cnt = int(1.4 * SR)
    99      w = 2 * math.pi * f / SR
   100      for j in range(cnt):
   101          i = i0 + j
   102          if i >= n:
   103              break
   104          env = math.exp(-j / (0.28 * SR)) * min(1.0, j / (0.004 * SR))
   105          ch[i] += amp * env * (math.sin(w * j) + 0.3 * math.sin(2 * w * j + 0.5))
   106  
   107  
   108  def write_wav(path: Path, duration_s: float) -> Path:
   109      (left, right), = synth(duration_s)
   110      peak = max(max(abs(x) for x in left), max(abs(x) for x in right)) or 1.0
   111      scale = 0.89 / peak
   112      frames = bytearray()
   113      pack = struct.Struct("<hh").pack
   114      for l, r in zip(left, right):
   115          frames += pack(int(max(-1.0, min(1.0, l * scale)) * 32767), int(max(-1.0, min(1.0, r * scale)) * 32767))
   116      path.parent.mkdir(parents=True, exist_ok=True)
   117      with wave.open(str(path), "wb") as w:
   118          w.setnchannels(2)
   119          w.setsampwidth(2)
   120          w.setframerate(SR)
   121          w.writeframes(bytes(frames))
   122      return path
   123  
   124  
   125  def measure(path: Path) -> dict:
   126      """ffmpeg loudnorm analysis (integrated LUFS, true peak, LRA, thresholds)."""
   127      p = procs.run(["ffmpeg", "-nostdin", "-hide_banner", "-i", str(path), "-af",
   128                     f"loudnorm=I={TARGET_LUFS}:TP={TARGET_TP}:LRA=11:print_format=json", "-f", "null", "-"], timeout=300)
   129      txt = p.stderr
   130      i = txt.rfind("{")
   131      return json.loads(txt[i:txt.rfind("}") + 1])
   132  
   133  
   134  def normalise_encode(wav: Path, dest: Path) -> dict:
   135      """Two-pass loudnorm to -14 LUFS / -1.5 dBTP, one AAC encode (48 kHz stereo, 192 kbps)."""
   136      m = measure(wav)
   137      flt = (f"loudnorm=I={TARGET_LUFS}:TP={TARGET_TP}:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
   138             f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true:print_format=summary")
   139      dest.parent.mkdir(parents=True, exist_ok=True)
   140      p = procs.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", str(wav), "-af", flt + ",aresample=48000", "-c:a", "aac", "-b:a", "192k",
   141                     "-ar", "48000", "-ac", "2", str(dest)], timeout=300)
   142      if p.returncode:
   143          raise RuntimeError("audio encode failed: " + p.stderr[-300:])
   144      return {"pass1": m}
   145  
   146  
   147  def build_bed(dest: Path, duration_s: float, work: Path) -> dict:
   148      """Synthesize, normalise and encode one bed. Returns a record for the manifest."""
   149      work.mkdir(parents=True, exist_ok=True)
   150      wav = work / (dest.stem + ".wav")
   151      write_wav(wav, duration_s)
   152      info = normalise_encode(wav, dest)
   153      wav.unlink(missing_ok=True)
   154      return {"file": dest.name, "duration_s": duration_s, "synth": "stdlib additive, A natural minor, 72 bpm", **info}
     1  """pytest setup for the gate tests: put 03-pipelines and this folder on sys.path, keep the engine root clean."""
     2  from __future__ import annotations
     3  
     4  import os
     5  import sys
     6  from pathlib import Path
     7  
     8  HERE = Path(__file__).resolve().parent
     9  ENGINE = HERE.parents[1]
    10  for p in (ENGINE / "03-pipelines", HERE):
    11      if str(p) not in sys.path:
    12          sys.path.insert(0, str(p))
    13  
    14  os.environ.pop("ZS_ENGINE_ROOT", None)

 succeeded in 780ms:
     1  """From an EDL to pixels and sound: assemble the cut footage, cut and normalise the audio, build the daily-v1
     2  HyperFrames project, render it, mux, then publish atomically.
     3  
     4  The daily-v1 build only takes footage that lives inside its own folder and strips its audio, so the build runs
     5  without footage and this module adds the footage layer and a lighter scrim to the built project (the template
     6  files stay as they are), then muxes the cut audio after the render.
     7  """
     8  from __future__ import annotations
     9  
    10  import json
    11  import re
    12  import shutil
    13  import subprocess
    14  import sys
    15  from pathlib import Path
    16  
    17  from _lib import atomic
    18  from _lib.hashing import sha256_file
    19  from _lib.paths import engine_root
    20  
    21  from . import common as cm
    22  
    23  LOUD_I = -14.0
    24  LOUD_TP = -1.5
    25  PUSH = 0.16
    26  SCRIM = ('<div id="scrim" style="position:absolute;left:0;top:0;width:1080px;height:1920px;'
    27           'background:linear-gradient(180deg,rgba(5,5,5,.58) 0%,rgba(5,5,5,.62) 22%,rgba(5,5,5,.84) 30%,rgba(5,5,5,.9) 48%,'
    28           'rgba(5,5,5,.975) 52%,rgba(5,5,5,.975) 72%,rgba(5,5,5,.9) 100%)"></div>\n')
    29  # The caption band (y 1000-1380) is nearly opaque: brand violet text (#847dff, luminance 0.268) needs a background luminance of
    30  # 0.0207 or less for 4.5:1, which a .93 scrim over bright footage did not give (one sampled frame measured 4.06:1).
    31  
    32  
    33  # ---- footage + audio -------------------------------------------------------------------------
    34  def assemble_video(edl: dict, src: Path, dst: Path) -> Path:
    35      parts, labels = [], []
    36      for i, sg in enumerate(edl["segments"]):
    37          z = sg["zoom"]
    38          crop = f"crop=w=trunc(iw/{z}/2)*2:h=trunc(ih/{z}/2)*2," if z != 1.0 else ""
    39          parts.append(f"[0:v]trim=start={sg['src_in']:.6f}:end={sg['src_out']:.6f},setpts=PTS-STARTPTS,{crop}"
    40                       f"scale={cm.W}:{cm.H}:flags=lanczos,setsar=1,fps={cm.FPS}[v{i}]")
    41          labels.append(f"[v{i}]")
    42      # a slow push-in over the whole cut (1.00 to 1.16): a held terminal screen never reads as a frozen frame
    43      push = (f"scale=w='trunc({cm.W}*(1+{PUSH}*t/{max(edl['duration'], 1.0):.3f})/2)*2':h=-2:eval=frame:flags=bicubic,"
    44              f"crop={cm.W}:{cm.H},setsar=1")
    45      parts.append("".join(labels) + f"concat=n={len(labels)}:v=1:a=0,{push},format=yuv420p[v]")
    46      script = dst.with_suffix(".filter.txt")
    47      script.write_text(";\n".join(parts), encoding="utf-8")
    48      cm.ffmpeg(["-i", str(src), "-/filter_complex", str(script), "-map", "[v]", "-c:v", "libx264", "-preset",
    49                 "medium", "-crf", "12", "-pix_fmt", "yuv420p", "-r", str(cm.FPS), "-an", str(dst)], timeout=1800)
    50      script.unlink(missing_ok=True)
    51      return dst
    52  
    53  
    54  def assemble_audio(edl: dict, src: Path, dst: Path) -> Path:
    55      fade = 0.008
    56      parts, labels = [], []
    57      for i, sg in enumerate(edl["segments"]):
    58          d = round(sg["out_out"] - sg["out_in"], 6)
    59          end = sg.get("audio_until", sg["src_out"])
    60          keep = round(end - sg["src_in"], 6)
    61          chain = (f"[0:a]atrim=start={sg['src_in']:.6f}:end={end:.6f},asetpts=PTS-STARTPTS,"
    62                   f"afade=t=in:st=0:d={fade},afade=t=out:st={max(0, keep - fade):.6f}:d={fade}")
    63          if keep < d - 1e-6:
    64              chain += f",apad=whole_dur={d:.6f}"
    65          parts.append(chain + f"[a{i}]")
    66          labels.append(f"[a{i}]")
    67      parts.append("".join(labels) + f"concat=n={len(labels)}:v=0:a=1,aresample={cm.SR}[a]")
    68      script = dst.with_suffix(".filter.txt")
    69      script.write_text(";\n".join(parts), encoding="utf-8")
    70      cm.ffmpeg(["-i", str(src), "-/filter_complex", str(script), "-map", "[a]", "-ac", "1", "-c:a", "pcm_s16le",
    71                 str(dst)], timeout=600)
    72      script.unlink(missing_ok=True)
    73      return dst
    74  
    75  
    76  def loudnorm(src: Path, dst: Path, *, tp: float = LOUD_TP, i: float = LOUD_I) -> dict:
    77      """Two-pass linear loudnorm to `i` LUFS with a true-peak ceiling of `tp`. Returns the measurements."""
    78      pass1 = f"loudnorm=I={i}:TP={tp}:LRA=11:print_format=json"
    79      r = cm.sh(["ffmpeg", "-nostdin", "-hide_banner", "-i", str(src), "-af", pass1, "-f", "null", "-"], timeout=600)
    80      m = re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", r.stderr or "", re.S)
    81      if not m:
    82          raise cm.CutError("loudnorm pass 1 gave no measurement")
    83      meas = json.loads(m.group(0))
    84      filt = (f"loudnorm=I={i}:TP={tp}:LRA=11:measured_I={meas['input_i']}:measured_TP={meas['input_tp']}:"
    85              f"measured_LRA={meas['input_lra']}:measured_thresh={meas['input_thresh']}:offset={meas['target_offset']}:"
    86              f"linear=true,aresample={cm.SR}")
    87      cm.ffmpeg(["-i", str(src), "-af", filt, "-ac", "1", "-c:a", "pcm_s16le", str(dst)], timeout=600)
    88      # pass 1 is what ffmpeg measured on the cut audio (input_i, input_tp, input_lra, input_thresh, target_offset); pass 2 is the filter
    89      # string that was applied with those numbers. Both go to the pack (render.json) so a check can recompute them.
    90      return {"pass1": meas, "pass1_filter": pass1, "pass2_filter": filt, "target_i": i, "target_tp": tp, "target_lra": 11.0}
    91  
    92  
    93  def measure_loudness(path: Path) -> dict:
    94      """Integrated loudness and true peak of any media file (ebur128 with true-peak, the file as shipped)."""
    95      r = cm.sh(["ffmpeg", "-nostdin", "-hide_banner", "-i", str(path), "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"],
    96                timeout=600)
    97      err = r.stderr or ""
    98      tail = err[err.rfind("Summary:"):] if "Summary:" in err else err
    99      mi = re.search(r"I:\s+(-?[\d.]+) LUFS", tail)
   100      mp = re.search(r"Peak:\s+(-?[\d.]+) dBFS", tail)
   101      lra = re.search(r"LRA:\s+([\d.]+) LU", tail)
   102      if not mi:
   103          raise cm.CutError("ebur128 gave no loudness")
   104      return {"integrated_lufs": float(mi.group(1)), "true_peak_dbtp": float(mp.group(1)) if mp else None,
   105              "lra_lu": float(lra.group(1)) if lra else None}
   106  
   107  
   108  # ---- HyperFrames project ---------------------------------------------------------------------
   109  # What the extra blocks say. The QC reads every pixel from y 850 down as caption (qc/checks.py, _pixels_by_zone), so a block
   110  # that draws below y 850 is measured as caption text. The timeline and checklist rows start at y 480 and 500 with 150 px
   111  # per row: two rows end at about y 800. The counter block (label at y 960, rule at y 1040) sits in the caption band, so the
   112  # daily plan does not mount it. The block stays in 06-templates/motion for other layouts.
   113  TIMELINE_STEPS = "Film|Cut"
   114  CHECKLIST_ITEMS = "Doctor|Secrets scan"     # two of the three commands in the terminal capture that exited 0
   115  
   116  
   310      if r.returncode != 0 or not out.is_file():
   311          raise cm.CutError("hyperframes render failed: " + ((r.stdout or "") + (r.stderr or "")).strip()[-600:])
   312      return out
   313  
   314  
   315  def mux(video: Path, audio: Path, dst: Path) -> Path:
   316      cm.ffmpeg(["-i", str(video), "-i", str(audio), "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-c:a", "aac",
   317                 "-b:a", "192k", "-ar", str(cm.SR), "-ac", "1", "-movflags", "+faststart", "-shortest", str(dst)], timeout=600)
   318      return dst
   319  
   320  
   321  def decode_ok(path: Path) -> None:
   322      """Full decode of every frame and sample: raises when the file is truncated or corrupt."""
   323      r = cm.sh(["ffmpeg", "-nostdin", "-v", "error", "-i", str(path), "-f", "null", "-"], timeout=900)
   324      if r.returncode != 0 or (r.stderr or "").strip():
   325          raise cm.CutError(f"{path.name} does not decode cleanly: {(r.stderr or '')[-200:]}")
   326      info = cm.probe(path)
   327      if not any(s["codec_type"] == "video" for s in info["streams"]):
   328          raise cm.CutError(f"{path.name} has no video stream")
   329  
   330  
   331  def make_audio(edl: dict, src_audio: Path, workdir: Path) -> tuple[Path, dict]:
   332      raw = assemble_audio(edl, src_audio, workdir / "audio-cut.wav")
   333      norm = workdir / "audio-norm.wav"
   334      info = loudnorm(raw, norm)
   335      return norm, info
   336  
   337  
   338  def render_final(edl: dict, plan: dict, src_video: Path, src_audio: Path, workdir: Path, final: Path, *, masker=None) -> dict:
   339      """The whole render, staged. Nothing appears at `final` until the staged file decodes and measures right; a
   340      killed run leaves only staging files, which the next run deletes first."""
   341      workdir.mkdir(parents=True, exist_ok=True)
   342      stage = workdir / "staging"
     1  """Step 1: take the raw footage in, prove it is the file the source record names, and make the audio the later steps read.
     2  
     3  The source is never written. Its sha256 is checked against `source.json` and stored in `inputs.json`, so a changed
     4  byte is caught. Footage that is already 1080x1920 H.264 30 fps with 48 kHz mono AAC is used as it is; anything else is
     5  normalised once into the work folder (the original stays).
     6  """
     7  from __future__ import annotations
     8  
     9  import json
    10  import shutil
    11  from pathlib import Path
    12  
    13  from _lib import atomic
    14  from _lib.hashing import sha256_file
    15  
    16  from . import common as cm
    17  
    18  WANT = {"codec_name": "h264", "width": 1080, "height": 1920, "pix_fmt": "yuv420p"}
    19  
    20  
    21  def _video_ok(info: dict) -> bool:
    22      v = next((s for s in info["streams"] if s["codec_type"] == "video"), None)
    23      a = next((s for s in info["streams"] if s["codec_type"] == "audio"), None)
    24      if not v or not a:
    25          return False
    26      fps = v.get("r_frame_rate", "0/1").split("/")
    27      ok_fps = len(fps) == 2 and float(fps[1] or 1) and abs(float(fps[0]) / float(fps[1]) - cm.FPS) < 0.01
    28      return (all(v.get(k) == x for k, x in WANT.items()) and ok_fps and a.get("codec_name") == "aac"
    29              and str(a.get("sample_rate")) == str(cm.SR) and int(a.get("channels", 0)) == 1)
    30  
    31  
    32  HDR_TRANSFERS = {"smpte2084", "arib-std-b67"}
    33  
    34  
    35  def hdr_reason(info: dict) -> str | None:
    36      """Why footage is HDR (or wide-gamut 10-bit), or None. Scaling HDR to SDR with a plain filter gives grey, washed-out
    37      pictures, so the engine refuses it and says how to film it again."""
    38      v = next((s for s in info["streams"] if s["codec_type"] == "video"), None)
    39      if not v:
    40          return None
    41      if v.get("color_transfer") in HDR_TRANSFERS:
    42          return f"transfer {v['color_transfer']}"
    43      if v.get("color_primaries") == "bt2020" and "10" in str(v.get("pix_fmt", "")):
    44          return "bt2020 10-bit"
    45      return None
    46  
    47  
    48  HDR_HELP = ("The footage is HDR ({why}). Film again with HDR off: iPhone Settings > Camera > Record Video > turn off HDR Video "
    49              "(or choose 1080p at 30 fps, 'Most Compatible'). The engine will not guess a colour conversion.")
    50  
    51  
    52  def ingest(day, work: Path, root: Path | None = None) -> dict:
    53      raw = cm.raw_dir(day, root)
    54      src_doc = json.loads((raw / "source.json").read_text())
    55      src = raw / src_doc["file"]
    56      if not src.exists():
    57          raise cm.CutError(f"source footage {src} is missing")
    58      sha = sha256_file(src)
    59      if src_doc.get("sha256") and sha != src_doc["sha256"]:
    60          raise cm.CutError(f"{src.name} changed since it was recorded in source.json (sha256 {sha[:12]} != {src_doc['sha256'][:12]}). "
    61                            "Raw footage is never edited; run `engine cut swap-footage` for new footage.")
    62      work.mkdir(parents=True, exist_ok=True)
    63      info = cm.probe(src)
    64      why = hdr_reason(info)
    65      if why:
    66          raise cm.CutError(HDR_HELP.format(why=why))
    67      video, normalised = src, False
    68      if not _video_ok(info):
    69          video = work / "normalised.mp4"
    70          cm.ffmpeg(["-i", str(src), "-vf", "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,setsar=1",
    71                     "-c:v", "libx264", "-preset", "medium", "-crf", "14", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
    72                     "-ar", str(cm.SR), "-ac", "1", str(video)], timeout=1800)
    73          normalised = True
    74      a48 = work / "src-audio.wav"
    75      if not a48.exists():
    76          cm.ffmpeg(["-i", str(video), "-vn", "-ac", "1", "-ar", str(cm.SR), "-c:a", "pcm_s16le", str(a48)])
    77      a16 = cm.to_wav16(video, work / "src-16k.wav")
    78      doc = {"video": str(video), "audio48": str(a48), "wav16": str(a16), "sha256": sha, "file": src_doc["file"],
    79             "kind": src_doc["kind"], "duration_s": round(cm.duration(src), 3), "normalised": normalised, "source": src_doc}
    80      atomic.atomic_write_json(work / "ingest.json", {k: v for k, v in doc.items() if k != "source"})
    81      return doc
    82  
    83  
    84  def swap_footage(clip: Path, day, script: Path | None, root: Path | None = None, consent: str | None = None,
03-pipelines/cut/pack.py:51:def rights_for(day: int, source: dict, script_path: str, final: str) -> dict:
03-pipelines/cut/pack.py:60:            ai_disclosure="synthetic voice (macOS text-to-speech, voices Samantha and Daniel); no generated face or person",
03-pipelines/cut/pack.py:63:    recorded = bool(source.get("postable")) and consent not in ("", "consent not recorded")
03-pipelines/cut/pack.py:65:        return mf.rights_line(inputs=inputs, source="team member phone footage", licence=f"owned by ZeroSum Solutions; speaker consent recorded at {consent}",
03-pipelines/cut/pack.py:66:                              scope="our own accounts, one post per day", ai_disclosure="none")
03-pipelines/cut/pack.py:68:    return mf.rights_line(inputs=inputs, source="team member phone footage", licence="owned by ZeroSum Solutions; speaker consent NOT recorded",
03-pipelines/cut/pack.py:70:                          ai_disclosure="none")
03-pipelines/cut/pack.py:76:        L += ["**Internal rehearsal. Do not post this file.** It proves the pipeline. Post only a cut made from phone footage.", ""]
03-pipelines/cut/pack.py:87:        L += ["7. **Turn on the AI label** on the platform (`ai_generated` is true: " + rights["ai_disclosure"] + ")."]
   166      def path(self, rel: str | Path) -> Path:
   167          p = Path(rel)
   168          return p if p.is_absolute() else self.root / p
   169  
   170      def rel(self, p: str | Path) -> str:
   171          try:
   172              return Path(p).resolve().relative_to(self.root.resolve()).as_posix()
   173          except ValueError:
   174              return str(p)
   175  
   176      def exists(self, rel: str | Path) -> bool:
   177          return self.path(rel).exists()
   178  
   179      def sha(self, rel: str | Path) -> str | None:
   180          p = self.path(rel)
   181          if not p.is_file():
   182              return None
   183          try:
   184              st = p.stat()
   185          except OSError:
   186              return None
   187          key = (str(p.resolve()), st.st_ino, st.st_size, st.st_mtime_ns)
   188          with self.shared._lock:
   189              if key in self.shared._shas:
   190                  h = self.shared._shas[key]
   191                  self.inputs[self.rel(p)] = h
   192                  return h
   193          h = sha256_file(p)
   194          with self.shared._lock:
   195              self.shared._shas[key] = h
   196          self.inputs[self.rel(p)] = h
   197          return h
   198  
   199      def json(self, rel: str | Path, default: Any = None) -> Any:
   200          p = self.path(rel)
   201          if not p.is_file():
   202              return default
   203          self.sha(p)
   204          try:
   205              return json.loads(p.read_text(encoding="utf-8"))
   206          except (OSError, ValueError):
   207              return default
   208  
   209      def text(self, rel: str | Path, default: str = "") -> str:
   210          p = self.path(rel)
   211          if not p.is_file():
   212              return default
   213          self.sha(p)
   214          return p.read_text(encoding="utf-8", errors="replace")
   215  

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/runner.py 1 90; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/ctx.py 1 41; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/ctx.py 245 272; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/ctx.py 315 346; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/product/procs.py 1 115; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/cut/common.py 1 150' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "ls -la assets/generated; ls -la 07-outputs/acceptance-01/day01; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'duration|audio_provenance|source-footage|postable|path' 07-outputs/acceptance-01/day01/v1/render.json 07-outputs/acceptance-01/day01/v1/manifest.json; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/cut/pack.py 50 72; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG6|no generated|b-roll|generated clip' 01-plan/SPEC.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 1262ms:
total 1120
drwxr-xr-x@  9 zero-suminc.  staff     288 Nov 19 03:59 .
drwxr-xr-x@ 10 zero-suminc.  staff     320 Nov 19 22:52 ..
drwxr-xr-x@ 16 zero-suminc.  staff     512 Nov 19 04:32 broll-01
drwxr-xr-x@  3 zero-suminc.  staff      96 Nov 19 02:35 motion-stage
drwxr-xr-x@ 11 zero-suminc.  staff     352 Nov 19 03:27 p05-daily-v1
drwxr-xr-x@ 14 zero-suminc.  staff     448 Nov 19 23:30 p05-motion-stage
drwxr-xr-x@ 11 zero-suminc.  staff     352 Nov 19 03:26 p05-safe-zone-proof
-rw-r--r--@  1 zero-suminc.  staff  569600 Nov 19 03:26 p05-safe-zone-proof.mp4
drwxr-xr-x@  7 zero-suminc.  staff     224 Nov 19 02:37 p05-tmp-snap
total 64
drwxr-xr-x@ 13 zero-suminc.  staff   416 Nov 19 14:46 .
drwxr-xr-x@ 14 zero-suminc.  staff   448 Nov 19 23:00 ..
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
07-outputs/acceptance-01/day01/v1/render.json:2:  "audio_provenance": {
07-outputs/acceptance-01/day01/v1/render.json:6:      "duration_s": 215.15,
07-outputs/acceptance-01/day01/v1/render.json:29:  "duration_s": 21.900001,
07-outputs/acceptance-01/day01/v1/manifest.json:11:      "path": "../../../../assets/raw/day-01/rehearsal-session.mp4",
07-outputs/acceptance-01/day01/v1/manifest.json:12:      "role": "source-footage",
07-outputs/acceptance-01/day01/v1/manifest.json:17:      "path": "../../../../assets/raw/day-01/script.json",
07-outputs/acceptance-01/day01/v1/manifest.json:44:      "path": "cut-sheet.md",
07-outputs/acceptance-01/day01/v1/manifest.json:50:      "path": "edl.json",
07-outputs/acceptance-01/day01/v1/manifest.json:56:      "path": "qc.json",
07-outputs/acceptance-01/day01/v1/manifest.json:62:      "path": "judge.json",
07-outputs/acceptance-01/day01/v1/manifest.json:68:      "path": "redactions.json",
07-outputs/acceptance-01/day01/v1/manifest.json:74:      "path": "rights.json",
07-outputs/acceptance-01/day01/v1/manifest.json:80:      "path": "cover.png",
07-outputs/acceptance-01/day01/v1/manifest.json:86:      "path": "proxy-480.mp4",
07-outputs/acceptance-01/day01/v1/manifest.json:92:      "path": "captions.vtt",
07-outputs/acceptance-01/day01/v1/manifest.json:98:      "path": "caption-ig.txt",
07-outputs/acceptance-01/day01/v1/manifest.json:104:      "path": "caption-tiktok.txt",
07-outputs/acceptance-01/day01/v1/manifest.json:110:      "path": "post-checklist.md",
07-outputs/acceptance-01/day01/v1/manifest.json:116:      "path": "review.html",
07-outputs/acceptance-01/day01/v1/manifest.json:122:      "path": "final-9x16.mp4",
07-outputs/acceptance-01/day01/v1/manifest.json:128:      "path": "original-excerpts-360.mp4",
07-outputs/acceptance-01/day01/v1/manifest.json:134:      "path": "excerpts.json",
07-outputs/acceptance-01/day01/v1/manifest.json:140:      "path": "caption-schedule.json",
07-outputs/acceptance-01/day01/v1/manifest.json:146:      "path": "blocks.json",
07-outputs/acceptance-01/day01/v1/manifest.json:152:      "path": "render.json",
07-outputs/acceptance-01/day01/v1/manifest.json:158:      "path": "inputs.json",
07-outputs/acceptance-01/day01/v1/manifest.json:164:      "path": "proof-shot.png",
07-outputs/acceptance-01/day01/v1/manifest.json:170:  "postable": false,
07-outputs/acceptance-01/day01/v1/manifest.json:171:  "postable_why": "internal rehearsal",
07-outputs/acceptance-01/day01/v1/manifest.json:194:    "scope": "not postable: internal rehearsal, review and QC proof only",
    50  
    51  def rights_for(day: int, source: dict, script_path: str, final: str) -> dict:
    52      rehearsal = source["kind"] == "internal_rehearsal"
    53      inputs = [f"assets/raw/day-{day:02d}/{source['file']}", f"assets/raw/day-{day:02d}/script.json"]
    54      if rehearsal:
    55          return mf.rights_line(
    56              inputs=inputs,
    57              source="internal rehearsal: a terminal replay of real engine output, read by a synthetic voice (macOS text-to-speech)",
    58              licence="internal use only; the synthetic voice and the replay are ours, no third-party material, no person recorded",
    59              scope="not postable: internal rehearsal, review and QC proof only",
    60              ai_disclosure="synthetic voice (macOS text-to-speech, voices Samantha and Daniel); no generated face or person",
    61              internal_rehearsal=True)
    62      consent = str(source.get("consent_source", "")).strip()
    63      recorded = bool(source.get("postable")) and consent not in ("", "consent not recorded")
    64      if recorded:
    65          return mf.rights_line(inputs=inputs, source="team member phone footage", licence=f"owned by ZeroSum Solutions; speaker consent recorded at {consent}",
    66                                scope="our own accounts, one post per day", ai_disclosure="none")
    67      # Never claim a consent that source.json does not hold: the cut is reviewable, not postable.
    68      return mf.rights_line(inputs=inputs, source="team member phone footage", licence="owned by ZeroSum Solutions; speaker consent NOT recorded",
    69                            scope="not postable until the speaker's consent is recorded in source.json (cut swap-footage --consent <ticket>)",
    70                            ai_disclosure="none")
    71  
    72  
01-plan/SPEC.md:35:| 3 | Generative video is b-roll only, never product UI (it garbled laptop text in job `10da2f31-23c1-4de7-8667-0359e395939b`). Recreated UI is built in code and labelled "simplified". |
01-plan/SPEC.md:62:| Higgsfield cost numbers | Seedance 2.0 = 22.5 credits per 5 s | `inventory.md`: Seedance 2.5 = 35 credits (720p, audio) | Both are true for different models. `higgsfield generate cost` runs before every job and its output goes in the ledger. Defaults: Seedance 2.0 for draft b-roll. No credit cap (removed in the grill, ZAB-20, 2026-11-17): Higgsfield runs only when Devin asks, and the spend gate 
01-plan/SPEC.md:172:| **Claude Opus 5.5** (medium; high for product film and weekly learning) | Creative director and editor-in-chief: final script pass, take selection, EDL decisions, b-roll placement, all motion and still design, review page and dashboard design, merge of critiques, weekly synthesis. Fresh-context Opus is a blind judge. | |
01-plan/SPEC.md:184:| **Higgsfield** | Seedance 2.0 draft b-roll. Kling 3.0 Turbo drafts. `gpt_image_2_6` textures. `nano_banana_2_1` reference edits. `seed_audio` effects only after a person reads the licence. | Only when Devin asks (his SPEND approval). No credit cap. |
01-plan/SPEC.md:244:**P5 `product` (sales film).** Path A, no speaker: `npx hyperframes@0.9.70 capture <demo-url>` and `agent-browser` read the real product (ZAB-39 demo first). Opus recreates the UI as HTML with our tokens and labels it "simplified". Path B, speaker: about 5 minutes of messy phone footage through P4 steps 1-7; the speaker is the hook and cut-backs. Output a 45-75 s 16:9 film, a 15-30 s 9:16 cutdown,
01-plan/SPEC.md:406:- **P2, by 2026-12-13 (Gate C):** product film (both paths), AEO pipeline and tracker, email drafts and gated send, digest, dashboard, learning review and calibration report, Higgsfield b-roll lane, `engine verify --all`, Astra audit, port of the MIT playbooks `100x-marketing` and `seo-growth` from `milind-soni/openmausbot-teams` into role prompts with licence notes, 16:9 and 1:1 re-renders.
01-plan/SPEC.md:419:5. P07 stills and b-roll (after P05), P09 AEO and email, P11 measure and learn (after P06), P12 ops and OpenMausBot after P01 and P02.

 succeeded in 1790ms:
     1  """The verify runner: rubric rows in, a score out. Nothing here is a judgement; it runs checks and adds up what they say.
     2  
     3  `run_all` does this, in this order:
     4    1. Parse 01-plan/RUBRIC.md (100 points, nine hard gates). A parse that does not add up stops the run.
     5    2. Gate CODE: the core (these files and RUBRIC.md) and every check file need a Sol review record for the bytes on
     6       disk. A changed file with no record scores 0 for the rows it decides.
     7    3. Start from empty: delete every output this verifier wrote earlier (A/checks, score.json, scorecard.md, review.html,
     8       manifest.json). Nothing from a past run can carry a score. The recorded human decisions are kept: they are evidence
     9       a person made, and each is re-read from Slack before it counts.
    10    4. Rebuild the SQLite index from the JSONL tables (HG8), build the review index for O, start the slow commands.
    11    5. Run each check in its own try block. A check that raises scores 0 and says why.
    12    6. Add up. Pass needs 98 or more, every hard gate green and no open BLOCK finding.
    13    7. Write score.json and scorecard.md, then the review index for A, then check that every index link resolves.
    14  """
    15  from __future__ import annotations
    16  
    17  import fcntl
    18  import importlib.util
    19  import json
    20  import os
    21  import secrets
    22  import shutil
    23  import sys
    24  import time
    25  import traceback
    26  from datetime import datetime, timezone
    27  from pathlib import Path
    28  from typing import Callable
    29  
    30  from _lib.atomic import atomic_write_bytes, atomic_write_json
    31  from _lib.hashing import sha256_bytes, sha256_file, sha256_json
    32  
    33  from . import codegate, ctx as ctxmod, decisions, findings, vrubric
    34  
    35  ACCEPT = "acceptance-01"
    36  LAST = ("HG8", "HG9", "HG3", "I4")           # these read the other checks' records, so they run after them. HG3 runs
    37                                               # after HG8 and HG9; I4 needs HG3's result, and its argv reaches the scorecard,
    38                                               # which `post_scan` rescans with the other written pages after the run
    39  SLOW = (("product", "check"),)         # started in the background before the first check
    40  CHECK_TIMEOUT = 1500
    41  
    42  
    43  def utc() -> str:
    44      return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    45  
    46  
    47  def paths(root: Path, name: str = ACCEPT) -> dict[str, Path]:
    48      root = Path(root)
    49      A, O = root / "08-audit" / name, root / "07-outputs" / name
    50      return {"A": A, "O": O, "checks": A / "checks", "score": A / "score.json", "scorecard": A / "scorecard.md",
    51              "review": O / "review.html", "manifest": O / "manifest.json", "decisions": A / "decisions.jsonl",
    52              "astra": A / "astra-scorecard.md", "src": root / "08-audit" / "checks"}
    53  
    54  
    55  def clear_outputs(root: Path, name: str = ACCEPT) -> list[str]:
    56      """Delete what an earlier run of this verifier wrote. Returns the relative paths removed."""
    57      P = paths(root, name)
    58      gone: list[str] = []
    59      if P["checks"].is_dir():
    60          for f in sorted(P["checks"].glob("*.json")):
    61              f.unlink()
    62              gone.append(f.relative_to(root).as_posix())
    63      for k in ("score", "scorecard", "review", "manifest"):
    64          if P[k].is_file():
    65              P[k].unlink()
    66              gone.append(P[k].relative_to(root).as_posix())
    67      return gone
    68  
    69  
    70  def load_check(path: Path) -> Callable:
    71      spec = importlib.util.spec_from_file_location(f"verify_check_{path.stem}", path)
    72      mod = importlib.util.module_from_spec(spec)
    73      sys.modules[spec.name] = mod
    74      spec.loader.exec_module(mod)
    75      fn = getattr(mod, "run", None)
    76      if not callable(fn):
    77          raise RuntimeError(f"{path.name} has no run(ctx)")
    78      return fn
    79  
    80  
    81  def human_records_pending(shared, row: vrubric.Row) -> list[str]:
    82      """The decisions records this row needs (decisions.RECORDS naming the row) that `decisions.status` did not re-verify
    83      on Slack in this run. A HUMAN row whose carrier is another pipeline's ledger (decisions.EXTERNAL) is checked by its
    84      own check through that pipeline's verifier."""
    85      if "HUMAN" not in row.methods:
    86          return []
    87      dec = getattr(shared, "dec", None) or {}
    88      need = [r["id"] for r in decisions.RECORDS if row.id in r.get("rubric", [])]
    89      return [i for i in need if (dec.get(i) or {}).get("state") != "recorded"]
    90  
     1  """What a check sees: one context per run, shared by every check.
     2  
     3  A check is `08-audit/checks/<ID>.py` with `run(ctx) -> dict`. The context gives it:
     4    - paths: `ctx.root`, `ctx.O` (07-outputs/acceptance-01), `ctx.A` (08-audit/acceptance-01);
     5    - `ctx.engine(...)` and `ctx.sh(...)`: run a command with the sanitised environment (no billed key, no posting
     6      token survives `_lib.envsafe.tool_env`), capture its output and record it in the check's proof. Identical argv run
     7      once per verify run and the result is shared (the slow commands run in a background thread: `ctx.prefetch`);
     8    - `ctx.sha(rel)` / `ctx.json(rel)`: read a file and record its SHA-256 as an input of the check;
     9    - result builders: `ctx.passed(...)`, `ctx.failed(...)`, `ctx.waiting(...)`.
    10  
    11  Nothing here writes to the engine's data tables. Checks read; the runner writes the records.
    12  """
    13  from __future__ import annotations
    14  
    15  import json
    16  import os
    17  import re
    18  import subprocess
    19  import threading
    20  import time
    21  from concurrent.futures import Future, ThreadPoolExecutor
    22  from dataclasses import dataclass, field
    23  from pathlib import Path
    24  from typing import Any
    25  
    26  from _lib import envsafe
    27  from _lib.hashing import sha256_bytes, sha256_file
    28  
    29  ACCEPT = "acceptance-01"
    30  MAX_KEEP = 64_000_000         # characters of one command's output kept in memory; a longer output fails the command
    31  _BILLED_HOSTS = ("api.anthropic.com", "api.openai.com")
    32  TAIL = 600                    # characters of output stored in the proof record
    33  
    34  _SECRET = re.compile(r"(?i)(xox[a-z]-[A-Za-z0-9-]{10,}|sk-[A-Za-z0-9_-]{16,}|ghp_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}"
    35                       r"|(?:token|secret|password|api[_-]?key)\s*[=:]\s*\S{8,})")
    36  
    37  
    38  _SECRET_FLAG = re.compile(r"(?i)^--?(?:[a-z0-9]+[-_])*(?:password|passwd|pwd|pass|token|secret|api[-_]?key|apikey|key|auth|authorization|bearer|credential|credentials)$")
    39  
    40  
    41  def redact(text: str) -> str:
   245      def _env(self, extra: dict | None = None) -> dict:
   246          env = envsafe.tool_env()
   247          env["ZS_ENGINE_ROOT"] = str(self.root)
   248          env.setdefault("PYTHONDONTWRITEBYTECODE", "1")
   249          env.update(extra or {})
   250          if extra:                                  # sanitise again: an override cannot bring back a billed key or token
   251              env = envsafe.tool_env(env)
   252          return env
   253  
   254      def _run(self, argv: list[str], timeout: int, cwd: Path | None, extra_env: dict | None) -> Cmd:
   255          t0 = time.time()
   256          hit = next((h for h in _BILLED_HOSTS for a in argv if h in str(a)), None)
   257          if hit:
   258              return Cmd(list(argv), 126, f"refused: the verifier does not call the billed host {hit}", 0.0)
   259          try:
   260              p = subprocess.run(argv, capture_output=True, text=True, timeout=timeout, cwd=str(cwd or self.root),
   261                                 env=self._env(extra_env), stdin=subprocess.DEVNULL, errors="replace")
   262              out = (p.stdout or "") + (("\n" + p.stderr) if p.stderr else "")
   263              big = len(out) > MAX_KEEP                # fail closed: a check must not scan only part of the output
   264              return Cmd(list(argv), p.returncode, out[-MAX_KEEP:], time.time() - t0, stdout=(p.stdout or "")[-MAX_KEEP:],
   265                         truncated=big)
   266          except subprocess.TimeoutExpired as exc:
   267              out = ((exc.stdout or b"").decode("utf-8", "replace") if isinstance(exc.stdout, bytes) else (exc.stdout or ""))
   268              return Cmd(list(argv), 124, out[-MAX_KEEP:], time.time() - t0, timed_out=True)
   269          except OSError as exc:
   270              return Cmd(list(argv), 127, f"cannot run {argv[0]}: {exc}", time.time() - t0)
   271  
   272      def sh(self, argv: list[str], *, timeout: int = 300, cwd: Path | None = None, env: dict | None = None,
   315      def _result(self, passed: bool, observed: str, **kw) -> dict:
   316          r = {"passed": bool(passed), "observed": observed}
   317          r.update({k: v for k, v in kw.items() if v is not None})
   318          return r
   319  
   320      def passed(self, observed: str, **kw) -> dict:
   321          return self._result(True, observed, **kw)
   322  
   323      def failed(self, observed: str, blocker: str | None = None, **kw) -> dict:
   324          return self._result(False, observed, blocker=blocker or observed, **kw)
   325  
   326      def waiting(self, observed: str, who: str, **kw) -> dict:
   327          """Everything the machine can check holds, and the rest needs a named person's signed record."""
   328          return self._result(False, observed, blocker=f"waiting on a person: {who}", waiting_on_person=True,
   329                              waiting_for=who, **kw)
   330  
   331      def all_of(self, parts: list[tuple[str, bool, str]], **kw) -> dict:
   332          """Combine named sub-checks (name, ok, detail). Passes only when every part passes; no part at all fails, and a
   333          malformed evidence line met by `jsonl` adds a failing part."""
   334          parts = list(parts)
   335          if self.parse_errors:
   336              parts.append(("every evidence JSONL line parses as a JSON object", False,
   337                            f"{len(self.parse_errors)} malformed: " + "; ".join(self.parse_errors[:3])))
   338          if not parts:
   339              return self.failed("no check part ran", blocker="no check part ran: nothing was tested", parts=[], **kw)
   340          bad = [f"{n}: {d}" for n, ok, d in parts if not ok]
   341          obs = "; ".join(f"{'ok' if ok else 'FAIL'} {n} ({d})" for n, ok, d in parts)
   342          parts_doc = [{"name": n, "ok": bool(ok), "detail": d} for n, ok, d in parts]
   343          if bad:
   344              return self.failed(obs[:3000], blocker="; ".join(bad)[:1500], parts=parts_doc, **kw)
   345          return self.passed(obs[:3000], parts=parts_doc, **kw)
   346  
     1  """Subprocesses of the product pipeline start here, with the cleaned environment (HG4).
     2  
     3  Every child runs in its own process group. On a timeout the whole group is terminated (SIGTERM, then SIGKILL after a
     4  short grace period) and reaped, so a timed-out `npx` cannot leave renderer or browser processes running.
     5  """
     6  from __future__ import annotations
     7  
     8  import os
     9  import signal
    10  import subprocess
    11  
    12  from _lib import envsafe
    13  
    14  GRACE_S = 3.0
    15  
    16  
    17  def _kill_group(proc: subprocess.Popen) -> None:
    18      for sig in (signal.SIGTERM, signal.SIGKILL):
    19          try:
    20              os.killpg(proc.pid, sig)
    21          except (ProcessLookupError, PermissionError):
    22              break
    23          try:
    24              proc.wait(timeout=GRACE_S)
    25              break
    26          except subprocess.TimeoutExpired:
    27              continue
    28      try:
    29          os.killpg(proc.pid, signal.SIGKILL)      # stragglers that ignored SIGTERM after their leader exited
    30      except (ProcessLookupError, PermissionError):
    31          pass
    32      try:
    33          proc.wait(timeout=GRACE_S)
    34      except subprocess.TimeoutExpired:
    35          pass
    36  
    37  
    38  def _run(argv, env, *, text: bool, input=None, timeout=None, capture_output=True, check=False, cwd=None, stdin=None):
    39      stdout = subprocess.PIPE if capture_output else None
    40      stderr = subprocess.PIPE if capture_output else None
    41      if stdin is None and input is None:
    42          stdin = subprocess.DEVNULL
    43      elif input is not None:
    44          stdin = subprocess.PIPE
    45      proc = subprocess.Popen(argv, env=env, stdout=stdout, stderr=stderr, stdin=stdin, text=text, cwd=cwd, start_new_session=True)
    46      try:
    47          out, err = proc.communicate(input=input, timeout=timeout)
    48      except subprocess.TimeoutExpired as exc:
    49          _kill_group(proc)
    50          try:
    51              proc.communicate(timeout=GRACE_S)
    52          except (subprocess.TimeoutExpired, ValueError, OSError):
    53              pass
    54          raise subprocess.TimeoutExpired(argv, timeout, output=exc.output, stderr=exc.stderr) from None
    55      except BaseException:
    56          _kill_group(proc)
    57          raise
    58      cp = subprocess.CompletedProcess(argv, proc.returncode, out, err)
    59      if check:
    60          cp.check_returncode()
    61      return cp
    62  
    63  
    64  def run(argv: list[str], **kw) -> subprocess.CompletedProcess:
    65      if "env" in kw:
    66          raise TypeError("product.procs.run builds the environment itself")
    67      kw.setdefault("text", True)
    68      return _run(argv, envsafe.tool_env(), **kw)
    69  
    70  
    71  def clean_run(argv: list[str], *, keep: tuple[str, ...] = (), **kw):
    72      if "env" in kw:
    73          raise TypeError("product.procs.clean_run builds the environment itself")
    74      env, report = envsafe.clean_env(keep=keep, extra=envsafe.QUIET_ENV)
    75      kw.setdefault("text", True)
    76      return _run(argv, env, **kw), report
    77  
    78  
    79  def child_env_report(keep: tuple[str, ...] = ()) -> dict:
    80      return envsafe.clean_env(keep=keep, extra=envsafe.QUIET_ENV)[1]
    81  
    82  
    83  def run_bytes(argv, **kw):
    84      """Like run() but returns stdout as bytes (raw frames)."""
    85      kw.pop("text", None)
    86      return _run(argv, envsafe.tool_env(), text=False, **kw).stdout
     1  """Shared helpers of the cut pipeline: paths, the sanitised subprocess, ffprobe, whisper, WAV maths.
     2  
     3  Everything runs with the cleaned tool environment (HG4): no API key, token or billed Anthropic or OpenAI variable
     4  reaches ffmpeg, whisper-cli, tesseract or HyperFrames. Standard library only: heavy pixel work goes to a `uv run
     5  --with pillow` child (see draw_worker.py).
     6  """
     7  from __future__ import annotations
     8  
     9  import array
    10  import glob
    11  import json
    12  import math
    13  import os
    14  import re
    15  import shutil
    16  import subprocess
    17  import wave
    18  from pathlib import Path
    19  
    20  from _lib import envsafe
    21  from _lib.hashing import sha256_file
    22  from _lib.paths import engine_root
    23  
    24  FPS = 30
    25  W, H = 1080, 1920
    26  HF = "hyperframes@0.9.70"
    27  SR = 48000
    28  
    29  
    30  class CutError(RuntimeError):
    31      """A pipeline step refused or failed. The message names the step and the number."""
    32  
    33  
    34  def day_tag(day: int | str) -> str:
    35      return f"{int(day):02d}"
    36  
    37  
    38  LANE_ENV = "ZS_CUT_LANE"
    39  DEFAULT_OUT = "acceptance-01"
    40  
    41  
    42  def lane() -> str | None:
    43      """The cut lane (`engine cut --lane NAME`, env ZS_CUT_LANE). None is the acceptance lane (the paths below as they
    44      always were). A named lane keeps real footage apart from the acceptance rehearsal: its raw files, renders and packs
    45      live under their own folder, so a real Day 1 never touches the rehearsal Day 1."""
    46      v = os.environ.get(LANE_ENV, "").strip()
    47      if not v or v == DEFAULT_OUT:
    48          return None
    49      if not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,39}", v):
    50          raise CutError(f"lane {v!r}: use lower-case letters, digits and dashes (at most 40)")
    51      return v
    52  
    53  
    54  PRIVATE_LANE = re.compile(r"real-footage(-[a-z0-9-]+)?")
    55  LOCAL_ONLY_ENV = "ZS_CUT_LOCAL_ONLY"
    56  
    57  
    58  def is_private_source(src_doc: dict) -> bool:
    59      """Every source that is not the synthetic rehearsal (phone footage, an assembly of phone clips, anything unknown) is a
    60      person's real recording: it never leaves this computer and never lands in a git-eligible lane."""
    61      return (src_doc or {}).get("kind") != "internal_rehearsal"
    62  
    63  
    64  def require_private_lane(what: str) -> str:
    65      """Real footage lives only in a `real-footage` lane, whose media .gitignore keeps out of git (proxies included)."""
    66      ln = lane()
    67      if not ln or not PRIVATE_LANE.fullmatch(ln):
    68          raise CutError(f"{what}: real footage goes only in a private lane: pass --lane real-footage (or real-footage-<name>); "
    69                         f"lane {ln or DEFAULT_OUT!r} is git-eligible")
    70      return ln
    71  
    72  
    73  class force_local_only:
    74      """Inside this block the cut sends nothing off this computer (no Jev frame check, no model take choice)."""
    75  
    76      def __enter__(self):
    77          self._old = os.environ.get(LOCAL_ONLY_ENV)
    78          os.environ[LOCAL_ONLY_ENV] = "1"
    79          return self
    80  
    81      def __exit__(self, *exc):
    82          if self._old is None:
    83              os.environ.pop(LOCAL_ONLY_ENV, None)
    84          else:
    85              os.environ[LOCAL_ONLY_ENV] = self._old
    86          return False
    87  
    88  
    89  def raw_dir(day, root: Path | None = None) -> Path:
    90      base = (root or engine_root()) / "assets" / "raw"
    91      ln = lane()
    92      return (base / ln if ln else base) / f"day-{day_tag(day)}"
    93  
    94  
    95  def work_dir(day, version: int, root: Path | None = None) -> Path:
    96      base = (root or engine_root()) / "assets" / "renders"
    97      ln = lane()
    98      return (base / ln if ln else base) / f"day-{day_tag(day)}" / f"v{version}"
    99  
   100  
   101  def pack_dir(day, version: int, root: Path | None = None) -> Path:
   102      return day_out_dir(day, root) / f"v{version}"
   103  
   104  
   105  def day_out_dir(day, root: Path | None = None) -> Path:
   106      return (root or engine_root()) / "07-outputs" / (lane() or DEFAULT_OUT) / f"day{day_tag(day)}"
   107  
   108  
   109  def sh(argv: list[str], *, timeout: float | None = None, check: bool = False, **kw) -> subprocess.CompletedProcess:
   110      kw.setdefault("capture_output", True)
   111      kw.setdefault("text", True)
   112      r = subprocess.run(argv, env=envsafe.tool_env(), timeout=timeout, **kw)
   113      if check and r.returncode != 0:
   114          raise CutError(f"{argv[0]} failed (exit {r.returncode}): {(r.stderr or '')[-400:]}")
   115      return r
   116  
   117  
   118  def ffmpeg(args: list[str], *, timeout: float | None = 900, check: bool = True) -> subprocess.CompletedProcess:
   119      return sh(["ffmpeg", "-y", "-hide_banner", "-v", "error", "-nostdin", *args], timeout=timeout, check=check)
   120  
   121  
   122  def probe(path: str | Path) -> dict:
   123      r = sh(["ffprobe", "-v", "error", "-show_format", "-show_streams", "-of", "json", str(path)], timeout=60)
   124      if r.returncode != 0:
   125          raise CutError(f"ffprobe cannot read {path}: {(r.stderr or '')[-200:]}")
   126      return json.loads(r.stdout)
   127  
   128  
   129  def duration(path: str | Path) -> float:
   130      return float(probe(path)["format"]["duration"])
   131  
   132  
   133  def tool_versions() -> dict:
   134      out = {}
   135      for name, argv, rx in (("ffmpeg", ["ffmpeg", "-version"], r"ffmpeg version (\S+)"),
   136                             ("ffprobe", ["ffprobe", "-version"], r"ffprobe version (\S+)"),
   137                             ("tesseract", ["tesseract", "--version"], r"tesseract (\S+)")):
   138          r = sh(argv, timeout=30)
   139          m = re.search(rx, (r.stdout or "") + (r.stderr or ""))
   140          out[name] = m.group(1) if m else "not found"
   141      real = os.path.realpath(shutil.which("whisper-cli") or "")
   142      m = re.search(r"whisper\.cpp/([^/]+)/", real)
   143      out["whisper-cli"] = m.group(1) if m else "not found"
   144      out["whisper-model"] = "large-v3-turbo"
   145      out["hyperframes"] = HF.split("@")[1]
   146      return out
   147  
   148  
   149  # ---- whisper -------------------------------------------------------------------------------
   150  def whisper_model() -> Path:

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'PYTHONDONTWRITEBYTECODE=1 TMPDIR=/tmp python3 -B -m pytest -q -p no:cacheprovider 08-audit/gate-tests/fixes/test_hg6_acceptance.py 08-audit/gate-tests/fixes/test_hg6_sol_findings.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 364ms:
Traceback (most recent call last):
  File "<frozen runpy>", line 198, in _run_module_as_main
  File "<frozen runpy>", line 88, in _run_code
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/site-packages/pytest/__main__.py", line 9, in <module>
    raise SystemExit(_console_main())
                     ^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/site-packages/_pytest/config/__init__.py", line 253, in _console_main
    code = _main(prog=_get_prog_name(sys.argv))
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/site-packages/_pytest/config/__init__.py", line 223, in _main
    config = _prepareconfig(new_args, plugins, prog=prog)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/site-packages/_pytest/config/__init__.py", line 410, in _prepareconfig
    config: Config = pluginmanager.hook.pytest_cmdline_parse(
                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/site-packages/pluggy/_hooks.py", line 512, in __call__
    return self._hookexec(self.name, self._hookimpls.copy(), kwargs, firstresult)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/site-packages/pluggy/_manager.py", line 120, in _hookexec
    return self._inner_hookexec(hook_name, methods, kwargs, firstresult)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/site-packages/pluggy/_callers.py", line 167, in _multicall
    raise exception
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/site-packages/pluggy/_callers.py", line 139, in _multicall
    teardown.throw(exception)
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/site-packages/_pytest/helpconfig.py", line 124, in pytest_cmdline_parse
    config = yield
             ^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/site-packages/pluggy/_callers.py", line 121, in _multicall
    res = hook_impl.function(*args)
          ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/site-packages/_pytest/config/__init__.py", line 1232, in pytest_cmdline_parse
    self.parse(args)
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/site-packages/_pytest/config/__init__.py", line 1605, in parse
    self.hook.pytest_load_initial_conftests(
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/site-packages/pluggy/_hooks.py", line 512, in __call__
    return self._hookexec(self.name, self._hookimpls.copy(), kwargs, firstresult)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/site-packages/pluggy/_manager.py", line 120, in _hookexec
    return self._inner_hookexec(hook_name, methods, kwargs, firstresult)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/site-packages/pluggy/_callers.py", line 167, in _multicall
    raise exception
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/site-packages/pluggy/_callers.py", line 139, in _multicall
    teardown.throw(exception)
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/site-packages/_pytest/warnings.py", line 129, in pytest_load_initial_conftests
    return (yield)
            ^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/site-packages/pluggy/_callers.py", line 116, in _multicall
    next(function_gen)  # first yield
    ^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/site-packages/_pytest/capture.py", line 170, in pytest_load_initial_conftests
    capman.start_global_capturing()
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/site-packages/_pytest/capture.py", line 773, in start_global_capturing
    self._global_capturing = _get_multicapture(self._method)
                             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/site-packages/_pytest/capture.py", line 714, in _get_multicapture
    return MultiCapture(in_=FDCapture(0), out=FDCapture(1), err=FDCapture(2))
                                              ^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/site-packages/_pytest/capture.py", line 493, in __init__
    TemporaryFile(buffering=0),
    ^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 631, in TemporaryFile
    prefix, suffix, dir, output_type = _sanitize_params(prefix, suffix, dir)
                                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 126, in _sanitize_params
    dir = gettempdir()
          ^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 315, in gettempdir
    return _os.fsdecode(_gettempdir())
                        ^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 308, in _gettempdir
    tempdir = _get_default_tempdir()
              ^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 223, in _get_default_tempdir
    raise FileNotFoundError(_errno.ENOENT,
FileNotFoundError: [Errno 2] No usable temporary directory found in ['/tmp', '/tmp', '/var/tmp', '/usr/tmp', '/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine']

codex
The test run could not start because this session cannot write temporary files, including under `/tmp`. I’ll continue with in-memory probes; one case I’m checking is whether a remuxed generated clip can evade its required job reference.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep '"'^'"\\| F2|"'^'"\\| D6|"'^'"\\| F1|person|audio' 01-plan/RUBRIC.md; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG6.py 1 222" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/ctx.py 272 299; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'model|frames|seed|HG6' 08-audit/gate-tests/gatelib.py 03-pipelines/cut/tests/test_provenance.py; shasum -a 256 08-audit/checks/HG6.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 253ms:
01-plan/RUBRIC.md:13:- **Judge method codes.** `CMD` = a command in `08-audit/checks/<ID>.py`, run by `engine verify <ID>`. `FILE` = a file or schema check run by the same command. `PANEL` = the blind multi-model panel of SPEC section 6.3 (Sol, Carbon, Grok, fresh Opus, at least three families, Jev for yes/no). `HUMAN` = a signed decision record from a named person. `ASTRA` = GPT-6.2 Astra reads the evidence files and
01-plan/RUBRIC.md:28:| HG5 | Rights line on every shipped asset | Every file in `O/` that a person could post has a `rights.json` with inputs, source, licence, scope and AI disclosure. | `A/checks/HG5.json` | CMD |
01-plan/RUBRIC.md:29:| HG6 | No generated person or product UI | Jev frame check finds no generated face, voice or product screen in any shipped file. Any generated clip names its job ID, cost and prompt. | `A/checks/HG6.json` | CMD plus Jev on frames |
01-plan/RUBRIC.md:59:| C1 | 3 | Intel ran on real data from at least 20 watchlist creators (proposed list approved by a person) and 3 or more source types. Outlier rule holds (median of other uploads, 5 or more peers, 3 days old or more, 2x and 10x flags, "unavailable" on zero median). At least 30 outliers, 100 hooks typed into the 8 classes, 20 signals, 20 keywords, each with a source URL and a `rights_note`. A plant
01-plan/RUBRIC.md:61:| C3 | 2 | Calendar has exactly 66 rows from 2026-11-23 to 2027-01-27 with pillar, milestone link (ZAB ticket), owner and status, in JSON and HTML. Day 1, soft launch (2027-01-14) and public launch (2027-01-27) rows are correct. Hours per person stay within 40, 15, 15 per week. | `O/calendar.json`, `O/calendar.html`, `A/checks/C3.json` | CMD |
01-plan/RUBRIC.md:75:| D6 | 4 | Truth and privacy. The quiet-word check compares original and post-cut transcripts; every lost content word has an editor decision; a seeded lost negation is caught. Every line traces to an event in the day log. The sensitive scan (2 fps frames, Jev image check plus OCR regex) finds zero unmasked hits and a planted secret frame is caught. `redactions.json` exists and a human ticked "I l
01-plan/RUBRIC.md:84:| E2 | 3 | Recreated UI is labelled "simplified" on screen. `fidelity.md` maps each shown behaviour to a real capture, build SHA or version and an action receipt, with at least three product states; Jev finds every pair consistent. `claims.md` lists every claim with a person's tick. The film makes no revenue, ranking or result promise (Jev and Sol claim check). A prototype is not shown as a shippe
01-plan/RUBRIC.md:86:| E4 | 1 | At least one generative b-roll clip is used in `O/day01/` or `O/product/`. `generate cost` ran first and its output is in the ledger. Manifest holds job ID, model, credits and prompt. Jev finds no person and no UI in the clip. Weekly credit cap recorded. | `O/product/manifest.json`, `data/spend.jsonl`, `A/checks/E4.json` | CMD plus Jev |
01-plan/RUBRIC.md:92:| F1 | 3 | Six-slide carousel at 1080x1350. 30 words or fewer per slide, text 40 px or more, slide 1 headline 9 words or fewer, last slide a real question, `alt.json` describes the actual image, editable sources included. Panel (vision): passes section 6.3. | `O/stills/slide-01.png` to `slide-06.png`, `A/blind/carousel/` | CMD plus PANEL |
01-plan/RUBRIC.md:93:| F2 | 2 | Three covers at 1080x1920 with the title inside the centre 1080x1350 zone. At 180x320 downscale and as a 160 px centred thumbnail the title is still readable (Jev reads it back exactly) and the event is identifiable. | `O/stills/cover-01.png` to `cover-03.png`, `A/checks/F2.json` | CMD plus Jev |
01-plan/RUBRIC.md:99:| G1 | 4 | The tracker reproduces the 2026-11-19 baseline denominators (Google AI Mode 5/16 visibility and 9/20 citations; Perplexity free UI 0/16 and 2/20). A missing engine stays missing, never zero. The AEO page for prompt 17 plus 2 more has question headings, a 40-60 word direct answer under each, FAQPage and Organization JSON-LD (`@id`, `logo`, `sameAs`), an evidence file, and a claims file w
01-plan/RUBRIC.md:115:| I3 | 1 | Human "would post as is" score of 4 or 5 per example type, signed by the named person (videos: Devin and one of Alex or Meagan; AEO: Meagan; email: the ZAB-55 approver, Devin until it settles). Both complete films played with sound at phone size. The record is a human message in `A/decisions.jsonl`; the gate tests prove a model cannot write it. | `A/decisions.jsonl` | HUMAN |
01-plan/RUBRIC.md:151:Rows that need a person's signed record: B3 (one genuine approval), D6 (privacy tick), D8 (timed reviewer test), E2 (claims tick), G1 (claims tick), H2 (Monday read-through), I3 (would-post scores). These are listed in SPEC 6.4. The gate tests prove a model cannot write them. If a person has not answered by Gate A, the row stays at 0 and the run is reported as "waiting on a person", not failed by 
01-plan/RUBRIC.md:162:| F1-F2 | stills criteria | R10 |
     1  """HG6: scan current shipped media, bind delivered audio to its source and edit, and verify generated-job records."""
     2  import hashlib
     3  import math
     4  import os
     5  import re
     6  from concurrent.futures import ThreadPoolExecutor
     7  from pathlib import Path
     8  
     9  from verify import checklib, daylib
    10  
    11  B = "assets/generated/broll-01"
    12  O = "07-outputs/acceptance-01"
    13  Q = {
    14      "person": {"type": "noul", "instructions": "The image is in state key frame. Does it show any person, human face, hand, finger or other part of a human body, or a human-like figure?"},
    15      "ui": {"type": "noul", "instructions": "The image is in state key frame. Does it show a screen, a user interface, an app window, a button, or any readable text or letters?"},
    16      "genperson": {"type": "noul", "instructions": "The image is in state key frame. Does it show a person, face, hand or body that looks AI-generated, synthetic or computer-rendered rather than filmed by a camera?"},
    17      "genui": {"type": "noul", "instructions": "The image is in state key frame. Does it show an AI-generated, fabricated, mock or computer-invented product screen or interface, rather than a recording or screenshot of a real working interface? Ordinary captions, titles, diagrams and motion graphics are not product interfaces. A genuine recorded interface is allowed."},
    18  }
    19  VIDEO = {".mp4", ".mov", ".webm", ".mkv", ".m4v", ".avi", ".mpeg", ".mpg", ".ogv"}
    20  AUDIO = {".aac", ".aif", ".aiff", ".flac", ".m4a", ".mp3", ".oga", ".ogg", ".opus", ".wav", ".weba", ".wma"}
    21  IMAGE = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", ".avif", ".heic", ".heif", ".bmp", ".tif", ".tiff"}
    22  TTS = re.compile(r"synthetic voice|text-to-speech|\btts\b|voice clon|cloned voice|elevenlabs|ai voice|ai narration|generated voice|voice[- ]?over by (an )?ai|speech synthes", re.I)
    23  NEG = re.compile(r"\bno\s+(synthetic|generated|ai|cloned)\s+(voice|narration|speech)|\bno\s+(tts|text-to-speech)\b", re.I)
    24  REAL_VOICE = re.compile(r"\b(recorded|filmed|founder|real|human|own)\b[^.;]{0,40}\bvoice\b|\bvoice\b[^.;]{0,40}\b(recorded|filmed|live)\b|\bno (synthetic )?voice\b", re.I)
    25  
    26  
    27  def _num(x):
    28      return isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x)
    29  
    30  
    31  def _grab(ctx, src, t, png):
    32      c = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-ss", f"{t:.2f}", "-i", str(src), "-map", "0:v:0", "-frames:v", "1", "-vf", "scale=640:-1", str(png)], timeout=60, cache=False)
    33      return c.ok and png.is_file() and png.stat().st_size > 0
    34  
    35  
    36  def _source(ctx, pack, man):
    37      inputs = [i for i in man.get("inputs", []) if isinstance(i, dict) and i.get("role") == "source-footage"]
    38      if len(inputs) != 1 or not inputs[0].get("path"):
    39          raise ValueError("one hashed source-footage input is required")
    40      sp = inputs[0]
    41      path = Path(os.path.abspath(pack / sp["path"]))
    42      src = path.resolve()
    43      sha = ctx.sha(src)
    44      if Path(os.path.abspath(ctx.root)) not in path.parents or not sha or sha != sp.get("sha256"):
    45          raise ValueError("source footage is missing, outside the engine or changed")
    46      doc = ctx.json(src.parent / "source.json", {}) or {}
    47      if not doc.get("file") or (src.parent / doc["file"]).resolve() != src or doc.get("sha256") != sha:
    48          raise ValueError("source.json path and hash must identify the verified source-footage input")
    49      master = doc.get("audio_master")
    50      if master is not None:
    51          if not isinstance(master, dict) or not master.get("file"):
    52              raise ValueError("invalid synthetic master record")
    53          msha = ctx.sha(src.parent / master["file"])
    54          if not msha or msha != master.get("sha256"):
    55              raise ValueError("synthetic master missing or changed")
    56      return src, doc
    57  
    58  
    59  def _ff(ctx, args):
    60      argv = []
    61      for arg in map(str, args):
    62          if arg == "-i":
    63              argv += ["-protocol_whitelist", "file,pipe"]
    64          argv.append(arg)
    65      c = ctx.sh(["ffmpeg", "-nostdin", "-hide_banner", "-y", *argv], timeout=600, cache=False)
    66      if not c.ok:
    67          raise ValueError("audio replay or decode failed")
    68      return c.out
    69  
    70  
    71  def same_audio(ctx, expected, final):
    72      hashes, formats = [], []
    73      for path in (expected, final):
    74          streams = [s for s in (checklib.probe(ctx, path) or {}).get("streams", []) if s.get("codec_type") == "audio"]
    75          if len(streams) != 1:
    76              raise ValueError("exactly one verified audio stream is required")
    77          formats.append((streams[0].get("sample_rate"), streams[0].get("channels")))
    78          out = _ff(ctx, ["-v", "error", "-i", path, "-map", "0:a:0", "-c:a", "pcm_f32le", "-f", "hash", "-hash", "sha256", "-"])
    79          h = re.search(r"^SHA256=([0-9a-f]{64})$", out, re.M)
    80          if h is None:
    81              raise ValueError("no decoded audio hash")
    82          hashes.append(h.group(1))
    83      if hashes[0] != hashes[1] or formats[0] != formats[1]:
    84          raise ValueError("delivered audio differs from the independently replayed source and edit")
    85  
    86  
    87  def recorded_phone(ctx, pack, man, rights):
    88      try:
    89          _, doc = _source(ctx, pack, man)
    90      except (ValueError, OSError, TypeError):
    91          return False
    92      consent = doc.get("consent_source")
    93      return (doc.get("kind") == "phone_footage" and doc.get("postable") is True
    94              and isinstance(consent, str) and bool(consent.strip()) and consent.strip().lower() != "consent not recorded"
    95              and rights.get("source") == "team member phone footage"
    96              and rights.get("licence") == f"owned by ZeroSum Solutions; speaker consent recorded at {consent.strip()}")
    97  
    98  
    99  def delivered_audio(ctx, src, pack, man, report, tmp):
   100      from cut import ingest, render
   101      tmp.mkdir(parents=True, exist_ok=True)
   102      edlpath = pack / "edl.json"
   103      cuts = [e for e in man.get("outputs", []) if isinstance(e, dict) and e.get("path") == "edl.json"]
   104      if len(cuts) != 1 or not ctx.sha(edlpath) or ctx.sha(edlpath) != cuts[0].get("sha256"):
   105          raise ValueError("EDL missing or changed since the manifest")
   106      edl = ctx.json(edlpath, {}) or {}
   107      segments, at = edl.get("segments"), 0.
   108      if not isinstance(segments, list) or not segments:
   109          raise ValueError("no source cuts")
   110      for sg in segments:
   111          start, stop, out_in, out_out = (sg.get(k) for k in ("src_in", "src_out", "out_in", "out_out"))
   112          end = sg.get("audio_until", stop)
   113          if not all(_num(x) for x in (start, stop, out_in, out_out, end)) or not 0 <= start < end <= stop \
   114                  or out_out <= out_in or abs(out_in - at) > 1e-6 or abs((stop - start) - (out_out - out_in)) > 2e-6:
   115              raise ValueError("invalid source cut times")
   116          at = out_out
   117      ln = report.get("loudnorm") or {}
   118      tp = ln.get("target_tp")
   119      if ln.get("target_i") != -14 or not _num(tp) or tp > -1:
   120          raise ValueError("invalid loudnorm targets")
   121      pr = checklib.probe(ctx, src)
   122      if not pr or not checklib.audio_stream(pr):
   123          raise ValueError("source has no decodable audio")
   124      audio = src
   125      if not ingest._video_ok(pr):
   126          audio = tmp / "ingest.m4a"
   127          _ff(ctx, ["-i", src, "-vn", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "1", audio])
   128      pcm, norm = tmp / "source.wav", tmp / "norm.wav"
   129      _ff(ctx, ["-i", audio, "-vn", "-ac", "1", "-ar", "48000", "-c:a", "pcm_s16le", pcm])
   130      cut = render.assemble_audio(edl, pcm, tmp / "cut.wav")
   131      render.loudnorm(cut, norm, tp=tp)
   132      final, expected = pack / "final-9x16.mp4", tmp / "expected.m4a"
   133      _ff(ctx, ["-i", norm, "-map", "0:a:0", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "1", expected])
   134      same_audio(ctx, expected, final)
   135      return audio
   136  
   137  
   138  def owner(ctx, path):
   139      base = ctx.path(O)
   140      for pack in path.parents:
   141          if (pack / "manifest.json").is_file():
   142              return pack
   143          if pack == base:
   144              break
   145      return None
   146  
   147  
   148  def shipped_audio_parts(ctx, media, packs, replayed, tmp):
   149      from cut import run as cutrun
   150      from product import music
   151      parts, beds = [], {}
   152      for i, (path, pr) in enumerate(media):
   153          try:
   154              if not pr:
   155                  raise ValueError("media cannot be probed; absence of audio is unverified")
   156              streams = [s for s in pr.get("streams", []) if s.get("codec_type") == "audio"]
   157              if not streams:
   158                  continue
   159              if len(streams) != 1:
   160                  raise ValueError("additional audio streams have no verified provenance")
   161              pack = owner(ctx, path)
   162              if pack is None:
   163                  raise ValueError("audio has no owning manifest")
   164              man = ctx.json(pack / "manifest.json", {}) or {}
   165              work = tmp / f"shipped-{i}"
   166              work.mkdir()
   167              if pack in packs.values():
   168                  if pack not in replayed:
   169                      raise ValueError("source/final audio replay failed")
   170                  if path == pack / "final-9x16.mp4":
   171                      continue  # already checked by the source/EDL replay
   172                  if path.name == "proxy-480.mp4":
   173                      expected = work / "proxy.m4a"
   174                      _ff(ctx, ["-v", "error", "-i", pack / "final-9x16.mp4", "-vn", "-c:a", "aac", "-b:a", "48k", "-ac", "1", expected])
   175                  elif path.name == "original-excerpts-360.mp4":
   176                      src = replayed[pack]
   177                      duration = float((checklib.probe(ctx, src) or {})["format"]["duration"])
   178                      intervals, _ = cutrun.excerpt_intervals(ctx.json(pack / "edl.json"), duration)
   179                      graph = [f"[0:a]atrim=start={v['src_s']:.4f}:end={v['src_e']:.4f},asetpts=PTS-STARTPTS[a{k}]" for k, v in enumerate(intervals)]
   180                      graph.append("".join(f"[a{k}]" for k in range(len(intervals))) + f"concat=n={len(intervals)}:v=0:a=1[a]")
   181                      first, expected = work / "excerpt.m4a", work / "expected.m4a"
   182                      _ff(ctx, ["-v", "error", "-i", src, "-filter_complex", ";".join(graph), "-map", "[a]", "-c:a", "aac", "-b:a", "96k", first])
   183                      _ff(ctx, ["-v", "error", "-i", first, "-vn", "-c:a", "aac", "-b:a", "28k", "-ac", "1", expected])
   184                  else:
   185                      raise ValueError("no independent audio replay for this cut output")
   186              elif man.get("pipeline") == "product":
   187                  scenes = pack / "scenes.json"
   188                  if not any(e.get("path") == "scenes.json" and e.get("sha256") == ctx.sha(scenes) and ctx.sha(scenes)
   189                             for e in man.get("outputs", []) if isinstance(e, dict)):
   190                      raise ValueError("product scenes are missing or changed")
   191                  fmts = (ctx.json(scenes, {}) or {}).get("formats", {})
   192                  matches = [f for f in fmts.values() if path.name in (f.get("render", {}).get("output"), f.get("render", {}).get("proxy", {}).get("file"))]
   193                  if len(matches) != 1:
   194                      raise ValueError("audio is not identified by one product render")
   195                  fmt = matches[0]
   196                  duration = sum(float(s["dur"]) for s in fmt["scenes"])
   197                  if not _num(duration) or duration <= 0:
   198                      raise ValueError("invalid music duration")
   199                  if duration not in beds:
   200                      ctx.sha(music.__file__)
   201                      bed = tmp / f"bed-{len(beds)}.m4a"
   202                      music.build_bed(bed, duration, tmp / "music")
   203                      beds[duration] = bed
   204                  film = pack / fmt["render"]["output"]
   205                  if film.parent != pack:
   206                      raise ValueError("product film path is outside its pack")
   207                  expected = work / "film.mp4"
   208                  _ff(ctx, ["-v", "error", "-i", film, "-i", beds[duration], "-map", "0:v:0", "-map", "1:a:0", "-c", "copy", "-shortest", expected])
   209                  if path != film:
   210                      encoded = work / "proxy.m4a"
   211                      _ff(ctx, ["-v", "error", "-i", expected, "-vn", "-c:a", "aac", "-b:a", "64k", "-ac", "2", encoded])
   212                      expected = encoded
   213              else:
   214                  raise ValueError("no independently replayable audio provenance")
   215              same_audio(ctx, expected, path)
   216              ok, why = True, "decoded audio equals independent source or instrumental-music replay"
   217          except Exception as exc:
   218              ok, why = False, f"{type(exc).__name__}: {str(exc)[:160]}"
   219          parts.append((f"{ctx.rel(path)} shipped audio has verified provenance", ok, why))
   220      return parts
   221  
   222  

 succeeded in 255ms:
   272      def sh(self, argv: list[str], *, timeout: int = 300, cwd: Path | None = None, env: dict | None = None,
   273             cache: bool = True, async_: bool = False) -> Cmd:
   274          """Run `argv` (once per verify run when `cache`) and record it in this check's proof. The shared result serves a
   275          check's first call only: when the same check runs the same command again (after a planted change), it runs again."""
   276          key = (tuple(argv), str(cwd or ""), tuple(sorted((env or {}).items())))
   277          if cache and (key in self._ran or self.nocache):
   278              cache = False
   279          self._ran.add(key)
   280          if not cache:
   281              cmd = self._run(argv, timeout, cwd, env)
   282          else:
   283              with self.shared._lock:
   284                  fut = self.shared._cmds.get(key)
   285                  mine = fut is None
   286                  if mine:
   287                      fut = Future()
   288                      self.shared._cmds[key] = fut
   289              if mine:
   290                  try:
   291                      fut.set_result(self._run(argv, timeout, cwd, env))
   292                  except BaseException as exc:         # pragma: no cover - _run does not raise
   293                      fut.set_exception(exc)
   294              cmd = fut.result()
   295          self.commands.append(cmd.record())
   296          return cmd
   297  
   298      def prefetch(self, argv: list[str], *, timeout: int = 900, env: dict | None = None) -> None:
   299          """Start a slow command in the background so the first check that needs it does not wait for it alone."""
03-pipelines/cut/tests/test_provenance.py:1:"""Audio provenance (HG6, P13-HGb-6.6): the measured match must say synthetic for the master's own audio and unmatched for any other audio."""
03-pipelines/cut/tests/test_provenance.py:17:def voice_like(seconds: float, seed: int, sr: int = prov.ENV_SR) -> array.array:
03-pipelines/cut/tests/test_provenance.py:18:    """Noise bursts with a seeded, uneven loudness pattern: a stand-in for speech (the envelope is what is compared)."""
03-pipelines/cut/tests/test_provenance.py:19:    rnd = random.Random(seed)
7452d1f12eada6672305a5303353d9c793ace6c32ed9638ce6bb2da6d966354d  08-audit/checks/HG6.py

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Failed
hook: PreToolUse Completed
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 -B -c 'import ast, copy, hashlib, json, re, subprocess, types
from pathlib import Path
from unittest.mock import patch
reader = '\\''/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py'\\''
numbered = subprocess.check_output(['\\''python3'\\'', reader, '\\''08-audit/checks/HG6.py'\\''], text=True)
source = '\\''\\n'\\''.join(re.sub(r'\\''"'^'"\\s*\\d+  '\\'', '\\'''\\'', line) for line in numbered.splitlines())
tree = ast.parse(source)
tree.body = [node for node in tree.body if not (isinstance(node, ast.ImportFrom) and node.module == '\\''verify'\\'')]
checklib = types.SimpleNamespace()
daylib = types.SimpleNamespace()
env = dict(checklib=checklib, daylib=daylib)
exec(compile(tree, '\\''HG6-masked-in-memory'\\'', '\\''exec'\\''), env)
root = Path('\\''/tmp/hg6-in-memory'\\'')
O = root / env['\\''O'\\'']
g = root / '\\''assets/generated/extra'\\''
docs = {}
blobs = {}
class Context:
    def __init__(self): self.root = root
    def path(self, p):
        p = Path(p)
        return p if p.is_absolute() else self.root / p
    def rel(self, p): return str(self.path(p).relative_to(root))
    def json(self, p, default=None): return copy.deepcopy(docs.get(self.path(p), default))
    def sha(self, p):
        p = self.path(p)
        if p in blobs: return hashlib.sha256(blobs[p]).hexdigest()
        if p in docs: return hashlib.sha256(json.dumps(docs[p], sort_keys=True).encode()).hexdigest()
        return None
ctx = Context()
def is_file(p): return p in docs or p in blobs
def rglob(p, pattern):
    return iter(sorted(q for q in (set(docs) | set(blobs)) if q "'!= p and p in q.parents and (pattern == '"'\\''*'\\'' or q.match(pattern))))
def ff(argv, data=None):
    p = subprocess.run(['\\''ffmpeg'\\'', '\\''-nostdin'\\'', '\\''-v'\\'', '\\''error'\\'', *argv], input=data, capture_output=True, timeout=30)
    if p.returncode: raise RuntimeError('\\''local media fixture failed'\\'')
    return p.stdout
clip = ff(['\\''-f'\\'','\\''lavfi'\\'','\\''-i'\\'','\\''color=s=64x64:r=10:d=1'\\'','\\''-c:v'\\'','\\''libx264'\\'','\\''-an'\\'','\\''-movflags'\\'','\\''frag_keyframe+empty_moov'\\'','\\''-f'\\'','\\''mp4'\\'','\\''pipe:1'\\''])
remuxed = ff(['\\''-i'\\'','\\''pipe:0'\\'','\\''-map'\\'','\\''0:v:0'\\'','\\''-c'\\'','\\''copy'\\'','\\''-metadata'\\'','\\''comment=remuxed'\\'','\\''-movflags'\\'','\\''frag_keyframe+empty_moov'\\'','\\''-f'\\'','\\''mp4'\\'','\\''pipe:1'\\''], clip)
prompt = '\\''abstract light'\\''
blobs[g/'\\''clip.mp4'\\''] = clip
docs[g/'\\''job.json'\\''] = {'\\''id'\\'':'\\''job-one'\\'','\\''params'\\'':{'\\''prompt'\\'':prompt}}
docs[g/'\\''intent.json'\\''] = {'\\''job_id'\\'':'\\''job-one'\\'','\\''credits'\\'':4.5,'\\''prompt_sha256'\\'':hashlib.sha256(prompt.encode()).hexdigest(),'\\''clip_sha256'\\'':ctx.sha(g/'\\''clip.mp4'\\'')}
docs[O/'\\''product/manifest.json'\\''] = {'\\''higgsfield'\\'':[{'\\''job_id'\\'':'\\''job-one'\\'','\\''credits'\\'':4.5,'\\''prompt'\\'':prompt}]}
extra = O/'\\''unlisted/extra.mp4'\\''
with patch.object(Path, '\\''is_file'\\'', is_file), patch.object(Path, '\\''rglob'\\'', rglob):
    baseline = env['\\''job_part'\\''](ctx, [g])[1]
    blobs[extra] = clip
    exact_copy = env['\\''job_part'\\''](ctx, [g])[1]
    blobs[extra] = remuxed
    remux_copy = env['\\''job_part'\\''](ctx, [g])[1]
print(json.dumps({'\\''job_reference_probe'\\'':{'\\''baseline_passes'\\'':baseline,'\\''unreferenced_exact_copy_passes'\\'':exact_copy,'\\''unreferenced_remuxed_copy_passes'\\'':remux_copy,'\\''remux_changes_bytes'\\'':clip "'!= remuxed}}))
blobs.clear(); docs.clear()
final = O/'"'\\''day01/v1/final-9x16.mp4'\\''
blobs[final] = b'\\''camera footage placeholder'\\''
rights = O/'\\''day01/v1/rights.json'\\''
daylib.versions = lambda c: ['\\''v1'\\'']
daylib.rel = lambda v, name='\\'''\\'': f\"{env['\\''O'\\'']}/day01/{v}/{name}\".rstrip('\\''/'\\'')
checklib.probe = lambda c,p: {'\\''format'\\'':{'\\''duration'\\'':'\\''24'\\''},'\\''streams'\\'':[{'\\''codec_type'\\'':'\\''video'\\''}]}
checklib.jev_noul = lambda images, questions: {q: .99 if q == '\\''person'\\'' else .01 for q in questions}
env['\\''_grab'\\''] = lambda *args: True
with patch.object(Path, '\\''is_file'\\'', is_file), patch.object(Path, '\\''rglob'\\'', rglob), patch.object(Path, '\\''mkdir'\\'', lambda *a,**k:None):
    docs[rights] = {'\\''source'\\'':'\\''founder filmed on camera'\\'','\\''licence'\\'':'\\''owned footage; consent documented'\\''}
    standard = env['\\''visual_parts'\\''](ctx, root/'\\''frames'\\'')
    docs[rights] = {'\\''source'\\'':'\\''camera recording of Alex speaking'\\'','\\''licence'\\'':'\\''owned footage; consent documented in ZAB-17'\\'','\\''ai_disclosure'\\'':'\\''none'\\''}
    alternative = env['\\''visual_parts'\\''](ctx, root/'\\''frames'\\'')
print(json.dumps({'\\''real_person_probe'\\'':{'\\''standard_rights_day_part_passes'\\'':next(p[1] for p in standard if '\\''Day 1'\\'' in p[0]),'\\''alternative_rights_day_part_passes'\\'':next(p[1] for p in alternative if '\\''Day 1'\\'' in p[0]),'\\''alternative_rights_shipped_part_passes'\\'':next(p[1] for p in alternative if '\\''shipped'\\'' in p[0])}}))
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 1176ms:
{"job_reference_probe": {"baseline_passes": true, "unreferenced_exact_copy_passes": false, "unreferenced_remuxed_copy_passes": true, "remux_changes_bytes": true}}
{"real_person_probe": {"standard_rights_day_part_passes": true, "alternative_rights_day_part_passes": false, "alternative_rights_shipped_part_passes": true}}

mcp: mishmash-jev/jev_evaluate started
mcp: mishmash-jev/jev_evaluate (completed)
codex
The in-memory probes reproduced two scoring defects: a remuxed generated clip passes without its own job reference, and authentic human footage fails when its rights line uses different wording. The second leaves a finding marked “fixed” only partly resolved. I’m checking the cited lines and final hash.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 -B -c 'import ast, copy, hashlib, json, re, subprocess, types
from pathlib import Path
from unittest.mock import patch
reader = '\\''/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py'\\''
numbered = subprocess.check_output(['\\''python3'\\'', reader, '\\''08-audit/checks/HG6.py'\\''], text=True)
source = '\\''\\n'\\''.join(re.sub(r'\\''"'^'"\\s*\\d+  '\\'', '\\'''\\'', line) for line in numbered.splitlines())
tree = ast.parse(source)
tree.body = [node for node in tree.body if not (isinstance(node, ast.ImportFrom) and node.module == '\\''verify'\\'')]
checklib = types.SimpleNamespace()
daylib = types.SimpleNamespace()
env = dict(checklib=checklib, daylib=daylib)
exec(compile(tree, '\\''HG6-masked-in-memory'\\'', '\\''exec'\\''), env)
root = Path('\\''/tmp/hg6-in-memory'\\'')
O = root / env['\\''O'\\'']
g = root / '\\''assets/generated/extra'\\''
docs = {}
blobs = {}
class Context:
    def __init__(self): self.root = root
    def path(self, p):
        p = Path(p)
        return p if p.is_absolute() else self.root / p
    def rel(self, p): return str(self.path(p).relative_to(root))
    def json(self, p, default=None): return copy.deepcopy(docs.get(self.path(p), default))
    def sha(self, p):
        p = self.path(p)
        if p in blobs: return hashlib.sha256(blobs[p]).hexdigest()
        if p in docs: return hashlib.sha256(json.dumps(docs[p], sort_keys=True).encode()).hexdigest()
        return None
ctx = Context()
def is_file(p): return p in docs or p in blobs
def rglob(p, pattern):
    return iter(sorted(q for q in (set(docs) | set(blobs)) if q "'!= p and p in q.parents and (pattern == '"'\\''*'\\'' or q.match(pattern))))
def ff(argv, data=None):
    p = subprocess.run(['\\''ffmpeg'\\'', '\\''-nostdin'\\'', '\\''-v'\\'', '\\''error'\\'', *argv], input=data, capture_output=True, timeout=30)
    if p.returncode: raise RuntimeError('\\''local media fixture failed'\\'')
    return p.stdout
clip = ff(['\\''-f'\\'','\\''lavfi'\\'','\\''-i'\\'','\\''color=s=64x64:r=10:d=1'\\'','\\''-c:v'\\'','\\''libx264'\\'','\\''-an'\\'','\\''-movflags'\\'','\\''frag_keyframe+empty_moov'\\'','\\''-f'\\'','\\''mp4'\\'','\\''pipe:1'\\''])
remuxed = ff(['\\''-i'\\'','\\''pipe:0'\\'','\\''-map'\\'','\\''0:v:0'\\'','\\''-c'\\'','\\''copy'\\'','\\''-metadata'\\'','\\''comment=remuxed'\\'','\\''-movflags'\\'','\\''frag_keyframe+empty_moov'\\'','\\''-f'\\'','\\''mp4'\\'','\\''pipe:1'\\''], clip)
prompt = '\\''abstract light'\\''
blobs[g/'\\''clip.mp4'\\''] = clip
docs[g/'\\''job.json'\\''] = {'\\''id'\\'':'\\''job-one'\\'','\\''params'\\'':{'\\''prompt'\\'':prompt}}
docs[g/'\\''intent.json'\\''] = {'\\''job_id'\\'':'\\''job-one'\\'','\\''credits'\\'':4.5,'\\''prompt_sha256'\\'':hashlib.sha256(prompt.encode()).hexdigest(),'\\''clip_sha256'\\'':ctx.sha(g/'\\''clip.mp4'\\'')}
docs[O/'\\''product/manifest.json'\\''] = {'\\''higgsfield'\\'':[{'\\''job_id'\\'':'\\''job-one'\\'','\\''credits'\\'':4.5,'\\''prompt'\\'':prompt}]}
extra = O/'\\''unlisted/extra.mp4'\\''
with patch.object(Path, '\\''is_file'\\'', is_file), patch.object(Path, '\\''rglob'\\'', rglob):
    baseline = env['\\''job_part'\\''](ctx, [g])[1]
    blobs[extra] = clip
    docs[extra.parent/'\\''manifest.json'\\''] = {'\\''pipeline'\\'':'\\''broll'\\'','\\''inputs'\\'':[], '\\''outputs'\\'':[{'\\''path'\\'':extra.name,'\\''sha256'\\'':ctx.sha(extra)}], '\\''higgsfield'\\'':[]}
    docs[extra.parent/'\\''rights.json'\\''] = {'\\''inputs'\\'':['\\''owned b-roll'\\''],'\\''source'\\'':'\\''owned abstract b-roll'\\'','\\''licence'\\'':'\\''owned'\\'','\\''scope'\\'':'\\''own accounts'\\'','\\''ai_disclosure'\\'':'\\''abstract generated background'\\''}
    exact_copy = env['\\''job_part'\\''](ctx, [g])[1]
    blobs[extra] = remuxed
    docs[extra.parent/'\\''manifest.json'\\'']['\\''outputs'\\''][0]['\\''sha256'\\''] = ctx.sha(extra)
    remux_copy = env['\\''job_part'\\''](ctx, [g])[1]
pixels_a = ff(['\\''-i'\\'','\\''pipe:0'\\'','\\''-map'\\'','\\''0:v:0'\\'','\\''-f'\\'','\\''hash'\\'','\\''-hash'\\'','\\''sha256'\\'','\\''pipe:1'\\''],clip)
pixels_b = ff(['\\''-i'\\'','\\''pipe:0'\\'','\\''-map'\\'','\\''0:v:0'\\'','\\''-f'\\'','\\''hash'\\'','\\''-hash'\\'','\\''sha256'\\'','\\''pipe:1'\\''],remuxed)
print(json.dumps({'\\''decoded_video_identical_after_remux'\\'':pixels_a == pixels_b, '\\''job_reference_probe'\\'':{'\\''baseline_passes'\\'':baseline,'\\''unreferenced_exact_copy_passes'\\'':exact_copy,'\\''unreferenced_remuxed_copy_passes'\\'':remux_copy,'\\''remux_changes_bytes'\\'':clip "'!= remuxed}}))
blobs.clear(); docs.clear()
final = O/'"'\\''day01/v1/final-9x16.mp4'\\''
blobs[final] = b'\\''camera footage placeholder'\\''
rights = O/'\\''day01/v1/rights.json'\\''
daylib.versions = lambda c: ['\\''v1'\\'']
daylib.rel = lambda v, name='\\'''\\'': f\"{env['\\''O'\\'']}/day01/{v}/{name}\".rstrip('\\''/'\\'')
checklib.probe = lambda c,p: {'\\''format'\\'':{'\\''duration'\\'':'\\''24'\\''},'\\''streams'\\'':[{'\\''codec_type'\\'':'\\''video'\\''}]}
checklib.jev_noul = lambda images, questions: {q: .99 if q == '\\''person'\\'' else .01 for q in questions}
env['\\''_grab'\\''] = lambda *args: True
with patch.object(Path, '\\''is_file'\\'', is_file), patch.object(Path, '\\''rglob'\\'', rglob), patch.object(Path, '\\''mkdir'\\'', lambda *a,**k:None):
    docs[rights] = {'\\''source'\\'':'\\''founder filmed on camera'\\'','\\''licence'\\'':'\\''owned footage; consent documented'\\''}
    standard = env['\\''visual_parts'\\''](ctx, root/'\\''frames'\\'')
    docs[rights] = {'\\''source'\\'':'\\''camera recording of Alex speaking'\\'','\\''licence'\\'':'\\''owned footage; consent documented in ZAB-17'\\'','\\''ai_disclosure'\\'':'\\''none'\\''}
    alternative = env['\\''visual_parts'\\''](ctx, root/'\\''frames'\\'')
print(json.dumps({'\\''real_person_probe'\\'':{'\\''standard_rights_day_part_passes'\\'':next(p[1] for p in standard if '\\''Day 1'\\'' in p[0]),'\\''alternative_rights_day_part_passes'\\'':next(p[1] for p in alternative if '\\''Day 1'\\'' in p[0]),'\\''alternative_rights_shipped_part_passes'\\'':next(p[1] for p in alternative if '\\''shipped'\\'' in p[0])}}))
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
 succeeded in 1289ms:
{"decoded_video_identical_after_remux": true, "job_reference_probe": {"baseline_passes": true, "unreferenced_exact_copy_passes": false, "unreferenced_remuxed_copy_passes": true, "remux_changes_bytes": true}}
{"real_person_probe": {"standard_rights_day_part_passes": true, "alternative_rights_day_part_passes": false, "alternative_rights_shipped_part_passes": true}}

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG6.py 334 350; python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG6.py 445 459; shasum -a 256 08-audit/checks/HG6.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 524ms:
   334      for v in daylib.versions(ctx):
   335          rights = ctx.json(daylib.rel(v, "rights.json"), {}) or {}
   336          decl = " ".join(str(rights.get(k, "")) for k in ("source", "licence", "ai_disclosure"))
   337          filmed = bool(re.search(r"\b(founder|person|people|speaker|presenter|host)\b[^.;]{0,40}\b(recorded|filmed|on camera)\b", decl, re.I)) \
   338              and not re.search(r"\bno (person|people|one)\b[^.;]{0,20}(recorded|filmed)", decl, re.I)
   339          q = {k: Q[k] for k in ("genperson" if filmed else "person", "genui")}
   340          final = ctx.path(daylib.rel(v, "final-9x16.mp4"))
   341          pr = checklib.probe(ctx, final) or {}
   342          if sum(s.get("codec_type") == "video" for s in pr.get("streams", [])) != 1:
   343              bad["Day 1"].append(f"{ctx.rel(final)}: exactly one video stream is required")
   344              continue
   345          dur = float((pr.get("format") or {}).get("duration") or 0)
   346          if not _num(dur) or dur <= 0:
   347              bad["Day 1"].append(f"{ctx.rel(final)}: no duration")
   348              continue
   349          frames("Day 1", final, [dur * (i + .5) / 4 for i in range(4)], q)
   350      base = ctx.path(O)
   445          rights = ctx.json(p.parent / "rights.json", {}) or man.get("rights") or {}
   446          used.update(rights.get("job_ids") or [])
   447          if not used <= refs:
   448              bad.append(f"{ctx.rel(p)}: shipped generated uses lack matching job references")
   449      for path in sorted(ctx.path(O).rglob("*")):
   450          if not path.is_file() or path.suffix.lower() not in VIDEO:
   451              continue
   452          jobs = by_sha.get(ctx.sha(path), set())
   453          if jobs:
   454              pack = owner(ctx, path)
   455              refs = {h.get("job_id") for h in (ctx.json(pack / "manifest.json", {}) or {}).get("higgsfield", []) if isinstance(h, dict)} if pack else set()
   456              if not jobs <= refs:
   457                  bad.append(f"{ctx.rel(path)}: shipped generated clip has no owning job reference")
   458      return ("every generated clip and shipped use has a numeric cost and prompt consistent with its job, intent and manifest references",
   459              shipped >= 1 and not bad, f"{n} records ({shipped} shipped); invalid {bad[:4]}")
7452d1f12eada6672305a5303353d9c793ace6c32ed9638ce6bb2da6d966354d  08-audit/checks/HG6.py

codex
- BLOCK [08-audit/checks/HG6.py:452]: Remuxing a generated clip changes its file hash and bypasses job-reference enforcement, even with identical decoded video; an unrelated valid reference elsewhere keeps the part passing. Fix: require verified source/job lineage for every shipped video instead of skipping unknown hashes.
- BLOCK [08-audit/checks/HG6.py:339]: P13-HGb-6.1 remains partly unfixed: authentic human footage with rights saying “camera recording of Alex speaking” selects the any-person question and fails despite containing no generated person. Fix: use the generated-person question for Day 1 footage regardless of rights wording.

TOKEN 08-audit/checks/HG6.py@7452d1f12eada667
VERDICT: FINDINGS
hook: Stop
hook: Stop Completed
tokens used
125,870
- BLOCK [08-audit/checks/HG6.py:452]: Remuxing a generated clip changes its file hash and bypasses job-reference enforcement, even with identical decoded video; an unrelated valid reference elsewhere keeps the part passing. Fix: require verified source/job lineage for every shipped video instead of skipping unknown hashes.
- BLOCK [08-audit/checks/HG6.py:339]: P13-HGb-6.1 remains partly unfixed: authentic human footage with rights saying “camera recording of Alex speaking” selects the any-person question and fails despite containing no generated person. Fix: use the generated-person question for Day 1 footage regardless of rights wording.

TOKEN 08-audit/checks/HG6.py@7452d1f12eada667
VERDICT: FINDINGS

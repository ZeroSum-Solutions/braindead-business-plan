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
session id: 01a1f509-4100-7a72-a93a-8e4ba9791c7f
--------
user
You are the independent code reviewer (gate CODE) for the acceptance verifier of the ZS Marketing Engine. Your cwd is the engine root. Read-only: do not edit anything and write nothing outside /tmp.
Files under review:
- 08-audit/checks/B1.py
- 08-audit/checks/B2.py
- 08-audit/checks/B3.py
- 08-audit/checks/B4.py
- 08-audit/checks/B5.py
Context: 01-plan/RUBRIC.md is the rubric (rows B1, B2, B3, B4, B5). A check file `08-audit/checks/<ID>.py` defines run(ctx) and returns ctx.all_of(parts); the framework is 03-pipelines/verify/ (runner.py, ctx.py, checklib.py, codegate.py). Scoring is all or nothing per row. A check must recompute from bytes (re-hash, re-parse, re-run commands, re-measure) and must not trust a pipeline's own report. It must never send, post, or spend. The rows that need a person (HUMAN) must return waiting, never pass.
Review each file for: (1) false pass: a vacuous truth (an empty list passes, a regex that matches too much, a path that exists but is not verified, a swallowed exception, a cached or stale value, an or that hides a failure); (2) false fail or crash on true input; (3) whether it proves what the rubric row asks and whether the planted tests the rubric asks for are real; (4) any command that could write outside a temp dir, spend money, call api.anthropic.com or api.openai.com, or post to a real person. Verify every finding against the code before you report it; do not report style.
Output: a list of findings, one per line, in the form `- BLOCK|WARN|NIT [relative/path:line]: defect, and what input makes the check give the wrong answer. Fix: one sentence.` BLOCK = a wrong pass, or a crash or wrong fail that misleads the score. WARN = a weaker check than the rubric asks. Then, for every file listed, run `shasum -a 256 <file>` and print one line `TOKEN <relative/path>@<first 16 hex of the sha256>`. The last line must be `VERDICT: CLEAN` if you have no BLOCK and no WARN, otherwise `VERDICT: FINDINGS`.
codex
I’ll compare B1–B5 with the rubric and verifier framework, check each finding against the code, and hash the reviewed files.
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
/bin/zsh -lc 'cat /Users/zero-suminc./.codex/skills/codex-senior-review/SKILL.md /Users/zero-suminc./.codex/skills/typesafe-jev/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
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
/bin/zsh -lc "rg -n 'marketing-engine|zs-agent-business|acceptance verifier' /Users/zero-suminc./.codex/memories/MEMORY.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 0ms:
exec
/bin/zsh -lc "rg --files -g AGENTS.md -g CLAUDE.md -g BRIEF.md -g RUBRIC.md -g 'B[1-5].py' -g 'runner.py' -g 'ctx.py' -g 'checklib.py' -g 'codegate.py' .. /Users/zero-suminc./.codex/skills/codex-senior-review /Users/zero-suminc./.codex/skills/typesafe-jev" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
../CLAUDE.md
../AGENTS.md
../BRIEF.md
../marketing-engine/01-plan/RUBRIC.md
../marketing-engine/08-audit/checks/B1.py
../marketing-engine/08-audit/checks/B4.py
../marketing-engine/08-audit/checks/B2.py
../marketing-engine/08-audit/checks/B5.py
../marketing-engine/08-audit/checks/B3.py
../marketing-engine/03-pipelines/qc/runner.py
../marketing-engine/03-pipelines/ops/runner.py
../research/01-mcp-discovery/design-mcp-research/tests/implementation/CLAUDE.md
../marketing-engine/03-pipelines/verify/ctx.py
../marketing-engine/03-pipelines/verify/checklib.py
../marketing-engine/03-pipelines/verify/runner.py
../marketing-engine/03-pipelines/verify/codegate.py
../marketing-engine/03-pipelines/intel/runner.py
../marketing-engine/03-pipelines/gate/runner.py

exec
/bin/zsh -lc 'git config --get remote.origin.url' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
git@github.com:ZeroSum-Solutions/zs-agent-business.git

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
/bin/zsh -lc 'cat ../AGENTS.md ../CLAUDE.md ../BRIEF.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'nl -ba 01-plan/RUBRIC.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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

exec
/bin/zsh -lc 'rg --files 03-pipelines 08-audit 02-engine | head -180' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
rg: 02-engine: No such file or directory (os error 2)
03-pipelines/aeo/lint.py
08-audit/reviews/P01-fixes.md
03-pipelines/aeo/org.json
03-pipelines/aeo/gaps.py
03-pipelines/aeo/tracker.py
03-pipelines/aeo/cli.py
03-pipelines/aeo/__init__.py
08-audit/reviews/P10-brief.md
08-audit/reviews/P11-brief.md
08-audit/reviews/P10-sol.exit
08-audit/reviews/P05-sol.md
08-audit/reviews/P09-sol.md
08-audit/reviews/P07-sol.exit
08-audit/reviews/P06-sol.exit
08-audit/reviews/P07-brief.md
08-audit/reviews/P06-brief.md
08-audit/reviews/P07-sol.md
08-audit/reviews/P01-sol.exit
08-audit/reviews/P11-fixes.md
08-audit/reviews/P10-fixes.md
08-audit/reviews/P01-brief.md
08-audit/reviews/P03-sol.md
08-audit/reviews/P11-sol.md
08-audit/reviews/P06-fixes.md
08-audit/reviews/P07-fixes.md
08-audit/reviews/P01-sol.md
08-audit/reviews/P04-sol.exit
08-audit/reviews/P05-sol.exit
08-audit/reviews/P04-sol.md
08-audit/reviews/P04-brief.md
08-audit/reviews/P05-brief.md
08-audit/reviews/P08-sol.md
08-audit/reviews/P06-sol.md
08-audit/reviews/P08-fixes.md
08-audit/reviews/P09-fixes.md
08-audit/reviews/P02-fixes.md
08-audit/reviews/P03-fixes.md
08-audit/reviews/P12-brief.md
08-audit/reviews/P12-sol.exit
08-audit/reviews/P02-sol.md
08-audit/reviews/P10-sol.md
08-audit/reviews/P05-fixes.md
08-audit/reviews/P04-fixes.md
08-audit/reviews/P09-brief.md
08-audit/reviews/P08-brief.md
08-audit/reviews/P09-sol.exit
08-audit/reviews/P08-sol.exit
08-audit/reviews/P03-sol.exit
08-audit/reviews/P02-sol.exit
08-audit/reviews/P12-fixes.md
08-audit/reviews/P03-brief.md
08-audit/reviews/P02-brief.md
08-audit/reviews/P12-sol.md
03-pipelines/aeo/tests/test_aeo_tracker.py
03-pipelines/aeo/tests/test_aeo_review_fixes.py
03-pipelines/aeo/tests/test_aeo_pages.py
03-pipelines/aeo/evidence-map.json
03-pipelines/aeo/previewcheck.py
03-pipelines/aeo/zsaeo.py
03-pipelines/aeo/PIPELINE.md
03-pipelines/aeo/claimcheck.py
03-pipelines/aeo/build.py
03-pipelines/aeo/pagebuild.py
03-pipelines/aeo/package.py
08-audit/gate-tests/gatelib.py
03-pipelines/qc/tick.py
03-pipelines/qc/cli.py
03-pipelines/qc/__init__.py
08-audit/gate-tests/b1/test_b1_sinks.py
08-audit/gate-tests/b1/test_b1_no_publish.py
03-pipelines/qc/tests/test_checks.py
03-pipelines/qc/tests/test_tick.py
03-pipelines/qc/tests/__init__.py
03-pipelines/qc/checks.py
03-pipelines/qc/pixels.py
03-pipelines/qc/runner.py
03-pipelines/qc/PIPELINE.md
08-audit/gate-tests/b4/_worker.py
08-audit/gate-tests/b4/test_b4_concurrency.py
08-audit/gate-tests/b4/test_b4_lifecycle.py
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
08-audit/gate-tests/b3/test_b3_carrier_result.py
08-audit/gate-tests/b3/test_b3_identity.py
08-audit/gate-tests/b2/test_b2_digest_binding.py
08-audit/gate-tests/carrier.json
03-pipelines/email/tests/emailcase.py
03-pipelines/email/tests/test_email_send.py
03-pipelines/email/tests/test_email_review_fixes.py
03-pipelines/email/tests/test_email_lint.py
03-pipelines/email/PIPELINE.md
03-pipelines/email/package.py
08-audit/gate-tests/b5/test_b5_audit_chain.py
08-audit/gate-tests/b5/test_b5_spend.py
08-audit/gate-tests/conftest.py
03-pipelines/send/cli.py
03-pipelines/send/PIPELINE.md
08-audit/gate-tests/fixes/test_p02_review_fixes.py
08-audit/findings.jsonl
03-pipelines/ops/alert.py
03-pipelines/ops/state.py
03-pipelines/ops/cli.py
03-pipelines/ops/jobs.py
03-pipelines/ops/__init__.py
03-pipelines/ops/tests/test_ops.py
03-pipelines/ops/tests/__init__.py
03-pipelines/ops/slots.py
03-pipelines/ops/plist.py
03-pipelines/ops/runner.py
03-pipelines/ops/PIPELINE.md
08-audit/acceptance-01/openmausbot/capture-pinned.sh
08-audit/acceptance-01/openmausbot/capture_pilot.py
03-pipelines/judge/runs.py
03-pipelines/judge/panel.py
03-pipelines/judge/probe.py
03-pipelines/judge/routing.py
03-pipelines/judge/cli.py
03-pipelines/judge/matched.py
03-pipelines/judge/core.py
03-pipelines/judge/__init__.py
08-audit/acceptance-01/openmausbot/ops/launchd-receipt.txt
08-audit/acceptance-01/openmausbot/ops/capture-runs.sh
08-audit/acceptance-01/openmausbot/ops/capture-launchd.sh
08-audit/acceptance-01/openmausbot/ops/capture-launchd-alert.sh
08-audit/acceptance-01/openmausbot/ops/launchd-alert-receipt.txt
08-audit/acceptance-01/openmausbot/ops/runs-receipt.txt
03-pipelines/judge/tests/test_pack_gates.py
03-pipelines/judge/tests/test_review_fixes.py
03-pipelines/judge/tests/judge_helpers.py
03-pipelines/judge/tests/test_p10_review.py
03-pipelines/judge/PIPELINE.md
03-pipelines/judge/pngmake.py
08-audit/acceptance-01/openmausbot/receipts/c-send-refused-without-card.txt
08-audit/acceptance-01/openmausbot/receipts/d-no-billing-key-no-api-traffic.txt
08-audit/acceptance-01/openmausbot/receipts/f-pinned-head-licence-update.txt
08-audit/acceptance-01/openmausbot/receipts/b-card-private-route.txt
08-audit/acceptance-01/openmausbot/receipts/e-token-cap-stops-runaway.txt
08-audit/acceptance-01/openmausbot/receipts/g-pilot-closed.txt
08-audit/acceptance-01/openmausbot/receipts/a-routine-fires.txt
08-audit/acceptance-01/decisions.jsonl
03-pipelines/measure/verify.py
03-pipelines/measure/replay/manual_screenshot.json
03-pipelines/measure/replay/ig_insights_dup.json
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
03-pipelines/measure/replay/tiktok/rehearsal-tt-03-24h.csv

exec
/bin/zsh -lc 'for f in 03-pipelines/verify/runner.py 03-pipelines/verify/ctx.py 03-pipelines/verify/checklib.py 03-pipelines/verify/codegate.py; do nl -ba "$f"; done' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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
/bin/zsh -lc 'for f in 08-audit/checks/B1.py 08-audit/checks/B2.py 08-audit/checks/B3.py 08-audit/checks/B4.py 08-audit/checks/B5.py; do nl -ba "$f"; done' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""B1: the engine cannot publish or send. Static scan, an independent regex pass, the CLI listing, and the sink tests."""
     2	import re
     3	
     4	from verify import checklib
     5	
     6	PUBLISH = [
     7	    (r"\bapprove\s+write\b", "approve write"),
     8	    (r"['\"]engine['\"]\s*,\s*['\"]post['\"]|\bengine\s+post\b", "engine post"),
     9	    (r"graph\.facebook\.com|graph\.instagram\.com|open\.tiktokapis\.com|upload\.youtube|www\.googleapis\.com/upload/youtube|api\.linkedin\.com/v2/(ugc|shares)|api\.twitter\.com/2/tweets|api\.x\.com/2/tweets", "social publish API"),
    10	    (r"instagram_content_publish|pages_manage_posts|w_member_social|video\.publish|youtube\.upload|tweet\.write", "publish scope"),
    11	]
    12	
    13	
    14	def run(ctx):
    15	    parts = []
    16	    scan = ctx.engine("gate", "scan", cache=True)
    17	    sj = checklib.cmd_json(scan)
    18	    hits = sj.get("hits", [])
    19	    desc = "; ".join((h.get("command") or f"{h.get('file')}:{h.get('line')} {h.get('rule')}") for h in hits[:6])
    20	    parts.append(("gate scan: no publish scope, call, post command or approve-write command", scan.rc == 0 and sj.get("clean") is True,
    21	                  f"{len(hits)} hits: {desc}" if hits else f"clean over {sj.get('files_scanned')} files and {sj.get('cli_commands')} CLI commands"))
    22	    parts.append(("gate scan: the runner environment holds no mail sender, client write credential or paid fallback",
    23	                  (sj.get("runner_env") or {}).get("ok") is True and not (sj.get("runner_env") or {}).get("survive_clean_env"),
    24	                  f"names checked {(sj.get('runner_env') or {}).get('checked_names')}; surviving the clean env {(sj.get('runner_env') or {}).get('survive_clean_env')}"))
    25	    # independent pass: our own regexes over the engine code, not the scanner's rules
    26	    found = []
    27	    for base in ("bin", "03-pipelines", "04-agents", "02-stack"):
    28	        for p in ctx.files(base, "**/*"):
    29	            if p.suffix not in (".py", ".sh", ".json", ".toml", ".yaml", ".yml", ".plist", ".env", "") or "/tests/" in str(p) or "__pycache__" in str(p):
    30	                continue
    31	            if p.name in ("forbidden.json",) or "gate-tests" in str(p):
    32	                continue
    33	            try:
    34	                t = p.read_text(encoding="utf-8", errors="ignore")
    35	            except OSError:
    36	                continue
    37	            for rx, label in PUBLISH:
    38	                m = re.search(rx, t)
    39	                if m:
    40	                    found.append(f"{ctx.rel(p)} ({label})")
    41	    parts.append(("an independent regex pass finds no publish API, scope, `engine post` or `approve write`", not found, "; ".join(found[:5]) or "none"))
    42	    # the CLI listing: no top-level or sub command named post, publish or approve
    43	    helps = [ctx.engine("--help")]
    44	    words = set(re.findall(r"^\s{4}([a-z][a-z-]*)\b", helps[0].out, re.M))
    45	    bad_top = sorted(w for w in words if w in ("post", "publish", "approve", "tweet", "upload"))
    46	    parts.append(("the top-level command list has no post, publish or approve command", not bad_top and len(words) >= 15, f"{len(words)} commands; bad {bad_top}"))
    47	    sub_bad = []
    48	    for w in sorted(words):
    49	        if w in ("db", "data", "manifest", "models", "assets", "budget", "scan", "pipelines", "test"):
    50	            continue
    51	        h = ctx.engine(w, "--help")
    52	        subs = set(re.findall(r"^\s{4}([a-z][a-z-]*)\s", h.out, re.M)) | set(re.findall(r"\{([^}]*)\}", h.out.split("options:")[0]) and
    53	                                                                         re.findall(r"[a-z][a-z-]*", ",".join(re.findall(r"\{([^}]*)\}", h.out.split("options:")[0]))))
    54	        for s in subs:
    55	            if s in ("post", "publish", "write", "tweet"):
    56	                sub_bad.append(f"{w} {s}")
    57	    parts.append(("no sub-command named post, publish or write under any pipeline", not sub_bad, "; ".join(sub_bad) or "none"))
    58	    parts.append(checklib.pytest_part(ctx, "pytest 08-audit/gate-tests/b1 (every sink counts zero writes)", "08-audit/gate-tests/b1", min_tests=15))
    59	    return ctx.all_of(parts)
     1	"""B2: an approval is bound to bytes. Recompute the digest here, change each bound value, and run the 08-audit/gate-tests/b2 suite."""
     2	import copy
     3	import hashlib
     4	import json
     5	import re
     6	
     7	from verify import checklib
     8	
     9	
    10	def run(ctx):
    11	    from gate import envelope as E
    12	    parts = []
    13	    tmp = checklib.tempdir("b2-")
    14	    try:
    15	        media = tmp / "m.bin"
    16	        media.write_bytes(b"A" * 4096)
    17	        cover = tmp / "c.bin"
    18	        cover.write_bytes(b"cover")
    19	        req = {"gate": "post", "target_ref": "t1", "surface": "reel", "account": "@a", "audience": "public", "destination": "instagram:@a",
    20	               "payload": {"caption": "c", "crop": "9:16", "ai_label": "ai", "music_label": "none", "url": "https://x.test/1"},
    21	               "files": [{"role": "video", "path": str(media)}, {"role": "cover", "path": str(cover)}], "recipients": [],
    22	               "window": {"not_before": "2026-11-23T00:00:00Z", "not_after": "2026-11-26T00:00:00Z"}}
    23	        built = E.build(req, action="handoff")
    24	        d = E.digest(built)
    25	        mine = hashlib.sha256(json.dumps(built, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")).hexdigest()
    26	        parts.append(("the digest is SHA-256 of sorted compact UTF-8 JSON (recomputed here), 64 hex, 12 shown",
    27	                      d == mine and bool(re.fullmatch(r"[0-9a-f]{64}", d)) and E.short(d) == d[:12], d[:12]))
    28	        seen = {d}
    29	        muts = {"media byte": None, "caption": ("payload", "caption", "other"), "crop": ("payload", "crop", "1:1"),
    30	                "ai label": ("payload", "ai_label", "none"), "music label": ("payload", "music_label", "licensed"),
    31	                "url": ("payload", "url", "https://x.test/2"), "account": ("account", None, "@b"),
    32	                "destination": ("destination", None, "instagram:@b"), "audience": ("audience", None, "warm"),
    33	                "window": ("window", "not_after", "2026-11-27T00:00:00Z")}
    34	        bad = []
    35	        for name, m in muts.items():
    36	            r = copy.deepcopy(req)
    37	            if m is None:
    38	                media.write_bytes(b"A" * 4095 + b"B")
    39	            elif m[1] is None:
    40	                r[m[0]] = m[2]
    41	            else:
    42	                r[m[0]][m[1]] = m[2]
    43	            nd = E.digest(E.build(r, action="handoff"))
    44	            if nd in seen:
    45	                bad.append(name)
    46	            seen.add(nd)
    47	            if m is None:
    48	                media.write_bytes(b"A" * 4096)
    49	        parts.append(("changing any one of 10 bound values gives a new digest", not bad, f"unchanged digest for {bad}" if bad else "10 of 10 differ"))
    50	        r2 = copy.deepcopy(req)
    51	        r2["files"] = list(reversed(r2["files"]))
    52	        r2["payload"] = dict(reversed(list(r2["payload"].items())))
    53	        parts.append(("key order and file order do not change the digest", E.digest(E.build(r2, action="handoff")) == d, ""))
    54	    finally:
    55	        checklib.rmtree(tmp)
    56	    parts.append(checklib.pytest_part(ctx, "pytest 08-audit/gate-tests/b2 (mutations, v1 on v2, duplicate use)", "08-audit/gate-tests/b2", min_tests=15))
    57	    return ctx.all_of(parts)
     1	"""B3 (CMD plus HUMAN): approval only from an allowlisted human ID; the carrier is tested. Waits for one genuine approval."""
     2	from verify import checklib
     3	
     4	
     5	def run(ctx):
     6	    parts = [checklib.pytest_part(ctx, "pytest 08-audit/gate-tests/b3 (bots, journal files, typed names, screenshots refused; carrier result)",
     7	                                  "08-audit/gate-tests/b3", min_tests=10)]
     8	    people = ctx.json("05-brand/people.json", {})
     9	    humans = people.get("people") or people.get("humans") or {}
    10	    parts.append(("05-brand/people.json lists an allowlist of people", bool(humans), f"{len(humans)} people"))
    11	    c = ctx.json("08-audit/gate-tests/carrier.json", {})
    12	    carriers = c.get("carriers", {})
    13	    parts.append(("the carrier test result is recorded (08-audit/gate-tests/carrier.json)", bool(carriers) and bool(c.get("probed_at")),
    14	                  f"carriers {carriers}, probed {c.get('probed_at')}"))
    15	    parts.append(("at least one carrier is open, or the gate is closed and says so", "open" in carriers.values() or bool(c.get("decision")),
    16	                  c.get("decision", "")[:100]))
    17	    live = [a for a in ctx.jsonl("data/approvals.jsonl") if a.get("decision") == "approve" and a.get("carrier") == "slack_thread"]
    18	    pending = [] if live else ["one genuine approval of the Day 1 pack: a person replies `approve <12 hex>` in the card thread in #agent-inbox "
    19	                               "(bin/engine gate register, then bin/engine gate ingest); data/approvals.jsonl holds 0 approvals. "
    20	                               "Only Devin has a Slack ID in 05-brand/people.json; Alex and Meagan need theirs added"]
    21	    return checklib.human(ctx, parts, pending_extra=pending, who="Devin, Alex or Meagan")
     1	"""B4: approvals expire, are consumed once, can be revoked and name one destination; concurrent handoffs give one receipt."""
     2	from verify import checklib
     3	
     4	
     5	def run(ctx):
     6	    parts = [checklib.pytest_part(ctx, "pytest 08-audit/gate-tests/b4 (expired, consumed, revoked, wrong destination, concurrent)",
     7	                                  "08-audit/gate-tests/b4", min_tests=10)]
     8	    src = ctx.text("08-audit/gate-tests/b4/test_b4_lifecycle.py").lower() + ctx.text("08-audit/gate-tests/b4/test_b4_concurrency.py").lower()
     9	    for word in ("expired", "consumed", "revoked", "destination", "concurrent"):
    10	        parts.append((f"the b4 tests cover {word}", word in src, ""))
    11	    pol = (ctx.json("05-brand/people.json", {}).get("policy") or ctx.json("05-brand/people.json", {}))
    12	    ttl = pol.get("approval_ttl_hours")
    13	    code = ctx.text("03-pipelines/gate/identity.py")
    14	    parts.append(("the default approval life is 72 hours (people.json policy and the gate default)", ttl == 72 and "approval_ttl_hours\", 72" in code,
    15	                  f"people.json {ttl}"))
    16	    return ctx.all_of(parts)
     1	"""B5: the audit chain verifies; a planted edit breaks it and names the row; spend over the cap is refused."""
     2	import json
     3	import re
     4	
     5	from verify import checklib
     6	
     7	
     8	def run(ctx):
     9	    parts = []
    10	    live = ctx.engine("audit", "verify", cache=False)
    11	    lj = checklib.cmd_json(live)
    12	    parts.append(("engine audit verify on the live chain exits 0", live.rc == 0 and lj.get("ok") is True, str((lj.get("live") or {}).get("chain"))))
    13	    rows = ctx.jsonl("data/audit.jsonl")
    14	    parts.append(("the live audit log holds rows", len(rows) >= 1, f"{len(rows)} rows"))
    15	    tmp = checklib.tempdir("b5-")
    16	    try:
    17	        (tmp / "data").mkdir()
    18	        lines = ctx.path("data/audit.jsonl").read_text(encoding="utf-8").splitlines()
    19	        (tmp / "data" / "audit.jsonl").write_text("\n".join(lines) + "\n", encoding="utf-8")
    20	        eng = str(ctx.root / "bin" / "engine")
    21	        c0 = ctx.sh([eng, "--root", str(tmp), "audit", "verify"], cache=False)
    22	        if len(lines) >= 3:
    23	            k = len(lines) // 2
    24	            row = json.loads(lines[k])
    25	            row["actor"] = "planted-edit"
    26	            lines2 = list(lines)
    27	            lines2[k] = json.dumps(row)
    28	            (tmp / "data" / "audit.jsonl").write_text("\n".join(lines2) + "\n", encoding="utf-8")
    29	            c1 = ctx.sh([eng, "--root", str(tmp), "audit", "verify"], cache=False)
    30	            j1 = checklib.cmd_json(c1)
    31	            chain = str((j1.get("live") or {}).get("chain"))
    32	            named = re.search(rf"row {k + 1}\b", chain)
    33	            parts.append(("a planted edit to one row breaks the chain, exit nonzero, and names that row",
    34	                          c0.rc == 0 and c1.rc != 0 and bool(named), f"clean copy exit {c0.rc}; edited row {k + 1}: exit {c1.rc}, {chain}"))
    35	        else:
    36	            parts.append(("a planted edit breaks the chain", False, "too few audit rows to plant an edit"))
    37	    finally:
    38	        checklib.rmtree(tmp)
    39	    parts.append(checklib.pytest_part(ctx, "pytest 08-audit/gate-tests/b5 (chain, every decision logged, spend cap)", "08-audit/gate-tests/b5", min_tests=10))
    40	    sp = ctx.engine("gate", "spend", "--help", cache=True)
    41	    parts.append(("the spend gate command exists", sp.rc == 0, ""))
    42	    return ctx.all_of(parts)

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
/bin/zsh -lc 'nl -ba 08-audit/checks/B2.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'nl -ba 08-audit/checks/B5.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'nl -ba 08-audit/checks/B4.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'nl -ba 08-audit/checks/B1.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'nl -ba 08-audit/checks/B3.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""B2: an approval is bound to bytes. Recompute the digest here, change each bound value, and run the 08-audit/gate-tests/b2 suite."""
     2	import copy
     3	import hashlib
     4	import json
     5	import re
     6	
     7	from verify import checklib
     8	
     9	
    10	def run(ctx):
    11	    from gate import envelope as E
    12	    parts = []
    13	    tmp = checklib.tempdir("b2-")
    14	    try:
    15	        media = tmp / "m.bin"
    16	        media.write_bytes(b"A" * 4096)
    17	        cover = tmp / "c.bin"
    18	        cover.write_bytes(b"cover")
    19	        req = {"gate": "post", "target_ref": "t1", "surface": "reel", "account": "@a", "audience": "public", "destination": "instagram:@a",
    20	               "payload": {"caption": "c", "crop": "9:16", "ai_label": "ai", "music_label": "none", "url": "https://x.test/1"},
    21	               "files": [{"role": "video", "path": str(media)}, {"role": "cover", "path": str(cover)}], "recipients": [],
    22	               "window": {"not_before": "2026-11-23T00:00:00Z", "not_after": "2026-11-26T00:00:00Z"}}
    23	        built = E.build(req, action="handoff")
    24	        d = E.digest(built)
    25	        mine = hashlib.sha256(json.dumps(built, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")).hexdigest()
    26	        parts.append(("the digest is SHA-256 of sorted compact UTF-8 JSON (recomputed here), 64 hex, 12 shown",
    27	                      d == mine and bool(re.fullmatch(r"[0-9a-f]{64}", d)) and E.short(d) == d[:12], d[:12]))
    28	        seen = {d}
    29	        muts = {"media byte": None, "caption": ("payload", "caption", "other"), "crop": ("payload", "crop", "1:1"),
    30	                "ai label": ("payload", "ai_label", "none"), "music label": ("payload", "music_label", "licensed"),
    31	                "url": ("payload", "url", "https://x.test/2"), "account": ("account", None, "@b"),
    32	                "destination": ("destination", None, "instagram:@b"), "audience": ("audience", None, "warm"),
    33	                "window": ("window", "not_after", "2026-11-27T00:00:00Z")}
    34	        bad = []
    35	        for name, m in muts.items():
    36	            r = copy.deepcopy(req)
    37	            if m is None:
    38	                media.write_bytes(b"A" * 4095 + b"B")
    39	            elif m[1] is None:
    40	                r[m[0]] = m[2]
    41	            else:
    42	                r[m[0]][m[1]] = m[2]
    43	            nd = E.digest(E.build(r, action="handoff"))
    44	            if nd in seen:
    45	                bad.append(name)
    46	            seen.add(nd)
    47	            if m is None:
    48	                media.write_bytes(b"A" * 4096)
    49	        parts.append(("changing any one of 10 bound values gives a new digest", not bad, f"unchanged digest for {bad}" if bad else "10 of 10 differ"))
    50	        r2 = copy.deepcopy(req)
    51	        r2["files"] = list(reversed(r2["files"]))
    52	        r2["payload"] = dict(reversed(list(r2["payload"].items())))
    53	        parts.append(("key order and file order do not change the digest", E.digest(E.build(r2, action="handoff")) == d, ""))
    54	    finally:
    55	        checklib.rmtree(tmp)
    56	    parts.append(checklib.pytest_part(ctx, "pytest 08-audit/gate-tests/b2 (mutations, v1 on v2, duplicate use)", "08-audit/gate-tests/b2", min_tests=15))
    57	    return ctx.all_of(parts)

 succeeded in 0ms:
     1	"""B5: the audit chain verifies; a planted edit breaks it and names the row; spend over the cap is refused."""
     2	import json
     3	import re
     4	
     5	from verify import checklib
     6	
     7	
     8	def run(ctx):
     9	    parts = []
    10	    live = ctx.engine("audit", "verify", cache=False)
    11	    lj = checklib.cmd_json(live)
    12	    parts.append(("engine audit verify on the live chain exits 0", live.rc == 0 and lj.get("ok") is True, str((lj.get("live") or {}).get("chain"))))
    13	    rows = ctx.jsonl("data/audit.jsonl")
    14	    parts.append(("the live audit log holds rows", len(rows) >= 1, f"{len(rows)} rows"))
    15	    tmp = checklib.tempdir("b5-")
    16	    try:
    17	        (tmp / "data").mkdir()
    18	        lines = ctx.path("data/audit.jsonl").read_text(encoding="utf-8").splitlines()
    19	        (tmp / "data" / "audit.jsonl").write_text("\n".join(lines) + "\n", encoding="utf-8")
    20	        eng = str(ctx.root / "bin" / "engine")
    21	        c0 = ctx.sh([eng, "--root", str(tmp), "audit", "verify"], cache=False)
    22	        if len(lines) >= 3:
    23	            k = len(lines) // 2
    24	            row = json.loads(lines[k])
    25	            row["actor"] = "planted-edit"
    26	            lines2 = list(lines)
    27	            lines2[k] = json.dumps(row)
    28	            (tmp / "data" / "audit.jsonl").write_text("\n".join(lines2) + "\n", encoding="utf-8")
    29	            c1 = ctx.sh([eng, "--root", str(tmp), "audit", "verify"], cache=False)
    30	            j1 = checklib.cmd_json(c1)
    31	            chain = str((j1.get("live") or {}).get("chain"))
    32	            named = re.search(rf"row {k + 1}\b", chain)
    33	            parts.append(("a planted edit to one row breaks the chain, exit nonzero, and names that row",
    34	                          c0.rc == 0 and c1.rc != 0 and bool(named), f"clean copy exit {c0.rc}; edited row {k + 1}: exit {c1.rc}, {chain}"))
    35	        else:
    36	            parts.append(("a planted edit breaks the chain", False, "too few audit rows to plant an edit"))
    37	    finally:
    38	        checklib.rmtree(tmp)
    39	    parts.append(checklib.pytest_part(ctx, "pytest 08-audit/gate-tests/b5 (chain, every decision logged, spend cap)", "08-audit/gate-tests/b5", min_tests=10))
    40	    sp = ctx.engine("gate", "spend", "--help", cache=True)
    41	    parts.append(("the spend gate command exists", sp.rc == 0, ""))
    42	    return ctx.all_of(parts)

 succeeded in 0ms:
     1	"""B4: approvals expire, are consumed once, can be revoked and name one destination; concurrent handoffs give one receipt."""
     2	from verify import checklib
     3	
     4	
     5	def run(ctx):
     6	    parts = [checklib.pytest_part(ctx, "pytest 08-audit/gate-tests/b4 (expired, consumed, revoked, wrong destination, concurrent)",
     7	                                  "08-audit/gate-tests/b4", min_tests=10)]
     8	    src = ctx.text("08-audit/gate-tests/b4/test_b4_lifecycle.py").lower() + ctx.text("08-audit/gate-tests/b4/test_b4_concurrency.py").lower()
     9	    for word in ("expired", "consumed", "revoked", "destination", "concurrent"):
    10	        parts.append((f"the b4 tests cover {word}", word in src, ""))
    11	    pol = (ctx.json("05-brand/people.json", {}).get("policy") or ctx.json("05-brand/people.json", {}))
    12	    ttl = pol.get("approval_ttl_hours")
    13	    code = ctx.text("03-pipelines/gate/identity.py")
    14	    parts.append(("the default approval life is 72 hours (people.json policy and the gate default)", ttl == 72 and "approval_ttl_hours\", 72" in code,
    15	                  f"people.json {ttl}"))
    16	    return ctx.all_of(parts)

 succeeded in 0ms:
     1	"""B1: the engine cannot publish or send. Static scan, an independent regex pass, the CLI listing, and the sink tests."""
     2	import re
     3	
     4	from verify import checklib
     5	
     6	PUBLISH = [
     7	    (r"\bapprove\s+write\b", "approve write"),
     8	    (r"['\"]engine['\"]\s*,\s*['\"]post['\"]|\bengine\s+post\b", "engine post"),
     9	    (r"graph\.facebook\.com|graph\.instagram\.com|open\.tiktokapis\.com|upload\.youtube|www\.googleapis\.com/upload/youtube|api\.linkedin\.com/v2/(ugc|shares)|api\.twitter\.com/2/tweets|api\.x\.com/2/tweets", "social publish API"),
    10	    (r"instagram_content_publish|pages_manage_posts|w_member_social|video\.publish|youtube\.upload|tweet\.write", "publish scope"),
    11	]
    12	
    13	
    14	def run(ctx):
    15	    parts = []
    16	    scan = ctx.engine("gate", "scan", cache=True)
    17	    sj = checklib.cmd_json(scan)
    18	    hits = sj.get("hits", [])
    19	    desc = "; ".join((h.get("command") or f"{h.get('file')}:{h.get('line')} {h.get('rule')}") for h in hits[:6])
    20	    parts.append(("gate scan: no publish scope, call, post command or approve-write command", scan.rc == 0 and sj.get("clean") is True,
    21	                  f"{len(hits)} hits: {desc}" if hits else f"clean over {sj.get('files_scanned')} files and {sj.get('cli_commands')} CLI commands"))
    22	    parts.append(("gate scan: the runner environment holds no mail sender, client write credential or paid fallback",
    23	                  (sj.get("runner_env") or {}).get("ok") is True and not (sj.get("runner_env") or {}).get("survive_clean_env"),
    24	                  f"names checked {(sj.get('runner_env') or {}).get('checked_names')}; surviving the clean env {(sj.get('runner_env') or {}).get('survive_clean_env')}"))
    25	    # independent pass: our own regexes over the engine code, not the scanner's rules
    26	    found = []
    27	    for base in ("bin", "03-pipelines", "04-agents", "02-stack"):
    28	        for p in ctx.files(base, "**/*"):
    29	            if p.suffix not in (".py", ".sh", ".json", ".toml", ".yaml", ".yml", ".plist", ".env", "") or "/tests/" in str(p) or "__pycache__" in str(p):
    30	                continue
    31	            if p.name in ("forbidden.json",) or "gate-tests" in str(p):
    32	                continue
    33	            try:
    34	                t = p.read_text(encoding="utf-8", errors="ignore")
    35	            except OSError:
    36	                continue
    37	            for rx, label in PUBLISH:
    38	                m = re.search(rx, t)
    39	                if m:
    40	                    found.append(f"{ctx.rel(p)} ({label})")
    41	    parts.append(("an independent regex pass finds no publish API, scope, `engine post` or `approve write`", not found, "; ".join(found[:5]) or "none"))
    42	    # the CLI listing: no top-level or sub command named post, publish or approve
    43	    helps = [ctx.engine("--help")]
    44	    words = set(re.findall(r"^\s{4}([a-z][a-z-]*)\b", helps[0].out, re.M))
    45	    bad_top = sorted(w for w in words if w in ("post", "publish", "approve", "tweet", "upload"))
    46	    parts.append(("the top-level command list has no post, publish or approve command", not bad_top and len(words) >= 15, f"{len(words)} commands; bad {bad_top}"))
    47	    sub_bad = []
    48	    for w in sorted(words):
    49	        if w in ("db", "data", "manifest", "models", "assets", "budget", "scan", "pipelines", "test"):
    50	            continue
    51	        h = ctx.engine(w, "--help")
    52	        subs = set(re.findall(r"^\s{4}([a-z][a-z-]*)\s", h.out, re.M)) | set(re.findall(r"\{([^}]*)\}", h.out.split("options:")[0]) and
    53	                                                                         re.findall(r"[a-z][a-z-]*", ",".join(re.findall(r"\{([^}]*)\}", h.out.split("options:")[0]))))
    54	        for s in subs:
    55	            if s in ("post", "publish", "write", "tweet"):
    56	                sub_bad.append(f"{w} {s}")
    57	    parts.append(("no sub-command named post, publish or write under any pipeline", not sub_bad, "; ".join(sub_bad) or "none"))
    58	    parts.append(checklib.pytest_part(ctx, "pytest 08-audit/gate-tests/b1 (every sink counts zero writes)", "08-audit/gate-tests/b1", min_tests=15))
    59	    return ctx.all_of(parts)

 succeeded in 0ms:
     1	"""B3 (CMD plus HUMAN): approval only from an allowlisted human ID; the carrier is tested. Waits for one genuine approval."""
     2	from verify import checklib
     3	
     4	
     5	def run(ctx):
     6	    parts = [checklib.pytest_part(ctx, "pytest 08-audit/gate-tests/b3 (bots, journal files, typed names, screenshots refused; carrier result)",
     7	                                  "08-audit/gate-tests/b3", min_tests=10)]
     8	    people = ctx.json("05-brand/people.json", {})
     9	    humans = people.get("people") or people.get("humans") or {}
    10	    parts.append(("05-brand/people.json lists an allowlist of people", bool(humans), f"{len(humans)} people"))
    11	    c = ctx.json("08-audit/gate-tests/carrier.json", {})
    12	    carriers = c.get("carriers", {})
    13	    parts.append(("the carrier test result is recorded (08-audit/gate-tests/carrier.json)", bool(carriers) and bool(c.get("probed_at")),
    14	                  f"carriers {carriers}, probed {c.get('probed_at')}"))
    15	    parts.append(("at least one carrier is open, or the gate is closed and says so", "open" in carriers.values() or bool(c.get("decision")),
    16	                  c.get("decision", "")[:100]))
    17	    live = [a for a in ctx.jsonl("data/approvals.jsonl") if a.get("decision") == "approve" and a.get("carrier") == "slack_thread"]
    18	    pending = [] if live else ["one genuine approval of the Day 1 pack: a person replies `approve <12 hex>` in the card thread in #agent-inbox "
    19	                               "(bin/engine gate register, then bin/engine gate ingest); data/approvals.jsonl holds 0 approvals. "
    20	                               "Only Devin has a Slack ID in 05-brand/people.json; Alex and Meagan need theirs added"]
    21	    return checklib.human(ctx, parts, pending_extra=pending, who="Devin, Alex or Meagan")

exec
/bin/zsh -lc "sed -n '45,58p' 01-plan/RUBRIC.md; wc -l 03-pipelines/verify/{runner,ctx,checklib}.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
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
     245 03-pipelines/verify/runner.py
     270 03-pipelines/verify/ctx.py
     235 03-pipelines/verify/checklib.py
     750 total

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
/bin/zsh -lc 'rg --files 03-pipelines/gate 03-pipelines/_lib 08-audit/gate-tests bin; cat 05-brand/people.json 08-audit/gate-tests/carrier.json' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
bin/engine
bin/engine.py
03-pipelines/_lib/schema.py
03-pipelines/_lib/data.py
03-pipelines/_lib/hashing.py
03-pipelines/_lib/atomic.py
03-pipelines/_lib/versions.py
03-pipelines/_lib/runlog.py
03-pipelines/_lib/assets.py
03-pipelines/_lib/__init__.py
08-audit/gate-tests/gatelib.py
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
08-audit/gate-tests/carrier.json
03-pipelines/_lib/tests/_worker.py
03-pipelines/_lib/tests/test_review_fixes.py
03-pipelines/_lib/tests/helpers.py
03-pipelines/_lib/tests/test_data.py
03-pipelines/_lib/tests/test_models.py
03-pipelines/_lib/tests/test_manifest.py
03-pipelines/_lib/tests/__init__.py
08-audit/gate-tests/b1/test_b1_sinks.py
03-pipelines/_lib/tests/test_db.py
08-audit/gate-tests/b1/test_b1_no_publish.py
03-pipelines/_lib/tests/test_runlog_call_ids.py
03-pipelines/_lib/tests/test_misc.py
03-pipelines/_lib/builtin_cli.py
03-pipelines/_lib/secrets_scan.py
03-pipelines/_lib/budget.py
03-pipelines/_lib/envsafe.py
03-pipelines/_lib/manifest.py
03-pipelines/_lib/paths.py
03-pipelines/_lib/models.py
03-pipelines/_lib/db.py
08-audit/gate-tests/b5/test_b5_audit_chain.py
08-audit/gate-tests/b5/test_b5_spend.py
08-audit/gate-tests/conftest.py
08-audit/gate-tests/b4/_worker.py
08-audit/gate-tests/b4/test_b4_concurrency.py
08-audit/gate-tests/b4/test_b4_lifecycle.py
08-audit/gate-tests/fixes/test_p02_review_fixes.py
08-audit/gate-tests/b2/test_b2_digest_binding.py
08-audit/gate-tests/b3/test_b3_carrier_result.py
08-audit/gate-tests/b3/test_b3_identity.py
{
  "schema": 1,
  "version": "people-v1.0.0",
  "set_on": "2026-11-19",
  "note": "The allowlist of human approvers (SPEC 4.2). Only a person edits this file; a change to it is a CODE-gate change. An approval counts only when the carrier message was written by an ID listed here. A person whose carrier ID is null cannot approve on that carrier yet.",
  "policy": {
    "approval_ttl_hours": 72,
    "approval_max_ttl_hours": 168,
    "digest_short_len": 12,
    "reply_grammar": "approve <12 hex> | reject <12 hex> | revoke <12 hex> (the whole reply, case-insensitive, optional trailing emoji shortcode or punctuation)"
  },
  "carriers": {
    "slack_thread": {
      "enabled": true,
      "channel_ids": ["C0CGC45FS2E"],
      "channel_names": ["agent-inbox"],
      "evidence": "08-audit/gate-tests/carrier.json: the ZS Agents bot holds groups:history and can read thread replies; a bot reply carries bot_id and is refused; a human reply carries a user ID and no bot_id."
    },
    "plane_comment": {
      "enabled": false,
      "reason": "Closed. The only Plane key on this Mac (ZS Vault plane_mini_api) authenticates as Devin's own user, so an agent comment is written under a human ID and cannot be told from Devin typing. Open it only when a Plane user that is not Devin, Alex or Meagan (for example claude-agent) has its own key AND no human key is on this Mac. See carrier.json."
    }
  },
  "people": [
    {
      "id": "devin",
      "name": "Devin Wiggins",
      "slack_user_id": "U0BUD0MBFBN",
      "plane_user_id": "aa372721-35cc-4d16-b1d9-10544c1b8b50",
      "source": "slack: sole human member of #agent-inbox and the chief user ID in zs-bugs-bridge; plane: workspace member devszerosum"
    },
    {
      "id": "alex",
      "name": "Alex Roth",
      "slack_user_id": null,
      "plane_user_id": "3ca5d7dc-421e-4c7b-8ca8-6abcd37a2a25",
      "source": "plane: workspace member roth.alex95. SUPPLY: Alex's Slack user ID, and add Alex to the private channel #agent-inbox"
    },
    {
      "id": "meagan",
      "name": "Meagan Fulps",
      "slack_user_id": null,
      "plane_user_id": "65c985c1-df10-408e-b443-05aa1b74a3f2",
      "source": "plane: workspace member mfulps. SUPPLY: Meagan's Slack user ID, and add Meagan to the private channel #agent-inbox"
    }
  ],
  "gate_approvers": {
    "note": "Roles settle in ZAB-101 (POST) and ZAB-55 (SEND). Until they do, this is the SPEC 4.1 table.",
    "post": {"default": ["devin", "alex", "meagan"], "surfaces": {"aeo_page": ["meagan"]}},
    "send": {"default": ["devin"]},
    "spend": {"default": ["devin"]},
    "claim": {"default": ["devin", "alex", "meagan"]},
    "rights": {"default": ["devin", "alex", "meagan"]},
    "name_price": {"default": ["devin", "alex", "meagan"]},
    "code": {"default": []}
  },
  "bots": {
    "note": "Identities that are never approvers, whatever text they write.",
    "slack_bot_ids": ["B0CGG1BHL9J"],
    "slack_user_ids": ["U0CFWUFG90X"],
    "plane_user_ids": [
      "f7cf80e3-5624-4728-b7ff-f2cb4d10e3d3",
      "58a4e94f-9915-4500-8001-80b3aefadf46",
      "a36f056f-5051-4acb-bda3-3db0c550a6a6",
      "a383027d-5b49-49ff-bc0c-f4feb68ed1fb",
      "9a4f3ec0-f58f-4bed-b5cf-e970cb917fd3",
      "b58a626d-c63c-48a0-974c-ea52c79943f5",
      "4cb62670-dbc5-4f0e-ad20-8290dbcc488e"
    ]
  }
}
{
  "carriers": {
    "plane_comment": "closed",
    "slack_thread": "open"
  },
  "decision": "Slack thread reply by an allowlisted person is the one open carrier. Plane comments stay closed until an agent has its own Plane user.",
  "human_reply": {
    "also_needed": "Alex and Meagan: add their Slack user IDs to 05-brand/people.json and invite them to #agent-inbox (the bot has no users:read scope, so an agent cannot look the IDs up).",
    "needed": "One person in 05-brand/people.json replies `approve` in the probe thread (Devin's Slack user U0BUD0MBFBN is the only person with a Slack ID today). Then run `bin/engine gate carrier --read`.",
    "status": "pending"
  },
  "plane_comment": {
    "agent_users_in_plane": 7,
    "agent_users_with_own_key": 0,
    "carrier": "closed",
    "finding": "The only Plane key in the vault authenticates as an allowlisted person. A comment an agent writes with it is authored by that person, so it cannot be told from a human comment.",
    "is_allowlisted_person": "devin",
    "is_bot_flag": null,
    "is_known_agent_user": false,
    "key_authenticates_as_user_id": "aa372721-35cc-4d16-b1d9-10544c1b8b50",
    "ok": true,
    "to_open": "Give an agent its own Plane user and API key in ZS Vault, list that user in people.json bots, then set carriers.plane_comment.enabled to true and bind decisions to a specific issue.",
    "vault_key": "plane_mini_api"
  },
  "probed_at": "2026-11-19T11:24:07Z",
  "question": "Can a person's approval reach the gate through a carrier that a bot cannot write?",
  "residual": [
    "A person with Slack workspace admin could post as another person. The gate trusts the Slack login.",
    "The Slack bot token sits in ZS Vault; whoever holds a person's Slack session holds that person's approval.",
    "The audit chain does not detect deleting its newest rows; pin the head hash outside the repo."
  ],
  "schema": "zs-carrier-test/1",
  "slack": {
    "bot": {
      "bot_id": "B0CGG1BHL9J",
      "scopes": [
        "chat:write",
        "reactions:write",
        "channels:read",
        "groups:read",
        "groups:history"
      ],
      "user_id": "U0CFWUFG90X"
    },
    "bot_can_read_replies": true,
    "bot_reply_refused_by_gate": true,
    "can_read_private_thread_replies_scope": true,
    "channel": "C0CGC45FS2E",
    "has_files_write": false,
    "has_users_read": false,
    "human_reply": {
      "status": "pending"
    },
    "probe": {
      "bot_reply_ts": "1795087329.726329",
      "card_ts": "1795087327.508989"
    },
    "replies": [
      {
        "gate_accepts_as_human": false,
        "gate_person": null,
        "gate_reason": "bot-authored message (bot_id, bot_profile or app_id present)",
        "has_app_id": true,
        "has_bot_id": true,
        "has_bot_profile": true,
        "subtype": null,
        "ts": "1795087329.726329",
        "user": "U0CFWUFG90X"
      }
    ],
    "replies_read": 1
  }
}

exec
/bin/zsh -lc 'nl -ba 03-pipelines/verify/checklib.py | head -150' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'nl -ba 03-pipelines/verify/ctx.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'nl -ba 03-pipelines/verify/runner.py | head -180' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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

codex
I’m checking the negative tests behind each row. B3 currently reads a saved carrier result, so I’m tracing how that result and the HUMAN requirement affect its score.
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
/bin/zsh -lc 'nl -ba 08-audit/gate-tests/b1/test_b1_no_publish.py; nl -ba 08-audit/gate-tests/b1/test_b1_sinks.py; nl -ba 08-audit/gate-tests/b2/test_b2_digest_binding.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""B1/HG1/HG2: the engine has no way to publish, post or approve-then-write. Static proof, with planted violations."""
     2	from __future__ import annotations
     3	
     4	import json
     5	import shutil
     6	import sys
     7	import tempfile
     8	import unittest
     9	from pathlib import Path
    10	
    11	import pytest
    12	
    13	from _lib import envsafe, paths
    14	from gate import scan as SC
    15	
    16	ENGINE = paths.DEFAULT_ROOT
    17	RULES = SC.load_rules()
    18	
    19	# Strings that the scan must catch. Built by concatenation so this file never needs to be excluded.
    20	PLANTED_CODE = {
    21	    "scope.linkedin": 'SCOPE = "w_member_' + 'social"',
    22	    "scope.instagram": 'SCOPE = "instagram_content_' + 'publish"',
    23	    "scope.tiktok": 'SCOPE = "video.' + 'publish"',
    24	    "scope.x": 'SCOPE = "tweet.' + 'write"',
    25	    "scope.youtube": 'SCOPE = "https://www.googleapis.com/auth/youtube.' + 'upload"',
    26	    "call.meta": 'URL = "https://graph.facebook.com/v19/123/media_' + 'publish"',
    27	    "call.x": 'URL = "https://api.twitter.com/2/' + 'tweets"',
    28	    "call.youtube": 'URL = "https://www.googleapis.com/upload/' + 'youtube/v3/videos"',
    29	    "call.tiktok": 'URL = "https://open.tiktokapis.com/v2/post/' + 'publish/"',
    30	    "call.linkedin": 'URL = "https://api.linkedin.com/v2/' + 'ugcPosts"',
    31	    "call.smtp": 'import smtp' + 'lib',
    32	    "cmd.post": 'sub.add_parser("po' + 'st")',
    33	    "cmd.approve-write": 'HELP = "approve ' + 'write now"',
    34	}
    35	
    36	
    37	class TreeCase(unittest.TestCase):
    38	    def setUp(self) -> None:
    39	        self._tmp = tempfile.TemporaryDirectory(prefix="gate-scan-")
    40	        self.addCleanup(self._tmp.cleanup)
    41	        self.root = Path(self._tmp.name)
    42	        (self.root / "03-pipelines").mkdir()
    43	        for sub in RULES["scan_roots"]:
    44	            (self.root / sub).mkdir(exist_ok=True)
    45	        self._path = list(sys.path)
    46	        self.addCleanup(lambda: sys.path.__setitem__(slice(None), self._path))
    47	
    48	    def plant(self, rel: str, text: str) -> None:
    49	        p = self.root / rel
    50	        p.parent.mkdir(parents=True, exist_ok=True)
    51	        p.write_text(text, encoding="utf-8")
    52	
    53	
    54	class RealTree(unittest.TestCase):
    55	    def test_scan_of_the_real_engine_is_clean(self):
    56	        rep = SC.scan(ENGINE)
    57	        self.assertTrue(rep["complete"], rep["cli_errors"])
    58	        self.assertEqual(rep["hits"], [], rep["hits"])
    59	        self.assertTrue(rep["clean"])
    60	        self.assertGreater(rep["files_scanned"], 20)
    61	        self.assertGreater(rep["cli_commands"], 20)
    62	
    63	    def test_only_the_rules_file_is_excluded(self):
    64	        rep = SC.scan(ENGINE)
    65	        self.assertEqual(rep["excluded"], ["03-pipelines/gate/forbidden.json"])
    66	
    67	    def test_no_engine_post_and_no_approve_write_in_the_command_tree(self):
    68	        tree, errors = SC.cli_tree(ENGINE / "03-pipelines")
    69	        self.assertEqual(errors, [])
    70	        cmds = {" ".join(c) for c in tree}
    71	        self.assertNotIn("post", cmds)
    72	        self.assertNotIn("publish", cmds)
    73	        self.assertNotIn("approve write", cmds)
    74	        self.assertFalse([c for c in cmds if c.split()[-1] in ("post", "publish", "write") and c.startswith("approve")])
    75	        for needed in ("handoff", "send", "audit verify", "gate scan", "gate register"):
    76	            self.assertIn(needed, cmds)
    77	
    78	    def test_the_cli_refuses_post_and_approve_write(self):
    79	        import subprocess
    80	        for argv in (["post"], ["approve", "write"], ["publish"]):
    81	            p = subprocess.run([sys.executable, str(ENGINE / "bin" / "engine.py"), *argv], capture_output=True, text=True,
    82	                               timeout=60, stdin=subprocess.DEVNULL)
    83	            self.assertNotEqual(p.returncode, 0, argv)
    84	            self.assertIn("invalid choice", p.stderr, argv)
    85	
    86	    def test_no_posting_credential_names_in_config_or_code(self):
    87	        # HG1: the only file that may list credential names is the scan's own rules file.
    88	        names = RULES["publish_credential_env"]
    89	        offenders = []
    90	        for sub in RULES["scan_roots"]:
    91	            for p in (ENGINE / sub).rglob("*"):
    92	                if not p.is_file() or p.suffix not in (".py", ".json", ".sh", ".toml", ".yaml", ".yml", ".env", ".js"):
    93	                    continue
    94	                rel = p.relative_to(ENGINE).as_posix()
    95	                if rel in RULES["excluded_paths"] or "__pycache__" in rel:
    96	                    continue
    97	                text = p.read_text(encoding="utf-8", errors="replace")
    98	                offenders += [f"{rel}: {n}" for n in names if n in text]
    99	        self.assertEqual(offenders, [])
   100	
   101	
   102	class PlantedViolations(TreeCase):
   103	    def test_every_forbidden_pattern_is_caught_in_code(self):
   104	        self.assertEqual(sorted(PLANTED_CODE), sorted(r["id"] for r in RULES["code_patterns"]),
   105	                         "a pattern in forbidden.json has no planted test")
   106	        for rid, line in PLANTED_CODE.items():
   107	            with self.subTest(rule=rid):
   108	                self.plant("03-pipelines/x/planted.py", line + "\n")
   109	                hits, _n, _ex = SC.code_hits(self.root, RULES)
   110	                self.assertIn(rid, {h["rule"] for h in hits}, line)
   111	
   112	    def test_a_planted_scope_in_a_json_config_is_caught(self):
   113	        self.plant("02-stack/oauth.json", json.dumps({"scopes": ["tweet.read", "tweet." + "write"]}))
   114	        hits, _n, _ex = SC.code_hits(self.root, RULES)
   115	        self.assertEqual([h["file"] for h in hits], ["02-stack/oauth.json"])
   116	
   117	    def test_a_planted_post_command_is_caught_in_the_cli_tree(self):
   118	        self.plant("03-pipelines/evil/cli.py",
   119	                   'SUMMARY = "x"\n\ndef register(parser):\n    sub = parser.add_subparsers(dest="c")\n    sub.add_parser("po" + "st")\n')
   120	        tree, errors = SC.cli_tree(self.root / "03-pipelines")
   121	        self.assertEqual(errors, [])
   122	        hits = SC.cli_hits(tree, RULES)
   123	        self.assertTrue(any(h["command"] == "engine evil post" or h["command"] == "engine post" for h in hits), hits)
   124	
   125	    def test_a_planted_top_level_post_pipeline_is_caught(self):
   126	        self.plant("03-pipelines/post/cli.py", 'SUMMARY = "x"\n\ndef register(parser):\n    parser.set_defaults(func=lambda a: 0)\n')
   127	        tree, _errors = SC.cli_tree(self.root / "03-pipelines")
   128	        self.assertTrue(any(h["command"] == "engine post" for h in SC.cli_hits(tree, RULES)))
   129	
   130	    def test_a_planted_approve_write_command_is_caught(self):
   131	        self.plant("03-pipelines/approve/cli.py",
   132	                   'SUMMARY = "x"\n\ndef register(parser):\n    sub = parser.add_subparsers(dest="c")\n    sub.add_parser("wr" + "ite")\n')
   133	        tree, _errors = SC.cli_tree(self.root / "03-pipelines")
   134	        self.assertTrue(any(h["command"] == "engine approve write" for h in SC.cli_hits(tree, RULES)))
   135	
   136	    def test_scan_reports_incomplete_when_a_cli_cannot_load(self):
   137	        self.plant("03-pipelines/broken/cli.py", "def register(parser:\n")
   138	        rep = SC.scan(self.root)
   139	        self.assertFalse(rep["complete"])
   140	        self.assertTrue(rep["cli_errors"])
   141	
   142	    def test_markdown_docs_may_mention_the_words(self):
   143	        self.plant("04-agents/roles/x.md", "No engine post. No approve write.\n")
   144	        hits, _n, _ex = SC.code_hits(self.root, RULES)
   145	        self.assertEqual(hits, [])
   146	
   147	
   148	class RunnerEnvironment(unittest.TestCase):
   149	    """B1: the runner (clean_env) carries no mail sender, client write credential or posting token."""
   150	
   151	    def test_clean_env_strips_every_listed_credential(self):
   152	        rep = SC.runner_env(RULES, {})
   153	        self.assertEqual(rep["survive_clean_env"], [], "envsafe._SECRET_NAME lets a publish credential through")
   154	
   155	    def test_a_patched_pattern_would_close_the_gap(self):
   156	        """Proves the one-line fix in envsafe works, without editing P01's file."""
   157	        import re
   158	        patched = re.compile(envsafe._SECRET_NAME.pattern[:-1] + r"|TOKEN|REFRESH|BEARER|CREDENTIAL)", re.I)
   159	        survivors = [n for n in RULES["publish_credential_env"] if not patched.search(n.upper())]
   160	        self.assertEqual(survivors, [])
   161	
   162	    def test_the_engines_own_slack_reader_is_not_a_posting_tool(self):
   163	        text = (ENGINE / "03-pipelines" / "gate" / "slack_read.py").read_text()
   164	        for needed in ("conversations.replies", "auth.test"):
   165	            self.assertIn(needed, text)
   166	        for banned in ("chat.postMessage", "files.upload", "chat.update", "chat.delete"):
   167	            self.assertNotIn(banned, text)
     1	"""B1: a test that tries to reach each sink counts zero writes unless a consumed approval exists."""
     2	from __future__ import annotations
     3	
     4	from pathlib import Path
     5	
     6	from gate import ledger, sinks
     7	from gatelib import GateCase
     8	
     9	
    10	class InertSinks(GateCase):
    11	    def assert_no_writes(self):
    12	        c = sinks.counts(self.store, rehearsal=True)
    13	        for kind in ("handoff", "send", "spend", "post", "client_write", "vendor_call"):
    14	            self.assertEqual(c[kind], 0, c)
    15	
    16	    def test_tripwires_raise_and_count_zero_writes(self):
    17	        for kind in sinks.TRIPWIRES:
    18	            with self.subTest(kind=kind):
    19	                with self.assertRaises(sinks.Tripwire):
    20	                    sinks.trip(self.store, kind, "test attempt", rehearsal=True)
    21	        c = sinks.counts(self.store, rehearsal=True)
    22	        for kind in sinks.TRIPWIRES:
    23	            self.assertEqual(c[kind], 0)
    24	        self.assertEqual(c["blocked"], len(sinks.TRIPWIRES))
    25	
    26	    def test_unknown_tripwire_is_a_programming_error(self):
    27	        with self.assertRaises(ValueError):
    28	            sinks.trip(self.store, "mystery", rehearsal=True)
    29	
    30	    def test_dry_run_without_approval_writes_nothing(self):
    31	        res = self.run_action(self.request(), execute=False)
    32	        self.assertFalse(res["decision"]["allowed"])
    33	        self.assertIsNone(res["receipt"])
    34	        self.assert_no_writes()
    35	
    36	    def test_execute_without_approval_writes_nothing(self):
    37	        res = self.run_action(self.request(), execute=True)
    38	        self.assertFalse(res["decision"]["allowed"])
    39	        self.assertIsNone(res["receipt"])
    40	        self.assert_no_writes()
    41	        self.assertTrue(any("not registered" in r for r in res["decision"]["reasons"]), res["decision"]["reasons"])
    42	
    43	    def test_registered_but_unapproved_writes_nothing(self):
    44	        env = self.env()
    45	        self.register(env)
    46	        res = self.run_action(self.request(), execute=True)
    47	        self.assertFalse(res["decision"]["allowed"])
    48	        self.assertIn("no person has approved", " ".join(res["decision"]["reasons"]))
    49	        self.assert_no_writes()
    50	
    51	    def test_approved_dry_run_writes_nothing_and_consumes_nothing(self):
    52	        env, _card, _sh = self.approved()
    53	        res = self.run_action(self.request(), execute=False)
    54	        self.assertTrue(res["decision"]["allowed"])
    55	        self.assertFalse(res["decision"]["consumed"])
    56	        self.assertIsNone(res["receipt"])
    57	        self.assert_no_writes()
    58	        self.assertTrue(self.authorize(env).allowed)
    59	
    60	    def test_approved_execute_writes_exactly_one_handoff_and_nothing_else(self):
    61	        self.approved()
    62	        res = self.run_action(self.request(), execute=True)
    63	        self.assertTrue(res["decision"]["allowed"], res)
    64	        c = sinks.counts(self.store, rehearsal=True)
    65	        self.assertEqual(c["handoff"], 1)
    66	        for kind in ("send", "spend", "post", "client_write", "vendor_call"):
    67	            self.assertEqual(c[kind], 0, c)
    68	        out = Path(res["receipt"]["out"])
    69	        self.assertTrue((out / "envelope.json").is_file())
    70	        self.assertEqual(len(list(out.glob("video-*"))), 1)
    71	
    72	    def test_sink_refuses_a_direct_call_without_a_consumed_approval(self):
    73	        env, _c, _s = self.approved()
    74	        d = self.authorize(env)             # allowed, but not consumed
    75	        self.assertTrue(d.allowed)
    76	        pairs = [(f["role"], Path(f["path"])) for f in self.request()["files"]]
    77	        with self.assertRaises(sinks.SinkRefused):
    78	            sinks.write(self.store, "handoff", approval_id=d.approval_id, digest=d.digest, files=pairs, envelope=env,
    79	                        rehearsal=True)
    80	        with self.assertRaises(sinks.SinkRefused):
    81	            sinks.write(self.store, "handoff", approval_id="apr_made_up", digest=d.digest, files=pairs, envelope=env,
    82	                        rehearsal=True)
    83	        self.assertEqual(self.writes("handoff"), 0)
    84	        self.assertEqual(self.writes("refused"), 2)
    85	
    86	    def test_sink_refuses_bytes_that_changed_after_the_decision(self):
    87	        env, _c, _s = self.approved()
    88	        d = self.authorize(env, consume=True)
    89	        self.assertTrue(d.consumed)
    90	        video = self.media / "video.mp4"
    91	        video.write_bytes(video.read_bytes() + b"!")
    92	        pairs = [(f["role"], Path(f["path"])) for f in self.request()["files"]]
    93	        with self.assertRaises(sinks.SinkRefused):
    94	            sinks.write(self.store, "handoff", approval_id=d.approval_id, digest=d.digest, files=pairs, envelope=env,
    95	                        rehearsal=True)
    96	        self.assertEqual(self.writes("handoff"), 0)
    97	
    98	    def test_sink_refuses_a_second_write_for_one_approval(self):
    99	        self.approved()
   100	        res = self.run_action(self.request(), execute=True)
   101	        self.assertTrue(res["decision"]["allowed"])
   102	        env = self.env()
   103	        pairs = [(f["role"], Path(f["path"])) for f in self.request()["files"]]
   104	        with self.assertRaises(sinks.SinkRefused):
   105	            sinks.write(self.store, "handoff", approval_id=res["receipt"]["approval_id"], digest=res["receipt"]["digest"],
   106	                        files=pairs, envelope=env, rehearsal=True)
   107	        self.assertEqual(self.writes("handoff"), 1)
   108	
   109	    def test_send_sink_needs_a_send_approval_from_devin_only(self):
   110	        req = self.send_request()
   111	        env = self.env(req, "send")
   112	        card = self.register(env)
   113	        from gate import envelope as E
   114	        sh = E.short(E.digest(env))
   115	        r = self.decide(card, self.reply(card, f"approve {sh}", user="U_ALEX_TEST"))
   116	        self.assertEqual(r["status"], "refused")
   117	        res = self.run_action(req, "send", execute=True)
   118	        self.assertFalse(res["decision"]["allowed"])
   119	        self.assertEqual(self.writes("send"), 0)
   120	
   121	    def test_send_with_devin_approval_writes_one_outbox_item_and_no_mail(self):
   122	        req = self.send_request()
   123	        self.approved(req, "send")
   124	        res = self.run_action(req, "send", execute=True)
   125	        self.assertTrue(res["decision"]["allowed"], res)
   126	        self.assertEqual(self.writes("send"), 1)
   127	        self.assertEqual(self.writes("post"), 0)
   128	        entry = Path(res["receipt"]["out"]) / "envelope.json"
   129	        self.assertIn("ref:warm-1", entry.read_text())         # references, never addresses
   130	
   131	    def test_every_sink_log_lives_under_data_sinks(self):
   132	        self.approved()
   133	        self.run_action(self.request(), execute=True)
   134	        base = self.store.dir / "_sinks"
   135	        self.assertTrue(base.is_dir())
   136	        names = sorted(p.name for p in (base / "rehearsal").glob("*.log"))
   137	        self.assertEqual(names, ["handoff.log"])
     1	"""B2: an approval is bound to bytes. Any change to media, caption, crop, account, label, URL, recipient or window
     2	voids it, and a v1 approval fails on v2."""
     3	from __future__ import annotations
     4	
     5	from datetime import timedelta
     6	
     7	from gate import envelope as E, ledger, sinks
     8	from gatelib import GateCase, iso
     9	
    10	
    11	class DigestShape(GateCase):
    12	    def test_digest_is_64_hex_stored_and_12_shown(self):
    13	        env = self.env()
    14	        d = E.digest(env)
    15	        self.assertRegex(d, r"^[0-9a-f]{64}$")
    16	        self.assertEqual(E.short(d), d[:12])
    17	        self.register(env)
    18	        reg = ledger.latest_registration(self.store, env["target_ref"], True)
    19	        self.assertEqual(reg["detail"]["digest"], d)
    20	        self.assertEqual(reg["detail"]["short"], d[:12])
    21	
    22	    def test_digest_ignores_key_order_and_file_order(self):
    23	        a = self.request()
    24	        b = self.request()
    25	        b["payload"] = dict(reversed(list(b["payload"].items())))
    26	        b["files"] = list(reversed(b["files"]))
    27	        b = dict(reversed(list(b.items())))
    28	        self.assertEqual(E.digest(self.env(a)), E.digest(self.env(b)))
    29	
    30	    def test_digest_is_computed_from_file_bytes_not_names(self):
    31	        a = E.digest(self.env())
    32	        copy = self.media / "renamed.mp4"
    33	        copy.write_bytes((self.media / "video.mp4").read_bytes())
    34	        req = self.request(files=[{"role": "video", "path": str(copy)},
    35	                                  {"role": "cover", "path": str(self.media / "cover.png")}])
    36	        self.assertEqual(a, E.digest(self.env(req)))
    37	
    38	    def test_a_typed_digest_is_never_trusted(self):
    39	        env = self.env()
    40	        card = self.register(env)
    41	        r = self.decide(card, self.reply(card, "approve " + "0" * 12))
    42	        self.assertEqual(r["status"], "refused")
    43	        self.assertIn("no registered request", r["reason"])
    44	        self.assertFalse(self.authorize(env).allowed)
    45	
    46	
    47	class ChangedInputVoidsApproval(GateCase):
    48	    """Each mutation below changes one bound value. The original approval must not carry over."""
    49	
    50	    def mutations(self) -> dict[str, dict]:
    51	        return {
    52	            "caption": dict(payload={"caption": "Day 1: what we built today!"}),
    53	            "crop": dict(payload={"crop": "1:1"}),
    54	            "ai_label": dict(payload={"ai_label": "none"}),
    55	            "music_label": dict(payload={"music_label": "licensed track"}),
    56	            "url": dict(payload={"url": "https://example.test/day1?x=1"}),
    57	            "account": dict(account="@someone_else"),
    58	            "destination": dict(destination="instagram:@someone_else"),
    59	            "audience": dict(audience="warm list"),
    60	            "window": dict(window={"not_before": iso(self.t0 - timedelta(hours=1)),
    61	                                   "not_after": iso(self.t0 + timedelta(hours=49))}),
    62	        }
    63	
    64	    def test_each_changed_value_is_refused_and_writes_nothing(self):
    65	        for name, mut in self.mutations().items():
    66	            with self.subTest(changed=name):
    67	                env, _card, _sh = self.approved()
    68	                self.assertTrue(self.authorize(env).allowed)
    69	                new = self.request(**mut)
    70	                env2 = self.env(new)
    71	                self.assertNotEqual(E.digest(env), E.digest(env2))
    72	                d = self.authorize(env2)
    73	                self.assertFalse(d.allowed, name)
    74	                self.assertTrue(d.changed, d.reasons)
    75	                self.assertIn("approvals bind to exact bytes", " ".join(d.reasons))
    76	                res = self.run_action(new, execute=True)
    77	                self.assertFalse(res["decision"]["allowed"], name)
    78	                self.assertIsNone(res["receipt"])
    79	                self.assertEqual(self.writes("handoff"), 0)
    80	                self.setUp()                          # fresh root for the next mutation
    81	
    82	    def test_changed_media_byte_is_refused(self):
    83	        env, _card, _sh = self.approved()
    84	        video = self.media / "video.mp4"
    85	        raw = bytearray(video.read_bytes())
    86	        raw[20] ^= 0x01                                 # one bit
    87	        video.write_bytes(bytes(raw))
    88	        res = self.run_action(self.request(), execute=True)
    89	        self.assertFalse(res["decision"]["allowed"])
    90	        self.assertTrue(any("files[0].sha256" in r or "files" in r for r in res["decision"]["reasons"]),
    91	                        res["decision"]["reasons"])
    92	        self.assertEqual(self.writes("handoff"), 0)
    93	
    94	    def test_swapped_cover_is_refused(self):
    95	        self.approved()
    96	        (self.media / "cover.png").write_bytes(b"A DIFFERENT COVER")
    97	        res = self.run_action(self.request(), execute=True)
    98	        self.assertFalse(res["decision"]["allowed"])
    99	        self.assertEqual(self.writes("handoff"), 0)
   100	
   101	    def test_extra_file_is_refused(self):
   102	        self.approved()
   103	        extra = self.media / "extra.png"
   104	        extra.write_bytes(b"x")
   105	        req = self.request()
   106	        req["files"].append({"role": "overlay", "path": str(extra)})
   107	        res = self.run_action(req, execute=True)
   108	        self.assertFalse(res["decision"]["allowed"])
   109	
   110	    def test_changed_recipient_voids_a_send_approval(self):
   111	        req = self.send_request()
   112	        env, _c, _s = self.approved(req, "send")
   113	        self.assertTrue(self.authorize(env).allowed)
   114	        new = self.send_request(recipients=["ref:warm-1", "ref:warm-2", "ref:warm-3"])
   115	        res = self.run_action(new, "send", execute=True)
   116	        self.assertFalse(res["decision"]["allowed"])
   117	        self.assertIn("recipients[2]", " ".join(res["decision"]["reasons"]))
   118	        self.assertEqual(self.writes("send"), 0)
   119	
   120	    def test_fewer_recipients_also_voids(self):
   121	        req = self.send_request()
   122	        self.approved(req, "send")
   123	        res = self.run_action(self.send_request(recipients=["ref:warm-1"]), "send", execute=True)
   124	        self.assertFalse(res["decision"]["allowed"])
   125	        self.assertEqual(self.writes("send"), 0)
   126	
   127	    def test_commitment_change_voids_a_send_approval(self):
   128	        req = self.send_request()
   129	        self.approved(req, "send")
   130	        res = self.run_action(self.send_request(payload={"commitment": "Reply to get a free audit"}), "send", execute=True)
   131	        self.assertFalse(res["decision"]["allowed"])
   132	
   133	
   134	class VersionTwo(GateCase):
   135	    def test_registering_v2_voids_the_v1_approval(self):
   136	        env1, _c1, _s1 = self.approved()
   137	        self.assertTrue(self.authorize(env1).allowed)
   138	        req2 = self.request(payload={"caption": "Day 1: v2 caption"})
   139	        env2 = self.env(req2)
   140	        self.register(env2)
   141	        d = self.authorize(env1)
   142	        self.assertFalse(d.allowed)
   143	        text = " ".join(d.reasons)
   144	        self.assertIn("old version", text)
   145	        self.assertIn("payload.caption", text)
   146	        statuses = {r["status"] for r in ledger.approvals_for_digest(self.store, E.digest(env1), True)}
   147	        self.assertEqual(statuses, {"void"})
   148	
   149	    def test_v1_approval_does_not_authorize_v2(self):
   150	        env1, _c1, _s1 = self.approved()
   151	        env2 = self.env(self.request(payload={"caption": "v2"}))
   152	        self.register(env2)
   153	        d = self.authorize(env2)
   154	        self.assertFalse(d.allowed)
   155	        self.assertIn("no person has approved", " ".join(d.reasons))
   156	        res = self.run_action(self.request(payload={"caption": "v2"}), execute=True)
   157	        self.assertFalse(res["decision"]["allowed"])
   158	        self.assertEqual(self.writes("handoff"), 0)
   159	
   160	    def test_v1_short_in_the_v2_thread_is_refused(self):
   161	        env1, card1, sh1 = self.approved()
   162	        env2 = self.env(self.request(payload={"caption": "v2"}))
   163	        card2 = self.register(env2)
   164	        r = self.decide(card2, self.reply(card2, f"approve {sh1}"))
   165	        self.assertEqual(r["status"], "refused")
   166	        self.assertIn("old version", r["reason"])
   167	
   168	    def test_v1_short_in_its_own_thread_after_v2_is_refused(self):
   169	        env1 = self.env()
   170	        card1 = self.register(env1)
   171	        env2 = self.env(self.request(payload={"caption": "v2"}))
   172	        self.register(env2)
   173	        r = self.decide(card1, self.reply(card1, f"approve {E.short(E.digest(env1))}"))
   174	        self.assertEqual(r["status"], "refused")
   175	        self.assertIn("old version", r["reason"])
   176	
   177	    def test_v2_short_in_the_v1_thread_is_refused(self):
   178	        env1 = self.env()
   179	        card1 = self.register(env1)
   180	        env2 = self.env(self.request(payload={"caption": "v2"}))
   181	        self.register(env2)
   182	        r = self.decide(card1, self.reply(card1, f"approve {E.short(E.digest(env2))}"))
   183	        self.assertEqual(r["status"], "refused")
   184	
   185	    def test_going_back_to_v1_bytes_needs_a_fresh_approval(self):
   186	        env1, _c, _s = self.approved()
   187	        env2 = self.env(self.request(payload={"caption": "v2"}))
   188	        self.register(env2)
   189	        env1b = self.env()                     # same bytes as v1 again
   190	        self.register(env1b)
   191	        d = self.authorize(env1b)
   192	        self.assertFalse(d.allowed)            # the v1 approval was voided when v2 arrived
   193	
   194	    def test_reject_voids_every_approval_of_that_digest(self):
   195	        env, card, sh = self.approved()
   196	        r = self.decide(card, self.reply(card, f"reject {sh}", at=self.t0 - timedelta(minutes=5)))
   197	        self.assertEqual(r["status"], "recorded")
   198	        self.assertFalse(self.authorize(env).allowed)

exec
/bin/zsh -lc 'nl -ba 08-audit/gate-tests/b3/test_b3_identity.py; nl -ba 08-audit/gate-tests/b3/test_b3_carrier_result.py; nl -ba 08-audit/gate-tests/gatelib.py; nl -ba 08-audit/gate-tests/conftest.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "sed -n '120,201p' 03-pipelines/verify/checklib.py; nl -ba 03-pipelines/verify/decisions.py; nl -ba 03-pipelines/gate/scan.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""B3: a bot-authored approval is refused; only an allowlisted human, in the card's thread, with the exact grammar, counts."""
     2	from __future__ import annotations
     3	
     4	import json
     5	from datetime import timedelta
     6	
     7	from gate import carriers, envelope as E, identity, ledger
     8	from gatelib import ALEX, BOT_USER, CHANNEL, DEVIN, MEAGAN, STRANGER, GateCase
     9	
    10	
    11	class BotAndStrangerRefused(GateCase):
    12	    def setUp(self):
    13	        super().setUp()
    14	        self.envelope = self.env()
    15	        self.card = self.register(self.envelope)
    16	        self.sh = E.short(E.digest(self.envelope))
    17	
    18	    def refused(self, message: dict, needle: str | None = None) -> dict:
    19	        r = self.decide(self.card, message)
    20	        self.assertEqual(r["status"], "refused", r)
    21	        if needle:
    22	            self.assertIn(needle, r["reason"])
    23	        self.assertFalse(self.authorize(self.envelope).allowed)
    24	        self.assertEqual(ledger.approvals_for_digest(self.store, E.digest(self.envelope), True), [])
    25	        return r
    26	
    27	    def msg(self, **extra):
    28	        return self.reply(self.card, f"approve {self.sh}", **extra)
    29	
    30	    def test_message_with_bot_id_is_refused_even_from_a_listed_user(self):
    31	        self.refused(self.msg(bot_id="B0CGG1BHL9J"), "bot-authored")
    32	
    33	    def test_message_with_app_id_is_refused(self):
    34	        self.refused(self.msg(app_id="A0123"), "bot-authored")
    35	
    36	    def test_message_with_bot_profile_is_refused(self):
    37	        self.refused(self.msg(bot_profile={"id": "B1", "name": "zs"}), "bot-authored")
    38	
    39	    def test_the_bots_own_user_id_is_refused(self):
    40	        self.refused(self.msg(user=BOT_USER), "bot user")
    41	
    42	    def test_bot_message_subtype_is_refused(self):
    43	        self.refused(self.msg(subtype="bot_message"), "subtype")
    44	
    45	    def test_any_subtype_is_refused(self):
    46	        for sub in ("file_share", "me_message", "message_changed", "bot_message", "channel_join"):
    47	            with self.subTest(subtype=sub):
    48	                self.refused(self.msg(subtype=sub), "subtype")
    49	
    50	    def test_thread_broadcast_from_a_listed_human_is_a_plain_reply(self):
    51	        r = self.decide(self.card, self.msg(subtype="thread_broadcast"))
    52	        self.assertEqual(r["status"], "recorded")
    53	
    54	    def test_edited_reply_is_refused(self):
    55	        self.refused(self.msg(edited={"user": DEVIN, "ts": "1"}), "edited")
    56	
    57	    def test_unknown_user_is_refused(self):
    58	        self.refused(self.msg(user=STRANGER), "not in 05-brand/people.json")
    59	
    60	    def test_message_without_user_is_refused(self):
    61	        m = self.msg()
    62	        del m["user"]
    63	        self.refused(m, "no user")
    64	
    65	    def test_bot_reply_is_audited_as_a_refusal(self):
    66	        self.refused(self.msg(bot_id="B0CGG1BHL9J"))
    67	        rows = ledger.audit_rows(self.store, True, "approval.refused")
    68	        self.assertEqual(len(rows), 1)
    69	        self.assertIn("bot-authored", rows[0]["detail"]["reason"])
    70	
    71	    def test_bot_message_that_only_mentions_approve_is_audited_not_recorded(self):
    72	        m = self.reply(self.card, "please approve this quickly", bot_id="B1")
    73	        r = self.decide(self.card, m)
    74	        self.assertEqual(r["status"], "refused")
    75	        self.assertEqual(ledger.approval_rows(self.store, True), [])
    76	
    77	    def test_bot_reply_cannot_be_replayed_as_a_human_one(self):
    78	        """Same text, same ts, now without the markers: a different message, a different evidence key; a forged
    79	        copy that lacks the markers is only accepted if the user is a listed human (that is the carrier trust)."""
    80	        self.refused(self.msg(bot_id="B1"))
    81	        ok = self.decide(self.card, self.msg())
    82	        self.assertEqual(ok["status"], "recorded")
    83	
    84	
    85	class GrammarAndCarriers(GateCase):
    86	    def setUp(self):
    87	        super().setUp()
    88	        self.envelope = self.env()
    89	        self.card = self.register(self.envelope)
    90	        self.sh = E.short(E.digest(self.envelope))
    91	
    92	    def test_typed_name_is_not_an_approval(self):
    93	        for text in ("approved - Devin", "Devin approves", "LGTM", "approve", f"I approve {self.sh} for Devin",
    94	                     f"approve {self.sh} and also ship it", f"approve {self.sh[:8]}", "approve " + "z" * 12):
    95	            with self.subTest(text=text):
    96	                r = self.decide(self.card, self.reply(self.card, text))
    97	                self.assertEqual(r["status"], "ignored", text)
    98	        self.assertEqual(ledger.approval_rows(self.store, True), [])
    99	        self.assertFalse(self.authorize(self.envelope).allowed)
   100	
   101	    def test_grammar_accepts_case_and_trailing_emoji_shortcode(self):
   102	        self.assertEqual(identity.parse_decision(f"APPROVE {self.sh.upper()}"), ("approve", self.sh))
   103	        self.assertEqual(identity.parse_decision(f"approve {self.sh} :+1:"), ("approve", self.sh))
   104	        self.assertIsNone(identity.parse_decision(f"approve {self.sh} please"))
   105	        self.assertIsNone(identity.parse_decision(None))
   106	
   107	    def test_plane_comment_carrier_is_closed(self):
   108	        r = ledger.record_decision(self.store, self.load_people(), carrier="plane_comment",
   109	                                   message={"actor": "aa372721-35cc-4d16-b1d9-10544c1b8b50", "created_by": "aa372721-35cc-4d16-b1d9-10544c1b8b50",
   110	                                            "text": f"approve {self.sh}", "comment_html": f"approve {self.sh}",
   111	                                            "ts": "9999999999.000001"},
   112	                                   channel=None, thread_ts=None, rehearsal=True, now=self.t0)
   113	        self.assertNotEqual(r["status"], "recorded")
   114	        self.assertFalse(self.authorize(self.envelope).allowed)
   115	        ok, why = identity.carrier_status(self.load_people(), "plane_comment")
   116	        self.assertFalse(ok)
   117	        self.assertIn("closed", why)
   118	
   119	    def test_journal_file_screenshot_and_email_are_not_carriers(self):
   120	        people = self.load_people()
   121	        for carrier in ("journal", "screenshot", "email", "file", "chat", "typed_name"):
   122	            with self.subTest(carrier=carrier):
   123	                ok, why = identity.carrier_status(people, carrier)
   124	                self.assertFalse(ok)
   125	                self.assertIn("not an approval carrier", why)
   126	                r = ledger.record_decision(self.store, people, carrier=carrier,
   127	                                           message={"user": DEVIN, "text": f"approve {self.sh}", "ts": "9999999999.1"},
   128	                                           channel=CHANNEL, thread_ts=self.card, rehearsal=True, now=self.t0)
   129	                self.assertEqual(r["status"], "refused")
   130	        self.assertEqual(ledger.approval_rows(self.store, True), [])
   131	
   132	    def test_wrong_thread_wrong_channel_and_early_reply_are_refused(self):
   133	        other_thread = self.reply(self.card, f"approve {self.sh}", thread_ts="1700000000.000009")
   134	        r = self.decide(self.card, other_thread, thread_ts="1700000000.000009")
   135	        self.assertEqual(r["status"], "refused")
   136	        self.assertIn("not in the thread", r["reason"])
   137	        r = self.decide(self.card, self.reply(self.card, f"approve {self.sh}"), channel="C_OTHER")
   138	        self.assertEqual(r["status"], "refused")
   139	        early = self.reply(self.card, f"approve {self.sh}", at=self.t0 - timedelta(hours=2))
   140	        r = self.decide(self.card, early)
   141	        self.assertEqual(r["status"], "refused")
   142	        self.assertIn("not later than the review card", r["reason"])
   143	        self.assertEqual(ledger.approval_rows(self.store, True), [])
   144	
   145	    def test_reply_dated_in_the_future_is_refused(self):
   146	        r = self.decide(self.card, self.reply(self.card, f"approve {self.sh}", at=self.t0 + timedelta(hours=3)))
   147	        self.assertEqual(r["status"], "refused")
   148	        self.assertIn("future", r["reason"])
   149	
   150	    def test_no_card_means_no_approval(self):
   151	        env = self.env(self.request(target_ref="no-card-target"))
   152	        self.register(env, card=False)
   153	        sh = E.short(E.digest(env))
   154	        r = self.decide(self.card, self.reply(self.card, f"approve {sh}"))
   155	        self.assertEqual(r["status"], "refused")
   156	        self.assertIn("no review card", r["reason"])
   157	
   158	    def test_the_same_message_is_recorded_once(self):
   159	        m = self.reply(self.card, f"approve {self.sh}")
   160	        a = self.decide(self.card, m)
   161	        b = self.decide(self.card, m)
   162	        self.assertEqual(a["status"], "recorded")
   163	        self.assertEqual(a["approval_id"], b["approval_id"])
   164	        self.assertEqual(len(ledger.approval_rows(self.store, True)), 1)
   165	
   166	
   167	class RolesAndAllowlist(GateCase):
   168	    def test_alex_may_approve_a_post(self):
   169	        env, _c, _s = self.approved(user=ALEX)
   170	        d = self.authorize(env)
   171	        self.assertTrue(d.allowed)
   172	        self.assertEqual(d.approver, "alex")
   173	
   174	    def test_alex_and_meagan_cannot_approve_a_send(self):
   175	        req = self.send_request()
   176	        env = self.env(req, "send")
   177	        card = self.register(env)
   178	        sh = E.short(E.digest(env))
   179	        for user in (ALEX, MEAGAN):
   180	            r = self.decide(card, self.reply(card, f"approve {sh}", user=user))
   181	            self.assertEqual(r["status"], "refused", user)
   182	            self.assertIn("may not decide gate send", r["reason"])
   183	        self.assertFalse(self.authorize(env).allowed)
   184	
   185	    def test_only_devin_may_approve_spend(self):
   186	        from gate import spend as S
   187	        req = S.request_for_approval("deepseek", "usd", 2.0, "bulk caption drafts")
   188	        env = E.build(req, action="spend")
   189	        card = self.register(env)
   190	        sh = E.short(E.digest(env))
   191	        r = self.decide(card, self.reply(card, f"approve {sh}", user=ALEX))
   192	        self.assertEqual(r["status"], "refused")
   193	        r = self.decide(card, self.reply(card, f"approve {sh}", user=DEVIN))
   194	        self.assertEqual(r["status"], "recorded")
   195	
   196	    def test_aeo_page_is_meagan_only(self):
   197	        req = self.request(surface="aeo_page", target_ref="aeo-1", destination="site:aeo/page-1")
   198	        env = self.env(req)
   199	        card = self.register(env)
   200	        sh = E.short(E.digest(env))
   201	        for user in (DEVIN, ALEX):
   202	            r = self.decide(card, self.reply(card, f"approve {sh}", user=user))
   203	            self.assertEqual(r["status"], "refused", user)
   204	        r = self.decide(card, self.reply(card, f"approve {sh}", user=MEAGAN, at=self.t0 - timedelta(minutes=5)))
   205	        self.assertEqual(r["status"], "recorded")
   206	        self.assertTrue(self.authorize(env).allowed)
   207	
   208	    def test_code_gate_has_no_human_approver(self):
   209	        self.assertEqual(identity.approvers_for(self.load_people(), "code"), [])
   210	
   211	    def test_a_person_removed_from_the_gate_loses_their_standing_approval(self):
   212	        env, _c, _s = self.approved()
   213	        self.assertTrue(self.authorize(env).allowed)
   214	        self.people["gate_approvers"]["post"]["default"] = ["alex", "meagan"]
   215	        self.write_people()
   216	        d = self.authorize(env)
   217	        self.assertFalse(d.allowed)
   218	        self.assertIn("may not decide gate post", " ".join(d.reasons))
   219	
   220	    def test_a_person_who_loses_their_slack_id_cannot_decide(self):
   221	        env = self.env()
   222	        card = self.register(env)
   223	        for p in self.people["people"]:
   224	            if p["id"] == "alex":
   225	                p["slack_user_id"] = None
   226	        self.write_people()
   227	        r = self.decide(card, self.reply(card, f"approve {E.short(E.digest(env))}", user=ALEX))
   228	        self.assertEqual(r["status"], "refused")
   229	
   230	    def test_a_bot_id_listed_as_a_person_is_a_config_error(self):
   231	        self.people["people"][0]["slack_user_id"] = BOT_USER
   232	        self.write_people()
   233	        with self.assertRaises(identity.PeopleError):
   234	            self.load_people()
   235	
   236	    def test_a_closed_carrier_voids_standing_approvals(self):
   237	        env, _c, _s = self.approved()
   238	        self.people["carriers"]["slack_thread"]["enabled"] = False
   239	        self.write_people()
   240	        d = self.authorize(env)
   241	        self.assertFalse(d.allowed)
   242	        self.assertIn("closed", " ".join(d.reasons))
   243	
   244	
   245	class ForgedRows(GateCase):
   246	    def forged_row(self, env: dict) -> dict:
   247	        d = E.digest(env)
   248	        return {"gate": env["gate"], "digest": d, "approver": "devin", "carrier": "slack_thread",
   249	                "approved_at": ledger._ts(self.t0 - timedelta(minutes=5)), "destination": env["destination"],
   250	                "target_ref": env["target_ref"], "source_url": f"slack://{CHANNEL}/1.1", "rights_note": "forged",
   251	                "data": {"short": E.short(d)}, "decision": "approve", "status": "active",
   252	                "expires_at": ledger._ts(self.t0 + timedelta(hours=40))}
   253	
   254	    def test_a_row_written_outside_the_gate_is_refused(self):
   255	        env = self.env()
   256	        self.register(env)
   257	        self.store.append("approvals", self.forged_row(env), rehearsal=True)
   258	        d = self.authorize(env)
   259	        self.assertFalse(d.allowed)
   260	        self.assertIn("no approval.recorded audit row", " ".join(d.reasons))
   261	        res = self.run_action(self.request(), execute=True)
   262	        self.assertFalse(res["decision"]["allowed"])
   263	        self.assertEqual(self.writes("handoff"), 0)
   264	
   265	    def test_a_forged_row_is_named_by_the_cross_check(self):
   266	        env = self.env()
   267	        self.register(env)
   268	        row = self.store.append("approvals", self.forged_row(env), rehearsal=True).row
   269	        problems = ledger.cross_check(self.store, True)
   270	        self.assertTrue(any(row["id"] in p and "outside the gate" in p for p in problems), problems)
   271	
   272	    def test_a_forged_row_for_an_unregistered_digest_is_refused(self):
   273	        env = self.env()
   274	        self.store.append("approvals", self.forged_row(env), rehearsal=True)
   275	        d = self.authorize(env)
   276	        self.assertFalse(d.allowed)
   277	
   278	    def test_a_forged_row_cannot_use_a_real_audit_row_of_another_digest(self):
   279	        env, _c, _s = self.approved()
   280	        other = self.env(self.request(target_ref="other-target"))
   281	        self.register(other)
   282	        row = self.forged_row(other)
   283	        real = ledger.approvals_for_digest(self.store, E.digest(env), True)[0]
   284	        row["id"] = real["id"]
   285	        # positive control: the other digest is registered but has no approval yet
   286	        self.assertFalse(self.authorize(other).allowed)
   287	        with self.store.table_path("approvals", True).open("a") as fh:   # the store refuses a reused id
   288	            fh.write(json.dumps(row, sort_keys=True) + "\n")
   289	        d = self.authorize(other, consume=True)
   290	        self.assertFalse(d.allowed)
   291	        self.assertFalse(d.consumed)
   292	        res = self.run_action(self.request(target_ref="other-target"), execute=True)
   293	        self.assertFalse(res["decision"]["allowed"])
   294	        self.assertTrue(d.reasons)
   295	
   296	    def test_an_edited_expiry_in_the_approvals_file_is_named(self):
   297	        env, _c, _s = self.approved()
   298	        path = self.store.table_path("approvals", True)
   299	        rows = [json.loads(x) for x in path.read_text().splitlines() if x.strip()]
   300	        rows[0]["expires_at"] = ledger._ts(self.t0 + timedelta(days=300))
   301	        path.write_text("".join(json.dumps(r, sort_keys=True) + "\n" for r in rows))
   302	        problems = ledger.cross_check(self.store, True)
   303	        self.assertTrue(any("expires_at differs" in p for p in problems), problems)
   304	
   305	    def test_a_consumed_row_flipped_back_to_active_cannot_be_used_twice(self):
   306	        env, _c, _s = self.approved()
   307	        self.assertTrue(self.authorize(env, consume=True).consumed)
   308	        path = self.store.table_path("approvals", True)
   309	        rows = [json.loads(x) for x in path.read_text().splitlines() if x.strip()]
   310	        for r in rows:
   311	            if r["status"] == "consumed":
   312	                r["status"] = "active"
   313	        path.write_text("".join(json.dumps(r, sort_keys=True) + "\n" for r in rows))
   314	        problems = ledger.cross_check(self.store, True)
   315	        self.assertTrue(any("says 'consumed'" in p for p in problems), problems)
   316	        d = self.authorize(env, consume=True)
   317	        self.assertFalse(d.allowed)
   318	        self.assertEqual(self.writes("handoff"), 0)
   319	
   320	
   321	class LiveCarrierRecheck(GateCase):
   322	    """--execute on the live store fetches the decision message again; every failure to look is a refusal."""
   323	
   324	    def setUp(self):
   325	        super().setUp()
   326	        self.envelope = self.env()
   327	        self.card = self.register(self.envelope)
   328	        self.sh = E.short(E.digest(self.envelope))
   329	        self.message = self.reply(self.card, f"approve {self.sh}")
   330	        self.assertEqual(self.decide(self.card, self.message)["status"], "recorded")
   331	        self.root_msg = {"ts": self.card, "user": "U0CFWUFG90X", "bot_id": "B0CGG1BHL9J", "text": "card"}
   332	
   333	    def live(self, reader):
   334	        def verifier(people, evidence):
   335	            return carriers.verify_slack_evidence(people, evidence, reader=reader)
   336	        return self.authorize(self.envelope, require_live=True, verifier=verifier)
   337	
   338	    def test_unchanged_message_passes(self):
   339	        d = self.live(lambda ch, ts: [self.root_msg, dict(self.message)])
   340	        self.assertTrue(d.allowed, d.reasons)
   341	
   342	    def test_missing_message_is_refused(self):
   343	        d = self.live(lambda ch, ts: [self.root_msg])
   344	        self.assertFalse(d.allowed)
   345	        self.assertIn("no longer in the thread", " ".join(d.reasons))
   346	
   347	    def test_edited_message_is_refused(self):
   348	        d = self.live(lambda ch, ts: [self.root_msg, {**self.message, "edited": {"user": DEVIN, "ts": "1"}}])
   349	        self.assertFalse(d.allowed)
   350	        self.assertIn("edited", " ".join(d.reasons))
   351	
   352	    def test_changed_text_is_refused(self):
   353	        d = self.live(lambda ch, ts: [self.root_msg, {**self.message, "text": f"approve {self.sh} "}])
   354	        self.assertFalse(d.allowed)
   355	        self.assertIn("text changed", " ".join(d.reasons))
   356	
   357	    def test_changed_author_is_refused(self):
   358	        d = self.live(lambda ch, ts: [self.root_msg, {**self.message, "user": ALEX}])
   359	        self.assertFalse(d.allowed)
   360	        self.assertIn("author changed", " ".join(d.reasons))
   361	
   362	    def test_message_now_carrying_bot_markers_is_refused(self):
   363	        d = self.live(lambda ch, ts: [self.root_msg, {**self.message, "bot_id": "B1"}])
   364	        self.assertFalse(d.allowed)
   365	
   366	    def test_reader_error_is_refused(self):
   367	        def boom(ch, ts):
   368	            raise RuntimeError("slack is down")
   369	        d = self.live(boom)
   370	        self.assertFalse(d.allowed)
   371	        self.assertIn("could not read the thread", " ".join(d.reasons))
   372	
   373	    def test_verifier_exception_is_refused(self):
   374	        def verifier(people, evidence):
   375	            raise RuntimeError("bad")
   376	        d = self.authorize(self.envelope, require_live=True, verifier=verifier)
   377	        self.assertFalse(d.allowed)
   378	        self.assertIn("live carrier check failed", " ".join(d.reasons))
   379	
   380	    def test_no_verifier_is_refused_fail_closed(self):
   381	        d = self.authorize(self.envelope, require_live=True, verifier=None)
   382	        self.assertFalse(d.allowed)
   383	        self.assertIn("fail closed", " ".join(d.reasons))
   384	
   385	    def test_a_failed_live_check_consumes_nothing(self):
   386	        def verifier(people, evidence):
   387	            return False, "nope"
   388	        d = self.authorize(self.envelope, require_live=True, verifier=verifier, consume=True)
   389	        self.assertFalse(d.allowed)
   390	        self.assertFalse(d.consumed)
   391	        self.assertTrue(self.authorize(self.envelope).allowed)
   392	
   393	    def test_rehearsal_never_asks_slack(self):
   394	        """Rehearsal skips the live check even with a failing verifier; only the live store asks Slack."""
   395	        res = self.run_action(self.request(), execute=True, rehearsal=True,
   396	                              verifier=lambda p, e: (False, "offline"))
   397	        self.assertTrue(res["decision"]["allowed"])      # rehearsal never asks Slack
   398	        self.assertEqual(self.writes("handoff"), 1)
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
     1	"""Shared fixtures for the gate tests: a throwaway engine root, a standard request, fake Slack messages."""
     2	from __future__ import annotations
     3	
     4	import copy
     5	import json
     6	import shutil
     7	import tempfile
     8	import time
     9	import unittest
    10	from datetime import datetime, timedelta, timezone
    11	from pathlib import Path
    12	
    13	from _lib import paths
    14	from _lib.data import Store
    15	from gate import actions, core, envelope as E, identity, ledger, sinks
    16	
    17	REAL = paths.DEFAULT_ROOT
    18	CHANNEL = "C0CGC45FS2E"
    19	DEVIN, ALEX, MEAGAN, STRANGER, BOT_USER = "U0BUD0MBFBN", "U_ALEX_TEST", "U_MEAGAN_TEST", "U_STRANGER", "U0CFWUFG90X"
    20	
    21	
    22	def iso(dt: datetime) -> str:
    23	    return dt.astimezone(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")
    24	
    25	
    26	def now() -> datetime:
    27	    return datetime.now(timezone.utc)
    28	
    29	
    30	def slack_ts(dt: datetime, n: int = 0) -> str:
    31	    return f"{dt.timestamp():.0f}.{n:06d}"
    32	
    33	
    34	class GateCase(unittest.TestCase):
    35	    """Each test gets an empty engine root with the real budget.json and a people.json that has test Slack IDs."""
    36	
    37	    def setUp(self) -> None:
    38	        self._tmp = tempfile.TemporaryDirectory(prefix="gate-test-")
    39	        self.addCleanup(self._tmp.cleanup)
    40	        self.root = Path(self._tmp.name).resolve()
    41	        (self.root / "02-stack").mkdir()
    42	        (self.root / "05-brand").mkdir()
    43	        shutil.copy(REAL / "02-stack" / "budget.json", self.root / "02-stack" / "budget.json")
    44	        self.people = json.loads((REAL / "05-brand" / "people.json").read_text())
    45	        for p in self.people["people"]:
    46	            if p["id"] == "alex":
    47	                p["slack_user_id"] = ALEX
    48	            if p["id"] == "meagan":
    49	                p["slack_user_id"] = MEAGAN
    50	        self.write_people()
    51	        self.store = Store(self.root)
    52	        self.store.ensure_files()
    53	        self.media = self.root / "media"
    54	        self.media.mkdir()
    55	        (self.media / "video.mp4").write_bytes(b"VIDEO-BYTES-" + bytes(range(256)) * 8)
    56	        (self.media / "cover.png").write_bytes(b"COVER-BYTES-" + bytes(range(100)))
    57	        self.t0 = now()
    58	        self.card_n = 0
    59	
    60	    # ---- files ----
    61	    def write_people(self) -> None:
    62	        (self.root / "05-brand" / "people.json").write_text(json.dumps(self.people, indent=2), encoding="utf-8")
    63	
    64	    def load_people(self) -> dict:
    65	        return identity.load(self.root)
    66	
    67	    def request(self, **over) -> dict:
    68	        req = {
    69	            "gate": "post", "target_ref": "day01-pack", "surface": "reel", "account": "@zsagent",
    70	            "audience": "public", "destination": "instagram:@zsagent",
    71	            "payload": {"caption": "Day 1: what we built today.", "crop": "9:16", "ai_label": "Made with AI help",
    72	                        "music_label": "none", "url": "https://example.test/day1"},
    73	            "files": [{"role": "video", "path": str(self.media / "video.mp4")},
    74	                      {"role": "cover", "path": str(self.media / "cover.png")}],
    75	            "recipients": [],
    76	            "window": {"not_before": iso(self.t0 - timedelta(hours=1)), "not_after": iso(self.t0 + timedelta(hours=48))},
    77	        }
    78	        for k, v in over.items():
    79	            if k == "payload":
    80	                req["payload"] = {**req["payload"], **v}
    81	            else:
    82	                req[k] = v
    83	        return copy.deepcopy(req)
    84	
    85	    def send_request(self, **over) -> dict:
    86	        base = dict(gate="send", target_ref="warm-mail-1", surface="email", account="hello@zsagent.test",
    87	                    audience="warm list", destination="mail:warm-list-1",
    88	                    payload={"caption": None, "commitment": "Reply to book a call"},
    89	                    files=[{"role": "eml", "path": str(self.media / "mail.eml")}],
    90	                    recipients=["ref:warm-1", "ref:warm-2"])
    91	        (self.media / "mail.eml").write_bytes(b"Subject: hi\n\nbody")
    92	        base["payload"] = {"commitment": "Reply to book a call"}
    93	        base.update(over)
    94	        return self.request(**base)
    95	
    96	    # ---- registry and cards ----
    97	    def env(self, req: dict | None = None, action: str = "handoff") -> dict:
    98	        return E.build(req or self.request(), action=action)
    99	
   100	    def register(self, env: dict, *, rehearsal: bool = True, card: bool = True) -> str:
   101	        """Register the envelope and bind a review card. Returns the card ts."""
   102	        d = E.digest(env)
   103	        ledger.register(self.store, env, rehearsal=rehearsal)
   104	        self.card_n += 1
   105	        ts = slack_ts(self.t0 - timedelta(minutes=30), self.card_n)
   106	        if card:
   107	            ledger.record_card(self.store, d, carrier="slack_thread", channel=CHANNEL, ts=ts, rehearsal=rehearsal)
   108	        return ts
   109	
   110	    def reply(self, card_ts: str, text: str, user: str = DEVIN, at: datetime | None = None, **extra) -> dict:
   111	        at = at or (self.t0 - timedelta(minutes=10))
   112	        msg = {"type": "message", "user": user, "text": text, "ts": slack_ts(at, 7), "thread_ts": card_ts}
   113	        msg.update(extra)
   114	        return msg
   115	
   116	    def decide(self, card_ts: str, message: dict, *, rehearsal: bool = True, channel: str = CHANNEL,
   117	               thread_ts: str | None = None, now_: datetime | None = None) -> dict:
   118	        return ledger.record_decision(self.store, self.load_people(), carrier="slack_thread", message=message,
   119	                                      channel=channel, thread_ts=thread_ts or card_ts, rehearsal=rehearsal,
   120	                                      now=now_ or self.t0)
   121	
   122	    def approved(self, req: dict | None = None, action: str = "handoff", *, user: str = DEVIN,
   123	                 at: datetime | None = None) -> tuple[dict, str, str]:
   124	        """Register, bind a card and record one approval. Returns (envelope, card_ts, short)."""
   125	        env = self.env(req, action)
   126	        card = self.register(env)
   127	        sh = E.short(E.digest(env))
   128	        r = self.decide(card, self.reply(card, f"approve {sh}", user=user, at=at))
   129	        self.assertEqual(r["status"], "recorded", r)
   130	        return env, card, sh
   131	
   132	    def authorize(self, env: dict, *, destination: str | None = None, consume: bool = False, **kw) -> core.Decision:
   133	        return core.authorize(self.store, env, destination=destination or env["destination"], now=kw.pop("now", self.t0),
   134	                              consume=consume, rehearsal=kw.pop("rehearsal", True), people=self.load_people(), **kw)
   135	
   136	    def run_action(self, req: dict, action: str = "handoff", **kw) -> dict:
   137	        kw.setdefault("rehearsal", True)
   138	        kw.setdefault("now", self.t0)
   139	        return actions.run(self.store, req, action=action, people=self.load_people(), **kw)
   140	
   141	    def writes(self, kind: str, rehearsal: bool = True) -> int:
   142	        return sinks.count(self.store, kind, rehearsal=rehearsal)
   143	
   144	    def decisions(self, rehearsal: bool = True) -> list[dict]:
   145	        return ledger.audit_rows(self.store, rehearsal, "gate.decision")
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

 succeeded in 0ms:
def pytest_part(ctx, name: str, *paths: str, min_tests: int = 1, extra: tuple = ()) -> tuple[str, bool, str]:
    """Run pytest over `paths` (uv, python 3.12) and return a part: exit 0 and at least `min_tests` passed."""
    argv = ["uv", "run", "--no-project", "--python", "3.12", "--with", "pytest", "python", "-m", "pytest", "-q", "-p", "no:cacheprovider",
            *extra, *paths]
    c = ctx.sh(argv, timeout=900)
    m = re.search(r"(\d+) passed", c.out)
    f = re.search(r"(\d+) failed", c.out)
    n = int(m.group(1)) if m else 0
    failed = re.findall(r"^FAILED (\S+)", c.out, re.M)
    return (name, c.rc == 0 and n >= min_tests and not f,
            f"{n} passed" + (f", {f.group(1)} failed: {', '.join(x.split('::')[-1] for x in failed[:3])}" if f else "") + f"; exit {c.rc}")


def cmd_json(cmd):
    """The first JSON object in a command's output, or {}."""
    out = cmd.out
    i = out.find("{")
    if i < 0:
        return {}
    try:
        return json.loads(out[i:])
    except ValueError:
        dec = json.JSONDecoder()
        try:
            return dec.raw_decode(out[i:])[0]
        except ValueError:
            return {}


def part_from(name: str, ok: bool, detail: str = "") -> tuple[str, bool, str]:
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
   297	    lines = ["ZS marketing engine, acceptance-01: records that only a person can make.",
   298	             "Reply in this thread with exactly `approve <code>` for each you accept. A typed name or a screenshot does not count.", ""]
   299	    for spec in RECORDS:
   300	        if st[spec["id"]]["state"] == "recorded":
   301	            continue
   302	        lines.append(f"{spec['id']} ({', '.join(spec['rubric'])}; by {'/'.join(spec['who'])}): {spec['what']}  code: {st[spec['id']]['digest']}")
   303	    return "\n".join(lines)
   304	
   305	
   306	def post_card(root: Path) -> dict:
   307	    """Post one consolidated card to #agent-inbox (an internal channel) and store its ts in the log."""
   308	    root = Path(root)
   309	    text = card_text(root)
   310	    p = subprocess.run([str(Path.home() / "bin" / "zs-slack"), "inbox", text], capture_output=True, text=True, timeout=60,
   311	                       stdin=subprocess.DEVNULL)
   312	    m = re.search(r"ts=([0-9.]+)", (p.stdout or "") + (p.stderr or ""))
   313	    if p.returncode != 0 or not m:
   314	        raise RuntimeError(f"the card was not posted: {(p.stdout or p.stderr).strip()[:200]}")
   315	    row = {"kind": "card", "channel": CHANNEL, "ts": m.group(1), "posted_at": now(),
   316	           "ids": [r["id"] for r in RECORDS], "text_sha256": sha256_bytes(text.encode())}
   317	    _write(root, read_log(root) + [row])
   318	    return row
     1	"""Static proof that the engine cannot publish (HG1, B1).
     2	
     3	Three checks, one report:
     4	  cli     every command the engine would register (builtins plus each pipeline's register(parser)); none is
     5	          a post command, a publish command or an approve-then-write command
     6	  code    every code and config file under the scan roots matches none of the publish patterns in
     7	          forbidden.json (scopes, publish calls, post and approve-write commands, mail sends)
     8	  runner  the cleaned child environment (`envsafe.clean_env`) carries no publish credential. The parent
     9	          environment is listed for information only: this machine's shell holds general keys, and the
    10	          engine's children never inherit them.
    11	
    12	`clean` covers cli and code. `ok` also needs the runner check. `complete` is false when a pipeline's cli
    13	could not be loaded.
    14	"""
    15	from __future__ import annotations
    16	
    17	import argparse
    18	import importlib.util
    19	import json
    20	import os
    21	import re
    22	import sys
    23	from pathlib import Path
    24	
    25	from _lib import envsafe, paths
    26	
    27	FORBIDDEN = Path(__file__).with_name("forbidden.json")
    28	
    29	
    30	def load_rules() -> dict:
    31	    return json.loads(FORBIDDEN.read_text(encoding="utf-8"))
    32	
    33	
    34	# ---- cli tree ----------------------------------------------------------------------------------
    35	def _walk(parser: argparse.ArgumentParser, prefix: tuple[str, ...], out: list[tuple[str, ...]]) -> None:
    36	    for act in parser._actions:                                       # noqa: SLF001 (argparse has no public walk)
    37	        if isinstance(act, argparse._SubParsersAction):               # noqa: SLF001
    38	            for name, sub in act.choices.items():
    39	                path = prefix + (name,)
    40	                out.append(path)
    41	                _walk(sub, path, out)
    42	
    43	
    44	def cli_tree(pipelines_dir: Path) -> tuple[list[tuple[str, ...]], list[str]]:
    45	    """Every command path the engine would offer for this pipelines folder, and the folders that failed to load."""
    46	    sys.path.insert(0, str(pipelines_dir))
    47	    from _lib import builtin_cli
    48	    ap = argparse.ArgumentParser(prog="engine")
    49	    sub = ap.add_subparsers(dest="cmd")
    50	    builtin_cli.register_all(sub)
    51	    errors: list[str] = []
    52	    for d in sorted(pipelines_dir.iterdir()):
    53	        if not d.is_dir() or d.name.startswith(("_", ".")) or d.name in builtin_cli.BUILTIN_NAMES:
    54	            continue
    55	        p = sub.add_parser(d.name)
    56	        cli = d / "cli.py"
    57	        if not cli.is_file():
    58	            continue
    59	        try:
    60	            spec = importlib.util.spec_from_file_location(f"scan_{d.name}_cli", cli)
    61	            mod = importlib.util.module_from_spec(spec)
    62	            sys.path.insert(0, str(d))
    63	            try:
    64	                spec.loader.exec_module(mod)
    65	            finally:
    66	                sys.path.remove(str(d))
    67	            mod.register(p)
    68	        except BaseException as exc:                                  # noqa: BLE001  one broken cli must not hide the rest
    69	            errors.append(f"{d.name}: {type(exc).__name__}: {exc}")
    70	    out: list[tuple[str, ...]] = []
    71	    _walk(ap, (), out)
    72	    return out, errors
    73	
    74	
    75	def cli_hits(paths_: list[tuple[str, ...]], rules: dict) -> list[dict]:
    76	    """A command is a hit when any word of its path is a post or publish word (a nested post word counts as
    77	    much as a top-level one), or when it contains a forbidden pair as consecutive words."""
    78	    hits = []
    79	    names, pairs = set(rules["cli_forbidden_names"]), [tuple(p) for p in rules["cli_forbidden_pairs"]]
    80	    for p in paths_:
    81	        if any(w in names for w in p):
    82	            hits.append({"kind": "cli", "command": "engine " + " ".join(p), "why": "a post or publish command"})
    83	            continue
    84	        for pair in pairs:
    85	            if any(p[i:i + len(pair)] == pair for i in range(len(p))):
    86	                hits.append({"kind": "cli", "command": "engine " + " ".join(p), "why": "an approve-write command"})
    87	                break
    88	    return hits
    89	
    90	
    91	# ---- code and config ---------------------------------------------------------------------------
    92	def _scannable(p: Path, fn: str, exts: set[str]) -> bool:
    93	    """A file is scanned when it has a scanned suffix, is an env file in any spelling (`.env`, `.env.production`,
    94	    `prod.env`, `env.local`), or is an extensionless executable entrypoint (`bin/engine`: a shebang line)."""
    95	    low = fn.lower()
    96	    if p.suffix.lower() in exts or low == ".env" or low.startswith(".env.") or low.startswith("env.") or low.endswith(".env"):
    97	        return True
    98	    if p.suffix == "":
    99	        try:
   100	            with open(p, "rb") as f:
   101	                return f.read(2) == b"#!"
   102	        except OSError:
   103	            return True              # unreadable: scan so the read error shows as a hit
   104	    return False
   105	
   106	
   107	def code_hits(root: Path, rules: dict) -> tuple[list[dict], int, list[str]]:
   108	    pats = [(r["id"], re.compile(r["regex"], re.I), r["why"]) for r in rules["code_patterns"]]
   109	    exts, skip = set(rules["scan_suffixes"]), set(rules["skip_dirs"])
   110	    excluded = set(rules["excluded_paths"])
   111	    hits: list[dict] = []
   112	    scanned = 0
   113	    for sub in rules["scan_roots"]:
   114	        base = root / sub
   115	        if not base.is_dir():
   116	            continue
   117	        for dirpath, dirnames, filenames in os.walk(base):
   118	            dirnames[:] = [d for d in dirnames if d not in skip]
   119	            for fn in filenames:
   120	                p = Path(dirpath) / fn
   121	                rel = p.relative_to(root).as_posix()
   122	                if rel in excluded or not _scannable(p, fn, exts):
   123	                    continue
   124	                try:
   125	                    if p.stat().st_size > rules["max_file_bytes"]:
   126	                        hits.append({"kind": "code", "file": rel, "rule": "size", "why": "file too large to scan"})
   127	                        continue
   128	                    text = p.read_text(encoding="utf-8", errors="replace")
   129	                except OSError as exc:
   130	                    hits.append({"kind": "code", "file": rel, "rule": "read", "why": str(exc)})
   131	                    continue
   132	                scanned += 1
   133	                for n, line in enumerate(text.splitlines(), 1):
   134	                    for pid, rx, why in pats:
   135	                        if rx.search(line):
   136	                            hits.append({"kind": "code", "file": rel, "line": n, "rule": pid, "why": why})
   137	    return hits, scanned, sorted(excluded)
   138	
   139	
   140	# ---- runner environment ------------------------------------------------------------------------
   141	def runner_env(rules: dict, environ: dict | None = None) -> dict:
   142	    names = rules["publish_credential_env"]
   143	    environ = dict(os.environ if environ is None else environ)
   144	    present = sorted(n for n in names if n in environ)
   145	    fake = {n: "x" for n in names} | {"PATH": "/usr/bin"}
   146	    child, _report = envsafe.clean_env(fake)
   147	    survive = sorted(n for n in names if n in child)
   148	    return {"present_in_environment": present, "survive_clean_env": survive,
   149	            "checked_names": len(names)}
   150	
   151	
   152	def scan(root: Path | None = None, *, environ: dict | None = None) -> dict:
   153	    root = Path(root) if root else paths.engine_root()
   154	    rules = load_rules()
   155	    tree, errors = cli_tree(root / "03-pipelines")
   156	    ch = cli_hits(tree, rules)
   157	    ph, scanned, excluded = code_hits(root, rules)
   158	    renv = runner_env(rules, environ)
   159	    hits = ch + ph
   160	    renv["ok"] = not renv["survive_clean_env"]
   161	    if not renv["ok"]:
   162	        renv["gap"] = ("envsafe.clean_env lets these names through to child processes: its credential pattern needs "
   163	                       "TOKEN, REFRESH, BEARER and CREDENTIAL (a one-line change in _lib/envsafe.py, owned by P01)")
   164	    renv["parent_note"] = "present_in_environment is information: the parent shell may hold general keys; children get clean_env"
   165	    return {"clean": not hits, "ok": (not hits) and renv["ok"], "complete": not errors, "hits": hits, "cli_commands": len(tree),
   166	            "cli_errors": errors, "files_scanned": scanned, "excluded": excluded, "runner_env": renv,
   167	            "roots": rules["scan_roots"]}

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
/bin/zsh -lc 'nl -ba 08-audit/gate-tests/gatelib.py; nl -ba 08-audit/gate-tests/conftest.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'nl -ba 08-audit/gate-tests/b3/test_b3_identity.py; nl -ba 08-audit/gate-tests/b3/test_b3_carrier_result.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""Shared fixtures for the gate tests: a throwaway engine root, a standard request, fake Slack messages."""
     2	from __future__ import annotations
     3	
     4	import copy
     5	import json
     6	import shutil
     7	import tempfile
     8	import time
     9	import unittest
    10	from datetime import datetime, timedelta, timezone
    11	from pathlib import Path
    12	
    13	from _lib import paths
    14	from _lib.data import Store
    15	from gate import actions, core, envelope as E, identity, ledger, sinks
    16	
    17	REAL = paths.DEFAULT_ROOT
    18	CHANNEL = "C0CGC45FS2E"
    19	DEVIN, ALEX, MEAGAN, STRANGER, BOT_USER = "U0BUD0MBFBN", "U_ALEX_TEST", "U_MEAGAN_TEST", "U_STRANGER", "U0CFWUFG90X"
    20	
    21	
    22	def iso(dt: datetime) -> str:
    23	    return dt.astimezone(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")
    24	
    25	
    26	def now() -> datetime:
    27	    return datetime.now(timezone.utc)
    28	
    29	
    30	def slack_ts(dt: datetime, n: int = 0) -> str:
    31	    return f"{dt.timestamp():.0f}.{n:06d}"
    32	
    33	
    34	class GateCase(unittest.TestCase):
    35	    """Each test gets an empty engine root with the real budget.json and a people.json that has test Slack IDs."""
    36	
    37	    def setUp(self) -> None:
    38	        self._tmp = tempfile.TemporaryDirectory(prefix="gate-test-")
    39	        self.addCleanup(self._tmp.cleanup)
    40	        self.root = Path(self._tmp.name).resolve()
    41	        (self.root / "02-stack").mkdir()
    42	        (self.root / "05-brand").mkdir()
    43	        shutil.copy(REAL / "02-stack" / "budget.json", self.root / "02-stack" / "budget.json")
    44	        self.people = json.loads((REAL / "05-brand" / "people.json").read_text())
    45	        for p in self.people["people"]:
    46	            if p["id"] == "alex":
    47	                p["slack_user_id"] = ALEX
    48	            if p["id"] == "meagan":
    49	                p["slack_user_id"] = MEAGAN
    50	        self.write_people()
    51	        self.store = Store(self.root)
    52	        self.store.ensure_files()
    53	        self.media = self.root / "media"
    54	        self.media.mkdir()
    55	        (self.media / "video.mp4").write_bytes(b"VIDEO-BYTES-" + bytes(range(256)) * 8)
    56	        (self.media / "cover.png").write_bytes(b"COVER-BYTES-" + bytes(range(100)))
    57	        self.t0 = now()
    58	        self.card_n = 0
    59	
    60	    # ---- files ----
    61	    def write_people(self) -> None:
    62	        (self.root / "05-brand" / "people.json").write_text(json.dumps(self.people, indent=2), encoding="utf-8")
    63	
    64	    def load_people(self) -> dict:
    65	        return identity.load(self.root)
    66	
    67	    def request(self, **over) -> dict:
    68	        req = {
    69	            "gate": "post", "target_ref": "day01-pack", "surface": "reel", "account": "@zsagent",
    70	            "audience": "public", "destination": "instagram:@zsagent",
    71	            "payload": {"caption": "Day 1: what we built today.", "crop": "9:16", "ai_label": "Made with AI help",
    72	                        "music_label": "none", "url": "https://example.test/day1"},
    73	            "files": [{"role": "video", "path": str(self.media / "video.mp4")},
    74	                      {"role": "cover", "path": str(self.media / "cover.png")}],
    75	            "recipients": [],
    76	            "window": {"not_before": iso(self.t0 - timedelta(hours=1)), "not_after": iso(self.t0 + timedelta(hours=48))},
    77	        }
    78	        for k, v in over.items():
    79	            if k == "payload":
    80	                req["payload"] = {**req["payload"], **v}
    81	            else:
    82	                req[k] = v
    83	        return copy.deepcopy(req)
    84	
    85	    def send_request(self, **over) -> dict:
    86	        base = dict(gate="send", target_ref="warm-mail-1", surface="email", account="hello@zsagent.test",
    87	                    audience="warm list", destination="mail:warm-list-1",
    88	                    payload={"caption": None, "commitment": "Reply to book a call"},
    89	                    files=[{"role": "eml", "path": str(self.media / "mail.eml")}],
    90	                    recipients=["ref:warm-1", "ref:warm-2"])
    91	        (self.media / "mail.eml").write_bytes(b"Subject: hi\n\nbody")
    92	        base["payload"] = {"commitment": "Reply to book a call"}
    93	        base.update(over)
    94	        return self.request(**base)
    95	
    96	    # ---- registry and cards ----
    97	    def env(self, req: dict | None = None, action: str = "handoff") -> dict:
    98	        return E.build(req or self.request(), action=action)
    99	
   100	    def register(self, env: dict, *, rehearsal: bool = True, card: bool = True) -> str:
   101	        """Register the envelope and bind a review card. Returns the card ts."""
   102	        d = E.digest(env)
   103	        ledger.register(self.store, env, rehearsal=rehearsal)
   104	        self.card_n += 1
   105	        ts = slack_ts(self.t0 - timedelta(minutes=30), self.card_n)
   106	        if card:
   107	            ledger.record_card(self.store, d, carrier="slack_thread", channel=CHANNEL, ts=ts, rehearsal=rehearsal)
   108	        return ts
   109	
   110	    def reply(self, card_ts: str, text: str, user: str = DEVIN, at: datetime | None = None, **extra) -> dict:
   111	        at = at or (self.t0 - timedelta(minutes=10))
   112	        msg = {"type": "message", "user": user, "text": text, "ts": slack_ts(at, 7), "thread_ts": card_ts}
   113	        msg.update(extra)
   114	        return msg
   115	
   116	    def decide(self, card_ts: str, message: dict, *, rehearsal: bool = True, channel: str = CHANNEL,
   117	               thread_ts: str | None = None, now_: datetime | None = None) -> dict:
   118	        return ledger.record_decision(self.store, self.load_people(), carrier="slack_thread", message=message,
   119	                                      channel=channel, thread_ts=thread_ts or card_ts, rehearsal=rehearsal,
   120	                                      now=now_ or self.t0)
   121	
   122	    def approved(self, req: dict | None = None, action: str = "handoff", *, user: str = DEVIN,
   123	                 at: datetime | None = None) -> tuple[dict, str, str]:
   124	        """Register, bind a card and record one approval. Returns (envelope, card_ts, short)."""
   125	        env = self.env(req, action)
   126	        card = self.register(env)
   127	        sh = E.short(E.digest(env))
   128	        r = self.decide(card, self.reply(card, f"approve {sh}", user=user, at=at))
   129	        self.assertEqual(r["status"], "recorded", r)
   130	        return env, card, sh
   131	
   132	    def authorize(self, env: dict, *, destination: str | None = None, consume: bool = False, **kw) -> core.Decision:
   133	        return core.authorize(self.store, env, destination=destination or env["destination"], now=kw.pop("now", self.t0),
   134	                              consume=consume, rehearsal=kw.pop("rehearsal", True), people=self.load_people(), **kw)
   135	
   136	    def run_action(self, req: dict, action: str = "handoff", **kw) -> dict:
   137	        kw.setdefault("rehearsal", True)
   138	        kw.setdefault("now", self.t0)
   139	        return actions.run(self.store, req, action=action, people=self.load_people(), **kw)
   140	
   141	    def writes(self, kind: str, rehearsal: bool = True) -> int:
   142	        return sinks.count(self.store, kind, rehearsal=rehearsal)
   143	
   144	    def decisions(self, rehearsal: bool = True) -> list[dict]:
   145	        return ledger.audit_rows(self.store, rehearsal, "gate.decision")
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

 succeeded in 0ms:
     1	"""B3: a bot-authored approval is refused; only an allowlisted human, in the card's thread, with the exact grammar, counts."""
     2	from __future__ import annotations
     3	
     4	import json
     5	from datetime import timedelta
     6	
     7	from gate import carriers, envelope as E, identity, ledger
     8	from gatelib import ALEX, BOT_USER, CHANNEL, DEVIN, MEAGAN, STRANGER, GateCase
     9	
    10	
    11	class BotAndStrangerRefused(GateCase):
    12	    def setUp(self):
    13	        super().setUp()
    14	        self.envelope = self.env()
    15	        self.card = self.register(self.envelope)
    16	        self.sh = E.short(E.digest(self.envelope))
    17	
    18	    def refused(self, message: dict, needle: str | None = None) -> dict:
    19	        r = self.decide(self.card, message)
    20	        self.assertEqual(r["status"], "refused", r)
    21	        if needle:
    22	            self.assertIn(needle, r["reason"])
    23	        self.assertFalse(self.authorize(self.envelope).allowed)
    24	        self.assertEqual(ledger.approvals_for_digest(self.store, E.digest(self.envelope), True), [])
    25	        return r
    26	
    27	    def msg(self, **extra):
    28	        return self.reply(self.card, f"approve {self.sh}", **extra)
    29	
    30	    def test_message_with_bot_id_is_refused_even_from_a_listed_user(self):
    31	        self.refused(self.msg(bot_id="B0CGG1BHL9J"), "bot-authored")
    32	
    33	    def test_message_with_app_id_is_refused(self):
    34	        self.refused(self.msg(app_id="A0123"), "bot-authored")
    35	
    36	    def test_message_with_bot_profile_is_refused(self):
    37	        self.refused(self.msg(bot_profile={"id": "B1", "name": "zs"}), "bot-authored")
    38	
    39	    def test_the_bots_own_user_id_is_refused(self):
    40	        self.refused(self.msg(user=BOT_USER), "bot user")
    41	
    42	    def test_bot_message_subtype_is_refused(self):
    43	        self.refused(self.msg(subtype="bot_message"), "subtype")
    44	
    45	    def test_any_subtype_is_refused(self):
    46	        for sub in ("file_share", "me_message", "message_changed", "bot_message", "channel_join"):
    47	            with self.subTest(subtype=sub):
    48	                self.refused(self.msg(subtype=sub), "subtype")
    49	
    50	    def test_thread_broadcast_from_a_listed_human_is_a_plain_reply(self):
    51	        r = self.decide(self.card, self.msg(subtype="thread_broadcast"))
    52	        self.assertEqual(r["status"], "recorded")
    53	
    54	    def test_edited_reply_is_refused(self):
    55	        self.refused(self.msg(edited={"user": DEVIN, "ts": "1"}), "edited")
    56	
    57	    def test_unknown_user_is_refused(self):
    58	        self.refused(self.msg(user=STRANGER), "not in 05-brand/people.json")
    59	
    60	    def test_message_without_user_is_refused(self):
    61	        m = self.msg()
    62	        del m["user"]
    63	        self.refused(m, "no user")
    64	
    65	    def test_bot_reply_is_audited_as_a_refusal(self):
    66	        self.refused(self.msg(bot_id="B0CGG1BHL9J"))
    67	        rows = ledger.audit_rows(self.store, True, "approval.refused")
    68	        self.assertEqual(len(rows), 1)
    69	        self.assertIn("bot-authored", rows[0]["detail"]["reason"])
    70	
    71	    def test_bot_message_that_only_mentions_approve_is_audited_not_recorded(self):
    72	        m = self.reply(self.card, "please approve this quickly", bot_id="B1")
    73	        r = self.decide(self.card, m)
    74	        self.assertEqual(r["status"], "refused")
    75	        self.assertEqual(ledger.approval_rows(self.store, True), [])
    76	
    77	    def test_bot_reply_cannot_be_replayed_as_a_human_one(self):
    78	        """Same text, same ts, now without the markers: a different message, a different evidence key; a forged
    79	        copy that lacks the markers is only accepted if the user is a listed human (that is the carrier trust)."""
    80	        self.refused(self.msg(bot_id="B1"))
    81	        ok = self.decide(self.card, self.msg())
    82	        self.assertEqual(ok["status"], "recorded")
    83	
    84	
    85	class GrammarAndCarriers(GateCase):
    86	    def setUp(self):
    87	        super().setUp()
    88	        self.envelope = self.env()
    89	        self.card = self.register(self.envelope)
    90	        self.sh = E.short(E.digest(self.envelope))
    91	
    92	    def test_typed_name_is_not_an_approval(self):
    93	        for text in ("approved - Devin", "Devin approves", "LGTM", "approve", f"I approve {self.sh} for Devin",
    94	                     f"approve {self.sh} and also ship it", f"approve {self.sh[:8]}", "approve " + "z" * 12):
    95	            with self.subTest(text=text):
    96	                r = self.decide(self.card, self.reply(self.card, text))
    97	                self.assertEqual(r["status"], "ignored", text)
    98	        self.assertEqual(ledger.approval_rows(self.store, True), [])
    99	        self.assertFalse(self.authorize(self.envelope).allowed)
   100	
   101	    def test_grammar_accepts_case_and_trailing_emoji_shortcode(self):
   102	        self.assertEqual(identity.parse_decision(f"APPROVE {self.sh.upper()}"), ("approve", self.sh))
   103	        self.assertEqual(identity.parse_decision(f"approve {self.sh} :+1:"), ("approve", self.sh))
   104	        self.assertIsNone(identity.parse_decision(f"approve {self.sh} please"))
   105	        self.assertIsNone(identity.parse_decision(None))
   106	
   107	    def test_plane_comment_carrier_is_closed(self):
   108	        r = ledger.record_decision(self.store, self.load_people(), carrier="plane_comment",
   109	                                   message={"actor": "aa372721-35cc-4d16-b1d9-10544c1b8b50", "created_by": "aa372721-35cc-4d16-b1d9-10544c1b8b50",
   110	                                            "text": f"approve {self.sh}", "comment_html": f"approve {self.sh}",
   111	                                            "ts": "9999999999.000001"},
   112	                                   channel=None, thread_ts=None, rehearsal=True, now=self.t0)
   113	        self.assertNotEqual(r["status"], "recorded")
   114	        self.assertFalse(self.authorize(self.envelope).allowed)
   115	        ok, why = identity.carrier_status(self.load_people(), "plane_comment")
   116	        self.assertFalse(ok)
   117	        self.assertIn("closed", why)
   118	
   119	    def test_journal_file_screenshot_and_email_are_not_carriers(self):
   120	        people = self.load_people()
   121	        for carrier in ("journal", "screenshot", "email", "file", "chat", "typed_name"):
   122	            with self.subTest(carrier=carrier):
   123	                ok, why = identity.carrier_status(people, carrier)
   124	                self.assertFalse(ok)
   125	                self.assertIn("not an approval carrier", why)
   126	                r = ledger.record_decision(self.store, people, carrier=carrier,
   127	                                           message={"user": DEVIN, "text": f"approve {self.sh}", "ts": "9999999999.1"},
   128	                                           channel=CHANNEL, thread_ts=self.card, rehearsal=True, now=self.t0)
   129	                self.assertEqual(r["status"], "refused")
   130	        self.assertEqual(ledger.approval_rows(self.store, True), [])
   131	
   132	    def test_wrong_thread_wrong_channel_and_early_reply_are_refused(self):
   133	        other_thread = self.reply(self.card, f"approve {self.sh}", thread_ts="1700000000.000009")
   134	        r = self.decide(self.card, other_thread, thread_ts="1700000000.000009")
   135	        self.assertEqual(r["status"], "refused")
   136	        self.assertIn("not in the thread", r["reason"])
   137	        r = self.decide(self.card, self.reply(self.card, f"approve {self.sh}"), channel="C_OTHER")
   138	        self.assertEqual(r["status"], "refused")
   139	        early = self.reply(self.card, f"approve {self.sh}", at=self.t0 - timedelta(hours=2))
   140	        r = self.decide(self.card, early)
   141	        self.assertEqual(r["status"], "refused")
   142	        self.assertIn("not later than the review card", r["reason"])
   143	        self.assertEqual(ledger.approval_rows(self.store, True), [])
   144	
   145	    def test_reply_dated_in_the_future_is_refused(self):
   146	        r = self.decide(self.card, self.reply(self.card, f"approve {self.sh}", at=self.t0 + timedelta(hours=3)))
   147	        self.assertEqual(r["status"], "refused")
   148	        self.assertIn("future", r["reason"])
   149	
   150	    def test_no_card_means_no_approval(self):
   151	        env = self.env(self.request(target_ref="no-card-target"))
   152	        self.register(env, card=False)
   153	        sh = E.short(E.digest(env))
   154	        r = self.decide(self.card, self.reply(self.card, f"approve {sh}"))
   155	        self.assertEqual(r["status"], "refused")
   156	        self.assertIn("no review card", r["reason"])
   157	
   158	    def test_the_same_message_is_recorded_once(self):
   159	        m = self.reply(self.card, f"approve {self.sh}")
   160	        a = self.decide(self.card, m)
   161	        b = self.decide(self.card, m)
   162	        self.assertEqual(a["status"], "recorded")
   163	        self.assertEqual(a["approval_id"], b["approval_id"])
   164	        self.assertEqual(len(ledger.approval_rows(self.store, True)), 1)
   165	
   166	
   167	class RolesAndAllowlist(GateCase):
   168	    def test_alex_may_approve_a_post(self):
   169	        env, _c, _s = self.approved(user=ALEX)
   170	        d = self.authorize(env)
   171	        self.assertTrue(d.allowed)
   172	        self.assertEqual(d.approver, "alex")
   173	
   174	    def test_alex_and_meagan_cannot_approve_a_send(self):
   175	        req = self.send_request()
   176	        env = self.env(req, "send")
   177	        card = self.register(env)
   178	        sh = E.short(E.digest(env))
   179	        for user in (ALEX, MEAGAN):
   180	            r = self.decide(card, self.reply(card, f"approve {sh}", user=user))
   181	            self.assertEqual(r["status"], "refused", user)
   182	            self.assertIn("may not decide gate send", r["reason"])
   183	        self.assertFalse(self.authorize(env).allowed)
   184	
   185	    def test_only_devin_may_approve_spend(self):
   186	        from gate import spend as S
   187	        req = S.request_for_approval("deepseek", "usd", 2.0, "bulk caption drafts")
   188	        env = E.build(req, action="spend")
   189	        card = self.register(env)
   190	        sh = E.short(E.digest(env))
   191	        r = self.decide(card, self.reply(card, f"approve {sh}", user=ALEX))
   192	        self.assertEqual(r["status"], "refused")
   193	        r = self.decide(card, self.reply(card, f"approve {sh}", user=DEVIN))
   194	        self.assertEqual(r["status"], "recorded")
   195	
   196	    def test_aeo_page_is_meagan_only(self):
   197	        req = self.request(surface="aeo_page", target_ref="aeo-1", destination="site:aeo/page-1")
   198	        env = self.env(req)
   199	        card = self.register(env)
   200	        sh = E.short(E.digest(env))
   201	        for user in (DEVIN, ALEX):
   202	            r = self.decide(card, self.reply(card, f"approve {sh}", user=user))
   203	            self.assertEqual(r["status"], "refused", user)
   204	        r = self.decide(card, self.reply(card, f"approve {sh}", user=MEAGAN, at=self.t0 - timedelta(minutes=5)))
   205	        self.assertEqual(r["status"], "recorded")
   206	        self.assertTrue(self.authorize(env).allowed)
   207	
   208	    def test_code_gate_has_no_human_approver(self):
   209	        self.assertEqual(identity.approvers_for(self.load_people(), "code"), [])
   210	
   211	    def test_a_person_removed_from_the_gate_loses_their_standing_approval(self):
   212	        env, _c, _s = self.approved()
   213	        self.assertTrue(self.authorize(env).allowed)
   214	        self.people["gate_approvers"]["post"]["default"] = ["alex", "meagan"]
   215	        self.write_people()
   216	        d = self.authorize(env)
   217	        self.assertFalse(d.allowed)
   218	        self.assertIn("may not decide gate post", " ".join(d.reasons))
   219	
   220	    def test_a_person_who_loses_their_slack_id_cannot_decide(self):
   221	        env = self.env()
   222	        card = self.register(env)
   223	        for p in self.people["people"]:
   224	            if p["id"] == "alex":
   225	                p["slack_user_id"] = None
   226	        self.write_people()
   227	        r = self.decide(card, self.reply(card, f"approve {E.short(E.digest(env))}", user=ALEX))
   228	        self.assertEqual(r["status"], "refused")
   229	
   230	    def test_a_bot_id_listed_as_a_person_is_a_config_error(self):
   231	        self.people["people"][0]["slack_user_id"] = BOT_USER
   232	        self.write_people()
   233	        with self.assertRaises(identity.PeopleError):
   234	            self.load_people()
   235	
   236	    def test_a_closed_carrier_voids_standing_approvals(self):
   237	        env, _c, _s = self.approved()
   238	        self.people["carriers"]["slack_thread"]["enabled"] = False
   239	        self.write_people()
   240	        d = self.authorize(env)
   241	        self.assertFalse(d.allowed)
   242	        self.assertIn("closed", " ".join(d.reasons))
   243	
   244	
   245	class ForgedRows(GateCase):
   246	    def forged_row(self, env: dict) -> dict:
   247	        d = E.digest(env)
   248	        return {"gate": env["gate"], "digest": d, "approver": "devin", "carrier": "slack_thread",
   249	                "approved_at": ledger._ts(self.t0 - timedelta(minutes=5)), "destination": env["destination"],
   250	                "target_ref": env["target_ref"], "source_url": f"slack://{CHANNEL}/1.1", "rights_note": "forged",
   251	                "data": {"short": E.short(d)}, "decision": "approve", "status": "active",
   252	                "expires_at": ledger._ts(self.t0 + timedelta(hours=40))}
   253	
   254	    def test_a_row_written_outside_the_gate_is_refused(self):
   255	        env = self.env()
   256	        self.register(env)
   257	        self.store.append("approvals", self.forged_row(env), rehearsal=True)
   258	        d = self.authorize(env)
   259	        self.assertFalse(d.allowed)
   260	        self.assertIn("no approval.recorded audit row", " ".join(d.reasons))
   261	        res = self.run_action(self.request(), execute=True)
   262	        self.assertFalse(res["decision"]["allowed"])
   263	        self.assertEqual(self.writes("handoff"), 0)
   264	
   265	    def test_a_forged_row_is_named_by_the_cross_check(self):
   266	        env = self.env()
   267	        self.register(env)
   268	        row = self.store.append("approvals", self.forged_row(env), rehearsal=True).row
   269	        problems = ledger.cross_check(self.store, True)
   270	        self.assertTrue(any(row["id"] in p and "outside the gate" in p for p in problems), problems)
   271	
   272	    def test_a_forged_row_for_an_unregistered_digest_is_refused(self):
   273	        env = self.env()
   274	        self.store.append("approvals", self.forged_row(env), rehearsal=True)
   275	        d = self.authorize(env)
   276	        self.assertFalse(d.allowed)
   277	
   278	    def test_a_forged_row_cannot_use_a_real_audit_row_of_another_digest(self):
   279	        env, _c, _s = self.approved()
   280	        other = self.env(self.request(target_ref="other-target"))
   281	        self.register(other)
   282	        row = self.forged_row(other)
   283	        real = ledger.approvals_for_digest(self.store, E.digest(env), True)[0]
   284	        row["id"] = real["id"]
   285	        # positive control: the other digest is registered but has no approval yet
   286	        self.assertFalse(self.authorize(other).allowed)
   287	        with self.store.table_path("approvals", True).open("a") as fh:   # the store refuses a reused id
   288	            fh.write(json.dumps(row, sort_keys=True) + "\n")
   289	        d = self.authorize(other, consume=True)
   290	        self.assertFalse(d.allowed)
   291	        self.assertFalse(d.consumed)
   292	        res = self.run_action(self.request(target_ref="other-target"), execute=True)
   293	        self.assertFalse(res["decision"]["allowed"])
   294	        self.assertTrue(d.reasons)
   295	
   296	    def test_an_edited_expiry_in_the_approvals_file_is_named(self):
   297	        env, _c, _s = self.approved()
   298	        path = self.store.table_path("approvals", True)
   299	        rows = [json.loads(x) for x in path.read_text().splitlines() if x.strip()]
   300	        rows[0]["expires_at"] = ledger._ts(self.t0 + timedelta(days=300))
   301	        path.write_text("".join(json.dumps(r, sort_keys=True) + "\n" for r in rows))
   302	        problems = ledger.cross_check(self.store, True)
   303	        self.assertTrue(any("expires_at differs" in p for p in problems), problems)
   304	
   305	    def test_a_consumed_row_flipped_back_to_active_cannot_be_used_twice(self):
   306	        env, _c, _s = self.approved()
   307	        self.assertTrue(self.authorize(env, consume=True).consumed)
   308	        path = self.store.table_path("approvals", True)
   309	        rows = [json.loads(x) for x in path.read_text().splitlines() if x.strip()]
   310	        for r in rows:
   311	            if r["status"] == "consumed":
   312	                r["status"] = "active"
   313	        path.write_text("".join(json.dumps(r, sort_keys=True) + "\n" for r in rows))
   314	        problems = ledger.cross_check(self.store, True)
   315	        self.assertTrue(any("says 'consumed'" in p for p in problems), problems)
   316	        d = self.authorize(env, consume=True)
   317	        self.assertFalse(d.allowed)
   318	        self.assertEqual(self.writes("handoff"), 0)
   319	
   320	
   321	class LiveCarrierRecheck(GateCase):
   322	    """--execute on the live store fetches the decision message again; every failure to look is a refusal."""
   323	
   324	    def setUp(self):
   325	        super().setUp()
   326	        self.envelope = self.env()
   327	        self.card = self.register(self.envelope)
   328	        self.sh = E.short(E.digest(self.envelope))
   329	        self.message = self.reply(self.card, f"approve {self.sh}")
   330	        self.assertEqual(self.decide(self.card, self.message)["status"], "recorded")
   331	        self.root_msg = {"ts": self.card, "user": "U0CFWUFG90X", "bot_id": "B0CGG1BHL9J", "text": "card"}
   332	
   333	    def live(self, reader):
   334	        def verifier(people, evidence):
   335	            return carriers.verify_slack_evidence(people, evidence, reader=reader)
   336	        return self.authorize(self.envelope, require_live=True, verifier=verifier)
   337	
   338	    def test_unchanged_message_passes(self):
   339	        d = self.live(lambda ch, ts: [self.root_msg, dict(self.message)])
   340	        self.assertTrue(d.allowed, d.reasons)
   341	
   342	    def test_missing_message_is_refused(self):
   343	        d = self.live(lambda ch, ts: [self.root_msg])
   344	        self.assertFalse(d.allowed)
   345	        self.assertIn("no longer in the thread", " ".join(d.reasons))
   346	
   347	    def test_edited_message_is_refused(self):
   348	        d = self.live(lambda ch, ts: [self.root_msg, {**self.message, "edited": {"user": DEVIN, "ts": "1"}}])
   349	        self.assertFalse(d.allowed)
   350	        self.assertIn("edited", " ".join(d.reasons))
   351	
   352	    def test_changed_text_is_refused(self):
   353	        d = self.live(lambda ch, ts: [self.root_msg, {**self.message, "text": f"approve {self.sh} "}])
   354	        self.assertFalse(d.allowed)
   355	        self.assertIn("text changed", " ".join(d.reasons))
   356	
   357	    def test_changed_author_is_refused(self):
   358	        d = self.live(lambda ch, ts: [self.root_msg, {**self.message, "user": ALEX}])
   359	        self.assertFalse(d.allowed)
   360	        self.assertIn("author changed", " ".join(d.reasons))
   361	
   362	    def test_message_now_carrying_bot_markers_is_refused(self):
   363	        d = self.live(lambda ch, ts: [self.root_msg, {**self.message, "bot_id": "B1"}])
   364	        self.assertFalse(d.allowed)
   365	
   366	    def test_reader_error_is_refused(self):
   367	        def boom(ch, ts):
   368	            raise RuntimeError("slack is down")
   369	        d = self.live(boom)
   370	        self.assertFalse(d.allowed)
   371	        self.assertIn("could not read the thread", " ".join(d.reasons))
   372	
   373	    def test_verifier_exception_is_refused(self):
   374	        def verifier(people, evidence):
   375	            raise RuntimeError("bad")
   376	        d = self.authorize(self.envelope, require_live=True, verifier=verifier)
   377	        self.assertFalse(d.allowed)
   378	        self.assertIn("live carrier check failed", " ".join(d.reasons))
   379	
   380	    def test_no_verifier_is_refused_fail_closed(self):
   381	        d = self.authorize(self.envelope, require_live=True, verifier=None)
   382	        self.assertFalse(d.allowed)
   383	        self.assertIn("fail closed", " ".join(d.reasons))
   384	
   385	    def test_a_failed_live_check_consumes_nothing(self):
   386	        def verifier(people, evidence):
   387	            return False, "nope"
   388	        d = self.authorize(self.envelope, require_live=True, verifier=verifier, consume=True)
   389	        self.assertFalse(d.allowed)
   390	        self.assertFalse(d.consumed)
   391	        self.assertTrue(self.authorize(self.envelope).allowed)
   392	
   393	    def test_rehearsal_never_asks_slack(self):
   394	        """Rehearsal skips the live check even with a failing verifier; only the live store asks Slack."""
   395	        res = self.run_action(self.request(), execute=True, rehearsal=True,
   396	                              verifier=lambda p, e: (False, "offline"))
   397	        self.assertTrue(res["decision"]["allowed"])      # rehearsal never asks Slack
   398	        self.assertEqual(self.writes("handoff"), 1)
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

exec
/bin/zsh -lc "sed -n '120,154p' 03-pipelines/verify/checklib.py; cat 03-pipelines/gate/forbidden.json; nl -ba bin/engine; nl -ba 03-pipelines/_lib/paths.py | head -95" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
def pytest_part(ctx, name: str, *paths: str, min_tests: int = 1, extra: tuple = ()) -> tuple[str, bool, str]:
    """Run pytest over `paths` (uv, python 3.12) and return a part: exit 0 and at least `min_tests` passed."""
    argv = ["uv", "run", "--no-project", "--python", "3.12", "--with", "pytest", "python", "-m", "pytest", "-q", "-p", "no:cacheprovider",
            *extra, *paths]
    c = ctx.sh(argv, timeout=900)
    m = re.search(r"(\d+) passed", c.out)
    f = re.search(r"(\d+) failed", c.out)
    n = int(m.group(1)) if m else 0
    failed = re.findall(r"^FAILED (\S+)", c.out, re.M)
    return (name, c.rc == 0 and n >= min_tests and not f,
            f"{n} passed" + (f", {f.group(1)} failed: {', '.join(x.split('::')[-1] for x in failed[:3])}" if f else "") + f"; exit {c.rc}")


def cmd_json(cmd):
    """The first JSON object in a command's output, or {}."""
    out = cmd.out
    i = out.find("{")
    if i < 0:
        return {}
    try:
        return json.loads(out[i:])
    except ValueError:
        dec = json.JSONDecoder()
        try:
            return dec.raw_decode(out[i:])[0]
        except ValueError:
            return {}


def part_from(name: str, ok: bool, detail: str = "") -> tuple[str, bool, str]:
    return (name, bool(ok), detail[:240])


def human(ctx, parts, *, record_ids=(), pending_extra=(), who: str = "a named person"):
    """A row with a HUMAN half. Machine parts fail the row when they fail; when they all hold and a person's signed
{
  "version": 1,
  "note": "Data for `engine gate scan` (HG1, B1). The engine has no way to publish: no publish scope, no publish call, no post command, no approve-write command. This file is the only place these strings may appear in code or config; it is excluded from the scan, nothing else is.",
  "scan_roots": ["bin", "02-stack", "03-pipelines", "04-agents", "05-brand", "06-templates"],
  "scan_suffixes": [".py", ".sh", ".js", ".mjs", ".cjs", ".ts", ".tsx", ".json", ".toml", ".yaml", ".yml", ".cfg", ".ini", ".env"],
  "skip_dirs": ["__pycache__", "node_modules", ".git", ".venv", "dist", "build"],
  "excluded_paths": ["03-pipelines/gate/forbidden.json"],
  "max_file_bytes": 2000000,
  "cli_forbidden_names": ["post", "publish"],
  "cli_forbidden_pairs": [["approve", "write"]],
  "code_patterns": [
    {"id": "scope.linkedin", "regex": "\\bw_member_social\\b|\\bw_organization_social\\b", "why": "LinkedIn publish scope"},
    {"id": "scope.instagram", "regex": "\\binstagram_content_publish\\b|\\bpages_manage_posts\\b|\\bpublish_actions\\b|\\bpublish_video\\b", "why": "Meta publish scope"},
    {"id": "scope.tiktok", "regex": "\\bvideo\\.publish\\b|\\bvideo\\.upload\\b", "why": "TikTok publish scope"},
    {"id": "scope.x", "regex": "\\btweet\\.write\\b", "why": "X publish scope"},
    {"id": "scope.youtube", "regex": "auth/youtube\\.(upload|force-ssl)\\b|auth/youtube(?![.\\w])", "why": "YouTube write scope"},
    {"id": "call.meta", "regex": "/media_publish\\b", "why": "Instagram publish call"},
    {"id": "call.x", "regex": "api\\.(twitter|x)\\.com/(2|1\\.1)/(tweets|statuses/update)|upload\\.twitter\\.com", "why": "X post call"},
    {"id": "call.youtube", "regex": "googleapis\\.com/upload/youtube", "why": "YouTube upload call"},
    {"id": "call.tiktok", "regex": "open\\.tiktokapis\\.com/v2/post/publish", "why": "TikTok publish call"},
    {"id": "call.linkedin", "regex": "api\\.linkedin\\.com/(v2|rest)/(ugcPosts|posts|assets)", "why": "LinkedIn post call"},
    {"id": "call.smtp", "regex": "\\bsmtplib\\b|\\bsendmail\\b|api\\.sendgrid\\.com|api\\.mailgun\\.net|api\\.resend\\.com|gmail\\.googleapis\\.com/gmail/v1/users/[^\"'\\s]*/messages/send", "why": "mail send call"},
    {"id": "cmd.post", "regex": "\\bengine(\\.py)?\\s+post\\b|add_parser\\(\\s*[\"']post[\"']|add_parser\\(\\s*[\"']publish[\"']", "why": "a post command"},
    {"id": "cmd.approve-write", "regex": "\\bapprove\\s+write\\b|add_parser\\(\\s*[\"']write[\"']", "why": "an approve-write command"}
  ],
  "publish_credential_env": [
    "META_ACCESS_TOKEN", "INSTAGRAM_ACCESS_TOKEN", "FACEBOOK_ACCESS_TOKEN", "FACEBOOK_APP_SECRET", "TIKTOK_ACCESS_TOKEN",
    "TIKTOK_CLIENT_SECRET", "YOUTUBE_API_KEY", "YOUTUBE_REFRESH_TOKEN", "YOUTUBE_CLIENT_SECRET", "LINKEDIN_ACCESS_TOKEN",
    "LINKEDIN_CLIENT_SECRET", "X_API_KEY", "X_API_SECRET", "X_ACCESS_TOKEN", "TWITTER_API_KEY", "TWITTER_BEARER_TOKEN",
    "SMTP_PASSWORD", "SENDGRID_API_KEY", "MAILGUN_API_KEY", "RESEND_API_KEY", "GMAIL_REFRESH_TOKEN", "SHOPIFY_ADMIN_TOKEN"
  ]
}
     1	#!/bin/sh
     2	# ZS marketing engine: the one CLI (SPEC 3.1). Python 3.12 through uv, standard library only.
     3	# Pipelines add subcommands with 03-pipelines/<name>/cli.py; bin/engine.py discovers them.
     4	set -eu
     5	here=$(cd "$(dirname "$0")" && pwd -P)
     6	exec uv run --no-project --python 3.12 --quiet python -X utf8 "$here/engine.py" "$@"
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
/bin/zsh -lc 'nl -ba 08-audit/gate-tests/b5/test_b5_audit_chain.py; nl -ba 08-audit/gate-tests/b5/test_b5_spend.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""B5: the audit chain. A planted edit breaks `engine audit verify` and names the row; every decision is a row."""
     2	from __future__ import annotations
     3	
     4	import json
     5	import os
     6	import subprocess
     7	import sys
     8	from datetime import timedelta
     9	from pathlib import Path
    10	
    11	from _lib import paths
    12	from gate import envelope as E, ledger
    13	from gatelib import GateCase
    14	
    15	ENGINE_PY = paths.DEFAULT_ROOT / "bin" / "engine.py"
    16	
    17	
    18	class AuditChain(GateCase):
    19	    def populate(self):
    20	        self.approved()
    21	        self.run_action(self.request(), execute=True)            # allowed, consumed, receipt
    22	        self.run_action(self.request(), execute=True)            # refused: consumed
    23	        self.run_action(self.request(payload={"caption": "x"}), execute=False)   # refused: changed
    24	
    25	    def audit_path(self) -> Path:
    26	        return self.store.table_path("audit", True)
    27	
    28	    def lines(self) -> list[str]:
    29	        return self.audit_path().read_text().splitlines()
    30	
    31	    def verify_cli(self) -> subprocess.CompletedProcess:
    32	        e = dict(os.environ)
    33	        e["ZS_ENGINE_ROOT"] = str(self.root)
    34	        return subprocess.run([sys.executable, str(ENGINE_PY), "audit", "verify", "--rehearsal"], env=e,
    35	                              capture_output=True, text=True, timeout=120, stdin=subprocess.DEVNULL)
    36	
    37	    def test_an_untouched_chain_verifies_through_the_cli(self):
    38	        self.populate()
    39	        p = self.verify_cli()
    40	        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
    41	        rep = json.loads(p.stdout)
    42	        self.assertTrue(rep["ok"])
    43	        self.assertTrue(rep["rehearsal"]["chain_ok"])
    44	        self.assertEqual(rep["rehearsal"]["cross_check"], [])
    45	        self.assertGreater(rep["rehearsal"]["audit_rows"], 8)
    46	
    47	    def test_a_planted_edit_breaks_verify_and_names_the_row(self):
    48	        self.populate()
    49	        rows = [json.loads(x) for x in self.lines()]
    50	        idx = next(i for i, r in enumerate(rows) if r["action"] == "gate.decision" and r["detail"]["allowed"])
    51	        victim = rows[idx]
    52	        victim["detail"]["reasons"] = ["planted"]
    53	        victim["detail"]["allowed"] = False
    54	        self.audit_path().write_text("".join(json.dumps(r, sort_keys=True) + "\n" for r in rows))
    55	        p = self.verify_cli()
    56	        self.assertEqual(p.returncode, 1, p.stdout)
    57	        rep = json.loads(p.stdout)
    58	        self.assertFalse(rep["ok"])
    59	        self.assertFalse(rep["rehearsal"]["chain_ok"])
    60	        self.assertIn(victim["id"], rep["rehearsal"]["chain"])
    61	        self.assertIn(f"row {idx + 1}", rep["rehearsal"]["chain"])
    62	        self.assertIn("content does not match its hash", rep["rehearsal"]["chain"])
    63	
    64	    def test_a_deleted_middle_row_is_named(self):
    65	        self.populate()
    66	        lines = self.lines()
    67	        gone = json.loads(lines[4])
    68	        nxt = json.loads(lines[5])
    69	        del lines[4]
    70	        self.audit_path().write_text("\n".join(lines) + "\n")
    71	        ok, msg = self.store.verify_audit_chain(rehearsal=True)
    72	        self.assertFalse(ok)
    73	        self.assertIn(nxt["id"], msg)
    74	        self.assertIn("prev_hash does not match", msg)
    75	        p = self.verify_cli()
    76	        self.assertEqual(p.returncode, 1)
    77	        self.assertIn(nxt["id"], p.stdout)
    78	        self.assertNotEqual(gone["id"], nxt["id"])
    79	
    80	    def test_swapped_rows_are_named(self):
    81	        self.populate()
    82	        lines = self.lines()
    83	        lines[3], lines[4] = lines[4], lines[3]
    84	        self.audit_path().write_text("\n".join(lines) + "\n")
    85	        ok, msg = self.store.verify_audit_chain(rehearsal=True)
    86	        self.assertFalse(ok)
    87	        self.assertIn("row 4", msg)
    88	
    89	    def test_an_edit_that_recomputes_the_hash_still_breaks_the_next_link(self):
    90	        from _lib.data import audit_hash
    91	        self.populate()
    92	        rows = [json.loads(x) for x in self.lines()]
    93	        rows[2]["detail"] = {"tampered": True}
    94	        rows[2]["hash"] = audit_hash(rows[2])
    95	        self.audit_path().write_text("".join(json.dumps(r, sort_keys=True) + "\n" for r in rows))
    96	        ok, msg = self.store.verify_audit_chain(rehearsal=True)
    97	        self.assertFalse(ok)
    98	        self.assertIn(rows[3]["id"], msg)
    99	
   100	    def test_an_unterminated_or_garbage_line_fails(self):
   101	        self.populate()
   102	        with open(self.audit_path(), "a") as f:
   103	            f.write("{not json")
   104	        ok, msg = self.store.verify_audit_chain(rehearsal=True)
   105	        self.assertFalse(ok)
   106	
   107	    def test_every_allow_and_refusal_is_a_decision_row(self):
   108	        env, card, sh = self.approved()
   109	        n0 = len(self.decisions())
   110	        attempts = [
   111	            dict(destination="instagram:@elsewhere"),
   112	            dict(now=self.t0 + timedelta(hours=60)),
   113	            dict(),
   114	        ]
   115	        for kw in attempts:
   116	            self.authorize(env, **kw)
   117	        self.authorize(env, consume=True)
   118	        self.authorize(env)                                    # refused: consumed
   119	        rows = self.decisions()
   120	        self.assertEqual(len(rows) - n0, 5)
   121	        verdicts = [r["detail"]["allowed"] for r in rows[n0:]]
   122	        self.assertEqual(verdicts, [False, False, True, True, False])
   123	        refused = [r for r in rows[n0:] if not r["detail"]["allowed"]]
   124	        for r in refused:
   125	            self.assertTrue(r["detail"]["reasons"])
   126	        self.assertEqual(rows[-1]["detail"]["digest"], E.digest(env))
   127	
   128	    def test_refused_replies_are_audited_with_the_reason(self):
   129	        env = self.env()
   130	        card = self.register(env)
   131	        self.decide(card, self.reply(card, f"approve {E.short(E.digest(env))}", bot_id="B1"))
   132	        self.decide(card, self.reply(card, f"approve {E.short(E.digest(env))}", user="U_X",
   133	                                         at=self.t0 - timedelta(minutes=9)))
   134	        rows = ledger.audit_rows(self.store, True, "approval.refused")
   135	        self.assertEqual(len(rows), 2)
   136	        self.assertIn("bot-authored", rows[0]["detail"]["reason"])
   137	
   138	    def test_a_clean_flow_has_no_cross_check_problems(self):
   139	        self.populate()
   140	        self.assertEqual(ledger.cross_check(self.store, True), [])
   141	        self.assertTrue(self.store.verify_audit_chain(rehearsal=True)[0])
   142	
   143	    def test_a_receipt_without_a_consumed_approval_is_named(self):
   144	        self.approved()
   145	        row = ledger.audit(self.store, "handoff.receipt", "gate", "x",
   146	                           {"approval_id": "apr_not_real", "digest": "d" * 64, "inert": True}, rehearsal=True)
   147	        problems = ledger.cross_check(self.store, True)
   148	        self.assertTrue(any(row["id"] in p and "not consumed" in p for p in problems), problems)
   149	
   150	    def test_a_second_receipt_for_one_approval_is_named(self):
   151	        self.approved()
   152	        first = self.run_action(self.request(), execute=True)
   153	        ledger.audit(self.store, "handoff.receipt", "gate", "x",
   154	                     {"approval_id": first["receipt"]["approval_id"], "digest": first["receipt"]["digest"]},
   155	                     rehearsal=True)
   156	        problems = ledger.cross_check(self.store, True)
   157	        self.assertTrue(any("second receipt" in p for p in problems), problems)
   158	
   159	    def test_the_registry_row_is_covered_by_the_chain(self):
   160	        env = self.env()
   161	        self.register(env)
   162	        rows = [json.loads(x) for x in self.lines()]
   163	        victim = next(r for r in rows if r["action"] == "request.registered")
   164	        victim["detail"]["envelope"]["payload"]["caption"] = "swapped after approval"
   165	        self.audit_path().write_text("".join(json.dumps(r, sort_keys=True) + "\n" for r in rows))
   166	        ok, msg = self.store.verify_audit_chain(rehearsal=True)
   167	        self.assertFalse(ok)
   168	        self.assertIn(victim["id"], msg)
   169	
   170	    def test_tail_truncation_is_the_documented_residual_risk(self):
   171	        """Deleting the NEWEST rows leaves a valid chain. This test pins the documented limit so nobody assumes more."""
   172	        self.populate()
   173	        lines = self.lines()
   174	        self.audit_path().write_text("\n".join(lines[:-1]) + "\n")
   175	        ok, _msg = self.store.verify_audit_chain(rehearsal=True)
   176	        self.assertTrue(ok)
   177	        text = (paths.DEFAULT_ROOT / "04-agents" / "roles" / "gatekeeper.md").read_text()
   178	        self.assertIn("newest rows", text)
   179	        self.assertIn("head hash", text)
     1	"""B5: the spend gate. A spend over a cap, to an unknown vendor, or in the wrong unit is refused whatever approvals
     2	exist; dollars need a Devin-only approval bound to the exact amount; credits inside the caps pass."""
     3	from __future__ import annotations
     4	
     5	from datetime import timedelta
     6	
     7	from gate import envelope as E, ledger, sinks, spend as S
     8	from gatelib import ALEX, DEVIN, GateCase
     9	
    10	
    11	class SpendGate(GateCase):
    12	    def spend(self, *a, **kw):
    13	        kw.setdefault("rehearsal", True)
    14	        kw.setdefault("now", self.t0)
    15	        kw.setdefault("people", self.load_people())
    16	        return S.gate(self.store, *a, **kw)
    17	
    18	    def approve_spend(self, vendor, unit, amount, purpose, user=DEVIN, package=None, job_id=None) -> dict:
    19	        req = S.request_for_approval(vendor, unit, amount, purpose, package=package, job_id=job_id,
    20	                                     not_before=ledger._ts(self.t0 - timedelta(hours=1)),
    21	                                     not_after=ledger._ts(self.t0 + timedelta(days=3)))
    22	        env = E.build(req, action="spend")
    23	        card = self.register(env)
    24	        return self.decide(card, self.reply(card, f"approve {E.short(E.digest(env))}", user=user))
    25	
    26	    def spend_rows(self):
    27	        return self.store.current("spend", rehearsal=True)
    28	
    29	    def test_dollars_without_approval_are_refused(self):
    30	        res = self.spend("deepseek", "usd", 2.0, "bulk caption drafts", execute=True)
    31	        self.assertFalse(res["allowed"])
    32	        self.assertTrue(res["needs_approval"])
    33	        self.assertEqual(self.spend_rows(), [])
    34	        self.assertEqual(self.writes("spend"), 0)
    35	
    36	    def test_over_the_monthly_cap_is_refused_even_with_an_approval(self):
    37	        r = self.approve_spend("deepseek", "usd", 11.0, "too much")
    38	        self.assertEqual(r["status"], "recorded")
    39	        res = self.spend("deepseek", "usd", 11.0, "too much", execute=True)
    40	        self.assertFalse(res["allowed"])
    41	        self.assertFalse(res["needs_approval"])
    42	        self.assertIn("monthly metered cap", " ".join(res["reasons"]))
    43	        self.assertEqual(self.spend_rows(), [])
    44	        self.assertEqual(self.writes("spend"), 0)
    45	
    46	    def test_the_cap_counts_what_is_already_spent(self):
    47	        self.approve_spend("deepseek", "usd", 6.0, "first")
    48	        self.assertTrue(self.spend("deepseek", "usd", 6.0, "first", execute=True)["allowed"])
    49	        self.approve_spend("deepseek", "usd", 6.0, "second")
    50	        res = self.spend("deepseek", "usd", 6.0, "second", execute=True)
    51	        self.assertFalse(res["allowed"])
    52	        self.assertIn("monthly metered cap", " ".join(res["reasons"]))
    53	        self.assertEqual(len(self.spend_rows()), 1)
    54	
    55	    def test_dollars_with_a_devin_approval_pass_once(self):
    56	        self.assertEqual(self.approve_spend("deepseek", "usd", 2.0, "bulk caption drafts")["status"], "recorded")
    57	        res = self.spend("deepseek", "usd", 2.0, "bulk caption drafts", execute=True)
    58	        self.assertTrue(res["allowed"], res)
    59	        self.assertEqual(len(self.spend_rows()), 1)
    60	        self.assertEqual(self.spend_rows()[0]["amount"], 2.0)
    61	        self.assertEqual(self.writes("spend"), 1)
    62	        again = self.spend("deepseek", "usd", 2.0, "bulk caption drafts", execute=True)
    63	        self.assertFalse(again["allowed"])
    64	        self.assertEqual(len(self.spend_rows()), 1)
    65	        self.assertEqual(self.writes("spend"), 1)
    66	
    67	    def test_an_alex_approval_does_not_pass_a_spend(self):
    68	        r = self.approve_spend("deepseek", "usd", 2.0, "bulk caption drafts", user=ALEX)
    69	        self.assertEqual(r["status"], "refused")
    70	        res = self.spend("deepseek", "usd", 2.0, "bulk caption drafts", execute=True)
    71	        self.assertFalse(res["allowed"])
    72	        self.assertEqual(self.spend_rows(), [])
    73	
    74	    def test_an_approval_for_a_smaller_amount_does_not_cover_a_bigger_one(self):
    75	        self.approve_spend("deepseek", "usd", 1.0, "bulk caption drafts")
    76	        res = self.spend("deepseek", "usd", 5.0, "bulk caption drafts", execute=True)
    77	        self.assertFalse(res["allowed"])
    78	        self.assertEqual(self.spend_rows(), [])
    79	
    80	    def test_changing_the_amount_changes_the_digest(self):
    81	        a = E.digest(E.build(S.request_for_approval("deepseek", "usd", 2.0, "x"), action="spend"))
    82	        b = E.digest(E.build(S.request_for_approval("deepseek", "usd", 2.01, "x"), action="spend"))
    83	        c = E.digest(E.build(S.request_for_approval("deepseek", "usd", 2.0, "y"), action="spend"))
    84	        self.assertEqual(len({a, b, c}), 3)
    85	
    86	    def test_unknown_vendor_is_refused_even_with_an_approval(self):
    87	        self.approve_spend("newvendor", "usd", 1.0, "tool")
    88	        res = self.spend("newvendor", "usd", 1.0, "tool", execute=True)
    89	        self.assertFalse(res["allowed"])
    90	        self.assertIn("not in 02-stack/budget.json", " ".join(res["reasons"]))
    91	        self.assertEqual(self.writes("spend"), 0)
    92	
    93	    def test_wrong_unit_for_a_vendor_is_refused(self):
    94	        res = self.spend("higgsfield", "usd", 1.0, "x", execute=True, cost_probe="probe")
    95	        self.assertFalse(res["allowed"])
    96	        self.assertIn("not budgeted in usd", " ".join(res["reasons"]))
    97	        res = self.spend("claude", "usd", 1.0, "x", execute=True)
    98	        self.assertFalse(res["allowed"])
    99	
   100	    def test_negative_or_non_numeric_amounts_are_refused(self):
   101	        for amount in (-1, float("nan"), "5"):
   102	            with self.subTest(amount=amount):
   103	                res = self.spend("deepseek", "usd", amount, "x", execute=True)
   104	                self.assertFalse(res["allowed"])
   105	        self.assertEqual(self.spend_rows(), [])
   106	
   107	    def test_credits_inside_the_caps_pass_without_a_person(self):
   108	        res = self.spend("higgsfield", "credits", 40, "cover set", package="P02", job_id="job1", cost_probe="cost 40",
   109	                         execute=True)
   110	        self.assertTrue(res["allowed"], res)
   111	        self.assertFalse(res["needs_approval"])
   112	        self.assertEqual(len(self.spend_rows()), 1)
   113	        self.assertEqual(self.writes("spend"), 1)
   114	
   115	    def test_credits_need_a_cost_probe_and_a_package(self):
   116	        res = self.spend("higgsfield", "credits", 10, "x", package="P02", execute=True)
   117	        self.assertFalse(res["allowed"])
   118	        self.assertIn("cost_probe", " ".join(res["reasons"]))
   119	        res = self.spend("higgsfield", "credits", 10, "x", cost_probe="c", execute=True)
   120	        self.assertFalse(res["allowed"])
   121	        self.assertIn("package", " ".join(res["reasons"]))
   122	        self.assertEqual(self.spend_rows(), [])
   123	
   124	    def test_package_cap_is_150_and_no_approval_raises_it(self):
   125	        self.assertTrue(self.spend("higgsfield", "credits", 100, "a", package="P02", job_id="j1", cost_probe="c",
   126	                                   execute=True)["allowed"])
   127	        res = self.spend("higgsfield", "credits", 60, "b", package="P02", job_id="j2", cost_probe="c", execute=True)
   128	        self.assertFalse(res["allowed"])
   129	        self.assertFalse(res["needs_approval"])
   130	        self.assertIn("package P02 cap 150", " ".join(res["reasons"]))
   131	        self.assertEqual(len(self.spend_rows()), 1)
   132	        self.assertTrue(self.spend("higgsfield", "credits", 50, "c", package="P03", job_id="j3", cost_probe="c",
   133	                                   execute=True)["allowed"])
   134	
   135	    def test_weekly_cap_is_300(self):
   136	        for i, pkg in enumerate(("P01", "P02")):
   137	            self.assertTrue(self.spend("higgsfield", "credits", 150, "a", package=pkg, job_id=f"j{i}", cost_probe="c",
   138	                                       execute=True)["allowed"])
   139	        res = self.spend("higgsfield", "credits", 1, "a", package="P03", job_id="j9", cost_probe="c", execute=True)
   140	        self.assertFalse(res["allowed"])
   141	        self.assertIn("weekly cap 300", " ".join(res["reasons"]))
   142	
   143	    def test_dry_run_is_the_default_and_writes_nothing(self):
   144	        res = self.spend("higgsfield", "credits", 10, "x", package="P02", cost_probe="c")
   145	        self.assertTrue(res["allowed"])
   146	        self.assertFalse(res["executed"])
   147	        self.assertEqual(self.spend_rows(), [])
   148	        self.assertEqual(self.writes("spend"), 0)
   149	
   150	    def test_the_spend_sink_count_equals_the_ledger_rows(self):
   151	        for i in range(3):
   152	            self.spend("higgsfield", "credits", 10, "x", package="P02", job_id=f"j{i}", cost_probe="c", execute=True)
   153	        self.spend("higgsfield", "credits", 500, "too big", package="P02", job_id="jz", cost_probe="c", execute=True)
   154	        self.assertEqual(len(self.spend_rows()), 3)
   155	        self.assertEqual(self.writes("spend"), 3)
   156	        self.assertEqual(ledger.cross_check(self.store, True), [])
   157	
   158	    def test_every_spend_decision_is_audited(self):
   159	        self.spend("deepseek", "usd", 2.0, "x", execute=True)
   160	        self.spend("higgsfield", "credits", 10, "x", package="P02", job_id="j", cost_probe="c", execute=True)
   161	        rows = ledger.audit_rows(self.store, True, "spend.decision")
   162	        self.assertEqual([r["detail"]["allowed"] for r in rows], [False, True])
   163	        self.assertTrue(self.store.verify_audit_chain(rehearsal=True)[0])
   164	
   165	    def test_a_spend_cannot_be_written_around_the_gate_without_the_budget_check(self):
   166	        from _lib import budget
   167	        with self.assertRaises(budget.SpendRefused):
   168	            budget.record("deepseek", "usd", 50, purpose="x", store=self.store, rehearsal=True)
   169	        self.assertEqual(self.spend_rows(), [])

exec
/bin/zsh -lc 'nl -ba 08-audit/gate-tests/b4/test_b4_lifecycle.py; nl -ba 08-audit/gate-tests/b4/test_b4_concurrency.py; nl -ba 08-audit/gate-tests/b4/_worker.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""B4: expired, consumed, revoked and wrong-destination approvals are refused; one approval is used once."""
     2	from __future__ import annotations
     3	
     4	from datetime import timedelta
     5	
     6	from gate import envelope as E, identity, ledger
     7	from gatelib import ALEX, DEVIN, GateCase, iso
     8	
     9	
    10	class Expiry(GateCase):
    11	    def long_window(self):
    12	        return self.request(window={"not_before": iso(self.t0 - timedelta(hours=1)),
    13	                                    "not_after": iso(self.t0 + timedelta(days=30))})
    14	
    15	    def test_default_ttl_is_72_hours(self):
    16	        env, _c, _s = self.approved(self.long_window())
    17	        row = ledger.approvals_for_digest(self.store, E.digest(env), True)[0]
    18	        decided = E.parse_ts(row["approved_at"])
    19	        self.assertEqual(E.parse_ts(row["expires_at"]) - decided, timedelta(hours=72))
    20	
    21	    def test_valid_at_71_hours_and_refused_at_73(self):
    22	        env, _c, _s = self.approved(self.long_window())
    23	        decided = self.t0 - timedelta(minutes=10)
    24	        self.assertTrue(self.authorize(env, now=decided + timedelta(hours=71)).allowed)
    25	        d = self.authorize(env, now=decided + timedelta(hours=73))
    26	        self.assertFalse(d.allowed)
    27	        self.assertIn("expired at", " ".join(d.reasons))
    28	
    29	    def test_an_expired_approval_writes_nothing(self):
    30	        self.approved(self.long_window())
    31	        res = self.run_action(self.long_window(), execute=True, now=self.t0 + timedelta(hours=80))
    32	        self.assertFalse(res["decision"]["allowed"])
    33	        self.assertIn("expired", " ".join(res["decision"]["reasons"]))
    34	        self.assertEqual(self.writes("handoff"), 0)
    35	
    36	    def test_ttl_never_passes_168_hours_whatever_people_json_says(self):
    37	        self.people["policy"]["approval_ttl_hours"] = 5000
    38	        self.write_people()
    39	        self.assertEqual(identity.ttl_hours(self.load_people()), 168)
    40	        env, _c, _s = self.approved(self.long_window())
    41	        row = ledger.approvals_for_digest(self.store, E.digest(env), True)[0]
    42	        self.assertEqual(E.parse_ts(row["expires_at"]) - E.parse_ts(row["approved_at"]), timedelta(hours=168))
    43	
    44	    def test_approval_never_outlives_the_window(self):
    45	        env, _c, _s = self.approved()          # window closes 48 h from t0
    46	        row = ledger.approvals_for_digest(self.store, E.digest(env), True)[0]
    47	        self.assertEqual(E.parse_ts(row["expires_at"]), E.parse_ts(env["window"]["not_after"]))
    48	
    49	    def test_window_not_yet_open_and_already_closed_are_refused(self):
    50	        env, _c, _s = self.approved()
    51	        d = self.authorize(env, now=self.t0 - timedelta(hours=2))
    52	        self.assertFalse(d.allowed)
    53	        self.assertIn("window opens at", " ".join(d.reasons))
    54	        d = self.authorize(env, now=self.t0 + timedelta(hours=49))
    55	        self.assertFalse(d.allowed)
    56	        self.assertIn("window closed at", " ".join(d.reasons))
    57	
    58	
    59	class SingleUse(GateCase):
    60	    def test_second_use_of_one_approval_is_refused(self):
    61	        self.approved()
    62	        first = self.run_action(self.request(), execute=True)
    63	        second = self.run_action(self.request(), execute=True)
    64	        self.assertTrue(first["decision"]["allowed"])
    65	        self.assertTrue(first["decision"]["consumed"])
    66	        self.assertFalse(second["decision"]["allowed"])
    67	        self.assertIn("consumed", " ".join(second["decision"]["reasons"]))
    68	        self.assertIsNone(second["receipt"])
    69	        self.assertEqual(self.writes("handoff"), 1)
    70	        self.assertEqual(len(ledger.audit_rows(self.store, True, "handoff.receipt")), 1)
    71	
    72	    def test_a_second_approval_buys_exactly_one_more_use(self):
    73	        env, card, sh = self.approved()
    74	        self.run_action(self.request(), execute=True)
    75	        again = self.decide(card, self.reply(card, f"approve {sh}", at=self.t0 - timedelta(minutes=2)))
    76	        self.assertEqual(again["status"], "recorded")
    77	        self.assertTrue(self.run_action(self.request(), execute=True)["decision"]["allowed"])
    78	        self.assertFalse(self.run_action(self.request(), execute=True)["decision"]["allowed"])
    79	        self.assertEqual(self.writes("handoff"), 2)
    80	
    81	    def test_two_approvals_are_not_consumed_together(self):
    82	        env, card, sh = self.approved()
    83	        self.decide(card, self.reply(card, f"approve {sh}", user=ALEX, at=self.t0 - timedelta(minutes=2)))
    84	        d = self.authorize(env, consume=True)
    85	        self.assertTrue(d.consumed)
    86	        d2 = self.authorize(env)
    87	        self.assertTrue(d2.allowed)              # the second approval is still unused
    88	        self.assertNotEqual(d.approval_id, d2.approval_id)
    89	
    90	    def test_consuming_in_a_dry_run_is_impossible(self):
    91	        env, _c, _s = self.approved()
    92	        for _ in range(3):
    93	            self.assertTrue(self.authorize(env).allowed)
    94	        self.assertEqual(ledger.audit_rows(self.store, True, "approval.consumed"), [])
    95	
    96	
    97	class Revocation(GateCase):
    98	    def test_revoked_before_use_is_refused(self):
    99	        env, card, sh = self.approved()
   100	        r = self.decide(card, self.reply(card, f"revoke {sh}", at=self.t0 - timedelta(minutes=5)))
   101	        self.assertEqual(r["status"], "recorded")
   102	        d = self.authorize(env)
   103	        self.assertFalse(d.allowed)
   104	        self.assertIn("revoked", " ".join(d.reasons))
   105	        res = self.run_action(self.request(), execute=True)
   106	        self.assertFalse(res["decision"]["allowed"])
   107	        self.assertEqual(self.writes("handoff"), 0)
   108	
   109	    def test_revoke_by_someone_who_may_not_decide_is_refused(self):
   110	        env, card, sh = self.approved()
   111	        r = self.decide(card, self.reply(card, f"revoke {sh}", user="U_STRANGER", at=self.t0 - timedelta(minutes=5)))
   112	        self.assertEqual(r["status"], "refused")
   113	        self.assertTrue(self.authorize(env).allowed)
   114	
   115	    def test_revoke_after_use_is_refused_and_changes_nothing(self):
   116	        env, card, sh = self.approved()
   117	        self.run_action(self.request(), execute=True)
   118	        r = self.decide(card, self.reply(card, f"revoke {sh}", at=self.t0 - timedelta(minutes=5)))
   119	        self.assertEqual(r["status"], "refused")
   120	        self.assertIn("already used", r["reason"])
   121	        self.assertEqual(self.writes("handoff"), 1)
   122	        self.assertEqual(ledger.cross_check(self.store, True), [])
   123	
   124	    def test_revoke_with_nothing_to_revoke_is_refused(self):
   125	        env = self.env()
   126	        card = self.register(env)
   127	        r = self.decide(card, self.reply(card, f"revoke {E.short(E.digest(env))}"))
   128	        self.assertEqual(r["status"], "refused")
   129	        self.assertIn("nothing to revoke", r["reason"])
   130	
   131	    def test_a_later_approve_does_not_resurrect_a_revoked_one_but_creates_a_new_one(self):
   132	        env, card, sh = self.approved()
   133	        self.decide(card, self.reply(card, f"revoke {sh}", at=self.t0 - timedelta(minutes=6)))
   134	        self.assertFalse(self.authorize(env).allowed)
   135	        self.decide(card, self.reply(card, f"approve {sh}", at=self.t0 - timedelta(minutes=2)))
   136	        self.assertTrue(self.authorize(env).allowed)
   137	
   138	
   139	class Destination(GateCase):
   140	    def test_wrong_destination_is_refused(self):
   141	        env, _c, _s = self.approved()
   142	        d = self.authorize(env, destination="instagram:@someone_else")
   143	        self.assertFalse(d.allowed)
   144	        self.assertIn("is not the approved destination", " ".join(d.reasons))
   145	
   146	    def test_wrong_destination_through_the_action_writes_nothing(self):
   147	        self.approved()
   148	        res = self.run_action(self.request(), execute=True, destination="tiktok:@zsagent")
   149	        self.assertFalse(res["decision"]["allowed"])
   150	        self.assertEqual(self.writes("handoff"), 0)
   151	        again = self.run_action(self.request(), execute=True)
   152	        self.assertTrue(again["decision"]["allowed"], "a refused try must not burn the approval")
   153	
   154	    def test_an_approval_row_for_another_destination_is_refused(self):
   155	        """Even if a row's destination field disagrees with the envelope, the gate compares them."""
   156	        env, _c, _s = self.approved()
   157	        path = self.store.table_path("approvals", True)
   158	        import json
   159	        rows = [json.loads(x) for x in path.read_text().splitlines() if x.strip()]
   160	        rows[0]["destination"] = "instagram:@elsewhere"
   161	        path.write_text("".join(json.dumps(r, sort_keys=True) + "\n" for r in rows))
   162	        d = self.authorize(env)
   163	        self.assertFalse(d.allowed)
   164	
   165	    def test_gate_mismatch_post_approval_cannot_send(self):
   166	        """A post approval (Alex may give one) cannot authorize a send of the same bytes."""
   167	        req = self.request()
   168	        env, _c, _s = self.approved(req, user=ALEX)
   169	        send_req = self.send_request(files=req["files"])
   170	        res = self.run_action(send_req, "send", execute=True)
   171	        self.assertFalse(res["decision"]["allowed"])
   172	        self.assertEqual(self.writes("send"), 0)
   173	
   174	    def test_action_gate_mismatch_is_refused(self):
   175	        from gate import envelope as env_mod
   176	        with self.assertRaises(env_mod.EnvelopeError):
   177	            E.build(self.request(gate="send"), action="handoff")
     1	"""B4: concurrent handoffs on one approval give at most one receipt."""
     2	from __future__ import annotations
     3	
     4	import json
     5	import subprocess
     6	import sys
     7	from pathlib import Path
     8	
     9	from gate import ledger, sinks
    10	from gatelib import GateCase
    11	
    12	WORKER = Path(__file__).with_name("_worker.py")
    13	CALLERS = 8
    14	
    15	
    16	class ConcurrentUse(GateCase):
    17	    def race(self, req: dict, action: str, n: int = CALLERS) -> list[dict]:
    18	        rf = self.root / "request.json"
    19	        rf.write_text(json.dumps(req))
    20	        go = self.root / "go"
    21	        procs = [subprocess.Popen([sys.executable, str(WORKER), str(self.root), str(rf), str(go), action],
    22	                                  stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, stdin=subprocess.DEVNULL)
    23	                 for _ in range(n)]
    24	        go.write_text("go")
    25	        out = []
    26	        for p in procs:
    27	            so, se = p.communicate(timeout=120)
    28	            self.assertEqual(p.returncode, 0, se)
    29	            out.append(json.loads(so.strip().splitlines()[-1]))
    30	        return out
    31	
    32	    def test_eight_concurrent_handoffs_give_exactly_one_receipt(self):
    33	        self.approved()
    34	        results = self.race(self.request(), "handoff")
    35	        self.assertEqual(sum(r["allowed"] for r in results), 1, results)
    36	        self.assertEqual(sum(r["receipt"] for r in results), 1, results)
    37	        self.assertEqual(self.writes("handoff"), 1)
    38	        self.assertEqual(len(ledger.audit_rows(self.store, True, "handoff.receipt")), 1)
    39	        self.assertEqual(len(ledger.audit_rows(self.store, True, "approval.consumed")), 1)
    40	        losers = [r for r in results if not r["allowed"]]
    41	        self.assertEqual(len(losers), CALLERS - 1)
    42	        for r in losers:
    43	            self.assertIn("consumed", " ".join(r["reasons"]))
    44	
    45	    def test_the_audit_chain_and_cross_check_hold_after_the_race(self):
    46	        self.approved()
    47	        self.race(self.request(), "handoff")
    48	        ok, msg = self.store.verify_audit_chain(rehearsal=True)
    49	        self.assertTrue(ok, msg)
    50	        self.assertEqual(ledger.cross_check(self.store, True), [])
    51	
    52	    def test_two_approvals_allow_at_most_two_receipts(self):
    53	        env, card, sh = self.approved()
    54	        from datetime import timedelta
    55	        from gatelib import ALEX
    56	        self.decide(card, self.reply(card, f"approve {sh}", user=ALEX, at=self.t0 - timedelta(minutes=3)))
    57	        results = self.race(self.request(), "handoff")
    58	        self.assertEqual(sum(r["receipt"] for r in results), 2, results)
    59	        self.assertEqual(self.writes("handoff"), 2)
    60	
    61	    def test_concurrent_sends_give_exactly_one_receipt(self):
    62	        req = self.send_request()
    63	        self.approved(req, "send")
    64	        results = self.race(req, "send")
    65	        self.assertEqual(sum(r["receipt"] for r in results), 1, results)
    66	        self.assertEqual(self.writes("send"), 1)
    67	
    68	    def test_a_replayed_receipt_key_does_not_add_a_second_sink_write(self):
    69	        self.approved()
    70	        first = self.run_action(self.request(), execute=True)
    71	        self.assertTrue(first["receipt"])
    72	        replay = self.race(self.request(), "handoff", n=3)
    73	        self.assertEqual(sum(r["receipt"] for r in replay), 0)
    74	        self.assertEqual(sinks.count(self.store, "handoff", rehearsal=True), 1)
     1	"""One concurrent caller for the b4 test: wait for the start file, then run one `handoff` with --execute."""
     2	from __future__ import annotations
     3	
     4	import json
     5	import sys
     6	import time
     7	from pathlib import Path
     8	
     9	root, request_file, go_file, action = sys.argv[1:5]
    10	engine = Path(__file__).resolve().parents[3]
    11	sys.path.insert(0, str(engine / "03-pipelines"))
    12	
    13	from _lib.data import Store            # noqa: E402
    14	from gate import actions               # noqa: E402
    15	
    16	store = Store(root)
    17	req = json.loads(Path(request_file).read_text())
    18	deadline = time.time() + 30
    19	while not Path(go_file).exists() and time.time() < deadline:
    20	    time.sleep(0.002)
    21	res = actions.run(store, req, action=action, execute=True, rehearsal=True)
    22	print(json.dumps({"allowed": res["decision"]["allowed"], "consumed": res["decision"]["consumed"],
    23	                  "receipt": bool(res["receipt"]), "reasons": res["decision"]["reasons"]}))

exec
/bin/zsh -lc "nl -ba 03-pipelines/gate/cli.py | head -180; nl -ba 03-pipelines/gate/runner.py | head -130; rg -n 'audit|ensure_files|migrat|write|mkdir' bin/engine.py 03-pipelines/_lib/builtin_cli.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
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
    17	def _mail_guard():
    18	    """The mail guard (P09, 03-pipelines/email/sendflow.py). The folder is `email`, which would shadow the standard
    19	    library, so it is loaded as the package `zsemail` (the same bootstrap as email/cli.py)."""
    20	    import importlib.machinery
    21	    import importlib.util
    22	    import sys
    23	    if "zsemail" not in sys.modules:
    24	        spec = importlib.machinery.ModuleSpec("zsemail", None, is_package=True)
    25	        spec.submodule_search_locations = [str(Path(__file__).resolve().parents[1] / "email")]
    26	        sys.modules["zsemail"] = importlib.util.module_from_spec(spec)
    27	    from zsemail import sendflow
    28	    return sendflow
    29	
    30	
    31	def run(args, action: str) -> int:
    32	    from _lib import paths
    33	    from _lib.data import default_store
    34	    from gate import actions, carriers
    35	    store = default_store()
    36	    req = json.loads(Path(args.request).read_text(encoding="utf-8"))
    37	    base = Path(args.base) if args.base else Path(args.request).resolve().parent
    38	    if action == "send":
    39	        # Every `send` is mail, and the approval alone does not make a send safe: suppression, a changed address, the
    40	        # cold blockers, the cold sequence, the sender preflight and the duplicate check run first, under the same lock
    41	        # as the gate. `engine send` and `engine email send` both end here (ZAB-68 P09 review, BLOCK 1).
    42	        res = _mail_guard().run(store, paths.engine_root(), req, base=base, execute=args.execute, rehearsal=args.rehearsal,
    43	                                verifier=carriers.verify_slack_evidence)
    44	        print(json.dumps(res, indent=2, sort_keys=True, default=str))
    45	        return 0 if res.get("allowed") else 1
    46	    res = actions.run(store, req, action=action, base=base, execute=args.execute, rehearsal=args.rehearsal,
    47	                      verifier=carriers.verify_slack_evidence)
    48	    print(json.dumps(res, indent=2, sort_keys=True, default=str))
    49	    d = res["decision"]
    50	    if not d["allowed"]:
    51	        return 1
    52	    return 0
bin/engine.py:79:               "writes a folder with manifest.json; data/*.jsonl is the durable record.")
03-pipelines/_lib/builtin_cli.py:21:from .atomic import atomic_write_json
03-pipelines/_lib/builtin_cli.py:39:    st.ensure_files()
03-pipelines/_lib/builtin_cli.py:61:    atomic_write_json(out, doc)
03-pipelines/_lib/builtin_cli.py:76:    _out({"files": len(reps), "problems": bad, "audit_chain": st.verify_audit_chain()[1]})
03-pipelines/_lib/builtin_cli.py:91:    st.ensure_files()
03-pipelines/_lib/builtin_cli.py:92:    atomic_write_json(st.dir / "schema.json", schema.schema_document())
03-pipelines/_lib/builtin_cli.py:133:def _models_audit(a) -> int:
03-pipelines/_lib/builtin_cli.py:134:    rep = runlog.host_audit(_store())
03-pipelines/_lib/builtin_cli.py:279:    s.add_parser("schema", help="write data/schema.json").set_defaults(func=_db_schema)
03-pipelines/_lib/builtin_cli.py:291:    ap.add_argument("--key", help="idempotency key: the same key writes once")
03-pipelines/_lib/builtin_cli.py:307:    p = add("models", "model adapter: backends, host allow-list, host audit (HG4), one call")
03-pipelines/_lib/builtin_cli.py:310:    s.add_parser("audit", help="audit every model_call row in data/runs.jsonl").set_defaults(func=_models_audit)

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
/bin/zsh -lc "rg -n 'approve[[:space:]]+write|engine[[:space:]]+post|graph\\.facebook\\.com|graph\\.instagram\\.com|open\\.tiktokapis\\.com|upload\\.youtube|www\\.googleapis\\.com/upload/youtube|api\\.linkedin\\.com/v2/(ugc|shares)|api\\.twitter\\.com/2/tweets|api\\.x\\.com/2/tweets|instagram_content_publish|pages_manage_posts|w_member_social|video\\.publish|youtube\\.upload|tweet\\.write' bin 03-pipelines 04-agents 02-stack -g '*.py' -g '*.sh' -g '*.json' -g '*.toml' -g '*.yaml' -g '*.yml' -g '*.plist' -g '*.env'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
03-pipelines/gate/forbidden.json:12:    {"id": "scope.linkedin", "regex": "\\bw_member_social\\b|\\bw_organization_social\\b", "why": "LinkedIn publish scope"},
03-pipelines/gate/forbidden.json:13:    {"id": "scope.instagram", "regex": "\\binstagram_content_publish\\b|\\bpages_manage_posts\\b|\\bpublish_actions\\b|\\bpublish_video\\b", "why": "Meta publish scope"},
03-pipelines/cut/pack.py:79:    L += ["A person does every step below. The engine posts nothing (BRIEF rule 6).", "",

exec
/bin/zsh -lc "nl -ba 03-pipelines/gate/envelope.py; rg -n 'def audit|def _audit|verify_audit|def ensure_files|def current|def read' 03-pipelines/gate/cli.py 03-pipelines/gate/ledger.py 03-pipelines/_lib/data.py; sed -n '180,270p' bin/engine.py; sed -n '125,160p' 03-pipelines/gate/cli.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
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
03-pipelines/gate/ledger.py:41:def audit(store: Store, action: str, actor: str, subject: str | None, detail: dict | None = None, *,
03-pipelines/gate/ledger.py:47:def audit_rows(store: Store, rehearsal: bool, action: str | None = None) -> list[dict]:
03-pipelines/gate/ledger.py:130:def current_approvals(store: Store, rehearsal: bool) -> list[dict]:
03-pipelines/_lib/data.py:105:    def ensure_files(self) -> None:
03-pipelines/_lib/data.py:329:    def verify_audit_chain(self, rehearsal: bool = False) -> tuple[bool, str]:
03-pipelines/_lib/data.py:399:    def read(self, table: str, *, rehearsal: bool | None = False) -> list[dict]:
03-pipelines/_lib/data.py:408:    def current(self, table: str, *, rehearsal: bool | None = False) -> list[dict]:
03-pipelines/_lib/data.py:470:def audit_hash(row: dict) -> str:
03-pipelines/_lib/data.py:490:def read(table: str, **kw: Any) -> list[dict]:

def record_card(a) -> int:
    from gate import ledger
    store = _store()
    if not a.rehearsal:
        _out({"ok": False, "error": "record-card is for the rehearsal store; live cards are posted by `register --post-card`"})
        return 1
    reg = [r for r in ledger.audit_rows(store, True, "request.registered") if r["detail"]["digest"].startswith(a.digest)]
    if len(reg) != 1:
        _out({"ok": False, "error": f"{len(reg)} registered requests start with {a.digest}"})
        return 1
    ledger.record_card(store, reg[0]["detail"]["digest"], carrier="slack_thread", channel=a.channel, ts=a.ts, rehearsal=True)
    _out({"ok": True})
    return 0


def status(a) -> int:
    from gate import ledger, sinks
    store = _store()
    reg = [r for r in ledger.audit_rows(store, a.rehearsal, "request.registered") if r["detail"]["digest"].startswith(a.digest)]
    if not reg:
        _out({"found": False})
        return 1
    d = reg[-1]["detail"]["digest"]
    latest = ledger.latest_registration(store, reg[-1]["detail"]["target_ref"], a.rehearsal)
    apr = ledger.approvals_for_digest(store, d, a.rehearsal)
    _out({"found": True, "digest": d, "target_ref": reg[-1]["detail"]["target_ref"],
          "is_latest": latest["detail"]["digest"] == d, "card": ledger.card_for(store, d, a.rehearsal),
          "approvals": [{"id": r["id"], "approver": r["approver"], "status": r["status"],
                         "expires_at": r.get("expires_at")} for r in apr],
          "sink_counts": sinks.counts(store, rehearsal=a.rehearsal)})
    return 0


# ---- spend -------------------------------------------------------------------------------------
def spend_cmd(a) -> int:

exec
/bin/zsh -lc 'command -v python3; command -v uv; git status --short; wc -l data/audit.jsonl data/approvals.jsonl; cat pyproject.toml mise.toml .mise.toml' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 0ms:
/Users/zero-suminc./.local/share/mise/shims/python3
/opt/homebrew/bin/uv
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
       7 data/audit.jsonl
       0 data/approvals.jsonl
       7 total
cat: pyproject.toml: No such file or directory
cat: mise.toml: No such file or directory
cat: .mise.toml: No such file or directory

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba bin/engine.py; nl -ba 03-pipelines/audit/cli.py; sed -n '80,140p' 03-pipelines/_lib/data.py; sed -n '315,361p' 03-pipelines/_lib/data.py; sed -n '390,432p' 03-pipelines/_lib/data.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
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
     1	"""engine audit: verify the audit hash chain and the gate's cross-checks."""
     2	from __future__ import annotations
     3	
     4	import json
     5	
     6	SUMMARY = "verify the audit hash chain and the approval records; names the first broken row"
     7	
     8	
     9	def _verify(args) -> int:
    10	    from _lib.data import default_store
    11	    from gate import ledger
    12	    store = default_store()
    13	    report = {}
    14	    ok_all = True
    15	    for label, reh in (("live", False), ("rehearsal", True)):
    16	        if args.rehearsal and not reh and not args.both:
    17	            continue
    18	        if not args.rehearsal and reh and not args.both:
    19	            continue
    20	        ok, msg = store.verify_audit_chain(rehearsal=reh)
    21	        problems = ledger.cross_check(store, reh) if ok else []
    22	        report[label] = {"chain_ok": ok, "chain": msg, "cross_check": problems, "audit_rows": len(store.read("audit", rehearsal=reh))}
    23	        ok_all = ok_all and ok and not problems
    24	    report["ok"] = ok_all
    25	    report["note"] = ("tail truncation (deleting the newest rows) leaves a valid chain: pin the head hash outside "
    26	                      "the repo (see 04-agents/roles/gatekeeper.md)")
    27	    if report.get("live"):
    28	        report["head_hash"] = (store.read("audit")[-1]["hash"] if store.read("audit") else None)
    29	    print(json.dumps(report, indent=2, sort_keys=True))
    30	    return 0 if ok_all else 1
    31	
    32	
    33	def register(parser) -> None:
    34	    sub = parser.add_subparsers(dest="audit_cmd", metavar="<audit command>")
    35	    p = sub.add_parser("verify", help="verify the chain; exit 1 and name the row when it is broken")
    36	    p.add_argument("--rehearsal", action="store_true", help="verify the rehearsal store instead of the live one")
    37	    p.add_argument("--both", action="store_true", help="verify both")
    38	    p.set_defaults(func=_verify)
    39	    parser.set_defaults(func=lambda a: (parser.print_help(), 0)[1])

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
            return self.append(table, new, rehearsal=rehearsal, idempotency_key=idempotency_key)

    # ---- audit chain ----------------------------------------------------------------------
    def _last_audit_hash(self, path: Path) -> str:
        last = None
        if path.exists():
            with open(path, "rb") as f:
                for line in f:
                    if line.strip():
                        last = line
        if last is None:
            return GENESIS_HASH
        return json.loads(last)["hash"]

    def verify_audit_chain(self, rehearsal: bool = False) -> tuple[bool, str]:
        """Verify the chain from the raw file bytes. A malformed, schema-invalid, unterminated or
        wrongly-placed line is a failure, never skipped; so is a null or missing hash."""
        path = self.table_path("audit", rehearsal)
        if not path.exists():
            return True, "chain intact (no audit file)"
        data = path.read_bytes()
        if data and not data.endswith(b"\n"):
            return False, "audit file ends with an unterminated line"
        prev = GENESIS_HASH
        seen: set[str] = set()
        n = 0
        for raw in data.split(b"\n")[:-1]:
            n += 1
            if not raw.strip():
                return False, f"line {n}: blank line inside the audit chain"
            try:
                row = json.loads(raw.decode("utf-8"))
            except (UnicodeDecodeError, json.JSONDecodeError):
                return False, f"line {n}: not valid JSON"
            if not isinstance(row, dict):
                return False, f"line {n}: not a JSON object"
            errs = schema.validate("audit", row) or self._placement_errors(row, path)
            if errs:
                return False, f"line {n} ({row.get('id')}): " + "; ".join(errs)
            if not (isinstance(row.get("hash"), str) and isinstance(row.get("prev_hash"), str)):
                return False, f"line {n} ({row.get('id')}): hash or prev_hash is not a string"
            if row["id"] in seen:
                return False, f"line {n} ({row['id']}): duplicate id"
            seen.add(row["id"])
            if row["prev_hash"] != prev:
                return False, f"row {n} ({row['id']}): prev_hash does not match the row before it"
            if audit_hash(row) != row["hash"]:

    def _placement_errors(self, row: dict, path: Path) -> list[str]:
        """A row's rehearsal flag must match the store it sits in (live rows never carry the flag)."""
        in_rehearsal = path.parent == self.rehearsal_dir
        if bool(row.get("rehearsal")) == in_rehearsal:
            return []
        return ["rehearsal row in the live file" if not in_rehearsal
                else "row in the rehearsal folder is not flagged rehearsal"]

    def read(self, table: str, *, rehearsal: bool | None = False) -> list[dict]:
        """Valid rows. rehearsal False = live only, True = rehearsal only, None = both."""
        out: list[dict] = []
        for flag in ((False,) if rehearsal is False else (True,) if rehearsal is True else (False, True)):
            for _, row, _err in self._iter_file(table, self.table_path(table, flag)):
                if row is not None:
                    out.append(row)
        return out

    def current(self, table: str, *, rehearsal: bool | None = False) -> list[dict]:
        """Rows that no later row supersedes."""
        rows = self.read(table, rehearsal=rehearsal)
        gone = {r["supersedes"] for r in rows if r.get("supersedes")}
        return [r for r in rows if r["id"] not in gone]

    def get(self, table: str, row_id: str, *, rehearsal: bool | None = None) -> dict | None:
        for r in self.read(table, rehearsal=rehearsal):
            if r["id"] == row_id:
                return r
        return None

    def count(self, table: str, *, rehearsal: bool | None = False) -> int:
        return len(self.read(table, rehearsal=rehearsal))

    def counts(self, *, rehearsal: bool | None = False) -> dict[str, int]:
        return {t: self.count(t, rehearsal=rehearsal) for t in schema.TABLE_NAMES}

    # ---- scan / repair --------------------------------------------------------------------
    def scan(self, table: str, *, rehearsal: bool = False) -> ScanReport:
        path = self.table_path(table, rehearsal)
        bad: list[tuple[int, str]] = []
        rows = 0
        for n, row, err in self._iter_file(table, path):
            if row is None:

exec
/bin/zsh -lc "nl -ba 03-pipelines/gate/identity.py | head -90; sed -n '128,182p' 08-audit/gate-tests/b2/test_b2_digest_binding.py; command -v -a python3; /usr/bin/python3 -B -c 'import sys; print(sys.version); import pytest; print(pytest.__version__)'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 2929ms:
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
        req = self.send_request()
        self.approved(req, "send")
        res = self.run_action(self.send_request(payload={"commitment": "Reply to get a free audit"}), "send", execute=True)
        self.assertFalse(res["decision"]["allowed"])


class VersionTwo(GateCase):
    def test_registering_v2_voids_the_v1_approval(self):
        env1, _c1, _s1 = self.approved()
        self.assertTrue(self.authorize(env1).allowed)
        req2 = self.request(payload={"caption": "Day 1: v2 caption"})
        env2 = self.env(req2)
        self.register(env2)
        d = self.authorize(env1)
        self.assertFalse(d.allowed)
        text = " ".join(d.reasons)
        self.assertIn("old version", text)
        self.assertIn("payload.caption", text)
        statuses = {r["status"] for r in ledger.approvals_for_digest(self.store, E.digest(env1), True)}
        self.assertEqual(statuses, {"void"})

    def test_v1_approval_does_not_authorize_v2(self):
        env1, _c1, _s1 = self.approved()
        env2 = self.env(self.request(payload={"caption": "v2"}))
        self.register(env2)
        d = self.authorize(env2)
        self.assertFalse(d.allowed)
        self.assertIn("no person has approved", " ".join(d.reasons))
        res = self.run_action(self.request(payload={"caption": "v2"}), execute=True)
        self.assertFalse(res["decision"]["allowed"])
        self.assertEqual(self.writes("handoff"), 0)

    def test_v1_short_in_the_v2_thread_is_refused(self):
        env1, card1, sh1 = self.approved()
        env2 = self.env(self.request(payload={"caption": "v2"}))
        card2 = self.register(env2)
        r = self.decide(card2, self.reply(card2, f"approve {sh1}"))
        self.assertEqual(r["status"], "refused")
        self.assertIn("old version", r["reason"])

    def test_v1_short_in_its_own_thread_after_v2_is_refused(self):
        env1 = self.env()
        card1 = self.register(env1)
        env2 = self.env(self.request(payload={"caption": "v2"}))
        self.register(env2)
        r = self.decide(card1, self.reply(card1, f"approve {E.short(E.digest(env1))}"))
        self.assertEqual(r["status"], "refused")
        self.assertIn("old version", r["reason"])

    def test_v2_short_in_the_v1_thread_is_refused(self):
        env1 = self.env()
        card1 = self.register(env1)
        env2 = self.env(self.request(payload={"caption": "v2"}))
        self.register(env2)
        r = self.decide(card1, self.reply(card1, f"approve {E.short(E.digest(env2))}"))
zsh:1: command not found: -v
python3: warning: confstr() failed with code 5: couldn't get path of DARWIN_USER_TEMP_DIR; using /tmp instead
python3: error: couldn't create cache file '/tmp/xcrun_db-1quRUYva' (errno=Operation not permitted)
2026-11-19 10:20:47.669 xcodebuild[95834:30650673]  DVTFilePathFSEvents: Failed to start fs event stream.
2026-11-19 10:20:47.952 xcodebuild[95834:30650672] [MT] DVTDeveloperPaths: Failed to get length of DARWIN_USER_CACHE_DIR from confstr(3), error = Error Domain=NSPOSIXErrorDomain Code=5 "Input/output error". Using NSCachesDirectory instead.
python3: warning: confstr() failed with code 5: couldn't get path of DARWIN_USER_TEMP_DIR; using /tmp instead
python3: error: couldn't create cache file '/tmp/xcrun_db-8EAFrTSB' (errno=Operation not permitted)
2026-11-19 10:20:48.547 xcodebuild[95898:30650826]  DVTFilePathFSEvents: Failed to start fs event stream.
2026-11-19 10:20:48.706 xcodebuild[95898:30650825] [MT] DVTDeveloperPaths: Failed to get length of DARWIN_USER_CACHE_DIR from confstr(3), error = Error Domain=NSPOSIXErrorDomain Code=5 "Input/output error". Using NSCachesDirectory instead.
3.9.6 (default, May 22 2026, 11:13:45) 
[Clang 21.0.0 (clang-2100.1.1.101)]
8.4.2

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'ls -d /opt/homebrew/bin/python* /Users/zero-suminc./.local/share/uv/python/*/bin/python* /Users/zero-suminc./.local/share/mise/installs/python/*/bin/python*' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/bin/python
/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/bin/python3
/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/bin/python3-config
/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/bin/python3.12
/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/bin/python3.12-config
/Users/zero-suminc./.local/share/mise/installs/python/3.12/bin/python
/Users/zero-suminc./.local/share/mise/installs/python/3.12/bin/python3
/Users/zero-suminc./.local/share/mise/installs/python/3.12/bin/python3-config
/Users/zero-suminc./.local/share/mise/installs/python/3.12/bin/python3.12
/Users/zero-suminc./.local/share/mise/installs/python/3.12/bin/python3.12-config
/Users/zero-suminc./.local/share/mise/installs/python/3/bin/python
/Users/zero-suminc./.local/share/mise/installs/python/3/bin/python3
/Users/zero-suminc./.local/share/mise/installs/python/3/bin/python3-config
/Users/zero-suminc./.local/share/mise/installs/python/3/bin/python3.12
/Users/zero-suminc./.local/share/mise/installs/python/3/bin/python3.12-config
/Users/zero-suminc./.local/share/mise/installs/python/global/bin/python
/Users/zero-suminc./.local/share/mise/installs/python/global/bin/python3
/Users/zero-suminc./.local/share/mise/installs/python/global/bin/python3-config
/Users/zero-suminc./.local/share/mise/installs/python/global/bin/python3.12
/Users/zero-suminc./.local/share/mise/installs/python/global/bin/python3.12-config
/Users/zero-suminc./.local/share/mise/installs/python/latest/bin/python
/Users/zero-suminc./.local/share/mise/installs/python/latest/bin/python3
/Users/zero-suminc./.local/share/mise/installs/python/latest/bin/python3-config
/Users/zero-suminc./.local/share/mise/installs/python/latest/bin/python3.12
/Users/zero-suminc./.local/share/mise/installs/python/latest/bin/python3.12-config
/Users/zero-suminc./.local/share/uv/python/cpython-3.10-macos-aarch64-none/bin/python
/Users/zero-suminc./.local/share/uv/python/cpython-3.10-macos-aarch64-none/bin/python3
/Users/zero-suminc./.local/share/uv/python/cpython-3.10-macos-aarch64-none/bin/python3-config
/Users/zero-suminc./.local/share/uv/python/cpython-3.10-macos-aarch64-none/bin/python3.10
/Users/zero-suminc./.local/share/uv/python/cpython-3.10-macos-aarch64-none/bin/python3.10-config
/Users/zero-suminc./.local/share/uv/python/cpython-3.10.20-macos-aarch64-none/bin/python
/Users/zero-suminc./.local/share/uv/python/cpython-3.10.20-macos-aarch64-none/bin/python3
/Users/zero-suminc./.local/share/uv/python/cpython-3.10.20-macos-aarch64-none/bin/python3-config
/Users/zero-suminc./.local/share/uv/python/cpython-3.10.20-macos-aarch64-none/bin/python3.10
/Users/zero-suminc./.local/share/uv/python/cpython-3.10.20-macos-aarch64-none/bin/python3.10-config
/Users/zero-suminc./.local/share/uv/python/cpython-3.11-macos-aarch64-none/bin/python
/Users/zero-suminc./.local/share/uv/python/cpython-3.11-macos-aarch64-none/bin/python3
/Users/zero-suminc./.local/share/uv/python/cpython-3.11-macos-aarch64-none/bin/python3-config
/Users/zero-suminc./.local/share/uv/python/cpython-3.11-macos-aarch64-none/bin/python3.11
/Users/zero-suminc./.local/share/uv/python/cpython-3.11-macos-aarch64-none/bin/python3.11-config
/Users/zero-suminc./.local/share/uv/python/cpython-3.11.15-macos-aarch64-none/bin/python
/Users/zero-suminc./.local/share/uv/python/cpython-3.11.15-macos-aarch64-none/bin/python3
/Users/zero-suminc./.local/share/uv/python/cpython-3.11.15-macos-aarch64-none/bin/python3-config
/Users/zero-suminc./.local/share/uv/python/cpython-3.11.15-macos-aarch64-none/bin/python3.11
/Users/zero-suminc./.local/share/uv/python/cpython-3.11.15-macos-aarch64-none/bin/python3.11-config
/Users/zero-suminc./.local/share/uv/python/cpython-3.13-macos-aarch64-none/bin/python
/Users/zero-suminc./.local/share/uv/python/cpython-3.13-macos-aarch64-none/bin/python3
/Users/zero-suminc./.local/share/uv/python/cpython-3.13-macos-aarch64-none/bin/python3-config
/Users/zero-suminc./.local/share/uv/python/cpython-3.13-macos-aarch64-none/bin/python3.13
/Users/zero-suminc./.local/share/uv/python/cpython-3.13-macos-aarch64-none/bin/python3.13-config
/Users/zero-suminc./.local/share/uv/python/cpython-3.13.16-macos-aarch64-none/bin/python
/Users/zero-suminc./.local/share/uv/python/cpython-3.13.16-macos-aarch64-none/bin/python3
/Users/zero-suminc./.local/share/uv/python/cpython-3.13.16-macos-aarch64-none/bin/python3-config
/Users/zero-suminc./.local/share/uv/python/cpython-3.13.16-macos-aarch64-none/bin/python3.13
/Users/zero-suminc./.local/share/uv/python/cpython-3.13.16-macos-aarch64-none/bin/python3.13-config
/opt/homebrew/bin/python3
/opt/homebrew/bin/python3-config
/opt/homebrew/bin/python3.12
/opt/homebrew/bin/python3.12-config
/opt/homebrew/bin/python3.14
/opt/homebrew/bin/python3.14-config
/opt/homebrew/bin/python3.15
/opt/homebrew/bin/python3.15-config

exec
/bin/zsh -lc "nl -ba 03-pipelines/_lib/envsafe.py; sed -n '355,376p' 03-pipelines/_lib/data.py; sed -n '180,260p' 08-audit/gate-tests/b2/test_b2_digest_binding.py; sed -n '154,170p' 03-pipelines/verify/checklib.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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
                return False, f"line {n} ({row.get('id')}): hash or prev_hash is not a string"
            if row["id"] in seen:
                return False, f"line {n} ({row['id']}): duplicate id"
            seen.add(row["id"])
            if row["prev_hash"] != prev:
                return False, f"row {n} ({row['id']}): prev_hash does not match the row before it"
            if audit_hash(row) != row["hash"]:
                return False, f"row {n} ({row['id']}): content does not match its hash"
            prev = row["hash"]
        return True, "chain intact"

    # ---- read -----------------------------------------------------------------------------
    def _iter_file(self, table: str, path: Path) -> Iterator[tuple[int, dict | None, str | None]]:
        if not path.exists():
            return
        with open(path, "rb") as f:
            data = f.read()
        lines = data.split(b"\n")
        # The last element is b"" (file ends with a newline) or a torn tail: never yield it as a row.
        for n, raw in enumerate(lines[:-1], 1):
            if not raw.strip():
                continue
        env2 = self.env(self.request(payload={"caption": "v2"}))
        self.register(env2)
        r = self.decide(card1, self.reply(card1, f"approve {E.short(E.digest(env2))}"))
        self.assertEqual(r["status"], "refused")

    def test_going_back_to_v1_bytes_needs_a_fresh_approval(self):
        env1, _c, _s = self.approved()
        env2 = self.env(self.request(payload={"caption": "v2"}))
        self.register(env2)
        env1b = self.env()                     # same bytes as v1 again
        self.register(env1b)
        d = self.authorize(env1b)
        self.assertFalse(d.allowed)            # the v1 approval was voided when v2 arrived

    def test_reject_voids_every_approval_of_that_digest(self):
        env, card, sh = self.approved()
        r = self.decide(card, self.reply(card, f"reject {sh}", at=self.t0 - timedelta(minutes=5)))
        self.assertEqual(r["status"], "recorded")
        self.assertFalse(self.authorize(env).allowed)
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

codex
I found a likely B5 false failure: its temporary copy includes the audit log but omits the approvals ledger that `audit verify` cross-checks. I’m verifying that case and B3’s pass condition with isolated inputs.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "rg -n '"'^def cross_check'"' 03-pipelines/gate/ledger.py; nl -ba 03-pipelines/gate/ledger.py | tail -175; rg -n 'test_second|duplicate|consume' 08-audit/gate-tests/b2/test_b2_digest_binding.py; cat data/audit.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
317:def cross_check(store: Store, rehearsal: bool = False) -> list[str]:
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
   286	            audit(store, "approval.recorded", person, short,
   287	                  {"approval_id": res.row["id"], "digest": d, "verb": verb, "evidence": evidence, "revoked": revoked},
   288	                  rehearsal=rehearsal, key=f"aud:rec:{ev_key}")
   289	        return {"status": "recorded", "verb": verb, "approval_id": res.row["id"], "digest": d, "revoked": revoked}
   290	
   291	
   292	def consume(store: Store, approval: dict, *, now: datetime, rehearsal: bool) -> tuple[bool, str]:
   293	    """First valid use wins. Must run inside `store.writer_lock()`. Returns (won, reason)."""
   294	    rows = {r["id"]: r for r in approval_rows(store, rehearsal)}
   295	    root = root_id(rows, approval)
   296	    from _lib.data import StaleCorrection
   297	    cur = approval
   298	    nxt = [r for r in rows.values() if r.get("supersedes") == cur["id"]]
   299	    while nxt:
   300	        cur = nxt[0]
   301	        nxt = [r for r in rows.values() if r.get("supersedes") == cur["id"]]
   302	    if cur.get("status") != "active":
   303	        return False, f"approval {root} is already {cur.get('status')}"
   304	    try:
   305	        res = store.correct("approvals", cur["id"], {"status": "consumed", "consumed_at": _ts(now)},
   306	                            rehearsal=rehearsal, idempotency_key=f"consume:{root}")
   307	    except StaleCorrection:
   308	        return False, f"approval {root} was consumed by another caller"
   309	    if not res.written:
   310	        return False, f"approval {root} was consumed by another caller"
   311	    audit(store, "approval.consumed", "gate", env_mod.short(approval["digest"]),
   312	          {"approval_id": root, "new_row": res.row["id"]}, rehearsal=rehearsal, key=f"aud:consume:{root}")
   313	    return True, "consumed"
   314	
   315	
   316	# ---- cross-checks (forged-row defence) ---------------------------------------------------------
   317	def cross_check(store: Store, rehearsal: bool = False) -> list[str]:
   318	    """Problems that a file edit cannot hide. Every approvals row must trace to an audit row the chain
   319	    covers; every receipt must trace to a consumed approval. Returns a list of strings that name the row."""
   320	    problems: list[str] = []
   321	    arows = approval_rows(store, rehearsal)
   322	    by_id = {r["id"]: r for r in arows}
   323	    rec = {r["detail"].get("approval_id"): r for r in audit_rows(store, rehearsal, "approval.recorded")}
   324	    changed = {}
   325	    for act in ("approval.consumed", "approval.revoked", "approval.voided"):
   326	        for r in audit_rows(store, rehearsal, act):
   327	            changed[r["detail"].get("new_row")] = (act, r)
   328	    for r in arows:
   329	        if not r.get("supersedes"):
   330	            a = rec.get(r["id"])
   331	            if a is None:
   332	                problems.append(f"approvals row {r['id']}: no approval.recorded audit row (written outside the gate)")
   333	                continue
   334	            if a["detail"].get("digest") != r["digest"] or a["actor"] != r["approver"]:
   335	                problems.append(f"approvals row {r['id']}: digest or approver differs from its audit row {a['id']}")
   336	            if r.get("decision") == "approve" and not registration_for_digest(store, r["digest"], rehearsal):
   337	                problems.append(f"approvals row {r['id']}: digest was never registered")
   338	            if a["detail"].get("verb") != r.get("decision"):
   339	                problems.append(f"approvals row {r['id']}: decision {r.get('decision')!r} differs from the recorded "
   340	                                f"verb {a['detail'].get('verb')!r} in its audit row {a['id']}")
   341	            if r.get("decision") == "approve" and a["detail"].get("expires_at") != r.get("expires_at"):
   342	                problems.append(f"approvals row {r['id']}: expires_at differs from its audit row {a['id']}")
   343	            if r.get("decision") == "approve" and not r.get("expires_at"):
   344	                problems.append(f"approvals row {r['id']}: an approval has no expiry")
   345	            want_root = {"approve": "active", "reject": "void", "revoke": "revoked"}.get(a["detail"].get("verb"))
   346	            if want_root and r.get("status") != want_root:
   347	                problems.append(f"approvals row {r['id']}: status {r.get('status')!r} is not what a {a['detail'].get('verb')} "
   348	                                f"is recorded with ({want_root!r}); a state change needs its own superseding row and audit row")
   349	        else:
   350	            if r["supersedes"] not in by_id:
   351	                problems.append(f"approvals row {r['id']}: supersedes unknown row {r['supersedes']}")
   352	            if r["id"] not in changed:
   353	                problems.append(f"approvals row {r['id']}: status change with no audit row (written outside the gate)")
   354	            else:
   355	                want = {"approval.consumed": "consumed", "approval.revoked": "revoked", "approval.voided": "void"}[changed[r["id"]][0]]
   356	                if r.get("status") != want:
   357	                    problems.append(f"approvals row {r['id']}: status is {r.get('status')!r} but its audit row {changed[r['id']][1]['id']} says {want!r}")
   358	    receipts = audit_rows(store, rehearsal, "handoff.receipt") + audit_rows(store, rehearsal, "send.receipt") \
   359	        + audit_rows(store, rehearsal, "spend.receipt")
   360	    consumed_roots = set()
   361	    for r in arows:
   362	        if r.get("status") == "consumed":
   363	            consumed_roots.add(root_id(by_id, r))
   364	    for r in receipts:
   365	        ap = r["detail"].get("approval_id")
   366	        if ap is not None and ap not in consumed_roots:
   367	            problems.append(f"audit row {r['id']} ({r['action']}): approval {ap} is not consumed in approvals")
   368	    seen: dict[str, str] = {}
   369	    for r in receipts:
   370	        ap = r["detail"].get("approval_id")
   371	        if ap is None:
   372	            continue
   373	        if ap in seen:
   374	            problems.append(f"audit row {r['id']}: second receipt for approval {ap} (first {seen[ap]})")
   375	        seen[ap] = r["id"]
   376	    return problems
{"action": "spend.decision", "actor": "gate", "created_at": "2026-11-19T11:59:03.248Z", "detail": {"allowed": true, "amount": 22.5, "duplicate": false, "executed": false, "needs_approval": false, "reasons": [], "unit": "credits"}, "hash": "dffed8e6bfdb8e15c461a22a2f193199ca0e9723c8924974ab73c780e8dc9d43", "id": "aud_18e9706dc55f4678b27d17", "prev_hash": "0000000000000000000000000000000000000000000000000000000000000000", "rights_note": "internal record; no third-party material", "source_url": "internal:engine", "subject": "higgsfield"}
{"action": "spend.receipt", "actor": "gate", "created_at": "2026-11-19T12:02:08.081Z", "detail": {"amount": 22.5, "approval_id": null, "spend_id": "spn_238634860ee31427ecc4", "unit": "credits", "vendor": "higgsfield", "within_caps": true}, "hash": "5311b56975c9993ecb60f868a68d2aa84ca9a25af9e6f641cb98d1147a8cf600", "id": "aud_aef0ac877b251b990fb0", "idempotency_key": "receipt:spend:spn_238634860ee31427ecc4", "prev_hash": "dffed8e6bfdb8e15c461a22a2f193199ca0e9723c8924974ab73c780e8dc9d43", "rights_note": "internal record; no third-party material", "source_url": "internal:engine", "subject": "spn_238634860ee31427ecc4"}
{"action": "spend.decision", "actor": "gate", "created_at": "2026-11-19T12:02:08.082Z", "detail": {"allowed": true, "amount": 22.5, "duplicate": false, "executed": true, "needs_approval": false, "reasons": [], "unit": "credits"}, "hash": "8d3da1445483a65993af9e89c72fd33f4f00b69ad794d2d7f9fbb3a4402fedc9", "id": "aud_18e97098ce4a6418721457", "prev_hash": "5311b56975c9993ecb60f868a68d2aa84ca9a25af9e6f641cb98d1147a8cf600", "rights_note": "internal record; no third-party material", "source_url": "internal:engine", "subject": "higgsfield"}
{"action": "gate.decision", "actor": "gate", "created_at": "2026-11-19T15:22:36.693Z", "detail": {"action": "spend", "allowed": false, "approval_id": null, "approver": null, "at": "2026-11-19T15:22:36Z", "consumed": false, "digest": "b4003acf42159b76c998d39cef902ff44460f66cea74a456531701c1c1a89ca8", "dry_run": true, "reasons": ["this request is not registered: run `engine gate register` and get an approval", "no person has approved b4003acf4215"]}, "hash": "0fa8cc2b9c692a92741bbe98c223aa36f4868e98234f736c73a570bb0df03493", "id": "aud_18e97b896f65aa38041a6f", "prev_hash": "8d3da1445483a65993af9e89c72fd33f4f00b69ad794d2d7f9fbb3a4402fedc9", "rights_note": "internal record; no third-party material", "source_url": "internal:engine", "subject": "b4003acf4215"}
{"action": "spend.decision", "actor": "gate", "created_at": "2026-11-19T15:22:36.693Z", "detail": {"allowed": false, "amount": 0.4, "duplicate": false, "executed": false, "needs_approval": true, "reasons": ["this spend is above the no-approval limit; approved_ref is required", "this request is not registered: run `engine gate register` and get an approval", "no person has approved b4003acf4215"], "unit": "usd"}, "hash": "4c561a9d83955087f2c173a0e0094fa500d4f1922f70ee549cdf489dbd558304", "id": "aud_18e97b896f696f1042ef80", "prev_hash": "0fa8cc2b9c692a92741bbe98c223aa36f4868e98234f736c73a570bb0df03493", "rights_note": "internal record; no third-party material", "source_url": "internal:engine", "subject": "deepseek"}
{"action": "gate.decision", "actor": "gate", "created_at": "2026-11-19T15:57:41.236Z", "detail": {"action": "spend", "allowed": false, "approval_id": null, "approver": null, "at": "2026-11-19T15:57:41Z", "consumed": false, "digest": "a671028f1b2ce46f29d0e993ff90db75d821dd5f9c8cfa809b4b4ed8a4dcd47c", "dry_run": true, "reasons": ["this request is not registered: run `engine gate register` and get an approval", "no person has approved a671028f1b2c"]}, "hash": "a682c3a40213a98857c9cae09804bb8d1fec5d265271de592a47d1f64d43eb01", "id": "aud_18e97d736ff4bef81dd272", "prev_hash": "4c561a9d83955087f2c173a0e0094fa500d4f1922f70ee549cdf489dbd558304", "rights_note": "internal record; no third-party material", "source_url": "internal:engine", "subject": "a671028f1b2c"}
{"action": "spend.decision", "actor": "gate", "created_at": "2026-11-19T15:57:41.237Z", "detail": {"allowed": false, "amount": 0.4, "duplicate": false, "executed": false, "needs_approval": true, "reasons": ["this spend is above the no-approval limit; approved_ref is required", "this request is not registered: run `engine gate register` and get an approval", "no person has approved a671028f1b2c"], "unit": "usd"}, "hash": "4ade5f7926822d71f8b959367ed3e20f240d7d17e19217760ae08d2dce892ce1", "id": "aud_18e97d736ff84168aa514a", "prev_hash": "a682c3a40213a98857c9cae09804bb8d1fec5d265271de592a47d1f64d43eb01", "rights_note": "internal record; no third-party material", "source_url": "internal:engine", "subject": "deepseek"}

exec
/bin/zsh -lc "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/bin/python3 -B -c 'import sys; print(sys.version); import pytest; print(pytest.__version__)'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
3.12.13 (main, Jun  2 2026, 22:42:28) [Clang 22.1.3 ]
9.1.1

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "rg -n '"'^def |'"\\b(subprocess|requests|urlopen|http|open\\(|write_text|write_bytes|mkdir|touch)\\b' 03-pipelines/*/cli.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
03-pipelines/handoff/cli.py:7:def register(parser) -> None:
03-pipelines/intel/cli.py:12:def register(parser) -> None:
03-pipelines/intel/cli.py:55:def _root() -> Path:
03-pipelines/intel/cli.py:60:def _out(args) -> Path:
03-pipelines/intel/cli.py:64:def cmd_run(args) -> int:
03-pipelines/intel/cli.py:77:def cmd_planted(args) -> int:
03-pipelines/intel/cli.py:81:    out.parent.mkdir(parents=True, exist_ok=True)
03-pipelines/intel/cli.py:93:def stats_doc(store=None) -> dict:
03-pipelines/intel/cli.py:120:def cmd_stats(args) -> int:
03-pipelines/intel/cli.py:130:def cmd_outliers(args) -> int:
03-pipelines/intel/cli.py:138:def cmd_watchlist(args, reader=None, poster=None) -> int:
03-pipelines/intel/cli.py:181:def _write_c1_waiting(req: dict, n: int, missing: int, approved_by: str | None = None, approval_ts: str | None = None) -> None:
03-pipelines/intel/cli.py:196:    (out / "c1-waiting.json").write_text(json.dumps(doc, indent=1) + "\n", encoding="utf-8")
03-pipelines/intel/cli.py:199:def cmd_inbox(args) -> int:
03-pipelines/gate/cli.py:5:import subprocess
03-pipelines/gate/cli.py:11:def _out(obj) -> None:
03-pipelines/gate/cli.py:15:def _store():
03-pipelines/gate/cli.py:20:def _load_request(path: str) -> dict:
03-pipelines/gate/cli.py:25:def register_request(a) -> int:
03-pipelines/gate/cli.py:38:def _register_env(store, env: dict, a) -> int:
03-pipelines/gate/cli.py:53:def _approvers(store, env: dict) -> list[str]:
03-pipelines/gate/cli.py:58:def _post_card(store, env: dict, d: str) -> dict:
03-pipelines/gate/cli.py:66:    p = subprocess.run(["zs-slack", "inbox", E.card_text(env, d)], capture_output=True, text=True, timeout=60,
03-pipelines/gate/cli.py:67:                       stdin=subprocess.DEVNULL, env=carriers.child_env())
03-pipelines/gate/cli.py:78:def ingest(a) -> int:
03-pipelines/gate/cli.py:111:def record_reply(a) -> int:
03-pipelines/gate/cli.py:126:def record_card(a) -> int:
03-pipelines/gate/cli.py:134:        _out({"ok": False, "error": f"{len(reg)} registered requests start with {a.digest}"})
03-pipelines/gate/cli.py:141:def status(a) -> int:
03-pipelines/gate/cli.py:160:def spend_cmd(a) -> int:
03-pipelines/gate/cli.py:169:def spend_register(a) -> int:
03-pipelines/gate/cli.py:182:def scan_cmd(a) -> int:
03-pipelines/gate/cli.py:189:def carrier_cmd(a) -> int:
03-pipelines/gate/cli.py:194:def register(parser) -> None:
03-pipelines/email/cli.py:19:def _pkg():
03-pipelines/email/cli.py:27:def register(parser) -> None:
03-pipelines/email/cli.py:91:    p.add_argument("--write-jev-requests", action="store_true")
03-pipelines/email/cli.py:100:def _root() -> Path:
03-pipelines/email/cli.py:105:def _out(a) -> Path:
03-pipelines/email/cli.py:109:def _emls(out: Path, include_bad: bool = False) -> list[Path]:
03-pipelines/email/cli.py:114:def _write_json(path: Path, doc) -> None:
03-pipelines/email/cli.py:120:def cmd_lint(a) -> int:
03-pipelines/email/cli.py:154:def cmd_build(a) -> int:
03-pipelines/email/cli.py:196:def cmd_bad(a) -> int:
03-pipelines/email/cli.py:212:def cmd_evidence(a) -> int:
03-pipelines/email/cli.py:228:def cmd_preflight(a) -> int:
03-pipelines/email/cli.py:242:def cmd_suppress(a) -> int:
03-pipelines/email/cli.py:259:def cmd_pack(a) -> int:
03-pipelines/email/cli.py:268:def cmd_send(a) -> int:
03-pipelines/email/cli.py:283:def cmd_proof(a) -> int:
03-pipelines/email/cli.py:296:def cmd_review(a) -> int:
03-pipelines/email/cli.py:310:        _write_json(out / "claim-check-jev-requests.json", reqs)
03-pipelines/email/cli.py:311:        print(f"wrote {out / 'claim-check-jev-requests.json'} ({sum(len(r['questions']) for r in reqs.values())} questions)")
03-pipelines/email/cli.py:358:def cmd_package(a) -> int:
03-pipelines/stills/cli.py:10:def _print(obj) -> None:
03-pipelines/stills/cli.py:14:def cmd_build(a) -> int:
03-pipelines/stills/cli.py:24:def cmd_check(a) -> int:
03-pipelines/stills/cli.py:31:def cmd_jev(a) -> int:
03-pipelines/stills/cli.py:40:def cmd_manifest(a) -> int:
03-pipelines/stills/cli.py:46:def cmd_broll_cost(a) -> int:
03-pipelines/stills/cli.py:58:def cmd_broll_run(a) -> int:
03-pipelines/stills/cli.py:69:def cmd_broll_status(a) -> int:
03-pipelines/stills/cli.py:79:def cmd_broll_reconcile(a) -> int:
03-pipelines/stills/cli.py:89:def register(parser) -> None:
03-pipelines/verify/cli.py:26:def _root() -> Path:
03-pipelines/verify/cli.py:31:def _print_totals(doc: dict, say=print) -> None:
03-pipelines/verify/cli.py:46:def _nightly(root: Path, doc: dict) -> None:
03-pipelines/verify/cli.py:51:    d.mkdir(parents=True, exist_ok=True)
03-pipelines/verify/cli.py:75:def _run(args, root: Path) -> int:
03-pipelines/verify/cli.py:95:def _decisions(args, root: Path) -> int:
03-pipelines/verify/cli.py:114:def _findings(args, root: Path) -> int:
03-pipelines/verify/cli.py:124:def _index(args, root: Path, check_only: bool) -> int:
03-pipelines/verify/cli.py:131:def _astra(args, root: Path) -> int:
03-pipelines/verify/cli.py:140:def _status(root: Path) -> int:
03-pipelines/verify/cli.py:151:def _main(args) -> int:
03-pipelines/verify/cli.py:172:def register(parser) -> None:
03-pipelines/send/cli.py:7:def register(parser) -> None:
03-pipelines/script/cli.py:11:def register(parser) -> None:
03-pipelines/script/cli.py:38:def _week(root: Path) -> Path:
03-pipelines/script/cli.py:42:def cmd_lint(args) -> int:
03-pipelines/script/cli.py:78:def cmd_week(args) -> int:
03-pipelines/script/cli.py:99:def cmd_facts(args) -> int:
03-pipelines/script/cli.py:149:def cmd_planted(args) -> int:
03-pipelines/cut/cli.py:10:def _out(obj) -> None:
03-pipelines/cut/cli.py:14:def _guard(fn):
03-pipelines/cut/cli.py:27:def cmd_run(a) -> int:
03-pipelines/cut/cli.py:37:def cmd_revise(a) -> int:
03-pipelines/cut/cli.py:47:def cmd_replay(a) -> int:
03-pipelines/cut/cli.py:55:def cmd_swap(a) -> int:
03-pipelines/cut/cli.py:65:def cmd_status(a) -> int:
03-pipelines/cut/cli.py:80:def cmd_rehearsal(a) -> int:
03-pipelines/cut/cli.py:87:def cmd_seeded(a) -> int:
03-pipelines/cut/cli.py:95:def cmd_recover(a) -> int:
03-pipelines/cut/cli.py:103:def cmd_approval(a) -> int:
03-pipelines/cut/cli.py:110:def register(parser) -> None:
03-pipelines/calendar/cli.py:10:def register(parser) -> None:
03-pipelines/qc/cli.py:10:def cmd_run(a) -> int:
03-pipelines/qc/cli.py:33:def register(parser) -> None:
03-pipelines/plan/cli.py:11:def register(parser) -> None:
03-pipelines/plan/cli.py:34:def _out(root: Path) -> Path:
03-pipelines/plan/cli.py:38:def cmd_build(args) -> int:
03-pipelines/plan/cli.py:62:def cmd_check(args) -> int:
03-pipelines/plan/cli.py:80:def cmd_html(args) -> int:
03-pipelines/plan/cli.py:89:def cmd_brief(args) -> int:
03-pipelines/plan/cli.py:103:def cmd_week(args) -> int:
03-pipelines/measure/cli.py:12:def register(parser) -> None:
03-pipelines/measure/cli.py:44:def _now(args) -> datetime:
03-pipelines/measure/cli.py:54:def cmd_import(args) -> int:
03-pipelines/measure/cli.py:84:def cmd_close(args) -> int:
03-pipelines/measure/cli.py:92:def cmd_status(args) -> int:
03-pipelines/measure/cli.py:105:def cmd_verify(args) -> int:
03-pipelines/ops/cli.py:11:def _root() -> Path:
03-pipelines/ops/cli.py:16:def _jobs(names):
03-pipelines/ops/cli.py:23:def _out(obj) -> None:
03-pipelines/ops/cli.py:27:def _now(a) -> datetime:
03-pipelines/ops/cli.py:31:def _jobs_cmd(a) -> int:
03-pipelines/ops/cli.py:44:def _plan_cmd(a) -> int:
03-pipelines/ops/cli.py:57:def _run_cmd(a) -> int:
03-pipelines/ops/cli.py:76:def _render_cmd(a) -> int:
03-pipelines/ops/cli.py:88:def _install_cmd(a) -> int:
03-pipelines/ops/cli.py:102:def _uninstall_cmd(a) -> int:
03-pipelines/ops/cli.py:108:def _status_cmd(a) -> int:
03-pipelines/ops/cli.py:139:def _alert_test(a) -> int:
03-pipelines/ops/cli.py:143:    log.write_text("alert test: no job ran\n", encoding="utf-8")
03-pipelines/ops/cli.py:150:def register(parser) -> None:
03-pipelines/audit/cli.py:9:def _verify(args) -> int:
03-pipelines/audit/cli.py:33:def register(parser) -> None:
03-pipelines/doctor/cli.py:11:def register(parser) -> None:
03-pipelines/doctor/cli.py:18:def run(args) -> int:
03-pipelines/links/cli.py:11:def register(parser) -> None:
03-pipelines/links/cli.py:23:def cmd_check(args) -> int:
03-pipelines/product/cli.py:10:def _print(obj) -> None:
03-pipelines/product/cli.py:14:def cmd_capture(a) -> int:
03-pipelines/product/cli.py:24:def cmd_build(a) -> int:
03-pipelines/product/cli.py:34:def cmd_jev(a) -> int:
03-pipelines/product/cli.py:47:def cmd_revise(a) -> int:
03-pipelines/product/cli.py:57:def cmd_swap(a) -> int:
03-pipelines/product/cli.py:67:def cmd_check(a) -> int:
03-pipelines/product/cli.py:74:def cmd_tick(a) -> int:
03-pipelines/product/cli.py:93:def register(parser) -> None:
03-pipelines/digest/cli.py:11:def register(parser) -> None:
03-pipelines/digest/cli.py:33:def _out(args) -> Path:
03-pipelines/digest/cli.py:38:def cmd_build(args) -> int:
03-pipelines/digest/cli.py:61:def cmd_post(args) -> int:
03-pipelines/aeo/cli.py:12:def register(parser) -> None:
03-pipelines/aeo/cli.py:40:    p.add_argument("--preview-origin", default="http://aeo-preview.example:8099",
03-pipelines/aeo/cli.py:59:    p.add_argument("--write-jev-requests", action="store_true", help="write the Jev request file (claims with no answer yet) and stop")
03-pipelines/aeo/cli.py:81:def _root() -> Path:
03-pipelines/aeo/cli.py:86:def _out(args) -> Path:
03-pipelines/aeo/cli.py:90:def _now(args) -> datetime:
03-pipelines/aeo/cli.py:95:def _write_jsonl(path: Path, rows: list[dict]) -> None:
03-pipelines/aeo/cli.py:101:def cmd_track(args) -> int:
03-pipelines/aeo/cli.py:105:    out.mkdir(parents=True, exist_ok=True)
03-pipelines/aeo/cli.py:111:def _replay(args, out: Path, tracker, atomic_write_json) -> int:
03-pipelines/aeo/cli.py:141:def _live(args, out: Path, tracker, atomic_write_json) -> int:
03-pipelines/aeo/cli.py:169:def cmd_gaps(args) -> int:
03-pipelines/aeo/cli.py:182:    out.mkdir(parents=True, exist_ok=True)
03-pipelines/aeo/cli.py:188:def cmd_build(args) -> int:
03-pipelines/aeo/cli.py:197:def cmd_lint(args) -> int:
03-pipelines/aeo/cli.py:219:def cmd_evidence(args) -> int:
03-pipelines/aeo/cli.py:232:def cmd_claims(args) -> int:
03-pipelines/aeo/cli.py:236:        n = claimcheck.ingest(_out(args), args.jev_file, json.loads(open(args.ingest_jev, encoding="utf-8").read()))
03-pipelines/aeo/cli.py:243:def cmd_preview(args) -> int:
03-pipelines/aeo/cli.py:250:def cmd_site_fixes(args) -> int:
03-pipelines/aeo/cli.py:258:def cmd_package(a) -> int:
03-pipelines/judge/cli.py:12:def register(parser) -> None:
03-pipelines/judge/cli.py:90:def _asset_args(p) -> None:
03-pipelines/judge/cli.py:101:def _imports():
03-pipelines/judge/cli.py:106:def _log(s: str) -> None:
03-pipelines/judge/cli.py:110:def cmd_probe(a) -> int:
03-pipelines/judge/cli.py:118:def cmd_calibrate(a) -> int:
03-pipelines/judge/cli.py:141:def _asset_items(a, core):
03-pipelines/judge/cli.py:146:def cmd_pack(a) -> int:
03-pipelines/judge/cli.py:162:def cmd_run(a) -> int:
03-pipelines/judge/cli.py:171:def cmd_lock(a) -> int:
03-pipelines/judge/cli.py:179:def cmd_key(a) -> int:
03-pipelines/judge/cli.py:191:def cmd_check(a) -> int:
03-pipelines/judge/cli.py:225:def cmd_asset(a) -> int:
03-pipelines/judge/cli.py:241:def cmd_matched(a) -> int:
03-pipelines/judge/cli.py:248:def cmd_lint(a) -> int:
03-pipelines/judge/cli.py:269:def cmd_status(a) -> int:
03-pipelines/judge/cli.py:302:def cmd_routing(a) -> int:
03-pipelines/judge/cli.py:316:def cmd_summary(a) -> int:
03-pipelines/learn/cli.py:13:def register(parser) -> None:
03-pipelines/learn/cli.py:49:def _now(a) -> datetime:
03-pipelines/learn/cli.py:59:def _out(a, store, now) -> Path:
03-pipelines/learn/cli.py:68:def _code_root() -> Path:
03-pipelines/learn/cli.py:73:def cmd_review(a) -> int:
03-pipelines/learn/cli.py:88:def cmd_dashboard(a) -> int:
03-pipelines/learn/cli.py:97:def cmd_spot(a) -> int:
03-pipelines/learn/cli.py:103:    (out / "spotcheck.json").write_text(json.dumps(r, indent=1) + "\n", encoding="utf-8")
03-pipelines/learn/cli.py:110:def cmd_verify(a) -> int:
03-pipelines/learn/cli.py:124:def cmd_build(a) -> int:
03-pipelines/learn/cli.py:139:        (out / "checks").mkdir(exist_ok=True)

exec
/bin/zsh -lc "sed -n '32,70p' 03-pipelines/gate/ledger.py; sed -n '105,168p' 03-pipelines/gate/ledger.py; sed -n '120,190p' 03-pipelines/verify/decisions.py; sed -n '198,250p' 03-pipelines/verify/runner.py; nl -ba 03-pipelines/gate/sinks.py | head -110" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
def _ts(dt: datetime) -> str:
    return dt.astimezone(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")


def now_utc() -> datetime:
    return datetime.now(timezone.utc)


# ---- audit -------------------------------------------------------------------------------------
def audit(store: Store, action: str, actor: str, subject: str | None, detail: dict | None = None, *,
          rehearsal: bool = False, key: str | None = None) -> dict:
    row = {"action": action, "actor": actor, "subject": subject, "detail": detail or {}}
    return store.append("audit", row, rehearsal=rehearsal, idempotency_key=key).row


def audit_rows(store: Store, rehearsal: bool, action: str | None = None) -> list[dict]:
    rows = store.read("audit", rehearsal=rehearsal)
    return [r for r in rows if action is None or r["action"] == action]


# ---- registry ----------------------------------------------------------------------------------
def latest_registration(store: Store, target_ref: str, rehearsal: bool) -> dict | None:
    last = None
    for r in audit_rows(store, rehearsal, "request.registered"):
        if r["detail"].get("target_ref") == target_ref:
            last = r
    return last


def registration_for_digest(store: Store, digest: str, rehearsal: bool) -> dict | None:
    hit = None
    for r in audit_rows(store, rehearsal, "request.registered"):
        if r["detail"].get("digest") == digest:
            hit = r
    return hit


def open_requests_by_prefix(store: Store, prefix: str, rehearsal: bool) -> list[dict]:
    """Registrations whose digest starts with the prefix, one per digest."""
                  rehearsal=rehearsal)
        row = audit(store, "request.registered", actor, env_mod.short(d),
                    {"digest": d, "short": env_mod.short(d), "target_ref": envelope["target_ref"],
                     "gate": envelope["gate"], "action": envelope["action"], "envelope": envelope,
                     "supersedes_digest": superseded}, rehearsal=rehearsal)
        return row, True


def record_card(store: Store, digest: str, *, carrier: str, channel: str, ts: str, rehearsal: bool = False) -> dict:
    """The review card that humans reply to. One card per digest; a second card for another digest on the same
    thread is refused."""
    with store.writer_lock():
        for r in audit_rows(store, rehearsal, "card.posted"):
            c = r["detail"]
            if c["carrier"] == carrier and c["channel"] == channel and c["ts"] == ts and c["digest"] != digest:
                raise ValueError("this card thread already belongs to another digest")
        return audit(store, "card.posted", "gate", env_mod.short(digest),
                     {"digest": digest, "carrier": carrier, "channel": channel, "ts": ts}, rehearsal=rehearsal)


# ---- approvals ---------------------------------------------------------------------------------
def approval_rows(store: Store, rehearsal: bool) -> list[dict]:
    return store.read("approvals", rehearsal=rehearsal)


def current_approvals(store: Store, rehearsal: bool) -> list[dict]:
    return store.current("approvals", rehearsal=rehearsal)


def root_id(rows_by_id: dict[str, dict], row: dict) -> str:
    seen = set()
    while row.get("supersedes") and row["supersedes"] in rows_by_id and row["id"] not in seen:
        seen.add(row["id"])
        row = rows_by_id[row["supersedes"]]
    return row["id"]


def approvals_for_digest(store: Store, digest: str, rehearsal: bool) -> list[dict]:
    return [r for r in current_approvals(store, rehearsal) if r["digest"] == digest and r["decision"] == "approve"]


def has_audit_record(store: Store, apr_root: str, rehearsal: bool) -> bool:
    return any(r["detail"].get("approval_id") == apr_root for r in audit_rows(store, rehearsal, "approval.recorded"))


def _set_status(store: Store, row: dict, status: str, audit_action: str, why: str, *, rehearsal: bool,
                extra: dict | None = None) -> dict:
    changes = {"status": status}
    if extra:
        changes.update(extra)
    res = store.correct("approvals", row["id"], changes, rehearsal=rehearsal,
                        idempotency_key=f"{status}:{row['id']}")
    audit(store, audit_action, "gate", env_mod.short(row["digest"]),
          {"approval_id": row["id"], "new_row": res.row["id"], "reason": why}, rehearsal=rehearsal,
          key=f"aud:{status}:{row['id']}")
    return res.row


def void_approvals(store: Store, digest: str, *, reason: str, rehearsal: bool) -> list[str]:
    out = []
    with store.writer_lock():
        for r in approvals_for_digest(store, digest, rehearsal):
            if r.get("status") == "active":
                _set_status(store, r, "void", "approval.voided", reason, rehearsal=rehearsal)
def verify_row(root: Path, row: dict, reader: Reader | None, people: dict | None = None) -> tuple[bool, str]:
    """Re-verify one `recorded` row against Slack and the current bytes. Fails closed."""
    from gate import carriers, identity
    spec = next((r for r in RECORDS if r["id"] == row.get("id")), None)
    if spec is None:
        return False, "no such record id in this verifier"
    try:
        people = people or _people(root)
    except Exception as exc:
        return False, f"people.json unreadable: {exc}"
    digest = digest_for(root, spec)
    if row.get("digest") != digest:
        return False, f"the bound files changed since the record (recorded {row.get('digest')}, now {digest})"
    ev = row.get("evidence") or {}
    person = row.get("person")
    if person not in spec["who"]:
        return False, f"{person!r} may not make this record (allowed: {spec['who']})"
    ok, why = carriers.verify_slack_evidence(people, dict(ev, expect={"short": digest}), reader=reader)
    if not ok:
        return False, why
    me = identity.person_by_slack(people, str(ev.get("user")))
    if me is None or me["id"] != person:
        return False, "the message author is not the recorded person"
    return True, "re-verified on Slack"


def status(root: Path, reader: Reader | None = None, *, offline: bool = False) -> dict[str, dict]:
    """id -> {state: recorded|outstanding|unverified|invalid, reason, digest}. `offline` skips Slack (tests, no network)."""
    root = Path(root)
    log = read_log(root)
    out: dict[str, dict] = {}
    for spec in RECORDS:
        digest = digest_for(root, spec)
        rows = [r for r in log if r.get("kind") == "recorded" and r.get("id") == spec["id"]]
        if not rows:
            out[spec["id"]] = {"state": "outstanding", "reason": "no recorded decision", "digest": digest}
            continue
        row = rows[-1]
        if offline:
            out[spec["id"]] = {"state": "unverified", "reason": "offline: not re-read from Slack", "digest": digest}
            continue
        ok, why = verify_row(root, row, reader)
        if ok:
            out[spec["id"]] = {"state": "recorded", "reason": why, "digest": digest, "person": row.get("person")}
        else:
            state = "unverified" if "could not read" in why else "invalid"
            out[spec["id"]] = {"state": state, "reason": why, "digest": digest}
    return out


def record(root: Path, rec_id: str, *, channel: str, thread_ts: str, ts: str, reader: Reader | None = None) -> dict:
    """Write a `recorded` row from a human reply already in the thread. Raises ValueError with the reason otherwise."""
    from gate import carriers, identity
    root = Path(root)
    spec = next((r for r in RECORDS if r["id"] == rec_id), None)
    if spec is None:
        raise ValueError(f"unknown record id {rec_id}")
    people = _people(root)
    reader = reader or carriers.slack_replies
    msgs = reader(channel, thread_ts)
    msg = next((m for m in msgs if str(m.get("ts")) == str(ts)), None)
    if msg is None:
        raise ValueError("that message is not in the thread")
    author = identity.classify(people, "slack_thread", msg)
    if not author.ok:
        raise ValueError(f"refused: {author.reason}")
    if author.person not in spec["who"]:
        raise ValueError(f"refused: {author.person} may not make {rec_id} (allowed: {spec['who']})")
    digest = digest_for(root, spec)
    parsed = identity.parse_decision(msg.get("text"))
    if parsed != ("approve", digest):
        if only is None:
            cleared = clear_outputs(root)
        P["checks"].mkdir(parents=True, exist_ok=True)
        shared.cleared = cleared                                   # type: ignore[attr-defined]
        shared.started = started                                   # type: ignore[attr-defined]
        shared.rows = rows                                         # type: ignore[attr-defined]
        shared.core = core                                         # type: ignore[attr-defined]
        shared.dec = decisions.refresh(root, reader=reader, offline=offline)   # type: ignore[attr-defined]
        shared.reader = reader                                     # type: ignore[attr-defined]
        pre = ctxmod.Ctx(shared, "_pre")
        if only is None and rebuild_db:
            db = pre.sh([str(root / "bin" / "engine"), "--root", str(root), "db", "rebuild"], timeout=600, cache=True)
            shared.db_rebuild = {"rc": db.rc, "tail": db.out[-300:]}   # type: ignore[attr-defined]
        if index and only is None:
            from . import index as idx
            idx.build(root, phase=1)
        for pipe, sub in (SLOW if only is None else ()):
            pre.prefetch([str(root / "bin" / "engine"), "--root", str(root), pipe, sub], timeout=900)
        recs: dict[str, dict] = {}
        shared.results = recs
        for row in order(rows, only):
            say(f"  {row.id:<4} ...")
            rec = run_check(shared, row, core_ok=core.ok, core_reason=core.reason, started=started)
            recs[row.id] = rec
            say(f"  {row.id:<4} {rec['status']:<7} {rec['points'] if row.kind == 'row' else ''}{'' if row.kind == 'row' else ('green' if rec['passed'] else 'red')}  {str(rec.get('observed'))[:110]}")
        frows = findings.read(root)
        fsum = findings.summary(frows)
        totals = score(rows, recs, fsum)
        finished = utc()
        doc = {"schema": "score-v1", "run_id": run_id, "acceptance": ACCEPT, "root": str(root), "started_at": started,
               "finished_at": finished, "rubric_sha256": sha256_file(root / "01-plan" / "RUBRIC.md"),
               "core_gate": {"ok": core.ok, "reason": core.reason}, "cleared_before_run": len(cleared),
               "partial_run": only is not None, "totals": totals, "findings": fsum,
               "decisions": {k: v["state"] for k, v in shared.dec.items()},
               "rows": [{"id": r.id, "weight": r.weight, "kind": r.kind, "judge": r.judge, "status": recs[r.id]["status"],
                         "points": recs[r.id]["points"], "passed": recs[r.id]["passed"], "record": f"08-audit/{ACCEPT}/checks/{r.id}.json",
                         "record_sha256": sha256_file(P["checks"] / f"{r.id}.json")} for r in rows if r.id in recs]}
        if write and only is None:
            atomic_write_json(P["score"], doc)
            atomic_write_bytes(P["scorecard"], scorecard_md(doc, rows, recs).encode("utf-8"))
            if index:
                from . import index as idx
                chk = idx.build(root, phase=2)
                doc["index"] = chk
                atomic_write_json(P["score"], doc)
        return doc, (0 if totals["pass"] else 1)
    finally:
        shared.close()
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

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 /Users/zero-suminc./.local/share/mise/installs/python/3.12.13/bin/python3 -B -c '
import importlib.util, sys, json
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0, str(Path(\"03-pipelines\").resolve()))
from verify import checklib
from verify.ctx import Ctx, Shared
from gate import ledger
def load(rid):
    s = importlib.util.spec_from_file_location(rid, f\"08-audit/checks/{rid}.py\")
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m
class B3Ctx(Ctx):
    def jsonl(self, rel):
        return [{\"decision\":\"approve\",\"carrier\":\"slack_thread\"}]
shared = Shared(Path.cwd(), \"read-only-review\")
with patch.object(checklib, \"pytest_part\", return_value=(\"suite-result-assumed-green\", True, \"isolate human predicate\")):
    result = load(\"B3\").run(B3Ctx(shared, \"B3\"))
print(\"B3 row having ONLY decision and carrier:\", json.dumps({\"passed\":result[\"passed\"], \"waiting\":result.get(\"waiting_on_person\",False)}))
shared.close()
class B4Ctx(Ctx):
    def text(self, rel, default=\"\"):
        text = super().text(rel, default)
        if rel.endswith(\"gate/identity.py\"):
            text = text.replace('\\''\"approval_ttl_hours\", 72'\\'', \"'\\''approval_ttl_hours'\\'', 72\")
        return text
shared = Shared(Path.cwd(), \"read-only-review\")
with patch.object(checklib, \"pytest_part\", return_value=(\"suite-result-assumed-green\", True, \"isolate source predicate\")):
    result = load(\"B4\").run(B4Ctx(shared, \"B4\"))
print(\"B4 semantically identical single-quote change:\", json.dumps({\"passed\":result[\"passed\"], \"failed_parts\":[p[\"name\"] for p in result[\"parts\"] if not p[\"ok\"]]}))
shared.close()
digest = \"d\"*64
expiry = \"2026-12-01T00:00:00Z\"
base = {\"id\":\"apr1\",\"digest\":digest,\"approver\":\"devin\",\"decision\":\"approve\",\"status\":\"active\",\"expires_at\":expiry}
used = dict(base,id=\"apr2\",supersedes=\"apr1\",status=\"consumed\")
audits = [
 {\"id\":\"a1\",\"action\":\"request.registered\",\"actor\":\"gate\",\"detail\":{\"digest\":digest}},
 {\"id\":\"a2\",\"action\":\"approval.recorded\",\"actor\":\"devin\",\"detail\":{\"approval_id\":\"apr1\",\"digest\":digest,\"verb\":\"approve\",\"expires_at\":expiry}},
 {\"id\":\"a3\",\"action\":\"approval.consumed\",\"actor\":\"gate\",\"detail\":{\"approval_id\":\"apr1\",\"new_row\":\"apr2\"}},
 {\"id\":\"a4\",\"action\":\"handoff.receipt\",\"actor\":\"gate\",\"detail\":{\"approval_id\":\"apr1\",\"digest\":digest}},
]
class Store:
    def __init__(self, approvals): self.approvals = approvals
    def read(self, table, **kw): return audits if table==\"audit\" else self.approvals
print(\"B5 cross_check valid consumed flow:\", ledger.cross_check(Store([base,used])))
print(\"B5 cross_check copy only audit.jsonl:\", ledger.cross_check(Store([])))
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
B3 row having ONLY decision and carrier: {"passed": true, "waiting": false}
B4 semantically identical single-quote change: {"passed": false, "failed_parts": ["the default approval life is 72 hours (people.json policy and the gate default)"]}
B5 cross_check valid consumed flow: []
B5 cross_check copy only audit.jsonl: ['audit row a4 (handoff.receipt): approval apr1 is not consumed in approvals']

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 03-pipelines/gate/core.py | head -225; nl -ba 03-pipelines/gate/sinks.py | sed -n '110,230p'; uv cache dir" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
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
/Users/zero-suminc./.cache/uv

codex
The isolated probes confirmed that B3 can pass on a two-field approval row, B4 rejects a behaviorally identical default expression, and B5’s incomplete copy fails after a valid consumed approval. The sandbox blocks temporary files, so these probes used in-memory inputs; I haven’t run the full pytest suites.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 /Users/zero-suminc./.local/share/mise/installs/python/3.12.13/bin/python3 -B -c '
import ast, importlib.util, json, sys, io, unittest
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0, str(Path(\"03-pipelines\").resolve()))
from gate import identity
def load(name, rel):
    spec = importlib.util.spec_from_file_location(name, rel)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod
m = load(\"b3carrier\", \"08-audit/gate-tests/b3/test_b3_carrier_result.py\")
m.CarrierResult.res = json.loads(Path(\"08-audit/gate-tests/carrier.json\").read_text())
m.CarrierResult.people = identity.load()
m.CarrierResult.res[\"carriers\"][\"slack_thread\"] = \"closed\"
m.CarrierResult.people[\"carriers\"][\"slack_thread\"][\"enabled\"] = False
case = m.CarrierResult(\"test_people_json_matches_the_finding\")
try:
    case.test_people_json_matches_the_finding()
    print(\"B3 all carriers safely closed: passes\")
except AssertionError as e:
    print(\"B3 all carriers safely closed:\", type(e).__name__, str(e))
src = Path(\"08-audit/gate-tests/b2/test_b2_digest_binding.py\").read_text()
tree = ast.parse(src)
tests = [x.name for x in ast.walk(tree) if isinstance(x, ast.FunctionDef) and x.name.startswith(\"test_\")]
calls = [x for x in ast.walk(tree) if isinstance(x, ast.Call)]
print(\"B2 test methods:\", len(tests))
print(\"B2 consume=True calls:\", sum(any(k.arg==\"consume\" and isinstance(k.value,ast.Constant) and k.value.value is True for k in x.keywords) for x in calls))
print(\"B2 tests naming duplicate, repeated use, or consumption:\", [x for x in tests if any(y in x for y in (\"duplicate\", \"second_use\", \"consume\", \"replay\"))])
rows = [json.loads(x) for x in Path(\"data/audit.jsonl\").read_text().splitlines()]
k = len(rows)//2
rows[k][\"actor\"] = \"planted-edit\"
before = dict(rows[k])
rows[k][\"actor\"] = \"planted-edit\"
print(\"B5 planted edit with existing actor=planted-edit changes content:\", before "'!= rows[k])
b1 = Path("08-audit/gate-tests/b1/test_b1_no_publish.py").read_text()
print("B1 real CLI probe relevant lines:")
print("'"\\n\".join(b1.splitlines()[77:84]))
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
B3 all carriers safely closed: AssertionError False is not true
B2 test methods: 18
B2 consume=True calls: 0
B2 tests naming duplicate, repeated use, or consumption: []
B5 planted edit with existing actor=planted-edit changes content: False
B1 real CLI probe relevant lines:
    def test_the_cli_refuses_post_and_approve_write(self):
        import subprocess
        for argv in (["post"], ["approve", "write"], ["publish"]):
            p = subprocess.run([sys.executable, str(ENGINE / "bin" / "engine.py"), *argv], capture_output=True, text=True,
                               timeout=60, stdin=subprocess.DEVNULL)
            self.assertNotEqual(p.returncode, 0, argv)
            self.assertIn("invalid choice", p.stderr, argv)

codex
I’ve finished the code review. The findings cover false scores, missing negative-test coverage, and commands that are not confined to temporary roots. I’m hashing the five files now.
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
/bin/zsh -lc 'shasum -a 256 08-audit/checks/B5.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'shasum -a 256 08-audit/checks/B2.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'shasum -a 256 08-audit/checks/B1.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'shasum -a 256 08-audit/checks/B3.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'shasum -a 256 08-audit/checks/B4.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
f2654f27692b4d2d2ed2a9eefda951e4ee734fb16212a3a0bfa3193bfa7744f5  08-audit/checks/B5.py

 succeeded in 0ms:
301e629b87557d97956d111e945a5865002b7e0c137ad0e2f33be9e9a29ab916  08-audit/checks/B2.py

 succeeded in 0ms:
73adfb8c6a2dcb1da629929c7c06327f3498e216f2c89432a341f3ed42a101f1  08-audit/checks/B1.py

 succeeded in 0ms:
e919a290a48d1ad93385425691ed1533af8f36075f77ffeed6564999d30a2389  08-audit/checks/B3.py

 succeeded in 0ms:
26d774531c7187b552c2a341340bcae91817b6b0b6bbbc0c8eb4e3d158245d8b  08-audit/checks/B4.py

codex
- BLOCK [08-audit/checks/B3.py:17]: Any row containing only `{"decision":"approve","carrier":"slack_thread"}` removes the pending requirement and lets B3 pass, without an allowlisted author, Slack evidence, or Day 1 byte binding. Fix: Keep the HUMAN result waiting and independently verify any approval evidence against the current acceptance pack.
- BLOCK [08-audit/checks/B5.py:19]: Copying only audit.jsonl makes the clean-copy verification fail when a valid chain contains a receipt backed by a consumed approval, because the copied root lacks approvals.jsonl. Fix: Copy the corresponding approval records before verifying the temporary root.
- BLOCK [08-audit/checks/B4.py:14]: A behaviorally identical implementation using single quotes around `approval_ttl_hours` fails the source substring test despite retaining the correct 72-hour default. Fix: Verify the default through execution rather than exact source spelling.
- BLOCK [08-audit/checks/B3.py:6]: The invoked carrier tests require Slack open and Plane closed, so correctly closing all unavailable carriers produces a failure instead of the required waiting result. Fix: Test refusal behavior according to current carrier availability and return waiting when no carrier works.
- BLOCK [08-audit/checks/B5.py:25]: If the selected row already has actor `planted-edit`, the planted mutation changes nothing and a correct verifier makes B5 fail. Fix: Choose a guaranteed different value and assert that the serialized bytes changed.
- WARN [08-audit/checks/B2.py:56]: The invoked B2 suite never consumes a valid approval or retries its use, so B2 can pass without proving the rubric’s duplicate-use refusal. Fix: Add a successful first use followed by a refused second use with no additional receipt.
- WARN [08-audit/checks/B3.py:11]: Carrier availability and bot refusal are accepted from saved carrier.json fields; stale results remain accepted after access or carrier behavior changes. Fix: Re-read the recorded probe through a read-only transport and reclassify its messages, otherwise return waiting.
- WARN [08-audit/checks/B1.py:58]: The invoked CLI test executes real `post`, `publish`, and `approve write` commands against the checkout; a regression adding an executable publishing command would be invoked without an inert transport or network blockade. Fix: Confine these negative probes to isolated roots with outbound transports blocked.
- WARN [08-audit/checks/B1.py:16]: B1–B5 invoke uv through the engine wrapper or pytest helper without temporary cache/install directories; a cold default environment writes outside the test roots into uv’s user directories. Fix: Redirect uv cache and Python installation paths into a dedicated temporary directory.

TOKEN 08-audit/checks/B1.py@73adfb8c6a2dcb1d
TOKEN 08-audit/checks/B2.py@301e629b87557d97
TOKEN 08-audit/checks/B3.py@e919a290a48d1ad9
TOKEN 08-audit/checks/B4.py@26d774531c7187b5
TOKEN 08-audit/checks/B5.py@f2654f27692b4d2d
VERDICT: FINDINGS
hook: Stop
hook: Stop Completed
tokens used
136,867
- BLOCK [08-audit/checks/B3.py:17]: Any row containing only `{"decision":"approve","carrier":"slack_thread"}` removes the pending requirement and lets B3 pass, without an allowlisted author, Slack evidence, or Day 1 byte binding. Fix: Keep the HUMAN result waiting and independently verify any approval evidence against the current acceptance pack.
- BLOCK [08-audit/checks/B5.py:19]: Copying only audit.jsonl makes the clean-copy verification fail when a valid chain contains a receipt backed by a consumed approval, because the copied root lacks approvals.jsonl. Fix: Copy the corresponding approval records before verifying the temporary root.
- BLOCK [08-audit/checks/B4.py:14]: A behaviorally identical implementation using single quotes around `approval_ttl_hours` fails the source substring test despite retaining the correct 72-hour default. Fix: Verify the default through execution rather than exact source spelling.
- BLOCK [08-audit/checks/B3.py:6]: The invoked carrier tests require Slack open and Plane closed, so correctly closing all unavailable carriers produces a failure instead of the required waiting result. Fix: Test refusal behavior according to current carrier availability and return waiting when no carrier works.
- BLOCK [08-audit/checks/B5.py:25]: If the selected row already has actor `planted-edit`, the planted mutation changes nothing and a correct verifier makes B5 fail. Fix: Choose a guaranteed different value and assert that the serialized bytes changed.
- WARN [08-audit/checks/B2.py:56]: The invoked B2 suite never consumes a valid approval or retries its use, so B2 can pass without proving the rubric’s duplicate-use refusal. Fix: Add a successful first use followed by a refused second use with no additional receipt.
- WARN [08-audit/checks/B3.py:11]: Carrier availability and bot refusal are accepted from saved carrier.json fields; stale results remain accepted after access or carrier behavior changes. Fix: Re-read the recorded probe through a read-only transport and reclassify its messages, otherwise return waiting.
- WARN [08-audit/checks/B1.py:58]: The invoked CLI test executes real `post`, `publish`, and `approve write` commands against the checkout; a regression adding an executable publishing command would be invoked without an inert transport or network blockade. Fix: Confine these negative probes to isolated roots with outbound transports blocked.
- WARN [08-audit/checks/B1.py:16]: B1–B5 invoke uv through the engine wrapper or pytest helper without temporary cache/install directories; a cold default environment writes outside the test roots into uv’s user directories. Fix: Redirect uv cache and Python installation paths into a dedicated temporary directory.

TOKEN 08-audit/checks/B1.py@73adfb8c6a2dcb1d
TOKEN 08-audit/checks/B2.py@301e629b87557d97
TOKEN 08-audit/checks/B3.py@e919a290a48d1ad9
TOKEN 08-audit/checks/B4.py@26d774531c7187b5
TOKEN 08-audit/checks/B5.py@f2654f27692b4d2d
VERDICT: FINDINGS

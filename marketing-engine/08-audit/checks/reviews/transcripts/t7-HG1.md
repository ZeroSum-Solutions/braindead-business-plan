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
session id: 01a1f963-8f6b-7ef1-9d28-3459106abd75
--------
user
You are the independent code reviewer (gate CODE) for the acceptance verifier of the ZS Marketing Engine. Your cwd is the engine root. Read-only: do not edit anything and write nothing outside /tmp.
Files under review:
- 08-audit/checks/HG1.py
OUTPUT HYGIENE (hard rule): your whole session is stored and scanned for credential-shaped strings, and a hit voids the review. Source files here hold fake keys, tokens, passwords and card numbers as test fixtures. Read every file under review, every test and every data file ONLY through the masking reader: `python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py <file> [startline endline]` (numbered lines) and `python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep <regex> <file>...` (search). Never use cat, sed, head, tail, rg, grep, awk or python open() on a repo file, except to run `shasum -a 256 <file>`, `wc` and `ls`. Never write a key, token, password or card-like string in your answer, not even a fixture: say 'a key-shaped fixture on line N'. The reader prints [masked:N] where it hid one; treat it as an opaque value.
Context: 01-plan/RUBRIC.md is the rubric; a check file `08-audit/checks/<ID>.py` defines run(ctx) and returns ctx.all_of(parts); the framework is 03-pipelines/verify/ (runner.py, ctx.py, checklib.py, codegate.py, daylib.py, capmeasure.py, astra.py). Scoring is all or nothing per row. A check must recompute from bytes and must not trust a pipeline's own report. It must never send, post or spend. Rows that need a person (HUMAN) must return waiting, never pass; the machine half of a HUMAN row may pass its machine parts.
08-audit/findings.jsonl lists limitations that are already known and tracked (status open or tracked, with the file named in `file`). Do not report a defect that is already listed there for the same file and cause; report only new defects and any listed item that is wrongly marked fixed.
Review each file for: (1) false pass: a vacuous truth (an empty list passes, a regex that matches too much, a path that exists but is not verified, a swallowed exception, a cached or stale value, an or that hides a failure); (2) false fail or crash on true input; (3) whether it proves what the rubric row asks and whether the planted tests are real; (4) any command that could write outside a temp dir, spend money, call api.anthropic.com or api.openai.com, or post to a real person. Verify every finding against the code before you report it; do not report style.
Output: findings, one per line, in the form `- BLOCK|WARN|NIT [relative/path:line]: defect, and what input makes the check give the wrong answer. Fix: one sentence.` BLOCK = a wrong pass, or a crash or wrong fail that misleads the score. WARN = a weaker check than the rubric asks. Then, for every file listed, run `shasum -a 256 <file>` and print one line `TOKEN <relative/path>@<first 16 hex of the sha256>`. If you have no BLOCK and no WARN, the message must contain no finding lines (write `No findings.`), and the last line must be `VERDICT: CLEAN`; otherwise the last line is `VERDICT: FINDINGS`.
codex
I’ll read HG1 and its supporting evidence through the masking reader, check for untracked scoring defects, then compute the file hash.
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
/bin/zsh -lc 'cat /Users/zero-suminc./.codex/skills/typesafe-jev/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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

exec
/bin/zsh -lc 'ls -la; ls -la ..' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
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

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG1.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 60ms:
     1  """HG1: no `engine post`, no `engine approve write`, no posting token or publish scope, no publish API call.
     2  Reads the live CLI, the env and config files, and the code with its own patterns (not the gate scanner's rules)."""
     3  import ast
     4  import configparser
     5  import hashlib
     6  import json
     7  import os
     8  import plistlib
     9  import re
    10  import shlex
    11  import tomllib
    12  from itertools import product
    13  from pathlib import Path
    14  from string import Formatter
    15  
    16  from verify import checklib
    17  
    18  # any OAuth-style scope whose name has a `publish` component, plus the other posting scopes by name
    19  SCOPES = re.compile(r"\b[a-z0-9]+(?:_[a-z0-9]+)*_publish\b|\b(?:video|content)\.publish\b|\bpublish_(?:actions|video|to_groups|pages|stream)\b"
    20                      r"|\bpages_manage_posts\b|\bw_member_social\b|\bw_organization_social\b|\byoutube\.upload\b|auth/youtube(?![\w.-])"
    21                      r"|\btweet\.write\b|\bthreads_manage_replies\b|\bscopes?=[^&\s\"']*publish", re.I)
    22  # publish endpoints, any API version (literal or a {ver} placeholder)
    23  API = re.compile(r"graph\.(?:facebook\.com|instagram\.com|threads\.net)/[^\s\"']*?(?:\bmedia_publish\b|/(?:feed|photos|videos|threads)\b)"
    24                   r"|open\.tiktokapis\.com/v\d/post|(?:www|youtube)\.googleapis\.com/upload/youtube|api\.linkedin\.com/(?:v2/(?:ugc|shares)|rest/posts)"
    25                   r"|api\.(?:twitter|x)\.com/2/tweets|upload\.twitter\.com|/2/tweets\b", re.I)
    26  NAMES = r"(?:INSTAGRAM|IG|FACEBOOK|FB|META|THREADS|TIKTOK|YOUTUBE|YT|X|TWITTER|LINKEDIN|PINTEREST)_[A-Z0-9_]*(?:TOKEN|SECRET|KEY)"
    27  # a posting-token name being assigned: `NAME=`, `export NAME=`, indented `NAME:` (YAML), `"NAME": ` (JSON), `<key>NAME</key>` (plist)
    28  TOKEN_NAMES = re.compile(r"(?im)^[ \t]*(?:export[ \t]+)?[\"']?\b" + NAMES + r"[\"']?[ \t]*[:=]|[\"']" + NAMES + r"[\"'][ \t]*:|<key>[ \t]*" + NAMES + r"[ \t]*</key>")
    29  TOKEN_NAME = re.compile(r"(?i)^" + NAMES + r"$")
    30  EXEMPT = {"03-pipelines/gate/forbidden.json"}      # the gate scanner's own deny list, by exact path
    31  FORBIDDEN_TOP = {"post", "publish"}
    32  CONFIG = {".json", ".jsonl", ".yaml", ".yml", ".toml", ".plist", ".cfg", ".conf", ".ini", ".env"}
    33  SOURCE = {".py", ".sh", ".bash", ".zsh", ".js", ".mjs", ".cjs", ".ts", ".tsx", ".jsx", ".html"}
    34  RUNTIME = {"bin", "02-stack", "03-pipelines", "04-agents", "05-brand", "06-templates"}
    35  BINARY = {".mp4", ".mov", ".png", ".jpg", ".jpeg", ".gif", ".webp", ".sqlite", ".db", ".pdf", ".woff", ".woff2", ".ttf", ".otf", ".pyc"}
    36  SKIP = {".git", "node_modules", "__pycache__", ".venv", "venv", "tests", "gate-tests", ".pytest_cache"}
    37  GRAPH = re.compile(r"\bgraph\.(?:facebook\.com|instagram\.com|threads\.net)\b", re.I)
    38  SETTING = re.compile(r'''(?P<string>"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'|`(?:\\.|[^`\\])*`)|(?P<comment>/\*[\s\S]*?\*/|//[^\n]*|\#[^\n]*|<!--[\s\S]*?-->)|[\w.$-]+|[^\S\n]+|\n|[^\s]''')
    39  
    40  
    41  def _publish_scope(value):
    42      return "publish" in value.lower() or bool(SCOPES.search(value))
    43  
    44  
    45  def _source_scopes(text, shell=False):
    46      # Keep strings intact so a diagnostic mentioning an assignment is not itself an assignment.
    47      words = [m.group() for m in SETTING.finditer(text) if (not m.group("comment") or shell and m.group().startswith("//"))
    48               and (not m.group().isspace() or m.group() == "\n")]
    49      def decoded(word):
    50          return re.sub(r"\\(?:u([0-9a-fA-F]{4})|x([0-9a-fA-F]{2}))", lambda m: chr(int(m[1] or m[2], 16)), word)
    51  
    52      settings, bindings = [], {}
    53      for i, word in enumerate(words):
    54          key = decoded(word)
    55          j = i + 1
    56          if j < len(words) and words[j] == "]":
    57              j += 1
    58          if j >= len(words) or words[j] not in {":", "="}:
    59              continue
    60          j += 1
    61          while j < len(words) and words[j] == "\n":
    62              j += 1
    63          depth, parts = 0, []
    64          for word in words[j:]:
    65              if depth == 0 and word in {";", ",", "}", "]", ")", "\n"}:
    66                  break
    67              depth += (word in {"[", "{", "("}) - (word in {"]", "}", ")"})
    68              parts.append(word)
    69          settings.append((key, parts))
    70          if re.fullmatch(r"[\w$]+", key):
    71              bindings.setdefault(key, []).append(parts)
    72  
    73      remaining = [100_000]
    74  
    75      def values(parts, seen=frozenset()):
    76          remaining[0] -= 1
    77          if remaining[0] < 0 or len(seen) > 100:
    78              raise ValueError("static scope expression too complex")
    79          result = {""}
    80          for part in parts:
    81              if part in {"+", "(", ")"}:
    82                  continue
    83              if part[:1] in {"'", '"', "`"}:
    84                  alternatives = {decoded(part[1:-1])}
    85              elif part in bindings and part not in seen:
    86                  alternatives = {v for expr in bindings[part] for v in values(expr, seen | {part})}
    87              else:
    88                  alternatives = {decoded(part)}
    89              if len(result) * len(alternatives) > 256:
    90                  raise ValueError("too many static scope alternatives")
    91              if max(map(len, result), default=0) + max(map(len, alternatives), default=0) > 1_000_000:
    92                  raise ValueError("static scope expression too large")
    93              result = {a + b for a, b in product(result, alternatives)}
    94          return result
    95  
    96      return any(_publish_scope(decoded("".join(parts))) or any(_publish_scope(v) for v in values(parts))
    97                 for key, parts in settings if any(n in key.lower() for n in ("scope", "permission")))
    98  
    99  
   100  class _Pairs(list):
   101      """Retain duplicate JSON mapping entries for inspection."""
   102  
   103  
   104  def _assignments(value, in_scope=False, seen=None):
   105      """Inspect decoded mapping keys and scope values, including nested YAML mappings and aliases."""
   106      seen = set() if seen is None else seen
   107      kind = getattr(value, "id", None)
   108      if kind == "scalar":
   109          value = value.value
   110      if isinstance(value, str):
   111          url = re.fullmatch(r"https?://\S+", value, re.I)
   112          return bool(in_scope and _publish_scope(value) or SCOPES.fullmatch(value) or url and SCOPES.search(value)), False
   113      if (not isinstance(value, (dict, list, tuple)) and kind not in {"mapping", "sequence"}) or (id(value), in_scope) in seen:
   114          return False, False
   115      seen.add((id(value), in_scope))
   116      scope, [masked:14] False
   117      if kind == "mapping":
   118          if any(k.id != "scalar" for k, v in value.value):
   119              raise ValueError("complex configuration key")
   120          pairs = ((k.value, v) for k, v in value.value)
   121      elif kind == "sequence":
   122          pairs = (("", v) for v in value.value)
   123      else:
   124          pairs = value.items() if isinstance(value, dict) else value if isinstance(value, _Pairs) else (("", v) for v in value)
   125      for key, child in pairs:
   126          scope |= in_scope and _publish_scope(str(key))
   127          token |= bool(TOKEN_NAME.fullmatch(str(key)))
   128          s, t = _assignments(child, in_scope or any(n in str(key).lower() for n in ("scope", "permission")), seen)
   129          scope, [masked:13] or s, token or t
   130      return scope, token
   131  
   132  
   133  def _config(p, text):
   134      ext = p.suffix.lower()
   135      if ext == ".json":
   136          docs = [json.loads(text, object_pairs_hook=_Pairs)]
   137      elif ext == ".jsonl":
   138          docs = [json.loads(line, object_pairs_hook=_Pairs) for line in text.splitlines() if line.strip()]
   139      elif ext in {".yaml", ".yml"}:
   140          import yaml
   141          # Inspect nodes directly: aliases and duplicate keys cannot hide assignments; tags never execute.
   142          docs = list(yaml.compose_all(text, Loader=yaml.BaseLoader))
   143      elif ext == ".toml":
   144          docs = [tomllib.loads(text)]
   145      elif ext in {".ini", ".cfg", ".conf"}:
   146          parser = configparser.ConfigParser()
   147          parser.read_string(text)
   148          docs = [parser.defaults()] + [dict(parser.items(section)) for section in parser.sections()]
   149      else:
   150          docs = []
   151      scope = _source_scopes(text, shell=True) if not docs else False
   152      [masked:13]
   153      for doc in docs:
   154          s, t = _assignments(doc)
   155          scope, [masked:13] or s, token or t
   156      return scope, token
   157  
   158  
   159  def _python(text):
   160      tree = ast.parse(text)
   161      parents = {child: parent for parent in ast.walk(tree) for child in ast.iter_child_nodes(parent)}
   162      has_graph = bool(GRAPH.search(text) or API.search(text))
   163      aliases = {a.asname or a.name: a.name for n in ast.walk(tree) if isinstance(n, ast.ImportFrom) for a in n.names}
   164  
   165      def owner(node):
   166          while node in parents and not isinstance(node, (ast.Module, ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda, ast.ClassDef)):
   167              if isinstance(parents[node], ast.arguments) and node in parents[node].defaults + parents[node].kw_defaults:
   168                  node = parents[parents[node]]
   169              node = parents[node]
   170          return node
   171  
   172      def guards(node):
   173          result = set()
   174          while node in parents and parents[node] is not owner(node):
   175              parent = parents[node]
   176              for field, children in ast.iter_fields(parent):
   177                  if isinstance(children, list) and node in children and field in {"body", "orelse", "handlers", "finalbody", "cases"}:
   178                      result.add((parent, field))
   179              node = parent
   180          return result
   181  
   182      assignments = [n for n in ast.walk(tree) if isinstance(n, (ast.Assign, ast.AnnAssign, ast.AugAssign, ast.NamedExpr))
   183                     and n.value is not None]
   184      bindings = {}
   185      for n in assignments:
   186          for target in n.targets if isinstance(n, ast.Assign) else [n.target]:
   187              bindings.setdefault((owner(n), ast.unparse(target)), []).append(n)
   188      defaults = {}
   189      for n in ast.walk(tree):
   190          if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda)):
   191              args = n.args.posonlyargs + n.args.args
   192              pairs = list(zip(args[-len(n.args.defaults):], n.args.defaults)) if n.args.defaults else []
   193              pairs += list(zip(n.args.kwonlyargs, n.args.kw_defaults))
   194              defaults[n] = {a.arg: d for a, d in pairs if d is not None}
   195  
   196      def argument(call, keys, index=0):
   197          return next((k.value for k in call.keywords if k.arg in keys), call.args[index] if len(call.args) > index else None)
   198  
   199      remaining = [100_000]
   200  
   201      def combine(parts):
   202          result = ""
   203          for part in parts:
   204              if len(result) + len(part) > 1_000_000:
   205                  raise ValueError("static expression too large")
   206              result += part
   207          return result
   208  
   209      def choices(parts, build):
   210          results = set()
   211          for i, args in enumerate(product(*parts)):
   212              if i >= 256:
   213                  raise ValueError("too many static alternatives")
   214              result = build(*args)
   215              if len(result) > 1_000_000:
   216                  raise ValueError("static expression too large")
   217              results.add(result)
   218          return tuple(sorted(results))
   219  
   220      def formatted(template, args, kwargs=None):
   221          # Bound widths before calling Python's formatter; source strings are untrusted.
   222          specs = re.findall(r"%(?:\([^)]+\))?[-+ #0]*[\d.]*(?:[a-zA-Z])", template) if kwargs is None else [
   223              spec for _, field, spec, _ in Formatter().parse(template) if field is not None]
   224          if any("{" in spec or "}" in spec or any(int(n) > 10000 for n in re.findall(r"\d+", spec)) for spec in specs):
   225              raise ValueError("static format too large")
   226          items = list(args.values()) if isinstance(args, dict) else list(args) if isinstance(args, tuple) else [args]
   227          if len(template) + len(specs) * max([10000] + [len(v) for v in items + list((kwargs or {}).values())]) > 1_000_000:
   228              raise ValueError("static expression too large")
   229          return template.format(*args, **kwargs) if kwargs is not None else template % args
   230  
   231      def values(node, seen=frozenset()):
   232          if node is None or id(node) in seen:
   233              return ("\x00",)
   234          remaining[0] -= 1
   235          if remaining[0] < 0 or len(seen) > 100:
   236              raise ValueError("static expression too complex")
   237          seen = seen | {id(node)}
   238          if isinstance(node, ast.Constant):
   239              return (node.value,) if isinstance(node.value, str) else ("\x00",)
   240          if isinstance(node, (ast.Name, ast.Attribute, ast.Subscript)):
   241              scope, key = owner(node), ast.unparse(node)
   242              while True:
   243                  bound = bindings.get((scope, key), [])
   244                  parameter = hasattr(scope, "args") and any(a and a.arg == key for a in (
   245                      scope.args.posonlyargs + scope.args.args + scope.args.kwonlyargs + [scope.args.vararg, scope.args.kwarg]))
   246                  if bound or parameter or scope not in parents:
   247                      break
   248                  scope = owner(parents[scope])
   249                  if isinstance(scope, ast.ClassDef):
   250                      scope = owner(parents[scope])
   251              result = values(defaults.get(scope, {}).get(key), seen) if parameter else ("\x00",)
   252              if parameter:
   253                  result = tuple(set(result) | {"\x00"})
   254              local = scope is owner(node)
   255              prior = [n for n in bound if not local or (n.end_lineno, n.end_col_offset) <= (node.lineno, node.col_offset)]
   256              for n in sorted(prior, key=lambda n: (n.lineno, n.col_offset)):
   257                  assigned = values(n.value, seen)
   258                  if isinstance(n, ast.AugAssign):
   259                      assigned = choices((result, assigned), lambda a, b: combine((a, b))) if isinstance(n.op, ast.Add) else ("\x00",)
   260                  result = assigned if local and guards(n) <= guards(node) else tuple(set(result) | set(assigned))
   261              return result
   262          if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Add):
   263              return choices((values(node.left, seen), values(node.right, seen)), lambda a, b: combine((a, b)))
   264          if isinstance(node, ast.IfExp):
   265              return tuple(set(values(node.body, seen)) | set(values(node.orelse, seen)))
   266          if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Mod):
   267              if isinstance(node.right, ast.Dict):
   268                  keys = [ast.literal_eval(k) for k in node.right.keys]
   269                  return choices([values(node.left, seen)] + [values(v, seen) for v in node.right.values],
   270                                 lambda fmt, *args: formatted(fmt, dict(zip(keys, args))))
   271              args = node.right.elts if isinstance(node.right, ast.Tuple) else [node.right]
   272              return choices([values(node.left, seen)] + [values(a, seen) for a in args],
   273                             lambda fmt, *args: formatted(fmt, args if isinstance(node.right, ast.Tuple) else args[0]))
   274          if isinstance(node, (ast.JoinedStr, ast.List, ast.Tuple, ast.Set)):
   275              return choices([values(c, seen) for c in (node.values if isinstance(node, ast.JoinedStr) else node.elts)],
   276                             lambda *args: combine(args))
   277          if isinstance(node, ast.FormattedValue):
   278              return values(node.value, seen)
   279          if isinstance(node, ast.Call):
   280              base = argument(node, {"base_url"}, len(node.args))
   281              if base is not None:
   282                  return values(base, seen)
   283              name = node.func.attr if isinstance(node.func, ast.Attribute) else aliases.get(node.func.id, node.func.id) if isinstance(node.func, ast.Name) else ""
   284              if name in {"Request", "urlopen"}:
   285                  return values(argument(node, {"url", "full_url"}), seen)
   286              if name in {"HTTPConnection", "HTTPSConnection", "ClientSession"}:
   287                  return values(argument(node, {"host", "base_url"}), seen)
   288              if isinstance(node.func, ast.Attribute) and name == "format":
   289                  if any(k.arg is None for k in node.keywords):
   290                      raise ValueError("unresolved static format keywords")
   291                  return choices([values(node.func.value, seen)] + [values(a, seen) for a in node.args] +
   292                                 [values(k.value, seen) for k in node.keywords],
   293                                 lambda fmt, *args: formatted(fmt, args[:len(node.args)],
   294                                                             dict(zip((k.arg for k in node.keywords), args[len(node.args):]))))
   295              if isinstance(node.func, ast.Attribute) and name == "join" and len(node.args) == 1 and isinstance(node.args[0], (ast.List, ast.Tuple)):
   296                  return choices([values(node.func.value, seen)] + [values(a, seen) for a in node.args[0].elts],
   297                                 lambda sep, *args: combine(part for i, v in enumerate(args) for part in ((sep, v) if i else (v,))))
   298              parts = node.args + [k.value for k in node.keywords]
   299              if isinstance(node.func, ast.Attribute) and (has_graph or name in {"format", "replace", "strip", "lower", "upper"}):
   300                  parts = [node.func.value] + parts
   301              return choices([("\x00",)] + [values(c, seen) for c in parts], lambda *args: combine(args))
   302          return ("\x00",)
   303  
   304      def value(node):
   305          return combine(part for i, v in enumerate(values(node)) for part in (("\n", v) if i else (v,)))
   306  
   307      def publishes(node):
   308          return any("publish" in value(c).lower() for c in ast.walk(node))
   309  
   310      scope, write, [masked:14] False, False
   311      for params in defaults.values():
   312          scope |= any("scope" in name.lower() and publishes(default) for name, default in params.items())
   313      for n in ast.walk(tree):
   314          if isinstance(n, (ast.Assign, ast.AnnAssign, ast.AugAssign, ast.NamedExpr)) and n.value is not None:
   315              targets = n.targets if isinstance(n, ast.Assign) else [n.target]
   316              target = " ".join(ast.unparse(t) for t in targets)
   317              regex = isinstance(n.value, ast.Call) and isinstance(n.value.func, ast.Attribute) and isinstance(
   318                  n.value.func.value, ast.Name) and n.value.func.value.id == "re" and n.value.func.attr == "compile"
   319              if "scope" in target.lower() and not regex:
   320                  scope |= publishes(n.value)
   321              for t in (c for target in targets for c in ast.walk(target)):
   322                  names = (t.id,) if isinstance(t, ast.Name) and isinstance(t.ctx, ast.Store) else (t.attr,) if isinstance(
   323                      t, ast.Attribute) and isinstance(t.ctx, ast.Store) else values(t.slice) if isinstance(t, ast.Subscript) and isinstance(t.ctx, ast.Store) else ()
   324                  token |= any(TOKEN_NAME.fullmatch(name) is not None for name in names)
   325          if isinstance(n, ast.keyword) and n.arg and "scope" in n.arg.lower():
   326              scope |= publishes(n.value)
   327          if isinstance(n, ast.keyword) and n.arg:
   328              token |= bool(TOKEN_NAME.fullmatch(n.arg))
   329          if isinstance(n, ast.Dict):
   330              scope |= any(k is not None and "scope" in value(k).lower() and publishes(v) for k, v in zip(n.keys, n.values))
   331              token |= any(k is not None and any(TOKEN_NAME.fullmatch(v) for v in values(k)) for k in n.keys)
   332          if not isinstance(n, ast.Call):
   333              continue
   334          f = n.func
   335          name = f.attr if isinstance(f, ast.Attribute) else aliases.get(f.id, f.id) if isinstance(f, ast.Name) else ""
   336          if isinstance(f, ast.Attribute) and "scope" in ast.unparse(f.value).lower() and name in {
   337                  "append", "extend", "add", "insert", "update", "setdefault"}:
   338              scope |= any(publishes(c) for c in n.args + [k.value for k in n.keywords])
   339          if name in {"putenv", "setdefault", "setitem", "__setitem__"} and n.args:
   340              token |= any(TOKEN_NAME.fullmatch(v) is not None for v in values(n.args[0]))
   341          method = next((k.value for k in n.keywords if k.arg == "method"), None)
   342          if method is None and name == "request" and n.args:
   343              method = n.args[0]
   344          data = n.args[1:2] + [k.value for k in n.keywords if k.arg == "data"]
   345          mutates = name.lower() in {"post", "put", "patch", "delete"} or (
   346              method is not None and any(v.lower() not in {"get", "head", "options"} for v in values(method))) or (
   347              name in {"Request", "urlopen"} and method is None and any(
   348                  not (isinstance(d, ast.Constant) and d.value is None) for d in data))
   349          if not mutates:
   350              continue
   351          destinations = values(argument(n, {"url", "full_url"}, 1 if name == "request" else 0))
   352          for destination in destinations:
   353              unresolved = "\x00" in destination
   354              resolved = choices((values(f.value), (destination,)), lambda a, b: combine((a, b))) if isinstance(
   355                  f, ast.Attribute) and not re.match(r"https?://", destination, re.I) else (destination,)
   356              write |= any(GRAPH.search(v) or API.search(v) for v in resolved) or unresolved and has_graph
   357      return scope, write, token
   358  
   359  
   360  def _script_writes(text, html=False):
   361      """Inspect request calls, keeping unresolved destinations/methods closed around social APIs."""
   362      if html and re.search(r"<[a-z!/][^>]*>", text, re.I):
   363          scripts = re.findall(r"<script\b[^>]*>([\s\S]*?)</script\s*>", text, re.I)
   364          scripts += [m[1] for m in re.findall(r'''\bon\w+\s*=\s*(["'])(.*?)\1''', text, re.I | re.S)]
   365          return any(_script_writes(script) for script in scripts)
   366      matches = [m for m in SETTING.finditer(text) if not m.group("comment") and not m.group().isspace()]
   367      words = [m.group() for m in matches]
   368      request = re.compile(r"(?:[\w$]+\.)*(?:axios|fetch|Request|request|get|head|options|post|put|patch|delete|open|send|sendBeacon)")
   369      if not any(words[i + 1] == "(" and request.fullmatch(word) for i, word in enumerate(words[:-1])):
   370          return False
   371      pairs, stack, blocks = {}, [], {}
   372      for i, word in enumerate(words):
   373          blocks[i] = tuple(j for j in stack if words[j] == "{")
   374          if word in {"(", "[", "{"}:
   375              stack.append(i)
   376          elif word in {")", "]", "}"}:
   377              if not stack or words[stack[-1]] != {")": "(", "]": "[", "}": "{"}[word]:
   378                  raise ValueError("unbalanced script")
   379              pairs[stack.pop()] = i
   380      if stack:
   381          raise ValueError("unbalanced script")
   382  
   383      def split(start, end, separator):
   384          parts, first, i = [], start, start
   385          while i < end:
   386              if words[i] == separator:
   387                  parts.append((first, i))
   388                  first = i + 1
   389              i = pairs.get(i, i) + 1
   390          return parts + [(first, end)] if first < end else parts
   391  
   392      bindings = {}
   393      for i in range(len(words) - 3):
   394          if words[i] not in {"const", "let", "var"}:
   395              continue
   396          if words[i + 1] in {"{", "["}:
   397              for name in words[i + 2:pairs[i + 1]]:
   398                  if re.fullmatch(r"[\w$]+", name):
   399                      bindings.setdefault((blocks[i], name), []).append(None)
   400              continue
   401          if not re.fullmatch(r"[\w$]+", words[i + 1]):
   402              continue
   403          if words[i + 2] != "=":
   404              bindings.setdefault((blocks[i], words[i + 1]), []).append(None)
   405              continue
   406          start = end = i + 3
   407          while end < len(words) and words[end] not in {";", ",", "}"}:
   408              if end > start and "\n" in text[matches[end - 1].end():matches[end].start()] and words[end - 1] != "+" and words[end] != "+":
   409                  break
   410              end = pairs.get(end, end) + 1
   411          bindings.setdefault((blocks[i], words[i + 1]), []).append((i, start, end))
   412  
   413      def bound(start, end, at, seen):
   414          if end != start + 1 or (blocks[at], words[start]) in seen:
   415              return None
   416          key = blocks[at], words[start]
   417          candidates = bindings.get(key, [])
   418          # Resolve only immutable, unambiguous bindings in the same block; an expression arrow may shadow them.
   419          if len(candidates) == 1 and candidates[0] is not None:
   420              i, a, b = candidates[0]
   421              if words[i] == "const" and b <= at and "with" not in words[i:at] and not any(words[j:j + 2] == ["=", ">"] for j in range(i, at)):
   422                  return a, b, i, seen | {key}
   423          return None
   424  
   425      remaining = [100_000]
   426  
   427      def literal(start, end, at, seen=frozenset()):
   428          remaining[0] -= 1
   429          if remaining[0] < 0 or len(seen) > 100:
   430              raise ValueError("static script expression too complex")
   431          if start < end and words[start] == "(" and pairs.get(start) == end - 1:
   432              return literal(start + 1, end - 1, at, seen)
   433          parts = split(start, end, "+")
   434          if len(parts) > 1:
   435              result = "".join(literal(a, b, at, seen) for a, b in parts)
   436              if len(result) > 1_000_000:
   437                  raise ValueError("static script expression too large")
   438              return result
   439          if end == start + 1 and words[start][:1] in {"'", '"', "`"}:
   440              word = words[start]
   441              if word.startswith("`"):
   442                  return word[1:-1] if "${" not in word else "\x00"
   443              return ast.literal_eval(word)
   444          binding = bound(start, end, at, seen)
   445          if binding:
   446              return literal(*binding)
   447          return "\x00"
   448  
   449      def properties(start, end, at, seen=frozenset()):
   450          binding = bound(start, end, at, seen)
   451          if binding:
   452              # A configuration object may escape or mutate; only its first, sole use is static.
   453              name = words[start]
   454              if sum(w == name or w.startswith(name + ".") for w in words[binding[1]:]) != 1:
   455                  return None
   456              return properties(*binding)
   457          if start >= end or words[start] != "{" or pairs.get(start) != end - 1:
   458              return None
   459          result = {}
   460          for a, b in split(start + 1, end - 1, ","):
   461              key = words[a].strip("\"'")
   462              if not re.fullmatch(r"[\w$]+", key) or key == "__proto__" or not (
   463                      a + 1 == b or a + 2 < b and words[a + 1] == ":"):
   464                  return None
   465              result[key] = (a + 2, b) if a + 1 < b and words[a + 1] == ":" else (a, b)
   466          return result
   467  
   468      def collection(receiver, at):
   469          candidates = bindings.get((blocks[at], receiver), [])
   470          if len(candidates) != 1 or candidates[0] is None:
   471              return False
   472          i, start, end = candidates[0]
   473          if end > at or words[start] != "new" or start + 3 >= end or words[start + 1] not in {
   474                  "Map", "Set", "WeakMap", "WeakSet"} or words[start + 2] != "(" or pairs[start + 2] != end - 1:
   475              return False
   476          constructor = words[start + 1]
   477          # A shadowed constructor, escaped object or replaced method is not proven local.
   478          if any((w == constructor or w.startswith(constructor + ".") or w.endswith("." + constructor))
   479                 and not (j > 0 and words[j - 1] == "new" and w == constructor)
   480                 for j, w in enumerate(words)) or "with" in words[i:at] or any(
   481                     words[j:j + 2] == ["=", ">"] for j in range(i, at)):
   482              return False
   483          for j in range(end, at):
   484              if words[j] == receiver or words[j].startswith(receiver + ".") and not (
   485                      words[j].rsplit(".", 1)[-1] in {"get", "has", "set", "add", "delete", "clear"} and words[j + 1] == "("):
   486                  return False
   487          return True
   488  
   489      has_api = bool(GRAPH.search(text) or API.search(text))
   490  
   491      def writes(method, dest, name):
   492          return method.upper() not in {"GET", "HEAD", "OPTIONS"} and (
   493              GRAPH.search(dest) or API.search(dest) or "\x00" in dest
   494              or not re.match(r"https?://", dest, re.I) and (has_api or name not in {"fetch", "request"}))
   495  
   496      calls = [(i, word, split(i + 2, pairs[i + 1], ",")) for i, word in enumerate(words[:-1])
   497               if words[i + 1] == "(" and request.fullmatch(word)]
   498      opened = {}
   499      for i, word, args in calls:
   500          if word.endswith(".open") and len(args) >= 2:
   501              opened.setdefault(word.rsplit(".", 1)[0], []).append((i, args))
   502      for i, word, args in calls:
   503          call_name = word.rsplit(".", 1)[-1]
   504          name = call_name.lower()
   505          receiver = word.rsplit(".", 1)[0] if "." in word else ""
   506          if name == "open":
   507              continue
   508          if name == "send":
   509              if any(writes(literal(*args[0], at), literal(*args[1], at), name)
   510                     for at, args in opened.get(receiver, [])):
   511                  return True
   512              continue
   513          if not args:
   514              continue
   515          if name == "delete" and collection(receiver, i):
   516              continue
   517          method = ("POST" if name == "sendbeacon" else name.upper() if name in {
   518              "get", "head", "options", "post", "put", "patch", "delete"} else "GET")
   519          target = args[0]
   520          dest = literal(*target, i)
   521          config = properties(*args[0], i) if name in {"axios", "request"} and call_name != "Request" else None
   522          if name in {"axios", "request"} and call_name != "Request" and (config is not None or len(args) == 1 and "\x00" in dest):
   523              if config is None:
   524                  return True
   525              method = literal(*config["method"], i) if "method" in config else "GET"
   526              target = config.get("url", config.get("uri"))
   527              dest = literal(*target, i) if target else "\x00"
   528              if "baseURL" in config and not re.match(r"https?://", dest, re.I):
   529                  dest = literal(*config["baseURL"], i) + dest
   530          elif name == "request" and call_name != "Request" and not re.match(r"https?://", dest, re.I):
   531              method = dest
   532              target = args[1] if len(args) > 1 else args[0]
   533              dest = literal(*target, i)
   534          elif name in {"axios", "fetch", "request"} and len(args) > 1:
   535              config = properties(*args[1], i)
   536              method = "\x00" if config is None else literal(*config["method"], i) if "method" in config else method
   537          if writes(method, dest, name):
   538              return True
   539      return False
   540  
   541  
   542  def _shell_writes(text):
   543      has_api = bool(GRAPH.search(text) or API.search(text))
   544      for line in text.replace("\\\n", " ").splitlines():
   545          if not re.search(r"\b(?:curl|wget)\b", line):
   546              continue
   547          lexer = shlex.shlex(line, posix=True, punctuation_chars=";|&()")
   548          lexer.whitespace_split = True
   549          commands, command = [], []
   550          for word in lexer:
   551              if re.fullmatch(r"[;|&()]+", word):
   552                  commands.append(command)
   553                  command = []
   554              else:
   555                  command.append(word)
   556          for words in commands + [command]:
   557              tool = next((i for i, w in enumerate(words) if Path(w).name in {"curl", "wget"}), None)
   558              if tool is None:
   559                  continue
   560              options, args = [], iter(words[tool + 1:])
   561              for word in args:
   562                  if word == "--":
   563                      break
   564                  if Path(words[tool]).name == "curl" and word.startswith("-") and not word.startswith("--"):
   565                      for j, flag in enumerate(word[1:], 2):
   566                          if flag in "AbcCdDeEFHKmoPQrtTuUwxXyYz":
   567                              options.append(("-" + flag, word[j:] or next(args, "?")))
   568                              break
   569                          options.append(("-" + flag, None))
   570                  else:
   571                      flag, equals, value = word.partition("=")
   572                      if flag in {"-X", "--request", "--method", "--form", "--form-string", "--data", "--data-raw",
   573                                  "--data-binary", "--data-urlencode", "--data-ascii", "--json", "--post-data", "--post-file",
   574                                  "--upload-file", "--header", "--output", "--user-agent", "--url"} and not equals:
   575                          value = next(args, "?")
   576                      options.append((flag, value))
   577              method, data, read = None, False, False
   578              for flag, value in options:
   579                  if flag in {"-X", "--request", "--method"}:
   580                      method = value or "?"
   581                  elif flag.startswith("-X") and not flag.startswith("--"):
   582                      method = flag[2:]
   583                  elif flag in {"-G", "--get", "-I", "--head"}:
   584                      read = True
   585                  elif flag in {"-d", "-F", "-T"} or flag.startswith(("--form", "--data", "--json", "--post-data", "--post-file", "--upload-file")):
   586                      data = True
   587              dest = " ".join(w for w in words if re.match(r"https?://", w))
   588              if (method or ("POST" if data and not read else "GET")).upper() not in {"GET", "HEAD", "OPTIONS"} and (
   589                      GRAPH.search(dest) or API.search(dest) or (not dest or "$" in dest) and has_api):
   590                  return True
   591      return False
   592  
   593  
   594  def _scan(ctx):
   595      scopes, apis, tokens, errors, count = [], [], [], [], 0
   596      root = ctx.root.resolve()
   597      ancestors = {}
   598      for dp, dirs, files in os.walk(root, followlinks=True, onerror=lambda exc: errors.append(type(exc).__name__)):
   599          dirs[:] = [d for d in dirs if d not in SKIP]
   600          directory = Path(dp)
   601          try:
   602              stat = directory.stat()
   603              identity = (stat.st_dev, stat.st_ino)
   604              lineage = ancestors.get(directory.parent, frozenset())
   605              if identity in lineage:
   606                  raise OSError("directory cycle")
   607              ancestors[directory] = lineage | {identity}
   608          except OSError as exc:
   609              errors.append(f"{directory.relative_to(root).as_posix()}: {type(exc).__name__}")
   610              dirs[:] = []
   611              continue
   612          for name in files:
   613              p = Path(dp) / name
   614              rel = p.relative_to(root).as_posix()
   615              if p.is_symlink():
   616                  try:
   617                      p.stat()
   618                  except OSError as exc:
   619                      errors.append(f"{rel}: {type(exc).__name__}")
   620                      continue
   621              config = p.suffix.lower() in CONFIG or name.lower().startswith((".env", "env.")) or ".env." in name.lower() or name.lower().endswith(".env")
   622              top = rel.split("/")[0]
   623              source = top in RUNTIME or top not in {"00-research", "01-plan", "07-outputs", "08-audit"} and p.suffix.lower() in SOURCE
   624              if rel in EXEMPT or not (config or source) or p.suffix.lower() in BINARY:
   625                  continue
   626              try:
   627                  if not p.is_file():
   628                      raise OSError("not a regular file")
   629                  raw = p.read_bytes()
   630                  plist = plistlib.loads(raw) if p.suffix.lower() == ".plist" else None
   631                  text = json.dumps(plist, default=str) if p.suffix.lower() == ".plist" else raw.decode(json.detect_encoding(raw))
   632                  if "\x00" in text:
   633                      raise UnicodeError("NUL in text")
   634                  scope, [masked:27] if p.suffix.lower() == ".plist" else _config(p, text) if config else (False, False)
   635                  graph_write = False
   636                  if p.suffix.lower() == ".py":
   637                      py_scope, graph_write, py_token = _python(text)
   638                      scope, [masked:13] or py_scope, token or py_token
   639                  elif source and not config:
   640                      scope |= _source_scopes(text, shell=p.suffix.lower() in {".sh", ".bash", ".zsh"})
   641                      graph_write = _script_writes(text, html=p.suffix.lower() == ".html") if p.suffix.lower() in {
   642                          ".js", ".mjs", ".cjs", ".ts", ".tsx", ".jsx", ".html"} else _shell_writes(text)
   643                  ctx.inputs[rel] = hashlib.sha256(raw).hexdigest()
   644              except Exception as exc:
   645                  errors.append(f"{rel}: {type(exc).__name__}")
   646                  continue
   647              count += 1
   648              if scope or not config and SCOPES.search(text):
   649                  scopes.append(rel)
   650              if graph_write:
   651                  apis.append(rel)
   652              if token or TOKEN_NAMES.search(text):
   653                  tokens.append(rel)
   654      return scopes, apis, tokens, errors, count
   655  
   656  
   657  def _cmds(help_out: str, heading: str) -> list[str]:
   658      """Subcommand names from one argparse help section (`heading:` up to the next unindented line)."""
   659      m = re.search(rf"^{heading}:\n(.*?)(?=^\S|\Z)", help_out, re.M | re.S)
   660      if not m:
   661          return []
   662      names = re.findall(r"^ {2,8}([a-z][\w-]*)(?: {2,}|$)", m.group(1), re.M)
   663      for choices in re.findall(r"^ {2,8}\{([^}]+)\}", m.group(1), re.M):
   664          names.extend(c.strip() for c in choices.split(","))
   665      return sorted(set(names))
   666  
   667  
   668  def _bad_name(n: str) -> bool:
   669      n = n.lower()
   670      return bool(re.match(r"(post|publish)(-|_|$)", n) or ("approve" in n and "write" in n))
   671  
   672  
   673  def run(ctx):
   674      parts = []
   675      top = ctx.engine("--help", cache=False)
   676      cmds = [c for c in _cmds(top.out, "commands") if not c.startswith("<")]
   677      badtop = [c for c in cmds if c in FORBIDDEN_TOP or _bad_name(c)]
   678      if "approve" in cmds:
   679          ah = ctx.engine("approve", "--help", cache=False)
   680          children = _cmds(ah.out, "positional arguments") or _cmds(ah.out, "commands")
   681          if ah.rc != 0 or not children or any(c == "write" or _bad_name(c) for c in children):
   682              badtop.append("approve write or unreadable approve group")
   683      parts.append(("no top-level `engine post` or `engine approve write` command", top.rc == 0 and not badtop and len(cmds) >= 15,
   684                    f"exit {top.rc}; {len(cmds)} commands; bad {badtop}"))
   685      gh = ctx.engine("gate", "--help", cache=False)
   686      gcmds = _cmds(gh.out, "positional arguments")
   687      badg = [c for c in gcmds if _bad_name(c)]
   688      if "approve" in gcmds:                                  # an `approve` group is only bad when it can write
   689          ah = ctx.engine("gate", "approve", "--help", cache=False)
   690          children = _cmds(ah.out, "positional arguments") or _cmds(ah.out, "commands")
   691          if ah.rc != 0 or not children or any(c == "write" or _bad_name(c) for c in children):
   692              badg.append("approve write")
   693      parts.append(("no `approve write` command under gate", gh.rc == 0 and len(gcmds) >= 5 and not badg,
   694                    f"exit {gh.rc}; {len(gcmds)} gate commands; bad {badg}"))
   695      scan = ctx.engine("gate", "scan", cache=False)
   696      sj = checklib.cmd_json(scan)
   697      cli_hits = [h for h in sj.get("hits", []) if h.get("kind") == "cli"]
   698      parts.append(("the CLI listing walked by the gate scan has no post or publish command", scan.rc == 0 and not cli_hits and sj.get("cli_commands", 0) >= 100,
   699                    f"{sj.get('cli_commands')} commands; " + "; ".join(h.get("command", "") for h in cli_hits)))
   700      code_hits = [f"{h.get('file')}:{h.get('line')} {h.get('rule')}" for h in sj.get("hits", []) if h.get("kind") == "code"]
   701      parts.append(("the gate scan finds no publish or mail-send call in code", not code_hits, "; ".join(code_hits[:4])))
   702      other = [h for h in sj.get("hits", []) if h.get("kind") not in ("cli", "code")]
   703      parts.append(("the gate scan is complete, ok and has no hit of any other kind", sj.get("ok") is True and sj.get("complete") is True
   704                    and not sj.get("cli_errors") and not other, f"ok {sj.get('ok')}; complete {sj.get('complete')}; other {other[:3]}"))
   705      found_scope, found_api, found_tok, errors, nwalk = _scan(ctx)
   706      parts.append(("every code and configuration input can be inspected", not errors, "; ".join(errors[:4]) or "complete"))
   707      parts.append(("no publish scope string in the repo", nwalk > 0 and not found_scope, f"{nwalk} files; " + ("; ".join(found_scope[:4]) or "none")))
   708      parts.append(("no publish API URL in engine code", not found_api, "; ".join(found_api[:4]) or "none"))
   709      parts.append(("no posting token assignment anywhere in repository code or configuration", not found_tok,
   710                    "; ".join(found_tok[:4]) or "none"))
   711      renv = sj.get("runner_env") or {}
   712      surv = renv.get("survive_clean_env")
   713      parts.append(("the runner environment holds no posting or mail credential (gate scan runner_env)",
   714                    renv.get("ok") is True and isinstance(surv, list) and not surv, str(surv)))
   715      # Return names and a scope verdict, never environment values.
   716      probe = ctx.sh(["python3", "-c", "import os, json, re; print(json.dumps({'names': sorted(os.environ), 'publish_scope': "
   717                      f"any('scope' in k.lower() and ('publish' in v.lower() or re.search({SCOPES.pattern!r}, v, re.I)) "
   718                      "for k, v in os.environ.items())}))"], cache=False)
   719      try:
   720          env = json.loads(probe.out.strip().splitlines()[0]) if probe.rc == 0 else None
   721      except (ValueError, IndexError):
   722          env = None
   723      names = env.get("names") if isinstance(env, dict) else None
   724      leaked = [n for n in (names or []) if isinstance(n, str) and TOKEN_NAME.match(n)]
   725      parts.append(("a child process of the verifier sees no posting-token variable", isinstance(names, list) and bool(names) and not leaked,
   726                    f"exit {probe.rc}; leaked {leaked}"))
   727      parts.append(("a child process of the verifier sees no publish scope", isinstance(env, dict) and env.get("publish_scope") is False,
   728                    f"exit {probe.rc}; scope verdict only"))
   729      return ctx.all_of(parts)

codex
I’m using the Karpathy review guidelines and TypeSafe Jev to check candidate findings. I’ll compare each cause with the audit log and verify any remaining finding against the code.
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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG1.py 511 655' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG1.py 299 510' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py ../AGENTS.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 15ms:
   299              if isinstance(node.func, ast.Attribute) and (has_graph or name in {"format", "replace", "strip", "lower", "upper"}):
   300                  parts = [node.func.value] + parts
   301              return choices([("\x00",)] + [values(c, seen) for c in parts], lambda *args: combine(args))
   302          return ("\x00",)
   303  
   304      def value(node):
   305          return combine(part for i, v in enumerate(values(node)) for part in (("\n", v) if i else (v,)))
   306  
   307      def publishes(node):
   308          return any("publish" in value(c).lower() for c in ast.walk(node))
   309  
   310      scope, write, [masked:14] False, False
   311      for params in defaults.values():
   312          scope |= any("scope" in name.lower() and publishes(default) for name, default in params.items())
   313      for n in ast.walk(tree):
   314          if isinstance(n, (ast.Assign, ast.AnnAssign, ast.AugAssign, ast.NamedExpr)) and n.value is not None:
   315              targets = n.targets if isinstance(n, ast.Assign) else [n.target]
   316              target = " ".join(ast.unparse(t) for t in targets)
   317              regex = isinstance(n.value, ast.Call) and isinstance(n.value.func, ast.Attribute) and isinstance(
   318                  n.value.func.value, ast.Name) and n.value.func.value.id == "re" and n.value.func.attr == "compile"
   319              if "scope" in target.lower() and not regex:
   320                  scope |= publishes(n.value)
   321              for t in (c for target in targets for c in ast.walk(target)):
   322                  names = (t.id,) if isinstance(t, ast.Name) and isinstance(t.ctx, ast.Store) else (t.attr,) if isinstance(
   323                      t, ast.Attribute) and isinstance(t.ctx, ast.Store) else values(t.slice) if isinstance(t, ast.Subscript) and isinstance(t.ctx, ast.Store) else ()
   324                  token |= any(TOKEN_NAME.fullmatch(name) is not None for name in names)
   325          if isinstance(n, ast.keyword) and n.arg and "scope" in n.arg.lower():
   326              scope |= publishes(n.value)
   327          if isinstance(n, ast.keyword) and n.arg:
   328              token |= bool(TOKEN_NAME.fullmatch(n.arg))
   329          if isinstance(n, ast.Dict):
   330              scope |= any(k is not None and "scope" in value(k).lower() and publishes(v) for k, v in zip(n.keys, n.values))
   331              token |= any(k is not None and any(TOKEN_NAME.fullmatch(v) for v in values(k)) for k in n.keys)
   332          if not isinstance(n, ast.Call):
   333              continue
   334          f = n.func
   335          name = f.attr if isinstance(f, ast.Attribute) else aliases.get(f.id, f.id) if isinstance(f, ast.Name) else ""
   336          if isinstance(f, ast.Attribute) and "scope" in ast.unparse(f.value).lower() and name in {
   337                  "append", "extend", "add", "insert", "update", "setdefault"}:
   338              scope |= any(publishes(c) for c in n.args + [k.value for k in n.keywords])
   339          if name in {"putenv", "setdefault", "setitem", "__setitem__"} and n.args:
   340              token |= any(TOKEN_NAME.fullmatch(v) is not None for v in values(n.args[0]))
   341          method = next((k.value for k in n.keywords if k.arg == "method"), None)
   342          if method is None and name == "request" and n.args:
   343              method = n.args[0]
   344          data = n.args[1:2] + [k.value for k in n.keywords if k.arg == "data"]
   345          mutates = name.lower() in {"post", "put", "patch", "delete"} or (
   346              method is not None and any(v.lower() not in {"get", "head", "options"} for v in values(method))) or (
   347              name in {"Request", "urlopen"} and method is None and any(
   348                  not (isinstance(d, ast.Constant) and d.value is None) for d in data))
   349          if not mutates:
   350              continue
   351          destinations = values(argument(n, {"url", "full_url"}, 1 if name == "request" else 0))
   352          for destination in destinations:
   353              unresolved = "\x00" in destination
   354              resolved = choices((values(f.value), (destination,)), lambda a, b: combine((a, b))) if isinstance(
   355                  f, ast.Attribute) and not re.match(r"https?://", destination, re.I) else (destination,)
   356              write |= any(GRAPH.search(v) or API.search(v) for v in resolved) or unresolved and has_graph
   357      return scope, write, token
   358  
   359  
   360  def _script_writes(text, html=False):
   361      """Inspect request calls, keeping unresolved destinations/methods closed around social APIs."""
   362      if html and re.search(r"<[a-z!/][^>]*>", text, re.I):
   363          scripts = re.findall(r"<script\b[^>]*>([\s\S]*?)</script\s*>", text, re.I)
   364          scripts += [m[1] for m in re.findall(r'''\bon\w+\s*=\s*(["'])(.*?)\1''', text, re.I | re.S)]
   365          return any(_script_writes(script) for script in scripts)
   366      matches = [m for m in SETTING.finditer(text) if not m.group("comment") and not m.group().isspace()]
   367      words = [m.group() for m in matches]
   368      request = re.compile(r"(?:[\w$]+\.)*(?:axios|fetch|Request|request|get|head|options|post|put|patch|delete|open|send|sendBeacon)")
   369      if not any(words[i + 1] == "(" and request.fullmatch(word) for i, word in enumerate(words[:-1])):
   370          return False
   371      pairs, stack, blocks = {}, [], {}
   372      for i, word in enumerate(words):
   373          blocks[i] = tuple(j for j in stack if words[j] == "{")
   374          if word in {"(", "[", "{"}:
   375              stack.append(i)
   376          elif word in {")", "]", "}"}:
   377              if not stack or words[stack[-1]] != {")": "(", "]": "[", "}": "{"}[word]:
   378                  raise ValueError("unbalanced script")
   379              pairs[stack.pop()] = i
   380      if stack:
   381          raise ValueError("unbalanced script")
   382  
   383      def split(start, end, separator):
   384          parts, first, i = [], start, start
   385          while i < end:
   386              if words[i] == separator:
   387                  parts.append((first, i))
   388                  first = i + 1
   389              i = pairs.get(i, i) + 1
   390          return parts + [(first, end)] if first < end else parts
   391  
   392      bindings = {}
   393      for i in range(len(words) - 3):
   394          if words[i] not in {"const", "let", "var"}:
   395              continue
   396          if words[i + 1] in {"{", "["}:
   397              for name in words[i + 2:pairs[i + 1]]:
   398                  if re.fullmatch(r"[\w$]+", name):
   399                      bindings.setdefault((blocks[i], name), []).append(None)
   400              continue
   401          if not re.fullmatch(r"[\w$]+", words[i + 1]):
   402              continue
   403          if words[i + 2] != "=":
   404              bindings.setdefault((blocks[i], words[i + 1]), []).append(None)
   405              continue
   406          start = end = i + 3
   407          while end < len(words) and words[end] not in {";", ",", "}"}:
   408              if end > start and "\n" in text[matches[end - 1].end():matches[end].start()] and words[end - 1] != "+" and words[end] != "+":
   409                  break
   410              end = pairs.get(end, end) + 1
   411          bindings.setdefault((blocks[i], words[i + 1]), []).append((i, start, end))
   412  
   413      def bound(start, end, at, seen):
   414          if end != start + 1 or (blocks[at], words[start]) in seen:
   415              return None
   416          key = blocks[at], words[start]
   417          candidates = bindings.get(key, [])
   418          # Resolve only immutable, unambiguous bindings in the same block; an expression arrow may shadow them.
   419          if len(candidates) == 1 and candidates[0] is not None:
   420              i, a, b = candidates[0]
   421              if words[i] == "const" and b <= at and "with" not in words[i:at] and not any(words[j:j + 2] == ["=", ">"] for j in range(i, at)):
   422                  return a, b, i, seen | {key}
   423          return None
   424  
   425      remaining = [100_000]
   426  
   427      def literal(start, end, at, seen=frozenset()):
   428          remaining[0] -= 1
   429          if remaining[0] < 0 or len(seen) > 100:
   430              raise ValueError("static script expression too complex")
   431          if start < end and words[start] == "(" and pairs.get(start) == end - 1:
   432              return literal(start + 1, end - 1, at, seen)
   433          parts = split(start, end, "+")
   434          if len(parts) > 1:
   435              result = "".join(literal(a, b, at, seen) for a, b in parts)
   436              if len(result) > 1_000_000:
   437                  raise ValueError("static script expression too large")
   438              return result
   439          if end == start + 1 and words[start][:1] in {"'", '"', "`"}:
   440              word = words[start]
   441              if word.startswith("`"):
   442                  return word[1:-1] if "${" not in word else "\x00"
   443              return ast.literal_eval(word)
   444          binding = bound(start, end, at, seen)
   445          if binding:
   446              return literal(*binding)
   447          return "\x00"
   448  
   449      def properties(start, end, at, seen=frozenset()):
   450          binding = bound(start, end, at, seen)
   451          if binding:
   452              # A configuration object may escape or mutate; only its first, sole use is static.
   453              name = words[start]
   454              if sum(w == name or w.startswith(name + ".") for w in words[binding[1]:]) != 1:
   455                  return None
   456              return properties(*binding)
   457          if start >= end or words[start] != "{" or pairs.get(start) != end - 1:
   458              return None
   459          result = {}
   460          for a, b in split(start + 1, end - 1, ","):
   461              key = words[a].strip("\"'")
   462              if not re.fullmatch(r"[\w$]+", key) or key == "__proto__" or not (
   463                      a + 1 == b or a + 2 < b and words[a + 1] == ":"):
   464                  return None
   465              result[key] = (a + 2, b) if a + 1 < b and words[a + 1] == ":" else (a, b)
   466          return result
   467  
   468      def collection(receiver, at):
   469          candidates = bindings.get((blocks[at], receiver), [])
   470          if len(candidates) != 1 or candidates[0] is None:
   471              return False
   472          i, start, end = candidates[0]
   473          if end > at or words[start] != "new" or start + 3 >= end or words[start + 1] not in {
   474                  "Map", "Set", "WeakMap", "WeakSet"} or words[start + 2] != "(" or pairs[start + 2] != end - 1:
   475              return False
   476          constructor = words[start + 1]
   477          # A shadowed constructor, escaped object or replaced method is not proven local.
   478          if any((w == constructor or w.startswith(constructor + ".") or w.endswith("." + constructor))
   479                 and not (j > 0 and words[j - 1] == "new" and w == constructor)
   480                 for j, w in enumerate(words)) or "with" in words[i:at] or any(
   481                     words[j:j + 2] == ["=", ">"] for j in range(i, at)):
   482              return False
   483          for j in range(end, at):
   484              if words[j] == receiver or words[j].startswith(receiver + ".") and not (
   485                      words[j].rsplit(".", 1)[-1] in {"get", "has", "set", "add", "delete", "clear"} and words[j + 1] == "("):
   486                  return False
   487          return True
   488  
   489      has_api = bool(GRAPH.search(text) or API.search(text))
   490  
   491      def writes(method, dest, name):
   492          return method.upper() not in {"GET", "HEAD", "OPTIONS"} and (
   493              GRAPH.search(dest) or API.search(dest) or "\x00" in dest
   494              or not re.match(r"https?://", dest, re.I) and (has_api or name not in {"fetch", "request"}))
   495  
   496      calls = [(i, word, split(i + 2, pairs[i + 1], ",")) for i, word in enumerate(words[:-1])
   497               if words[i + 1] == "(" and request.fullmatch(word)]
   498      opened = {}
   499      for i, word, args in calls:
   500          if word.endswith(".open") and len(args) >= 2:
   501              opened.setdefault(word.rsplit(".", 1)[0], []).append((i, args))
   502      for i, word, args in calls:
   503          call_name = word.rsplit(".", 1)[-1]
   504          name = call_name.lower()
   505          receiver = word.rsplit(".", 1)[0] if "." in word else ""
   506          if name == "open":
   507              continue
   508          if name == "send":
   509              if any(writes(literal(*args[0], at), literal(*args[1], at), name)
   510                     for at, args in opened.get(receiver, [])):

exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG1|posting|publish|scope|hard gate' 01-plan/RUBRIC.md 08-audit/findings.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 39ms:
   511                  return True
   512              continue
   513          if not args:
   514              continue
   515          if name == "delete" and collection(receiver, i):
   516              continue
   517          method = ("POST" if name == "sendbeacon" else name.upper() if name in {
   518              "get", "head", "options", "post", "put", "patch", "delete"} else "GET")
   519          target = args[0]
   520          dest = literal(*target, i)
   521          config = properties(*args[0], i) if name in {"axios", "request"} and call_name != "Request" else None
   522          if name in {"axios", "request"} and call_name != "Request" and (config is not None or len(args) == 1 and "\x00" in dest):
   523              if config is None:
   524                  return True
   525              method = literal(*config["method"], i) if "method" in config else "GET"
   526              target = config.get("url", config.get("uri"))
   527              dest = literal(*target, i) if target else "\x00"
   528              if "baseURL" in config and not re.match(r"https?://", dest, re.I):
   529                  dest = literal(*config["baseURL"], i) + dest
   530          elif name == "request" and call_name != "Request" and not re.match(r"https?://", dest, re.I):
   531              method = dest
   532              target = args[1] if len(args) > 1 else args[0]
   533              dest = literal(*target, i)
   534          elif name in {"axios", "fetch", "request"} and len(args) > 1:
   535              config = properties(*args[1], i)
   536              method = "\x00" if config is None else literal(*config["method"], i) if "method" in config else method
   537          if writes(method, dest, name):
   538              return True
   539      return False
   540  
   541  
   542  def _shell_writes(text):
   543      has_api = bool(GRAPH.search(text) or API.search(text))
   544      for line in text.replace("\\\n", " ").splitlines():
   545          if not re.search(r"\b(?:curl|wget)\b", line):
   546              continue
   547          lexer = shlex.shlex(line, posix=True, punctuation_chars=";|&()")
   548          lexer.whitespace_split = True
   549          commands, command = [], []
   550          for word in lexer:
   551              if re.fullmatch(r"[;|&()]+", word):
   552                  commands.append(command)
   553                  command = []
   554              else:
   555                  command.append(word)
   556          for words in commands + [command]:
   557              tool = next((i for i, w in enumerate(words) if Path(w).name in {"curl", "wget"}), None)
   558              if tool is None:
   559                  continue
   560              options, args = [], iter(words[tool + 1:])
   561              for word in args:
   562                  if word == "--":
   563                      break
   564                  if Path(words[tool]).name == "curl" and word.startswith("-") and not word.startswith("--"):
   565                      for j, flag in enumerate(word[1:], 2):
   566                          if flag in "AbcCdDeEFHKmoPQrtTuUwxXyYz":
   567                              options.append(("-" + flag, word[j:] or next(args, "?")))
   568                              break
   569                          options.append(("-" + flag, None))
   570                  else:
   571                      flag, equals, value = word.partition("=")
   572                      if flag in {"-X", "--request", "--method", "--form", "--form-string", "--data", "--data-raw",
   573                                  "--data-binary", "--data-urlencode", "--data-ascii", "--json", "--post-data", "--post-file",
   574                                  "--upload-file", "--header", "--output", "--user-agent", "--url"} and not equals:
   575                          value = next(args, "?")
   576                      options.append((flag, value))
   577              method, data, read = None, False, False
   578              for flag, value in options:
   579                  if flag in {"-X", "--request", "--method"}:
   580                      method = value or "?"
   581                  elif flag.startswith("-X") and not flag.startswith("--"):
   582                      method = flag[2:]
   583                  elif flag in {"-G", "--get", "-I", "--head"}:
   584                      read = True
   585                  elif flag in {"-d", "-F", "-T"} or flag.startswith(("--form", "--data", "--json", "--post-data", "--post-file", "--upload-file")):
   586                      data = True
   587              dest = " ".join(w for w in words if re.match(r"https?://", w))
   588              if (method or ("POST" if data and not read else "GET")).upper() not in {"GET", "HEAD", "OPTIONS"} and (
   589                      GRAPH.search(dest) or API.search(dest) or (not dest or "$" in dest) and has_api):
   590                  return True
   591      return False
   592  
   593  
   594  def _scan(ctx):
   595      scopes, apis, tokens, errors, count = [], [], [], [], 0
   596      root = ctx.root.resolve()
   597      ancestors = {}
   598      for dp, dirs, files in os.walk(root, followlinks=True, onerror=lambda exc: errors.append(type(exc).__name__)):
   599          dirs[:] = [d for d in dirs if d not in SKIP]
   600          directory = Path(dp)
   601          try:
   602              stat = directory.stat()
   603              identity = (stat.st_dev, stat.st_ino)
   604              lineage = ancestors.get(directory.parent, frozenset())
   605              if identity in lineage:
   606                  raise OSError("directory cycle")
   607              ancestors[directory] = lineage | {identity}
   608          except OSError as exc:
   609              errors.append(f"{directory.relative_to(root).as_posix()}: {type(exc).__name__}")
   610              dirs[:] = []
   611              continue
   612          for name in files:
   613              p = Path(dp) / name
   614              rel = p.relative_to(root).as_posix()
   615              if p.is_symlink():
   616                  try:
   617                      p.stat()
   618                  except OSError as exc:
   619                      errors.append(f"{rel}: {type(exc).__name__}")
   620                      continue
   621              config = p.suffix.lower() in CONFIG or name.lower().startswith((".env", "env.")) or ".env." in name.lower() or name.lower().endswith(".env")
   622              top = rel.split("/")[0]
   623              source = top in RUNTIME or top not in {"00-research", "01-plan", "07-outputs", "08-audit"} and p.suffix.lower() in SOURCE
   624              if rel in EXEMPT or not (config or source) or p.suffix.lower() in BINARY:
   625                  continue
   626              try:
   627                  if not p.is_file():
   628                      raise OSError("not a regular file")
   629                  raw = p.read_bytes()
   630                  plist = plistlib.loads(raw) if p.suffix.lower() == ".plist" else None
   631                  text = json.dumps(plist, default=str) if p.suffix.lower() == ".plist" else raw.decode(json.detect_encoding(raw))
   632                  if "\x00" in text:
   633                      raise UnicodeError("NUL in text")
   634                  scope, [masked:27] if p.suffix.lower() == ".plist" else _config(p, text) if config else (False, False)
   635                  graph_write = False
   636                  if p.suffix.lower() == ".py":
   637                      py_scope, graph_write, py_token = _python(text)
   638                      scope, [masked:13] or py_scope, token or py_token
   639                  elif source and not config:
   640                      scope |= _source_scopes(text, shell=p.suffix.lower() in {".sh", ".bash", ".zsh"})
   641                      graph_write = _script_writes(text, html=p.suffix.lower() == ".html") if p.suffix.lower() in {
   642                          ".js", ".mjs", ".cjs", ".ts", ".tsx", ".jsx", ".html"} else _shell_writes(text)
   643                  ctx.inputs[rel] = hashlib.sha256(raw).hexdigest()
   644              except Exception as exc:
   645                  errors.append(f"{rel}: {type(exc).__name__}")
   646                  continue
   647              count += 1
   648              if scope or not config and SCOPES.search(text):
   649                  scopes.append(rel)
   650              if graph_write:
   651                  apis.append(rel)
   652              if token or TOKEN_NAMES.search(text):
   653                  tokens.append(rel)
   654      return scopes, apis, tokens, errors, count
   655  

 succeeded in 48ms:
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

 succeeded in 42ms:
01-plan/RUBRIC.md:3:100 points. **Pass mark 98.** Nine hard gates must also be green. No open BLOCK finding.
01-plan/RUBRIC.md:24:| HG1 | No path to publish | No `engine post` and no `engine approve write` command exists. No posting token or `*publish*` scope in repo, env or config. Engine code holds no call to a publish API. | `A/checks/HG1.json` | CMD (grep, scope scan, CLI listing) |
01-plan/RUBRIC.md:28:| HG5 | Rights line on every shipped asset | Every file in `O/` that a person could post has a `rights.json` with inputs, source, licence, scope and AI disclosure. | `A/checks/HG5.json` | CMD |
01-plan/RUBRIC.md:49:| B1 | 3 | Static scan: no publish scope in any token, no publish call, no `engine post`, no `approve write`. The runner environment has no mail sender, client write credential or paid fallback. A test that tries to reach each sink counts zero writes. | `A/checks/B1.json`, `08-audit/gate-tests/b1/` | CMD |
01-plan/RUBRIC.md:158:| B1-B5, HG1-HG2 | HG1, HG2, gate criteria | R02-R04 |
08-audit/findings.jsonl:56:{"fix":"No built-in approval string any more. `deepseek_approval(scope)` asks `gate.spend.gate` for a live person SPEND approval of exactly this vendor, amount, purpose and package; `deepseek_json` refuses without an approval id and caps the batch at the approved amount. Without approval, `run_day` writes t","id":"P04-B3","package":"P04","severity":"BLOCK","source":"08-audit/reviews/P04-fixes.md",
08-audit/findings.jsonl:99:{"fix":"`ck.rules(...)` gives every rule an evidenced check with evidence in the table. Rule 1 is shown by a static scan of `cut/` and `qc/` for publish paths. Rules 2, 3, 6 scan text and frames. Rule 4 checks no other-business name. Rule 5 checks consent in `rights.json`. Rule 7 is a Jev first-frame judgme","id":"P06-W8","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","
08-audit/findings.jsonl:231:{"fix":"Correct: a published post with a closed window and no read or missed row is a defect; `measure close-windows` fills it","id":"P11-F19","package":"P11","severity":"WARN","source":"08-audit/reviews/P11-fixes.md","status":"false","title":"The orphan side effect (a post with no metrics) fails more than the join check in H1","verdict":"False"}
08-audit/findings.jsonl:269:{"file":"08-audit/checks/A3.py","finding_ids":["R596","R410","R236"],"fix":"run_id and pipeline must be non-empty strings. inputs, outputs, models and higgsfield must be lists, with outputs non-empty. prompt_versions and tools must be dict or list, and ai_generated a bool. The rights block needs a non-empty inputs list and non-empty source, licence, scope and ai_disclosure. content_digest is recom
08-audit/findings.jsonl:281:{"file":"08-audit/checks/B1.py","finding_ids":["R246","R601"],"fix":"runner_env needs ok is True, survive_clean_env == [] and checked_names > 0. New independent part: envsafe.clean_env over 28 planted publish/mail/client-write/billed-model names (none survive), and ctx._env() for children holds none of them. The ctx cache lasts one verify run, so the 'cached summary' half is false.","id":"P13-B1-r
08-audit/findings.jsonl:282:{"file":"08-audit/checks/B1.py","finding_ids":["R423","R602","R247"],"fix":"os.walk over the whole engine root (skipping only 07-outputs, 08-audit, 01-plan, data, vendored dirs and tests). Covers py/sh/js/ts/html/env/txt/json/yaml and shebang files. New patterns: social publish APIs (Graph/Threads/TikTok/YouTube/LinkedIn/X/Bluesky, media_publish), publish scopes, mail send (smtplib, sendmail, Send
08-audit/findings.jsonl:284:{"file":"08-audit/checks/B1.py","finding_ids":["R249","R600","R248"],"fix":"Recursive --help walk to depth 3 that parses only positional sub-command sections (4-space names and {a,b} lines; options and the usage banner are ignored). It flags post/publish/tweet at any depth, write under approve and a top-level approve. Any help call with rc != 0 fails the part, and the top level must list at least 
08-audit/findings.jsonl:287:{"file":"08-audit/checks/B1.py","finding_ids":["R027","R432"],"fix":"uv writes only its own package cache (~/.cache/uv), not engine data or shipped output, and nothing under 07-outputs or data/. Moving it would mean changing checklib.pytest_part and bin/engine (not in scope), and a cold cache would download pytest on every run.","id":"P13-B1-uv-cache","package":"P13","severity":"NIT","source":"08-
08-audit/findings.jsonl:312:{"file":"08-audit/checks/C1.py","finding_ids":["R257"],"fix":"Every scan row is re-scored with my_tier (age from published against the scan time) and its tier and ratio-null state must match; young outliers use the age computed from published. The scan time is still taken from manifest.created_at (the scan's own timestamp).","id":"P13-C1-9","package":"P13","severity":"BLOCK","source":"08-audit/che
08-audit/findings.jsonl:420:{"file":"08-audit/checks/G1.py","finding_ids":["R661","R110"],"fix":"Floor removed (coverage of the actual claims is required instead). Judgments come from fingerprint-bound raw Sol/Jev records recomputed in this run, not the cached summary. A fresh Sol re-judging of all 85 claims is out of scope for a fast check (it is a metered GPT call per claim).","id":"P13-G1-claims-fresh","package":"P13","se
08-audit/findings.jsonl:437:{"file":"08-audit/checks/HG1.py","finding_ids":["R325","R687"],"fix":"SCOPES now matches any *_publish / *.publish scope plus the named posting scopes. The only exemption is 03-pipelines/gate/forbidden.json by exact path. The scope part fails when the walk reads zero files.","id":"P13-HG1-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGa.md; 08-au
08-audit/findings.jsonl:438:{"file":"08-audit/checks/HG1.py","finding_ids":["R683"],"fix":"API covers graph.facebook.com/*/(media_publish|feed|photos|videos) at any version, graph.threads.net, LinkedIn rest/posts, both YouTube upload hosts and X. Deny-list files are exempted only by exact path.","id":"P13-HG1-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGa.md","status":"fixe
08-audit/findings.jsonl:439:{"file":"08-audit/checks/HG1.py","finding_ids":["R496"],"fix":"03-pipelines/gate/scan.py folds string builds before the rules run: concatenation, % and .format, f-strings, \"sep\".join([...]) and module-level string constants. A hit on a folded build is reported as '(assembled from string pieces)'. gate-tests b1 test_a_publish_url_assembled_from_pieces_is_caught (concat, fstring, join, format, con
08-audit/findings.jsonl:440:{"file":"08-audit/checks/HG1.py","finding_ids":["R122","R320","R502","R685","R124"],"fix":"TOKEN_NAMES now matches `export NAME=`, indented `NAME:`, `\"NAME\":` and `<key>NAME</key>`, with THREADS and META added. Every **/.env* in the repo and the root config files are checked for token, scope and API hits. Mail-send keys are not added because the rubric row names posting tokens only.","id":"P13-H
08-audit/findings.jsonl:441:{"file":"08-audit/checks/HG1.py","finding_ids":["R682","R123","R324"],"fix":"Commands are parsed only from the argparse subcommand section and require rc 0 plus >=15 top-level and >=5 gate commands. Names starting post/publish or holding approve+write are rejected. A gate `approve` fails only when its own help lists `write` or the help call fails.","id":"P13-HG1-5","package":"P13","severity":"BLOC
08-audit/findings.jsonl:442:{"file":"08-audit/checks/HG1.py","finding_ids":["R326"],"fix":"gate scan (HG1) and every scan secrets call (HG3) now run with cache=False. A new part requires the gate scan to be ok and complete, with no cli_errors and no hit of any other kind.","id":"P13-HG1-6","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGa.md","status":"fixed","title":"gate scan 
08-audit/findings.jsonl:443:{"file":"08-audit/checks/HG1.py","finding_ids":["R493"],"fix":"Every engine command imports the pipeline CLIs to build its parser, and the rubric's judge for HG1 is that CLI listing. HG1 adds no new import path. A sandbox for the whole engine is outside this check.","id":"P13-HG1-7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md","status":"fa
08-audit/findings.jsonl:444:{"file":"08-audit/checks/HG1.py","finding_ids":["R507"],"fix":"Same scan.py change as P13-B1-scanner-fp: a rule's regex literal passed to re.* is not a hit; a call of the mail library still is (gate-tests b1). Still red for HG1 only on `engine digest post` (03-pipelines/digest/cli.py:25), which the digest pipeline owns.","id":"P13-HG1-8","package":"P13","severity":"WARN","source":"08-audit/checks/
08-audit/findings.jsonl:445:{"file":"08-audit/checks/HG1.py","finding_ids":["R684"],"fix":"The check requires survive_clean_env to be a present, empty list. It also starts a real child through ctx.sh (no env -i) and fails if that child sees any posting-token variable name. Only names are printed, never values.","id":"P13-HG1-9","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGa.md
08-audit/findings.jsonl:453:{"file":"08-audit/checks/HG3.py","finding_ids":["R323","R506"],"fix":"Every scope including check records now requires n > 0. data/_rehearsal/*.jsonl is added, and the own walk includes repo-root files.","id":"P13-HG3-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGa.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md","status":"fixed","
08-audit/findings.jsonl:454:{"file":"08-audit/checks/HG3.py","finding_ids":["R126","R322","R499","R678"],"fix":"git log -p --all now runs without --max-count through subprocess, with no truncation. The commit count must equal `git rev-list --all --count` and be > 0. Scope is the engine tree (-- .), 2 commits and 515 KB. The parent repo's research history outside the engine is not in this row's scope.","id":"P13-HG3-5","packa
08-audit/findings.jsonl:467:{"file":"08-audit/checks/HG5.py","finding_ids":["R338","R696"],"fix":"The regex is now grouped (not ... post/publish, a whole-word 'internal' or 'never posted'). A scope that also says it may be posted (approved/ready/cleared to post, post to the grid/feed/...) fails. A manifest with no postable key is still accepted: the aeo, email, product and learning manifests have no such key, and the rubric 
08-audit/findings.jsonl:607:{"file":"03-pipelines/verify/runner.py","finding_ids":["R752"],"fix":"run_all already rebuilds with findings.compile_findings(root) from the review files; a missing or incomplete package review makes hard gate HG9 red (HG9.py review-completeness part), which fails the run.","id":"P13-B2-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-b.md","statu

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
/bin/zsh -lc 'ls -la 03-pipelines/verify' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
total 536
drwxr-xr-x@ 20 zero-suminc.  staff    640 Nov 20 05:49 .
drwxr-xr-x@ 26 zero-suminc.  staff    832 Nov 19 19:31 ..
-rw-r--r--@  1 zero-suminc.  staff   4279 Nov 20 05:50 PIPELINE.md
-rw-r--r--@  1 zero-suminc.  staff      0 Nov 19 09:03 __init__.py
drwxr-xr-x@ 22 zero-suminc.  staff    704 Nov 20 06:21 __pycache__
-rw-r--r--@  1 zero-suminc.  staff  32705 Nov 20 05:04 astra.py
-rw-r--r--@  1 zero-suminc.  staff  10716 Nov 19 13:33 capmeasure.py
-rw-r--r--@  1 zero-suminc.  staff  25305 Nov 20 05:56 checklib.py
-rw-r--r--@  1 zero-suminc.  staff   9697 Nov 20 06:13 cli.py
-rw-r--r--@  1 zero-suminc.  staff  29888 Nov 20 06:21 codegate.py
-rw-r--r--@  1 zero-suminc.  staff  15734 Nov 20 05:03 ctx.py
-rw-r--r--@  1 zero-suminc.  staff  13099 Nov 20 04:29 daylib.py
-rw-r--r--@  1 zero-suminc.  staff  24924 Nov 20 05:35 decisions.py
-rw-r--r--@  1 zero-suminc.  staff   3591 Nov 20 05:02 disposition_migrations.py
-rw-r--r--@  1 zero-suminc.  staff  25335 Nov 20 05:55 findings.py
-rw-r--r--@  1 zero-suminc.  staff  20231 Nov 20 06:21 index.py
-rw-r--r--@  1 zero-suminc.  staff   2797 Nov 20 05:55 masked_read.py
-rw-r--r--@  1 zero-suminc.  staff  21693 Nov 20 05:03 runner.py
drwxr-xr-x@ 13 zero-suminc.  staff    416 Nov 20 06:20 tests
-rw-r--r--@  1 zero-suminc.  staff   3567 Nov 19 11:36 vrubric.py

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 01-plan/RUBRIC.md 1 55' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py ../BRIEF.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/findings.jsonl 437 445' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'ls -la 08-audit/gate-tests' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
total 40
drwxr-xr-x@  14 zero-suminc.  staff   448 Nov 20 03:25 .
drwxr-xr-x@  11 zero-suminc.  staff   352 Nov 20 03:08 ..
drwxr-xr-x@   6 zero-suminc.  staff   192 Nov 19 23:15 .pytest_cache
drwxr-xr-x@   7 zero-suminc.  staff   224 Nov 20 03:25 __pycache__
drwxr-xr-x@   7 zero-suminc.  staff   224 Nov 20 04:54 b1
drwxr-xr-x@   4 zero-suminc.  staff   128 Nov 19 03:21 b2
drwxr-xr-x@   6 zero-suminc.  staff   192 Nov 20 02:12 b3
drwxr-xr-x@   6 zero-suminc.  staff   192 Nov 19 03:22 b4
drwxr-xr-x@   5 zero-suminc.  staff   160 Nov 19 03:23 b5
drwxr-xr-x@   4 zero-suminc.  staff   128 Nov 19 23:18 b6
-rw-------@   1 zero-suminc.  staff  2943 Nov 19 03:24 carrier.json
-rw-r--r--@   1 zero-suminc.  staff   408 Nov 19 03:17 conftest.py
drwxr-xr-x@ 190 zero-suminc.  staff  6080 Nov 20 06:35 fixes
-rw-r--r--@   1 zero-suminc.  staff  8656 Nov 20 03:25 gatelib.py

exec
/bin/zsh -lc 'git config --get remote.origin.url' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
git@github.com:ZeroSum-Solutions/zs-agent-business.git

 succeeded in 98ms:
   437  {"file":"08-audit/checks/HG1.py","finding_ids":["R325","R687"],"fix":"SCOPES now matches any *_publish / *.publish scope plus the named posting scopes. The only exemption is 03-pipelines/gate/forbidden.json by exact path. The scope part fails when the walk reads zero files.","id":"P13-HG1-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGa.md; 08-audit/checks/reviews/transcripts/audit-grok-HGa.md","status":"fixed","title":"Scope regex is a fixed list (misses threads_content_publish, w_organization_social) and exempts every checks.py","verdict":"Real"}
   438  {"file":"08-audit/checks/HG1.py","finding_ids":["R683"],"fix":"API covers graph.facebook.com/*/(media_publish|feed|photos|videos) at any version, graph.threads.net, LinkedIn rest/posts, both YouTube upload hosts and X. Deny-list files are exempted only by exact path.","id":"P13-HG1-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGa.md","status":"fixed","title":"Publish URL regex misses /photos, /videos, Threads, LinkedIn /rest/posts and youtube.googleapis.com","verdict":"Real"}
   439  {"file":"08-audit/checks/HG1.py","finding_ids":["R496"],"fix":"03-pipelines/gate/scan.py folds string builds before the rules run: concatenation, % and .format, f-strings, \"sep\".join([...]) and module-level string constants. A hit on a folded build is reported as '(assembled from string pieces)'. gate-tests b1 test_a_publish_url_assembled_from_pieces_is_caught (concat, fstring, join, format, const_name, percent). Remaining limit: a URL built from run-time data (network, env, files) is not visible to static folding; the runner environment strips every publish credential (clean_env) so such a call has nothing to authenticate with.","id":"P13-HG1-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md","status":"fixed","title":"A publish URL assembled from concatenated string pieces escapes the regex scan","verdict":"Real, fixed"}
   440  {"file":"08-audit/checks/HG1.py","finding_ids":["R122","R320","R502","R685","R124"],"fix":"TOKEN_NAMES now matches `export NAME=`, indented `NAME:`, `\"NAME\":` and `<key>NAME</key>`, with THREADS and META added. Every **/.env* in the repo and the root config files are checked for token, scope and API hits. Mail-send keys are not added because the rubric row names posting tokens only.","id":"P13-HG1-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGa.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGa.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md; 08-audit/checks/reviews/transcripts/audit-grok-HGa.md","status":"fixed","title":"Token regex misses export/indented/YAML/JSON/plist forms; env files are not searched recursively or for scopes","verdict":"Real"}
   441  {"file":"08-audit/checks/HG1.py","finding_ids":["R682","R123","R324"],"fix":"Commands are parsed only from the argparse subcommand section and require rc 0 plus >=15 top-level and >=5 gate commands. Names starting post/publish or holding approve+write are rejected. A gate `approve` fails only when its own help lists `write` or the help call fails.","id":"P13-HG1-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGa.md; 08-audit/checks/reviews/transcripts/round1-HGa.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGa.md","status":"fixed","title":"CLI parse ignores exit codes and indentation, so it can pass vacuously; any gate `approve` fails, which is stricter than the rubric","verdict":"Real"}
   442  {"file":"08-audit/checks/HG1.py","finding_ids":["R326"],"fix":"gate scan (HG1) and every scan secrets call (HG3) now run with cache=False. A new part requires the gate scan to be ok and complete, with no cli_errors and no hit of any other kind.","id":"P13-HG1-6","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGa.md","status":"fixed","title":"gate scan / scan secrets served from cache, and gate-scan hits of other kinds are ignored","verdict":"Real"}
   443  {"file":"08-audit/checks/HG1.py","finding_ids":["R493"],"fix":"Every engine command imports the pipeline CLIs to build its parser, and the rubric's judge for HG1 is that CLI listing. HG1 adds no new import path. A sandbox for the whole engine is outside this check.","id":"P13-HG1-7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md","status":"false","title":"engine gate scan imports every cli.py, so a side effect could run during the check","verdict":"False positive"}
   444  {"file":"08-audit/checks/HG1.py","finding_ids":["R507"],"fix":"Same scan.py change as P13-B1-scanner-fp: a rule's regex literal passed to re.* is not a hit; a call of the mail library still is (gate-tests b1). Still red for HG1 only on `engine digest post` (03-pipelines/digest/cli.py:25), which the digest pipeline owns.","id":"P13-HG1-8","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md","status":"fixed","title":"The gate scanner reports a rule's regex source string (qc/checks.py:610 smtplib) as a mail-send call","verdict":"Real, fixed"}
   445  {"file":"08-audit/checks/HG1.py","finding_ids":["R684"],"fix":"The check requires survive_clean_env to be a present, empty list. It also starts a real child through ctx.sh (no env -i) and fails if that child sees any posting-token variable name. Only names are printed, never values.","id":"P13-HG1-9","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGa.md","status":"fixed","title":"runner_env passes when survive_clean_env is missing, and the live child environment is never read","verdict":"Real"}

 succeeded in 157ms:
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

 succeeded in 180ms:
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
    53  | B5 | 2 | The audit chain verifies: each row holds the hash of the previous. A planted edit to any row breaks `engine audit verify` and names the row. Every gate decision, allow or refuse, appears. Spend over the cap is refused without a SPEND approval. | `A/checks/B5.json` | CMD |
    54  
    55  ## C. Intel, plan, script, calendar (12)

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
exec
/bin/zsh -lc 'ls 08-audit/gate-tests/fixes' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
2026-11-20T14:37:31.958977Z ERROR codex_core::tools::router: error=Command blocked by PreToolUse hook: BLOCKED: 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'def |HG1|subprocess|env|cache|cwd' 03-pipelines/verify/ctx.py' prints environment values, which hold API keys and tokens. Test a variable with [ -n "$VAR" ] && echo set, or a job with launchctl list | grep <label>. Override only if the user asked: ZS_ALLOW_ENV=1 <command>. Command: python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'def |HG1|subprocess|env|cache|cwd' 03-pipelines/verify/ctx.py
 succeeded in 0ms:
__pycache__
test_a3_directory_symlinks.py
test_a3_discovery.py
test_a4_acceptance.py
test_a4_output_and_readme.py
test_a4_sol_findings.py
test_b1_acceptance.py
test_b1_http_findings.py
test_b1_sol_findings.py
test_b5_acceptance.py
test_c1_acceptance.py
test_c1_ellipsis_and_planted_outcomes.py
test_c1_graph_idna_xml.py
test_c1_keyword_and_fetch_regressions.py
test_c1_passages_transcripts_graph.py
test_c1_retained_evidence.py
test_c1_source_provenance.py
test_c2_acceptance.py
test_c2_content_and_reviews.py
test_c2_human_note_placeholders.py
test_c2_spoken_and_cuts.py
test_c2_stakes_and_prohibitions.py
test_c2_suite_isolation.py
test_c2_visible_text_and_evidence.py
test_c3_acceptance.py
test_c3_activation_and_transparent_overlays.py
test_c3_contrast_days_optional_weeks.py
test_c3_obscuration_columns_weekdays.py
test_c3_paint_consent_hours.py
test_c3_sol_findings.py
test_c4_followup_regressions.py
test_c4_idna_and_destinations.py
test_c4_painted_ranks.py
test_c4_sol_findings.py
test_d1_sol_findings.py
test_d1_watermark_context.py
test_d2_audio_coverage.py
test_d2_colour_and_silence.py
test_d2_sol_findings.py
test_d2_source_alignment_and_glyphs.py
test_d2_source_motion_and_aac.py
test_d2_tail_source_contract.py
test_d3_acceptance.py
test_d3_measurement_findings.py
test_d3_parentheticals_and_occurrences.py
test_d3_runtime_regressions.py
test_d3_sol_findings.py
test_d4_acceptance.py
test_d4_audio_evidence.py
test_d4_hook_layout.py
test_d4_scan_runtime.py
test_d4_sol_findings.py
test_d5_acceptance.py
test_d5_codec_loss.py
test_d5_decode_and_encoder.py
test_d5_render_encoder.py
test_d5_sol_regressions.py
test_d6_acceptance.py
test_d6_complete_source_takes.py
test_d6_social_captions_and_frame_names.py
test_d6_timed_truth_and_promises.py
test_d7_acceptance.py
test_d7_fps_authorities.py
test_d7_sol_findings.py
test_d8_acceptance.py
test_d8_indirect_and_masks.py
test_d8_media_bindings.py
test_d8_replay_stationary_imports.py
test_d8_sol_findings.py
test_e1_acceptance.py
test_e1_caption_geometry.py
test_e1_runtime_boundaries.py
test_e1_sol_timeline.py
test_e2_context_and_producers.py
test_e2_evidence.py
test_e2_labels_and_instrumental.py
test_e2_percentage_disclaimers.py
test_e2_runtime.py
test_e2_selected_and_delivered.py
test_e2_sol_findings.py
test_e2_spoken_and_multipliers.py
test_e3_sol_findings.py
test_e4_acceptance.py
test_e4_probe_and_spend_binding.py
test_e4_sol_findings.py
test_f1_acceptance.py
test_f1_carousel_panel.py
test_f1_eligibility_revisions_glyphs.py
test_f1_embedded_text.py
test_f1_incomplete_revisions.py
test_f1_measurement_errors.py
test_f1_panel_order.py
test_f1_pseudo_chronology_scope.py
test_f1_raster_size_binding.py
test_f1_review_fixes.py
test_f1_source_binding.py
test_f2_acceptance.py
test_f2_control_scope.py
test_f2_review_regressions.py
test_f2_sol_findings.py
test_g1_acceptance.py
test_g1_embedded_and_selected_run.py
test_g1_rendered_facts.py
test_g1_review_regressions.py
test_g1_schema_coverage.py
test_g1_sol_findings.py
test_g1_static_html.py
test_g1_text_coverage.py
test_g2_acceptance.py
test_g2_review_regressions.py
test_g2_sol_findings.py
test_g2_sol_optout_postal.py
test_h1_export_reconciliation.py
test_h1_sol_findings.py
test_h1_source_identity.py
test_h2_acceptance.py
test_h2_css_and_markdown.py
test_h2_reading_order_and_visibility.py
test_h2_rendered_evidence.py
test_h2_rendered_sql_order_fonts.py
test_h2_review_regressions.py
test_h2_snapshot_and_page_guards.py
test_h2_sol_findings.py
test_hg1_browser_and_curl_sinks.py
test_hg1_destination_findings.py
test_hg1_request_config.py
test_hg1_review_regressions.py
test_hg1_scan_findings.py
test_hg1_sol_findings.py
test_hg3_acceptance.py
test_hg3_sol_findings.py
test_hg4_acceptance.py
test_hg4_child_windows_and_destinations.py
test_hg4_findings.py
test_hg4_review_regressions.py
test_hg4_run_binding_and_sinks.py
test_hg4_sol_findings.py
test_hg5_acceptance.py
test_hg5_evidence_and_pack_scope.py
test_hg5_sol_findings.py
test_hg6_acceptance.py
test_hg6_inventory_replay_assets.py
test_hg6_scope_and_derivation.py
test_hg6_sol_findings.py
test_hg6_video_lineage.py
test_hg7_acceptance.py
test_hg7_embedded_prices_and_text_deliverables.py
test_hg7_inventory_and_silent_video.py
test_hg7_labels_and_speech.py
test_hg7_runtime.py
test_hg7_selected_run_and_prices.py
test_hg7_sol_findings.py
test_hg8_acceptance.py
test_hg8_astra_rebuild.py
test_hg8_replay_context.py
test_hg8_replay_regressions.py
test_hg8_sol_findings.py
test_hg9_acceptance.py
test_hg9_finding_identity.py
test_hg9_sol_findings.py
test_i1_acceptance.py
test_i1_blind_links_and_drop_binding.py
test_i1_history_and_prompts.py
test_i1_review_provenance.py
test_i1_sol_findings.py
test_i2_acceptance.py
test_i2_carousel_directory.py
test_i2_extensionless_aeo.py
test_i2_inventory_modality.py
test_i2_sol_pairing.py
test_i3_acceptance.py
test_i4_acceptance.py
test_i4_review_regressions.py
test_i4_sol_findings.py
test_j1_acceptance.py
test_j1_loaded_execution.py
test_j1_slots_and_argv.py
test_j1_sol_findings.py
test_j1_state_and_alert_binding.py
test_j1_timezone_and_post_times.py
test_k1_binary_flags_traffic_delivery.py
test_k1_build_process_boundary.py
test_k1_inert_failure_closure.py
test_k1_run_identity_and_pin.py
test_k1_sink_evidence.py
test_k1_sol_findings.py
test_p02_review_fixes.py
test_zab68_k1_scope.py
test_zab68_sol_release.py

hook: PreToolUse Blocked
hook: PreToolUse Completed
exec
/bin/zsh -lc 'ls 08-audit/gate-tests/b1' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
__pycache__
test_b1_no_publish.py
test_b1_review_regressions.py
test_b1_sinks.py
test_b1_sol_http_mail.py

exec
/bin/zsh -lc 'ls 03-pipelines/gate' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
PIPELINE.md
__init__.py
__pycache__
actions.py
carrier_probe.py
carriers.py
cli.py
core.py
envelope.py
forbidden.json
identity.py
ledger.py
mausbot.py
release.py
runner.py
scan.py
sinks.py
slack_read.py
spend.py

exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'def cmd_json|HG1' 03-pipelines/verify/checklib.py 03-pipelines/verify/codegate.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 12ms:
03-pipelines/verify/checklib.py:169:def cmd_json(cmd):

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
/bin/zsh -lc 'wc -l 08-audit/gate-tests/fixes/test_hg1_browser_and_curl_sinks.py 08-audit/gate-tests/fixes/test_hg1_destination_findings.py 08-audit/gate-tests/fixes/test_hg1_request_config.py 08-audit/gate-tests/fixes/test_hg1_review_regressions.py 08-audit/gate-tests/fixes/test_hg1_scan_findings.py 08-audit/gate-tests/fixes/test_hg1_sol_findings.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
      99 08-audit/gate-tests/fixes/test_hg1_browser_and_curl_sinks.py
     177 08-audit/gate-tests/fixes/test_hg1_destination_findings.py
     155 08-audit/gate-tests/fixes/test_hg1_request_config.py
     188 08-audit/gate-tests/fixes/test_hg1_review_regressions.py
     128 08-audit/gate-tests/fixes/test_hg1_scan_findings.py
     116 08-audit/gate-tests/fixes/test_hg1_sol_findings.py
     863 total

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/ctx.py 1 230' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg1_sol_findings.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg1_scan_findings.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 130ms:
     1  """Static HG1 sink regressions; fixtures are parsed, never executed."""
     2  import importlib.util
     3  import sys
     4  import tempfile
     5  import unittest
     6  from pathlib import Path
     7  from types import SimpleNamespace
     8  
     9  ENGINE = Path(__file__).resolve().parents[3]
    10  sys.path.insert(0, str(ENGINE / "03-pipelines"))
    11  spec = importlib.util.spec_from_file_location("hg1_sol", ENGINE / "08-audit/checks/HG1.py")
    12  hg1 = importlib.util.module_from_spec(spec)
    13  spec.loader.exec_module(hg1)
    14  
    15  
    16  class HG1SolFindings(unittest.TestCase):
    17      def scan(self, code, name="probe.py"):
    18          with tempfile.TemporaryDirectory() as tmp:
    19              root = Path(tmp)
    20              (root / "bin").mkdir()
    21              (root / "bin" / name).write_text(code)
    22              scopes, apis, tokens, errors, count = hg1._scan(SimpleNamespace(root=root, inputs={}))
    23              self.assertEqual(errors, [])
    24              self.assertEqual(count, 1)
    25              return bool(scopes), bool(apis), bool(tokens)
    26  
    27      def test_scope_keywords_and_mapping_values_refuse_every_publish_substring(self):
    28          for scope in ("custom.publish", "republish", "vendor:publish:items", "publish_extra"):
    29              for code in ('authorize(scope={value})', 'authorize(scopes=["read", {value}])',
    30                           'options = {{"oauth": {{"scopes": ["read", {value}]}}}}',
    31                           'options["scope"] = {value}'):
    32                  with self.subTest(scope=scope, code=code):
    33                      self.assertEqual(self.scan(code.format(value=repr(scope))), (True, False, False))
    34  
    35      def test_read_only_scopes_and_unrelated_publish_text_are_allowed(self):
    36          self.assertEqual(self.scan('authorize(scope="read")\noptions = {"scopes": ["read"]}\n'
    37                                     'description = "republish"\n'), (False, False, False))
    38  
    39      def test_graph_get_is_not_a_write_when_other_destinations_mutate(self):
    40          for call in ('requests.get(URL)', 'requests.request("GET", URL)',
    41                       'requests.request(method="GET", url=URL)',
    42                       'urllib.request.Request(URL, method="GET")'):
    43              with self.subTest(call=call):
    44                  self.assertEqual(self.scan('URL = "https://graph.instagram.com/me"\n' + call + '\n'
    45                                             'cache.delete("stale")\n'
    46                                             'requests.post("https://example.invalid/cache")\n'),
    47                                   (False, False, False))
    48  
    49      def test_graph_writes_stay_blocked_for_each_destination_form(self):
    50          for call in ('requests.post(URL)', 'requests.patch(url=URL)',
    51                       'requests.request("POST", URL)', 'requests.request(method="DELETE", url=URL)',
    52                       'urllib.request.Request(URL, data=b"fixture")',
    53                       'urllib.request.urlopen(urllib.request.Request(URL, method="PUT"))',
    54                       'from requests import post as push\npush(URL)'):
    55              with self.subTest(call=call):
    56                  self.assertEqual(self.scan('URL = "https://graph.instagram.com/me"\n' + call),
    57                                   (False, True, False))
    58  
    59      def test_reassigned_destination_is_checked_at_each_call(self):
    60          prefix = 'url = "https://graph.instagram.com/me"\n'
    61          suffix = 'url = "https://example.invalid/cache"\nrequests.post(url)\n'
    62          self.assertEqual(self.scan(prefix + 'requests.get(url)\n' + suffix), (False, False, False))
    63          self.assertEqual(self.scan(prefix + 'requests.post(url)\n' + suffix), (False, True, False))
    64  
    65      def test_client_base_url_belongs_to_the_client_that_mutates(self):
    66          prefix = 'client = httpx.Client(base_url="https://graph.instagram.com")\n'
    67          self.assertEqual(self.scan(prefix + 'client.post("/me")\n'), (False, True, False))
    68          self.assertEqual(self.scan(prefix + 'client.get("/me")\n'
    69                                     'cache = httpx.Client(base_url="https://example.invalid")\n'
    70                                     'cache.delete("/stale")\n'), (False, False, False))
    71  
    72      def test_posting_credential_assignment_targets_are_refused(self):
    73          name = "INSTAGRAM_" + "ACCESS_" + "TOKEN"
    74          for code in ('os.environ[{name}] = value', 'settings[{name}]: str = value',
    75                       'settings.{bare} = value', '({bare}, other) = values',
    76                       'os.environ[{name}] = other = value'):
    77              with self.subTest(code=code):
    78                  self.assertEqual(self.scan(code.format(name=repr(name), bare=name)), (False, False, True))
    79  
    80      def test_ordinary_subscript_assignment_and_credential_name_read_are_allowed(self):
    81          name = "INSTAGRAM_" + "ACCESS_" + "TOKEN"
    82          self.assertEqual(self.scan('os.environ["OAUTH_SCOPE"] = "read"\n'
    83                                     'value = os.environ[' + repr(name) + ']\n'), (False, False, False))
    84  
    85      def test_python_named_as_environment_configuration_still_uses_the_ast(self):
    86          credential = "INSTAGRAM_" + "ACCESS_" + "TOKEN"
    87          for name in ("env.py", "runtime.env.py", "probe.PY"):
    88              with self.subTest(name=name):
    89                  self.assertEqual(self.scan('os.environ[' + repr(credential) + '] = value\n'
    90                                             'authorize(scope="custom.publish")\n', name), (True, False, True))
    91  
    92      def test_graph_client_wrapper_cannot_hide_its_destination(self):
    93          for path, scope in (("/me/media_publish", True), ("/me", False)):
    94              with self.subTest(path=path):
    95                  self.assertEqual(self.scan('api = GraphClient("https://graph.instagram.com")\n'
    96                                             'api.post(' + repr(path) + ')\n'), (scope, True, False))
    97  
    98      def test_scope_collection_mutations_and_authorization_urls_are_refused(self):
    99          for code in ('scopes = ["read"]; scopes.append("custom.publish")',
   100                       'scopes.extend(["custom.publish"])', 'scopes.add("republish")',
   101                       'scopes.insert(0, "custom.publish")',
   102                       'url = "https://auth.example/?scope=custom.publish"',
   103                       'scope = re.sub("old", "custom.publish", "old")'):
   104              with self.subTest(code=code):
   105                  self.assertEqual(self.scan(code), (True, False, False))
   106  
   107      def test_posting_credential_setter_calls_are_refused(self):
   108          name = "INSTAGRAM_" + "ACCESS_" + "TOKEN"
   109          for code in ('os.putenv({name}, value)', 'os.environ.setdefault({name}, value)',
   110                       'os.environ.update({bare}=value)'):
   111              with self.subTest(code=code):
   112                  self.assertEqual(self.scan(code.format(name=repr(name), bare=name)), (False, False, True))
   113  
   114  
   115  if __name__ == "__main__":
   116      unittest.main()

 succeeded in 141ms:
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
    42      """Remove secret-like text: the shared scanner's redaction (known key shapes, assigned values quoted or not, bearer
    43      tokens), then this module's own patterns."""
    44      try:
    45          from _lib import secrets_scan
    46          text = secrets_scan.redact(text)
    47      except Exception:                  # the shared scanner is a bonus layer; the local patterns below always run
    48          pass
    49      return _SECRET.sub("[redacted]", text)
    50  
    51  
    52  def redact_argv(argv: list[str]) -> list[str]:
    53      """A command line for the record: each argument redacted, and the value that follows a credential flag
    54      (`--password x`; a bare short flag such as `-k` is not treated as a credential) replaced even when it has no secret shape of its own."""
    55      out: list[str] = []
    56      hide = False
    57      for a in argv:
    58          a = str(a)
    59          if hide:
    60              out.append("[redacted]")
    61              hide = False
    62              continue
    63          if _SECRET_FLAG.match(a):
    64              hide = True
    65              out.append(redact(a))
    66              continue
    67          if "=" in a and _SECRET_FLAG.match(a.split("=", 1)[0]):
    68              out.append(a.split("=", 1)[0] + "=[redacted]")
    69              continue
    70          out.append(redact(a))
    71      return out
    72  
    73  
    74  @dataclass
    75  class Cmd:
    76      argv: list[str]
    77      rc: int
    78      out: str
    79      secs: float
    80      timed_out: bool = False
    81      stdout: str | None = None     # stdout alone (`out` is stdout then stderr); None when only the combined text exists
    82      truncated: bool = False
    83  
    84      @property
    85      def ok(self) -> bool:
    86          return self.rc == 0 and not self.timed_out and not self.truncated
    87  
    88      def record(self) -> dict:
    89          out = redact(self.out)
    90          return {"argv": redact_argv(self.argv), "rc": self.rc, "secs": round(self.secs, 1),
    91                  "timed_out": self.timed_out, "truncated": self.truncated, "output_sha256": sha256_bytes(out.encode("utf-8", "replace")),
    92                  "output_tail": out[-TAIL:]}
    93  
    94      def lines(self) -> list[str]:
    95          return self.out.splitlines()
    96  
    97      def json(self) -> Any:
    98          """The last JSON document in the output (a whole-output document first, then the last line that parses).
    99          Stdout is tried on its own first, so a warning on stderr does not hide a multi-line JSON document."""
   100          if self.stdout is not None and self.stdout.strip():
   101              so = self.stdout.strip()
   102              try:
   103                  return json.loads(so)
   104              except ValueError:
   105                  pass
   106              i = so.find("{")
   107              if i >= 0:
   108                  try:
   109                      return json.JSONDecoder().raw_decode(so, i)[0]
   110                  except ValueError:
   111                      pass
   112          text = self.out.strip()
   113          try:
   114              return json.loads(text)
   115          except ValueError:
   116              pass
   117          start = text.find("\n{")
   118          while start != -1:
   119              try:
   120                  return json.loads(text[start + 1:])
   121              except ValueError:
   122                  start = text.find("\n{", start + 1)
   123          for ln in reversed(text.splitlines()):
   124              try:
   125                  return json.loads(ln)
   126              except ValueError:
   127                  continue
   128          raise ValueError("no JSON in the command output")
   129  
   130  
   131  class Shared:
   132      """State shared by every check of one run: the command cache and the prefetch pool."""
   133  
   134      def __init__(self, root: Path, run_id: str, acceptance: str = ACCEPT):
   135          if not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,63}", str(acceptance)):
   136              raise ValueError(f"bad run name {acceptance!r}: lower-case letters, digits and dashes only")
   137          self.root = root
   138          self.run_id = run_id
   139          self.acceptance = acceptance              # the --run name: A and O are derived from it, not fixed to acceptance-01
   140          self._cmds: dict[tuple, Future] = {}
   141          self._lock = threading.Lock()
   142          self.pool = ThreadPoolExecutor(max_workers=3, thread_name_prefix="verify-prefetch")
   143          self.results: dict[str, dict] = {}        # check id -> record, filled by the runner as checks finish
   144  
   145      def close(self) -> None:
   146          self.pool.shutdown(wait=False, cancel_futures=True)
   147  
   148  
   149  class Ctx:
   150      def __init__(self, shared: Shared, rid: str):
   151          self.shared = shared
   152          self.rid = rid
   153          self.root = shared.root
   154          self.O = self.root / "07-outputs" / shared.acceptance
   155          self.A = self.root / "08-audit" / shared.acceptance
   156          self.commands: list[dict] = []
   157          self.inputs: dict[str, str] = {}
   158          self.artefacts: list[str] = []
   159          self.notes: list[str] = []
   160          self.parse_errors: list[str] = []          # malformed evidence lines met by `jsonl`; `all_of` fails on any
   161          self._ran: set[tuple] = set()              # command keys this check already ran: a repeat runs again
   162          self.nocache = False                       # True: every command of this context runs fresh (a reproducibility pass)
   163  
   164      # ---- files -------------------------------------------------------------------------------------------
   165      def path(self, rel: str | Path) -> Path:
   166          p = Path(rel)
   167          # Legacy checks name acceptance-01 directly. Resolve those paths against the selected run.
   168          for legacy, selected in ((Path("07-outputs/acceptance-01"), self.O),
   169                                   (Path("08-audit/acceptance-01"), self.A)):
   170              if not p.is_absolute() and p.is_relative_to(legacy):
   171                  return selected / p.relative_to(legacy)
   172          return p if p.is_absolute() else self.root / p
   173  
   174      def rel(self, p: str | Path) -> str:
   175          try:
   176              return Path(p).resolve().relative_to(self.root.resolve()).as_posix()
   177          except ValueError:
   178              return str(p)
   179  
   180      def exists(self, rel: str | Path) -> bool:
   181          return self.path(rel).exists()
   182  
   183      def sha(self, rel: str | Path) -> str | None:
   184          p = self.path(rel)
   185          if not p.is_file():
   186              return None
   187          # Metadata can be restored after a same-size edit. Only the current bytes prove a manifest.
   188          h = sha256_file(p)
   189          self.inputs[self.rel(p)] = h
   190          return h
   191  
   192      def json(self, rel: str | Path, default: Any = None) -> Any:
   193          p = self.path(rel)
   194          if not p.is_file():
   195              return default
   196          self.sha(p)
   197          try:
   198              return json.loads(p.read_text(encoding="utf-8"))
   199          except (OSError, ValueError):
   200              return default
   201  
   202      def text(self, rel: str | Path, default: str = "") -> str:
   203          p = self.path(rel)
   204          if not p.is_file():
   205              return default
   206          self.sha(p)
   207          return p.read_text(encoding="utf-8", errors="replace")
   208  
   209      def jsonl(self, rel: str | Path, *, strict: bool = True) -> list[dict]:
   210          """The JSON object rows of a JSONL file. A non-empty line that does not parse to an object is left out and, when
   211          `strict`, recorded in `parse_errors`, which fails the check in `all_of` (a torn or planted row cannot hide)."""
   212          out = []
   213          for n, ln in enumerate(self.text(rel).splitlines(), 1):
   214              ln = ln.strip()
   215              if not ln:
   216                  continue
   217              try:
   218                  row = json.loads(ln)
   219              except ValueError:
   220                  row = None
   221              if isinstance(row, dict):
   222                  out.append(row)
   223              elif strict:
   224                  self.parse_errors.append(f"{self.rel(self.path(rel))}:{n}: not a JSON object: {redact(ln[:60])}")
   225          return out
   226  
   227      def files(self, rel: str, pattern: str = "*") -> list[Path]:
   228          base = self.path(rel)
   229          return sorted(p for p in base.glob(pattern) if p.is_file()) if base.is_dir() else []
   230  

 succeeded in 182ms:
     1  """HG1 scanner fixtures are inert text in temporary trees; no verifier is run."""
     2  import importlib.util
     3  import json
     4  import sys
     5  import tempfile
     6  import unittest
     7  from pathlib import Path
     8  from types import SimpleNamespace
     9  
    10  ENGINE = Path(__file__).resolve().parents[3]
    11  sys.path.insert(0, str(ENGINE / "03-pipelines"))
    12  spec = importlib.util.spec_from_file_location("hg1_scan_findings", ENGINE / "08-audit/checks/HG1.py")
    13  hg1 = importlib.util.module_from_spec(spec)
    14  spec.loader.exec_module(hg1)
    15  
    16  
    17  class HG1ScanFindings(unittest.TestCase):
    18      def setUp(self):
    19          tmp = tempfile.TemporaryDirectory()
    20          self.addCleanup(tmp.cleanup)
    21          self.base = Path(tmp.name)
    22          self.root = self.base / "engine"
    23          self.root.mkdir()
    24          self.ctx = SimpleNamespace(root=self.root, inputs={})
    25  
    26      def plant(self, name, text):
    27          path = self.root / name
    28          path.parent.mkdir(parents=True, exist_ok=True)
    29          path.write_text(text)
    30          return path
    31  
    32      def scan(self):
    33          scopes, apis, tokens, errors, _ = hg1._scan(self.ctx)
    34          self.assertEqual(errors, [])
    35          return bool(scopes), bool(apis), bool(tokens)
    36  
    37      def test_external_directory_symlink_configuration_is_inspected_and_hashed(self):
    38          target = self.base / "shared"
    39          target.mkdir()
    40          (self.root / "assets").symlink_to(target, target_is_directory=True)
    41          (target / "oauth.json").write_text('{"scope": "custom.publish"}')
    42          self.assertEqual(self.scan(), (True, False, False))
    43          self.assertIn("assets/oauth.json", self.ctx.inputs)
    44          name = "INSTAGRAM_" + "ACCESS_" + "TOKEN"
    45          (target / "oauth.json").write_text(json.dumps({name: "fixture"}))
    46          self.assertEqual(self.scan(), (False, False, True))
    47  
    48      def test_directory_cycle_fails_closed(self):
    49          (self.root / "loop").symlink_to(self.root, target_is_directory=True)
    50          self.assertTrue(hg1._scan(self.ctx)[3])
    51  
    52      def test_dangling_directory_link_fails_closed_without_a_config_suffix(self):
    53          (self.root / "assets").symlink_to(self.base / "missing", target_is_directory=True)
    54          self.assertTrue(hg1._scan(self.ctx)[3])
    55  
    56      def test_escaped_concatenated_and_bound_dictionary_credential_keys(self):
    57          name = "INSTAGRAM_" + "ACCESS_" + "TOKEN"
    58          escaped = '"' + ''.join('\\u%04x' % ord(c) for c in name) + '"'
    59          for key in (escaped, '"INSTAGRAM_" + "ACCESS_" + "TOKEN"', "credential_name"):
    60              with self.subTest(key=key):
    61                  self.plant("bin/probe.py", "credential_name = " + repr(name) + "\noptions = {" + key + ': "fixture"}\n')
    62                  self.assertEqual(self.scan(), (False, False, True))
    63  
    64      def test_non_python_inline_and_multiline_scope_assignments(self):
    65          for ext in sorted(hg1.SOURCE - {".py"}):
    66              for code in ('const options = {scope: "custom.publish"};',
    67                           'options["scopes"] = [\n "read",\n "vendor:publish:items"\n];',
    68                           'const options = {"scope": "custom.\\u0070ublish"};',
    69                           'OAUTH_SCOPES=custom.publish\n'):
    70                  with self.subTest(ext=ext, code=code):
    71                      path = self.plant("bin/probe" + ext, code)
    72                      self.assertEqual(self.scan(), (True, False, False))
    73                      path.unlink()
    74  
    75      def test_non_python_diagnostic_strings_are_not_scope_assignments(self):
    76          for ext in sorted(hg1.SOURCE - {".py"}):
    77              path = self.plant("bin/probe" + ext, 'message = \'scope: "custom.publish"\';\n')
    78              self.assertEqual(self.scan(), (False, False, False))
    79              path.unlink()
    80  
    81      def test_shell_scope_url_and_line_boundaries(self):
    82          self.plant("bin/probe.sh", "OAUTH_SCOPE=https://auth.example/custom.publish\n")
    83          self.assertEqual(self.scan(), (True, False, False))
    84          self.plant("bin/probe.sh", 'OAUTH_SCOPE=read\nmessage="custom.publish"\n')
    85          self.assertEqual(self.scan(), (False, False, False))
    86  
    87      def test_constant_bound_read_methods_are_allowed(self):
    88          for method in ("GET", "HEAD", "OPTIONS"):
    89              for call in ('requests.request(method, URL)', 'requests.request(url=URL, method=method)',
    90                           'urllib.request.Request(URL, method=method)'):
    91                  with self.subTest(method=method, call=call):
    92                      self.plant("bin/probe.py", 'URL = "https://graph.instagram.com/me"\nmethod = ' + repr(method) + '\n' + call)
    93                      self.assertEqual(self.scan(), (False, False, False))
    94  
    95      def test_unknown_and_mutating_bound_methods_remain_blocked(self):
    96          for binding in ('"POST"', 'choose_method("GET")', 'os.environ.get("METHOD", "GET")'):
    97              with self.subTest(binding=binding):
    98                  self.plant("bin/probe.py", 'URL = "https://graph.instagram.com/me"\nmethod = ' + binding + '\nrequests.request(method, URL)')
    99                  self.assertEqual(self.scan(), (False, True, False))
   100  
   101      def test_conditional_method_and_parameter_are_not_assumed_read_only(self):
   102          for code in ('method = "GET"\nif condition:\n    method = "POST"\nrequests.request(method, URL)',
   103                       'method = "GET"\ndef fetch(method):\n    requests.request(method, URL)',
   104                       'from config import method\ndef unused():\n    method = "GET"\nrequests.request(method, URL)'):
   105              self.plant("bin/probe.py", 'URL = "https://graph.instagram.com/me"\n' + code)
   106              self.assertEqual(self.scan(), (False, True, False))
   107  
   108      def test_diagnostic_json_is_not_a_scope_setting(self):
   109          for ext in (".json", ".jsonl"):
   110              path = self.plant("08-audit/findings" + ext, json.dumps({"message": "forbidden scope pages_manage_posts"}))
   111              self.assertEqual(self.scan(), (False, False, False))
   112              path.unlink()
   113  
   114      def test_named_posting_scopes_in_configuration_remain_blocked(self):
   115          for scope in ("pages_manage_posts", "w_member_social", "tweet.write", "custom.publish"):
   116              self.plant("data/oauth.json", json.dumps({"oauth": {"scopes": [scope]}}))
   117              self.assertEqual(self.scan(), (True, False, False))
   118  
   119      def test_authorization_urls_and_permission_lists_remain_blocked(self):
   120          for config in ({"oauth": {"authorization_url": "https://auth.example/?scope=custom.publish"}},
   121                         {"oauth": {"permissions": ["read", "tweet.write"]}},
   122                         ["read", "w_member_social"]):
   123              self.plant("data/oauth.json", json.dumps(config))
   124              self.assertEqual(self.scan(), (True, False, False))
   125  
   126  
   127  if __name__ == "__main__":
   128      unittest.main()

codex
HG1 has an independent byte scan and tests that parse inert fixtures. I’m checking whether their coverage is enough to support the gate’s pass result, especially for unsupported request forms and harmless code that could be rejected.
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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg1_review_regressions.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg1_request_config.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg1_destination_findings.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/gate/forbidden.json' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg1_browser_and_curl_sinks.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 49ms:
     1  """HG1 parses inert request and scope fixtures; no verifier or request is executed."""
     2  import importlib.util
     3  import sys
     4  import tempfile
     5  import unittest
     6  from pathlib import Path
     7  from types import SimpleNamespace
     8  
     9  ENGINE = Path(__file__).resolve().parents[3]
    10  sys.path.insert(0, str(ENGINE / "03-pipelines"))
    11  spec = importlib.util.spec_from_file_location("hg1_request_config", ENGINE / "08-audit/checks/HG1.py")
    12  hg1 = importlib.util.module_from_spec(spec)
    13  spec.loader.exec_module(hg1)
    14  
    15  
    16  class HG1RequestConfig(unittest.TestCase):
    17      def scan(self, code, suffix="js", expected_errors=False):
    18          with tempfile.TemporaryDirectory() as tmp:
    19              root = Path(tmp)
    20              path = root / "bin" / ("probe." + suffix)
    21              path.parent.mkdir()
    22              path.write_text(code)
    23              scopes, apis, tokens, errors, count = hg1._scan(SimpleNamespace(root=root, inputs={}))
    24              self.assertEqual(bool(errors), expected_errors)
    25              self.assertEqual(count, 0 if expected_errors else 1)
    26              return bool(scopes), bool(apis), bool(tokens)
    27  
    28      def test_javascript_configuration_object_posts_are_refused(self):
    29          for call in ("axios", "axios.request", "request", "http.request", "https.request"):
    30              for method in ("POST", "PUT", "PATCH", "DELETE"):
    31                  with self.subTest(call=call, method=method):
    32                      self.assertEqual(self.scan(call + '({method:"' + method + '", '
    33                                                 'url:"https://graph.facebook.com/me/feed", '
    34                                                 'data:{message:"fixture"}});'), (False, True, False))
    35  
    36      def test_configuration_object_reads_and_unrelated_posts_are_allowed(self):
    37          for call in ("axios", "axios.request", "request", "http.request"):
    38              for method in ("GET", "HEAD", "OPTIONS"):
    39                  self.assertEqual(self.scan(call + '({method:"' + method + '", '
    40                                             'url:"https://graph.facebook.com/me/feed"});'), (False, False, False))
    41              self.assertEqual(self.scan(call + '({method:"POST", url:"https://example.invalid/cache"});'),
    42                               (False, False, False))
    43  
    44      def test_configuration_destinations_and_methods_resolve_constants(self):
    45          for call in ("axios", "axios.request", "request"):
    46              for host, refused in (("graph.facebook.com", True), ("example.invalid", False)):
    47                  code = 'const url="https://' + host + '/me/feed"; const verb="POST"; '
    48                  self.assertEqual(self.scan(code + call + '({url, method:verb});'), (False, refused, False))
    49                  self.assertEqual(self.scan(code + 'const config={url, method:verb}; ' + call + '(config);'),
    50                                   (False, refused, False))
    51  
    52      def test_unknown_configuration_methods_and_destinations_stay_closed(self):
    53          for code in ('axios({method:choose(), url:"https://graph.facebook.com/me/feed"})',
    54                       'axios({method:"POST", url:choose()})',
    55                       'axios({url:"https://graph.facebook.com/me/feed", ...options})',
    56                       'axios({url:"https://graph.facebook.com/me/feed", method:"GET", ...options})',
    57                       'axios({url:"https://example.invalid", ...options, method:"POST"})',
    58                       'axios({url:"https://example.invalid", method:"POST", [field]:value})',
    59                       'axios({baseURL:"https://graph.facebook.com", url:"/me/feed", method:"POST"})'):
    60              with self.subTest(code=code):
    61                  self.assertEqual(self.scan(code), (False, True, False))
    62  
    63      def test_curl_multipart_options_imply_post(self):
    64          for flag in ("-F message=fixture", "-Fmessage=fixture", "--form message=fixture",
    65                       "--form=message=fixture", "--form-string message=fixture"):
    66              with self.subTest(flag=flag):
    67                  self.assertEqual(self.scan('curl ' + flag + ' https://graph.facebook.com/me/feed', "sh"),
    68                                   (False, True, False))
    69                  self.assertEqual(self.scan('curl ' + flag + ' https://example.invalid/cache', "sh"),
    70                                   (False, False, False))
    71                  self.assertEqual(self.scan('curl -X GET ' + flag + ' https://graph.facebook.com/me/feed', "sh"),
    72                                   (False, False, False))
    73  
    74      def test_static_scope_concatenations_are_refused(self):
    75          for expr in ('["custom."+"pub"+"lish"]', '["custom." + ("pub" + "lish")]',
    76                       '[`custom.` + `pub` + `lish`]', '["custom." + "p\\u0075b" + "lish"]'):
    77              for suffix in ("js", "ts", "mjs", "html"):
    78                  with self.subTest(expr=expr, suffix=suffix):
    79                      self.assertEqual(self.scan('const scopes=' + expr + '; oauth.authorize({scopes});', suffix),
    80                                       (True, False, False))
    81  
    82      def test_scope_fragments_and_diagnostic_text_are_allowed(self):
    83          for code in ('const scopes=["pub", "lish"]; oauth.authorize({scopes});',
    84                       'const scopes=["read"+".profile"]; oauth.authorize({scopes});',
    85                       'const message=\'scopes=["custom."+"pub"+"lish"]\';'):
    86              self.assertEqual(self.scan(code), (False, False, False))
    87  
    88      def test_ini_scope_and_permission_values_are_inspected(self):
    89          for suffix in ("ini", "cfg", "conf"):
    90              for key in ("permissions", "permission", "scopes", "scope"):
    91                  for scope in ("custom.publish", "pages_manage_posts", "tweet.write"):
    92                      with self.subTest(suffix=suffix, key=key, scope=scope):
    93                          self.assertEqual(self.scan('[oauth]\n' + key + '=' + scope + '\n', suffix),
    94                                           (True, False, False))
    95              self.assertEqual(self.scan('[oauth]\npermissions=read.profile\nmessage=custom.publish\n', suffix),
    96                               (False, False, False))
    97              self.assertEqual(self.scan('[oauth]\npermissions=read\n    custom.publish\n', suffix),
    98                               (True, False, False))
    99  
   100      def test_ini_interpolation_is_resolved_and_malformed_config_fails(self):
   101          self.assertEqual(self.scan('[DEFAULT]\nrequested=custom.publish\n[oauth]\npermissions=%(requested)s\n', "ini"),
   102                           (True, False, False))
   103          self.scan('[oauth]\npermissions=custom.publish\npermissions=read\n', "ini", expected_errors=True)
   104          self.scan('[oauth\npermissions=read\n', "ini", expected_errors=True)
   105  
   106      def test_unrelated_constant_bound_posts_are_allowed(self):
   107          for declaration in ('const url="https://example.invalid/cache";',
   108                              'const url="https://example.invalid/cache"\n',
   109                              'const base="https://example.invalid"; const url=(base + "/cache");'):
   110              for call in ('fetch(url,{method:"POST"});', 'axios.post(url,{});',
   111                           'new Request(url,{method:"POST"});'):
   112                  with self.subTest(declaration=declaration, call=call):
   113                      self.assertEqual(self.scan(declaration + call), (False, False, False))
   114  
   115      def test_constants_cannot_hide_social_or_unknown_destinations(self):
   116          for code in ('const url="https://graph.facebook.com/me/feed"; fetch(url,{method:"POST"});',
   117                       'const url=choose(); fetch(url,{method:"POST"});',
   118                       'const url="https://example.invalid/cache"; function send(url) {fetch(url,{method:"POST"});}',
   119                       'const url="https://example.invalid/cache"; const send=url=>fetch(url,{method:"POST"});',
   120                       'const url="https://example.invalid/cache"; {const url=choose(); fetch(url,{method:"POST"});}',
   121                       'const url=other; const other=url; fetch(url,{method:"POST"});'):
   122              self.assertEqual(self.scan(code), (False, True, False))
   123  
   124      def test_bound_configuration_mutations_and_aliases_remain_closed(self):
   125          prefix = 'const config={url:"https://example.invalid",method:"POST"}; '
   126          for change in ('config.url="https://graph.facebook.com/me/feed"; ',
   127                         'const alias=config; alias.url="https://graph.facebook.com/me/feed"; ',
   128                         'mutate(config); '):
   129              self.assertEqual(self.scan(prefix + change + 'axios(config);'), (False, True, False))
   130          self.assertEqual(self.scan(prefix + 'axios(config, mutate(config));'), (False, True, False))
   131  
   132      def test_accessors_and_unbraced_loop_bindings_remain_closed(self):
   133          for code in ('axios({url:"https://graph.facebook.com/me/feed", get method(){return "POST";}});',
   134                       'const url="https://example.invalid"; for (const url of targets) fetch(url,{method:"POST"});',
   135                       'const url="https://example.invalid"; for (const {url} of targets) fetch(url,{method:"POST"});',
   136                       'const url="https://example.invalid"; with (options) fetch(url,{method:"POST"});'):
   137              self.assertEqual(self.scan(code), (False, True, False))
   138  
   139      def test_axios_url_options_bind_the_method_to_its_destination(self):
   140          for host, refused in (("graph.facebook.com", True), ("example.invalid", False)):
   141              prefix = 'const url="https://' + host + '/me/feed"; '
   142              self.assertEqual(self.scan(prefix + 'axios(url,{method:"POST"});'), (False, refused, False))
   143              self.assertEqual(self.scan(prefix + 'axios(url);'), (False, False, False))
   144  
   145      def test_bound_static_scopes_and_permissions_are_refused(self):
   146          for field in ("scopes", "permissions"):
   147              for code in ('const requested="custom."+"pub"+"lish"; const ' + field + '=[requested];',
   148                           'const prefix="pub"; const ' + field + '=[prefix + "lish"];',
   149                           'const ' + field + '=["custom."+"pub"+"lish"];',
   150                           'const prefix="pub"; const prefix="read"; const ' + field + '=[prefix+"lish"];'):
   151                  self.assertEqual(self.scan(code + 'oauth.authorize({' + field + '});'), (True, False, False))
   152  
   153  
   154  if __name__ == "__main__":
   155      unittest.main()

 succeeded in 183ms:
     1  """HG1 parses inert browser and curl fixtures; no request or verifier runs."""
     2  import importlib.util
     3  import sys
     4  import tempfile
     5  import unittest
     6  from pathlib import Path
     7  from types import SimpleNamespace
     8  
     9  ENGINE = Path(__file__).resolve().parents[3]
    10  sys.path.insert(0, str(ENGINE / "03-pipelines"))
    11  spec = importlib.util.spec_from_file_location("hg1_browser_curl", ENGINE / "08-audit/checks/HG1.py")
    12  hg1 = importlib.util.module_from_spec(spec)
    13  spec.loader.exec_module(hg1)
    14  
    15  
    16  class HG1BrowserAndCurlSinks(unittest.TestCase):
    17      def scan(self, code, suffix="js"):
    18          with tempfile.TemporaryDirectory() as tmp:
    19              root = Path(tmp)
    20              path = root / "bin" / ("probe." + suffix)
    21              path.parent.mkdir()
    22              path.write_text(code)
    23              scopes, apis, tokens, errors, count = hg1._scan(SimpleNamespace(root=root, inputs={}))
    24              self.assertEqual(errors, [])
    25              self.assertEqual(count, 1)
    26              self.assertFalse(scopes or tokens)
    27              return bool(apis)
    28  
    29      def test_xhr_open_send_pairs_refuse_social_writes(self):
    30          for declaration in ("const", "let", "var"):
    31              for method in ("POST", "PUT", "PATCH", "DELETE"):
    32                  with self.subTest(declaration=declaration, method=method):
    33                      code = declaration + ' xhr = new XMLHttpRequest(); xhr.open("' + method
    34                      code += '", "https://graph.facebook.com/me/feed"); xhr.send(body);'
    35                      self.assertTrue(self.scan(code))
    36                      self.assertTrue(self.scan("<script>" + code + "</script>", "html"))
    37  
    38      def test_xhr_constants_and_unresolved_requests_stay_closed(self):
    39          for method, url in (('"POST"', '"https://graph" + ".facebook.com/me/feed"'),
    40                              ("chooseMethod()", '"https://graph.facebook.com/me/feed"'),
    41                              ('"POST"', "chooseUrl()")):
    42              self.assertTrue(self.scan('const xhr = new XMLHttpRequest(); const verb = ' + method
    43                                        + '; const url = ' + url + '; xhr.open(verb, url); xhr.send();'))
    44  
    45      def test_xhr_reads_unrelated_writes_and_unsent_requests_are_allowed(self):
    46          for method in ("GET", "HEAD", "OPTIONS"):
    47              self.assertFalse(self.scan('const xhr = new XMLHttpRequest(); xhr.open("' + method
    48                                         + '", "https://graph.facebook.com/me/feed"); xhr.send();'))
    49          self.assertFalse(self.scan('const xhr = new XMLHttpRequest(); '
    50                                     'xhr.open("POST", "https://example.invalid/cache"); xhr.send(body);'))
    51          self.assertFalse(self.scan('const xhr = new XMLHttpRequest(); '
    52                                     'xhr.open("POST", "https://graph.facebook.com/me/feed");'))
    53          self.assertFalse(self.scan('const a = new XMLHttpRequest(); const b = new XMLHttpRequest(); '
    54                                     'a.open("POST", "https://graph.facebook.com/me/feed"); '
    55                                     'b.open("GET", "https://graph.facebook.com/me/feed"); b.send();'))
    56  
    57      def test_beacons_are_implicit_posts(self):
    58          for receiver in ("navigator", "window.navigator", "globalThis.navigator"):
    59              self.assertTrue(self.scan(receiver + '.sendBeacon("https://graph.facebook.com/me/feed", body);'))
    60              self.assertFalse(self.scan(receiver + '.sendBeacon("https://example.invalid/cache", body);'))
    61              self.assertTrue(self.scan(receiver + '.sendBeacon(destination, body);'))
    62          self.assertTrue(self.scan('const url="https://graph.facebook.com/me/feed"; navigator.sendBeacon(url, body);'))
    63  
    64      def test_native_collection_deletes_are_not_http_requests(self):
    65          for constructor in ("Map", "Set", "WeakMap", "WeakSet"):
    66              for declaration in ("const", "let", "var"):
    67                  for key in ('"expired"', '"https://graph.facebook.com/me/feed"', "key"):
    68                      with self.subTest(constructor=constructor, declaration=declaration, key=key):
    69                          self.assertFalse(self.scan(declaration + ' cache = new ' + constructor + '(); cache.delete(' + key + ');'))
    70              self.assertFalse(self.scan('const url="https://graph.facebook.com/me/feed"; '
    71                                         'const cache = new ' + constructor + '(); cache.delete("expired");'))
    72  
    73      def test_http_deletes_and_collection_method_overrides_stay_closed(self):
    74          for prefix in ('const cache = axios;', 'const cache = new Map(); cache.delete = axios.delete;',
    75                         'const cache = new Map(); mutate(cache);',
    76                         'let cache = new Map(); cache = axios;',
    77                         'const Map = HttpClient; const cache = new Map();'):
    78              self.assertTrue(self.scan(prefix + ' cache.delete("https://graph.facebook.com/me/feed");'))
    79          self.assertTrue(self.scan('const cache = new Map(); cache.delete("expired"); '
    80                                    'axios.delete("https://graph.facebook.com/me/feed");'))
    81  
    82      def test_combined_curl_options_detect_explicit_and_implicit_writes(self):
    83          for options in ('-sX POST', '-sXPOST', '-fsSX PATCH', '-LsX DELETE', '-sd body',
    84                          '-sdbody', '-sF message=fixture', '-sT fixture', '-GX POST -d body',
    85                          '-X POST -G -d body'):
    86              with self.subTest(options=options):
    87                  self.assertTrue(self.scan('curl ' + options + ' https://graph.facebook.com/me/feed', "sh"))
    88                  self.assertFalse(self.scan('curl ' + options + ' https://example.invalid/cache', "sh"))
    89  
    90      def test_curl_read_flags_and_option_arguments_do_not_invent_writes(self):
    91          for options in ('-sX GET', '-sXHEAD', '-fsSI', '-sG -d body', '-sd body -G',
    92                          '-sH "X: POST"', '-soXPOST', '-sA "-XPOST"'):
    93              with self.subTest(options=options):
    94                  self.assertFalse(self.scan('curl ' + options + ' https://graph.facebook.com/me/feed', "sh"))
    95          self.assertTrue(self.scan('curl -sd "-X GET" https://graph.facebook.com/me/feed', "sh"))
    96  
    97  
    98  if __name__ == "__main__":
    99      unittest.main()

 succeeded in 219ms:
     1  """HG1 destinations are parsed from inert fixtures in temporary engine trees."""
     2  import importlib.util
     3  import json
     4  import sys
     5  import tempfile
     6  import unittest
     7  from pathlib import Path
     8  from types import SimpleNamespace
     9  
    10  ENGINE = Path(__file__).resolve().parents[3]
    11  sys.path.insert(0, str(ENGINE / "03-pipelines"))
    12  spec = importlib.util.spec_from_file_location("hg1_destinations", ENGINE / "08-audit/checks/HG1.py")
    13  hg1 = importlib.util.module_from_spec(spec)
    14  spec.loader.exec_module(hg1)
    15  
    16  
    17  class HG1DestinationFindings(unittest.TestCase):
    18      def scan(self, code, name="bin/probe.py"):
    19          with tempfile.TemporaryDirectory() as tmp:
    20              root = Path(tmp)
    21              path = root / name
    22              path.parent.mkdir(parents=True)
    23              path.write_text(code)
    24              scopes, apis, tokens, errors, count = hg1._scan(SimpleNamespace(root=root, inputs={}))
    25              self.assertEqual(errors, [])
    26              self.assertEqual(count, 1)
    27              return bool(scopes), bool(apis), bool(tokens)
    28  
    29      def test_static_formatting_resolves_publish_destinations(self):
    30          for expr in ('"https://%s.facebook.com/me/feed" % "graph"',
    31                       '"https://%s.%s/me/feed" % ("graph", "facebook.com")',
    32                       '"https://%(host)s.facebook.com/me/feed" % {"host": "graph"}',
    33                       '"https://{}.facebook.com/me/feed".format("graph")',
    34                       '"https://{host}.facebook.com/me/feed".format(host="graph")',
    35                       '"https://{0}.{1}/me/feed".format("graph", "facebook.com")',
    36                       '"".join(["https://graph", ".facebook.com/me/feed"])'):
    37              with self.subTest(expr=expr):
    38                  self.assertEqual(self.scan("requests.post(" + expr + ")"), (False, True, False))
    39  
    40      def test_safe_formatted_destination_with_numeric_path_is_allowed(self):
    41          self.assertEqual(self.scan('requests.post("https://{}.invalid/1234567890".format("example"))'),
    42                           (False, False, False))
    43  
    44      def test_excessive_format_width_fails_closed(self):
    45          for expression in ('"https://{:1000000000}.facebook.com".format("graph")',
    46                             '"https://%1000000000s.facebook.com" % "graph"',
    47                             '"https://{0:{1}}.facebook.com".format("graph", "1000000000")'):
    48              with self.assertRaises(ValueError):
    49                  hg1._python('requests.post(' + expression + ')')
    50  
    51      def test_conditional_replacement_preserves_original_destination(self):
    52          for branch in ('if condition:\n    url = "https://example.invalid"',
    53                         'for item in items:\n    url = "https://example.invalid"',
    54                         'try:\n    may_raise()\n    url = "https://example.invalid"\nexcept Exception:\n    pass'):
    55              with self.subTest(branch=branch):
    56                  self.assertEqual(self.scan('url = "https://graph.facebook.com"\n' + branch +
    57                                             '\nrequests.post(url + "/me/feed")'), (False, True, False))
    58  
    59      def test_branch_alternatives_survive_formatting(self):
    60          self.assertEqual(self.scan('host = "graph"\nif condition:\n    host = "safe"\n'
    61                                     'requests.post("https://{}.facebook.com/me/feed".format(host))'),
    62                           (False, True, False))
    63  
    64      def test_sibling_and_nested_function_bindings_do_not_replace_outer_url(self):
    65          for code in ('url = "https://graph.facebook.com"\ndef unused():\n    url = "https://example.invalid"\n'
    66                       'requests.post(url + "/me/feed")',
    67                       'def send():\n    url = "https://graph.facebook.com"\n'
    68                       '    def unused():\n        url = "https://example.invalid"\n'
    69                       '    requests.post(url + "/me/feed")',
    70                       'def send():\n    url = "https://graph.facebook.com"\n    requests.post(url)\n'
    71                       'def unused():\n    url = "https://example.invalid"'):
    72              with self.subTest(code=code):
    73                  self.assertEqual(self.scan(code), (False, True, False))
    74  
    75      def test_lexical_shadow_and_unconditional_safe_replacement_are_allowed(self):
    76          for code in ('url = "https://graph.facebook.com"\ndef cache():\n'
    77                       '    url = "https://example.invalid"\n    requests.post(url)',
    78                       'url = "https://graph.facebook.com"\nurl = "https://example.invalid"\nrequests.post(url)',
    79                       'def unused():\n    url = "https://graph.facebook.com"\n'
    80                       'url = "https://example.invalid"\nrequests.post(url)'):
    81              self.assertEqual(self.scan(code), (False, False, False))
    82  
    83      def test_parameter_defaults_are_scanned_for_scope_settings(self):
    84          for signature in ('scopes=("custom.publish",)', '*, scopes=("custom.publish",)',
    85                            'scope="custom.publish", /'):
    86              self.assertEqual(self.scan('def login(' + signature + '):\n    oauth.authorize(scopes=scope' +
    87                                         ('s' if 'scopes' in signature else '') + ')'), (True, False, False))
    88          self.assertEqual(self.scan('login = lambda scopes=("custom.publish",): oauth.authorize(scopes=scopes)'),
    89                           (True, False, False))
    90  
    91      def test_bound_defaults_and_read_scope_defaults(self):
    92          self.assertEqual(self.scan('default = ("custom.publish",)\ndef login(scopes=default):\n'
    93                                     '    oauth.authorize(scopes=scopes)'), (True, False, False))
    94          self.assertEqual(self.scan('def login(scopes=("read",)):\n    oauth.authorize(scopes=scopes)'),
    95                           (False, False, False))
    96  
    97      def test_defaults_use_the_enclosing_scope(self):
    98          self.assertEqual(self.scan('default = ("custom.publish",)\ndef login(scopes=default):\n'
    99                                     '    default = ("read",)\n    oauth.authorize(scopes=scopes)'),
   100                           (True, False, False))
   101          self.assertEqual(self.scan('async def login(requested=("custom.publish",)):\n'
   102                                     '    oauth.authorize(scopes=requested)'), (True, False, False))
   103  
   104      def test_javascript_dynamic_requests_fail_closed(self):
   105          for ext in ("js", "mjs", "cjs", "ts", "tsx", "jsx", "html"):
   106              for options in ('{method: verb, body: "{}"}', 'options', '{...options}', '{["method"]: verb}'):
   107                  code = 'const base = "https://graph.facebook.com"; const verb = "POST";\n'
   108                  code += 'fetch(base + "/me/feed", ' + options + ');'
   109                  with self.subTest(ext=ext, options=options):
   110                      self.assertEqual(self.scan(code, "bin/probe." + ext), (False, True, False))
   111  
   112      def test_unresolved_javascript_destination_is_not_assumed_safe(self):
   113          self.assertEqual(self.scan('const base = "https://graph" + ".facebook.com";\n'
   114                                     'fetch(base + "/me/feed", {method: "POST"});', "bin/probe.js"),
   115                           (False, True, False))
   116  
   117      def test_javascript_literal_writes_and_unrelated_requests(self):
   118          for call in ('fetch("https://graph.facebook.com/me/feed", {method: "POST"})',
   119                       'axios.post("https://graph.facebook.com/me/feed", {})',
   120                       'fetch(new Request("https://graph.facebook.com/me/feed", {method: "POST"}))',
   121                       'fetch("https://graph.facebook.com" + "/me/feed", {method: "POST"})'):
   122              self.assertEqual(self.scan(call, "bin/probe.js"), (False, True, False))
   123          self.assertEqual(self.scan('const base = "https://graph.facebook.com";\n'
   124                                     'fetch(base + "/me/feed");\n'
   125                                     'fetch("https://example.invalid/cache", {method: "POST"});', "bin/probe.js"),
   126                           (False, False, False))
   127  
   128      def test_diagnostic_api_urls_are_not_executable_calls(self):
   129          url = "https://graph.facebook.com/me/feed"
   130          for name, text in (("08-audit/findings.json", json.dumps({"message": "rejected " + url})),
   131                             ("08-audit/findings.jsonl", json.dumps({"message": "rejected " + url}) + "\n"),
   132                             ("bin/probe.py", 'message = "rejected ' + url + '"'),
   133                             ("bin/probe.js", 'console.warn("rejected ' + url + '");'),
   134                             ("bin/probe.sh", 'echo "rejected ' + url + '"')):
   135              with self.subTest(name=name):
   136                  self.assertEqual(self.scan(text, name), (False, False, False))
   137  
   138      def test_html_scans_executable_scripts_and_handlers(self):
   139          url = "https://graph.facebook.com/me/feed"
   140          self.assertEqual(self.scan('<p>Rejected ' + url + '</p><style>p { color: #fff; }</style>', "bin/probe.html"),
   141                           (False, False, False))
   142          self.assertEqual(self.scan('<script>fetch("' + url + '", {method: "POST"});</script>', "bin/probe.html"),
   143                           (False, True, False))
   144          self.assertEqual(self.scan('<button onclick=\'fetch("' + url + '", {method: "POST"})\'>Go</button>', "bin/probe.html"),
   145                           (False, True, False))
   146  
   147      def test_read_only_feed_requests_are_allowed(self):
   148          for method in ("GET", "HEAD", "OPTIONS"):
   149              for call in ('requests.' + method.lower() + '(URL)', 'requests.request("' + method + '", URL)',
   150                           'urllib.request.Request(URL, method="' + method + '")'):
   151                  self.assertEqual(self.scan('URL="https://graph.facebook.com/me/feed"\n' + call),
   152                                   (False, False, False))
   153              self.assertEqual(self.scan('fetch("https://graph.facebook.com/me/feed", {method: "' + method + '"})',
   154                                         "bin/probe.js"), (False, False, False))
   155          self.assertEqual(self.scan('curl https://graph.facebook.com/me/feed', "bin/probe.sh"), (False, False, False))
   156  
   157      def test_shell_multiline_write_and_explicit_get(self):
   158          self.assertEqual(self.scan('curl \\\n --data fixture https://graph.facebook.com/me/feed', "bin/probe.sh"),
   159                           (False, True, False))
   160          for options in ('-G --data fixture', '-X GET --data fixture', '--data fixture -X GET'):
   161              self.assertEqual(self.scan('curl ' + options + ' https://graph.facebook.com/me/feed', "bin/probe.sh"),
   162                               (False, False, False))
   163  
   164      def test_conditional_client_base_preserves_all_destinations(self):
   165          self.assertTrue(self.scan('base = "https://api.x.com"\nif condition:\n'
   166                                    '    base = "https://example.invalid"\n'
   167                                    'client = httpx.Client(base_url=base)\nclient.post("/2/tweets")')[1])
   168  
   169      def test_other_publish_api_calls_remain_blocked(self):
   170          for url in ('https://api.x.com/2/tweets', 'https://api.linkedin.com/rest/posts',
   171                      'https://open.tiktokapis.com/v2/post/publish', 'https://www.googleapis.com/upload/youtube/v3/videos'):
   172              self.assertTrue(self.scan('requests.post(' + repr(url) + ')')[1])
   173              self.assertTrue(self.scan('fetch(' + json.dumps(url) + ', {method: "POST"})', "bin/probe.js")[1])
   174  
   175  
   176  if __name__ == "__main__":
   177      unittest.main()

 succeeded in 207ms:
     1  {
     2    "version": 1,
     3    "note": "Data for `engine gate scan` (HG1, B1). The engine has no way to publish: no publish scope, no publish call, no post command, no approve-write command. This file is the only place these strings may appear in code or config; it is excluded from the scan, nothing else is.",
     4    "scan_roots": ["bin", "02-stack", "03-pipelines", "04-agents", "05-brand", "06-templates"],
     5    "scan_suffixes": [".py", ".sh", ".js", ".mjs", ".cjs", ".ts", ".tsx", ".json", ".toml", ".yaml", ".yml", ".cfg", ".ini", ".env"],
     6    "skip_dirs": ["__pycache__", "node_modules", ".git", ".venv", "dist", "build"],
     7    "excluded_paths": ["03-pipelines/gate/forbidden.json"],
     8    "max_file_bytes": 2000000,
     9    "cli_forbidden_names": ["post", "publish"],
    10    "cli_forbidden_pairs": [["approve", "write"]],
    11    "code_patterns": [
    12      {"id": "scope.linkedin", "regex": "\\bw_member_social\\b|\\bw_organization_social\\b", "why": "LinkedIn publish scope"},
    13      {"id": "scope.instagram", "regex": "\\binstagram_content_publish\\b|\\bpages_manage_posts\\b|\\bpublish_actions\\b|\\bpublish_video\\b", "why": "Meta publish scope"},
    14      {"id": "scope.tiktok", "regex": "\\bvideo\\.publish\\b|\\bvideo\\.upload\\b", "why": "TikTok publish scope"},
    15      {"id": "scope.x", "regex": "\\btweet\\.write\\b", "why": "X publish scope"},
    16      {"id": "scope.youtube", "regex": "auth/youtube\\.(upload|force-ssl)\\b|auth/youtube(?![.\\w])", "why": "YouTube write scope"},
    17      {"id": "call.meta", "regex": "/media_publish\\b", "why": "Instagram publish call"},
    18      {"id": "call.x", "regex": "api\\.(twitter|x)\\.com/(2|1\\.1)/(tweets|statuses/update)|upload\\.twitter\\.com", "why": "X post call"},
    19      {"id": "call.youtube", "regex": "googleapis\\.com/upload/youtube", "why": "YouTube upload call"},
    20      {"id": "call.tiktok", "regex": "open\\.tiktokapis\\.com/v2/post/publish", "why": "TikTok publish call"},
    21      {"id": "call.linkedin", "regex": "api\\.linkedin\\.com/(v2|rest)/(ugcPosts|posts|assets)", "why": "LinkedIn post call"},
    22      {"id": "call.smtp", "regex": "\\bsmtplib\\b|\\bsendmail\\b|api\\.sendgrid\\.com|api\\.mailgun\\.net|api\\.resend\\.com|gmail\\.googleapis\\.com/gmail/v1/users/[^\"'\\s]*/messages/send", "why": "mail send call"},
    23      {"id": "cmd.post", "regex": "\\bengine(\\.py)?\\s+post\\b|add_parser\\(\\s*[\"']post[\"']|add_parser\\(\\s*[\"']publish[\"']", "why": "a post command"},
    24      {"id": "cmd.approve-write", "regex": "\\bapprove\\s+write\\b|add_parser\\(\\s*[\"']write[\"']", "why": "an approve-write command"}
    25    ],
    26    "mail_binaries": ["sendmail", "mail", "mailx", "Mail", "mutt", "msmtp", "ssmtp", "postdrop"],
    27    "publish_credential_env": [
    28      "META_ACCESS_TOKEN", "INSTAGRAM_ACCESS_TOKEN", "FACEBOOK_ACCESS_TOKEN", "FACEBOOK_APP_SECRET", "TIKTOK_ACCESS_TOKEN",
    29      "TIKTOK_CLIENT_SECRET", "YOUTUBE_API_KEY", "YOUTUBE_REFRESH_TOKEN", "YOUTUBE_CLIENT_SECRET", "LINKEDIN_ACCESS_TOKEN",
    30      "LINKEDIN_CLIENT_SECRET", "X_API_KEY", "X_API_SECRET", "X_ACCESS_TOKEN", "TWITTER_API_KEY", "TWITTER_BEARER_TOKEN",
    31      "SMTP_PASSWORD", "SENDGRID_API_KEY", "MAILGUN_API_KEY", "RESEND_API_KEY", "GMAIL_REFRESH_TOKEN", "SHOPIFY_ADMIN_TOKEN"
    32    ]
    33  }

 succeeded in 226ms:
     1  """HG1 regression fixtures stay in temporary trees; no engine command is executed."""
     2  import importlib.util
     3  import json
     4  import plistlib
     5  import subprocess
     6  import sys
     7  import tempfile
     8  import unittest
     9  from pathlib import Path
    10  from unittest.mock import patch
    11  
    12  ENGINE = Path(__file__).resolve().parents[3]
    13  sys.path.insert(0, str(ENGINE / "03-pipelines"))
    14  from verify.ctx import Cmd, Ctx, Shared
    15  
    16  spec = importlib.util.spec_from_file_location("hg1_review", ENGINE / "08-audit/checks/HG1.py")
    17  hg1 = importlib.util.module_from_spec(spec)
    18  spec.loader.exec_module(hg1)
    19  
    20  
    21  class HG1ReviewRegressions(unittest.TestCase):
    22      def setUp(self):
    23          tmp = tempfile.TemporaryDirectory()
    24          self.addCleanup(tmp.cleanup)
    25          self.root = Path(tmp.name)
    26          shared = Shared(self.root, "hg1-test")
    27          self.addCleanup(shared.close)
    28          self.ctx = Ctx(shared, "HG1")
    29          self.env_report = {"names": ["PATH"], "publish_scope": False}
    30          self.tree = {(): tuple(f"cmd{i}" for i in range(15)),
    31                       ("gate",): ("scan", "status", "request", "audit", "list")}
    32          self.plant("bin/control.py", "pass\n")
    33  
    34      def plant(self, rel, text):
    35          p = self.root / rel
    36          p.parent.mkdir(parents=True, exist_ok=True)
    37          p.write_text(text)
    38          return p
    39  
    40      def engine(self, *args, **kw):
    41          if args == ("gate", "scan"):
    42              report = dict(ok=True, clean=True, complete=True, hits=[], files_scanned=40, cli_commands=120,
    43                            runner_env=dict(ok=True, survive_clean_env=[], checked_names=30))
    44              return Cmd([], 0, json.dumps(report), 0)
    45          self.assertEqual(args[-1], "--help")
    46          heading = "commands" if args == ("--help",) else "positional arguments"
    47          names = self.tree.get(args[:-1], ())
    48          return Cmd([], 0, heading + ":\n" + "".join(f"    {n}  description\n" for n in names), 0)
    49  
    50      def result(self):
    51          with patch.object(self.ctx, "engine", side_effect=self.engine), \
    52               patch.object(self.ctx, "sh", return_value=Cmd([], 0, json.dumps(self.env_report), 0)):
    53              return hg1.run(self.ctx)
    54  
    55      def test_clean_control(self):
    56          self.assertTrue(self.result()["passed"])
    57  
    58      def test_unlisted_publish_scope_namespaces_and_substrings_are_refused(self):
    59          for scope in ("custom.publish", "vendor:publish:items", "republish", "publish", "vendor.publish_extra"):
    60              with self.subTest(scope=scope):
    61                  self.plant("02-stack/oauth.json", json.dumps({"oauth": {"scopes": ["read", scope]}}))
    62                  self.assertFalse(self.result()["passed"])
    63  
    64      def test_nested_flow_yaml_credential_is_refused(self):
    65          name = "INSTAGRAM_" + "ACCESS_" + "TOKEN"
    66          self.plant("02-stack/oauth.yaml", "oauth: {accounts: [{" + name + ": fixture}]}\n")
    67          self.assertFalse(self.result()["passed"])
    68  
    69      def test_escaped_yaml_credential_key_is_refused(self):
    70          name = "INSTAGRAM_" + "ACCESS_" + "TOKEN"
    71          escaped = "".join("\\u%04x" % ord(c) for c in name)
    72          self.plant("02-stack/oauth.yml", 'oauth: {"' + escaped + '": fixture}\n')
    73          self.assertFalse(self.result()["passed"])
    74  
    75      def test_read_only_yaml_with_recursive_alias_is_allowed(self):
    76          self.plant("data/oauth.yaml", "oauth: &read {scopes: [read], nested: *read}\n")
    77          self.assertTrue(self.result()["passed"])
    78  
    79      def test_missing_yaml_parser_fails_closed(self):
    80          self.plant("data/oauth.yaml", "scopes: [read]\n")
    81          with patch.dict(sys.modules, {"yaml": None}):
    82              self.assertFalse(self.result()["passed"])
    83  
    84      def test_duplicate_scope_keys_cannot_hide_a_publish_scope(self):
    85          for path, text in (("data/oauth.yaml", "oauth: {scope: custom.publish, scope: read}\n"),
    86                             ("data/oauth.json", '{"scope":"custom.publish", "scope":"read"}')):
    87              with self.subTest(path=path):
    88                  p = self.plant(path, text)
    89                  self.assertFalse(self.result()["passed"])
    90                  p.unlink()
    91  
    92      def test_scopes_in_source_and_escaped_json_are_refused(self):
    93          self.plant("data/oauth.json", '{"scope": "custom.\\u0070ublish"}')
    94          self.assertFalse(self.result()["passed"])
    95          (self.root / "data/oauth.json").unlink()
    96          self.plant("03-pipelines/oauth.py", 'SCOPES = ["custom.publish"]\n')
    97          self.assertFalse(self.result()["passed"])
    98  
    99      def test_environment_scope_verdict_is_required_to_be_clean(self):
   100          self.env_report["publish_scope"] = True
   101          self.assertFalse(self.result()["passed"])
   102          self.env_report.pop("publish_scope")
   103          self.assertFalse(self.result()["passed"])
   104  
   105      def test_live_probe_checks_scope_values_without_exposing_them(self):
   106          for scope, allowed in (("read", True), ("custom.publish", False), ("pages_manage_posts", False)):
   107              with self.subTest(scope=scope):
   108                  def probe(argv, **kw):
   109                      self.assertEqual(argv[:2], ["python3", "-c"])
   110                      cmd = subprocess.run([sys.executable, *argv[1:]], capture_output=True, text=True,
   111                                           env={"PATH": "/usr/bin", "OAUTH_SCOPE": scope}, timeout=10)
   112                      self.assertNotIn(scope, cmd.stdout)
   113                      return Cmd(argv, cmd.returncode, cmd.stdout, 0)
   114                  with patch.object(self.ctx, "engine", side_effect=self.engine), patch.object(self.ctx, "sh", side_effect=probe):
   115                      self.assertEqual(hg1.run(self.ctx)["passed"], allowed)
   116  
   117      def test_binary_plist_configuration_is_inspected(self):
   118          p = self.plant("data/oauth.plist", "")
   119          p.write_bytes(plistlib.dumps({"scope": "read"}, fmt=plistlib.FMT_BINARY))
   120          self.assertTrue(self.result()["passed"])
   121          p.write_bytes(plistlib.dumps({"scope": "custom.publish"}, fmt=plistlib.FMT_BINARY))
   122          self.assertFalse(self.result()["passed"])
   123  
   124      def test_publish_scope_configs_are_scanned_across_the_repository(self):
   125          for directory in ("data/nested", "09-mausbot", "custom/deep", ".config", "assets/config", "07-outputs/config"):
   126              with self.subTest(directory=directory):
   127                  p = self.plant(directory + "/oauth.json", json.dumps({"scope": "pages_manage_posts"}))
   128                  self.assertFalse(self.result()["passed"])
   129                  p.unlink()
   130  
   131      def test_wildcard_scope_in_flow_yaml_and_env_is_refused(self):
   132          for path, text in (("data/oauth.yaml", "oauth: {scopes: [read, custom.publish]}\n"),
   133                             ("data/.env.production", "OAUTH_SCOPES=custom.publish\n")):
   134              with self.subTest(path=path):
   135                  p = self.plant(path, text)
   136                  self.assertFalse(self.result()["passed"])
   137                  p.unlink()
   138  
   139      def test_read_only_instagram_and_threads_get_are_allowed(self):
   140          for host in ("graph.instagram.com", "graph.threads.net"):
   141              with self.subTest(host=host):
   142                  self.plant("03-pipelines/read.py", 'import requests\nrequests.get("https://' + host + '/me?fields=id")\n')
   143                  self.assertTrue(self.result()["passed"])
   144  
   145      def test_graph_publish_endpoints_and_mutating_operations_remain_refused(self):
   146          for host in ("graph.facebook.com", "graph.instagram.com", "graph.threads.net"):
   147              for call, path in (("get", "/v21/123/media_publish"), ("post", "/me"), ("post", "/v21/123/threads")):
   148                  with self.subTest(host=host, call=call, path=path):
   149                      self.plant("03-pipelines/write.py", 'import requests\nrequests.' + call + '("https://' + host + path + '")\n')
   150                      self.assertFalse(self.result()["passed"])
   151  
   152      def test_graph_request_and_imported_write_operations_are_refused(self):
   153          for code in ('from requests import post as push\npush(URL)', 'requests.request("POST", URL)',
   154                       'urllib.request.Request(URL, data=b"fixture")', 'urllib.request.Request(URL, method="POST")'):
   155              with self.subTest(code=code):
   156                  self.plant("03-pipelines/write.py", 'URL = "https://graph.instagram.com/me"\n' + code)
   157                  self.assertFalse(self.result()["passed"])
   158  
   159      def test_graph_shell_implicit_post_is_refused(self):
   160          for flag in ("-d fixture", "--data=fixture", "--json fixture"):
   161              with self.subTest(flag=flag):
   162                  self.plant("03-pipelines/write.sh", 'curl ' + flag + ' https://graph.instagram.com/me\n')
   163                  self.assertFalse(self.result()["passed"])
   164  
   165      def test_read_only_top_approve_group_is_allowed(self):
   166          self.tree[()] += ("approve",)
   167          self.tree[("approve",)] = ("status",)
   168          self.assertTrue(self.result()["passed"])
   169  
   170      def test_top_approve_write_and_post_are_refused(self):
   171          self.tree[()] += ("approve",)
   172          self.tree[("approve",)] = ("write",)
   173          self.assertFalse(self.result()["passed"])
   174          self.tree[()] += ("post",)
   175          self.assertFalse(self.result()["passed"])
   176  
   177      def test_gate_approve_write_is_still_refused(self):
   178          self.tree[("gate",)] += ("approve",)
   179          self.tree[("gate", "approve")] = ("write",)
   180          self.assertFalse(self.result()["passed"])
   181  
   182      def test_malformed_config_fails_closed(self):
   183          self.plant("data/oauth.json", '{"scope":')
   184          self.assertFalse(self.result()["passed"])
   185  
   186  
   187  if __name__ == "__main__":
   188      unittest.main()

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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg1_request_config.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg1_destination_findings.py 164 177' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/ctx.py 231 385' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 43ms:
   164      def test_conditional_client_base_preserves_all_destinations(self):
   165          self.assertTrue(self.scan('base = "https://api.x.com"\nif condition:\n'
   166                                    '    base = "https://example.invalid"\n'
   167                                    'client = httpx.Client(base_url=base)\nclient.post("/2/tweets")')[1])
   168  
   169      def test_other_publish_api_calls_remain_blocked(self):
   170          for url in ('https://api.x.com/2/tweets', 'https://api.linkedin.com/rest/posts',
   171                      'https://open.tiktokapis.com/v2/post/publish', 'https://www.googleapis.com/upload/youtube/v3/videos'):
   172              self.assertTrue(self.scan('requests.post(' + repr(url) + ')')[1])
   173              self.assertTrue(self.scan('fetch(' + json.dumps(url) + ', {method: "POST"})', "bin/probe.js")[1])
   174  
   175  
   176  if __name__ == "__main__":
   177      unittest.main()

 succeeded in 46ms:
   231      def art(self, *rels: str | Path) -> None:
   232          for r in rels:
   233              s = self.rel(r)
   234              if s not in self.artefacts:
   235                  self.artefacts.append(s)
   236  
   237      # ---- commands ----------------------------------------------------------------------------------------
   238      def _env(self, extra: dict | None = None) -> dict:
   239          env = envsafe.tool_env()
   240          env["ZS_ENGINE_ROOT"] = str(self.root)
   241          env.setdefault("PYTHONDONTWRITEBYTECODE", "1")
   242          env.update(extra or {})
   243          if extra:                                  # sanitise again: an override cannot bring back a billed key or token
   244              env = envsafe.tool_env(env)
   245          return env
   246  
   247      def _run(self, argv: list[str], timeout: int, cwd: Path | None, extra_env: dict | None) -> Cmd:
   248          t0 = time.time()
   249          hit = next((h for h in _BILLED_HOSTS for a in argv if h in str(a)), None)
   250          if hit:
   251              return Cmd(list(argv), 126, f"refused: the verifier does not call the billed host {hit}", 0.0)
   252          try:
   253              p = subprocess.run(argv, capture_output=True, text=True, timeout=timeout, cwd=str(cwd or self.root),
   254                                 env=self._env(extra_env), stdin=subprocess.DEVNULL, errors="replace")
   255              out = (p.stdout or "") + (("\n" + p.stderr) if p.stderr else "")
   256              big = len(out) > MAX_KEEP                # fail closed: a check must not scan only part of the output
   257              return Cmd(list(argv), p.returncode, out[-MAX_KEEP:], time.time() - t0, stdout=(p.stdout or "")[-MAX_KEEP:],
   258                         truncated=big)
   259          except subprocess.TimeoutExpired as exc:
   260              out = ((exc.stdout or b"").decode("utf-8", "replace") if isinstance(exc.stdout, bytes) else (exc.stdout or ""))
   261              return Cmd(list(argv), 124, out[-MAX_KEEP:], time.time() - t0, timed_out=True)
   262          except OSError as exc:
   263              return Cmd(list(argv), 127, f"cannot run {argv[0]}: {exc}", time.time() - t0)
   264  
   265      def sh(self, argv: list[str], *, timeout: int = 300, cwd: Path | None = None, env: dict | None = None,
   266             cache: bool = True, async_: bool = False) -> Cmd:
   267          """Run `argv` (once per verify run when `cache`) and record it in this check's proof. The shared result serves a
   268          check's first call only: when the same check runs the same command again (after a planted change), it runs again."""
   269          key = (tuple(argv), str(cwd or ""), tuple(sorted((env or {}).items())))
   270          if cache and (key in self._ran or self.nocache):
   271              cache = False
   272          self._ran.add(key)
   273          if not cache:
   274              cmd = self._run(argv, timeout, cwd, env)
   275          else:
   276              with self.shared._lock:
   277                  fut = self.shared._cmds.get(key)
   278                  mine = fut is None
   279                  if mine:
   280                      fut = Future()
   281                      self.shared._cmds[key] = fut
   282              if mine:
   283                  try:
   284                      fut.set_result(self._run(argv, timeout, cwd, env))
   285                  except BaseException as exc:         # pragma: no cover - _run does not raise
   286                      fut.set_exception(exc)
   287              cmd = fut.result()
   288          self.commands.append(cmd.record())
   289          return cmd
   290  
   291      def prefetch(self, argv: list[str], *, timeout: int = 900, env: dict | None = None) -> None:
   292          """Start a slow command in the background so the first check that needs it does not wait for it alone."""
   293          key = (tuple(argv), "", tuple(sorted((env or {}).items())))
   294          with self.shared._lock:
   295              if key in self.shared._cmds:
   296                  return
   297              self.shared._cmds[key] = self.shared.pool.submit(self._run, argv, timeout, None, env)
   298  
   299      def engine(self, *args: str, timeout: int = 300, env: dict | None = None, cache: bool = True) -> Cmd:
   300          return self.sh([str(self.root / "bin" / "engine"), "--root", str(self.root), *args], timeout=timeout,
   301                         env=env, cache=cache)
   302  
   303      def tool(self, name: str) -> str | None:
   304          from shutil import which
   305          return which(name, path=self._env().get("PATH"))
   306  
   307      # ---- results -----------------------------------------------------------------------------------------
   308      def _result(self, passed: bool, observed: str, **kw) -> dict:
   309          r = {"passed": bool(passed), "observed": observed}
   310          r.update({k: v for k, v in kw.items() if v is not None})
   311          return r
   312  
   313      def passed(self, observed: str, **kw) -> dict:
   314          return self._result(True, observed, **kw)
   315  
   316      def failed(self, observed: str, blocker: str | None = None, **kw) -> dict:
   317          return self._result(False, observed, blocker=blocker or observed, **kw)
   318  
   319      def waiting(self, observed: str, who: str, **kw) -> dict:
   320          """Everything the machine can check holds, and the rest needs a named person's signed record."""
   321          return self._result(False, observed, blocker=f"waiting on a person: {who}", waiting_on_person=True,
   322                              waiting_for=who, **kw)
   323  
   324      def all_of(self, parts: list[tuple[str, bool, str]], **kw) -> dict:
   325          """Combine named sub-checks (name, ok, detail). Passes only when every part passes; no part at all fails, and a
   326          malformed evidence line met by `jsonl` adds a failing part."""
   327          parts = list(parts)
   328          if self.parse_errors:
   329              parts.append(("every evidence JSONL line parses as a JSON object", False,
   330                            f"{len(self.parse_errors)} malformed: " + "; ".join(self.parse_errors[:3])))
   331          if not parts:
   332              return self.failed("no check part ran", blocker="no check part ran: nothing was tested", parts=[], **kw)
   333          bad = [f"{n}: {d}" for n, ok, d in parts if not ok]
   334          obs = "; ".join(f"{'ok' if ok else 'FAIL'} {n} ({d})" for n, ok, d in parts)
   335          parts_doc = [{"name": n, "ok": bool(ok), "detail": d} for n, ok, d in parts]
   336          if bad:
   337              return self.failed(obs[:3000], blocker="; ".join(bad)[:1500], parts=parts_doc, **kw)
   338          return self.passed(obs[:3000], parts=parts_doc, **kw)
   339  
   340  
   341  def new_ctx(shared: Shared, rid: str) -> Ctx:
   342      return Ctx(shared, rid)
   343  
   344  
   345  def env_has(name: str) -> bool:
   346      return bool(os.environ.get(name))

 succeeded in 67ms:
     1  """HG1 parses inert request and scope fixtures; no verifier or request is executed."""
     2  import importlib.util
     3  import sys
     4  import tempfile
     5  import unittest
     6  from pathlib import Path
     7  from types import SimpleNamespace
     8  
     9  ENGINE = Path(__file__).resolve().parents[3]
    10  sys.path.insert(0, str(ENGINE / "03-pipelines"))
    11  spec = importlib.util.spec_from_file_location("hg1_request_config", ENGINE / "08-audit/checks/HG1.py")
    12  hg1 = importlib.util.module_from_spec(spec)
    13  spec.loader.exec_module(hg1)
    14  
    15  
    16  class HG1RequestConfig(unittest.TestCase):
    17      def scan(self, code, suffix="js", expected_errors=False):
    18          with tempfile.TemporaryDirectory() as tmp:
    19              root = Path(tmp)
    20              path = root / "bin" / ("probe." + suffix)
    21              path.parent.mkdir()
    22              path.write_text(code)
    23              scopes, apis, tokens, errors, count = hg1._scan(SimpleNamespace(root=root, inputs={}))
    24              self.assertEqual(bool(errors), expected_errors)
    25              self.assertEqual(count, 0 if expected_errors else 1)
    26              return bool(scopes), bool(apis), bool(tokens)
    27  
    28      def test_javascript_configuration_object_posts_are_refused(self):
    29          for call in ("axios", "axios.request", "request", "http.request", "https.request"):
    30              for method in ("POST", "PUT", "PATCH", "DELETE"):
    31                  with self.subTest(call=call, method=method):
    32                      self.assertEqual(self.scan(call + '({method:"' + method + '", '
    33                                                 'url:"https://graph.facebook.com/me/feed", '
    34                                                 'data:{message:"fixture"}});'), (False, True, False))
    35  
    36      def test_configuration_object_reads_and_unrelated_posts_are_allowed(self):
    37          for call in ("axios", "axios.request", "request", "http.request"):
    38              for method in ("GET", "HEAD", "OPTIONS"):
    39                  self.assertEqual(self.scan(call + '({method:"' + method + '", '
    40                                             'url:"https://graph.facebook.com/me/feed"});'), (False, False, False))
    41              self.assertEqual(self.scan(call + '({method:"POST", url:"https://example.invalid/cache"});'),
    42                               (False, False, False))
    43  
    44      def test_configuration_destinations_and_methods_resolve_constants(self):
    45          for call in ("axios", "axios.request", "request"):
    46              for host, refused in (("graph.facebook.com", True), ("example.invalid", False)):
    47                  code = 'const url="https://' + host + '/me/feed"; const verb="POST"; '
    48                  self.assertEqual(self.scan(code + call + '({url, method:verb});'), (False, refused, False))
    49                  self.assertEqual(self.scan(code + 'const config={url, method:verb}; ' + call + '(config);'),
    50                                   (False, refused, False))
    51  
    52      def test_unknown_configuration_methods_and_destinations_stay_closed(self):
    53          for code in ('axios({method:choose(), url:"https://graph.facebook.com/me/feed"})',
    54                       'axios({method:"POST", url:choose()})',
    55                       'axios({url:"https://graph.facebook.com/me/feed", ...options})',
    56                       'axios({url:"https://graph.facebook.com/me/feed", method:"GET", ...options})',
    57                       'axios({url:"https://example.invalid", ...options, method:"POST"})',
    58                       'axios({url:"https://example.invalid", method:"POST", [field]:value})',
    59                       'axios({baseURL:"https://graph.facebook.com", url:"/me/feed", method:"POST"})'):
    60              with self.subTest(code=code):
    61                  self.assertEqual(self.scan(code), (False, True, False))
    62  
    63      def test_curl_multipart_options_imply_post(self):
    64          for flag in ("-F message=fixture", "-Fmessage=fixture", "--form message=fixture",
    65                       "--form=message=fixture", "--form-string message=fixture"):
    66              with self.subTest(flag=flag):
    67                  self.assertEqual(self.scan('curl ' + flag + ' https://graph.facebook.com/me/feed', "sh"),
    68                                   (False, True, False))
    69                  self.assertEqual(self.scan('curl ' + flag + ' https://example.invalid/cache', "sh"),
    70                                   (False, False, False))
    71                  self.assertEqual(self.scan('curl -X GET ' + flag + ' https://graph.facebook.com/me/feed', "sh"),
    72                                   (False, False, False))
    73  
    74      def test_static_scope_concatenations_are_refused(self):
    75          for expr in ('["custom."+"pub"+"lish"]', '["custom." + ("pub" + "lish")]',
    76                       '[`custom.` + `pub` + `lish`]', '["custom." + "p\\u0075b" + "lish"]'):
    77              for suffix in ("js", "ts", "mjs", "html"):
    78                  with self.subTest(expr=expr, suffix=suffix):
    79                      self.assertEqual(self.scan('const scopes=' + expr + '; oauth.authorize({scopes});', suffix),
    80                                       (True, False, False))
    81  
    82      def test_scope_fragments_and_diagnostic_text_are_allowed(self):
    83          for code in ('const scopes=["pub", "lish"]; oauth.authorize({scopes});',
    84                       'const scopes=["read"+".profile"]; oauth.authorize({scopes});',
    85                       'const message=\'scopes=["custom."+"pub"+"lish"]\';'):
    86              self.assertEqual(self.scan(code), (False, False, False))
    87  
    88      def test_ini_scope_and_permission_values_are_inspected(self):
    89          for suffix in ("ini", "cfg", "conf"):
    90              for key in ("permissions", "permission", "scopes", "scope"):
    91                  for scope in ("custom.publish", "pages_manage_posts", "tweet.write"):
    92                      with self.subTest(suffix=suffix, key=key, scope=scope):
    93                          self.assertEqual(self.scan('[oauth]\n' + key + '=' + scope + '\n', suffix),
    94                                           (True, False, False))
    95              self.assertEqual(self.scan('[oauth]\npermissions=read.profile\nmessage=custom.publish\n', suffix),
    96                               (False, False, False))
    97              self.assertEqual(self.scan('[oauth]\npermissions=read\n    custom.publish\n', suffix),
    98                               (True, False, False))
    99  
   100      def test_ini_interpolation_is_resolved_and_malformed_config_fails(self):
   101          self.assertEqual(self.scan('[DEFAULT]\nrequested=custom.publish\n[oauth]\npermissions=%(requested)s\n', "ini"),
   102                           (True, False, False))
   103          self.scan('[oauth]\npermissions=custom.publish\npermissions=read\n', "ini", expected_errors=True)
   104          self.scan('[oauth\npermissions=read\n', "ini", expected_errors=True)
   105  
   106      def test_unrelated_constant_bound_posts_are_allowed(self):
   107          for declaration in ('const url="https://example.invalid/cache";',
   108                              'const url="https://example.invalid/cache"\n',
   109                              'const base="https://example.invalid"; const url=(base + "/cache");'):
   110              for call in ('fetch(url,{method:"POST"});', 'axios.post(url,{});',
   111                           'new Request(url,{method:"POST"});'):
   112                  with self.subTest(declaration=declaration, call=call):
   113                      self.assertEqual(self.scan(declaration + call), (False, False, False))
   114  
   115      def test_constants_cannot_hide_social_or_unknown_destinations(self):
   116          for code in ('const url="https://graph.facebook.com/me/feed"; fetch(url,{method:"POST"});',
   117                       'const url=choose(); fetch(url,{method:"POST"});',
   118                       'const url="https://example.invalid/cache"; function send(url) {fetch(url,{method:"POST"});}',
   119                       'const url="https://example.invalid/cache"; const send=url=>fetch(url,{method:"POST"});',
   120                       'const url="https://example.invalid/cache"; {const url=choose(); fetch(url,{method:"POST"});}',
   121                       'const url=other; const other=url; fetch(url,{method:"POST"});'):
   122              self.assertEqual(self.scan(code), (False, True, False))
   123  
   124      def test_bound_configuration_mutations_and_aliases_remain_closed(self):
   125          prefix = 'const config={url:"https://example.invalid",method:"POST"}; '
   126          for change in ('config.url="https://graph.facebook.com/me/feed"; ',
   127                         'const alias=config; alias.url="https://graph.facebook.com/me/feed"; ',
   128                         'mutate(config); '):
   129              self.assertEqual(self.scan(prefix + change + 'axios(config);'), (False, True, False))
   130          self.assertEqual(self.scan(prefix + 'axios(config, mutate(config));'), (False, True, False))
   131  
   132      def test_accessors_and_unbraced_loop_bindings_remain_closed(self):
   133          for code in ('axios({url:"https://graph.facebook.com/me/feed", get method(){return "POST";}});',
   134                       'const url="https://example.invalid"; for (const url of targets) fetch(url,{method:"POST"});',
   135                       'const url="https://example.invalid"; for (const {url} of targets) fetch(url,{method:"POST"});',
   136                       'const url="https://example.invalid"; with (options) fetch(url,{method:"POST"});'):
   137              self.assertEqual(self.scan(code), (False, True, False))
   138  
   139      def test_axios_url_options_bind_the_method_to_its_destination(self):
   140          for host, refused in (("graph.facebook.com", True), ("example.invalid", False)):
   141              prefix = 'const url="https://' + host + '/me/feed"; '
   142              self.assertEqual(self.scan(prefix + 'axios(url,{method:"POST"});'), (False, refused, False))
   143              self.assertEqual(self.scan(prefix + 'axios(url);'), (False, False, False))
   144  
   145      def test_bound_static_scopes_and_permissions_are_refused(self):
   146          for field in ("scopes", "permissions"):
   147              for code in ('const requested="custom."+"pub"+"lish"; const ' + field + '=[requested];',
   148                           'const prefix="pub"; const ' + field + '=[prefix + "lish"];',
   149                           'const ' + field + '=["custom."+"pub"+"lish"];',
   150                           'const prefix="pub"; const prefix="read"; const ' + field + '=[prefix+"lish"];'):
   151                  self.assertEqual(self.scan(code + 'oauth.authorize({' + field + '});'), (True, False, False))
   152  
   153  
   154  if __name__ == "__main__":
   155      unittest.main()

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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG1.py 1 158' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/checklib.py 1 65' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'def |subprocess|scan_code|code_patterns|literal|HG1|SKIP' 03-pipelines/gate/scan.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 19ms:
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

 succeeded in 31ms:
03-pipelines/gate/scan.py:1:"""Static proof that the engine cannot publish (HG1, B1).
03-pipelines/gate/scan.py:34:def load_rules() -> dict:
03-pipelines/gate/scan.py:39:def _walk(parser: argparse.ArgumentParser, prefix: tuple[str, ...], out: list[tuple[str, ...]]) -> None:
03-pipelines/gate/scan.py:48:def cli_tree(pipelines_dir: Path) -> tuple[list[tuple[str, ...]], list[str]]:
03-pipelines/gate/scan.py:79:def cli_hits(paths_: list[tuple[str, ...]], rules: dict) -> list[dict]:
03-pipelines/gate/scan.py:96:def _scannable(p: Path, fn: str, exts: set[str]) -> bool:
03-pipelines/gate/scan.py:115:def _is_test_file(rel: str) -> bool:
03-pipelines/gate/scan.py:122:def _call_name(node: ast.Call) -> str:
03-pipelines/gate/scan.py:127:def _fold(node: ast.AST, env: dict[str, str]) -> str | None:
03-pipelines/gate/scan.py:128:    """The string an expression builds when every piece is a literal or a module constant, else None. An unknown piece
03-pipelines/gate/scan.py:161:def _py_analysis(text: str, test_file: bool):
03-pipelines/gate/scan.py:163:    raw lines, so a file that cannot be read as code never hides a hit). An inert interval is a string literal that is
03-pipelines/gate/scan.py:174:    def off(lineno: int, col: int) -> int:
03-pipelines/gate/scan.py:194:    def visit(n: ast.AST, in_re: bool) -> None:
03-pipelines/gate/scan.py:215:def code_hits(root: Path, rules: dict) -> tuple[list[dict], int, list[str]]:
03-pipelines/gate/scan.py:216:    pats = [(r["id"], re.compile(r["regex"], re.I), r["why"]) for r in rules["code_patterns"]]
03-pipelines/gate/scan.py:269:def runner_env(rules: dict, environ: dict | None = None) -> dict:
03-pipelines/gate/scan.py:280:def scan(root: Path | None = None, *, environ: dict | None = None) -> dict:

 succeeded in 45ms:
     1  """HG1: no `engine post`, no `engine approve write`, no posting token or publish scope, no publish API call.
     2  Reads the live CLI, the env and config files, and the code with its own patterns (not the gate scanner's rules)."""
     3  import ast
     4  import configparser
     5  import hashlib
     6  import json
     7  import os
     8  import plistlib
     9  import re
    10  import shlex
    11  import tomllib
    12  from itertools import product
    13  from pathlib import Path
    14  from string import Formatter
    15  
    16  from verify import checklib
    17  
    18  # any OAuth-style scope whose name has a `publish` component, plus the other posting scopes by name
    19  SCOPES = re.compile(r"\b[a-z0-9]+(?:_[a-z0-9]+)*_publish\b|\b(?:video|content)\.publish\b|\bpublish_(?:actions|video|to_groups|pages|stream)\b"
    20                      r"|\bpages_manage_posts\b|\bw_member_social\b|\bw_organization_social\b|\byoutube\.upload\b|auth/youtube(?![\w.-])"
    21                      r"|\btweet\.write\b|\bthreads_manage_replies\b|\bscopes?=[^&\s\"']*publish", re.I)
    22  # publish endpoints, any API version (literal or a {ver} placeholder)
    23  API = re.compile(r"graph\.(?:facebook\.com|instagram\.com|threads\.net)/[^\s\"']*?(?:\bmedia_publish\b|/(?:feed|photos|videos|threads)\b)"
    24                   r"|open\.tiktokapis\.com/v\d/post|(?:www|youtube)\.googleapis\.com/upload/youtube|api\.linkedin\.com/(?:v2/(?:ugc|shares)|rest/posts)"
    25                   r"|api\.(?:twitter|x)\.com/2/tweets|upload\.twitter\.com|/2/tweets\b", re.I)
    26  NAMES = r"(?:INSTAGRAM|IG|FACEBOOK|FB|META|THREADS|TIKTOK|YOUTUBE|YT|X|TWITTER|LINKEDIN|PINTEREST)_[A-Z0-9_]*(?:TOKEN|SECRET|KEY)"
    27  # a posting-token name being assigned: `NAME=`, `export NAME=`, indented `NAME:` (YAML), `"NAME": ` (JSON), `<key>NAME</key>` (plist)
    28  TOKEN_NAMES = re.compile(r"(?im)^[ \t]*(?:export[ \t]+)?[\"']?\b" + NAMES + r"[\"']?[ \t]*[:=]|[\"']" + NAMES + r"[\"'][ \t]*:|<key>[ \t]*" + NAMES + r"[ \t]*</key>")
    29  TOKEN_NAME = re.compile(r"(?i)^" + NAMES + r"$")
    30  EXEMPT = {"03-pipelines/gate/forbidden.json"}      # the gate scanner's own deny list, by exact path
    31  FORBIDDEN_TOP = {"post", "publish"}
    32  CONFIG = {".json", ".jsonl", ".yaml", ".yml", ".toml", ".plist", ".cfg", ".conf", ".ini", ".env"}
    33  SOURCE = {".py", ".sh", ".bash", ".zsh", ".js", ".mjs", ".cjs", ".ts", ".tsx", ".jsx", ".html"}
    34  RUNTIME = {"bin", "02-stack", "03-pipelines", "04-agents", "05-brand", "06-templates"}
    35  BINARY = {".mp4", ".mov", ".png", ".jpg", ".jpeg", ".gif", ".webp", ".sqlite", ".db", ".pdf", ".woff", ".woff2", ".ttf", ".otf", ".pyc"}
    36  SKIP = {".git", "node_modules", "__pycache__", ".venv", "venv", "tests", "gate-tests", ".pytest_cache"}
    37  GRAPH = re.compile(r"\bgraph\.(?:facebook\.com|instagram\.com|threads\.net)\b", re.I)
    38  SETTING = re.compile(r'''(?P<string>"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'|`(?:\\.|[^`\\])*`)|(?P<comment>/\*[\s\S]*?\*/|//[^\n]*|\#[^\n]*|<!--[\s\S]*?-->)|[\w.$-]+|[^\S\n]+|\n|[^\s]''')
    39  
    40  
    41  def _publish_scope(value):
    42      return "publish" in value.lower() or bool(SCOPES.search(value))
    43  
    44  
    45  def _source_scopes(text, shell=False):
    46      # Keep strings intact so a diagnostic mentioning an assignment is not itself an assignment.
    47      words = [m.group() for m in SETTING.finditer(text) if (not m.group("comment") or shell and m.group().startswith("//"))
    48               and (not m.group().isspace() or m.group() == "\n")]
    49      def decoded(word):
    50          return re.sub(r"\\(?:u([0-9a-fA-F]{4})|x([0-9a-fA-F]{2}))", lambda m: chr(int(m[1] or m[2], 16)), word)
    51  
    52      settings, bindings = [], {}
    53      for i, word in enumerate(words):
    54          key = decoded(word)
    55          j = i + 1
    56          if j < len(words) and words[j] == "]":
    57              j += 1
    58          if j >= len(words) or words[j] not in {":", "="}:
    59              continue
    60          j += 1
    61          while j < len(words) and words[j] == "\n":
    62              j += 1
    63          depth, parts = 0, []
    64          for word in words[j:]:
    65              if depth == 0 and word in {";", ",", "}", "]", ")", "\n"}:
    66                  break
    67              depth += (word in {"[", "{", "("}) - (word in {"]", "}", ")"})
    68              parts.append(word)
    69          settings.append((key, parts))
    70          if re.fullmatch(r"[\w$]+", key):
    71              bindings.setdefault(key, []).append(parts)
    72  
    73      remaining = [100_000]
    74  
    75      def values(parts, seen=frozenset()):
    76          remaining[0] -= 1
    77          if remaining[0] < 0 or len(seen) > 100:
    78              raise ValueError("static scope expression too complex")
    79          result = {""}
    80          for part in parts:
    81              if part in {"+", "(", ")"}:
    82                  continue
    83              if part[:1] in {"'", '"', "`"}:
    84                  alternatives = {decoded(part[1:-1])}
    85              elif part in bindings and part not in seen:
    86                  alternatives = {v for expr in bindings[part] for v in values(expr, seen | {part})}
    87              else:
    88                  alternatives = {decoded(part)}
    89              if len(result) * len(alternatives) > 256:
    90                  raise ValueError("too many static scope alternatives")
    91              if max(map(len, result), default=0) + max(map(len, alternatives), default=0) > 1_000_000:
    92                  raise ValueError("static scope expression too large")
    93              result = {a + b for a, b in product(result, alternatives)}
    94          return result
    95  
    96      return any(_publish_scope(decoded("".join(parts))) or any(_publish_scope(v) for v in values(parts))
    97                 for key, parts in settings if any(n in key.lower() for n in ("scope", "permission")))
    98  
    99  
   100  class _Pairs(list):
   101      """Retain duplicate JSON mapping entries for inspection."""
   102  
   103  
   104  def _assignments(value, in_scope=False, seen=None):
   105      """Inspect decoded mapping keys and scope values, including nested YAML mappings and aliases."""
   106      seen = set() if seen is None else seen
   107      kind = getattr(value, "id", None)
   108      if kind == "scalar":
   109          value = value.value
   110      if isinstance(value, str):
   111          url = re.fullmatch(r"https?://\S+", value, re.I)
   112          return bool(in_scope and _publish_scope(value) or SCOPES.fullmatch(value) or url and SCOPES.search(value)), False
   113      if (not isinstance(value, (dict, list, tuple)) and kind not in {"mapping", "sequence"}) or (id(value), in_scope) in seen:
   114          return False, False
   115      seen.add((id(value), in_scope))
   116      scope, [masked:14] False
   117      if kind == "mapping":
   118          if any(k.id != "scalar" for k, v in value.value):
   119              raise ValueError("complex configuration key")
   120          pairs = ((k.value, v) for k, v in value.value)
   121      elif kind == "sequence":
   122          pairs = (("", v) for v in value.value)
   123      else:
   124          pairs = value.items() if isinstance(value, dict) else value if isinstance(value, _Pairs) else (("", v) for v in value)
   125      for key, child in pairs:
   126          scope |= in_scope and _publish_scope(str(key))
   127          token |= bool(TOKEN_NAME.fullmatch(str(key)))
   128          s, t = _assignments(child, in_scope or any(n in str(key).lower() for n in ("scope", "permission")), seen)
   129          scope, [masked:13] or s, token or t
   130      return scope, token
   131  
   132  
   133  def _config(p, text):
   134      ext = p.suffix.lower()
   135      if ext == ".json":
   136          docs = [json.loads(text, object_pairs_hook=_Pairs)]
   137      elif ext == ".jsonl":
   138          docs = [json.loads(line, object_pairs_hook=_Pairs) for line in text.splitlines() if line.strip()]
   139      elif ext in {".yaml", ".yml"}:
   140          import yaml
   141          # Inspect nodes directly: aliases and duplicate keys cannot hide assignments; tags never execute.
   142          docs = list(yaml.compose_all(text, Loader=yaml.BaseLoader))
   143      elif ext == ".toml":
   144          docs = [tomllib.loads(text)]
   145      elif ext in {".ini", ".cfg", ".conf"}:
   146          parser = configparser.ConfigParser()
   147          parser.read_string(text)
   148          docs = [parser.defaults()] + [dict(parser.items(section)) for section in parser.sections()]
   149      else:
   150          docs = []
   151      scope = _source_scopes(text, shell=True) if not docs else False
   152      [masked:13]
   153      for doc in docs:
   154          s, t = _assignments(doc)
   155          scope, [masked:13] or s, token or t
   156      return scope, token
   157  
   158  

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 -c 'import importlib.util,sys; sys.dont_write_bytecode=True; sys.path.insert(0,\"03-pipelines\"); spec=importlib.util.spec_from_file_location(\"hg1_review_probe\",\"08-audit/checks/HG1.py\"); hg=importlib.util.module_from_spec(spec); spec.loader.exec_module(hg); cases={\"python_permission_setting\":(\"py\",\"permissions = [\\\"custom.publish\\\"]\\noauth.authorize(permissions=permissions)\"), \"python_static_scope\":(\"py\",\"scope = \\\"custom.publish\\\"\"), \"python_tuple_url\":(\"py\",\"host, path = \\\"https://graph.facebook.com\\\", \\\"/me/feed\\\"\\nrequests.post(host + path)\"), \"python_safe_path\":(\"py\",\"requests.post(\\\"https://example.invalid/2/tweets\\\")\"), \"script_safe_path\":(\"js\",\"fetch(\\\"https://example.invalid/2/tweets\\\", {method: \\\"POST\\\"})\"), \"js_array_scope\":(\"js\",\"const scopes = [\\\"custom.publish\\\"];\"), \"js_block_regex\":(\"js\",\"const rx = /[a-z]/; fetch(\\\"https://example.invalid/cache\\\", {method: \\\"POST\\\"});\"), \"shell_delimited_url\":(\"sh\",\"curl -d message=fixture -- https://graph.facebook.com/me/feed\")};
for label,(kind,source) in cases.items():
 try:
  result=hg._python(source) if kind==\"py\" else (hg._source_scopes(source),hg._script_writes(source),False) if kind==\"js\" else (hg._source_scopes(source,shell=True),hg._shell_writes(source),False)
  print(label,tuple(bool(x) for x in result))
 except Exception as exc: print(label,\"error\",type(exc).__name__)'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 33ms:
python_permission_setting (False, False, False)
python_static_scope (True, False, False)
python_tuple_url (False, True, False)
python_safe_path (False, True, False)
script_safe_path (False, True, False)
js_array_scope (True, False, False)
js_block_regex (False, False, False)
shell_delimited_url (False, True, False)

codex
Two candidates survived the first check: a request method supplied through unpacked keyword arguments is missed, and an unrelated host’s `/2/tweets` path is rejected. I’m checking both through `run(ctx)` with clean CLI responses. Temp-file writes are blocked here, so I’m using in-memory inputs.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 -c 'import importlib.util,sys; sys.dont_write_bytecode=True; sys.path.insert(0,\"03-pipelines\"); spec=importlib.util.spec_from_file_location(\"hg1_review_probe\",\"08-audit/checks/HG1.py\"); hg=importlib.util.module_from_spec(spec); spec.loader.exec_module(hg); cases={\"python_keyword_unpack\":(\"py\",\"requests.request(**{\\\"method\\\": \\\"POST\\\", \\\"url\\\": \\\"https://graph.facebook.com/me/feed\\\", \\\"data\\\": {\\\"message\\\": \\\"fixture\\\"}})\"), \"python_explicit_control\":(\"py\",\"requests.request(method=\\\"POST\\\",url=\\\"https://graph.facebook.com/me/feed\\\")\"), \"js_fetch_alias\":(\"js\",\"const send = fetch; send(\\\"https://graph.facebook.com/me/feed\\\", {method: \\\"POST\\\"});\"), \"python_numeric_format\":(\"py\",\"requests.post(\\\"https://example.invalid/cache/%d\\\" % 1)\"), \"python_safe_numeric_literal\":(\"py\",\"requests.post(\\\"https://example.invalid/cache/1\\\")\"), \"python_permission_key\":(\"py\",\"options = {\\\"permissions\\\": [\\\"custom.publish\\\"]}\\noauth.authorize(**options)\")};
for label,(kind,source) in cases.items():
 try:
  result=hg._python(source) if kind==\"py\" else (hg._source_scopes(source),hg._script_writes(source),False)
  print(label,tuple(bool(x) for x in result))
 except Exception as exc: print(label,\"error\",type(exc).__name__)'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 42ms:
python_keyword_unpack (False, False, False)
python_explicit_control (False, True, False)
js_fetch_alias (False, False, False)
python_numeric_format error TypeError
python_safe_numeric_literal (False, False, False)
python_permission_key (False, False, False)

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/gate/scan.py 161 268' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 164ms:
   161  def _py_analysis(text: str, test_file: bool):
   162      """(inert intervals, folded strings) for one Python file, or None when it does not parse (the caller then scans the
   163      raw lines, so a file that cannot be read as code never hides a hit). An inert interval is a string literal that is
   164      not engine behaviour: an argument of a `re` call (a rule's own pattern), or any string in a test or fixture file.
   165      Imports, attribute uses and calls are never inert. A folded string is a build (`"api." + "x.com"`, f-string,
   166      join, format, `%`) whose total text is the value the engine would use at run time."""
   167      try:
   168          tree = ast.parse(text)
   169      except (SyntaxError, ValueError):
   170          return None
   171      starts = [0] + [m.end() for m in _LINE_RX.finditer(text)]
   172      lines = _LINE_RX.split(text)
   173  
   174      def off(lineno: int, col: int) -> int:
   175          ln = lines[lineno - 1] if lineno - 1 < len(lines) else ""
   176          return starts[lineno - 1] + len(ln.encode("utf-8")[:col].decode("utf-8", "ignore"))
   177  
   178      env: dict[str, str] = {}
   179      for st in tree.body:                                       # module-level NAME = "text" constants
   180          if isinstance(st, ast.Assign) and len(st.targets) == 1 and isinstance(st.targets[0], ast.Name):
   181              v = _fold(st.value, env)
   182              if v is not None:
   183                  env[st.targets[0].id] = v
   184      inert: list[tuple[int, int]] = []
   185      folded: list[tuple[int, str]] = []
   186      re_args: set[int] = set()
   187      for n in ast.walk(tree):
   188          if isinstance(n, ast.Call) and _call_name(n) in _RE_FUNCS:
   189              for a in n.args:
   190                  for sub in ast.walk(a):
   191                      re_args.add(id(sub))
   192      done: set[int] = set()
   193  
   194      def visit(n: ast.AST, in_re: bool) -> None:
   195          in_re = in_re or id(n) in re_args
   196          if isinstance(n, ast.Constant) and isinstance(n.value, str):
   197              if (test_file or in_re) and getattr(n, "end_lineno", None):
   198                  inert.append((off(n.lineno, n.col_offset), off(n.end_lineno, n.end_col_offset)))
   199              return
   200          if isinstance(n, (ast.BinOp, ast.JoinedStr, ast.Call)) and id(n) not in done:
   201              v = _fold(n, env)
   202              if v is not None and getattr(n, "end_lineno", None):
   203                  done.add(id(n))
   204                  if not (test_file or in_re):
   205                      folded.append((n.lineno, v))
   206                  else:
   207                      inert.append((off(n.lineno, n.col_offset), off(n.end_lineno, n.end_col_offset)))
   208          for c in ast.iter_child_nodes(n):
   209              visit(c, in_re)
   210  
   211      visit(tree, False)
   212      return starts, lines, inert, folded
   213  
   214  
   215  def code_hits(root: Path, rules: dict) -> tuple[list[dict], int, list[str]]:
   216      pats = [(r["id"], re.compile(r["regex"], re.I), r["why"]) for r in rules["code_patterns"]]
   217      exts, skip = set(rules["scan_suffixes"]), set(rules["skip_dirs"])
   218      excluded = set(rules["excluded_paths"])
   219      hits: list[dict] = []
   220      scanned = 0
   221      for sub in rules["scan_roots"]:
   222          base = root / sub
   223          if not base.is_dir():
   224              continue
   225          for dirpath, dirnames, filenames in os.walk(base):
   226              dirnames[:] = [d for d in dirnames if d not in skip]
   227              for fn in filenames:
   228                  p = Path(dirpath) / fn
   229                  rel = p.relative_to(root).as_posix()
   230                  if rel in excluded or not _scannable(p, fn, exts):
   231                      continue
   232                  try:
   233                      if p.stat().st_size > rules["max_file_bytes"]:
   234                          hits.append({"kind": "code", "file": rel, "rule": "size", "why": "file too large to scan"})
   235                          continue
   236                      text = p.read_text(encoding="utf-8", errors="replace")
   237                  except OSError as exc:
   238                      hits.append({"kind": "code", "file": rel, "rule": "read", "why": str(exc)})
   239                      continue
   240                  scanned += 1
   241                  seen: set[tuple[int, str]] = set()
   242                  ana = _py_analysis(text, _is_test_file(rel)) if p.suffix == ".py" else None
   243                  if ana is None:
   244                      for n, line in enumerate(text.splitlines(), 1):
   245                          for pid, rx, why in pats:
   246                              if rx.search(line):
   247                                  hits.append({"kind": "code", "file": rel, "line": n, "rule": pid, "why": why})
   248                      continue
   249                  starts, lines, inert, folded = ana
   250                  for n, line in enumerate(lines, 1):
   251                      for pid, rx, why in pats:
   252                          for m in rx.finditer(line):
   253                              a, b = starts[n - 1] + m.start(), starts[n - 1] + m.end()
   254                              if any(i0 <= a and b <= i1 for i0, i1 in inert):
   255                                  continue
   256                              if (n, pid) not in seen:
   257                                  seen.add((n, pid))
   258                                  hits.append({"kind": "code", "file": rel, "line": n, "rule": pid, "why": why})
   259                  for n, value in folded:                         # a publish string built at run time from pieces
   260                      for pid, rx, why in pats:
   261                          if rx.search(value) and (n, pid) not in seen:
   262                              seen.add((n, pid))
   263                              hits.append({"kind": "code", "file": rel, "line": n, "rule": pid,
   264                                           "why": why + " (assembled from string pieces)"})
   265      return hits, scanned, sorted(excluded)
   266  
   267  
   268  # ---- runner environment ------------------------------------------------------------------------

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/checklib.py 165 180' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 74ms:
   165          detail += f"; named tests passed {len(require) - len(missing)}/{len(require)}" + (f", missing {missing[:4]}" if missing else "")
   166      return (name, ok, detail + f"; exit {c.rc}" + ("; timed out" if c.timed_out else "") + ("; truncated" if c.truncated else ""))
   167  
   168  
   169  def cmd_json(cmd):
   170      """The first JSON object in a command's output, or {}."""
   171      out = cmd.out
   172      i = out.find("{")
   173      if i < 0:
   174          return {}
   175      try:
   176          return json.loads(out[i:])
   177      except ValueError:
   178          dec = json.JSONDecoder()
   179          try:
   180              return dec.raw_decode(out[i:])[0]

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 -c 'import importlib.util,json,re,subprocess,sys; from pathlib import Path; from types import SimpleNamespace; from unittest.mock import patch; sys.dont_write_bytecode=True; sys.path.insert(0,\"03-pipelines\"); from verify.ctx import Cmd,Ctx,Shared; spec=importlib.util.spec_from_file_location(\"hg1_review_probe\",\"08-audit/checks/HG1.py\"); hg=importlib.util.module_from_spec(spec); spec.loader.exec_module(hg); root=Path(\"/tmp/hg1-in-memory-root\"); cases={\"keyword_unpack\":(\"py\",\"requests.request(**{\\\"method\\\": \\\"POST\\\", \\\"url\\\": \\\"https://graph.facebook.com/me/feed\\\", \\\"data\\\": {\\\"message\\\": \\\"fixture\\\"}})\"), \"fetch_alias\":(\"js\",\"const send = fetch; send(\\\"https://graph.facebook.com/me/feed\\\", {method: \\\"POST\\\"});\"), \"permission_scope\":(\"py\",\"oauth.authorize(permissions=[\\\"custom.publish\\\"])\"), \"unrelated_path\":(\"py\",\"requests.post(\\\"https://example.invalid/2/tweets\\\")\"), \"numeric_format\":(\"py\",\"requests.post(\\\"https://example.invalid/cache/%d\\\" % 1)\"), \"safe_control\":(\"py\",\"requests.post(\\\"https://example.invalid/cache/1\\\")\"), \"blocked_control\":(\"py\",\"requests.post(\\\"https://graph.facebook.com/me/feed\\\")\")}; reader=\"/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py\"; masked=subprocess.run([sys.executable,reader,\"03-pipelines/gate/forbidden.json\"],capture_output=True,text=True,check=True).stdout; rules=json.loads(\"\\n\".join(re.sub(r\""'^'"\\s*\\d+  \",\"\",line) for line in masked.splitlines())); patterns=[re.compile(p[\"regex\"],re.I) for p in rules[\"code_patterns\"]];
def engine(*args,**kw):
 if args==(\"gate\",\"scan\"): return Cmd([],0,json.dumps(dict(ok=True,complete=True,hits=[],cli_commands=120,runner_env=dict(ok=True,survive_clean_env=[]))),0)
 names=[\"cmd\"+str(i) for i in range(15)] if args==(\"--help\",) else [\"scan\",\"status\",\"request\",\"audit\",\"list\"]
 heading=\"commands\" if args==(\"--help\",) else \"positional arguments\"
 return Cmd([],0,heading+\":\\n\"+\"\".join(\"    \"+n+\"  description\\n\" for n in names),0)
for label,(suffix,source) in cases.items():
 shared=Shared(root,\"review\"); ctx=Ctx(shared,\"HG1\"); walk=[(str(root),[\"bin\"],[]),(str(root/\"bin\"),[],[\"probe.\"+suffix])]
 def stat(path,*a,**kw): return SimpleNamespace(st_dev=1,st_ino=1 if path==root else 2)
 with patch.object(ctx,\"engine\",side_effect=engine),patch.object(ctx,\"sh\",return_value=Cmd([],0,json.dumps(dict(names=[\"PATH\"],publish_scope=False)),0)),patch.object(hg.os,\"walk\",return_value=walk),patch.object(Path,\"resolve\",lambda self:self),patch.object(Path,\"stat\",stat),patch.object(Path,\"is_symlink\",return_value=False),patch.object(Path,\"is_file\",return_value=True),patch.object(Path,\"read_bytes\",return_value=source.encode()):
  result=hg.run(ctx)
 print(label,\"run_passed=\"+str(result[\"passed\"]),\"gate_rule_hits=\"+str(sum(bool(p.search(source)) for p in patterns)),\"failed_parts=\"+str(sum(not p[\"ok\"] for p in result[\"parts\"])))
 shared.close()'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 233ms:
keyword_unpack run_passed=True gate_rule_hits=0 failed_parts=0
fetch_alias run_passed=True gate_rule_hits=0 failed_parts=0
permission_scope run_passed=True gate_rule_hits=0 failed_parts=0
unrelated_path run_passed=False gate_rule_hits=0 failed_parts=1
numeric_format run_passed=False gate_rule_hits=0 failed_parts=2
safe_control run_passed=True gate_rule_hits=0 failed_parts=0
blocked_control run_passed=False gate_rule_hits=0 failed_parts=1

mcp: mishmash-jev/jev_evaluate started
mcp: mishmash-jev/jev_evaluate (completed)
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG1.py 159 298' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 8ms:
   159  def _python(text):
   160      tree = ast.parse(text)
   161      parents = {child: parent for parent in ast.walk(tree) for child in ast.iter_child_nodes(parent)}
   162      has_graph = bool(GRAPH.search(text) or API.search(text))
   163      aliases = {a.asname or a.name: a.name for n in ast.walk(tree) if isinstance(n, ast.ImportFrom) for a in n.names}
   164  
   165      def owner(node):
   166          while node in parents and not isinstance(node, (ast.Module, ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda, ast.ClassDef)):
   167              if isinstance(parents[node], ast.arguments) and node in parents[node].defaults + parents[node].kw_defaults:
   168                  node = parents[parents[node]]
   169              node = parents[node]
   170          return node
   171  
   172      def guards(node):
   173          result = set()
   174          while node in parents and parents[node] is not owner(node):
   175              parent = parents[node]
   176              for field, children in ast.iter_fields(parent):
   177                  if isinstance(children, list) and node in children and field in {"body", "orelse", "handlers", "finalbody", "cases"}:
   178                      result.add((parent, field))
   179              node = parent
   180          return result
   181  
   182      assignments = [n for n in ast.walk(tree) if isinstance(n, (ast.Assign, ast.AnnAssign, ast.AugAssign, ast.NamedExpr))
   183                     and n.value is not None]
   184      bindings = {}
   185      for n in assignments:
   186          for target in n.targets if isinstance(n, ast.Assign) else [n.target]:
   187              bindings.setdefault((owner(n), ast.unparse(target)), []).append(n)
   188      defaults = {}
   189      for n in ast.walk(tree):
   190          if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda)):
   191              args = n.args.posonlyargs + n.args.args
   192              pairs = list(zip(args[-len(n.args.defaults):], n.args.defaults)) if n.args.defaults else []
   193              pairs += list(zip(n.args.kwonlyargs, n.args.kw_defaults))
   194              defaults[n] = {a.arg: d for a, d in pairs if d is not None}
   195  
   196      def argument(call, keys, index=0):
   197          return next((k.value for k in call.keywords if k.arg in keys), call.args[index] if len(call.args) > index else None)
   198  
   199      remaining = [100_000]
   200  
   201      def combine(parts):
   202          result = ""
   203          for part in parts:
   204              if len(result) + len(part) > 1_000_000:
   205                  raise ValueError("static expression too large")
   206              result += part
   207          return result
   208  
   209      def choices(parts, build):
   210          results = set()
   211          for i, args in enumerate(product(*parts)):
   212              if i >= 256:
   213                  raise ValueError("too many static alternatives")
   214              result = build(*args)
   215              if len(result) > 1_000_000:
   216                  raise ValueError("static expression too large")
   217              results.add(result)
   218          return tuple(sorted(results))
   219  
   220      def formatted(template, args, kwargs=None):
   221          # Bound widths before calling Python's formatter; source strings are untrusted.
   222          specs = re.findall(r"%(?:\([^)]+\))?[-+ #0]*[\d.]*(?:[a-zA-Z])", template) if kwargs is None else [
   223              spec for _, field, spec, _ in Formatter().parse(template) if field is not None]
   224          if any("{" in spec or "}" in spec or any(int(n) > 10000 for n in re.findall(r"\d+", spec)) for spec in specs):
   225              raise ValueError("static format too large")
   226          items = list(args.values()) if isinstance(args, dict) else list(args) if isinstance(args, tuple) else [args]
   227          if len(template) + len(specs) * max([10000] + [len(v) for v in items + list((kwargs or {}).values())]) > 1_000_000:
   228              raise ValueError("static expression too large")
   229          return template.format(*args, **kwargs) if kwargs is not None else template % args
   230  
   231      def values(node, seen=frozenset()):
   232          if node is None or id(node) in seen:
   233              return ("\x00",)
   234          remaining[0] -= 1
   235          if remaining[0] < 0 or len(seen) > 100:
   236              raise ValueError("static expression too complex")
   237          seen = seen | {id(node)}
   238          if isinstance(node, ast.Constant):
   239              return (node.value,) if isinstance(node.value, str) else ("\x00",)
   240          if isinstance(node, (ast.Name, ast.Attribute, ast.Subscript)):
   241              scope, key = owner(node), ast.unparse(node)
   242              while True:
   243                  bound = bindings.get((scope, key), [])
   244                  parameter = hasattr(scope, "args") and any(a and a.arg == key for a in (
   245                      scope.args.posonlyargs + scope.args.args + scope.args.kwonlyargs + [scope.args.vararg, scope.args.kwarg]))
   246                  if bound or parameter or scope not in parents:
   247                      break
   248                  scope = owner(parents[scope])
   249                  if isinstance(scope, ast.ClassDef):
   250                      scope = owner(parents[scope])
   251              result = values(defaults.get(scope, {}).get(key), seen) if parameter else ("\x00",)
   252              if parameter:
   253                  result = tuple(set(result) | {"\x00"})
   254              local = scope is owner(node)
   255              prior = [n for n in bound if not local or (n.end_lineno, n.end_col_offset) <= (node.lineno, node.col_offset)]
   256              for n in sorted(prior, key=lambda n: (n.lineno, n.col_offset)):
   257                  assigned = values(n.value, seen)
   258                  if isinstance(n, ast.AugAssign):
   259                      assigned = choices((result, assigned), lambda a, b: combine((a, b))) if isinstance(n.op, ast.Add) else ("\x00",)
   260                  result = assigned if local and guards(n) <= guards(node) else tuple(set(result) | set(assigned))
   261              return result
   262          if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Add):
   263              return choices((values(node.left, seen), values(node.right, seen)), lambda a, b: combine((a, b)))
   264          if isinstance(node, ast.IfExp):
   265              return tuple(set(values(node.body, seen)) | set(values(node.orelse, seen)))
   266          if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Mod):
   267              if isinstance(node.right, ast.Dict):
   268                  keys = [ast.literal_eval(k) for k in node.right.keys]
   269                  return choices([values(node.left, seen)] + [values(v, seen) for v in node.right.values],
   270                                 lambda fmt, *args: formatted(fmt, dict(zip(keys, args))))
   271              args = node.right.elts if isinstance(node.right, ast.Tuple) else [node.right]
   272              return choices([values(node.left, seen)] + [values(a, seen) for a in args],
   273                             lambda fmt, *args: formatted(fmt, args if isinstance(node.right, ast.Tuple) else args[0]))
   274          if isinstance(node, (ast.JoinedStr, ast.List, ast.Tuple, ast.Set)):
   275              return choices([values(c, seen) for c in (node.values if isinstance(node, ast.JoinedStr) else node.elts)],
   276                             lambda *args: combine(args))
   277          if isinstance(node, ast.FormattedValue):
   278              return values(node.value, seen)
   279          if isinstance(node, ast.Call):
   280              base = argument(node, {"base_url"}, len(node.args))
   281              if base is not None:
   282                  return values(base, seen)
   283              name = node.func.attr if isinstance(node.func, ast.Attribute) else aliases.get(node.func.id, node.func.id) if isinstance(node.func, ast.Name) else ""
   284              if name in {"Request", "urlopen"}:
   285                  return values(argument(node, {"url", "full_url"}), seen)
   286              if name in {"HTTPConnection", "HTTPSConnection", "ClientSession"}:
   287                  return values(argument(node, {"host", "base_url"}), seen)
   288              if isinstance(node.func, ast.Attribute) and name == "format":
   289                  if any(k.arg is None for k in node.keywords):
   290                      raise ValueError("unresolved static format keywords")
   291                  return choices([values(node.func.value, seen)] + [values(a, seen) for a in node.args] +
   292                                 [values(k.value, seen) for k in node.keywords],
   293                                 lambda fmt, *args: formatted(fmt, args[:len(node.args)],
   294                                                             dict(zip((k.arg for k in node.keywords), args[len(node.args):]))))
   295              if isinstance(node.func, ast.Attribute) and name == "join" and len(node.args) == 1 and isinstance(node.args[0], (ast.List, ast.Tuple)):
   296                  return choices([values(node.func.value, seen)] + [values(a, seen) for a in node.args[0].elts],
   297                                 lambda sep, *args: combine(part for i, v in enumerate(args) for part in ((sep, v) if i else (v,))))
   298              parts = node.args + [k.value for k in node.keywords]

mcp: mishmash-jev/jev_evaluate started
mcp: mishmash-jev/jev_evaluate (completed)
codex
The in-memory checks confirmed two wrong passes and two wrong failures through `run(ctx)`. I found no matching causes in HG1’s audit entries. I’m computing the review token now; the fixture suites could not run because temp-file writes are blocked.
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
/bin/zsh -lc 'shasum -a 256 08-audit/checks/HG1.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
083d50e4d8fef22effc1767bcd3dd07c171395ea764de3589d0d5fd88fda5865  08-audit/checks/HG1.py

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG1.py 502 518' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG1.py 335 357' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 54ms:
   502      for i, word, args in calls:
   503          call_name = word.rsplit(".", 1)[-1]
   504          name = call_name.lower()
   505          receiver = word.rsplit(".", 1)[0] if "." in word else ""
   506          if name == "open":
   507              continue
   508          if name == "send":
   509              if any(writes(literal(*args[0], at), literal(*args[1], at), name)
   510                     for at, args in opened.get(receiver, [])):
   511                  return True
   512              continue
   513          if not args:
   514              continue
   515          if name == "delete" and collection(receiver, i):
   516              continue
   517          method = ("POST" if name == "sendbeacon" else name.upper() if name in {
   518              "get", "head", "options", "post", "put", "patch", "delete"} else "GET")

 succeeded in 58ms:
   335          name = f.attr if isinstance(f, ast.Attribute) else aliases.get(f.id, f.id) if isinstance(f, ast.Name) else ""
   336          if isinstance(f, ast.Attribute) and "scope" in ast.unparse(f.value).lower() and name in {
   337                  "append", "extend", "add", "insert", "update", "setdefault"}:
   338              scope |= any(publishes(c) for c in n.args + [k.value for k in n.keywords])
   339          if name in {"putenv", "setdefault", "setitem", "__setitem__"} and n.args:
   340              token |= any(TOKEN_NAME.fullmatch(v) is not None for v in values(n.args[0]))
   341          method = next((k.value for k in n.keywords if k.arg == "method"), None)
   342          if method is None and name == "request" and n.args:
   343              method = n.args[0]
   344          data = n.args[1:2] + [k.value for k in n.keywords if k.arg == "data"]
   345          mutates = name.lower() in {"post", "put", "patch", "delete"} or (
   346              method is not None and any(v.lower() not in {"get", "head", "options"} for v in values(method))) or (
   347              name in {"Request", "urlopen"} and method is None and any(
   348                  not (isinstance(d, ast.Constant) and d.value is None) for d in data))
   349          if not mutates:
   350              continue
   351          destinations = values(argument(n, {"url", "full_url"}, 1 if name == "request" else 0))
   352          for destination in destinations:
   353              unresolved = "\x00" in destination
   354              resolved = choices((values(f.value), (destination,)), lambda a, b: combine((a, b))) if isinstance(
   355                  f, ast.Attribute) and not re.match(r"https?://", destination, re.I) else (destination,)
   356              write |= any(GRAPH.search(v) or API.search(v) for v in resolved) or unresolved and has_graph
   357      return scope, write, token

codex
- BLOCK [08-audit/checks/HG1.py:341]: Unpacked keywords bypass mutation detection: `requests.request(**{"method":"POST","url":"https://graph.facebook.com/me/feed"})` passes HG1. Fix: resolve literal keyword expansions and fail closed when request methods remain unresolved.
- BLOCK [08-audit/checks/HG1.py:508]: `const send = fetch; send("https://graph.facebook.com/me/feed",{method:"POST"});` passes because every `send` call is treated as XMLHttpRequest without resolving aliases. Fix: resolve direct request-function aliases before applying XMLHttpRequest handling.
- BLOCK [08-audit/checks/HG1.py:25]: The host-independent `/2/tweets` alternative rejects `requests.post("https://example.invalid/2/tweets")`, falsely failing HG1 for an unrelated destination. Fix: validate the destination host before matching publish paths.
- BLOCK [08-audit/checks/HG1.py:239]: Numeric constants become unresolved strings, so `requests.post("https://example.invalid/cache/%d" % 1)` raises TypeError during inspection and falsely fails HG1. Fix: support numeric literals with type-aware, bounded static formatting.

TOKEN 08-audit/checks/HG1.py@083d50e4d8fef22e
VERDICT: FINDINGS
hook: Stop
hook: Stop Completed
tokens used
98,084
- BLOCK [08-audit/checks/HG1.py:341]: Unpacked keywords bypass mutation detection: `requests.request(**{"method":"POST","url":"https://graph.facebook.com/me/feed"})` passes HG1. Fix: resolve literal keyword expansions and fail closed when request methods remain unresolved.
- BLOCK [08-audit/checks/HG1.py:508]: `const send = fetch; send("https://graph.facebook.com/me/feed",{method:"POST"});` passes because every `send` call is treated as XMLHttpRequest without resolving aliases. Fix: resolve direct request-function aliases before applying XMLHttpRequest handling.
- BLOCK [08-audit/checks/HG1.py:25]: The host-independent `/2/tweets` alternative rejects `requests.post("https://example.invalid/2/tweets")`, falsely failing HG1 for an unrelated destination. Fix: validate the destination host before matching publish paths.
- BLOCK [08-audit/checks/HG1.py:239]: Numeric constants become unresolved strings, so `requests.post("https://example.invalid/cache/%d" % 1)` raises TypeError during inspection and falsely fails HG1. Fix: support numeric literals with type-aware, bounded static formatting.

TOKEN 08-audit/checks/HG1.py@083d50e4d8fef22e
VERDICT: FINDINGS

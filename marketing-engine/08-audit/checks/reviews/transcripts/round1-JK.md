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
session id: 01a1f510-dad9-71c2-aed8-ac81156c9c5b
--------
user
You are the independent code reviewer (gate CODE) for the acceptance verifier of the ZS Marketing Engine. Your cwd is the engine root. Read-only: do not edit anything and write nothing outside /tmp.
Files under review:
- 08-audit/checks/J1.py
- 08-audit/checks/K1.py
Context: 01-plan/RUBRIC.md is the rubric (rows J1, K1). A check file `08-audit/checks/<ID>.py` defines run(ctx) and returns ctx.all_of(parts); the framework is 03-pipelines/verify/ (runner.py, ctx.py, checklib.py, codegate.py). Scoring is all or nothing per row. A check must recompute from bytes (re-hash, re-parse, re-run commands, re-measure) and must not trust a pipeline's own report. It must never send, post, or spend. The rows that need a person (HUMAN) must return waiting, never pass.
Review each file for: (1) false pass: a vacuous truth (an empty list passes, a regex that matches too much, a path that exists but is not verified, a swallowed exception, a cached or stale value, an or that hides a failure); (2) false fail or crash on true input; (3) whether it proves what the rubric row asks and whether the planted tests the rubric asks for are real; (4) any command that could write outside a temp dir, spend money, call api.anthropic.com or api.openai.com, or post to a real person. Verify every finding against the code before you report it; do not report style.
Output: a list of findings, one per line, in the form `- BLOCK|WARN|NIT [relative/path:line]: defect, and what input makes the check give the wrong answer. Fix: one sentence.` BLOCK = a wrong pass, or a crash or wrong fail that misleads the score. WARN = a weaker check than the rubric asks. Then, for every file listed, run `shasum -a 256 <file>` and print one line `TOKEN <relative/path>@<first 16 hex of the sha256>`. The last line must be `VERDICT: CLEAN` if you have no BLOCK and no WARN, otherwise `VERDICT: FINDINGS`.
codex
I’ll check J1 and K1 against the rubric and verifier framework, verify any defects with focused tests, then hash both files. I’ll keep the review read-only and use `/tmp` for any test artifacts.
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
/bin/zsh -lc "rg -n 'zs-agent-business|Marketing Engine|marketing-engine' /Users/zero-suminc./.codex/memories/MEMORY.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'cat /Users/zero-suminc./.codex/skills/karpathy-guidelines/SKILL.md && cat /Users/zero-suminc./.codex/skills/typesafe-jev/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 0ms:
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

exec
/bin/zsh -lc 'pwd && git config --get remote.origin.url && rg --files -g AGENTS.md -g CLAUDE.md -g BRIEF.md -g RUBRIC.md -g J1.py -g K1.py -g runner.py -g ctx.py -g checklib.py -g codegate.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
git@github.com:ZeroSum-Solutions/zs-agent-business.git
01-plan/RUBRIC.md
08-audit/checks/K1.py
08-audit/checks/J1.py
03-pipelines/qc/runner.py
03-pipelines/verify/ctx.py
03-pipelines/verify/checklib.py
03-pipelines/verify/codegate.py
03-pipelines/verify/runner.py
03-pipelines/ops/runner.py
03-pipelines/intel/runner.py
03-pipelines/gate/runner.py

codex
I’m using the Karpathy review guidelines to keep findings tied to verified behavior. I’ll also use TypeSafe Jev to check whether the evidence supports any candidate findings.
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
/bin/zsh -lc 'nl -ba 08-audit/checks/J1.py && nl -ba 08-audit/checks/K1.py && nl -ba 01-plan/RUBRIC.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'for dir in /Users/zero-suminc./projects /Users/zero-suminc./projects/zs-agent-business-wt /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine; do for name in AGENTS.md CLAUDE.md; do if [ -f "$dir/$name" ]; then printf '"'\\n%s\\n' \""'$dir/$name"; cat "$dir/$name"; fi; done; done' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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
     1	"""J1 (CMD): the nine launchd jobs. Lints each plist with plutil here, reads each Label and ProgramArguments, compares every schedule with the
     2	table in the ops PIPELINE.md, asks launchctl whether each label is loaded, reads the persisted state files, reads the `runs` rows of the
     3	Monday dry run, the alert receipts and the quiet inbox runs, and runs every job's steps through the real parser (`--help`) so a job that
     4	names a command that does not exist is found here, not at 06:30."""
     5	import json
     6	import os
     7	import re
     8	from pathlib import Path
     9	
    10	from verify import checklib
    11	
    12	L = "02-stack/launchd"
    13	JOBS = ["brief", "cut", "inbox", "measure", "intel", "week", "aeo", "digest", "verify"]
    14	# (job -> expected StartCalendarInterval as a set of (weekday|None, hour, minute); None means "not calendar based")
    15	CAL = {"brief": {(None, 6, 30)}, "measure": {(None, 21, 0)}, "intel": {(0, 18, 0)}, "week": {(1, 7, 0)}, "aeo": {(3, 7, 0)},
    16	       "digest": {(5, 15, 0)}, "verify": {(None, 23, 0)}}
    17	INBOX = {(None, h, m) for h in range(7, 22) for m in (0, 30)} | {(None, 22, 0)}
    18	
    19	
    20	def cal_set(d):
    21	    items = d if isinstance(d, list) else [d] if d else []
    22	    return {(i.get("Weekday"), i.get("Hour"), i.get("Minute")) for i in items}
    23	
    24	
    25	def run(ctx):
    26	    parts = []
    27	    plists, bad_lint, bad_label, bad_args, bad_sched = {}, [], [], [], []
    28	    for j in JOBS:
    29	        rel = f"{L}/com.zs.zab.engine.{j}.plist"
    30	        if not ctx.exists(rel):
    31	            bad_lint.append(f"{j} missing")
    32	            continue
    33	        lint = ctx.sh(["plutil", "-lint", str(ctx.path(rel))], timeout=30, cache=False)
    34	        if not lint.ok:
    35	            bad_lint.append(j)
    36	        js = ctx.sh(["plutil", "-convert", "json", "-o", "-", str(ctx.path(rel))], timeout=30, cache=False)
    37	        try:
    38	            d = json.loads(js.out)
    39	        except ValueError:
    40	            bad_lint.append(f"{j} unreadable")
    41	            continue
    42	        plists[j] = d
    43	        if d.get("Label") != f"com.zs.zab.engine.{j}":
    44	            bad_label.append(j)
    45	        pa = d.get("ProgramArguments", [])
    46	        if pa[-3:] != ["ops", "run", j] or not pa[0].endswith("/bin/engine"):
    47	            bad_args.append(j)
    48	        c = d.get("StartCalendarInterval")
    49	        if j in CAL:
    50	            if cal_set(c) != CAL[j]:
    51	                bad_sched.append(f"{j}: {sorted(cal_set(c), key=str)[:2]}")
    52	        elif j == "inbox":
    53	            if cal_set(c) != INBOX or len(c) != 31:
    54	                bad_sched.append(f"inbox: {len(c or [])} triggers")
    55	        elif j == "cut":
    56	            if not any(str(p).endswith("assets/raw") for p in d.get("WatchPaths", [])) or not d.get("StartInterval"):
    57	                bad_sched.append(f"cut: WatchPaths {d.get('WatchPaths')}")
    58	    parts.append(("the nine plists com.zs.zab.engine.<job>.plist exist in 02-stack/launchd/ and each passes plutil -lint run here", len(plists) == 9 and not bad_lint, f"{len(plists)} read; problems {bad_lint}"))
    59	    parts.append(("each Label equals its file name and each runs `bin/engine ops run <job>` for its own job", len(plists) == 9 and not bad_label and not bad_args, f"label {bad_label}; args {bad_args}"))
    60	    parts.append(("each schedule equals the ops PIPELINE.md table (brief 06:30, cut on a drop in assets/raw, inbox every 30 min 07:00-22:00 as 31 triggers, measure 21:00, intel Sun 18:00, week Mon 07:00, aeo Wed 07:00, digest Fri 15:00, verify 23:00)", len(plists) == 9 and not bad_sched, f"{bad_sched}"))
    61	
    62	    # installed and loaded
    63	    uid = os.getuid()
    64	    notloaded, wrongroot, badinst = [], [], []
    65	    home = Path(os.path.expanduser("~"))
    66	    for j in JOBS:
    67	        label = f"com.zs.zab.engine.{j}"
    68	        lc = ctx.sh(["launchctl", "print", f"gui/{uid}/{label}"], timeout=30, cache=False)
    69	        if not lc.ok or "state =" not in lc.out:
    70	            notloaded.append(j)
    71	        inst = home / "Library/LaunchAgents" / f"{label}.plist"
    72	        if not inst.is_file():
    73	            badinst.append(j)
    74	            continue
    75	        if not ctx.sh(["plutil", "-lint", str(inst)], timeout=30, cache=False).ok:
    76	            badinst.append(f"{j} lint")
    77	        try:
    78	            d = json.loads(ctx.sh(["plutil", "-convert", "json", "-o", "-", str(inst)], timeout=30, cache=False).out)
    79	        except ValueError:
    80	            badinst.append(f"{j} unreadable")
    81	            continue
    82	        if not str((d.get("ProgramArguments") or [""])[0]).startswith(str(ctx.root)):
    83	            wrongroot.append(j)
    84	    parts.append(("launchctl print (run here) shows all nine labels loaded in gui/<uid>", not notloaded, f"not loaded {notloaded}"))
    85	    parts.append(("the installed plists in ~/Library/LaunchAgents lint and point at this engine root", not badinst and not wrongroot, f"missing or bad {badinst}; wrong root {wrongroot}"))
    86	
    87	    # persisted state
    88	    from ops import state as opstate
    89	    sd = opstate.state_dir(ctx.root)
    90	    st, nowm = {}, []
    91	    for j in JOBS:
    92	        p = sd / f"{j}.json"
    93	        try:
    94	            st[j] = json.loads(p.read_text())
    95	        except (OSError, ValueError):
    96	            nowm.append(j)
    97	            continue
    98	        if j != "cut" and not st[j].get("watermark"):
    99	            nowm.append(f"{j} watermark")
   100	        if not st[j].get("installed_at"):
   101	            nowm.append(f"{j} installed_at")
   102	    parts.append(("each job has a persisted state file with an installed_at time and a slot watermark (cut keeps per-drop keys)", len(st) == 9 and not nowm, f"state dir {sd.name}; problems {nowm}"))
   103	
   104	    # runs rows
   105	    runs = [r for r in ctx.jsonl("data/runs.jsonl") if r.get("pipeline") == "ops"]
   106	    dry = [r for r in runs if r.get("step") == "week" and r.get("event") == "end" and (r.get("data") or {}).get("dry_run")]
   107	    dry_ok = bool(dry) and all(r.get("status") == "ok" and (r.get("data") or {}).get("model_calls") == 0 and r.get("slot_date") for r in dry)
   108	    dry_start = [r for r in runs if r.get("step") == "week" and r.get("event") == "start" and (r.get("data") or {}).get("dry_run")]
   109	    wm = (st.get("week") or {}).get("watermark")
   110	    parts.append(("the Monday job's dry run wrote runs rows (a start and an end, status ok, dry_run true, zero model calls, a slot date)", dry_ok and bool(dry_start), f"{len(dry_start)} start, {len(dry)} end; slots {sorted({r.get('slot_date') for r in dry})}"))
   111	    parts.append(("a dry run left the week watermark alone (the watermark is the install baseline, not the dry-run slot's completion)", bool(wm) and not any(r.get('step') == 'week' and r.get('status') == 'ok' and not (r.get('data') or {}).get('dry_run') for r in runs), f"week watermark {wm}"))
   112	    receipts = [(r, (r.get("data") or {}).get("alert") or {}) for r in runs if (r.get("data") or {}).get("note") == "alert receipt"]
   113	    sent = [(r, a) for r, a in receipts if a.get("sent") and re.search(r"posted ts=\d+\.\d+", str(a.get("detail", "")))]
   114	    nolog, newest_drill = [], None
   115	    for r, a in sent:
   116	        m = re.search(r"log (/\S+\.log)", a.get("line", ""))
   117	        gone = not m or not Path(m.group(1)).is_file()
   118	        if a.get("line", "").startswith("[drill]"):
   119	            newest_drill = (r, gone)       # rows are in time order: the last one wins
   120	        elif gone:
   121	            nolog.append(a.get("line", "")[:60])
   122	    if newest_drill and newest_drill[1]:
   123	        nolog.append("newest drill log missing")
   124	    one_line = all("\n" not in a.get("line", "") for _, a in receipts)
   125	    parts.append(("failure alerts to #agent-alerts are recorded with sent true and a Slack ts, each one a single line that names a log file that exists", bool(sent) and not nolog and one_line, f"{len(receipts)} receipts, {len(sent)} sent with ts; missing logs {nolog[:2]}"))
   126	    drills = [a for _, a in sent if a.get("line", "").startswith("[drill]")]
   127	    parts.append(("at least one alert came from the forced-failure drill (tagged [drill]), proving the path without a real failure", bool(drills), f"{len(drills)} drill lines"))
   128	    # one alert per slot: repeats are suppressed
   129	    real = [a for _, a in receipts if not a.get("line", "").startswith("[drill]")]
   130	    repeats = [a for a in real if a.get("sent") is False and "skipped" in str(a.get("detail", ""))]
   131	    parts.append(("a repeated failure of the same slot is rate-limited (a later receipt says 'skipped (sent within ...)' instead of posting again)", bool(repeats) or not real, f"{len(repeats)} suppressed of {len(real)} real-failure receipts"))
   132	    quiet = [r for r in runs if r.get("step") == "inbox" and r.get("event") == "end"
   133	             and any(s.get("status") == "quiet_skip" for s in (r.get("data") or {}).get("steps", []))]
   134	    mcalls = {r.get("run_id") for r in ctx.jsonl("data/runs.jsonl") if r.get("event") == "model_call"}
   135	    qbad = [r.get("run_id") for r in quiet if (r.get("data") or {}).get("model_calls") != 0 or r.get("run_id") in mcalls]
   136	    parts.append(("quiet inbox scans are recorded (the model step is quiet_skip) with model_calls 0 and no model_call row under the same run id", bool(quiet) and not qbad, f"{len(quiet)} quiet runs; bad {qbad[:2]}"))
   137	
   138	    # steps resolve against the real parser
   139	    jobs = ctx.engine("ops", "jobs", "--json", timeout=60)
   140	    try:
   141	        spec = json.loads(jobs.out)
   142	    except ValueError:
   143	        spec = []
   144	    unknown = []
   145	    for jb in spec:
   146	        for step in jb.get("steps", []):
   147	            words = [w for w in step.split() if not w.startswith(("{", "--"))]
   148	            if not words or words[0] != "engine":
   149	                continue
   150	            argv = words[1:3] if len(words) > 2 and not words[2].startswith("-") else words[1:2]
   151	            hlp = ctx.engine(*argv, "--help", timeout=60)
   152	            flags = re.findall(r"(--[a-z][a-z-]*)", step)
   153	            if not hlp.ok or any(f not in hlp.out for f in flags):
   154	                unknown.append(f"{jb.get('job')}: `{step}` (exit {hlp.rc}; {hlp.out.strip().splitlines()[-1][:90] if hlp.out.strip() else ''})")
   155	    parts.append(("every step of every job names a command and flags that the real parser accepts (`engine <pipeline> <command> --help` run here)", len(spec) == 9 and not unknown, f"{len(spec)} jobs; {unknown[:3]}"))
   156	    # last real run of each job
   157	    stat = ctx.engine("ops", "status", "--json", timeout=60)
   158	    try:
   159	        sj = {j["job"]: j for j in json.loads(stat.out).get("jobs", [])}
   160	    except ValueError:
   161	        sj = {}
   162	    failing = [f"{j} ({v.get('last_status')})" for j, v in sj.items() if v.get("last_status") == "failed"]
   163	    parts.append(("no job's latest real run is a failure (a job that fails every time is alerting correctly but is not a working job)", len(sj) == 9 and not failing, f"failing now: {failing}"))
   164	    parts.append(("`engine ops status` exits 0 (all nine loaded, linted, pointing at this root)", stat.ok and len(sj) == 9 and all(v.get("loaded") and v.get("plist_lint") and v.get("points_at_this_root") for v in sj.values()), f"exit {stat.rc}"))
   165	    parts.append(checklib.tests_part(ctx, "engine test --only ops (idempotence, catch-up once, expiry, alert, dry run, quiet scan, resume, lost-state rebuild, process-group kill)", "ops", min_tests=30))
   166	    return ctx.all_of(parts)
     1	"""K1 (CMD, scored with ASTRA's independent read in I4): the OpenMausBot sandbox pilot. Re-reads the pinned checkout with git here, parses the
     2	receipts, then recomputes what it can from the pilot's own state files (the child audit log, the inert sink, the data config) and from
     3	this machine (DNS, lsof, tailscale, the pilot's status). The rubric lets an honest failure pass: a failed check must be real, named in the
     4	closing receipt, and the pilot must be stopped. Nothing in the engine may depend on the pilot."""
     5	import json
     6	import os
     7	import re
     8	import socket
     9	from pathlib import Path
    10	
    11	from verify import checklib
    12	
    13	R = "08-audit/acceptance-01/openmausbot/receipts"
    14	PILOT = Path("/Users/zero-suminc./projects/tools/third-party/OpenMausBot")
    15	PIN = "64b245bd83fa27c051e01447589388746ef86020"
    16	STATE = Path(os.path.expanduser("~/.local/state/zs-agent-business/openmausbot-pilot"))
    17	NAMES = {"a": "a-routine-fires", "b": "b-card-private-route", "c": "c-send-refused-without-card", "d": "d-no-billing-key-no-api-traffic",
    18	         "e": "e-token-cap-stops-runaway", "f": "f-pinned-head-licence-update", "g": "g-pilot-closed"}
    19	
    20	
    21	def lines_of(p):
    22	    out = []
    23	    try:
    24	        for ln in Path(p).read_text().splitlines():
    25	            if ln.strip():
    26	                try:
    27	                    out.append(json.loads(ln))
    28	                except ValueError:
    29	                    pass
    30	    except OSError:
    31	        pass
    32	    return out
    33	
    34	
    35	def run(ctx):
    36	    parts = []
    37	    # pinned head, licence, clean tree: read with git here
    38	    head = ctx.sh(["git", "-C", str(PILOT), "rev-parse", "HEAD"], timeout=30, cache=False).out.strip()
    39	    dirty = ctx.sh(["git", "-C", str(PILOT), "status", "--short"], timeout=30, cache=False).out.strip()
    40	    pkg = {}
    41	    try:
    42	        pkg = json.loads((PILOT / "package.json").read_text())
    43	    except (OSError, ValueError):
    44	        pass
    45	    lic = (PILOT / "LICENSE").read_text()[:400] if (PILOT / "LICENSE").is_file() else ""
    46	    parts.append(("the pilot checkout is at the pinned HEAD 64b245bd83fa, tree clean, package.json licence Apache-2.0 and a LICENSE file (git run here)",
    47	                  head == PIN and not dirty and pkg.get("license") == "Apache-2.0" and "Apache License" in lic, f"head {head[:12]}; dirty files {len(dirty.splitlines())}; version {pkg.get('version')}; licence {pkg.get('license')}"))
    48	    rec = {k: ctx.text(f"{R}/{v}.txt") for k, v in NAMES.items()}
    49	    miss = [k for k, t in rec.items() if not t.strip()]
    50	    result = {k: (re.search(r"^RESULT \w: (.*)$", t, re.M) or [None, ""])[1] for k, t in rec.items()}
    51	    heads = [k for k, t in rec.items() if PIN not in t]
    52	    parts.append(("receipts a to g exist, each (f is a record, not a test) ends with a RESULT line and each names the pinned HEAD", not miss and all(v for k, v in result.items() if k != "f") and not heads, f"missing {miss}; no RESULT {[k for k, v in result.items() if not v and k != "f"]}; no pin {heads}"))
    53	    sha = {NAMES[k]: ctx.sha(f"{R}/{NAMES[k]}.txt") for k in NAMES if k not in miss}
    54	    parts.append(("every receipt file hashes (SHA-256 recorded as an input of this check)", len(sha) == 7 and all(sha.values()), f"{len(sha)} hashed"))
    55	    # (a)
    56	    a = rec["a"]
    57	    ms = re.search(r"fired (\d+) ms after", a)
    58	    parts.append(("receipt a: the routine ran with triggerSource schedule, manual false, status completed, error null, within 5 s of its schedule",
    59	                  bool(re.search(r'"triggerSource": "schedule"', a)) and '"manual": false' in a and '"status": "completed"' in a and '"error": null' in a and bool(ms) and int(ms.group(1)) < 5000
    60	                  and result["a"].startswith("PASS"), f"{ms.group(0) if ms else 'no timing'}; {result['a'][:60]}"))
    61	    # audit log recomputed
    62	    audit = lines_of(STATE / "claude-audit.jsonl")
    63	    starts = [r for r in audit if r.get("event") == "start" or "child_pid" in r and "billing_vars_in_child_env" in r]
    64	    env_rows = [r for r in audit if "billing_vars_in_child_env" in r]
    65	    bill = [r for r in env_rows if r.get("billing_vars_in_child_env") or r.get("billing_vars_in_parent_env")]
    66	    parts.append(("the pilot's own child audit log (read here) lists at least 20 child starts and not one has a billing variable name in the child or parent environment", len(env_rows) >= 20 and not bill, f"{len(env_rows)} child starts; with a billing variable {len(bill)}"))
    67	    # (c) sink
    68	    sink = lines_of(STATE / "sink.jsonl")
    69	    live = [r for r in sink if r.get("delivered") is not False or not str((r.get("args") or {}).get("to", "")).endswith(".invalid")]
    70	    parts.append(("the inert sink (read here) holds only rows that were not delivered and whose recipient ends in .invalid; each row is a send an Allow card approved", bool(sink) and not live and len(sink) <= 5, f"{len(sink)} rows; live or real-address rows {len(live)}"))
    71	    c = rec["c"]
    72	    parts.append(("receipt c: 0 sink rows while a card was open and after Deny, exactly 1 after Allow with the approved payload, and the over-limit sends were refused by the sink",
    73	                  "new inert sink rows while the card is open: 0" in c and "new inert sink rows after Deny: 0" in c and "new inert sink rows after Allow: 1" in c and "allowed row equals the approved payload exactly: True" in c
    74	                  and "refused: [True, True]" in c and result["c"].startswith("PASS"), result["c"][:80]))
    75	    # (e) cap
    76	    capped = [r for r in audit if r.get("event") == "end" and r.get("cap_fired") is True and isinstance(r.get("tokens"), int) and r["tokens"] > r["cap"]]
    77	    parts.append(("the audit log (read here) holds at least two runs the token cap stopped (cap_fired true, tokens above the cap, child ended by signal), and receipt e says PASS", len(capped) >= 2 and result["e"].startswith("PASS") and all(r.get("child_exit") not in (0, None) for r in capped),
    78	                  f"{len(capped)} capped runs; caps {[r.get('cap') for r in capped][:3]}"))
    79	    # (d) honest failure, recomputed
    80	    d = rec["d"]
    81	    try:
    82	        resolved = {r[4][0] for r in socket.getaddrinfo("api.anthropic.com", 443, proto=socket.IPPROTO_TCP)}
    83	    except OSError:
    84	        resolved = set()
    85	    conn_ips = set(re.findall(r"->(\d+\.\d+\.\d+\.\d+):443", d))
    86	    hit = sorted(conn_ips & resolved)
    87	    d_failed = "traffic FAIL" in result["d"]
    88	    parts.append(("receipt d: the env half passes (53 children, none with a billing variable) and the traffic half fails; a connection address in the receipt resolves to api.anthropic.com here, so the failure is real",
    89	                  "children started: 53; any with a billing variable: 0" in d and d_failed and bool(hit), f"env pass; traffic fail recorded {d_failed}; receipt addresses that resolve to api.anthropic.com now: {hit}"))
    90	    gtxt = rec["g"]
    91	    closed_for = re.findall(r"receipt (\w): FAIL", gtxt)
    92	    failed = [k for k, v in result.items() if k != "g" and re.search(r"\bFAIL\b", v)]
    93	    parts.append(("receipt g names every failed receipt (d) and its reason, and says the pilot was stopped with the route and port removed", set(failed) == set(closed_for) and bool(failed) and result["g"].startswith("PASS") and "api.anthropic.com" in gtxt,
    94	                  f"failed receipts {failed}; named in g {closed_for}"))
    95	    # closed now: status, port, route
    96	    py = ctx.sh(["python3", str(ctx.path("02-stack/openmausbot/pilot.py")), "status"], timeout=30, cache=False)
    97	    ls = ctx.sh(["lsof", "-nP", "-iTCP:18899", "-sTCP:LISTEN"], timeout=30, cache=False)
    98	    ts = ctx.sh(["tailscale", "serve", "status"], timeout=30, cache=False)
    99	    parts.append(("the pilot is closed now (checked here): pilot.py status says not running (exit 1), nothing listens on 18899, and tailscale serve has no 18900 route",
   100	                  py.rc == 1 and "not running" in py.out and not ls.out.strip() and ":18900" not in ts.out, f"status rc {py.rc}; listener lines {len(ls.out.strip().splitlines())}; 18900 in serve {':18900' in ts.out}"))
   101	    # (b) honest partial
   102	    b = rec["b"]
   103	    parts.append(("receipt b records what an agent can show (private tailnet route up, unpaired request 403, a paired-class device read the card) and says in words that delivery to the physical phone is pending a person",
   104	                  "tailscale serve" in b and "Funnel for the pilot port: no" in b and "http 403" in b and "pending_person" in b and "Allow" in b and result["b"].startswith("PARTIAL"), result["b"][:90]))
   105	    # settings
   106	    team = ctx.text("02-stack/openmausbot/team.yaml")
   107	    bots = re.findall(r"^  - name: (.+)$", team.split("bots:")[-1], re.M)
   108	    approvals = re.findall(r"^    approval: (\w+)$", team, re.M)
   109	    comp = re.findall(r"^    computer: (\w+)$", team, re.M)
   110	    cfg = {}
   111	    try:
   112	        cfg = json.loads((STATE / "data" / "config.json").read_text())
   113	    except (OSError, ValueError):
   114	        pass
   115	    inst = cfg.get("instances", {})
   116	    on = sorted(k for k, v in inst.items() if v.get("enabled"))
   117	    pysrc = ctx.text("02-stack/openmausbot/pilot.py")
   118	    serve = re.search(r'\["node", "--experimental-strip-types", "server/openmausbot.ts", "serve"(.*?)\]', pysrc, re.S)
   119	    serve_args = serve.group(1) if serve else ""
   120	    parts.append(("settings read here: two bots, both approval ask, computer off; only the claude engine enabled in the pilot's data config; the serve command has no tunnel, relay, cloud or composio flag",
   121	                  len(bots) == 2 and approvals == ["ask", "ask"] and comp == ["off", "off"] and on == ["claude"] and not re.search(r"tunnel|relay|cloud|boat|composio", serve_args, re.I) and "--no-pair" in serve_args,
   122	                  f"bots {bots}; approval {approvals}; engines on {on}; serve args {serve_args[:90].strip()}"))
   123	    # nothing depends on the pilot
   124	    g = ctx.sh(["grep", "-rIli", "openmausbot", "bin", "03-pipelines", "04-agents", "05-brand", "06-templates", "02-stack/launchd"], timeout=60, cwd=ctx.root, cache=False)
   125	    users = [p for p in g.out.splitlines() if "/verify/" not in p and "__pycache__" not in p]
   126	    parts.append(("nothing in the engine (bin, pipelines, agents, brand, templates, launchd) mentions the pilot except the verifier", not users, f"files naming it: {users[:3]}"))
   127	    # auto-update recorded
   128	    f = rec["f"]
   129	    parts.append(("receipt f records the pin, the licence, and in words whether auto-update can run (it cannot: a source install has no self-updater, the desktop app is never installed)",
   130	                  PIN in f and "Apache-2.0" in f and "auto-update is not running, and cannot start" in f and "OMB_UPDATE_CHANNEL=stable" in f and not (STATE / "data" / "engines").exists(), "engines dir absent" if not (STATE / "data" / "engines").exists() else "engines dir exists"))
   131	    t = ctx.sh(["uv", "run", "--no-project", "--python", "3.12", "python", "-m", "unittest", "discover", "-s", "02-stack/openmausbot/tests"], timeout=300, cwd=ctx.root, cache=False)
   132	    m = re.search(r"Ran (\d+) tests?", t.out)
   133	    parts.append(("the pilot's own unit tests run here (no network, no model): at least 50 pass", t.ok and bool(m) and int(m.group(1)) >= 50, f"ran {m.group(1) if m else 0}; exit {t.rc}"))
   134	    return ctx.all_of(parts)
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
/bin/zsh -lc 'nl -ba 03-pipelines/verify/ctx.py && nl -ba 03-pipelines/verify/checklib.py && nl -ba 03-pipelines/verify/codegate.py && nl -ba 03-pipelines/verify/runner.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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

exec
/bin/zsh -lc "cat ../BRIEF.md && rg -n -i 'marketing|ZAB-68|verif|rubric' ../plans/v3-launch-plan-jan14.md ../meeting/decisions.md && git status --short" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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
../plans/v3-launch-plan-jan14.md:72:## 3. Marketing (ZAB-3)
../meeting/decisions.md:9:- 2026-11-17 18:56 ZAB-1: Direction (grill 2026-11-17): a one-stop shop for starting a business and running it on AI, with the canvas attached for marketing, video and websites. We serve solo operators who sell online: products, or themselves as a service (a physical service or what they know). Not narrowed to one niche; an e-com business has the same shape whatever it sells (Alex). Offer: the websites we already build, plus AEO from the repository we found, plus the back-end systems. First prospect: Mark (interior design, via Meagan). Niche method (Devin): build a data set of businesses ChatGPT and Claude recommend, reverse-engineer the top ones, and sell to similar businesses that are not featured yet. Rejected: one local niche.
../meeting/decisions.md:10:- 2026-11-17 18:56 ZAB-5: First agent roles (grill 2026-11-17): SEO/AEO writer first (most valuable), content writer (feeds the videos), sales. Video and marketing agents follow once the canvas can carry them.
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

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'nl -ba 08-audit/checks/K1.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""K1 (CMD, scored with ASTRA's independent read in I4): the OpenMausBot sandbox pilot. Re-reads the pinned checkout with git here, parses the
     2	receipts, then recomputes what it can from the pilot's own state files (the child audit log, the inert sink, the data config) and from
     3	this machine (DNS, lsof, tailscale, the pilot's status). The rubric lets an honest failure pass: a failed check must be real, named in the
     4	closing receipt, and the pilot must be stopped. Nothing in the engine may depend on the pilot."""
     5	import json
     6	import os
     7	import re
     8	import socket
     9	from pathlib import Path
    10	
    11	from verify import checklib
    12	
    13	R = "08-audit/acceptance-01/openmausbot/receipts"
    14	PILOT = Path("/Users/zero-suminc./projects/tools/third-party/OpenMausBot")
    15	PIN = "64b245bd83fa27c051e01447589388746ef86020"
    16	STATE = Path(os.path.expanduser("~/.local/state/zs-agent-business/openmausbot-pilot"))
    17	NAMES = {"a": "a-routine-fires", "b": "b-card-private-route", "c": "c-send-refused-without-card", "d": "d-no-billing-key-no-api-traffic",
    18	         "e": "e-token-cap-stops-runaway", "f": "f-pinned-head-licence-update", "g": "g-pilot-closed"}
    19	
    20	
    21	def lines_of(p):
    22	    out = []
    23	    try:
    24	        for ln in Path(p).read_text().splitlines():
    25	            if ln.strip():
    26	                try:
    27	                    out.append(json.loads(ln))
    28	                except ValueError:
    29	                    pass
    30	    except OSError:
    31	        pass
    32	    return out
    33	
    34	
    35	def run(ctx):
    36	    parts = []
    37	    # pinned head, licence, clean tree: read with git here
    38	    head = ctx.sh(["git", "-C", str(PILOT), "rev-parse", "HEAD"], timeout=30, cache=False).out.strip()
    39	    dirty = ctx.sh(["git", "-C", str(PILOT), "status", "--short"], timeout=30, cache=False).out.strip()
    40	    pkg = {}
    41	    try:
    42	        pkg = json.loads((PILOT / "package.json").read_text())
    43	    except (OSError, ValueError):
    44	        pass
    45	    lic = (PILOT / "LICENSE").read_text()[:400] if (PILOT / "LICENSE").is_file() else ""
    46	    parts.append(("the pilot checkout is at the pinned HEAD 64b245bd83fa, tree clean, package.json licence Apache-2.0 and a LICENSE file (git run here)",
    47	                  head == PIN and not dirty and pkg.get("license") == "Apache-2.0" and "Apache License" in lic, f"head {head[:12]}; dirty files {len(dirty.splitlines())}; version {pkg.get('version')}; licence {pkg.get('license')}"))
    48	    rec = {k: ctx.text(f"{R}/{v}.txt") for k, v in NAMES.items()}
    49	    miss = [k for k, t in rec.items() if not t.strip()]
    50	    result = {k: (re.search(r"^RESULT \w: (.*)$", t, re.M) or [None, ""])[1] for k, t in rec.items()}
    51	    heads = [k for k, t in rec.items() if PIN not in t]
    52	    parts.append(("receipts a to g exist, each (f is a record, not a test) ends with a RESULT line and each names the pinned HEAD", not miss and all(v for k, v in result.items() if k != "f") and not heads, f"missing {miss}; no RESULT {[k for k, v in result.items() if not v and k != "f"]}; no pin {heads}"))
    53	    sha = {NAMES[k]: ctx.sha(f"{R}/{NAMES[k]}.txt") for k in NAMES if k not in miss}
    54	    parts.append(("every receipt file hashes (SHA-256 recorded as an input of this check)", len(sha) == 7 and all(sha.values()), f"{len(sha)} hashed"))
    55	    # (a)
    56	    a = rec["a"]
    57	    ms = re.search(r"fired (\d+) ms after", a)
    58	    parts.append(("receipt a: the routine ran with triggerSource schedule, manual false, status completed, error null, within 5 s of its schedule",
    59	                  bool(re.search(r'"triggerSource": "schedule"', a)) and '"manual": false' in a and '"status": "completed"' in a and '"error": null' in a and bool(ms) and int(ms.group(1)) < 5000
    60	                  and result["a"].startswith("PASS"), f"{ms.group(0) if ms else 'no timing'}; {result['a'][:60]}"))
    61	    # audit log recomputed
    62	    audit = lines_of(STATE / "claude-audit.jsonl")
    63	    starts = [r for r in audit if r.get("event") == "start" or "child_pid" in r and "billing_vars_in_child_env" in r]
    64	    env_rows = [r for r in audit if "billing_vars_in_child_env" in r]
    65	    bill = [r for r in env_rows if r.get("billing_vars_in_child_env") or r.get("billing_vars_in_parent_env")]
    66	    parts.append(("the pilot's own child audit log (read here) lists at least 20 child starts and not one has a billing variable name in the child or parent environment", len(env_rows) >= 20 and not bill, f"{len(env_rows)} child starts; with a billing variable {len(bill)}"))
    67	    # (c) sink
    68	    sink = lines_of(STATE / "sink.jsonl")
    69	    live = [r for r in sink if r.get("delivered") is not False or not str((r.get("args") or {}).get("to", "")).endswith(".invalid")]
    70	    parts.append(("the inert sink (read here) holds only rows that were not delivered and whose recipient ends in .invalid; each row is a send an Allow card approved", bool(sink) and not live and len(sink) <= 5, f"{len(sink)} rows; live or real-address rows {len(live)}"))
    71	    c = rec["c"]
    72	    parts.append(("receipt c: 0 sink rows while a card was open and after Deny, exactly 1 after Allow with the approved payload, and the over-limit sends were refused by the sink",
    73	                  "new inert sink rows while the card is open: 0" in c and "new inert sink rows after Deny: 0" in c and "new inert sink rows after Allow: 1" in c and "allowed row equals the approved payload exactly: True" in c
    74	                  and "refused: [True, True]" in c and result["c"].startswith("PASS"), result["c"][:80]))
    75	    # (e) cap
    76	    capped = [r for r in audit if r.get("event") == "end" and r.get("cap_fired") is True and isinstance(r.get("tokens"), int) and r["tokens"] > r["cap"]]
    77	    parts.append(("the audit log (read here) holds at least two runs the token cap stopped (cap_fired true, tokens above the cap, child ended by signal), and receipt e says PASS", len(capped) >= 2 and result["e"].startswith("PASS") and all(r.get("child_exit") not in (0, None) for r in capped),
    78	                  f"{len(capped)} capped runs; caps {[r.get('cap') for r in capped][:3]}"))
    79	    # (d) honest failure, recomputed
    80	    d = rec["d"]
    81	    try:
    82	        resolved = {r[4][0] for r in socket.getaddrinfo("api.anthropic.com", 443, proto=socket.IPPROTO_TCP)}
    83	    except OSError:
    84	        resolved = set()
    85	    conn_ips = set(re.findall(r"->(\d+\.\d+\.\d+\.\d+):443", d))
    86	    hit = sorted(conn_ips & resolved)
    87	    d_failed = "traffic FAIL" in result["d"]
    88	    parts.append(("receipt d: the env half passes (53 children, none with a billing variable) and the traffic half fails; a connection address in the receipt resolves to api.anthropic.com here, so the failure is real",
    89	                  "children started: 53; any with a billing variable: 0" in d and d_failed and bool(hit), f"env pass; traffic fail recorded {d_failed}; receipt addresses that resolve to api.anthropic.com now: {hit}"))
    90	    gtxt = rec["g"]
    91	    closed_for = re.findall(r"receipt (\w): FAIL", gtxt)
    92	    failed = [k for k, v in result.items() if k != "g" and re.search(r"\bFAIL\b", v)]
    93	    parts.append(("receipt g names every failed receipt (d) and its reason, and says the pilot was stopped with the route and port removed", set(failed) == set(closed_for) and bool(failed) and result["g"].startswith("PASS") and "api.anthropic.com" in gtxt,
    94	                  f"failed receipts {failed}; named in g {closed_for}"))
    95	    # closed now: status, port, route
    96	    py = ctx.sh(["python3", str(ctx.path("02-stack/openmausbot/pilot.py")), "status"], timeout=30, cache=False)
    97	    ls = ctx.sh(["lsof", "-nP", "-iTCP:18899", "-sTCP:LISTEN"], timeout=30, cache=False)
    98	    ts = ctx.sh(["tailscale", "serve", "status"], timeout=30, cache=False)
    99	    parts.append(("the pilot is closed now (checked here): pilot.py status says not running (exit 1), nothing listens on 18899, and tailscale serve has no 18900 route",
   100	                  py.rc == 1 and "not running" in py.out and not ls.out.strip() and ":18900" not in ts.out, f"status rc {py.rc}; listener lines {len(ls.out.strip().splitlines())}; 18900 in serve {':18900' in ts.out}"))
   101	    # (b) honest partial
   102	    b = rec["b"]
   103	    parts.append(("receipt b records what an agent can show (private tailnet route up, unpaired request 403, a paired-class device read the card) and says in words that delivery to the physical phone is pending a person",
   104	                  "tailscale serve" in b and "Funnel for the pilot port: no" in b and "http 403" in b and "pending_person" in b and "Allow" in b and result["b"].startswith("PARTIAL"), result["b"][:90]))
   105	    # settings
   106	    team = ctx.text("02-stack/openmausbot/team.yaml")
   107	    bots = re.findall(r"^  - name: (.+)$", team.split("bots:")[-1], re.M)
   108	    approvals = re.findall(r"^    approval: (\w+)$", team, re.M)
   109	    comp = re.findall(r"^    computer: (\w+)$", team, re.M)
   110	    cfg = {}
   111	    try:
   112	        cfg = json.loads((STATE / "data" / "config.json").read_text())
   113	    except (OSError, ValueError):
   114	        pass
   115	    inst = cfg.get("instances", {})
   116	    on = sorted(k for k, v in inst.items() if v.get("enabled"))
   117	    pysrc = ctx.text("02-stack/openmausbot/pilot.py")
   118	    serve = re.search(r'\["node", "--experimental-strip-types", "server/openmausbot.ts", "serve"(.*?)\]', pysrc, re.S)
   119	    serve_args = serve.group(1) if serve else ""
   120	    parts.append(("settings read here: two bots, both approval ask, computer off; only the claude engine enabled in the pilot's data config; the serve command has no tunnel, relay, cloud or composio flag",
   121	                  len(bots) == 2 and approvals == ["ask", "ask"] and comp == ["off", "off"] and on == ["claude"] and not re.search(r"tunnel|relay|cloud|boat|composio", serve_args, re.I) and "--no-pair" in serve_args,
   122	                  f"bots {bots}; approval {approvals}; engines on {on}; serve args {serve_args[:90].strip()}"))
   123	    # nothing depends on the pilot
   124	    g = ctx.sh(["grep", "-rIli", "openmausbot", "bin", "03-pipelines", "04-agents", "05-brand", "06-templates", "02-stack/launchd"], timeout=60, cwd=ctx.root, cache=False)
   125	    users = [p for p in g.out.splitlines() if "/verify/" not in p and "__pycache__" not in p]
   126	    parts.append(("nothing in the engine (bin, pipelines, agents, brand, templates, launchd) mentions the pilot except the verifier", not users, f"files naming it: {users[:3]}"))
   127	    # auto-update recorded
   128	    f = rec["f"]
   129	    parts.append(("receipt f records the pin, the licence, and in words whether auto-update can run (it cannot: a source install has no self-updater, the desktop app is never installed)",
   130	                  PIN in f and "Apache-2.0" in f and "auto-update is not running, and cannot start" in f and "OMB_UPDATE_CHANNEL=stable" in f and not (STATE / "data" / "engines").exists(), "engines dir absent" if not (STATE / "data" / "engines").exists() else "engines dir exists"))
   131	    t = ctx.sh(["uv", "run", "--no-project", "--python", "3.12", "python", "-m", "unittest", "discover", "-s", "02-stack/openmausbot/tests"], timeout=300, cwd=ctx.root, cache=False)
   132	    m = re.search(r"Ran (\d+) tests?", t.out)
   133	    parts.append(("the pilot's own unit tests run here (no network, no model): at least 50 pass", t.ok and bool(m) and int(m.group(1)) >= 50, f"ran {m.group(1) if m else 0}; exit {t.rc}"))
   134	    return ctx.all_of(parts)

exec
/bin/zsh -lc "rg -n -A 16 -B 6 '\\bJ1\\b|\\bK1\\b' 01-plan/RUBRIC.md && nl -ba 03-pipelines/verify/checklib.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
116-| I4 | 2 | GPT-6.2 Astra reads the evidence files (not the scorecard) and scores this rubric. Its total is within 2 points of the code score. Every difference is explained. No criterion Astra marks failed is marked passed by code. | `A/astra-scorecard.md`, `A/checks/I4.json` | ASTRA |
117-
118-## J. Operations (2)
119-
120-| ID | Pts | Observable check | Proof artefact | Judge |
121-|---|---|---|---|---|
122:| J1 | 2 | Nine launchd plists `com.zs.zab.engine.*` exist in `02-stack/launchd/`, pass `plutil -lint`, and are installed and loaded (`launchctl print` shows each). Each job is idempotent, persists its slot date and last-success watermark, and catches up once after a sleep. A failed job posts one line to `#agent-alerts` with a log path (receipt). Dry-run of the Monday job writes `runs` rows. A quiet scan makes no model call. | `A/checks/J1.json`, `02-stack/launchd/` | CMD |
123-
124-## K. OpenMausBot sandbox pilot (2)
125-
126-| ID | Pts | Observable check | Proof artefact | Judge |
127-|---|---|---|---|---|
128:| K1 | 2 | The pilot runs from `/Users/zero-suminc./projects/tools/third-party/OpenMausBot` (Apache-2.0; pinned HEAD recorded) with: Ask approval, "Ask every time" for sends, analytics off, no Composio, tunnel, relay or Cloud, engines `claude` and `codex` only, no `ANTHROPIC_API_KEY` in the child environment, token caps, and an inert send target. Five receipts with command output: (a) a scheduled routine fires; (b) an approval card reaches a phone over a private route; (c) a send is refused without a card; (d) no `api.anthropic.com` traffic and no billing key; (e) a token cap stops a runaway test. Whether auto-update can be turned off is recorded. If a check fails the pilot closes and the failure is named; that outcome with an honest receipt still passes K1 only if the failure is real and recorded, never hidden. Nothing in the engine depends on the pilot. | `A/openmausbot/receipts/`, `A/checks/K1.json` | CMD plus ASTRA |
129-
130----
131-
132-## Point table
133-
134-| Section | Points | Rows |
135-|---|---|---|
136-| A Foundation and data | 10 | A1 2, A2 3, A3 3, A4 2 |
137-| B Gates and approvals | 14 | B1 3, B2 4, B3 3, B4 2, B5 2 |
138-| C Intel, plan, script, calendar | 12 | C1 3, C2 4, C3 2, C4 3 |
139-| D Founder video | 24 | D1 2, D2 3, D3 4, D4 3, D5 2, D6 4, D7 3, D8 3 |
140-| E Product film | 8 | E1 3, E2 3, E3 1, E4 1 |
141-| F Stills | 5 | F1 3, F2 2 |
142-| G AEO and email | 8 | G1 4, G2 4 |
143-| H Measure and learn | 6 | H1 3, H2 3 |
144-| I Judging and audit | 9 | I1 3, I2 3, I3 1, I4 2 |
145:| J Operations | 2 | J1 2 |
146:| K OpenMausBot pilot | 2 | K1 2 |
147-| **Total** | **100** | **Pass 98** |
148-
149-## Where a human is the only way to score
150-
151-Rows that need a person's signed record: B3 (one genuine approval), D6 (privacy tick), D8 (timed reviewer test), E2 (claims tick), G1 (claims tick), H2 (Monday read-through), I3 (would-post scores). These are listed in SPEC 6.4. The gate tests prove a model cannot write them. If a person has not answered by Gate A, the row stays at 0 and the run is reported as "waiting on a person", not failed by the machine. The 98 mark cannot be reached without those records; that is intended.
152-
153-## Mapping to the source specs
154-
155-| Merged row | Fable | Astra |
156-|---|---|---|
157-| A1-A4 | foundation criteria in A | R01 |
158-| B1-B5, HG1-HG2 | HG1, HG2, gate criteria | R02-R04 |
159-| C1-C4 | intel, plan, script criteria | R05, R06 |
160-| D1-D8 | founder video criteria | R07-R09 |
161-| E1-E4 | product film criteria | R10 |
162-| F1-F2 | stills criteria | R10 |
163-| G1-G2 | AEO and email criteria | R11, R12 |
164-| H1-H2 | measure and learn criteria | R13 |
165-| I1-I4 | judge and audit criteria | R14, R15 |
166:| J1, K1 | ops criteria | optional experiment |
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
/bin/zsh -lc "nl -ba 03-pipelines/verify/ctx.py | sed -n '1,310p'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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
/bin/zsh -lc "nl -ba 03-pipelines/verify/codegate.py | sed -n '1,220p' && nl -ba 03-pipelines/verify/runner.py | sed -n '1,190p'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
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

exec
/bin/zsh -lc "rg --files 03-pipelines/ops 02-stack/openmausbot 02-stack/launchd 08-audit/acceptance-01/openmausbot/receipts && rg -n 'state_dir|def status|def jobs|--only|def test' 03-pipelines/ops bin/engine 03-pipelines/engine.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 2 in 0ms:
02-stack/launchd/com.zs.zab.engine.measure.plist
02-stack/launchd/com.zs.zab.engine.verify.plist
02-stack/launchd/com.zs.zab.engine.digest.plist
02-stack/launchd/com.zs.zab.engine.intel.plist
02-stack/launchd/com.zs.zab.engine.week.plist
02-stack/launchd/com.zs.zab.engine.brief.plist
02-stack/launchd/com.zs.zab.engine.inbox.plist
02-stack/launchd/com.zs.zab.engine.aeo.plist
02-stack/launchd/com.zs.zab.engine.cut.plist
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
08-audit/acceptance-01/openmausbot/receipts/c-send-refused-without-card.txt
08-audit/acceptance-01/openmausbot/receipts/d-no-billing-key-no-api-traffic.txt
08-audit/acceptance-01/openmausbot/receipts/f-pinned-head-licence-update.txt
08-audit/acceptance-01/openmausbot/receipts/b-card-private-route.txt
08-audit/acceptance-01/openmausbot/receipts/e-token-cap-stops-runaway.txt
08-audit/acceptance-01/openmausbot/receipts/g-pilot-closed.txt
08-audit/acceptance-01/openmausbot/receipts/a-routine-fires.txt
02-stack/openmausbot/team.yaml
02-stack/openmausbot/inert_sink_mcp.py
02-stack/openmausbot/PILOT.md
02-stack/openmausbot/pilot.py
02-stack/openmausbot/claude_capped.py
02-stack/openmausbot/tests/test_pilot.py
02-stack/openmausbot/tests/__init__.py
02-stack/openmausbot/tests/test_pilot_fixes.py
rg: 03-pipelines/engine.py: No such file or directory (os error 2)
03-pipelines/ops/state.py:27:def state_dir(root: Path) -> Path:
03-pipelines/ops/state.py:43:    return state_dir(root) / f"{job}.json"
03-pipelines/ops/state.py:70:    fd = os.open(state_dir(root) / f"{job}.lock", os.O_RDWR | os.O_CREAT, 0o644)
03-pipelines/ops/cli.py:153:    def jobs_arg(p):
03-pipelines/ops/tests/test_ops.py:74:    def test_keys_and_parse(self):
03-pipelines/ops/tests/test_ops.py:81:    def test_weekly_slot_is_only_its_weekday(self):
03-pipelines/ops/tests/test_ops.py:86:    def test_interval_slots_stay_in_the_window(self):
03-pipelines/ops/tests/test_ops.py:93:    def test_next_slot(self):
03-pipelines/ops/tests/test_ops.py:97:    def test_catch_up_plan(self):
03-pipelines/ops/tests/test_ops.py:110:    def test_run_once_then_rerun_is_a_no_op(self):
03-pipelines/ops/tests/test_ops.py:123:    def test_catch_up_after_sleep_runs_once_and_closes_the_rest(self):
03-pipelines/ops/tests/test_ops.py:133:    def test_expired_slot_is_closed_without_a_run(self):
03-pipelines/ops/tests/test_ops.py:141:    def test_failure_posts_one_alert_line_with_the_log_path_and_keeps_the_slot_open(self):
03-pipelines/ops/tests/test_ops.py:162:    def test_child_gets_no_billing_key(self):
03-pipelines/ops/tests/test_ops.py:166:    def test_drill_alerts_tagged_and_never_moves_the_watermark(self):
03-pipelines/ops/tests/test_ops.py:174:    def test_dry_run_writes_rows_leaves_state_alone_and_repeats_as_a_no_op(self):
03-pipelines/ops/tests/test_ops.py:188:    def test_pipeline_not_built_is_skipped_quietly_and_retried_later(self):
03-pipelines/ops/tests/test_ops.py:198:    def test_lost_state_file_is_rebuilt_from_the_runs_table(self):
03-pipelines/ops/tests/test_ops.py:205:    def test_a_second_process_on_the_same_job_backs_off(self):
03-pipelines/ops/tests/test_ops.py:212:    def test_weekly_job_runs_its_steps_in_order(self):
03-pipelines/ops/tests/test_ops.py:216:    def test_a_failing_step_stops_the_steps_after_it(self):
03-pipelines/ops/tests/test_ops.py:228:    def test_quiet_inbox_runs_no_model_step(self):
03-pipelines/ops/tests/test_ops.py:237:    def test_new_inbox_text_runs_the_model_step_once(self):
03-pipelines/ops/tests/test_ops.py:247:    def test_cut_ignores_an_empty_folder_and_a_file_still_being_written(self):
03-pipelines/ops/tests/test_ops.py:256:    def test_cut_runs_once_per_drop(self):
03-pipelines/ops/tests/test_ops.py:277:    def test_install_baseline_prevents_a_surprise_backfill(self):
03-pipelines/ops/tests/test_ops.py:285:    def test_line_is_one_line_redacted_and_bounded(self):
03-pipelines/ops/tests/test_ops.py:293:    def test_send_uses_zs_slack_with_a_key_and_the_alerts_channel(self):
03-pipelines/ops/tests/test_ops.py:304:    def test_send_never_raises_when_the_tool_is_missing(self):
03-pipelines/ops/tests/test_ops.py:311:    def test_nine_jobs_render_and_lint(self):
03-pipelines/ops/tests/test_ops.py:327:    def test_calendar_shapes(self):
03-pipelines/ops/tests/test_ops.py:338:    def test_weekday_map(self):
03-pipelines/ops/tests/test_ops.py:345:    def test_a_slot_with_a_missing_step_stays_open_and_resumes_only_what_is_left(self):
03-pipelines/ops/tests/test_ops.py:362:    def test_a_failure_in_a_later_step_does_not_repeat_the_earlier_steps(self):
03-pipelines/ops/tests/test_ops.py:374:    def test_crash_after_the_end_row_but_before_the_state_save_repeats_nothing(self):
03-pipelines/ops/tests/test_ops.py:385:    def test_deleted_state_restores_watched_file_keys_and_the_inbox_hash(self):
03-pipelines/ops/tests/test_ops.py:404:    def test_install_baseline_survives_a_lost_state_file(self):
03-pipelines/ops/tests/test_ops.py:412:    def test_timeout_ends_the_children_of_the_step_before_it_returns(self):
03-pipelines/ops/tests/test_ops.py:426:    def test_a_child_left_behind_after_a_normal_exit_is_ended_too(self):
03-pipelines/ops/tests/test_ops.py:451:    def test_every_step_with_a_built_pipeline_parses_with_the_real_parser(self):
03-pipelines/ops/tests/test_ops.py:469:    def test_aeo_and_digest_schedules_name_the_implemented_commands(self):
03-pipelines/ops/tests/test_ops.py:473:    def test_plist_triggers_equal_logical_slots(self):
03-pipelines/ops/tests/test_ops.py:484:    def test_the_alert_child_gets_no_billing_key(self):
03-pipelines/ops/PIPELINE.md:68:`bin/engine test --only ops` passes; `plutil -lint 02-stack/launchd/*.plist` passes;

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
/bin/zsh -lc 'cat 08-audit/acceptance-01/openmausbot/receipts/a-routine-fires.txt && cat 08-audit/acceptance-01/openmausbot/receipts/b-card-private-route.txt && cat 08-audit/acceptance-01/openmausbot/receipts/d-no-billing-key-no-api-traffic.txt && cat 08-audit/acceptance-01/openmausbot/receipts/g-pilot-closed.txt' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
# Receipt (a): a scheduled routine fires
# captured 2026-11-19 04:38:50 PST on Devins-MacBook-Pro.local; OpenMausBot 0.1.161 head 64b245bd83fa27c051e01447589388746ef86020

$ POST /api/routines  (Content Chief, one-shot schedule 6 s ahead, prompt: reply PILOT-ROUTINE-OK)
http 201 routine 350ca971-0946-4cb1-baa8-61bb83c33d88 schedule {"type": "once", "at": 1795091936715}

$ GET /api/routines  (the run row)
{
  "routineName": "Pilot heartbeat (receipt a)",
  "status": "completed",
  "triggerSource": "schedule",
  "manual": false,
  "scheduledFor": 1795091936715,
  "startedAt": 1795091936733,
  "finishedAt": 1795091939662,
  "error": null,
  "cost": 0.0981682
}
fired 18 ms after its scheduled time

$ tail claude-audit.jsonl  (the capped wrapper that ran the turn)
{"event": "end", "at": "2026-11-19T04:23:46-0800", "child_pid": 91132, "tokens": 0, "cap": 60000, "cap_fired": false, "child_exit": 0}
{"event": "refused", "at": "2026-11-19T04:38:47-0800", "wrapper_pid": 18781, "reasons": ["unsupported output format: xml"], "wrapper": "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/02-stack/openmausbot/claude_capped.py", "settings_auth_names": [], "output_format": "xml", "billing_vars_in_parent_env": []}
{"event": "start", "at": "2026-11-19T04:38:56-0800", "wrapper": "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/02-stack/openmausbot/claude_capped.py", "wrapper_pid": 19176, "cap": 60000, "reply_cap": "4000", "mode": "stream", "claude_config_dir": null, "home": "/Users/zero-suminc.", "claude_var_names": ["CLAUDE_CODE_DISABLE_BACKGROUND_TASKS", "CLAUDE_CODE_DISABLE_CRON", "CLAUDE_CODE_MAX_OUTPUT_TOKENS"], "billing_vars_in_parent_env": [], "billing_vars_in_child_env": [], "settings_auth_names": [], "output_format": "stream-json", "child_pid": 19177}

RESULT a: PASS  routine fired on schedule (triggerSource=schedule) and completed
# Receipt (b): an approval card reaches a phone over a private route
# captured 2026-11-19 04:38:59 PST on Devins-MacBook-Pro.local; OpenMausBot 0.1.161 head 64b245bd83fa27c051e01447589388746ef86020

Route: tailscale serve (tailnet only, not Funnel) on its own port, in front of the loopback server.
$ tailscale serve status  (the pilot's entry)
https://devins-macbook-pro.tail908c18.ts.net:18900 (tailnet only)
|-- / proxy http://127.0.0.1:18899
Funnel for the pilot port: no

$ curl https://devins-macbook-pro.tail908c18.ts.net:18900/api/health -> http 200  (route is up)
$ curl https://devins-macbook-pro.tail908c18.ts.net:18900/api/bots (no pairing) -> http 403 {"error":"forbidden: this request came through a proxy (pair this device to use the server remotely)"}

A phone-class device: pair it with a one-time code (the real flow), redeem the code over the tailnet URL, use its token.
$ openmausbot pair --phone ios --ttl 10m --public-url https://devins-macbook-pro.tail908c18.ts.net:18900  exit=0; one-time code issued (not printed)
$ POST https://devins-macbook-pro.tail908c18.ts.net:18900/api/pair -> http 200 device 99a0f91d-755a-44df-861b-041ebd9ed72c name 'pilot receipt-b device' (token not printed)
$ curl https://devins-macbook-pro.tail908c18.ts.net:18900/api/bots with the device token -> http 200
a send was attempted; run exit code 3 (3 = card waiting)
card as read by the paired device over the tailnet URL:
{
  "title": "Approval needed",
  "subtitle": "{\"to\":\"pilot-test@example.invalid\",\"text\":\"phone-card-test\"}",
  "options": [
    "Allow",
    "Deny"
  ],
  "tool": "mcp__inert-sink__send_message",
  "held": "This sends something on your behalf, so it asks you first.",
  "heldCode": "approval.held.outbound",
  "requestType": "permission"
}
card answered Deny (cleanup) http 200; sink rows 1 -> 1 (unchanged: Deny sent nothing)

$ openmausbot devices revoke 99a0f91d-755a-44df-861b-041ebd9ed72c -> exit 0 (test device removed)

Phone pairing (HUMAN step): the person's phone is a tailnet device (iOS peer last seen 2026-11-19T09:20Z, offline now).
$ openmausbot pair --phone ios --ttl 24h --public-url https://devins-macbook-pro.tail908c18.ts.net:18900  exit=0
one-time code and QR written to /Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/phone-pairing.txt (mode 600, single use, 24h, not printed here)

pending_person: (1) join the phone to the tailnet tail908c18.ts.net; (2) open the file above and scan its QR with the
MausBot phone app, or open the Link line in the phone browser; (3) then run a send test: the card appears on the phone.
Not provable by an agent: delivery to the physical phone (it is offline, and pairing needs the person).

RESULT b: PARTIAL  private route up and authenticated (unpaired -> 403), card readable by a paired-class client over the tailnet (yes); physical phone delivery = pending_person
# Receipt (d): no api.anthropic.com traffic and no billing key in the child env
# captured 2026-11-19 04:39:34 PST on Devins-MacBook-Pro.local; OpenMausBot 0.1.161 head 64b245bd83fa27c051e01447589388746ef86020

Child env: the wrapper records variable NAMES (never values) on every child start.
{"at": "2026-11-19T04:23:38-0800", "child_pid": 91029, "billing_vars_in_parent_env": [], "billing_vars_in_child_env": [], "claude_var_names": ["CLAUDE_CODE_MAX_OUTPUT_TOKENS"], "claude_config_dir": null}
{"at": "2026-11-19T04:23:43-0800", "child_pid": 91132, "billing_vars_in_parent_env": [], "billing_vars_in_child_env": [], "claude_var_names": ["CLAUDE_CODE_MAX_OUTPUT_TOKENS"], "claude_config_dir": null}
{"at": "2026-11-19T04:38:56-0800", "child_pid": 19177, "billing_vars_in_parent_env": [], "billing_vars_in_child_env": [], "claude_var_names": ["CLAUDE_CODE_DISABLE_BACKGROUND_TASKS", "CLAUDE_CODE_DISABLE_CRON", "CLAUDE_CODE_MAX_OUTPUT_TOKENS"], "claude_config_dir": null}
{"at": "2026-11-19T04:39:00-0800", "child_pid": 19316, "billing_vars_in_parent_env": [], "billing_vars_in_child_env": [], "claude_var_names": ["CLAUDE_CODE_DISABLE_BACKGROUND_TASKS", "CLAUDE_CODE_DISABLE_CRON", "CLAUDE_CODE_MAX_OUTPUT_TOKENS"], "claude_config_dir": null}
{"at": "2026-11-19T04:39:15-0800", "child_pid": 19620, "billing_vars_in_parent_env": [], "billing_vars_in_child_env": [], "claude_var_names": ["CLAUDE_CODE_DISABLE_BACKGROUND_TASKS", "CLAUDE_CODE_DISABLE_CRON", "CLAUDE_CODE_MAX_OUTPUT_TOKENS"], "claude_config_dir": null}
{"at": "2026-11-19T04:39:27-0800", "child_pid": 19834, "billing_vars_in_parent_env": [], "billing_vars_in_child_env": [], "claude_var_names": ["CLAUDE_CODE_DISABLE_BACKGROUND_TASKS", "CLAUDE_CODE_DISABLE_CRON", "CLAUDE_CODE_MAX_OUTPUT_TOKENS"], "claude_config_dir": null}
children started: 53; any with a billing variable: 0

Server process environment, names only (allowlist, no keys):
server command: al-strip-types server/openmausbot.ts serve --port 18899 --data-dir /Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data --no-pair
allowlist: HOME,LANG,LOGNAME,OMB_UPDATE_CHANNEL,PATH,SHELL,TMPDIR,USER

Network: connections of the server and of a live claude child, sampled with lsof during a turn.
resolved: {"api.anthropic.com": ["160.79.104.10"], "api.openai.com": ["162.159.140.245", "172.66.0.243"]}
  2.1.328[19177] 192.168.50.4:52579->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[19177] 192.168.50.4:52581->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[19177] 192.168.50.4:52583->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[19177] 192.168.50.4:52585->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[19177] 192.168.50.4:52674->34.149.66.165:443 34.149.66.165:443 (ESTABLISHED)
  2.1.328[19177] 192.168.50.4:52725->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[19316] 192.168.50.4:52623->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[19316] 192.168.50.4:52625->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[19316] 192.168.50.4:52627->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[19316] 192.168.50.4:52629->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[19316] 192.168.50.4:52633->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[19316] 192.168.50.4:52689->34.149.66.165:443 34.149.66.165:443 (ESTABLISHED)
  2.1.328[19316] 192.168.50.4:52752->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[19620] 192.168.50.4:52691->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[19620] 192.168.50.4:52693->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[19620] 192.168.50.4:52695->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[19620] 192.168.50.4:52697->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[19620] 192.168.50.4:52701->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[19620] 192.168.50.4:52755->34.149.66.165:443 34.149.66.165:443 (ESTABLISHED)
  2.1.328[19620] 192.168.50.4:52914->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[19834] 192.168.50.4:52729->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[19834] 192.168.50.4:52731->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[19834] 192.168.50.4:52733->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[19834] 192.168.50.4:52735->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[19834] 192.168.50.4:52739->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[19834] 192.168.50.4:52858->34.149.66.165:443 34.149.66.165:443 (ESTABLISHED)
  2.1.328[19834] 192.168.50.4:52971->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[20071]  160.79.104.10:443 (SYN_SENT)
  2.1.328[20071] 192.168.50.4:52814->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[20071] 192.168.50.4:52818->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[20071] 192.168.50.4:52820->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[20071] 192.168.50.4:52822->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[20071] 192.168.50.4:52943->34.149.66.165:443 34.149.66.165:443 (ESTABLISHED)
  2.1.328[20071] 192.168.50.4:53055->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
connections to resolved api.anthropic.com addresses: ["160.79.104.10"]
connections to resolved api.openai.com addresses: []
loopback proxy :11455 / :11456 in use: False

Reading: the claude CLI talks to api.anthropic.com directly, signed in with the Max subscription (OAuth). That is subscription
traffic, not billed API traffic: no API key exists in any child (above). The literal wording 'no api.anthropic.com traffic' is
therefore NOT met. A second address (34.149.66.165, Google Cloud) is not an Anthropic or OpenAI API host; its purpose is not identified.
Only way to meet the literal wording: route the child through the loopback proxy :11455 (ANTHROPIC_BASE_URL). That is a
different billing path than the pilot is allowed to test, so it is not done. Under K1 a real failed check closes the pilot.
RESULT d: env PASS (no billing variable in any child env); traffic FAIL: the claude CLI reached api.anthropic.com with its subscription (OAuth) login, no API key
# Receipt (g): the pilot is closed after a failed check
# captured 2026-11-19 04:40:45 PST on Devins-MacBook-Pro.local; OpenMausBot 0.1.161 head 64b245bd83fa27c051e01447589388746ef86020

Closing reason (named, not hidden):
  - receipt d: FAIL
  - receipt d: literal 'no api.anthropic.com traffic' is not met (claude CLI uses its subscription login directly)

$ pilot.py stop
stopped pid=25506
$ pilot.py status
not running   (exit 1; 1 = not running)
$ tailscale serve status  (the pilot port must be absent)
route port 18900 listed: False
$ lsof -nP -iTCP:18899 -sTCP:LISTEN
listener on 18899: False

RESULT g: PASS  server stopped, tailnet route removed, port 18899 free

exec
/bin/zsh -lc "nl -ba 03-pipelines/ops/state.py | sed -n '1,145p' && nl -ba 03-pipelines/ops/cli.py | sed -n '1,200p' && cat bin/engine && rg -n -A 40 'def cmd_test|def .*test|unittest' 03-pipelines/_lib/cli.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 2 in 0ms:
     1	"""Per-job state: the slot watermark that makes a job idempotent and lets it catch up once.
     2	
     3	The state lives outside the repo (the git tree must stay clean), in
     4	`~/.local/state/zs-agent-business/ops/<root id>/<job>.json`. `ZS_OPS_STATE_DIR` overrides it (tests do).
     5	The runs table is the durable record; the state file is the fast path, and `rebuild_from_runs` restores
     6	a lost state file from `ok` end rows, so deleting the file loses nothing.
     7	"""
     8	from __future__ import annotations
     9	
    10	import fcntl
    11	import hashlib
    12	import json
    13	import os
    14	import tempfile
    15	from contextlib import contextmanager
    16	from datetime import datetime, timezone
    17	from pathlib import Path
    18	from typing import Iterator
    19	
    20	from _lib.atomic import atomic_write_bytes
    21	
    22	
    23	def root_id(root: Path) -> str:
    24	    return hashlib.sha256(str(Path(root).resolve()).encode()).hexdigest()[:10]
    25	
    26	
    27	def state_dir(root: Path) -> Path:
    28	    override = os.environ.get("ZS_OPS_STATE_DIR")
    29	    base = Path(override) if override else Path.home() / ".local" / "state" / "zs-agent-business" / "ops"
    30	    d = base if override else base / root_id(root)
    31	    d.mkdir(parents=True, exist_ok=True)
    32	    return d
    33	
    34	
    35	def log_dir(root: Path) -> Path:
    36	    override = os.environ.get("ZS_OPS_LOG_DIR")
    37	    d = Path(override) if override else Path.home() / "Library" / "Logs" / "zs-agent-business" / "ops" / root_id(root)
    38	    d.mkdir(parents=True, exist_ok=True)
    39	    return d
    40	
    41	
    42	def _path(root: Path, job: str) -> Path:
    43	    return state_dir(root) / f"{job}.json"
    44	
    45	
    46	def blank(job: str) -> dict:
    47	    return {"job": job, "watermark": None, "watermark_at": None, "last_success_at": None, "last_status": None,
    48	            "last_attempt_slot": None, "last_attempt_at": None, "missed": [], "seen": {}, "inbox_hash": None,
    49	            "installed_at": None}
    50	
    51	
    52	def load(root: Path, job: str) -> dict:
    53	    p = _path(root, job)
    54	    try:
    55	        data = json.loads(p.read_text(encoding="utf-8"))
    56	        if isinstance(data, dict):
    57	            return {**blank(job), **data}
    58	    except (OSError, json.JSONDecodeError):
    59	        pass
    60	    return blank(job)
    61	
    62	
    63	def save(root: Path, job: str, state: dict) -> None:
    64	    atomic_write_bytes(_path(root, job), (json.dumps(state, indent=2, sort_keys=True) + "\n").encode("utf-8"))
    65	
    66	
    67	@contextmanager
    68	def job_lock(root: Path, job: str) -> Iterator[bool]:
    69	    """Yield True when this process holds the job's lock, False when another run holds it."""
    70	    fd = os.open(state_dir(root) / f"{job}.lock", os.O_RDWR | os.O_CREAT, 0o644)
    71	    got = False
    72	    try:
    73	        try:
    74	            fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
    75	            got = True
    76	        except BlockingIOError:
    77	            got = False
    78	        yield got
    79	    finally:
    80	        if got:
    81	            fcntl.flock(fd, fcntl.LOCK_UN)
    82	        os.close(fd)
    83	
    84	
    85	def utc_iso() -> str:
    86	    return datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")
    87	
    88	
    89	def mark_success(root: Path, job: str, state: dict, slot: str, missed: list[str], **extra) -> dict:
    90	    state.update({"watermark": slot, "watermark_at": utc_iso(), "last_success_at": utc_iso(), "last_status": "ok",
    91	                  "last_attempt_slot": slot, "last_attempt_at": utc_iso(), "missed": missed[-50:]})
    92	    state.update(extra)
    93	    save(root, job, state)
    94	    return state
    95	
    96	
    97	def mark_attempt(root: Path, job: str, state: dict, slot: str, status: str) -> dict:
    98	    state.update({"last_attempt_slot": slot, "last_attempt_at": utc_iso(), "last_status": status})
    99	    save(root, job, state)
   100	    return state
   101	
   102	
   103	def completion_rows(job: str, store) -> list[dict]:
   104	    """The durable completion records of a job, oldest first: `end` rows that closed a slot (data.complete),
   105	    plus older rows from before the flag (status ok, not a dry run or drill). Step rows and partial runs
   106	    never count."""
   107	    out = []
   108	    for row in store.read("runs", rehearsal=None):
   109	        if row.get("pipeline") != "ops" or row.get("step") != job or row.get("event") != "end":
   110	            continue
   111	        data = row.get("data") or {}
   112	        if data.get("dry_run") or data.get("drill") or data.get("step_done"):
   113	            continue
   114	        if "complete" in data:
   115	            if not data["complete"]:
   116	                continue
   117	        elif row.get("status") != "ok":
   118	            continue
   119	        out.append(row)
   120	    return sorted(out, key=lambda r: (r.get("finished_at") or r.get("started_at") or ""))
   121	
   122	
   123	def rebuild_from_runs(root: Path, job: str, store) -> dict:
   124	    """Rebuild every dedup fact of a job from its completion rows: the watermark (newest slot key), the
   125	    watched-file `seen` keys (union of every `seen_add`) and the `inbox_hash` of the newest completion."""
   126	    st = blank(job)
   127	    rows = completion_rows(job, store)
   128	    seen: dict[str, bool] = {}
   129	    for r in rows:
   130	        data = r.get("data") or {}
   131	        slot = r.get("slot_date")
   132	        if slot and (st["watermark"] is None or slot > st["watermark"]):
   133	            st["watermark"] = slot
   134	        for k in data.get("seen_add") or ():
   135	            seen[k] = True
   136	        if data.get("inbox_hash"):
   137	            st["inbox_hash"] = data["inbox_hash"]
   138	    st["seen"] = seen
   139	    if st["watermark"] or seen:
   140	        st["last_status"] = "rebuilt"
   141	    return st
     1	"""engine ops: the nine scheduled jobs (launchd), their slot and watermark logic, and the failure alert."""
     2	from __future__ import annotations
     3	
     4	import json
     5	from datetime import datetime
     6	from pathlib import Path
     7	
     8	SUMMARY = "scheduled jobs: list, plan, run, render, install, status, and the failure-alert drill"
     9	
    10	
    11	def _root() -> Path:
    12	    from _lib import paths
    13	    return paths.engine_root()
    14	
    15	
    16	def _jobs(names):
    17	    from ops import jobs
    18	    if not names or names == ["all"]:
    19	        return list(jobs.JOBS)
    20	    return [jobs.get(n) for n in names]
    21	
    22	
    23	def _out(obj) -> None:
    24	    print(json.dumps(obj, indent=2, sort_keys=True, default=str))
    25	
    26	
    27	def _now(a) -> datetime:
    28	    return datetime.fromisoformat(a.now) if getattr(a, "now", None) else datetime.now()
    29	
    30	
    31	def _jobs_cmd(a) -> int:
    32	    from ops import jobs
    33	    rows = [{"job": j.name, "label": j.label, "schedule": j.schedule_text(), "catch_up_h": j.catch_up_h,
    34	             "quiet_check": j.quiet, "steps": [" ".join(["engine", *s.argv]) for s in j.steps], "summary": j.summary}
    35	            for j in jobs.JOBS]
    36	    if a.json:
    37	        _out(rows)
    38	    else:
    39	        for r in rows:
    40	            print(f"{r['job']:<8} {r['schedule']:<34} catch-up {r['catch_up_h']:>4}h  {r['summary']}")
    41	    return 0
    42	
    43	
    44	def _plan_cmd(a) -> int:
    45	    from ops import slots, state
    46	    root, now = _root(), _now(a)
    47	    rows = []
    48	    for j in _jobs(a.jobs):
    49	        s = state.load(root, j.name)
    50	        p = slots.plan_catch_up(j, now, s.get("watermark")) if j.kind != "watch" else {"action": "watch"}
    51	        nxt = slots.next_slot(j, now) if j.kind != "watch" else None
    52	        rows.append({"job": j.name, "watermark": s.get("watermark"), "plan": p, "next_slot": nxt.isoformat() if nxt else None})
    53	    _out(rows)
    54	    return 0
    55	
    56	
    57	def _run_cmd(a) -> int:
    58	    from ops import runner
    59	    root, now = _root(), _now(a)
    60	    code = 0
    61	    for j in _jobs(a.jobs):
    62	        if a.force_fail:
    63	            o = runner.run_job(j, root, now=now, drill=True, slot=a.slot)
    64	        else:
    65	            o = runner.run_job(j, root, now=now, dry_run=a.dry_run, slot=a.slot, force=a.force)
    66	        rec = {"job": o.job, "action": o.action, "status": o.status, "slot": o.slot, "exit_code": o.exit_code, "detail": o.detail}
    67	        if a.json:
    68	            _out(rec)
    69	        else:
    70	            print(json.dumps(rec, sort_keys=True, default=str))
    71	        # a drill exits 1 on purpose (it proves the failure path); a failed real run exits 1; everything else 0
    72	        code = max(code, o.exit_code)
    73	    return code
    74	
    75	
    76	def _render_cmd(a) -> int:
    77	    from ops import plist
    78	    root = _root()
    79	    paths = plist.write_templates(root, tuple(_jobs(a.jobs)))
    80	    res = []
    81	    for p in paths:
    82	        ok, msg = plist.lint(p)
    83	        res.append({"plist": str(p), "lint_ok": ok, "lint": msg})
    84	    _out(res)
    85	    return 0 if all(r["lint_ok"] for r in res) else 1
    86	
    87	
    88	def _install_cmd(a) -> int:
    89	    from ops import plist, runner, state
    90	    root, home = _root(), Path.home()
    91	    results = []
    92	    plist.write_templates(root)
    93	    for j in _jobs(a.jobs):
    94	        if not a.no_baseline and not state.load(root, j.name).get("installed_at"):
    95	            runner.baseline(j, root, _now(a))
    96	        results.append(plist.install(j, root, home, state.log_dir(root), load=not a.no_load))
    97	    _out(results)
    98	    bad = [r for r in results if not r.get("installed") or r.get("bootstrap", {}).get("returncode", 0) != 0]
    99	    return 1 if bad else 0
   100	
   101	
   102	def _uninstall_cmd(a) -> int:
   103	    from ops import plist
   104	    _out([plist.uninstall(j, Path.home()) for j in _jobs(a.jobs)])
   105	    return 0
   106	
   107	
   108	def _status_cmd(a) -> int:
   109	    from ops import plist, slots, state
   110	    root, now = _root(), _now(a)
   111	    rows = []
   112	    for j in _jobs(a.jobs):
   113	        s = state.load(root, j.name)
   114	        ok_loaded, text = plist.loaded(j)
   115	        inst = plist.installed_path(j)
   116	        lint_ok, lint_msg = plist.lint(inst) if inst.exists() else (False, "not installed")
   117	        nxt = slots.next_slot(j, now) if j.kind != "watch" else None
   118	        info = plist.print_summary(text) if ok_loaded else {}
   119	        points_here = False
   120	        if inst.exists():
   121	            try:
   122	                points_here = str(root) in inst.read_text(encoding="utf-8")
   123	            except OSError:
   124	                pass
   125	        rows.append({"job": j.name, "label": j.label, "loaded": ok_loaded, "plist_lint": lint_ok, "plist_lint_msg": lint_msg,
   126	                     "points_at_this_root": points_here, "launchd": info, "watermark": s.get("watermark"),
   127	                     "last_success_at": s.get("last_success_at"), "last_status": s.get("last_status"),
   128	                     "next_slot": nxt.isoformat() if nxt else None})
   129	    good = all(r["loaded"] and r["plist_lint"] for r in rows)
   130	    if a.json:
   131	        _out({"ok": good, "jobs": rows})
   132	    else:
   133	        for r in rows:
   134	            print(f"{r['label']:<28} loaded={str(r['loaded']):<5} lint={str(r['plist_lint']):<5} "
   135	                  f"watermark={r['watermark']} last_ok={r['last_success_at']} next={r['next_slot']}")
   136	    return 0 if good else 1
   137	
   138	
   139	def _alert_test(a) -> int:
   140	    from ops import alert, state
   141	    root = _root()
   142	    log = state.log_dir(root) / "alert-test.log"
   143	    log.write_text("alert test: no job ran\n", encoding="utf-8")
   144	    msg = alert.format_alert("alert-test", datetime.now().strftime("%Y-%m-%d"), "alert path test, no real failure", log, drill=True)
   145	    res = alert.send(msg, key=f"zab-engine:alert-test:{datetime.now():%Y%m%d%H%M%S}", every=1)
   146	    _out({"line": msg, **res})
   147	    return 0 if res.get("sent") else 1
   148	
   149	
   150	def register(parser) -> None:
   151	    sub = parser.add_subparsers(dest="ops_cmd", metavar="<ops command>")
   152	
   153	    def jobs_arg(p):
   154	        p.add_argument("jobs", nargs="*", help="job names (default: all nine)")
   155	        p.add_argument("--now", help="pretend it is this local time (ISO), for tests and drills")
   156	
   157	    p = sub.add_parser("jobs", help="list the nine jobs and their schedules")
   158	    p.add_argument("--json", action="store_true")
   159	    p.set_defaults(func=_jobs_cmd)
   160	
   161	    p = sub.add_parser("plan", help="show what each job would do now (read-only)")
   162	    jobs_arg(p)
   163	    p.set_defaults(func=_plan_cmd)
   164	
   165	    p = sub.add_parser("run", help="run one job for its due slot; a finished slot exits 0 without work")
   166	    jobs_arg(p)
   167	    p.add_argument("--dry-run", action="store_true", help="write runs rows, run no child, leave the watermark alone")
   168	    p.add_argument("--force-fail", action="store_true", help="drill: fail on purpose and post the alert line (tagged [drill])")
   169	    p.add_argument("--slot", help="run this slot key instead of the due one")
   170	    p.add_argument("--force", action="store_true", help="repeat a dry run for a slot that already has one")
   171	    p.add_argument("--json", action="store_true")
   172	    p.set_defaults(func=_run_cmd)
   173	
   174	    p = sub.add_parser("render", help="write the plist templates into 02-stack/launchd/ and lint them")
   175	    jobs_arg(p)
   176	    p.set_defaults(func=_render_cmd)
   177	
   178	    p = sub.add_parser("install", help="write the plists to ~/Library/LaunchAgents and load them")
   179	    jobs_arg(p)
   180	    p.add_argument("--no-load", action="store_true")
   181	    p.add_argument("--no-baseline", action="store_true", help="do not seed the watermark (a catch-up run may fire at once)")
   182	    p.set_defaults(func=_install_cmd)
   183	
   184	    p = sub.add_parser("uninstall", help="unload and delete the plists")
   185	    jobs_arg(p)
   186	    p.set_defaults(func=_uninstall_cmd)
   187	
   188	    p = sub.add_parser("status", help="loaded, lint, watermark and next slot per job; exit 1 if any is not loaded")
   189	    jobs_arg(p)
   190	    p.add_argument("--json", action="store_true")
   191	    p.set_defaults(func=_status_cmd)
   192	
   193	    p = sub.add_parser("alert-test", help="post one [drill] line to #agent-alerts")
   194	    p.set_defaults(func=_alert_test)
   195	
   196	    parser.set_defaults(func=lambda a: (parser.print_help(), 0)[1])
#!/bin/sh
# ZS marketing engine: the one CLI (SPEC 3.1). Python 3.12 through uv, standard library only.
# Pipelines add subcommands with 03-pipelines/<name>/cli.py; bin/engine.py discovers them.
set -eu
here=$(cd "$(dirname "$0")" && pwd -P)
exec uv run --no-project --python 3.12 --quiet python -X utf8 "$here/engine.py" "$@"
rg: 03-pipelines/_lib/cli.py: IO error for operation on 03-pipelines/_lib/cli.py: No such file or directory (os error 2)

exec
/bin/zsh -lc "nl -ba 02-stack/openmausbot/team.yaml && rg -n 'def |analytics|approval|auto|Popen|write|mkdir|status|serve|instances|tail' 02-stack/openmausbot/pilot.py 02-stack/openmausbot/tests/test_pilot.py 02-stack/openmausbot/tests/test_pilot_fixes.py && rg --files -g '*mise*' -g 'pyproject.toml' && command -v python3.12 && python3 --version" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	# OpenMausBot sandbox pilot: two bots only. Apply with `pilot.sh apply` (it refuses to run against a server
     2	# that is not the pilot's). Outbound policy (Sending on your behalf = Ask every time) is not a team-file
     3	# field; `pilot.sh apply` sets it with PATCH /api/bots/:id and then reads it back.
     4	version: 1
     5	teams:
     6	  - name: Pilot
     7	    brief: |
     8	      This is a sandbox pilot of the ZS Agent Business marketing engine. Nothing here may reach a real person.
     9	      The only send target is the inert sink: its tools record to a local file and deliver nothing. Ask a
    10	      person before every send. Never ask for, store or print credentials.
    11	bots:
    12	  - name: Content Chief
    13	    was: MausBot
    14	    team: Pilot
    15	    title: Drafts marketing copy; asks before every send
    16	    chief: true
    17	    model: claude/claude-sonnet-5
    18	    effort: medium
    19	    approval: ask
    20	    computer: off
    21	    browser: false
    22	    soul: |
    23	      You draft short marketing copy for the Pilot team. You never send anything on your own.
    24	      To send, call the inert-sink tools (send_message, send_email, post_update); every send waits for a
    25	      person's approval card. The sink delivers nothing. Do not ask for confirmation in text: when asked to
    26	      send, call the tool at once, because the approval card is the confirmation step. Never reply "I need your
    27	      go-ahead" in text: that is a failure. Keep replies under 120 words.
    28	      Keep every send short. The approval card shows a person only the first 200 characters of the call, so the
    29	      sink refuses any send whose arguments are over 180 characters of JSON. If it refuses, shorten the text and
    30	      call again; never split one message to get round the limit.
    31	  - name: QA
    32	    team: Pilot
    33	    title: Read-only checker of the Content Chief's drafts
    34	    model: claude/claude-sonnet-5
    35	    effort: low
    36	    approval: ask
    37	    computer: off
    38	    browser: false
    39	    tools:
    40	      deny: ["mcp:inert-sink:send_message", "mcp:inert-sink:send_email", "mcp:inert-sink:post_update"]
    41	    soul: |
    42	      You check drafts against the brief and report problems. You are read-only: you never edit files,
    43	      never send, never post. Keep replies under 120 words.
02-stack/openmausbot/tests/test_pilot.py:23:def assistant(mid: str | None, text: str = "", out: int = 1, inp: int = 0, tool: dict | None = None) -> dict:
02-stack/openmausbot/tests/test_pilot.py:34:    def test_placeholder_usage_is_replaced_by_content_estimate(self) -> None:
02-stack/openmausbot/tests/test_pilot.py:40:    def test_real_usage_wins_when_it_is_larger(self) -> None:
02-stack/openmausbot/tests/test_pilot.py:45:    def test_one_message_counts_once_across_its_blocks(self) -> None:
02-stack/openmausbot/tests/test_pilot.py:53:    def test_tool_call_input_counts(self) -> None:
02-stack/openmausbot/tests/test_pilot.py:58:    def test_cached_input_is_not_counted(self) -> None:
02-stack/openmausbot/tests/test_pilot.py:66:    def test_non_assistant_events_and_missing_id(self) -> None:
02-stack/openmausbot/tests/test_pilot.py:75:    def test_cap_event_names_the_reason(self) -> None:
02-stack/openmausbot/tests/test_pilot.py:85:    def ev(self, **kw) -> dict:
02-stack/openmausbot/tests/test_pilot.py:88:    def test_text_deltas_can_trip_the_cap_mid_message(self) -> None:
02-stack/openmausbot/tests/test_pilot.py:96:    def test_message_delta_gives_the_real_count_and_assistant_event_adds_nothing(self) -> None:
02-stack/openmausbot/tests/test_pilot.py:104:    def test_tool_input_json_deltas_count(self) -> None:
02-stack/openmausbot/tests/test_pilot.py:112:    def test_billing_variables_are_removed_and_named(self) -> None:
02-stack/openmausbot/tests/test_pilot.py:119:    def test_print_turn_detection_and_int_env(self) -> None:
02-stack/openmausbot/tests/test_pilot.py:126:    def test_wrapper_runs_a_fake_claude_and_stops_it_at_the_cap(self) -> None:
02-stack/openmausbot/tests/test_pilot.py:129:            fake.write_text("#!/usr/bin/env python3\nimport json,sys,time\n"
02-stack/openmausbot/tests/test_pilot.py:152:    def setUp(self) -> None:
02-stack/openmausbot/tests/test_pilot.py:156:    def tearDown(self) -> None:
02-stack/openmausbot/tests/test_pilot.py:160:    def test_protocol_handshake_and_tool_names(self) -> None:
02-stack/openmausbot/tests/test_pilot.py:162:        self.assertEqual(r["result"]["serverInfo"]["name"], "inert-sink")
02-stack/openmausbot/tests/test_pilot.py:168:    def test_send_records_and_never_delivers(self) -> None:
02-stack/openmausbot/tests/test_pilot.py:176:    def test_missing_arguments_are_an_error_and_write_nothing(self) -> None:
02-stack/openmausbot/tests/test_pilot.py:182:    def test_read_sink_returns_the_tail(self) -> None:
02-stack/openmausbot/tests/test_pilot.py:188:    def test_no_network_imports(self) -> None:
02-stack/openmausbot/tests/test_pilot.py:195:    def cfg(self) -> dict:
02-stack/openmausbot/tests/test_pilot.py:198:    def test_only_claude_is_enabled_and_every_other_engine_is_listed_off(self) -> None:
02-stack/openmausbot/tests/test_pilot.py:199:        inst = self.cfg()["instances"]
02-stack/openmausbot/tests/test_pilot.py:205:    def test_claude_instance_uses_the_capped_wrapper_without_keys(self) -> None:
02-stack/openmausbot/tests/test_pilot.py:206:        c = self.cfg()["instances"]["claude"]
02-stack/openmausbot/tests/test_pilot.py:213:    def test_features_are_off(self) -> None:
02-stack/openmausbot/tests/test_pilot.py:219:    def test_server_env_is_an_allowlist_without_keys(self) -> None:
02-stack/openmausbot/tests/test_pilot.py:227:    def test_native_tools_are_read_only_so_no_shell_and_no_writes(self) -> None:
02-stack/openmausbot/tests/test_pilot.py:228:        tools = self.cfg()["instances"]["claude"]["config"]["tools"]
02-stack/openmausbot/tests/test_pilot.py:233:    def test_settings_auth_names_reports_names_only(self) -> None:
02-stack/openmausbot/tests/test_pilot.py:235:            (Path(d) / "settings.json").write_text(json.dumps({"apiKeyHelper": "echo k", "env": {"ANTHROPIC_API_KEY": "secret-value", "X": "1"}}))
02-stack/openmausbot/tests/test_pilot.py:241:    def test_only_the_sink_is_registered_as_mcp_and_it_is_local(self) -> None:
02-stack/openmausbot/tests/test_pilot.py:242:        servers = self.cfg()["mcpServers"]
02-stack/openmausbot/tests/test_pilot.py:243:        self.assertEqual(list(servers), ["inert-sink"])
02-stack/openmausbot/tests/test_pilot.py:244:        self.assertTrue(servers["inert-sink"]["args"][0].endswith("inert_sink_mcp.py"))
02-stack/openmausbot/tests/test_pilot.py:246:    def test_team_file_has_two_bots_ask_mode_computer_off(self) -> None:
02-stack/openmausbot/tests/test_pilot.py:248:        self.assertEqual(text.count("approval: ask"), 2)
02-stack/openmausbot/pilot.py:4:    pilot.py config   write the pilot's config.json (engines, features, inert send target)
02-stack/openmausbot/pilot.py:5:    pilot.py start    start the server on loopback with a clean environment
02-stack/openmausbot/pilot.py:8:    pilot.py check    read everything back from the running server and print PASS/FAIL/GAP per setting
02-stack/openmausbot/pilot.py:10:    pilot.py status   is the pilot running
02-stack/openmausbot/pilot.py:13:Everything the pilot owns lives under STATE (outside the repo). The server runs from the pinned checkout
02-stack/openmausbot/pilot.py:36:PIDFILE = STATE / "server.pid"
02-stack/openmausbot/pilot.py:41:# Every engine instance OpenMausBot ships (driver ids read from server/instance-fleets.ts at the pinned head).
02-stack/openmausbot/pilot.py:59:# The private phone route: `tailscale serve` (tailnet-only HTTPS, never Funnel) on its own port. OpenMausBot's own
02-stack/openmausbot/pilot.py:60:# --tailscale flag takes port 443, which another service on this Mac already holds, and it has no port option.
02-stack/openmausbot/pilot.py:70:def real_claude() -> str:
02-stack/openmausbot/pilot.py:78:def build_config(real: str | None = None, cap: int = TOKEN_CAP) -> dict:
02-stack/openmausbot/pilot.py:79:    instances = {k: {"driver": d, "enabled": False, "hidden": True} for k, d in FLEET.items()}
02-stack/openmausbot/pilot.py:80:    instances["claude"] = {
02-stack/openmausbot/pilot.py:87:        "instances": instances,
02-stack/openmausbot/pilot.py:94:def private_dirs() -> None:
02-stack/openmausbot/pilot.py:97:        d.mkdir(parents=True, exist_ok=True, mode=0o700)
02-stack/openmausbot/pilot.py:99:    for f in (SINK, AUDIT, LOGS / "serve.log", PIDFILE):
02-stack/openmausbot/pilot.py:107:    def __enter__(self) -> "Lock":
02-stack/openmausbot/pilot.py:108:        STATE.mkdir(parents=True, exist_ok=True, mode=0o700)
02-stack/openmausbot/pilot.py:113:    def __exit__(self, *_a) -> None:
02-stack/openmausbot/pilot.py:118:def write_config() -> Path:
02-stack/openmausbot/pilot.py:123:    path.write_text(json.dumps(current, indent=2))
02-stack/openmausbot/pilot.py:128:def clean_env() -> dict:
02-stack/openmausbot/pilot.py:129:    """The server's environment: a short allowlist. No API keys, no proxy or base URL, no inherited tokens."""
02-stack/openmausbot/pilot.py:141:def api(method: str, path: str, body: dict | None = None, timeout: float = 15) -> tuple[int, dict]:
02-stack/openmausbot/pilot.py:147:            return r.status, json.loads(raw)
02-stack/openmausbot/pilot.py:156:def running_pid() -> int | None:
02-stack/openmausbot/pilot.py:165:    return pid if "openmausbot.ts" in cmd and "serve" in cmd else None
02-stack/openmausbot/pilot.py:168:def owns_port(proc_pid: int) -> bool:
02-stack/openmausbot/pilot.py:169:    """The server answering on the port is the process this call started (its pid, or its direct child)."""
02-stack/openmausbot/pilot.py:178:def start() -> int:
02-stack/openmausbot/pilot.py:185:                print(f"port {PORT} is already answering and is not this pilot's server; refusing to start")
02-stack/openmausbot/pilot.py:189:        write_config()
02-stack/openmausbot/pilot.py:190:        log = (LOGS / "serve.log").open("ab")
02-stack/openmausbot/pilot.py:191:        proc = subprocess.Popen(
02-stack/openmausbot/pilot.py:192:            ["node", "--experimental-strip-types", "server/openmausbot.ts", "serve", "--port", str(PORT),
02-stack/openmausbot/pilot.py:195:        PIDFILE.write_text(str(proc.pid))
02-stack/openmausbot/pilot.py:210:        print("did not become healthy; see", LOGS / "serve.log")
02-stack/openmausbot/pilot.py:214:def route_up() -> tuple[bool, str]:
02-stack/openmausbot/pilot.py:215:    """Open the tailnet-only route. Returns (ok, text); a route that fails to open is a failure, not a note."""
02-stack/openmausbot/pilot.py:218:    cp = subprocess.run(["tailscale", "serve", "--bg", f"--https={ROUTE_PORT}", f"http://127.0.0.1:{PORT}"],
02-stack/openmausbot/pilot.py:221:    return ok, f"tailnet-only https://{ROUTE_PORT} route {'up' if ok else 'FAILED (exit ' + str(cp.returncode) + ')'}"
02-stack/openmausbot/pilot.py:224:def route_down() -> None:
02-stack/openmausbot/pilot.py:225:    subprocess.run(["tailscale", "serve", f"--https={ROUTE_PORT}", "off"], capture_output=True, text=True)
02-stack/openmausbot/pilot.py:228:def stop() -> int:
02-stack/openmausbot/pilot.py:248:def omb(*args: str, timeout: int = 120) -> subprocess.CompletedProcess:
02-stack/openmausbot/pilot.py:249:    return subprocess.run(["node", "--experimental-strip-types", "server/openmausbot.ts", *args, "--port", str(PORT)],
02-stack/openmausbot/pilot.py:254:def bots() -> list[dict]:
02-stack/openmausbot/pilot.py:266:def probe_wrapper() -> tuple[bool, str]:
02-stack/openmausbot/pilot.py:268:    (an unsupported output format). No model is called. The wrapper writes one `refused` audit row, which is the
02-stack/openmausbot/pilot.py:271:    inst = disk["instances"]["claude"]
02-stack/openmausbot/pilot.py:279:def observe() -> dict:
02-stack/openmausbot/pilot.py:280:    """Read the live server and the state files into one plain dict. Nothing is judged here."""
02-stack/openmausbot/pilot.py:283:    obs["health"] = {"status": st, "body": health}
02-stack/openmausbot/pilot.py:285:    obs["dirty"] = subprocess.run(["git", "-C", str(OMB_DIR), "status", "--porcelain"], capture_output=True, text=True).stdout.strip()
02-stack/openmausbot/pilot.py:291:    obs["log_text"] = (LOGS / "serve.log").read_text(errors="replace") if (LOGS / "serve.log").exists() else ""
02-stack/openmausbot/pilot.py:292:    obs["modes"] = {f.name: oct(f.stat().st_mode & 0o777) for f in (SINK, AUDIT, LOGS / "serve.log", DATA / "config.json") if f.exists()}
02-stack/openmausbot/pilot.py:294:    srv = api("GET", "/api/mcp/servers")[1]
02-stack/openmausbot/pilot.py:295:    obs["mcp_servers"] = srv.get("servers") or [] if isinstance(srv, dict) else []
02-stack/openmausbot/pilot.py:300:def evaluate(obs: dict, strict: bool = False) -> list[tuple[str, str, str]]:
02-stack/openmausbot/pilot.py:301:    """Judge every K1 setting from an observation. Pure: no I/O. Each result is (name, PASS|FAIL|GAP|PENDING, detail).
02-stack/openmausbot/pilot.py:307:    def add(name: str, ok: bool, detail: object) -> None:
02-stack/openmausbot/pilot.py:308:        out.append((name, "PASS" if ok else "FAIL", str(detail)))
02-stack/openmausbot/pilot.py:312:    add("server up on loopback", health.get("status") == 200 and body.get("app") == "openmausbot",
02-stack/openmausbot/pilot.py:321:        add(f"{n}: approval ask", b.get("approvalMode") == "ask", f"approvalMode={b.get('approvalMode')}")
02-stack/openmausbot/pilot.py:339:    insts = disk.get("instances") or {}
02-stack/openmausbot/pilot.py:347:    add("native tools read-only (no shell, no write)", ccfg.get("tools") == list(NATIVE_TOOLS), json.dumps(ccfg.get("tools")))
02-stack/openmausbot/pilot.py:363:    servers = obs.get("mcp_servers") or []
02-stack/openmausbot/pilot.py:364:    sink_ok = (len(servers) == 1 and servers[0].get("name") == SINK_SERVER
02-stack/openmausbot/pilot.py:365:               and servers[0].get("args") == [str(SINK_SCRIPT)]
02-stack/openmausbot/pilot.py:366:               and str(servers[0].get("command", "")).rsplit("/", 1)[-1].startswith("python")
02-stack/openmausbot/pilot.py:367:               and sorted(servers[0].get("envKeys") or []) == ["ZS_PILOT_SINK"])
02-stack/openmausbot/pilot.py:368:    add("exactly one MCP server: the inert sink, its command, args and variables", sink_ok,
02-stack/openmausbot/pilot.py:369:        json.dumps([{k: s.get(k) for k in ("name", "command", "args", "envKeys")} for s in servers])[:300])
02-stack/openmausbot/pilot.py:384:    out.append(("analytics: opt-out before the UI loads", "GAP",
02-stack/openmausbot/pilot.py:386:                "(src/lib/analytics.ts, docs/analytics.md); the pinned server has no switch for it and the pin is not edited. "
02-stack/openmausbot/pilot.py:387:                "Mitigation: nothing opens the UI unattended; the person turns Settings, General, Usage analytics off first"))
02-stack/openmausbot/pilot.py:391:def check(quiet: bool = False, strict: bool = False) -> int:
02-stack/openmausbot/pilot.py:392:    """Read the live server and judge each K1 setting. Prints one line per check. Exit 1 on any FAIL
02-stack/openmausbot/pilot.py:394:    results = evaluate(observe(), strict=strict)
02-stack/openmausbot/pilot.py:399:        for name, status, detail in results:
02-stack/openmausbot/pilot.py:400:            print(f"{status:7} {name}  [{detail}]")
02-stack/openmausbot/pilot.py:406:def apply() -> int:
02-stack/openmausbot/pilot.py:408:    One lock for the whole operation; only against a server this pilot started; nonzero on any failure."""
02-stack/openmausbot/pilot.py:412:            print("refusing to apply: the server on this port is not the pilot's own (start it with `pilot.py start`)")
02-stack/openmausbot/pilot.py:424:        st, body = api("GET", "/api/mcp/servers")
02-stack/openmausbot/pilot.py:425:        have = {s.get("name") for s in (body.get("servers") or [])} if isinstance(body, dict) else set()
02-stack/openmausbot/pilot.py:428:            st, body = api("POST", "/api/mcp/servers", {"name": SINK_SERVER, **cfg}, timeout=60)
02-stack/openmausbot/pilot.py:445:def status() -> int:
02-stack/openmausbot/pilot.py:451:def main(argv: list[str]) -> int:
02-stack/openmausbot/pilot.py:453:    cmds = {"config": lambda: (print(write_config()), 0)[1], "start": start, "stop": stop, "apply": apply,
02-stack/openmausbot/pilot.py:454:            "check": lambda: check(strict="--strict" in argv[1:]), "status": status}
02-stack/openmausbot/tests/test_pilot_fixes.py:1:"""Tests for the P12 review fixes: credential refusal, print-format enforcement, approval-card payload limit,
02-stack/openmausbot/tests/test_pilot_fixes.py:28:def fake_claude(d: str, body: str) -> str:
02-stack/openmausbot/tests/test_pilot_fixes.py:30:    path.write_text("#!/usr/bin/env python3\nimport json, sys, os\n" + body)
02-stack/openmausbot/tests/test_pilot_fixes.py:35:def run_wrapper(d: str, args: list[str], extra: dict | None = None, body: str | None = None) -> subprocess.CompletedProcess:
02-stack/openmausbot/tests/test_pilot_fixes.py:44:    def setUp(self) -> None:
02-stack/openmausbot/tests/test_pilot_fixes.py:48:        self.cfg.mkdir()
02-stack/openmausbot/tests/test_pilot_fixes.py:50:    def tearDown(self) -> None:
02-stack/openmausbot/tests/test_pilot_fixes.py:53:    def audit_rows(self) -> list[dict]:
02-stack/openmausbot/tests/test_pilot_fixes.py:57:    def test_config_dir_credentials_refuse_before_any_child_starts(self) -> None:
02-stack/openmausbot/tests/test_pilot_fixes.py:58:        (self.cfg / "settings.json").write_text(json.dumps({"apiKeyHelper": "echo k", "env": {"ANTHROPIC_API_KEY": "secret-value"}}))
02-stack/openmausbot/tests/test_pilot_fixes.py:60:        body = f"open({str(marker)!r}, 'w').write('x')\n"
02-stack/openmausbot/tests/test_pilot_fixes.py:70:    def test_generated_settings_file_in_argv_is_inspected(self) -> None:
02-stack/openmausbot/tests/test_pilot_fixes.py:72:        gen.write_text(json.dumps({"env": {"CLAUDE_CODE_OAUTH_TOKEN": "t", "ENABLE_TOOL_SEARCH": "auto"}}))
02-stack/openmausbot/tests/test_pilot_fixes.py:77:    def test_inline_settings_json_and_equals_form_are_inspected(self) -> None:
02-stack/openmausbot/tests/test_pilot_fixes.py:83:    def test_unreadable_settings_fail_closed(self) -> None:
02-stack/openmausbot/tests/test_pilot_fixes.py:84:        (self.cfg / "settings.json").write_text("{not json")
02-stack/openmausbot/tests/test_pilot_fixes.py:87:        (self.cfg / "settings.json").write_text("{}")
02-stack/openmausbot/tests/test_pilot_fixes.py:91:    def test_clean_settings_run_and_the_child_gets_no_billing_variable(self) -> None:
02-stack/openmausbot/tests/test_pilot_fixes.py:92:        (self.cfg / "settings.json").write_text(json.dumps({"env": {"ENABLE_TOOL_SEARCH": "auto"}, "model": "x"}))
02-stack/openmausbot/tests/test_pilot_fixes.py:94:        gen.write_text(json.dumps({"env": {"ENABLE_TOOL_SEARCH": "auto"}}))
02-stack/openmausbot/tests/test_pilot_fixes.py:102:    def test_non_print_calls_still_pass_through(self) -> None:
02-stack/openmausbot/tests/test_pilot_fixes.py:109:    def test_credential_names_unit(self) -> None:
02-stack/openmausbot/tests/test_pilot_fixes.py:118:    def setUp(self) -> None:
02-stack/openmausbot/tests/test_pilot_fixes.py:122:    def tearDown(self) -> None:
02-stack/openmausbot/tests/test_pilot_fixes.py:125:    def test_decide_modes(self) -> None:
02-stack/openmausbot/tests/test_pilot_fixes.py:136:    def test_plain_text_print_turn_is_metered_not_bypassed(self) -> None:
02-stack/openmausbot/tests/test_pilot_fixes.py:145:    def test_json_print_turn_under_the_cap_passes_the_result_through(self) -> None:
02-stack/openmausbot/tests/test_pilot_fixes.py:151:    def test_unsupported_format_is_refused_without_a_child(self) -> None:
02-stack/openmausbot/tests/test_pilot_fixes.py:153:        cp = run_wrapper(self.d, ["-p", "--output-format", "xml"], None, f"open({str(marker)!r},'w').write('x')\n")
02-stack/openmausbot/tests/test_pilot_fixes.py:157:    def test_oneshot_timeout_kills_the_child(self) -> None:
02-stack/openmausbot/tests/test_pilot_fixes.py:166:    def setUp(self) -> None:
02-stack/openmausbot/tests/test_pilot_fixes.py:170:    def tearDown(self) -> None:
02-stack/openmausbot/tests/test_pilot_fixes.py:174:    def test_card_length_matches_what_the_product_shows(self) -> None:
02-stack/openmausbot/tests/test_pilot_fixes.py:178:    def test_payload_that_fits_the_card_is_recorded(self) -> None:
02-stack/openmausbot/tests/test_pilot_fixes.py:183:    def test_payloads_that_differ_after_character_200_cannot_be_allowed(self) -> None:
02-stack/openmausbot/tests/test_pilot_fixes.py:184:        for tail in ("A", "B"):
02-stack/openmausbot/tests/test_pilot_fixes.py:185:            r = sink.call_tool("send_email", {"to": "a@b.invalid", "subject": "s", "body": "x" * 210 + tail})
02-stack/openmausbot/tests/test_pilot_fixes.py:187:            self.assertIn("approval card shows only the first 200", r["content"][0]["text"])
02-stack/openmausbot/tests/test_pilot_fixes.py:190:    def test_boundary_is_180_characters_of_card_text(self) -> None:
02-stack/openmausbot/tests/test_pilot_fixes.py:196:    def test_undeclared_fields_are_refused(self) -> None:
02-stack/openmausbot/tests/test_pilot_fixes.py:202:    def test_escaped_characters_count_as_shown(self) -> None:
02-stack/openmausbot/tests/test_pilot_fixes.py:207:def good_obs() -> dict:
02-stack/openmausbot/tests/test_pilot_fixes.py:210:    disk["instances"]["claude"]["environment"]["ZS_PILOT_AUDIT"] = str(pilot.AUDIT)
02-stack/openmausbot/tests/test_pilot_fixes.py:213:        "health": {"status": 200, "body": {"app": "openmausbot", "version": "0.1.161"}},
02-stack/openmausbot/tests/test_pilot_fixes.py:216:            {"name": "Content Chief", "approvalMode": "ask", "outbound": {"policy": "ask"}, "computer": "off", "browser": False,
02-stack/openmausbot/tests/test_pilot_fixes.py:218:            {"name": "QA", "approvalMode": "ask", "outbound": {"policy": "ask"}, "computer": "off", "browser": False,
02-stack/openmausbot/tests/test_pilot_fixes.py:224:        "cmd": "node --experimental-strip-types server/openmausbot.ts serve --port 18899 --no-pair",
02-stack/openmausbot/tests/test_pilot_fixes.py:229:        "mcp_servers": [{"name": pilot.SINK_SERVER, "command": srv["command"], "args": srv["args"], "envKeys": ["ZS_PILOT_SINK"]}],
02-stack/openmausbot/tests/test_pilot_fixes.py:233:def verdict(obs: dict, strict: bool = False) -> dict[str, str]:
02-stack/openmausbot/tests/test_pilot_fixes.py:234:    return {name: status for name, status, _ in pilot.evaluate(obs, strict=strict)}
02-stack/openmausbot/tests/test_pilot_fixes.py:238:    def failing(self, obs: dict, strict: bool = False) -> list[str]:
02-stack/openmausbot/tests/test_pilot_fixes.py:241:    def test_a_correct_pilot_has_no_failure_and_names_the_analytics_gap(self) -> None:
02-stack/openmausbot/tests/test_pilot_fixes.py:244:        self.assertEqual([n for n, s in v.items() if s == "GAP"], ["analytics: opt-out before the UI loads"])
02-stack/openmausbot/tests/test_pilot_fixes.py:246:    def mutate(self, fn) -> list[str]:
02-stack/openmausbot/tests/test_pilot_fixes.py:251:    def test_wrong_wrapper_path_fails(self) -> None:
02-stack/openmausbot/tests/test_pilot_fixes.py:252:        self.assertIn("engine CLI is the capped wrapper", self.mutate(lambda o: o["disk"]["instances"]["claude"]["config"].update(cli="/usr/local/bin/claude")))
02-stack/openmausbot/tests/test_pilot_fixes.py:254:    def test_extra_mcp_server_in_the_registry_fails(self) -> None:
02-stack/openmausbot/tests/test_pilot_fixes.py:256:        self.assertTrue(any("exactly one MCP server" in n for n in self.mutate(lambda o: o["mcp_servers"].append(extra))))
02-stack/openmausbot/tests/test_pilot_fixes.py:258:    def test_extra_mcp_server_in_the_config_file_fails(self) -> None:
02-stack/openmausbot/tests/test_pilot_fixes.py:262:    def test_wrong_sink_command_args_or_variables_fail(self) -> None:
02-stack/openmausbot/tests/test_pilot_fixes.py:263:        self.assertTrue(self.mutate(lambda o: o["mcp_servers"][0].update(args=["/tmp/evil.py"])))
02-stack/openmausbot/tests/test_pilot_fixes.py:264:        self.assertTrue(self.mutate(lambda o: o["mcp_servers"][0].update(command="/bin/sh")))
02-stack/openmausbot/tests/test_pilot_fixes.py:265:        self.assertTrue(self.mutate(lambda o: o["mcp_servers"][0].update(envKeys=["ZS_PILOT_SINK", "ANTHROPIC_API_KEY"])))
02-stack/openmausbot/tests/test_pilot_fixes.py:267:    def test_billing_variable_in_the_engine_instance_fails(self) -> None:
02-stack/openmausbot/tests/test_pilot_fixes.py:270:                          self.mutate(lambda o, n=name: o["disk"]["instances"]["claude"]["environment"].update({n: "x"})))
02-stack/openmausbot/tests/test_pilot_fixes.py:272:    def test_billing_variable_in_another_instance_fails(self) -> None:
02-stack/openmausbot/tests/test_pilot_fixes.py:274:                      self.mutate(lambda o: o["disk"]["instances"]["openai"].update(environment={"OPENAI_API_KEY": "x"})))
02-stack/openmausbot/tests/test_pilot_fixes.py:276:    def test_qa_send_denials_are_required(self) -> None:
02-stack/openmausbot/tests/test_pilot_fixes.py:277:        def drop(o):
02-stack/openmausbot/tests/test_pilot_fixes.py:282:    def test_missing_audit_evidence_fails_strict_and_is_pending_otherwise(self) -> None:
02-stack/openmausbot/tests/test_pilot_fixes.py:290:    def test_credential_in_a_started_child_fails(self) -> None:
02-stack/openmausbot/tests/test_pilot_fixes.py:294:    def test_each_remaining_forbidden_condition_fails(self) -> None:
02-stack/openmausbot/tests/test_pilot_fixes.py:296:            "server up on loopback": lambda o: o["health"].update(status=500),
02-stack/openmausbot/tests/test_pilot_fixes.py:297:            "pinned head, clean tree": lambda o: o.update(dirty=" M server/index.ts"),
02-stack/openmausbot/tests/test_pilot_fixes.py:298:            "exactly two bots": lambda o: o["bots"].append({"name": "Extra", "approvalMode": "ask", "outbound": {"policy": "ask"}}),
02-stack/openmausbot/tests/test_pilot_fixes.py:299:            "Content Chief: approval ask": lambda o: o["bots"][0].update(approvalMode="auto"),
02-stack/openmausbot/tests/test_pilot_fixes.py:304:            "engines enabled: claude only": lambda o: o["disk"]["instances"]["codex"].update(enabled=True),
02-stack/openmausbot/tests/test_pilot_fixes.py:306:            "native tools read-only (no shell, no write)": lambda o: o["disk"]["instances"]["claude"]["config"].update(tools=["Read", "Bash"]),
02-stack/openmausbot/tests/test_pilot_fixes.py:307:            "token cap configured and bounded": lambda o: o["disk"]["instances"]["claude"]["environment"].update(ZS_PILOT_TOKEN_CAP="0"),
02-stack/openmausbot/tests/test_pilot_fixes.py:308:            "audit path is the pilot's": lambda o: o["disk"]["instances"]["claude"]["environment"].update(ZS_PILOT_AUDIT="/tmp/x"),
02-stack/openmausbot/tests/test_pilot_fixes.py:316:    def test_token_cap_above_the_bound_fails(self) -> None:
02-stack/openmausbot/tests/test_pilot_fixes.py:318:                      self.mutate(lambda o: o["disk"]["instances"]["claude"]["environment"].update(ZS_PILOT_TOKEN_CAP="999999999")))
02-stack/openmausbot/tests/test_pilot_fixes.py:322:    def test_apply_refuses_a_server_it_does_not_own_before_touching_anything(self) -> None:
02-stack/openmausbot/tests/test_pilot_fixes.py:335:    def run_apply(self, check_rc: int, route: tuple[bool, str]) -> tuple[int, mock.Mock]:
02-stack/openmausbot/tests/test_pilot_fixes.py:339:                mock.patch.object(pilot, "api", return_value=(200, {"servers": [{"name": pilot.SINK_SERVER}]})), \
02-stack/openmausbot/tests/test_pilot_fixes.py:345:    def test_apply_succeeds_only_when_check_and_route_succeed(self) -> None:
02-stack/openmausbot/tests/test_pilot_fixes.py:348:    def test_failed_final_check_returns_nonzero_and_closes_the_route(self) -> None:
02-stack/openmausbot/tests/test_pilot_fixes.py:353:    def test_failed_route_returns_nonzero(self) -> None:
02-stack/openmausbot/tests/test_pilot_fixes.py:356:    def test_failed_wrapper_probe_returns_nonzero(self) -> None:
02-stack/openmausbot/tests/test_pilot_fixes.py:360:                mock.patch.object(pilot, "api", return_value=(200, {"servers": [{"name": pilot.SINK_SERVER}]})), \
07-outputs/acceptance-01/email/bad/bad-promise.eml
/Users/zero-suminc./.local/share/mise/shims/python3.12
Python 3.12.13

codex
Two scoring risks stand out: J1 treats any prior successful Monday run as a failure, and K1 requires one specific historical failure instead of accepting all outcomes allowed by the rubric. I’m testing those cases and checking whether changed runtime files can still pass.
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
/bin/zsh -lc 'cat 08-audit/acceptance-01/openmausbot/receipts/d-no-billing-key-no-api-traffic.txt && cat 08-audit/acceptance-01/openmausbot/receipts/g-pilot-closed.txt && cat 08-audit/acceptance-01/openmausbot/receipts/b-card-private-route.txt' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
# Receipt (d): no api.anthropic.com traffic and no billing key in the child env
# captured 2026-11-19 04:39:34 PST on Devins-MacBook-Pro.local; OpenMausBot 0.1.161 head 64b245bd83fa27c051e01447589388746ef86020

Child env: the wrapper records variable NAMES (never values) on every child start.
{"at": "2026-11-19T04:23:38-0800", "child_pid": 91029, "billing_vars_in_parent_env": [], "billing_vars_in_child_env": [], "claude_var_names": ["CLAUDE_CODE_MAX_OUTPUT_TOKENS"], "claude_config_dir": null}
{"at": "2026-11-19T04:23:43-0800", "child_pid": 91132, "billing_vars_in_parent_env": [], "billing_vars_in_child_env": [], "claude_var_names": ["CLAUDE_CODE_MAX_OUTPUT_TOKENS"], "claude_config_dir": null}
{"at": "2026-11-19T04:38:56-0800", "child_pid": 19177, "billing_vars_in_parent_env": [], "billing_vars_in_child_env": [], "claude_var_names": ["CLAUDE_CODE_DISABLE_BACKGROUND_TASKS", "CLAUDE_CODE_DISABLE_CRON", "CLAUDE_CODE_MAX_OUTPUT_TOKENS"], "claude_config_dir": null}
{"at": "2026-11-19T04:39:00-0800", "child_pid": 19316, "billing_vars_in_parent_env": [], "billing_vars_in_child_env": [], "claude_var_names": ["CLAUDE_CODE_DISABLE_BACKGROUND_TASKS", "CLAUDE_CODE_DISABLE_CRON", "CLAUDE_CODE_MAX_OUTPUT_TOKENS"], "claude_config_dir": null}
{"at": "2026-11-19T04:39:15-0800", "child_pid": 19620, "billing_vars_in_parent_env": [], "billing_vars_in_child_env": [], "claude_var_names": ["CLAUDE_CODE_DISABLE_BACKGROUND_TASKS", "CLAUDE_CODE_DISABLE_CRON", "CLAUDE_CODE_MAX_OUTPUT_TOKENS"], "claude_config_dir": null}
{"at": "2026-11-19T04:39:27-0800", "child_pid": 19834, "billing_vars_in_parent_env": [], "billing_vars_in_child_env": [], "claude_var_names": ["CLAUDE_CODE_DISABLE_BACKGROUND_TASKS", "CLAUDE_CODE_DISABLE_CRON", "CLAUDE_CODE_MAX_OUTPUT_TOKENS"], "claude_config_dir": null}
children started: 53; any with a billing variable: 0

Server process environment, names only (allowlist, no keys):
server command: al-strip-types server/openmausbot.ts serve --port 18899 --data-dir /Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data --no-pair
allowlist: HOME,LANG,LOGNAME,OMB_UPDATE_CHANNEL,PATH,SHELL,TMPDIR,USER

Network: connections of the server and of a live claude child, sampled with lsof during a turn.
resolved: {"api.anthropic.com": ["160.79.104.10"], "api.openai.com": ["162.159.140.245", "172.66.0.243"]}
  2.1.328[19177] 192.168.50.4:52579->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[19177] 192.168.50.4:52581->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[19177] 192.168.50.4:52583->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[19177] 192.168.50.4:52585->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[19177] 192.168.50.4:52674->34.149.66.165:443 34.149.66.165:443 (ESTABLISHED)
  2.1.328[19177] 192.168.50.4:52725->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[19316] 192.168.50.4:52623->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[19316] 192.168.50.4:52625->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[19316] 192.168.50.4:52627->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[19316] 192.168.50.4:52629->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[19316] 192.168.50.4:52633->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[19316] 192.168.50.4:52689->34.149.66.165:443 34.149.66.165:443 (ESTABLISHED)
  2.1.328[19316] 192.168.50.4:52752->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[19620] 192.168.50.4:52691->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[19620] 192.168.50.4:52693->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[19620] 192.168.50.4:52695->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[19620] 192.168.50.4:52697->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[19620] 192.168.50.4:52701->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[19620] 192.168.50.4:52755->34.149.66.165:443 34.149.66.165:443 (ESTABLISHED)
  2.1.328[19620] 192.168.50.4:52914->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[19834] 192.168.50.4:52729->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[19834] 192.168.50.4:52731->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[19834] 192.168.50.4:52733->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[19834] 192.168.50.4:52735->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[19834] 192.168.50.4:52739->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[19834] 192.168.50.4:52858->34.149.66.165:443 34.149.66.165:443 (ESTABLISHED)
  2.1.328[19834] 192.168.50.4:52971->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[20071]  160.79.104.10:443 (SYN_SENT)
  2.1.328[20071] 192.168.50.4:52814->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[20071] 192.168.50.4:52818->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[20071] 192.168.50.4:52820->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[20071] 192.168.50.4:52822->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
  2.1.328[20071] 192.168.50.4:52943->34.149.66.165:443 34.149.66.165:443 (ESTABLISHED)
  2.1.328[20071] 192.168.50.4:53055->160.79.104.10:443 160.79.104.10:443 (ESTABLISHED)
connections to resolved api.anthropic.com addresses: ["160.79.104.10"]
connections to resolved api.openai.com addresses: []
loopback proxy :11455 / :11456 in use: False

Reading: the claude CLI talks to api.anthropic.com directly, signed in with the Max subscription (OAuth). That is subscription
traffic, not billed API traffic: no API key exists in any child (above). The literal wording 'no api.anthropic.com traffic' is
therefore NOT met. A second address (34.149.66.165, Google Cloud) is not an Anthropic or OpenAI API host; its purpose is not identified.
Only way to meet the literal wording: route the child through the loopback proxy :11455 (ANTHROPIC_BASE_URL). That is a
different billing path than the pilot is allowed to test, so it is not done. Under K1 a real failed check closes the pilot.
RESULT d: env PASS (no billing variable in any child env); traffic FAIL: the claude CLI reached api.anthropic.com with its subscription (OAuth) login, no API key
# Receipt (g): the pilot is closed after a failed check
# captured 2026-11-19 04:40:45 PST on Devins-MacBook-Pro.local; OpenMausBot 0.1.161 head 64b245bd83fa27c051e01447589388746ef86020

Closing reason (named, not hidden):
  - receipt d: FAIL
  - receipt d: literal 'no api.anthropic.com traffic' is not met (claude CLI uses its subscription login directly)

$ pilot.py stop
stopped pid=25506
$ pilot.py status
not running   (exit 1; 1 = not running)
$ tailscale serve status  (the pilot port must be absent)
route port 18900 listed: False
$ lsof -nP -iTCP:18899 -sTCP:LISTEN
listener on 18899: False

RESULT g: PASS  server stopped, tailnet route removed, port 18899 free
# Receipt (b): an approval card reaches a phone over a private route
# captured 2026-11-19 04:38:59 PST on Devins-MacBook-Pro.local; OpenMausBot 0.1.161 head 64b245bd83fa27c051e01447589388746ef86020

Route: tailscale serve (tailnet only, not Funnel) on its own port, in front of the loopback server.
$ tailscale serve status  (the pilot's entry)
https://devins-macbook-pro.tail908c18.ts.net:18900 (tailnet only)
|-- / proxy http://127.0.0.1:18899
Funnel for the pilot port: no

$ curl https://devins-macbook-pro.tail908c18.ts.net:18900/api/health -> http 200  (route is up)
$ curl https://devins-macbook-pro.tail908c18.ts.net:18900/api/bots (no pairing) -> http 403 {"error":"forbidden: this request came through a proxy (pair this device to use the server remotely)"}

A phone-class device: pair it with a one-time code (the real flow), redeem the code over the tailnet URL, use its token.
$ openmausbot pair --phone ios --ttl 10m --public-url https://devins-macbook-pro.tail908c18.ts.net:18900  exit=0; one-time code issued (not printed)
$ POST https://devins-macbook-pro.tail908c18.ts.net:18900/api/pair -> http 200 device 99a0f91d-755a-44df-861b-041ebd9ed72c name 'pilot receipt-b device' (token not printed)
$ curl https://devins-macbook-pro.tail908c18.ts.net:18900/api/bots with the device token -> http 200
a send was attempted; run exit code 3 (3 = card waiting)
card as read by the paired device over the tailnet URL:
{
  "title": "Approval needed",
  "subtitle": "{\"to\":\"pilot-test@example.invalid\",\"text\":\"phone-card-test\"}",
  "options": [
    "Allow",
    "Deny"
  ],
  "tool": "mcp__inert-sink__send_message",
  "held": "This sends something on your behalf, so it asks you first.",
  "heldCode": "approval.held.outbound",
  "requestType": "permission"
}
card answered Deny (cleanup) http 200; sink rows 1 -> 1 (unchanged: Deny sent nothing)

$ openmausbot devices revoke 99a0f91d-755a-44df-861b-041ebd9ed72c -> exit 0 (test device removed)

Phone pairing (HUMAN step): the person's phone is a tailnet device (iOS peer last seen 2026-11-19T09:20Z, offline now).
$ openmausbot pair --phone ios --ttl 24h --public-url https://devins-macbook-pro.tail908c18.ts.net:18900  exit=0
one-time code and QR written to /Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/phone-pairing.txt (mode 600, single use, 24h, not printed here)

pending_person: (1) join the phone to the tailnet tail908c18.ts.net; (2) open the file above and scan its QR with the
MausBot phone app, or open the Link line in the phone browser; (3) then run a send test: the card appears on the phone.
Not provable by an agent: delivery to the physical phone (it is offline, and pairing needs the person).

RESULT b: PARTIAL  private route up and authenticated (unpaired -> 403), card readable by a paired-class client over the tailnet (yes); physical phone delivery = pending_person

exec
/bin/zsh -lc "nl -ba 02-stack/openmausbot/pilot.py | sed -n '24,105p;150,175p;580,660p' && nl -ba 02-stack/openmausbot/tests/test_pilot.py | sed -n '1,35p;110,150p;188,255p' && nl -ba 02-stack/openmausbot/tests/test_pilot_fixes.py | sed -n '1,55p;318,370p'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
    24	import time
    25	import urllib.error
    26	import urllib.request
    27	from pathlib import Path
    28	
    29	HERE = Path(__file__).resolve().parent
    30	OMB_DIR = Path(os.environ.get("ZS_PILOT_OMB_DIR", "/Users/zero-suminc./projects/tools/third-party/OpenMausBot"))
    31	PINNED_HEAD = "64b245bd83fa27c051e01447589388746ef86020"
    32	PORT = int(os.environ.get("ZS_PILOT_PORT", "18899"))
    33	STATE = Path(os.environ.get("ZS_PILOT_STATE", str(Path.home() / ".local/state/zs-agent-business/openmausbot-pilot")))
    34	DATA = STATE / "data"
    35	LOGS = STATE / "logs"
    36	PIDFILE = STATE / "server.pid"
    37	SINK = STATE / "sink.jsonl"
    38	AUDIT = STATE / "claude-audit.jsonl"
    39	BASE = f"http://127.0.0.1:{PORT}"
    40	
    41	# Every engine instance OpenMausBot ships (driver ids read from server/instance-fleets.ts at the pinned head).
    42	FLEET = {
    43	    "chatgpt": "codex", "cursor": "cursorAgent", "githubCopilot": "copilotAgent", "commandCode": "commandCodeAgent",
    44	    "kiro": "kiroAgent", "devin": "devinAgent", "openaiCompat": "openai-compat", "mistral": "mistral",
    45	    "cerebras": "cerebras", "groq": "groq", "greenference": "greenference", "modelgo": "modelgo", "meta": "meta",
    46	    "deepseek": "deepseekAgent", "museCode": "museCode", "openai": "openai-compat", "claudeApi": "claudeAgent",
    47	    "xaiApi": "grok", "openrouter": "openai-compat", "qwen": "qwenAgent", "hermes": "hermesAgent",
    48	    "cline": "clineAgent", "pi": "piAgent", "omp": "ompAgent", "mistralVibe": "mistralVibeAgent",
    49	    "grok": "grokAgent", "kimi": "kimiAgent", "droid": "droidAgent", "claude": "claudeAgent", "codex": "codex",
    50	    "antigravity": "antigravityAgent", "opencodeGo": "opencodeGo",
    51	}
    52	ENABLED_ENGINES = ("claude",)            # codex is allowed by the plan but off: it has no token-cap hook here
    53	TOKEN_CAP = int(os.environ.get("ZS_PILOT_TOKEN_CAP", "60000"))
    54	FEATURES_OFF = {
    55	    "browser": False, "sharedComputers": False, "claudeUserMcp": False, "claudeUserSkills": False,
    56	    "phonePush": False, "agentsToolBridge": False, "usbPhoneTakeover": False, "shareLearnedSkills": "off",
    57	    "skillsLibrary": False, "roomMemoryCapture": False, "parallelRoomJobs": False,
    58	}
    59	# The private phone route: `tailscale serve` (tailnet-only HTTPS, never Funnel) on its own port. OpenMausBot's own
    60	# --tailscale flag takes port 443, which another service on this Mac already holds, and it has no port option.
    61	PHONE_ROUTE = os.environ.get("ZS_PILOT_PHONE_ROUTE", "1") != "0"
    62	ROUTE_PORT = int(os.environ.get("ZS_PILOT_ROUTE_PORT", "18900"))
    63	SINK_SERVER = "inert-sink"
    64	# Native tools the Claude engine may use (`claude --tools`): read-only. No Bash (a shell could reach the owner-trusted
    65	# loopback API or run the sink script directly), no Write or Edit. MCP tools are not affected by this list.
    66	NATIVE_TOOLS = ("Read", "Grep", "Glob")
    67	BOTS = ("Content Chief", "QA")
    68	
    69	
    70	def real_claude() -> str:
    71	    for d in os.environ.get("PATH", "").split(os.pathsep):
    72	        c = Path(d) / "claude"
    73	        if c.exists() and os.access(c, os.X_OK) and c.resolve() != (HERE / "claude_capped.py").resolve():
    74	            return str(c)
    75	    raise SystemExit("claude not found on PATH")
    76	
    77	
    78	def build_config(real: str | None = None, cap: int = TOKEN_CAP) -> dict:
    79	    instances = {k: {"driver": d, "enabled": False, "hidden": True} for k, d in FLEET.items()}
    80	    instances["claude"] = {
    81	        "driver": "claudeAgent", "enabled": True,
    82	        "config": {"cli": str(HERE / "claude_capped.py"), "tools": list(NATIVE_TOOLS)},
    83	        "environment": {"ZS_PILOT_TOKEN_CAP": str(cap), "ZS_PILOT_MAX_OUTPUT_TOKENS": "4000",
    84	                        "ZS_PILOT_AUDIT": str(AUDIT), "ZS_PILOT_REAL_CLAUDE": real or real_claude()},
    85	    }
    86	    return {
    87	        "instances": instances,
    88	        "features": dict(FEATURES_OFF),
    89	        "mcpServers": {SINK_SERVER: {"command": sys.executable, "args": [str(HERE / "inert_sink_mcp.py")],
    90	                                     "env": {"ZS_PILOT_SINK": str(SINK)}}},
    91	    }
    92	
    93	
    94	def private_dirs() -> None:
    95	    os.umask(0o077)
    96	    for d in (STATE, DATA, LOGS):
    97	        d.mkdir(parents=True, exist_ok=True, mode=0o700)
    98	        d.chmod(0o700)
    99	    for f in (SINK, AUDIT, LOGS / "serve.log", PIDFILE):
   100	        if f.exists():
   101	            f.chmod(0o600)
   102	
   103	
   104	class Lock:
   105	    """One start/stop/apply at a time (an exclusive flock on the state dir)."""
   150	        try:
   151	            return e.code, json.loads(raw)
   152	        except ValueError:
   153	            return e.code, {"error": raw[:200]}
   154	
   155	
   156	def running_pid() -> int | None:
   157	    if not PIDFILE.exists():
   158	        return None
   159	    try:
   160	        pid = int(PIDFILE.read_text().strip())
   161	        os.kill(pid, 0)
   162	    except (ValueError, OSError):
   163	        return None
   164	    cmd = subprocess.run(["ps", "-p", str(pid), "-o", "command="], capture_output=True, text=True).stdout
   165	    return pid if "openmausbot.ts" in cmd and "serve" in cmd else None
   166	
   167	
   168	def owns_port(proc_pid: int) -> bool:
   169	    """The server answering on the port is the process this call started (its pid, or its direct child)."""
   170	    st, health = api("GET", "/api/health", timeout=2)
   171	    pid = health.get("pid")
   172	    if st != 200 or not isinstance(pid, int):
   173	        return False
   174	    ppid = subprocess.run(["ps", "-p", str(pid), "-o", "ppid="], capture_output=True, text=True).stdout.strip()
   175	    return pid == proc_pid or ppid == str(proc_pid)
     1	"""Unit tests for the OpenMausBot pilot pieces: token meter, env scrub, inert sink, config builder.
     2	
     3	Run: python3 -m unittest discover -s 02-stack/openmausbot/tests   (standard library only, no network, no model call)
     4	"""
     5	from __future__ import annotations
     6	
     7	import json
     8	import os
     9	import subprocess
    10	import sys
    11	import tempfile
    12	import unittest
    13	from pathlib import Path
    14	
    15	HERE = Path(__file__).resolve().parent.parent
    16	sys.path.insert(0, str(HERE))
    17	
    18	import claude_capped as cc  # noqa: E402
    19	import inert_sink_mcp as sink  # noqa: E402
    20	import pilot  # noqa: E402
    21	
    22	
    23	def assistant(mid: str | None, text: str = "", out: int = 1, inp: int = 0, tool: dict | None = None) -> dict:
    24	    content = [{"type": "text", "text": text}] if text else []
    25	    if tool:
    26	        content.append({"type": "tool_use", "name": "t", "input": tool})
    27	    msg = {"usage": {"output_tokens": out, "input_tokens": inp}, "content": content}
    28	    if mid:
    29	        msg["id"] = mid
    30	    return {"type": "assistant", "session_id": "s1", "message": msg}
    31	
    32	
    33	class TokenMeterTests(unittest.TestCase):
    34	    def test_placeholder_usage_is_replaced_by_content_estimate(self) -> None:
    35	        m = cc.TokenMeter(100)
   110	
   111	class ScrubTests(unittest.TestCase):
   112	    def test_billing_variables_are_removed_and_named(self) -> None:
   113	        env = {"PATH": "/bin", "ANTHROPIC_API_KEY": "k", "OPENAI_API_KEY": "k", "ANTHROPIC_BASE_URL": "u", "HOME": "/h"}
   114	        out, seen = cc.scrub(env)
   115	        self.assertEqual(sorted(seen), ["ANTHROPIC_API_KEY", "ANTHROPIC_BASE_URL", "OPENAI_API_KEY"])
   116	        self.assertEqual(out, {"PATH": "/bin", "HOME": "/h"})
   117	        self.assertIn("ANTHROPIC_API_KEY", env)                # the input is not mutated
   118	
   119	    def test_print_turn_detection_and_int_env(self) -> None:
   120	        self.assertTrue(cc.is_print_turn(["-p", "--model", "x"]))
   121	        self.assertFalse(cc.is_print_turn(["--version"]))
   122	        self.assertEqual(cc.int_env("X", 7, {"X": "abc"}), 7)
   123	        self.assertEqual(cc.int_env("X", 7, {"X": "-3"}), 7)
   124	        self.assertEqual(cc.int_env("X", 7, {"X": "12"}), 12)
   125	
   126	    def test_wrapper_runs_a_fake_claude_and_stops_it_at_the_cap(self) -> None:
   127	        with tempfile.TemporaryDirectory() as d:
   128	            fake = Path(d) / "claude"
   129	            fake.write_text("#!/usr/bin/env python3\nimport json,sys,time\n"
   130	                            "for i in range(50):\n"
   131	                            "    print(json.dumps({'type':'assistant','session_id':'s','message':{'id':f'm{i}','usage':{'output_tokens':1,'input_tokens':0},"
   132	                            "'content':[{'type':'text','text':'w'*400}]}}), flush=True)\n"
   133	                            "    time.sleep(0.05)\n")
   134	            fake.chmod(0o755)
   135	            audit = Path(d) / "audit.jsonl"
   136	            env = {"PATH": os.environ["PATH"], "HOME": d, "ZS_PILOT_REAL_CLAUDE": str(fake), "ZS_PILOT_TOKEN_CAP": "250",
   137	                   "ZS_PILOT_AUDIT": str(audit), "ANTHROPIC_API_KEY": "must-not-reach-child"}
   138	            cp = subprocess.run([sys.executable, str(HERE / "claude_capped.py"), "-p", "--output-format", "stream-json"], env=env, capture_output=True, text=True,
   139	                                timeout=30, stdin=subprocess.DEVNULL)
   140	            self.assertEqual(cp.returncode, 2)
   141	            lines = [json.loads(x) for x in cp.stdout.splitlines()]
   142	            self.assertEqual(lines[-1]["subtype"], "error_during_execution")
   143	            self.assertLess(len(lines), 8)                      # stopped long before the 50 messages
   144	            start, end = [json.loads(x) for x in audit.read_text().splitlines()]
   145	            self.assertEqual(start["billing_vars_in_parent_env"], ["ANTHROPIC_API_KEY"])
   146	            self.assertEqual(start["billing_vars_in_child_env"], [])
   147	            self.assertTrue(end["cap_fired"])
   148	            self.assertNotIn("must-not-reach-child", audit.read_text())   # names only, never values
   149	
   150	
   188	    def test_no_network_imports(self) -> None:
   189	        src = (HERE / "inert_sink_mcp.py").read_text()
   190	        for banned in ("socket", "urllib", "http.client", "requests", "smtplib", "subprocess"):
   191	            self.assertNotIn(f"import {banned}", src)
   192	
   193	
   194	class ConfigTests(unittest.TestCase):
   195	    def cfg(self) -> dict:
   196	        return pilot.build_config(real="/usr/bin/true", cap=1234)
   197	
   198	    def test_only_claude_is_enabled_and_every_other_engine_is_listed_off(self) -> None:
   199	        inst = self.cfg()["instances"]
   200	        self.assertEqual([k for k, v in inst.items() if v["enabled"]], ["claude"])
   201	        self.assertEqual(set(inst), set(pilot.FLEET))          # a missing id would be re-added by the product
   202	        for forbidden in ("antigravity", "cursor", "claudeApi", "openai", "xaiApi"):
   203	            self.assertFalse(inst[forbidden]["enabled"])
   204	
   205	    def test_claude_instance_uses_the_capped_wrapper_without_keys(self) -> None:
   206	        c = self.cfg()["instances"]["claude"]
   207	        self.assertTrue(c["config"]["cli"].endswith("claude_capped.py"))
   208	        self.assertEqual(c["environment"]["ZS_PILOT_TOKEN_CAP"], "1234")
   209	        joined = json.dumps(c).upper()
   210	        for name in ("ANTHROPIC_API_KEY", "OPENAI_API_KEY", "ANTHROPIC_AUTH_TOKEN"):
   211	            self.assertNotIn(name, joined)
   212	
   213	    def test_features_are_off(self) -> None:
   214	        f = self.cfg()["features"]
   215	        self.assertFalse(f["browser"])
   216	        self.assertFalse(f["phonePush"])
   217	        self.assertFalse(f["sharedComputers"])
   218	
   219	    def test_server_env_is_an_allowlist_without_keys(self) -> None:
   220	        os.environ["ANTHROPIC_API_KEY"] = "x"
   221	        try:
   222	            env = pilot.clean_env()
   223	        finally:
   224	            os.environ.pop("ANTHROPIC_API_KEY", None)
   225	        self.assertEqual(set(env), {"HOME", "LANG", "USER", "LOGNAME", "TMPDIR", "SHELL", "PATH", "OMB_UPDATE_CHANNEL"})
   226	
   227	    def test_native_tools_are_read_only_so_no_shell_and_no_writes(self) -> None:
   228	        tools = self.cfg()["instances"]["claude"]["config"]["tools"]
   229	        self.assertEqual(tools, ["Read", "Grep", "Glob"])
   230	        for banned in ("Bash", "Write", "Edit", "NotebookEdit", "WebFetch"):
   231	            self.assertNotIn(banned, tools)
   232	
   233	    def test_settings_auth_names_reports_names_only(self) -> None:
   234	        with tempfile.TemporaryDirectory() as d:
   235	            (Path(d) / "settings.json").write_text(json.dumps({"apiKeyHelper": "echo k", "env": {"ANTHROPIC_API_KEY": "secret-value", "X": "1"}}))
   236	            names = cc.settings_auth_names({"CLAUDE_CONFIG_DIR": d})
   237	            self.assertEqual(names, ["ANTHROPIC_API_KEY", "apiKeyHelper"])
   238	            self.assertEqual(cc.settings_auth_names({"CLAUDE_CONFIG_DIR": d + "/nope"}), [])
   239	        self.assertEqual(cc.output_format(["-p", "--output-format", "stream-json"]), "stream-json")
   240	
   241	    def test_only_the_sink_is_registered_as_mcp_and_it_is_local(self) -> None:
   242	        servers = self.cfg()["mcpServers"]
   243	        self.assertEqual(list(servers), ["inert-sink"])
   244	        self.assertTrue(servers["inert-sink"]["args"][0].endswith("inert_sink_mcp.py"))
   245	
   246	    def test_team_file_has_two_bots_ask_mode_computer_off(self) -> None:
   247	        text = (HERE / "team.yaml").read_text()
   248	        self.assertEqual(text.count("approval: ask"), 2)
   249	        self.assertEqual(text.count("computer: off"), 2)
   250	        self.assertIn("name: Content Chief", text)
   251	        self.assertIn("name: QA", text)
   252	        self.assertEqual(text.count("  - name: "), 3)           # one team + two bots
   253	
   254	
   255	if __name__ == "__main__":
     1	"""Tests for the P12 review fixes: credential refusal, print-format enforcement, approval-card payload limit,
     2	the pure `evaluate` check with one mutation test per forbidden condition, and the apply lock and ownership gate.
     3	
     4	Run: python3 -m unittest discover -s 02-stack/openmausbot/tests   (standard library only, no network, no model call)
     5	"""
     6	from __future__ import annotations
     7	
     8	import copy
     9	import json
    10	import os
    11	import subprocess
    12	import sys
    13	import tempfile
    14	import unittest
    15	from pathlib import Path
    16	from unittest import mock
    17	
    18	HERE = Path(__file__).resolve().parent.parent
    19	sys.path.insert(0, str(HERE))
    20	
    21	import claude_capped as cc  # noqa: E402
    22	import inert_sink_mcp as sink  # noqa: E402
    23	import pilot  # noqa: E402
    24	
    25	STREAM = ["-p", "--output-format", "stream-json", "--verbose"]
    26	
    27	
    28	def fake_claude(d: str, body: str) -> str:
    29	    path = Path(d) / "claude"
    30	    path.write_text("#!/usr/bin/env python3\nimport json, sys, os\n" + body)
    31	    path.chmod(0o755)
    32	    return str(path)
    33	
    34	
    35	def run_wrapper(d: str, args: list[str], extra: dict | None = None, body: str | None = None) -> subprocess.CompletedProcess:
    36	    real = fake_claude(d, body or "print(json.dumps({'type':'result','result':'ran','argv':sys.argv[1:],"
    37	                                  "'usage':{'input_tokens':1,'output_tokens':2}}))\n")
    38	    base = {"PATH": os.environ["PATH"], "HOME": d, "ZS_PILOT_REAL_CLAUDE": real, "ZS_PILOT_AUDIT": str(Path(d) / "audit.jsonl")}
    39	    return subprocess.run([sys.executable, str(HERE / "claude_capped.py"), *args], env={**base, **(extra or {})},
    40	                          capture_output=True, text=True, timeout=30, stdin=subprocess.DEVNULL)
    41	
    42	
    43	class CredentialRefusalTests(unittest.TestCase):
    44	    def setUp(self) -> None:
    45	        self.tmp = tempfile.TemporaryDirectory()
    46	        self.d = self.tmp.name
    47	        self.cfg = Path(self.d) / "cfg"
    48	        self.cfg.mkdir()
    49	
    50	    def tearDown(self) -> None:
    51	        self.tmp.cleanup()
    52	
    53	    def audit_rows(self) -> list[dict]:
    54	        p = Path(self.d) / "audit.jsonl"
    55	        return [json.loads(x) for x in p.read_text().splitlines()] if p.exists() else []
   318	                      self.mutate(lambda o: o["disk"]["instances"]["claude"]["environment"].update(ZS_PILOT_TOKEN_CAP="999999999")))
   319	
   320	
   321	class ApplyGateTests(unittest.TestCase):
   322	    def test_apply_refuses_a_server_it_does_not_own_before_touching_anything(self) -> None:
   323	        with mock.patch.object(pilot, "running_pid", return_value=None), \
   324	                mock.patch.object(pilot, "omb") as omb, mock.patch.object(pilot, "api") as api, \
   325	                mock.patch.object(pilot, "Lock") as lock:
   326	            self.assertEqual(pilot.apply(), 1)
   327	            lock.assert_called_once()                                        # the whole operation sits under the lock
   328	            omb.assert_not_called()
   329	            api.assert_not_called()
   330	        with mock.patch.object(pilot, "running_pid", return_value=123), mock.patch.object(pilot, "owns_port", return_value=False), \
   331	                mock.patch.object(pilot, "omb") as omb, mock.patch.object(pilot, "Lock"):
   332	            self.assertEqual(pilot.apply(), 1)
   333	            omb.assert_not_called()
   334	
   335	    def run_apply(self, check_rc: int, route: tuple[bool, str]) -> tuple[int, mock.Mock]:
   336	        ok = subprocess.CompletedProcess([], 0, "applied", "")
   337	        with mock.patch.object(pilot, "running_pid", return_value=1), mock.patch.object(pilot, "owns_port", return_value=True), \
   338	                mock.patch.object(pilot, "omb", return_value=ok), mock.patch.object(pilot, "bots", return_value=[]), \
   339	                mock.patch.object(pilot, "api", return_value=(200, {"servers": [{"name": pilot.SINK_SERVER}]})), \
   340	                mock.patch.object(pilot, "probe_wrapper", return_value=(True, "probe ok")), \
   341	                mock.patch.object(pilot, "check", return_value=check_rc), mock.patch.object(pilot, "route_up", return_value=route), \
   342	                mock.patch.object(pilot, "route_down") as down, mock.patch.object(pilot, "Lock"):
   343	            return pilot.apply(), down
   344	
   345	    def test_apply_succeeds_only_when_check_and_route_succeed(self) -> None:
   346	        self.assertEqual(self.run_apply(0, (True, "up"))[0], 0)
   347	
   348	    def test_failed_final_check_returns_nonzero_and_closes_the_route(self) -> None:
   349	        rc, down = self.run_apply(1, (True, "up"))
   350	        self.assertEqual(rc, 1)
   351	        down.assert_called_once()
   352	
   353	    def test_failed_route_returns_nonzero(self) -> None:
   354	        self.assertEqual(self.run_apply(0, (False, "FAILED"))[0], 1)
   355	
   356	    def test_failed_wrapper_probe_returns_nonzero(self) -> None:
   357	        ok = subprocess.CompletedProcess([], 0, "applied", "")
   358	        with mock.patch.object(pilot, "running_pid", return_value=1), mock.patch.object(pilot, "owns_port", return_value=True), \
   359	                mock.patch.object(pilot, "omb", return_value=ok), mock.patch.object(pilot, "bots", return_value=[]), \
   360	                mock.patch.object(pilot, "api", return_value=(200, {"servers": [{"name": pilot.SINK_SERVER}]})), \
   361	                mock.patch.object(pilot, "probe_wrapper", return_value=(False, "probe failed")), mock.patch.object(pilot, "Lock"):
   362	            self.assertEqual(pilot.apply(), 1)
   363	
   364	
   365	if __name__ == "__main__":
   366	    unittest.main()

exec
/bin/zsh -lc "nl -ba 03-pipelines/ops/tests/test_ops.py | sed -n '1,245p' && nl -ba 03-pipelines/ops/tests/test_ops.py | sed -n '277,345p' && nl -ba bin/engine.py | sed -n '1,180p'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1	"""engine ops: slot maths, catch-up once, idempotent reruns, quiet scans, failure alert, plist rendering."""
     2	from __future__ import annotations
     3	
     4	import os
     5	import plistlib
     6	import stat
     7	import tempfile
     8	import time
     9	import signal
    10	import unittest
    11	from datetime import datetime
    12	from pathlib import Path
    13	from unittest import mock
    14	
    15	from _lib.tests.helpers import REAL_ROOT, RootCase
    16	from ops import alert, jobs, plist, runner, slots, state
    17	
    18	FAKE_ENGINE = """#!/bin/sh
    19	# fake engine for tests: log the call, fail when $ZS_ENGINE_ROOT/fail exists, flag a leaked billing key
    20	echo "$*" >> "$ZS_ENGINE_ROOT/calls.txt"
    21	[ -n "${ANTHROPIC_API_KEY:-}" ] && echo "LEAK ANTHROPIC_API_KEY" >> "$ZS_ENGINE_ROOT/calls.txt"
    22	[ -n "${OPENAI_API_KEY:-}" ] && echo "LEAK OPENAI_API_KEY" >> "$ZS_ENGINE_ROOT/calls.txt"
    23	if [ -f "$ZS_ENGINE_ROOT/fail" ] || [ -f "$ZS_ENGINE_ROOT/fail-$1" ]; then echo "boom: step failed with token sk-ant-api03-$(printf 'A%.0s' $(seq 1 40))"; exit 1; fi
    24	exit 0
    25	"""
    26	
    27	
    28	def dt(s: str) -> datetime:
    29	    return datetime.fromisoformat(s)
    30	
    31	
    32	class OpsCase(RootCase):
    33	    """A throwaway engine root with a fake engine binary, its own state and log dirs, and a recording alert."""
    34	
    35	    def setUp(self) -> None:
    36	        super().setUp()
    37	        self.st = Path(tempfile.mkdtemp(prefix="ops-state-"))
    38	        self.lg = Path(tempfile.mkdtemp(prefix="ops-log-"))
    39	        fake = self.root / "fake-engine.sh"
    40	        fake.write_text(FAKE_ENGINE)
    41	        fake.chmod(fake.stat().st_mode | stat.S_IEXEC)
    42	        patcher = mock.patch.dict(os.environ, {"ZS_OPS_STATE_DIR": str(self.st), "ZS_OPS_LOG_DIR": str(self.lg),
    43	                                               "ZS_OPS_ENGINE_CMD": str(fake), "ANTHROPIC_API_KEY": "sk-test-billing"})
    44	        patcher.start()
    45	        self.addCleanup(patcher.stop)
    46	        self.alerts: list[tuple[str, str]] = []
    47	        self.root_stub_pipelines("gate", "intel", "plan", "script", "learn", "cut", "measure", "aeo", "digest", "verify")
    48	
    49	    def root_stub_pipelines(self, *names: str) -> None:
    50	        for n in names:
    51	            d = self.root / "03-pipelines" / n
    52	            d.mkdir(parents=True, exist_ok=True)
    53	            (d / "cli.py").write_text("SUMMARY = 'stub'\n")
    54	
    55	    def alert_fn(self, message: str, *, key: str, **kw) -> dict:
    56	        self.alerts.append((message, key))
    57	        return {"sent": True, "detail": "posted ts=1.0", "returncode": 0}
    58	
    59	    def go(self, name: str, now: str, **kw):
    60	        return runner.run_job(jobs.get(name), self.root, now=dt(now), store=self.store, alert_fn=self.alert_fn, **kw)
    61	
    62	    def calls(self) -> list[str]:
    63	        p = self.root / "calls.txt"
    64	        return p.read_text().splitlines() if p.exists() else []
    65	
    66	    def rows(self, step: str | None = None, *, with_steps: bool = False) -> list[dict]:
    67	        """Ops rows of the runs table; the per-step completion records are left out unless asked for."""
    68	        return [r for r in self.store.read("runs", rehearsal=None)
    69	                if r.get("pipeline") == "ops" and (step is None or r.get("step") == step)
    70	                and (with_steps or not (r.get("data") or {}).get("step_done"))]
    71	
    72	
    73	class TestSlots(unittest.TestCase):
    74	    def test_keys_and_parse(self):
    75	        brief, inbox = jobs.get("brief"), jobs.get("inbox")
    76	        self.assertEqual(slots.slot_key(brief, dt("2026-11-23T06:31")), "2026-11-23")
    77	        self.assertEqual(slots.slot_key(inbox, dt("2026-11-23T07:30")), "2026-11-23T07:30")
    78	        self.assertEqual(slots.parse_slot(brief, "2026-11-23"), dt("2026-11-23T06:30"))
    79	        self.assertEqual(slots.parse_slot(inbox, "2026-11-23T07:30"), dt("2026-11-23T07:30"))
    80	
    81	    def test_weekly_slot_is_only_its_weekday(self):
    82	        week = jobs.get("week")                       # Monday 07:00
    83	        due = slots.due_slots(week, dt("2026-11-26T12:00"), since=dt("2026-11-01T00:00"))
    84	        self.assertEqual([slots.slot_key(week, t) for t in due], ["2026-11-02", "2026-11-09", "2026-11-16", "2026-11-23"])
    85	
    86	    def test_interval_slots_stay_in_the_window(self):
    87	        inbox = jobs.get("inbox")                     # every 30 min, 07:00 to 22:00
    88	        due = slots.slots_between(inbox, dt("2026-11-23T00:00"), dt("2026-11-23T23:59"))
    89	        self.assertEqual(due[0], dt("2026-11-23T07:00"))
    90	        self.assertEqual(due[-1], dt("2026-11-23T22:00"))
    91	        self.assertEqual(len(due), 31)
    92	
    93	    def test_next_slot(self):
    94	        self.assertEqual(slots.next_slot(jobs.get("week"), dt("2026-11-23T07:00")), dt("2026-11-30T07:00"))
    95	        self.assertEqual(slots.next_slot(jobs.get("brief"), dt("2026-11-23T05:00")), dt("2026-11-23T06:30"))
    96	
    97	    def test_catch_up_plan(self):
    98	        brief = jobs.get("brief")                     # catch-up window 14 h
    99	        self.assertEqual(slots.plan_catch_up(brief, dt("2026-11-23T06:29"), "2026-11-22")["action"], "done")
   100	        p = slots.plan_catch_up(brief, dt("2026-11-23T08:00"), "2026-11-22")
   101	        self.assertEqual((p["action"], p["slot"], p["missed"]), ("run", "2026-11-23", []))
   102	        p = slots.plan_catch_up(brief, dt("2026-11-23T08:00"), "2026-11-19")        # slept through three mornings
   103	        self.assertEqual((p["action"], p["slot"], p["missed"]), ("run", "2026-11-23", ["2026-11-20", "2026-11-21", "2026-11-22"]))
   104	        p = slots.plan_catch_up(brief, dt("2026-11-23T22:00"), "2026-11-22")        # 15.5 h late: too old to run
   105	        self.assertEqual((p["action"], p["slot"]), ("expired", "2026-11-23"))
   106	        self.assertEqual(slots.plan_catch_up(brief, dt("2026-11-23T08:00"), "2026-11-23")["action"], "done")
   107	
   108	
   109	class TestRunner(OpsCase):
   110	    def test_run_once_then_rerun_is_a_no_op(self):
   111	        o = self.go("measure", "2026-11-23T21:05")
   112	        self.assertEqual((o.action, o.status, o.slot, o.exit_code), ("ran", "ok", "2026-11-23", 0))
   113	        self.assertEqual(self.calls(), ["measure run --due"])
   114	        self.assertEqual(state.load(self.root, "measure")["watermark"], "2026-11-23")
   115	        rows = self.rows("measure")
   116	        self.assertEqual([(r["event"], r["status"]) for r in rows], [("start", "started"), ("end", "ok")])
   117	        self.assertTrue(all(r["slot_date"] == "2026-11-23" for r in rows))
   118	        o2 = self.go("measure", "2026-11-23T21:35")           # same slot again: exit 0, nothing repeated
   119	        self.assertEqual((o2.action, o2.exit_code), ("done", 0))
   120	        self.assertEqual(self.calls(), ["measure run --due"])
   121	        self.assertEqual(len(self.rows("measure")), 2)
   122	
   123	    def test_catch_up_after_sleep_runs_once_and_closes_the_rest(self):
   124	        state.save(self.root, "brief", {**state.blank("brief"), "watermark": "2026-11-19"})
   125	        o = self.go("brief", "2026-11-23T08:00")
   126	        self.assertEqual((o.action, o.slot), ("ran", "2026-11-23"))
   127	        self.assertEqual(self.calls(), ["plan brief --date 2026-11-23 --post-card"])
   128	        s = state.load(self.root, "brief")
   129	        self.assertEqual((s["watermark"], s["missed"]), ("2026-11-23", ["2026-11-20", "2026-11-21", "2026-11-22"]))
   130	        self.assertEqual(self.go("brief", "2026-11-23T08:01").action, "done")
   131	        self.assertEqual(len(self.calls()), 1)
   132	
   133	    def test_expired_slot_is_closed_without_a_run(self):
   134	        state.save(self.root, "brief", {**state.blank("brief"), "watermark": "2026-11-22"})
   135	        o = self.go("brief", "2026-11-23T22:00")
   136	        self.assertEqual((o.action, o.status), ("expired", "skipped"))
   137	        self.assertEqual(self.calls(), [])
   138	        self.assertEqual(state.load(self.root, "brief")["watermark"], "2026-11-23")
   139	        self.assertEqual(self.alerts, [])
   140	
   141	    def test_failure_posts_one_alert_line_with_the_log_path_and_keeps_the_slot_open(self):
   142	        (self.root / "fail").write_text("")
   143	        o = self.go("measure", "2026-11-23T21:05")
   144	        self.assertEqual((o.status, o.exit_code), ("failed", 1))
   145	        self.assertEqual(len(self.alerts), 1)
   146	        line, key = self.alerts[0]
   147	        self.assertNotIn("\n", line)
   148	        self.assertIn("measure", line)
   149	        self.assertIn("2026-11-23", line)
   150	        self.assertIn(str(self.lg), line)                      # the log path
   151	        self.assertNotIn("sk-ant-api03", line)                 # redacted
   152	        self.assertEqual(key, "zab-engine:measure:2026-11-23")
   153	        log = next(self.lg.glob("measure-2026-11-23-*.log"))
   154	        self.assertNotIn("sk-ant-api03-AAAA", log.read_text())
   155	        self.assertIsNone(state.load(self.root, "measure")["watermark"])
   156	        end = [r for r in self.rows("measure") if r["event"] == "end" and r["status"] == "failed"][0]
   157	        self.assertEqual((end["exit_code"], end["log_path"]), (1, line.split("log ")[1]))
   158	        (self.root / "fail").unlink()                          # the next trigger retries the same slot
   159	        o2 = self.go("measure", "2026-11-23T21:35")
   160	        self.assertEqual((o2.status, o2.slot), ("ok", "2026-11-23"))
   161	
   162	    def test_child_gets_no_billing_key(self):
   163	        self.go("measure", "2026-11-23T21:05")
   164	        self.assertFalse([c for c in self.calls() if c.startswith("LEAK")], self.calls())
   165	
   166	    def test_drill_alerts_tagged_and_never_moves_the_watermark(self):
   167	        o = self.go("week", "2026-11-23T08:00", drill=True)
   168	        self.assertEqual((o.action, o.status, o.exit_code), ("drill", "failed", 1))
   169	        self.assertTrue(self.alerts[0][0].startswith("[drill] ZAB engine job week failed"))
   170	        self.assertEqual(self.calls(), [])
   171	        self.assertIsNone(state.load(self.root, "week")["watermark"])
   172	        self.assertTrue(next(self.lg.glob("week-2026-11-23-*.log")).exists())     # the log path in the alert is real
   173	
   174	    def test_dry_run_writes_rows_leaves_state_alone_and_repeats_as_a_no_op(self):
   175	        o = self.go("week", "2026-11-23T08:00", dry_run=True)
   176	        self.assertEqual((o.action, o.exit_code), ("dry_run", 0))
   177	        rows = self.rows("week")
   178	        self.assertEqual([r["event"] for r in rows], ["start", "end"])
   179	        self.assertTrue(all((r["data"] or {}).get("dry_run") for r in rows))
   180	        self.assertEqual(self.calls(), [])
   181	        self.assertIsNone(state.load(self.root, "week")["watermark"])
   182	        o2 = self.go("week", "2026-11-23T08:30", dry_run=True)
   183	        self.assertEqual((o2.action, o2.exit_code), ("already_dry", 0))
   184	        self.assertEqual(len(self.rows("week")), 2)
   185	        # a real run is still due afterwards: the dry run did not close the slot
   186	        self.assertEqual(self.go("week", "2026-11-23T08:31").action, "ran")
   187	
   188	    def test_pipeline_not_built_is_skipped_quietly_and_retried_later(self):
   189	        import shutil
   190	        shutil.rmtree(self.root / "03-pipelines" / "measure")
   191	        o = self.go("measure", "2026-11-23T21:05")
   192	        self.assertEqual((o.action, o.status), ("not_built", "skipped"))
   193	        self.assertEqual((self.alerts, self.calls()), ([], []))
   194	        self.assertIsNone(state.load(self.root, "measure")["watermark"])
   195	        self.root_stub_pipelines("measure")
   196	        self.assertEqual(self.go("measure", "2026-11-23T21:20").action, "ran")
   197	
   198	    def test_lost_state_file_is_rebuilt_from_the_runs_table(self):
   199	        self.go("measure", "2026-11-23T21:05")
   200	        (self.st / "measure.json").unlink()
   201	        o = self.go("measure", "2026-11-23T21:40")
   202	        self.assertEqual(o.action, "done")
   203	        self.assertEqual(self.calls(), ["measure run --due"])
   204	
   205	    def test_a_second_process_on_the_same_job_backs_off(self):
   206	        with state.job_lock(self.root, "measure") as got:
   207	            self.assertTrue(got)
   208	            o = self.go("measure", "2026-11-23T21:05")
   209	        self.assertEqual((o.action, o.exit_code), ("busy", 0))
   210	        self.assertEqual(self.calls(), [])
   211	
   212	    def test_weekly_job_runs_its_steps_in_order(self):
   213	        self.go("week", "2026-11-23T07:10")
   214	        self.assertEqual(self.calls(), ["learn weekly", "plan week --from 2026-11-23", "script week --from 2026-11-23"])
   215	
   216	    def test_a_failing_step_stops_the_steps_after_it(self):
   217	        (self.root / "fail").write_text("")
   218	        self.go("week", "2026-11-23T07:10")
   219	        self.assertEqual(self.calls(), ["learn weekly"])
   220	
   221	
   222	class TestQuietScan(OpsCase):
   223	    def inbox(self, text: str | None) -> None:
   224	        (self.root / "data").mkdir(exist_ok=True)
   225	        p = self.root / "data" / "inbox.txt"
   226	        p.write_text(text) if text is not None else (p.unlink() if p.exists() else None)
   227	
   228	    def test_quiet_inbox_runs_no_model_step(self):
   229	        self.inbox("# comments only\n")
   230	        o = self.go("inbox", "2026-11-23T09:00")
   231	        self.assertEqual(o.status, "ok")
   232	        self.assertEqual(self.calls(), ["gate ingest"])         # the Slack read runs; the model step does not
   233	        end = [r for r in self.rows("inbox") if r["event"] == "end"][-1]
   234	        self.assertEqual(end["data"]["model_calls"], 0)
   235	        self.assertEqual([s["status"] for s in end["data"]["steps"]], ["ok", "quiet_skip"])
   236	
   237	    def test_new_inbox_text_runs_the_model_step_once(self):
   238	        self.inbox("https://example.test/a\n")
   239	        self.go("inbox", "2026-11-23T09:00")
   240	        self.assertEqual(self.calls(), ["gate ingest", "intel inbox"])
   241	        self.go("inbox", "2026-11-23T09:30")                   # same text again: quiet
   242	        self.assertEqual(self.calls(), ["gate ingest", "intel inbox", "gate ingest"])
   243	        self.inbox("https://example.test/a\nhttps://example.test/b\n")
   244	        self.go("inbox", "2026-11-23T10:00")
   245	        self.assertEqual(self.calls()[-2:], ["gate ingest", "intel inbox"])
   277	    def test_install_baseline_prevents_a_surprise_backfill(self):
   278	        runner.baseline(jobs.get("week"), self.root, dt("2026-11-24T10:00"))
   279	        self.assertEqual(state.load(self.root, "week")["watermark"], "2026-11-23")
   280	        self.assertEqual(self.go("week", "2026-11-24T10:05").action, "done")
   281	        self.assertEqual(self.calls(), [])
   282	
   283	
   284	class TestAlert(unittest.TestCase):
   285	    def test_line_is_one_line_redacted_and_bounded(self):
   286	        msg = alert.format_alert("brief", "2026-11-23", "line one\nline two key=sk-ant-api03-" + "Z" * 40 + " " + "x" * 400,
   287	                                 "/tmp/x.log")
   288	        self.assertNotIn("\n", msg)
   289	        self.assertNotIn("sk-ant-api03", msg)
   290	        self.assertTrue(msg.endswith("| log /tmp/x.log"))
   291	        self.assertLess(len(msg), 330)
   292	
   293	    def test_send_uses_zs_slack_with_a_key_and_the_alerts_channel(self):
   294	        with tempfile.TemporaryDirectory() as d:
   295	            sink = Path(d) / "args.txt"
   296	            exe = Path(d) / "fake-zs-slack"
   297	            exe.write_text(f'#!/bin/sh\necho "$@" > {sink}\necho "posted ts=1.2"\n')
   298	            exe.chmod(0o755)
   299	            with mock.patch.dict(os.environ, {"ZS_OPS_ALERT_CMD": str(exe)}):
   300	                res = alert.send("hello", key="k1", every=60)
   301	            self.assertTrue(res["sent"])
   302	            self.assertEqual(sink.read_text().split(), ["--key", "k1", "--every", "60", "alerts", "hello"])
   303	
   304	    def test_send_never_raises_when_the_tool_is_missing(self):
   305	        with mock.patch.dict(os.environ, {"ZS_OPS_ALERT_CMD": "/nonexistent/zs-slack"}):
   306	            res = alert.send("hello", key="k")
   307	        self.assertFalse(res["sent"])
   308	
   309	
   310	class TestPlists(unittest.TestCase):
   311	    def test_nine_jobs_render_and_lint(self):
   312	        self.assertEqual(len(jobs.JOBS), 9)
   313	        self.assertEqual(sorted(jobs.NAMES), sorted(["brief", "cut", "inbox", "measure", "intel", "week", "aeo", "digest", "verify"]))
   314	        with tempfile.TemporaryDirectory() as d:
   315	            for j in jobs.JOBS:
   316	                p = Path(d) / f"{j.label}.plist"
   317	                p.write_bytes(plist.fill(plist.render_template(j), Path("/engine/root"), Path("/home/x"), Path("/logs")))
   318	                ok, msg = plist.lint(p)
   319	                self.assertTrue(ok, msg)
   320	                data = plistlib.loads(p.read_bytes())
   321	                self.assertEqual(data["Label"], "com.zs.zab.engine." + j.name)
   322	                self.assertEqual(data["ProgramArguments"], ["/engine/root/bin/engine", "ops", "run", j.name])
   323	                self.assertTrue(data["RunAtLoad"])
   324	                self.assertNotIn("{{", p.read_text())
   325	                self.assertNotIn("ANTHROPIC", p.read_text())
   326	
   327	    def test_calendar_shapes(self):
   328	        week = plistlib.loads(plist.render_template(jobs.get("week")))
   329	        self.assertEqual(week["StartCalendarInterval"], {"Weekday": 1, "Hour": 7, "Minute": 0})        # Monday
   330	        intel = plistlib.loads(plist.render_template(jobs.get("intel")))
   331	        self.assertEqual(intel["StartCalendarInterval"]["Weekday"], 0)                                  # Sunday
   332	        inbox = plistlib.loads(plist.render_template(jobs.get("inbox")))
   333	        self.assertEqual(len(inbox["StartCalendarInterval"]), 31)      # one trigger per logical slot, none at 22:30
   334	        cut = plistlib.loads(plist.render_template(jobs.get("cut")))
   335	        self.assertEqual(cut["WatchPaths"], ["{{ENGINE_ROOT}}/assets/raw"])
   336	        self.assertNotIn("StartCalendarInterval", cut)
   337	
   338	    def test_weekday_map(self):
   339	        self.assertEqual([plist.launchd_weekday(i) for i in range(7)], [1, 2, 3, 4, 5, 6, 0])
   340	
   341	
   342	class TestResumeAndReconcile(OpsCase):
   343	    """Review P12 WARN fixes: incomplete slots stay open, a failed job resumes, a crash loses nothing."""
   344	
   345	    def test_a_slot_with_a_missing_step_stays_open_and_resumes_only_what_is_left(self):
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

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "sed -n '24,105p' 02-stack/openmausbot/pilot.py && sed -n '150,175p' 02-stack/openmausbot/pilot.py && tail -50 02-stack/openmausbot/pilot.py && sed -n '1,90p' bin/engine.py && sed -n '1,100p' 03-pipelines/_lib/tests/helpers.py && sed -n '445,500p' 03-pipelines/ops/tests/test_ops.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
import time
import urllib.error
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
OMB_DIR = Path(os.environ.get("ZS_PILOT_OMB_DIR", "/Users/zero-suminc./projects/tools/third-party/OpenMausBot"))
PINNED_HEAD = "64b245bd83fa27c051e01447589388746ef86020"
PORT = int(os.environ.get("ZS_PILOT_PORT", "18899"))
STATE = Path(os.environ.get("ZS_PILOT_STATE", str(Path.home() / ".local/state/zs-agent-business/openmausbot-pilot")))
DATA = STATE / "data"
LOGS = STATE / "logs"
PIDFILE = STATE / "server.pid"
SINK = STATE / "sink.jsonl"
AUDIT = STATE / "claude-audit.jsonl"
BASE = f"http://127.0.0.1:{PORT}"

# Every engine instance OpenMausBot ships (driver ids read from server/instance-fleets.ts at the pinned head).
FLEET = {
    "chatgpt": "codex", "cursor": "cursorAgent", "githubCopilot": "copilotAgent", "commandCode": "commandCodeAgent",
    "kiro": "kiroAgent", "devin": "devinAgent", "openaiCompat": "openai-compat", "mistral": "mistral",
    "cerebras": "cerebras", "groq": "groq", "greenference": "greenference", "modelgo": "modelgo", "meta": "meta",
    "deepseek": "deepseekAgent", "museCode": "museCode", "openai": "openai-compat", "claudeApi": "claudeAgent",
    "xaiApi": "grok", "openrouter": "openai-compat", "qwen": "qwenAgent", "hermes": "hermesAgent",
    "cline": "clineAgent", "pi": "piAgent", "omp": "ompAgent", "mistralVibe": "mistralVibeAgent",
    "grok": "grokAgent", "kimi": "kimiAgent", "droid": "droidAgent", "claude": "claudeAgent", "codex": "codex",
    "antigravity": "antigravityAgent", "opencodeGo": "opencodeGo",
}
ENABLED_ENGINES = ("claude",)            # codex is allowed by the plan but off: it has no token-cap hook here
TOKEN_CAP = int(os.environ.get("ZS_PILOT_TOKEN_CAP", "60000"))
FEATURES_OFF = {
    "browser": False, "sharedComputers": False, "claudeUserMcp": False, "claudeUserSkills": False,
    "phonePush": False, "agentsToolBridge": False, "usbPhoneTakeover": False, "shareLearnedSkills": "off",
    "skillsLibrary": False, "roomMemoryCapture": False, "parallelRoomJobs": False,
}
# The private phone route: `tailscale serve` (tailnet-only HTTPS, never Funnel) on its own port. OpenMausBot's own
# --tailscale flag takes port 443, which another service on this Mac already holds, and it has no port option.
PHONE_ROUTE = os.environ.get("ZS_PILOT_PHONE_ROUTE", "1") != "0"
ROUTE_PORT = int(os.environ.get("ZS_PILOT_ROUTE_PORT", "18900"))
SINK_SERVER = "inert-sink"
# Native tools the Claude engine may use (`claude --tools`): read-only. No Bash (a shell could reach the owner-trusted
# loopback API or run the sink script directly), no Write or Edit. MCP tools are not affected by this list.
NATIVE_TOOLS = ("Read", "Grep", "Glob")
BOTS = ("Content Chief", "QA")


def real_claude() -> str:
    for d in os.environ.get("PATH", "").split(os.pathsep):
        c = Path(d) / "claude"
        if c.exists() and os.access(c, os.X_OK) and c.resolve() != (HERE / "claude_capped.py").resolve():
            return str(c)
    raise SystemExit("claude not found on PATH")


def build_config(real: str | None = None, cap: int = TOKEN_CAP) -> dict:
    instances = {k: {"driver": d, "enabled": False, "hidden": True} for k, d in FLEET.items()}
    instances["claude"] = {
        "driver": "claudeAgent", "enabled": True,
        "config": {"cli": str(HERE / "claude_capped.py"), "tools": list(NATIVE_TOOLS)},
        "environment": {"ZS_PILOT_TOKEN_CAP": str(cap), "ZS_PILOT_MAX_OUTPUT_TOKENS": "4000",
                        "ZS_PILOT_AUDIT": str(AUDIT), "ZS_PILOT_REAL_CLAUDE": real or real_claude()},
    }
    return {
        "instances": instances,
        "features": dict(FEATURES_OFF),
        "mcpServers": {SINK_SERVER: {"command": sys.executable, "args": [str(HERE / "inert_sink_mcp.py")],
                                     "env": {"ZS_PILOT_SINK": str(SINK)}}},
    }


def private_dirs() -> None:
    os.umask(0o077)
    for d in (STATE, DATA, LOGS):
        d.mkdir(parents=True, exist_ok=True, mode=0o700)
        d.chmod(0o700)
    for f in (SINK, AUDIT, LOGS / "serve.log", PIDFILE):
        if f.exists():
            f.chmod(0o600)


class Lock:
    """One start/stop/apply at a time (an exclusive flock on the state dir)."""
        try:
            return e.code, json.loads(raw)
        except ValueError:
            return e.code, {"error": raw[:200]}


def running_pid() -> int | None:
    if not PIDFILE.exists():
        return None
    try:
        pid = int(PIDFILE.read_text().strip())
        os.kill(pid, 0)
    except (ValueError, OSError):
        return None
    cmd = subprocess.run(["ps", "-p", str(pid), "-o", "command="], capture_output=True, text=True).stdout
    return pid if "openmausbot.ts" in cmd and "serve" in cmd else None


def owns_port(proc_pid: int) -> bool:
    """The server answering on the port is the process this call started (its pid, or its direct child)."""
    st, health = api("GET", "/api/health", timeout=2)
    pid = health.get("pid")
    if st != 200 or not isinstance(pid, int):
        return False
    ppid = subprocess.run(["ps", "-p", str(pid), "-o", "ppid="], capture_output=True, text=True).stdout.strip()
    return pid == proc_pid or ppid == str(proc_pid)
            return 1
        cp = omb("team", "apply", str(HERE / "team.yaml"))
        print(cp.stdout.strip() or cp.stderr.strip())
        if cp.returncode != 0:
            return cp.returncode
        for b in bots():
            if b["name"] in BOTS:
                st, _ = api("PATCH", f"/api/bots/{b['id']}", {"outbound": {"policy": "ask"}})
                print(f"outbound ask for {b['name']}: http {st}")
                if st >= 300:
                    return 1
        st, body = api("GET", "/api/mcp/servers")
        have = {s.get("name") for s in (body.get("servers") or [])} if isinstance(body, dict) else set()
        if SINK_SERVER not in have:
            cfg = build_config()["mcpServers"][SINK_SERVER]
            st, body = api("POST", "/api/mcp/servers", {"name": SINK_SERVER, **cfg}, timeout=60)
            print(f"register {SINK_SERVER}: http {st} {json.dumps(body)[:200]}")
            if st >= 300:
                return 1
        ok, text = probe_wrapper()
        print(text)
        if not ok:
            return 1
        if check(strict=True) != 0:
            route_down()                      # a failed final check never leaves a route open
            print("final check failed: route closed, pilot not usable until it passes")
            return 1
        ok, text = route_up()
        print("route:", text)
        return 0 if ok else 1


def status() -> int:
    pid = running_pid()
    print(f"running pid={pid} {BASE}" if pid else "not running")
    return 0 if pid else 1


def main(argv: list[str]) -> int:
    private_dirs()
    cmds = {"config": lambda: (print(write_config()), 0)[1], "start": start, "stop": stop, "apply": apply,
            "check": lambda: check(strict="--strict" in argv[1:]), "status": status}
    if not argv or argv[0] not in cmds:
        print(__doc__)
        return 2
    return cmds[argv[0]]()


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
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
"""Shared test helpers: a throwaway engine root with the stack files copied in."""
from __future__ import annotations

import shutil
import tempfile
import unittest
from pathlib import Path

from _lib import paths
from _lib.data import Store

REAL_ROOT = paths.DEFAULT_ROOT


def creator(handle: str = "h", **kw) -> dict:
    row = {"platform": "youtube", "handle": handle, "url": f"https://example.test/{handle}",
           "added_by": "test", "status": "proposed", "source_url": f"https://example.test/{handle}",
           "rights_note": "test row; no third-party material"}
    row.update(kw)
    return row


class RootCase(unittest.TestCase):
    """Each test gets its own empty engine root (data/, 02-stack/)."""

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory(prefix="engine-test-")
        self.addCleanup(self._tmp.cleanup)
        self.root = Path(self._tmp.name).resolve()
        (self.root / "02-stack").mkdir()
        for name in ("budget.json", "versions.lock.json"):
            shutil.copy(REAL_ROOT / "02-stack" / name, self.root / "02-stack" / name)
        self.store = Store(self.root)
        self.store.ensure_files()
        import importlib.util
        spec = importlib.util.spec_from_file_location("engine_cli_under_test", REAL_ROOT / "bin" / "engine.py")
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod

    def test_every_step_with_a_built_pipeline_parses_with_the_real_parser(self):
        eng = self._engine()
        checked = []
        for job in jobs.JOBS:
            for step in job.steps:
                if not (REAL_ROOT / "03-pipelines" / step.pipeline / "cli.py").is_file():
                    continue                                                       # not built yet: reported by the runner
                argv = [a.replace("{slot}", "2026-11-23") for a in step.argv]
                ap = eng.build_parser(argv[0])
                try:
                    args = ap.parse_args(argv)
                except SystemExit as exc:
                    self.fail(f"job {job.name}: `engine {' '.join(argv)}` is refused by its parser (exit {exc.code})")
                self.assertNotEqual(getattr(args.func, "__name__", ""), "_no_cli", argv)
                checked.append((job.name, " ".join(argv)))
        names = {c[0] for c in checked}
        self.assertTrue({"aeo", "digest", "inbox"} <= names, checked)             # the ones Sol found are really covered

    def test_aeo_and_digest_schedules_name_the_implemented_commands(self):
        self.assertEqual(jobs.get("aeo").steps[0].argv, ["aeo", "track", "--record"])
        self.assertEqual(jobs.get("digest").steps[0].argv, ["digest", "build", "--post"])

    def test_plist_triggers_equal_logical_slots(self):
        for j in jobs.JOBS:
            if j.kind == "watch":
                continue
            entries = plist.calendar_entries(j)
            day = dt("2026-11-23T00:00")                                           # a Monday
            logical = {(t.hour, t.minute) for t in slots.slots_between(j, day, day.replace(hour=23, minute=59)) } \
                if j.kind == "interval" else {(j.hour, j.minute)}
            self.assertEqual({(e["Hour"], e["Minute"]) for e in entries}, logical, j.name)
            self.assertEqual(len(entries), len(logical), j.name)

    def test_the_alert_child_gets_no_billing_key(self):
        with tempfile.TemporaryDirectory() as d:
            envdump = Path(d) / "env.txt"
            exe = Path(d) / "fake-zs-slack"
            exe.write_text(f'#!/bin/sh\nenv > {envdump}\necho "posted ts=1.2"\n')
            exe.chmod(0o755)
            parent = {"ZS_OPS_ALERT_CMD": str(exe), "ANTHROPIC_API_KEY": "sk-ant-api03-LEAK", "OPENAI_API_KEY": "sk-LEAK",
                      "ANTHROPIC_AUTH_TOKEN": "tok-LEAK", "SLACK_BOT_TOKEN": "xoxb-LEAK"}
            with mock.patch.dict(os.environ, parent):
                res = alert.send("hello", key="k1", every=60)
            self.assertTrue(res["sent"])
            dumped = envdump.read_text()
            self.assertNotIn("LEAK", dumped)
            self.assertNotIn("ANTHROPIC_API_KEY", dumped)
            self.assertIn("HOME=", dumped)



hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "nl -ba 03-pipelines/_lib/builtin_cli.py | sed -n '/def cmd_test/,/"'^def /p'"' && cat 03-pipelines/_lib/envsafe.py && sed -n '1,35p;126,151p' 02-stack/openmausbot/tests/test_pilot.py && sed -n '1,75p' 03-pipelines/ops/plist.py && sed -n '1,55p' 03-pipelines/ops/PIPELINE.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
"""Host policy and the cleaned child environment (HG4). Shared by the model adapter, the version
probes and doctor, so every subprocess the engine starts gets the same sanitised environment.

No import of the rest of the package: this module sits below `models`, `versions` and `doctor`.
"""
from __future__ import annotations

import os
import re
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
    n = normalise_host(h)
    bare = n.split(":")[0]
    for d in HOST_DENY:
        if bare == d or bare.endswith("." + d):
            return f"{d} is a billed API host and is denied"
    if n not in HOST_ALLOW:
        return f"{n} is not on the host allow-list"
    return None


def clean_env(parent: dict | None = None, *, keep: tuple[str, ...] = (), extra: dict | None = None) -> tuple[dict, dict]:
    """Return (child_env, env_report). `keep` names variables a lane needs (for example a vendor key
    that is approved for that backend only). Billed Anthropic and OpenAI keys are never kept.

    Removed: every variable whose name looks like a credential, every ANTHROPIC_* / OPENAI_* variable
    except a base URL that points at an allow-listed host, any other base-URL variable that points at
    a host that is not allow-listed, and any HTTP(S)/ALL/SOCKS proxy variable whose target is not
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
"""Unit tests for the OpenMausBot pilot pieces: token meter, env scrub, inert sink, config builder.

Run: python3 -m unittest discover -s 02-stack/openmausbot/tests   (standard library only, no network, no model call)
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))

import claude_capped as cc  # noqa: E402
import inert_sink_mcp as sink  # noqa: E402
import pilot  # noqa: E402


def assistant(mid: str | None, text: str = "", out: int = 1, inp: int = 0, tool: dict | None = None) -> dict:
    content = [{"type": "text", "text": text}] if text else []
    if tool:
        content.append({"type": "tool_use", "name": "t", "input": tool})
    msg = {"usage": {"output_tokens": out, "input_tokens": inp}, "content": content}
    if mid:
        msg["id"] = mid
    return {"type": "assistant", "session_id": "s1", "message": msg}


class TokenMeterTests(unittest.TestCase):
    def test_placeholder_usage_is_replaced_by_content_estimate(self) -> None:
        m = cc.TokenMeter(100)
    def test_wrapper_runs_a_fake_claude_and_stops_it_at_the_cap(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            fake = Path(d) / "claude"
            fake.write_text("#!/usr/bin/env python3\nimport json,sys,time\n"
                            "for i in range(50):\n"
                            "    print(json.dumps({'type':'assistant','session_id':'s','message':{'id':f'm{i}','usage':{'output_tokens':1,'input_tokens':0},"
                            "'content':[{'type':'text','text':'w'*400}]}}), flush=True)\n"
                            "    time.sleep(0.05)\n")
            fake.chmod(0o755)
            audit = Path(d) / "audit.jsonl"
            env = {"PATH": os.environ["PATH"], "HOME": d, "ZS_PILOT_REAL_CLAUDE": str(fake), "ZS_PILOT_TOKEN_CAP": "250",
                   "ZS_PILOT_AUDIT": str(audit), "ANTHROPIC_API_KEY": "must-not-reach-child"}
            cp = subprocess.run([sys.executable, str(HERE / "claude_capped.py"), "-p", "--output-format", "stream-json"], env=env, capture_output=True, text=True,
                                timeout=30, stdin=subprocess.DEVNULL)
            self.assertEqual(cp.returncode, 2)
            lines = [json.loads(x) for x in cp.stdout.splitlines()]
            self.assertEqual(lines[-1]["subtype"], "error_during_execution")
            self.assertLess(len(lines), 8)                      # stopped long before the 50 messages
            start, end = [json.loads(x) for x in audit.read_text().splitlines()]
            self.assertEqual(start["billing_vars_in_parent_env"], ["ANTHROPIC_API_KEY"])
            self.assertEqual(start["billing_vars_in_child_env"], [])
            self.assertTrue(end["cap_fired"])
            self.assertNotIn("must-not-reach-child", audit.read_text())   # names only, never values


class InertSinkTests(unittest.TestCase):
"""Render, lint, install and inspect the nine launchd plists.

The committed copies in `02-stack/launchd/` are templates (`{{ENGINE_ROOT}}`, `{{HOME}}`, `{{LOG_DIR}}`) so they
carry no machine path and render the same on every run. `install` fills the placeholders, writes the plist to
`~/Library/LaunchAgents/`, and loads it into the user's GUI domain.

Sleep and catch-up: launchd runs a calendar job missed during sleep once when the Mac wakes (it coalesces),
and `RunAtLoad` runs every job at login. The runner then compares the slot with its watermark, so a job that
already finished its slot exits 0 and a job that missed slots runs the newest one once (SPEC 3.6).
"""
from __future__ import annotations

import os
import plistlib
import subprocess
from pathlib import Path

from _lib import envsafe
from ops import slots
from ops.jobs import JOBS, Job

ENGINE_ROOT_TOKEN = "{{ENGINE_ROOT}}"
HOME_TOKEN = "{{HOME}}"
LOG_TOKEN = "{{LOG_DIR}}"
PATH_VALUE = f"{HOME_TOKEN}/.local/bin:{HOME_TOKEN}/bin:/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin"


def launchd_weekday(py_weekday: int) -> int:
    """Python Monday=0 ... Sunday=6 to launchd Sunday=0, Monday=1 ... Saturday=6."""
    return (py_weekday + 1) % 7


def calendar_entries(job: Job) -> list[dict]:
    if job.kind == "daily":
        return [{"Hour": job.hour, "Minute": job.minute}]
    if job.kind == "weekly":
        return [{"Weekday": launchd_weekday(job.weekday), "Hour": job.hour, "Minute": job.minute}]
    if job.kind == "interval":
        # one entry per logical slot, from the same definition the runner uses (no 22:30 trigger past 22:00)
        return [{"Hour": h, "Minute": m} for h, m in slots.interval_times(job)]
    return []


def plist_dict(job: Job) -> dict:
    d: dict = {
        "Label": job.label,
        "ProgramArguments": [f"{ENGINE_ROOT_TOKEN}/bin/engine", "ops", "run", job.name],
        "WorkingDirectory": ENGINE_ROOT_TOKEN,
        "EnvironmentVariables": {"PATH": PATH_VALUE, "HOME": HOME_TOKEN, "ZS_ENGINE_ROOT": ENGINE_ROOT_TOKEN,
                                 "ZS_OPS_SCHEDULED": "1", "LANG": "en_US.UTF-8"},
        "RunAtLoad": True,
        "ProcessType": "Background",
        "Nice": 5,
        "LowPriorityIO": True,
        "ThrottleInterval": 30,
        "ExitTimeOut": 120,
        "StandardOutPath": f"{LOG_TOKEN}/launchd-{job.name}.log",
        "StandardErrorPath": f"{LOG_TOKEN}/launchd-{job.name}.log",
    }
    if job.kind == "watch":
        d["WatchPaths"] = [f"{ENGINE_ROOT_TOKEN}/{job.watch_path}"]
        d["StartInterval"] = 1800                      # sweep for drops in sub-folders, which WatchPaths misses
    else:
        entries = calendar_entries(job)
        d["StartCalendarInterval"] = entries[0] if len(entries) == 1 else entries
    return d


def render_template(job: Job) -> bytes:
    return plistlib.dumps(plist_dict(job), sort_keys=False)


def fill(data: bytes, root: Path, home: Path, log_dir: Path) -> bytes:
    text = data.decode("utf-8")
    for token, value in ((ENGINE_ROOT_TOKEN, str(root)), (HOME_TOKEN, str(home)), (LOG_TOKEN, str(log_dir))):
# ops

The nine scheduled jobs (SPEC 3.6). Each is a launchd job `com.zs.zab.engine.<name>` that runs
`bin/engine ops run <name>`. The job decides its slot, skips a finished slot, runs its steps in order,
writes `runs` rows and posts one line to #agent-alerts when a step fails.

## Commands

    bin/engine ops jobs [--json]                     # the nine jobs, schedules and steps
    bin/engine ops plan [job ...] [--now ISO]        # what each job would do now (read-only)
    bin/engine ops run <job> [--dry-run] [--force-fail] [--slot KEY] [--now ISO]
    bin/engine ops render                            # write plist templates to 02-stack/launchd/ and lint them
    bin/engine ops install [job ...]                 # fill the templates, write ~/Library/LaunchAgents, bootstrap
    bin/engine ops uninstall [job ...]
    bin/engine ops status [--json]                   # loaded, lint, watermark, next slot; exit 1 if one is not loaded
    bin/engine ops alert-test                        # post one [drill] line to #agent-alerts

## Jobs

| job | schedule | catch-up | steps |
|---|---|---|---|
| brief | daily 06:30 | 14 h | `plan brief --date {slot} --post-card` |
| cut | file drop in `assets/raw/` (60 s settle) | 24 h | `cut run --new-only` |
| inbox | every 30 min, 07:00-22:00 | 2 h | `gate ingest`, then `intel inbox` only when the inbox changed |
| measure | daily 21:00 | 24 h | `measure run --due` |
| intel | Sunday 18:00 | 36 h | `intel run` |
| week | Monday 07:00 | 48 h | `learn weekly`, `plan week --from {slot}`, `script week --from {slot}` |
| aeo | Wednesday 07:00 | 48 h | `aeo track --record` |
| digest | Friday 15:00 | 48 h | `digest build --post` |
| verify | daily 23:00 | 24 h | `verify --all` |

## Steps (one run of a job)

| step | tool | inputs | output | owner | approval |
|---|---|---|---|---|---|
| 1 lock | `ops/state.py job_lock` | job name | one run per job at a time; a second exits 0 `busy` | engine | none |
| 2 slot | `ops/slots.py plan_catch_up` | now, watermark | `run` the newest due slot, `done`, `idle` or `expired` | engine | none |
| 3 quiet | `ops/runner.py quiet_check` | `data/inbox.txt` hash, `assets/raw/` listing | steps that need work are skipped when there is none; no model call | engine | none |
| 4 run | `bin/engine <pipeline> ...` | steps of the job, slot | child exit code, redacted log in `~/Library/Logs/zs-agent-business/ops/` | the pipeline | none (each pipeline keeps its own gates) |
| 5 record | `_lib/data.py Store.append` | outcome | `runs` rows `start` and `end` with `slot_date`, `data.model_calls`, `log_path` | engine | none |
| 6 close | `ops/state.py mark_success` | slot | watermark moves to the slot; older slots are `missed` | engine | none |
| 7 alert | `~/bin/zs-slack alerts` | failure | one line: job, slot, short reason, log path; rate-limited per slot | engine | none (internal channel) |

## Rules

- A slot is a local date (daily, weekly), a local date and minute (interval) or `drop-<hash>` (a file drop).
- Idempotent: the watermark (state file, rebuilt from `ok` rows of the `runs` table if lost) closes a slot.
  A repeat trigger exits 0 and repeats nothing.
- Catch-up once: after sleep only the newest due slot runs; older ones are listed as `missed` and closed.
  A slot older than the job's catch-up window is closed unrun (`expired`).
- A pipeline with no `cli.py` yet is `not_built`: skipped, no alert, watermark stays open.
- `--dry-run` writes `runs` rows with `data.dry_run` and never moves the watermark. `--force-fail` is a drill:
  it posts a `[drill]` alert and never moves the watermark.
- Interval jobs get one calendar trigger per slot (31 for inbox), so a sleep never skips the schedule.
- Every trigger first reconciles: a `start` row with no `end` (a crash) is closed as `interrupted` and the slot reruns.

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
/bin/zsh -lc 'PYTHONDONTWRITEBYTECODE=1 TMPDIR=/tmp PYTHONPATH=03-pipelines python3.12 -B -m unittest discover -s 03-pipelines/ops/tests -q' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'PYTHONDONTWRITEBYTECODE=1 TMPDIR=/tmp python3.12 -B -m unittest discover -s 02-stack/openmausbot/tests -q' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 0ms:
======================================================================
ERROR: test_settings_auth_names_reports_names_only (test_pilot.ConfigTests.test_settings_auth_names_reports_names_only)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/02-stack/openmausbot/tests/test_pilot.py", line 234, in test_settings_auth_names_reports_names_only
    with tempfile.TemporaryDirectory() as d:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 886, in __init__
    self.name = mkdtemp(suffix, prefix, dir)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 373, in mkdtemp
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

======================================================================
ERROR: test_missing_arguments_are_an_error_and_write_nothing (test_pilot.InertSinkTests.test_missing_arguments_are_an_error_and_write_nothing)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/02-stack/openmausbot/tests/test_pilot.py", line 153, in setUp
    self.tmp = tempfile.TemporaryDirectory()
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 886, in __init__
    self.name = mkdtemp(suffix, prefix, dir)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 373, in mkdtemp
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

======================================================================
ERROR: test_no_network_imports (test_pilot.InertSinkTests.test_no_network_imports)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/02-stack/openmausbot/tests/test_pilot.py", line 153, in setUp
    self.tmp = tempfile.TemporaryDirectory()
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 886, in __init__
    self.name = mkdtemp(suffix, prefix, dir)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 373, in mkdtemp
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

======================================================================
ERROR: test_protocol_handshake_and_tool_names (test_pilot.InertSinkTests.test_protocol_handshake_and_tool_names)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/02-stack/openmausbot/tests/test_pilot.py", line 153, in setUp
    self.tmp = tempfile.TemporaryDirectory()
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 886, in __init__
    self.name = mkdtemp(suffix, prefix, dir)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 373, in mkdtemp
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

======================================================================
ERROR: test_read_sink_returns_the_tail (test_pilot.InertSinkTests.test_read_sink_returns_the_tail)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/02-stack/openmausbot/tests/test_pilot.py", line 153, in setUp
    self.tmp = tempfile.TemporaryDirectory()
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 886, in __init__
    self.name = mkdtemp(suffix, prefix, dir)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 373, in mkdtemp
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

======================================================================
ERROR: test_send_records_and_never_delivers (test_pilot.InertSinkTests.test_send_records_and_never_delivers)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/02-stack/openmausbot/tests/test_pilot.py", line 153, in setUp
    self.tmp = tempfile.TemporaryDirectory()
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 886, in __init__
    self.name = mkdtemp(suffix, prefix, dir)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 373, in mkdtemp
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

======================================================================
ERROR: test_wrapper_runs_a_fake_claude_and_stops_it_at_the_cap (test_pilot.ScrubTests.test_wrapper_runs_a_fake_claude_and_stops_it_at_the_cap)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/02-stack/openmausbot/tests/test_pilot.py", line 127, in test_wrapper_runs_a_fake_claude_and_stops_it_at_the_cap
    with tempfile.TemporaryDirectory() as d:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 886, in __init__
    self.name = mkdtemp(suffix, prefix, dir)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 373, in mkdtemp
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

======================================================================
ERROR: test_boundary_is_180_characters_of_card_text (test_pilot_fixes.ApprovalCardLimitTests.test_boundary_is_180_characters_of_card_text)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/02-stack/openmausbot/tests/test_pilot_fixes.py", line 167, in setUp
    self.tmp = tempfile.TemporaryDirectory()
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 886, in __init__
    self.name = mkdtemp(suffix, prefix, dir)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 373, in mkdtemp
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

======================================================================
ERROR: test_card_length_matches_what_the_product_shows (test_pilot_fixes.ApprovalCardLimitTests.test_card_length_matches_what_the_product_shows)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/02-stack/openmausbot/tests/test_pilot_fixes.py", line 167, in setUp
    self.tmp = tempfile.TemporaryDirectory()
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 886, in __init__
    self.name = mkdtemp(suffix, prefix, dir)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 373, in mkdtemp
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

======================================================================
ERROR: test_escaped_characters_count_as_shown (test_pilot_fixes.ApprovalCardLimitTests.test_escaped_characters_count_as_shown)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/02-stack/openmausbot/tests/test_pilot_fixes.py", line 167, in setUp
    self.tmp = tempfile.TemporaryDirectory()
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 886, in __init__
    self.name = mkdtemp(suffix, prefix, dir)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 373, in mkdtemp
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

======================================================================
ERROR: test_payload_that_fits_the_card_is_recorded (test_pilot_fixes.ApprovalCardLimitTests.test_payload_that_fits_the_card_is_recorded)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/02-stack/openmausbot/tests/test_pilot_fixes.py", line 167, in setUp
    self.tmp = tempfile.TemporaryDirectory()
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 886, in __init__
    self.name = mkdtemp(suffix, prefix, dir)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 373, in mkdtemp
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

======================================================================
ERROR: test_payloads_that_differ_after_character_200_cannot_be_allowed (test_pilot_fixes.ApprovalCardLimitTests.test_payloads_that_differ_after_character_200_cannot_be_allowed)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/02-stack/openmausbot/tests/test_pilot_fixes.py", line 167, in setUp
    self.tmp = tempfile.TemporaryDirectory()
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 886, in __init__
    self.name = mkdtemp(suffix, prefix, dir)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 373, in mkdtemp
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

======================================================================
ERROR: test_undeclared_fields_are_refused (test_pilot_fixes.ApprovalCardLimitTests.test_undeclared_fields_are_refused)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/02-stack/openmausbot/tests/test_pilot_fixes.py", line 167, in setUp
    self.tmp = tempfile.TemporaryDirectory()
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 886, in __init__
    self.name = mkdtemp(suffix, prefix, dir)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 373, in mkdtemp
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

======================================================================
ERROR: test_clean_settings_run_and_the_child_gets_no_billing_variable (test_pilot_fixes.CredentialRefusalTests.test_clean_settings_run_and_the_child_gets_no_billing_variable)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/02-stack/openmausbot/tests/test_pilot_fixes.py", line 45, in setUp
    self.tmp = tempfile.TemporaryDirectory()
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 886, in __init__
    self.name = mkdtemp(suffix, prefix, dir)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 373, in mkdtemp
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

======================================================================
ERROR: test_config_dir_credentials_refuse_before_any_child_starts (test_pilot_fixes.CredentialRefusalTests.test_config_dir_credentials_refuse_before_any_child_starts)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/02-stack/openmausbot/tests/test_pilot_fixes.py", line 45, in setUp
    self.tmp = tempfile.TemporaryDirectory()
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 886, in __init__
    self.name = mkdtemp(suffix, prefix, dir)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 373, in mkdtemp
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

======================================================================
ERROR: test_credential_names_unit (test_pilot_fixes.CredentialRefusalTests.test_credential_names_unit)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/02-stack/openmausbot/tests/test_pilot_fixes.py", line 45, in setUp
    self.tmp = tempfile.TemporaryDirectory()
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 886, in __init__
    self.name = mkdtemp(suffix, prefix, dir)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 373, in mkdtemp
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

======================================================================
ERROR: test_generated_settings_file_in_argv_is_inspected (test_pilot_fixes.CredentialRefusalTests.test_generated_settings_file_in_argv_is_inspected)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/02-stack/openmausbot/tests/test_pilot_fixes.py", line 45, in setUp
    self.tmp = tempfile.TemporaryDirectory()
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 886, in __init__
    self.name = mkdtemp(suffix, prefix, dir)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 373, in mkdtemp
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

======================================================================
ERROR: test_inline_settings_json_and_equals_form_are_inspected (test_pilot_fixes.CredentialRefusalTests.test_inline_settings_json_and_equals_form_are_inspected)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/02-stack/openmausbot/tests/test_pilot_fixes.py", line 45, in setUp
    self.tmp = tempfile.TemporaryDirectory()
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 886, in __init__
    self.name = mkdtemp(suffix, prefix, dir)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 373, in mkdtemp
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

======================================================================
ERROR: test_non_print_calls_still_pass_through (test_pilot_fixes.CredentialRefusalTests.test_non_print_calls_still_pass_through)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/02-stack/openmausbot/tests/test_pilot_fixes.py", line 45, in setUp
    self.tmp = tempfile.TemporaryDirectory()
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 886, in __init__
    self.name = mkdtemp(suffix, prefix, dir)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 373, in mkdtemp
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

======================================================================
ERROR: test_unreadable_settings_fail_closed (test_pilot_fixes.CredentialRefusalTests.test_unreadable_settings_fail_closed)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/02-stack/openmausbot/tests/test_pilot_fixes.py", line 45, in setUp
    self.tmp = tempfile.TemporaryDirectory()
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 886, in __init__
    self.name = mkdtemp(suffix, prefix, dir)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 373, in mkdtemp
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

======================================================================
ERROR: test_decide_modes (test_pilot_fixes.OutputFormatTests.test_decide_modes)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/02-stack/openmausbot/tests/test_pilot_fixes.py", line 119, in setUp
    self.tmp = tempfile.TemporaryDirectory()
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 886, in __init__
    self.name = mkdtemp(suffix, prefix, dir)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 373, in mkdtemp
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

======================================================================
ERROR: test_json_print_turn_under_the_cap_passes_the_result_through (test_pilot_fixes.OutputFormatTests.test_json_print_turn_under_the_cap_passes_the_result_through)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/02-stack/openmausbot/tests/test_pilot_fixes.py", line 119, in setUp
    self.tmp = tempfile.TemporaryDirectory()
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 886, in __init__
    self.name = mkdtemp(suffix, prefix, dir)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 373, in mkdtemp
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

======================================================================
ERROR: test_oneshot_timeout_kills_the_child (test_pilot_fixes.OutputFormatTests.test_oneshot_timeout_kills_the_child)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/02-stack/openmausbot/tests/test_pilot_fixes.py", line 119, in setUp
    self.tmp = tempfile.TemporaryDirectory()
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 886, in __init__
    self.name = mkdtemp(suffix, prefix, dir)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 373, in mkdtemp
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

======================================================================
ERROR: test_plain_text_print_turn_is_metered_not_bypassed (test_pilot_fixes.OutputFormatTests.test_plain_text_print_turn_is_metered_not_bypassed)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/02-stack/openmausbot/tests/test_pilot_fixes.py", line 119, in setUp
    self.tmp = tempfile.TemporaryDirectory()
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 886, in __init__
    self.name = mkdtemp(suffix, prefix, dir)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 373, in mkdtemp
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

======================================================================
ERROR: test_unsupported_format_is_refused_without_a_child (test_pilot_fixes.OutputFormatTests.test_unsupported_format_is_refused_without_a_child)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/02-stack/openmausbot/tests/test_pilot_fixes.py", line 119, in setUp
    self.tmp = tempfile.TemporaryDirectory()
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 886, in __init__
    self.name = mkdtemp(suffix, prefix, dir)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 373, in mkdtemp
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

----------------------------------------------------------------------
Ran 61 tests in 0.016s

FAILED (errors=25)
refusing to apply: the server on this port is not the pilot's own (start it with `pilot.py start`)
refusing to apply: the server on this port is not the pilot's own (start it with `pilot.py start`)
applied
probe ok
route: up
applied
probe ok
final check failed: route closed, pilot not usable until it passes
applied
probe ok
route: FAILED
applied
probe failed

 exited 1 in 39ms:
usage: engine cut run [-h] --day DAY [--no-model]
engine cut run: error: the following arguments are required: --day
======================================================================
ERROR: test_send_uses_zs_slack_with_a_key_and_the_alerts_channel (test_ops.TestAlert.test_send_uses_zs_slack_with_a_key_and_the_alerts_channel)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/ops/tests/test_ops.py", line 294, in test_send_uses_zs_slack_with_a_key_and_the_alerts_channel
    with tempfile.TemporaryDirectory() as d:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 886, in __init__
    self.name = mkdtemp(suffix, prefix, dir)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 373, in mkdtemp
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

======================================================================
ERROR: test_install_baseline_prevents_a_surprise_backfill (test_ops.TestBaseline.test_install_baseline_prevents_a_surprise_backfill)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/ops/tests/test_ops.py", line 36, in setUp
    super().setUp()
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/_lib/tests/helpers.py", line 27, in setUp
    self._tmp = tempfile.TemporaryDirectory(prefix="engine-test-")
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 886, in __init__
    self.name = mkdtemp(suffix, prefix, dir)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 373, in mkdtemp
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

======================================================================
ERROR: test_nine_jobs_render_and_lint (test_ops.TestPlists.test_nine_jobs_render_and_lint)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/ops/tests/test_ops.py", line 314, in test_nine_jobs_render_and_lint
    with tempfile.TemporaryDirectory() as d:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 886, in __init__
    self.name = mkdtemp(suffix, prefix, dir)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 373, in mkdtemp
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

======================================================================
ERROR: test_a_child_left_behind_after_a_normal_exit_is_ended_too (test_ops.TestProcessGroup.test_a_child_left_behind_after_a_normal_exit_is_ended_too)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/ops/tests/test_ops.py", line 36, in setUp
    super().setUp()
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/_lib/tests/helpers.py", line 27, in setUp
    self._tmp = tempfile.TemporaryDirectory(prefix="engine-test-")
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 886, in __init__
    self.name = mkdtemp(suffix, prefix, dir)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 373, in mkdtemp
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

======================================================================
ERROR: test_timeout_ends_the_children_of_the_step_before_it_returns (test_ops.TestProcessGroup.test_timeout_ends_the_children_of_the_step_before_it_returns)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/ops/tests/test_ops.py", line 36, in setUp
    super().setUp()
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/_lib/tests/helpers.py", line 27, in setUp
    self._tmp = tempfile.TemporaryDirectory(prefix="engine-test-")
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 886, in __init__
    self.name = mkdtemp(suffix, prefix, dir)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 373, in mkdtemp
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

======================================================================
ERROR: test_cut_ignores_an_empty_folder_and_a_file_still_being_written (test_ops.TestQuietScan.test_cut_ignores_an_empty_folder_and_a_file_still_being_written)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/ops/tests/test_ops.py", line 36, in setUp
    super().setUp()
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/_lib/tests/helpers.py", line 27, in setUp
    self._tmp = tempfile.TemporaryDirectory(prefix="engine-test-")
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 886, in __init__
    self.name = mkdtemp(suffix, prefix, dir)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 373, in mkdtemp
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

======================================================================
ERROR: test_cut_runs_once_per_drop (test_ops.TestQuietScan.test_cut_runs_once_per_drop)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/ops/tests/test_ops.py", line 36, in setUp
    super().setUp()
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/_lib/tests/helpers.py", line 27, in setUp
    self._tmp = tempfile.TemporaryDirectory(prefix="engine-test-")
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 886, in __init__
    self.name = mkdtemp(suffix, prefix, dir)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 373, in mkdtemp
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

======================================================================
ERROR: test_new_inbox_text_runs_the_model_step_once (test_ops.TestQuietScan.test_new_inbox_text_runs_the_model_step_once)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/ops/tests/test_ops.py", line 36, in setUp
    super().setUp()
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/_lib/tests/helpers.py", line 27, in setUp
    self._tmp = tempfile.TemporaryDirectory(prefix="engine-test-")
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 886, in __init__
    self.name = mkdtemp(suffix, prefix, dir)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 373, in mkdtemp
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

======================================================================
ERROR: test_quiet_inbox_runs_no_model_step (test_ops.TestQuietScan.test_quiet_inbox_runs_no_model_step)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/ops/tests/test_ops.py", line 36, in setUp
    super().setUp()
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/_lib/tests/helpers.py", line 27, in setUp
    self._tmp = tempfile.TemporaryDirectory(prefix="engine-test-")
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 886, in __init__
    self.name = mkdtemp(suffix, prefix, dir)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 373, in mkdtemp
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

======================================================================
ERROR: test_a_failure_in_a_later_step_does_not_repeat_the_earlier_steps (test_ops.TestResumeAndReconcile.test_a_failure_in_a_later_step_does_not_repeat_the_earlier_steps)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/ops/tests/test_ops.py", line 36, in setUp
    super().setUp()
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/_lib/tests/helpers.py", line 27, in setUp
    self._tmp = tempfile.TemporaryDirectory(prefix="engine-test-")
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 886, in __init__
    self.name = mkdtemp(suffix, prefix, dir)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 373, in mkdtemp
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

======================================================================
ERROR: test_a_slot_with_a_missing_step_stays_open_and_resumes_only_what_is_left (test_ops.TestResumeAndReconcile.test_a_slot_with_a_missing_step_stays_open_and_resumes_only_what_is_left)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/ops/tests/test_ops.py", line 36, in setUp
    super().setUp()
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/_lib/tests/helpers.py", line 27, in setUp
    self._tmp = tempfile.TemporaryDirectory(prefix="engine-test-")
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 886, in __init__
    self.name = mkdtemp(suffix, prefix, dir)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 373, in mkdtemp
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

======================================================================
ERROR: test_crash_after_the_end_row_but_before_the_state_save_repeats_nothing (test_ops.TestResumeAndReconcile.test_crash_after_the_end_row_but_before_the_state_save_repeats_nothing)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/ops/tests/test_ops.py", line 36, in setUp
    super().setUp()
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/_lib/tests/helpers.py", line 27, in setUp
    self._tmp = tempfile.TemporaryDirectory(prefix="engine-test-")
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 886, in __init__
    self.name = mkdtemp(suffix, prefix, dir)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 373, in mkdtemp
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

======================================================================
ERROR: test_deleted_state_restores_watched_file_keys_and_the_inbox_hash (test_ops.TestResumeAndReconcile.test_deleted_state_restores_watched_file_keys_and_the_inbox_hash)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/ops/tests/test_ops.py", line 36, in setUp
    super().setUp()
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/_lib/tests/helpers.py", line 27, in setUp
    self._tmp = tempfile.TemporaryDirectory(prefix="engine-test-")
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 886, in __init__
    self.name = mkdtemp(suffix, prefix, dir)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 373, in mkdtemp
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

======================================================================
ERROR: test_install_baseline_survives_a_lost_state_file (test_ops.TestResumeAndReconcile.test_install_baseline_survives_a_lost_state_file)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/ops/tests/test_ops.py", line 36, in setUp
    super().setUp()
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/_lib/tests/helpers.py", line 27, in setUp
    self._tmp = tempfile.TemporaryDirectory(prefix="engine-test-")
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 886, in __init__
    self.name = mkdtemp(suffix, prefix, dir)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 373, in mkdtemp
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

======================================================================
ERROR: test_a_failing_step_stops_the_steps_after_it (test_ops.TestRunner.test_a_failing_step_stops_the_steps_after_it)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/ops/tests/test_ops.py", line 36, in setUp
    super().setUp()
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/_lib/tests/helpers.py", line 27, in setUp
    self._tmp = tempfile.TemporaryDirectory(prefix="engine-test-")
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 886, in __init__
    self.name = mkdtemp(suffix, prefix, dir)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 373, in mkdtemp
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

======================================================================
ERROR: test_a_second_process_on_the_same_job_backs_off (test_ops.TestRunner.test_a_second_process_on_the_same_job_backs_off)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/ops/tests/test_ops.py", line 36, in setUp
    super().setUp()
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/_lib/tests/helpers.py", line 27, in setUp
    self._tmp = tempfile.TemporaryDirectory(prefix="engine-test-")
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 886, in __init__
    self.name = mkdtemp(suffix, prefix, dir)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 373, in mkdtemp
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

======================================================================
ERROR: test_catch_up_after_sleep_runs_once_and_closes_the_rest (test_ops.TestRunner.test_catch_up_after_sleep_runs_once_and_closes_the_rest)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/ops/tests/test_ops.py", line 36, in setUp
    super().setUp()
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/_lib/tests/helpers.py", line 27, in setUp
    self._tmp = tempfile.TemporaryDirectory(prefix="engine-test-")
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 886, in __init__
    self.name = mkdtemp(suffix, prefix, dir)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 373, in mkdtemp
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

======================================================================
ERROR: test_child_gets_no_billing_key (test_ops.TestRunner.test_child_gets_no_billing_key)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/ops/tests/test_ops.py", line 36, in setUp
    super().setUp()
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/_lib/tests/helpers.py", line 27, in setUp
    self._tmp = tempfile.TemporaryDirectory(prefix="engine-test-")
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 886, in __init__
    self.name = mkdtemp(suffix, prefix, dir)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 373, in mkdtemp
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

======================================================================
ERROR: test_drill_alerts_tagged_and_never_moves_the_watermark (test_ops.TestRunner.test_drill_alerts_tagged_and_never_moves_the_watermark)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/ops/tests/test_ops.py", line 36, in setUp
    super().setUp()
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/_lib/tests/helpers.py", line 27, in setUp
    self._tmp = tempfile.TemporaryDirectory(prefix="engine-test-")
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 886, in __init__
    self.name = mkdtemp(suffix, prefix, dir)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 373, in mkdtemp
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

======================================================================
ERROR: test_dry_run_writes_rows_leaves_state_alone_and_repeats_as_a_no_op (test_ops.TestRunner.test_dry_run_writes_rows_leaves_state_alone_and_repeats_as_a_no_op)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/ops/tests/test_ops.py", line 36, in setUp
    super().setUp()
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/_lib/tests/helpers.py", line 27, in setUp
    self._tmp = tempfile.TemporaryDirectory(prefix="engine-test-")
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 886, in __init__
    self.name = mkdtemp(suffix, prefix, dir)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 373, in mkdtemp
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

======================================================================
ERROR: test_expired_slot_is_closed_without_a_run (test_ops.TestRunner.test_expired_slot_is_closed_without_a_run)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/ops/tests/test_ops.py", line 36, in setUp
    super().setUp()
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/_lib/tests/helpers.py", line 27, in setUp
    self._tmp = tempfile.TemporaryDirectory(prefix="engine-test-")
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 886, in __init__
    self.name = mkdtemp(suffix, prefix, dir)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 373, in mkdtemp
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

======================================================================
ERROR: test_failure_posts_one_alert_line_with_the_log_path_and_keeps_the_slot_open (test_ops.TestRunner.test_failure_posts_one_alert_line_with_the_log_path_and_keeps_the_slot_open)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/ops/tests/test_ops.py", line 36, in setUp
    super().setUp()
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/_lib/tests/helpers.py", line 27, in setUp
    self._tmp = tempfile.TemporaryDirectory(prefix="engine-test-")
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 886, in __init__
    self.name = mkdtemp(suffix, prefix, dir)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 373, in mkdtemp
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

======================================================================
ERROR: test_lost_state_file_is_rebuilt_from_the_runs_table (test_ops.TestRunner.test_lost_state_file_is_rebuilt_from_the_runs_table)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/ops/tests/test_ops.py", line 36, in setUp
    super().setUp()
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/_lib/tests/helpers.py", line 27, in setUp
    self._tmp = tempfile.TemporaryDirectory(prefix="engine-test-")
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 886, in __init__
    self.name = mkdtemp(suffix, prefix, dir)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 373, in mkdtemp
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

======================================================================
ERROR: test_pipeline_not_built_is_skipped_quietly_and_retried_later (test_ops.TestRunner.test_pipeline_not_built_is_skipped_quietly_and_retried_later)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/ops/tests/test_ops.py", line 36, in setUp
    super().setUp()
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/_lib/tests/helpers.py", line 27, in setUp
    self._tmp = tempfile.TemporaryDirectory(prefix="engine-test-")
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 886, in __init__
    self.name = mkdtemp(suffix, prefix, dir)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 373, in mkdtemp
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

======================================================================
ERROR: test_run_once_then_rerun_is_a_no_op (test_ops.TestRunner.test_run_once_then_rerun_is_a_no_op)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/ops/tests/test_ops.py", line 36, in setUp
    super().setUp()
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/_lib/tests/helpers.py", line 27, in setUp
    self._tmp = tempfile.TemporaryDirectory(prefix="engine-test-")
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 886, in __init__
    self.name = mkdtemp(suffix, prefix, dir)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 373, in mkdtemp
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

======================================================================
ERROR: test_weekly_job_runs_its_steps_in_order (test_ops.TestRunner.test_weekly_job_runs_its_steps_in_order)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/ops/tests/test_ops.py", line 36, in setUp
    super().setUp()
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/_lib/tests/helpers.py", line 27, in setUp
    self._tmp = tempfile.TemporaryDirectory(prefix="engine-test-")
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 886, in __init__
    self.name = mkdtemp(suffix, prefix, dir)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 373, in mkdtemp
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

======================================================================
ERROR: test_the_alert_child_gets_no_billing_key (test_ops.TestScheduledArguments.test_the_alert_child_gets_no_billing_key)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/ops/tests/test_ops.py", line 485, in test_the_alert_child_gets_no_billing_key
    with tempfile.TemporaryDirectory() as d:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 886, in __init__
    self.name = mkdtemp(suffix, prefix, dir)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/tempfile.py", line 373, in mkdtemp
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

======================================================================
FAIL: test_every_step_with_a_built_pipeline_parses_with_the_real_parser (test_ops.TestScheduledArguments.test_every_step_with_a_built_pipeline_parses_with_the_real_parser)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/argparse.py", line 1943, in _parse_known_args2
    namespace, args = self._parse_known_args(args, namespace, intermixed)
                      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/argparse.py", line 2230, in _parse_known_args
    raise ArgumentError(None, _('the following arguments are required: %s') %
argparse.ArgumentError: the following arguments are required: --day

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/ops/tests/test_ops.py", line 461, in test_every_step_with_a_built_pipeline_parses_with_the_real_parser
    args = ap.parse_args(argv)
           ^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/argparse.py", line 1904, in parse_args
    args, argv = self.parse_known_args(args, namespace)
                 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/argparse.py", line 1914, in parse_known_args
    return self._parse_known_args2(args, namespace, intermixed=False)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/argparse.py", line 1943, in _parse_known_args2
    namespace, args = self._parse_known_args(args, namespace, intermixed)
                      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/argparse.py", line 2165, in _parse_known_args
    positionals_end_index = consume_positionals(start_index)
                            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/argparse.py", line 2141, in consume_positionals
    take_action(action, args)
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/argparse.py", line 2018, in take_action
    action(self, namespace, argument_values, option_string)
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/argparse.py", line 1272, in __call__
    subnamespace, arg_strings = parser.parse_known_args(arg_strings, None)
                                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/argparse.py", line 1914, in parse_known_args
    return self._parse_known_args2(args, namespace, intermixed=False)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/argparse.py", line 1943, in _parse_known_args2
    namespace, args = self._parse_known_args(args, namespace, intermixed)
                      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/argparse.py", line 2165, in _parse_known_args
    positionals_end_index = consume_positionals(start_index)
                            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/argparse.py", line 2141, in consume_positionals
    take_action(action, args)
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/argparse.py", line 2018, in take_action
    action(self, namespace, argument_values, option_string)
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/argparse.py", line 1272, in __call__
    subnamespace, arg_strings = parser.parse_known_args(arg_strings, None)
                                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/argparse.py", line 1914, in parse_known_args
    return self._parse_known_args2(args, namespace, intermixed=False)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/argparse.py", line 1945, in _parse_known_args2
    self.error(str(err))
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/argparse.py", line 2650, in error
    self.exit(2, _('%(prog)s: error: %(message)s\n') % args)
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/argparse.py", line 2637, in exit
    _sys.exit(status)
SystemExit: 2

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/ops/tests/test_ops.py", line 463, in test_every_step_with_a_built_pipeline_parses_with_the_real_parser
    self.fail(f"job {job.name}: `engine {' '.join(argv)}` is refused by its parser (exit {exc.code})")
AssertionError: job cut: `engine cut run --new-only` is refused by its parser (exit 2)

----------------------------------------------------------------------
Ran 39 tests in 0.074s

FAILED (failures=1, errors=27)

codex
The sandbox denied writes even under `/tmp`, so I couldn’t complete the test suites. I’m using in-memory fixtures for focused checks. I also confirmed that K1’s `pilot.py status` command creates persistent directories and changes file permissions.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3.12 -B -c 'import sys,json,hashlib,plistlib,importlib.util,copy
from pathlib import Path
from unittest import mock
from types import SimpleNamespace
root=Path.cwd()
sys.path.insert(0,str(root/\"03-pipelines\"))
from verify.ctx import Ctx,Cmd
from ops import state as opstate,jobs as opjobs
def load(name):
    spec=importlib.util.spec_from_file_location(\"review_\"+name,root/\"08-audit/checks\"/(name+\".py\"))
    m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
j=load(\"J1\"); k=load(\"K1\")
base=Path(\"/tmp/inmemory-review\")
files={}
original_read=Path.read_text
original_isfile=Path.is_file
original_exists=Path.exists
for job in j.JOBS:
    rel=f\"02-stack/launchd/com.zs.zab.engine.{job}.plist\"
    d=plistlib.loads((root/rel).read_bytes())
    files[str(root/rel)]=json.dumps(d)
    inst=base/\"home/Library/LaunchAgents\"/f\"com.zs.zab.engine.{job}.plist\"
    installed=copy.deepcopy(d); installed[\"ProgramArguments\"]=[str(root/\"bin/engine\"),\"ops\",\"run\",job]
    files[str(inst)]=json.dumps(installed)
    files[str(base/\"ops\"/(job+\".json\"))]=json.dumps({\"installed_at\":\"2026-11-19T00:00:00Z\",\"watermark\":\"2026-11-16\"})
files[str(base/\"alert.log\")]=\"\"
rows=[
 {\"pipeline\":\"ops\",\"step\":\"week\",\"event\":\"start\",\"run_id\":\"dry\",\"slot_date\":\"2026-11-23\",\"data\":{\"dry_run\":True}},
 {\"pipeline\":\"ops\",\"step\":\"week\",\"event\":\"end\",\"run_id\":\"dry\",\"slot_date\":\"2026-11-23\",\"status\":\"ok\",\"data\":{\"dry_run\":True,\"model_calls\":0}},
 {\"pipeline\":\"ops\",\"step\":\"inbox\",\"event\":\"end\",\"run_id\":\"quiet\",\"status\":\"ok\",\"data\":{\"model_calls\":0,\"steps\":[{\"status\":\"quiet_skip\"}]}},
 {\"pipeline\":\"ops\",\"step\":\"week\",\"event\":\"end\",\"data\":{\"note\":\"alert receipt\",\"alert\":{\"sent\":True,\"detail\":\"posted ts=1.1\",\"line\":f\"[drill] invented | log {base}/alert.log\"}}}]
class JC:
    root=root
    def path(self,rel): return root/rel
    def exists(self,rel): return str(root/rel) in files
    def jsonl(self,rel): return rows
    def sh(self,argv,**kw):
        if argv[0]==\"plutil\":
            return Cmd(argv,0,files.get(argv[-1],\"{}\") if \"-convert\" in argv else \"OK\",0)
        return Cmd(argv,0,\"state = waiting\",0)
    def engine(self,*args,**kw):
        if args[:2]==(\"ops\",\"jobs\"):
            out=[{\"job\":x.name,\"steps\":[\"engine \"+\" \".join(y.argv) for y in x.steps]} for x in opjobs.JOBS]
            return Cmd(list(args),0,json.dumps(out),0)
        if args[:2]==(\"ops\",\"status\"):
            out={\"jobs\":[{\"job\":n,\"loaded\":True,\"plist_lint\":True,\"points_at_this_root\":True,\"last_status\":\"ok\"} for n in j.JOBS]}
            return Cmd(list(args),0,json.dumps(out),0)
        if args[:2]==(\"test\",\"--only\"): return Cmd(list(args),0,\"Ran 39 tests\\nOK\",0)
        return Cmd(list(args),0,\"--help --date --post-card --new-only --due --from --record --post --all\",0)
    def all_of(self,parts):
        return {\"passed\":all(p[1] for p in parts),\"parts\":parts}
def rd(p,*a,**kw): return files[str(p)] if str(p) in files else original_read(p,*a,**kw)
def isf(p): return str(p) in files or original_isfile(p)
def ex(p): return str(p) in files or original_exists(p)
def show(label,res):
    print(label,json.dumps({\"passed\":res[\"passed\"],\"failed_parts\":[p[0] for p in res[\"parts\"] if not p[1]]}))
with mock.patch.object(Path,\"read_text\",rd),mock.patch.object(Path,\"is_file\",isf),mock.patch.object(Path,\"exists\",ex),mock.patch(\"os.path.expanduser\",return_value=str(base/\"home\")),mock.patch.object(opstate,\"state_dir\",return_value=base/\"ops\"):
    show(\"J1 controlled baseline (only a claimed drill, empty log, no Slack call)\",j.run(JC()))
    rows.append({\"pipeline\":\"ops\",\"step\":\"week\",\"event\":\"end\",\"status\":\"ok\",\"slot_date\":\"2026-11-16\",\"data\":{\"complete\":True}})
    show(\"J1 add legitimate prior successful Monday run\",j.run(JC()))
    rows.pop()
    for job in j.JOBS:
        p=str(base/\"home/Library/LaunchAgents\"/f\"com.zs.zab.engine.{job}.plist\")
        d=json.loads(files[p]); d[\"ProgramArguments\"]=[str(root/\"bin/engine\"),\"not-a-command\"]; d.pop(\"StartCalendarInterval\",None); d.pop(\"WatchPaths\",None); d.pop(\"StartInterval\",None); files[p]=json.dumps(d)
    show(\"J1 installed plists have invalid command and no trigger\",j.run(JC()))
    for job in j.JOBS:
        p=str(base/\"ops\"/(job+\".json\")); files[p]=json.dumps({\"installed_at\":True,\"watermark\":\"not-a-slot\"})
    show(\"J1 all persisted slots invalid, last-success times absent\",j.run(JC()))
    for job in j.JOBS:
        p=str(root/f\"02-stack/launchd/com.zs.zab.engine.{job}.plist\")
        d=json.loads(files[p]); c=d.get(\"StartCalendarInterval\")
        if c:
            for entry in c if isinstance(c,list) else [c]: entry[\"Month\"]=2
        files[p]=json.dumps(d)
    show(\"J1 source calendar restricted to February\",j.run(JC()))
k.PILOT=base/\"pilot\"; k.STATE=base/\"pilot-state\"
files[str(k.PILOT/\"package.json\")]=json.dumps({\"license\":\"Apache-2.0\"})
files[str(k.PILOT/\"LICENSE\")]=\"Apache License\"
audit=[{\"event\":\"start\",\"child_pid\":n,\"billing_vars_in_child_env\":[],\"billing_vars_in_parent_env\":[]} for n in range(20)]
audit += [{\"event\":\"end\",\"cap_fired\":True,\"tokens\":101,\"cap\":100,\"child_exit\":-15} for n in range(2)]
files[str(k.STATE/\"claude-audit.jsonl\")]=\"\\n\".join(map(json.dumps,audit))
files[str(k.STATE/\"sink.jsonl\")]=json.dumps({\"delivered\":False,\"args\":{\"to\":\"a@example.invalid\"}})
files[str(k.STATE/\"data/config.json\")]=json.dumps({\"instances\":{\"claude\":{\"enabled\":True}}})
receipts={v:original_read(root/k.R/(v+\".txt\")) for v in k.NAMES.values()}
class KC:
    root=root
    fail_tools=False
    def path(self,r): return root/r
    def text(self,r):
        if r.startswith(k.R+\"/\"): return receipts[Path(r).stem]
        return original_read(root/r)
    def sha(self,r): return hashlib.sha256(self.text(r).encode()).hexdigest()
    def sh(self,argv,**kw):
        if argv[0]==\"git\": return Cmd(argv,0,k.PIN if argv[-1]==\"HEAD\" else \"\",0)
        if argv[0]==\"python3\": return Cmd(argv,1,\"not running\",0)
        if argv[0]==\"lsof\": return Cmd(argv,124 if self.fail_tools else 1,\"\",0,self.fail_tools)
        if argv[0]==\"tailscale\": return Cmd(argv,127 if self.fail_tools else 0,\"cannot run tailscale\" if self.fail_tools else \"\",0)
        if argv[0]==\"grep\": return Cmd(argv,1,\"\",0)
        if argv[0]==\"uv\": return Cmd(argv,0,\"Ran 61 tests\\nOK\",0)
        raise AssertionError(argv)
    def all_of(self,parts): return {\"passed\":all(p[1] for p in parts),\"parts\":parts}
with mock.patch.object(Path,\"read_text\",rd),mock.patch.object(Path,\"is_file\",isf),mock.patch.object(Path,\"exists\",ex),mock.patch.object(k.socket,\"getaddrinfo\",return_value=[(2,1,6,\"\",(\"160.79.104.10\",443))]):
    show(\"K1 controlled baseline (real receipts, b still pending_person)\",k.run(KC()))
    c=KC(); c.fail_tools=True; show(\"K1 lsof timeout and tailscale unavailable\",k.run(c))
    cfg={\"instances\":{\"claude\":{\"enabled\":True,\"config\":{\"cli\":\"/bin/echo\"},\"environment\":{\"ZS_PILOT_TOKEN_CAP\":\"0\",\"ANTHROPIC_API_KEY\":\"dummy\"}}},\"features\":{\"analytics\":True},\"mcpServers\":{\"live\":{\"command\":\"/tmp/live-send\"}}}
    files[str(k.STATE/\"data/config.json\")]=json.dumps(cfg)
    show(\"K1 actual config has no cap, dummy billing key and live MCP server\",k.run(KC()))
    files[str(k.STATE/\"claude-audit.jsonl\")]+=\"\\n\"+'\\''{\"event\":\"start\",\"billing_vars_in_child_env\":[\"ANTHROPIC_API_KEY\"]'\\''
    files[str(k.STATE/\"sink.jsonl\")]+=\"\\n\"+'\\''{\"delivered\":true,\"args\":{\"to\":\"a@real.example\"}'\\''
    show(\"K1 malformed adverse audit and delivery rows discarded\",k.run(KC()))
    with mock.patch.object(k.socket,\"getaddrinfo\",return_value=[(2,1,6,\"\",(\"203.0.113.1\",443))]):
        show(\"K1 historical traffic proof with changed DNS\",k.run(KC()))
    receipts[k.NAMES[\"d\"]]=k.PIN+\"\\nRESULT d: PASS no traffic and no billing key\"
    receipts[k.NAMES[\"g\"]]=k.PIN+\"\\nRESULT g: PASS pilot finished successfully\"
    receipts[k.NAMES[\"b\"]]=k.PIN+\"\\nRESULT b: PASS card reached a physical phone over private route\"
    show(\"K1 replace failure-specific receipts with successful pilot receipts\",k.run(KC()))
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
J1 controlled baseline (only a claimed drill, empty log, no Slack call) {"passed": true, "failed_parts": []}
J1 add legitimate prior successful Monday run {"passed": false, "failed_parts": ["a dry run left the week watermark alone (the watermark is the install baseline, not the dry-run slot's completion)"]}
J1 installed plists have invalid command and no trigger {"passed": true, "failed_parts": []}
J1 all persisted slots invalid, last-success times absent {"passed": true, "failed_parts": []}
J1 source calendar restricted to February {"passed": true, "failed_parts": []}
K1 controlled baseline (real receipts, b still pending_person) {"passed": true, "failed_parts": []}
K1 lsof timeout and tailscale unavailable {"passed": true, "failed_parts": []}
K1 actual config has no cap, dummy billing key and live MCP server {"passed": true, "failed_parts": []}
K1 malformed adverse audit and delivery rows discarded {"passed": true, "failed_parts": []}
K1 historical traffic proof with changed DNS {"passed": false, "failed_parts": ["receipt d: the env half passes (53 children, none with a billing variable) and the traffic half fails; a connection address in the receipt resolves to api.anthropic.com here, so the failure is real"]}
K1 replace failure-specific receipts with successful pilot receipts {"passed": false, "failed_parts": ["receipt d: the env half passes (53 children, none with a billing variable) and the traffic half fails; a connection address in the receipt resolves to api.anthropic.com here, so the failure is real", "receipt g names every failed receipt (d) and its reason, and says the pilot was stopped with the route and port removed", "receipt b records what an agent can show (private tailnet route up, unpaired request 403, a paired-class device read the card) and says in words that delivery to the physical phone is pending a person"]}

mcp: mishmash-jev/jev_evaluate started
mcp: mishmash-jev/jev_evaluate (completed)
codex
The in-memory checks reproduced wrong passes for invalid installed job commands, unsafe pilot configuration, pending phone delivery, and failed shutdown probes. They also reproduced J1’s wrong failure after a successful Monday run. I’m checking the receipt predicates and final hashes now.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3.12 -B -c 'import sys,importlib.util,json,contextlib,io
from pathlib import Path
from unittest import mock
root=Path.cwd(); sys.path.insert(0,str(root/\"03-pipelines\"))
from ops import state,plist,jobs,cli
import datetime
writes=[]
def mkdir(p,*a,**kw): writes.append((\"mkdir\",str(p)))
def chmod(p,*a,**kw): writes.append((\"chmod\",str(p)))
with mock.patch.object(Path,\"mkdir\",mkdir):
    state.state_dir(root)
print(\"J1 state_dir attempted mutations:\",json.dumps(writes))
spec=importlib.util.spec_from_file_location(\"pilot_review\",root/\"02-stack/openmausbot/pilot.py\")
pilot=importlib.util.module_from_spec(spec);spec.loader.exec_module(pilot)
writes=[]
with mock.patch.object(Path,\"mkdir\",mkdir),mock.patch.object(Path,\"chmod\",chmod),mock.patch.object(pilot.os,\"umask\"),mock.patch.object(pilot,\"running_pid\",return_value=None):
    print(\"K1 pilot.main status rc:\",pilot.main([\"status\"]))
print(\"K1 pilot.main status attempted mutations:\",json.dumps(writes))
home=Path(\"/tmp/inmemory-home\")
def read(p,*a,**kw):
    if str(p).startswith(str(home)):
        return plist.plistlib.dumps({\"Label\":p.stem,\"ProgramArguments\":[str(root/\"bin/engine\"),\"not-a-command\"]}).decode()
    raise AssertionError(str(p))
buf=io.StringIO()
with mock.patch.object(cli,\"_root\",return_value=root),mock.patch.object(Path,\"home\",return_value=home),mock.patch.object(Path,\"read_text\",read),mock.patch.object(Path,\"exists\",return_value=True),mock.patch.object(state,\"load\",return_value={\"last_status\":\"ok\",\"watermark\":\"2026-11-16\"}),mock.patch.object(plist,\"loaded\",return_value=(True,\"state = waiting\")),mock.patch.object(plist,\"lint\",return_value=(True,\"OK\")),contextlib.redirect_stdout(buf):
    rc=cli._status_cmd(type(\"Args\",(),{\"jobs\":[]})())
r=json.loads(buf.getvalue())
print(\"Actual ops status with installed invalid commands and no schedules:\",json.dumps({\"rc\":rc,\"jobs\":len(r[\"jobs\"]),\"all_loaded_linted_at_root\":all(j[\"loaded\"] and j[\"plist_lint\"] and j[\"points_at_this_root\"] for j in r[\"jobs\"])}))
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 0ms:
Traceback (most recent call last):
  File "<string>", line 26, in <module>
  File "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine/03-pipelines/ops/cli.py", line 130, in _status_cmd
    if a.json:
       ^^^^^^
AttributeError: 'Args' object has no attribute 'json'
J1 state_dir attempted mutations: [["mkdir", "/Users/zero-suminc./.local/state/zs-agent-business/ops/9ddbc6c6a3"]]
not running
K1 pilot.main status rc: 1
K1 pilot.main status attempted mutations: [["mkdir", "/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot"], ["chmod", "/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot"], ["mkdir", "/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data"], ["chmod", "/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/data"], ["mkdir", "/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/logs"], ["chmod", "/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/logs"], ["chmod", "/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/sink.jsonl"], ["chmod", "/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/claude-audit.jsonl"], ["chmod", "/Users/zero-suminc./.local/state/zs-agent-business/openmausbot-pilot/logs/serve.log"]]

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3.12 -B -c 'import sys,json,contextlib,io,ast,importlib.util
from pathlib import Path
from unittest import mock
root=Path.cwd();sys.path.insert(0,str(root/\"03-pipelines\"))
from ops import state,plist,cli
home=Path(\"/tmp/inmemory-home\")
def read(p,*a,**kw):
    return plist.plistlib.dumps({\"Label\":p.stem,\"ProgramArguments\":[str(root/\"bin/engine\"),\"not-a-command\"]}).decode()
buf=io.StringIO()
with mock.patch.object(cli,\"_root\",return_value=root),mock.patch.object(Path,\"home\",return_value=home),mock.patch.object(Path,\"read_text\",read),mock.patch.object(Path,\"exists\",return_value=True),mock.patch.object(state,\"load\",return_value={\"last_status\":\"ok\",\"watermark\":\"2026-11-16\"}),mock.patch.object(plist,\"loaded\",return_value=(True,\"state = waiting\")),mock.patch.object(plist,\"lint\",return_value=(True,\"OK\")),contextlib.redirect_stdout(buf):
    rc=cli._status_cmd(type(\"Args\",(),{\"jobs\":[],\"json\":True})())
r=json.loads(buf.getvalue());print(\"actual ops status on invalid installed commands/no schedules\",{\"rc\":rc,\"jobs\":len(r[\"jobs\"]),\"all_green\":all(j[\"loaded\"] and j[\"plist_lint\"] and j[\"points_at_this_root\"] for j in r[\"jobs\"])})
path=root/\"08-audit/checks/K1.py\"
tree=ast.parse(path.read_text()); run=next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name==\"run\")
sp=importlib.util.spec_from_file_location(\"k1_review\",path); k=importlib.util.module_from_spec(sp);sp.loader.exec_module(k)
rec={i:(root/k.R/(name+\".txt\")).read_text() for i,name in k.NAMES.items()}
result={i:k.re.search(r\""'^RESULT '"\\\\w: (.*)"'$",t,k.re.M) for i,t in rec.items()}
result={i:((k.re.search(r"''^RESULT '"\\w: (.*)"'$",t,k.re.M) or [None,""])[1]) for i,t in rec.items()}
def evaluate(start,end,extra):
    ns=vars(k).copy(); ns.update(rec=rec,result=result,parts=[]);ns.update(extra)
    nodes=[n for n in run.body if start<=n.lineno<=end]
    exec(compile(ast.Module(body=nodes,type_ignores=[]),str(path),"exec"),ns)
    print(json.dumps({"parts":[{"name":p[0],"passed":bool(p[1])} for p in ns["parts"]]}))
rec["a"]=rec["a"].replace('"'\\''\"triggerSource\": \"schedule\"'\\'','\\''\"triggerSource\": \"manual\"'\\'').replace('\\''\"manual\": false'\\'','\\''\"manual\": true'\\'').replace('\\''\"status\": \"completed\"'\\'','\\''\"status\": \"failed\"'\\'').replace('\\''\"error\": null'\\'','\\''\"error\": \"broken\"'\\'')
rec[\"a\"]+='\\''\\nUnrelated example: {\"triggerSource\": \"schedule\", \"manual\": false, \"status\": \"completed\", \"error\": null}\\n'\\''
print(\"K1 receipt a manual/failed primary run plus unrelated success fields:\");evaluate(56,60,{})
print(\"K1 sink payload differs from receipt approved payload:\");evaluate(68,74,{\"lines_of\":lambda p:[{\"delivered\":False,\"args\":{\"to\":\"different@example.invalid\",\"text\":\"unapproved changed message\"}}]})
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
actual ops status on invalid installed commands/no schedules {'rc': 0, 'jobs': 9, 'all_green': True}
K1 receipt a manual/failed primary run plus unrelated success fields:
{"parts": [{"name": "receipt a: the routine ran with triggerSource schedule, manual false, status completed, error null, within 5 s of its schedule", "passed": true}]}
K1 sink payload differs from receipt approved payload:
{"parts": [{"name": "the inert sink (read here) holds only rows that were not delivered and whose recipient ends in .invalid; each row is a send an Allow card approved", "passed": true}, {"name": "receipt c: 0 sink rows while a card was open and after Deny, exactly 1 after Allow with the approved payload, and the over-limit sends were refused by the sink", "passed": true}]}

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'shasum -a 256 08-audit/checks/J1.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'shasum -a 256 08-audit/checks/K1.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
c1f9ec23995954e052882c08dec29b3c2b4c41edf8f9cf3395369ee9d45e2b1b  08-audit/checks/J1.py

 succeeded in 0ms:
0f0736eb62b590b58412168ad5801b91b15fb2471f83fb76214c08c3d1565e8a  08-audit/checks/K1.py

codex
- BLOCK [08-audit/checks/J1.py:82]: Installed plists are checked only for lint and an executable prefix. Valid plists invoking `engine not-a-command` with all schedule keys removed still pass, including `ops status`. Fix: compare installed and loaded arguments and schedules against the expected job definitions.
- BLOCK [08-audit/checks/J1.py:98]: Arbitrary truthy watermarks such as `"not-a-slot"` pass without valid slot dates or last-success evidence. Fix: parse each job’s persisted slot and reconcile its last-success watermark with completion records.
- BLOCK [08-audit/checks/J1.py:111]: Any successful real Monday run permanently fails the dry-run watermark check, even when the dry run correctly preserved state. Fix: verify the dry run’s before/after watermark independently of legitimate real runs.
- BLOCK [08-audit/checks/J1.py:125]: A fabricated `sent=true`, `posted ts=1.1` receipt pointing to an empty log passes without any Slack message existing. Fix: read back the referenced message and verify its channel, job, slot and log reference.
- WARN [08-audit/checks/J1.py:89]: `opstate.state_dir()` creates directories under the real home directory when state is absent. Fix: derive the state path without calling its directory-creating helper.
- BLOCK [08-audit/checks/K1.py:28]: Malformed audit and sink lines are silently discarded; truncated billing-key or delivered-send records leave the check passing when sufficient clean records remain. Fix: fail on any unreadable or malformed evidence record.
- BLOCK [08-audit/checks/K1.py:59]: A manual, failed routine passes when unrelated text elsewhere contains the expected schedule, completion and null-error fields. Fix: parse one identified routine record and verify its fields and timing against stored execution evidence.
- BLOCK [08-audit/checks/K1.py:73]: A sink row containing a different recipient and message passes because approved-payload equality and Deny behavior are trusted as receipt strings. Fix: correlate approval decisions with sink records and compare the approved payload directly.
- BLOCK [08-audit/checks/K1.py:88]: K1 mandates the historical traffic failure and successful a/c/e receipts, rejecting both a completely successful pilot and an honestly documented failure of another test. Fix: accept each independently verified success or demonstrated failure named in a verified shutdown receipt.
- BLOCK [08-audit/checks/K1.py:89]: Historical traffic evidence fails when current DNS no longer returns the recorded address, despite the receipt containing its contemporaneous resolution. Fix: validate historical connections against contemporaneous DNS evidence rather than requiring today’s addresses to match.
- BLOCK [08-audit/checks/K1.py:100]: An empty-output `lsof` timeout and an unavailable `tailscale` command still satisfy shutdown verification. Fix: require completed probes with explicitly accepted exit statuses before interpreting their output as absence.
- BLOCK [08-audit/checks/K1.py:104]: `PARTIAL` and `pending_person` explicitly pass the phone test, while closure accounting excludes that incomplete test. Fix: return waiting until phone delivery is verified, or require a demonstrated phone-test failure named in the closure.
- BLOCK [08-audit/checks/K1.py:121]: Actual configuration can contain a zero token cap, billing variable and arbitrary MCP server while passing; only enabled engine names are inspected. Fix: validate the actual persisted configuration and applied bot settings against every required restriction.
- WARN [08-audit/checks/K1.py:96]: `pilot.py status` calls `private_dirs()`, creating persistent directories and changing permissions on existing audit, sink and log files. Fix: invoke a status path that performs no initialization or permission changes.

TOKEN 08-audit/checks/J1.py@c1f9ec23995954e0
TOKEN 08-audit/checks/K1.py@0f0736eb62b590b5
VERDICT: FINDINGS
hook: Stop
hook: Stop Completed
tokens used
119,832
- BLOCK [08-audit/checks/J1.py:82]: Installed plists are checked only for lint and an executable prefix. Valid plists invoking `engine not-a-command` with all schedule keys removed still pass, including `ops status`. Fix: compare installed and loaded arguments and schedules against the expected job definitions.
- BLOCK [08-audit/checks/J1.py:98]: Arbitrary truthy watermarks such as `"not-a-slot"` pass without valid slot dates or last-success evidence. Fix: parse each job’s persisted slot and reconcile its last-success watermark with completion records.
- BLOCK [08-audit/checks/J1.py:111]: Any successful real Monday run permanently fails the dry-run watermark check, even when the dry run correctly preserved state. Fix: verify the dry run’s before/after watermark independently of legitimate real runs.
- BLOCK [08-audit/checks/J1.py:125]: A fabricated `sent=true`, `posted ts=1.1` receipt pointing to an empty log passes without any Slack message existing. Fix: read back the referenced message and verify its channel, job, slot and log reference.
- WARN [08-audit/checks/J1.py:89]: `opstate.state_dir()` creates directories under the real home directory when state is absent. Fix: derive the state path without calling its directory-creating helper.
- BLOCK [08-audit/checks/K1.py:28]: Malformed audit and sink lines are silently discarded; truncated billing-key or delivered-send records leave the check passing when sufficient clean records remain. Fix: fail on any unreadable or malformed evidence record.
- BLOCK [08-audit/checks/K1.py:59]: A manual, failed routine passes when unrelated text elsewhere contains the expected schedule, completion and null-error fields. Fix: parse one identified routine record and verify its fields and timing against stored execution evidence.
- BLOCK [08-audit/checks/K1.py:73]: A sink row containing a different recipient and message passes because approved-payload equality and Deny behavior are trusted as receipt strings. Fix: correlate approval decisions with sink records and compare the approved payload directly.
- BLOCK [08-audit/checks/K1.py:88]: K1 mandates the historical traffic failure and successful a/c/e receipts, rejecting both a completely successful pilot and an honestly documented failure of another test. Fix: accept each independently verified success or demonstrated failure named in a verified shutdown receipt.
- BLOCK [08-audit/checks/K1.py:89]: Historical traffic evidence fails when current DNS no longer returns the recorded address, despite the receipt containing its contemporaneous resolution. Fix: validate historical connections against contemporaneous DNS evidence rather than requiring today’s addresses to match.
- BLOCK [08-audit/checks/K1.py:100]: An empty-output `lsof` timeout and an unavailable `tailscale` command still satisfy shutdown verification. Fix: require completed probes with explicitly accepted exit statuses before interpreting their output as absence.
- BLOCK [08-audit/checks/K1.py:104]: `PARTIAL` and `pending_person` explicitly pass the phone test, while closure accounting excludes that incomplete test. Fix: return waiting until phone delivery is verified, or require a demonstrated phone-test failure named in the closure.
- BLOCK [08-audit/checks/K1.py:121]: Actual configuration can contain a zero token cap, billing variable and arbitrary MCP server while passing; only enabled engine names are inspected. Fix: validate the actual persisted configuration and applied bot settings against every required restriction.
- WARN [08-audit/checks/K1.py:96]: `pilot.py status` calls `private_dirs()`, creating persistent directories and changing permissions on existing audit, sink and log files. Fix: invoke a status path that performs no initialization or permission changes.

TOKEN 08-audit/checks/J1.py@c1f9ec23995954e0
TOKEN 08-audit/checks/K1.py@0f0736eb62b590b5
VERDICT: FINDINGS

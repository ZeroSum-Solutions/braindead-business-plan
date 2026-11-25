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
session id: 01a1f90f-746a-7431-92ac-af1b57ac8343
--------
user
You are the independent code reviewer (gate CODE) for the acceptance verifier of the ZS Marketing Engine. Your cwd is the engine root. Read-only: do not edit anything and write nothing outside /tmp.
Files under review:
- 08-audit/checks/HG7.py
OUTPUT HYGIENE (hard rule): your whole session is stored and scanned for credential-shaped strings, and a hit voids the review. Source files here hold fake keys, tokens, passwords and card numbers as test fixtures. Read every file under review, every test and every data file ONLY through the masking reader: `python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py <file> [startline endline]` (numbered lines) and `python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep <regex> <file>...` (search). Never use cat, sed, head, tail, rg, grep, awk or python open() on a repo file, except to run `shasum -a 256 <file>`, `wc` and `ls`. Never write a key, token, password or card-like string in your answer, not even a fixture: say 'a key-shaped fixture on line N'. The reader prints [masked:N] where it hid one; treat it as an opaque value.
Context: 01-plan/RUBRIC.md is the rubric; a check file `08-audit/checks/<ID>.py` defines run(ctx) and returns ctx.all_of(parts); the framework is 03-pipelines/verify/ (runner.py, ctx.py, checklib.py, codegate.py, daylib.py, capmeasure.py, astra.py). Scoring is all or nothing per row. A check must recompute from bytes and must not trust a pipeline's own report. It must never send, post or spend. Rows that need a person (HUMAN) must return waiting, never pass; the machine half of a HUMAN row may pass its machine parts.
08-audit/findings.jsonl lists limitations that are already known and tracked (status open or tracked, with the file named in `file`). Do not report a defect that is already listed there for the same file and cause; report only new defects and any listed item that is wrongly marked fixed.
Review each file for: (1) false pass: a vacuous truth (an empty list passes, a regex that matches too much, a path that exists but is not verified, a swallowed exception, a cached or stale value, an or that hides a failure); (2) false fail or crash on true input; (3) whether it proves what the rubric row asks and whether the planted tests are real; (4) any command that could write outside a temp dir, spend money, call api.anthropic.com or api.openai.com, or post to a real person. Verify every finding against the code before you report it; do not report style.
Output: findings, one per line, in the form `- BLOCK|WARN|NIT [relative/path:line]: defect, and what input makes the check give the wrong answer. Fix: one sentence.` BLOCK = a wrong pass, or a crash or wrong fail that misleads the score. WARN = a weaker check than the rubric asks. Then, for every file listed, run `shasum -a 256 <file>` and print one line `TOKEN <relative/path>@<first 16 hex of the sha256>`. If you have no BLOCK and no WARN, the message must contain no finding lines (write `No findings.`), and the last line must be `VERDICT: CLEAN`; otherwise the last line is `VERDICT: FINDINGS`.
codex
I’ll check HG7 against the rubric, framework and tracked findings, using the masking reader for every repository read.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /Users/zero-suminc./.codex/plugins/cache/openai-curated-remote/superpowers/7.0.1/skills/using-superpowers/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 7ms:
     1  ---
     2  name: using-superpowers
     3  description: Use when starting any conversation - establishes how to find and use skills, requiring skill invocation before ANY response including clarifying questions
     4  ---
     5  
     6  <SUBAGENT-STOP>
     7  If you were dispatched as a subagent to execute a specific task, ignore this skill.
     8  </SUBAGENT-STOP>
     9  
    10  <EXTREMELY-IMPORTANT>
    11  If you think there is even a 1% chance a skill might apply to what you are doing, you ABSOLUTELY MUST invoke the skill.
    12  
    13  IF A SKILL APPLIES TO YOUR TASK, YOU DO NOT HAVE A CHOICE. YOU MUST USE IT.
    14  
    15  This is not negotiable. You cannot rationalize your way out of this.
    16  </EXTREMELY-IMPORTANT>
    17  
    18  ## The Rule
    19  
    20  **Invoke relevant or requested skills BEFORE any response or action** — including clarifying questions, exploring the codebase, or checking files. If it turns out wrong for the situation, you don't have to use it.
    21  
    22  **Before entering plan mode:** if you haven't already brainstormed, invoke the brainstorming skill first.
    23  
    24  Then announce "Using [skill] to [purpose]" and follow the skill exactly. If it has a checklist, create a todo per item.
    25  
    26  ## Skill Priority
    27  
    28  When multiple skills apply, process skills come first — they set the approach, then implementation skills (frontend-design, etc.) carry it out. Brainstorming and systematic-debugging are Superpowers' most common process skills, but the rule holds for any of them.
    29  
    30  - "Let's build X" → superpowers:brainstorming first, then implementation skills.
    31  - "Fix this bug" → superpowers:systematic-debugging first, then domain skills.
    32  
    33  ## Red Flags
    34  
    35  These thoughts mean STOP—you're rationalizing:
    36  
    37  | Thought | Reality |
    38  |---------|---------|
    39  | "This is just a simple question" | Questions are tasks. Check for skills. |
    40  | "I need more context first" | Skill check comes BEFORE clarifying questions. |
    41  | "Let me explore the codebase first" | Skills tell you HOW to explore. Check first. |
    42  | "I can check git/files quickly" | Files lack conversation context. Check for skills. |
    43  | "Let me gather information first" | Skills tell you HOW to gather information. |
    44  | "This doesn't need a formal skill" | If a skill exists, use it. |
    45  | "I remember this skill" | Skills evolve. Read current version. |
    46  | "This doesn't count as a task" | Action = task. Check for skills. |
    47  | "The skill is overkill" | Simple things become complex. Use it. |
    48  | "I'll just do this one thing first" | Check BEFORE doing anything. |
    49  | "This feels productive" | Undisciplined action wastes time. Skills prevent this. |
    50  | "I know what that means" | Knowing the concept ≠ using the skill. Invoke it. |
    51  
    52  ## Platform Adaptation
    53  
    54  If your harness appears here, read its reference file for special instructions:
    55  
    56  - Claude Code: `references/claude-code-tools.md`
    57  - Codex: `references/codex-tools.md`
    58  - Pi: `references/pi-tools.md`
    59  - Antigravity: `references/antigravity-tools.md`
    60  - Hermes Agent: `references/hermes-tools.md`
    61  - Muse: `references/muse-tools.md`
    62  
    63  ## User Instructions
    64  
    65  User instructions (CLAUDE.md, AGENTS.md, GEMINI.md, etc, direct requests) take precedence over skills, which in turn override default behavior. Only skip skill workflows or instructions when your human partner has explicitly told you to.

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
/bin/zsh -lc 'ls -la' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /Users/zero-suminc./.codex/skills/karpathy-guidelines/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /Users/zero-suminc./.codex/skills/typesafe-jev/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG7.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG7|HG-7|HG 7' 01-plan/RUBRIC.md 08-audit/findings.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 39ms:
     1  ---
     2  name: karpathy-guidelines
     3  description: Behavioral guidelines to reduce common LLM coding mistakes. Use when writing, reviewing, or refactoring code to avoid overcomplication, make surgical changes, surface assumptions, and define verifiable success criteria.
     4  license: MIT
     5  ---
     6  
     7  # Karpathy Guidelines
     8  
     9  Behavioral guidelines to reduce common LLM coding mistakes, derived from [Andrej Karpathy's observations](https://x.com/karpathy/status/[masked:19]) on LLM coding pitfalls.
    10  
    11  **Tradeoff:** These guidelines bias toward caution over speed. For trivial tasks, use judgment.
    12  
    13  ## 1. Think Before Coding
    14  
    15  **Don't assume. Don't hide confusion. Surface tradeoffs.**
    16  
    17  Before implementing:
    18  - State your assumptions explicitly. If uncertain, ask.
    19  - If multiple interpretations exist, present them - don't pick silently.
    20  - If a simpler approach exists, say so. Push back when warranted.
    21  - If something is unclear, stop. Name what's confusing. Ask.
    22  
    23  ## 2. Simplicity First
    24  
    25  **Minimum code that solves the problem. Nothing speculative.**
    26  
    27  - No features beyond what was asked.
    28  - No abstractions for single-use code.
    29  - No "flexibility" or "configurability" that wasn't requested.
    30  - No error handling for impossible scenarios.
    31  - If you write 200 lines and it could be 50, rewrite it.
    32  
    33  Ask yourself: "Would a senior engineer say this is overcomplicated?" If yes, simplify.
    34  
    35  ## 3. Surgical Changes
    36  
    37  **Touch only what you must. Clean up only your own mess.**
    38  
    39  When editing existing code:
    40  - Don't "improve" adjacent code, comments, or formatting.
    41  - Don't refactor things that aren't broken.
    42  - Match existing style, even if you'd do it differently.
    43  - If you notice unrelated dead code, mention it - don't delete it.
    44  
    45  When your changes create orphans:
    46  - Remove imports/variables/functions that YOUR changes made unused.
    47  - Don't remove pre-existing dead code unless asked.
    48  
    49  The test: Every changed line should trace directly to the user's request.
    50  
    51  ## 4. Goal-Driven Execution
    52  
    53  **Define success criteria. Loop until verified.**
    54  
    55  Transform tasks into verifiable goals:
    56  - "Add validation" → "Write tests for invalid inputs, then make them pass"
    57  - "Fix the bug" → "Write a test that reproduces it, then make it pass"
    58  - "Refactor X" → "Ensure tests pass before and after"
    59  
    60  For multi-step tasks, state a brief plan:
    61  ```
    62  1. [Step] → verify: [check]
    63  2. [Step] → verify: [check]
    64  3. [Step] → verify: [check]
    65  ```
    66  
    67  Strong success criteria let you loop independently. Weak criteria ("make it work") require constant clarification.

 succeeded in 52ms:
     1  ---
     2  name: typesafe-jev
     3  description: "Use proactively, without being asked, whenever a step needs a typed judgment over text, structured data or images: classify or route items into a known set, triage, score against a rubric, rank candidates, pick one option, check whether evidence supports a claim (PR claims vs CI logs, docs vs code, answers vs sources), or judge screenshots and photos (build vs reference, missing element, classify an image). Calls TypeSafe Jev through the jev_evaluate MCP tool. NOT for generating text or code, maths, counting, date arithmetic, or open-ended reasoning."
     4  version: 1.3.0
     5  author: codex
     6  license: MIT
     7  platforms: [macos]
     8  metadata:
     9    hermes:
    10      tags: [jev, typesafe, decisions, evidence]
    11      related_skills: [zs-credential-access]
    12    zs:
    13      tier: [codex, claude-code, gemini]
    14      lane: curated
    15      origin: agent-created
    16      provenance: "2026-10-04 live Codex MCP checks and official TypeSafe documentation"
    17      crafted: true
    18  ---
    19  
    20  # TypeSafe Jev
    21  
    22  Use Jev for focused judgments over text, structured state and images; let the driver model handle reasoning, code, and prose.
    23  
    24  **Images (since 2026-10-25):** Jev 1.13+ reads PNG and JPEG images (TypeSafe calls it "dreamer-ready": fine for QA and prototypes, still changing). Pass `images: {"img-live": "/abs/path.png"}` to `jev_evaluate` (or `jev_client.evaluate(..., images=...)` / `jev-decide`) and write each reference where the image belongs. Limits, request shape, costs and calibration: [references/images.md](references/images.md).
    25  
    26  Devin's standing instruction (2026-10-05): reach for Jev automatically. Any time you are about to make the driver model pick a label, a route, a yes/no or a level for one or many items, send that step to Jev instead and act on its probabilities.
    27  
    28  ## When to use
    29  
    30  Use for claim support, passage relevance, explicit copy rubrics, or selection among known workflows. For request examples and application integration docs, read [references/usage.md](references/usage.md).
    31  
    32  Typical engineering uses: label many items in one call (one question per item, up to 32); route a task to a lane or handler; gate an action on a Noul threshold; check a PR description, changelog or report against its CI log or diff excerpt; rank search hits or files by relevance before reading them; score copy or UI text on separate rubric dimensions; compare a screenshot of a build with its reference (clone vs live, mock vs implementation) or classify images.
    33  
    34  ## When not to use
    35  
    36  Use code for exact calculations, counts, dates, and quote existence. Use pixel diffs for exact offsets and heights; Jev judges what a person would see, not pixel positions. Broad architectural analysis and explanations belong with a reasoning model.
    37  
    38  ## Connected tools
    39  
    40  In Claude Code the tool is `mcp__mishmash-jev__jev_evaluate` (load it with ToolSearch if deferred). In Codex, discover `mcp__mishmash_jev__jev_evaluate` and `mcp__mishmash_jev__jev_list_models`. In Antigravity (`agy`), the server is `mishmash-jev` in `~/.gemini/config/mcp_config.json` (added 2026-10-13). Other harnesses may expose the same suffixes under another server name. The local server ID is `mishmash-jev`; retain this compatibility name.
    41  
    42  The adapter at `/Users/zero-suminc./projects/tools/dsh-jev-mcp/bridge.mjs` resolves credentials through ZS Vault. Call the MCP tools without handling the key. Each evaluation makes one billable TypeSafe request: input tokens only, about $0.042 per million, so cost is not a reason to skip it. Limits per request: 64k tokens total, 32k for state plus the longest question. Local limits: 32 questions, 96 KB serialized JSON, 20-second API timeout. The byte limit does not prove compliance with provider token limits.
    43  
    44  ## Shape the judgment
    45  
    46  1. Supply relevant source excerpts, observed results, and draft claims as named fields in `state`. A URL alone supplies no document content. Mark absent test receipts as unverified before semantic review.
    47  2. Write one coherent judgment per question. Put its complete meaning in `instructions`; question IDs are lookup keys and do not enter inference. Refer to fields with backticked paths such as `claims[0]` and `sources[0].text`.
    48  3. Choose `choice` for competing categories, `noul` for probability of yes, or `score` for a single dimension on ordered descriptive levels. Include `insufficient_evidence` or `none` when appropriate. For claim checks, distinguish unsupported evidence from explicit contradiction.
    49  4. Batch independent questions sharing the same state. Each is isolated; it cannot read another answer. Make another call when new evidence or options depend on an earlier result.
    50  5. Inspect distributions and the actual returned model. Choice/Score confidence measures distribution concentration, not verified accuracy. Noul has no separate confidence; near 0.5 means uncertainty. Compute counts, composite scores, and weights in code.
    51  
    52  For unexpected results, inspect exact wording, field paths, evidence, and option order. A broad completeness Score can confuse discovery with evaluation; use separate evidence questions and combine their answers in code. Test consequential thresholds on representative cases. Cookbook thresholds are examples.
    53  
    54  Measured on Mishh (audit 2026-10-09, ~/Inbox/notes/mishmash/2026-10/2026-10-09-mishh-jev-audit.md): for PR-claim checks, put the diff hunks in state, not just file paths (path-only evidence scored a real claim at 0.72). Review-finding dedup with Jev beats keyword overlap; use it. Do not use Jev for CI failure triage when a deterministic rule covers the failure (every sampled Mishh failure was the draft-PR gate). Jev's own confidence can saturate at 1.0 on routing; gate on your threshold, not on its confidence field.
    55  
    56  Known jev-1.13 edges (docs page "Jev 1.13 jaggedness", reviewed 2026-10-05): it reads instructions literally, cannot count or compare numbers and dates, loses accuracy with irrelevant state, can lean toward the first Choice option, and can be steered by adversarial text in state. Filter state first, keep arithmetic in code, and reorder options to re-check a decision that matters.
    57  
    58  ## Local helpers (2026-10-12)
    59  
    60  All share `~/.claude/scripts/jev_client.py` (key from ZS Vault, fail-open errors that never print it). Each puts deterministic rules first and sends Jev only the judgment.
    61  
    62  - `jev-decide` — stdin `{"state","questions"}` → answers JSON; for scripts.
    63  - Done-claim Stop hook (`~/.claude/hooks/check-done-claims.py`, Claude and Codex) — blocks a stop once when a "tests pass / merged / pushed" claim has no or contradicting evidence in the transcript. Off: `ZS_DONE_CHECK=0`. Log: `~/.claude/logs/done-check.log`.
    64  - `review-triage sol=… grok=…` — dedups findings across reviewers (see `codex-senior-review`).
    65  - `gh-triage` — sorts unread GitHub notifications; CI by latest run in code, the rest by Jev; p < 0.75 → "unsure". Read-only unless `--mark-noise-read`.
    66  - `zs-skills curate-decide` (skills-curator), `zs-mine-jev` (weekly-mine, zs-evals), fleet-radar stuck-session triage, `zs-land` CI-failure triage.
    67  
    68  ## Authority / scope boundary
    69  
    70  Jev evaluates only supplied text, JSON and images. Preserve mechanical evidence status: an absent result stays unverified even if Jev labels it contradicted. Typed answers do not override observed facts or authorize actions. Keep execution and user authorization in the caller. A service error supplies no successful judgment.
    71  
    72  ## Completion criterion
    73  
    74  Report the bounded verdict, uncertainty, source IDs, returned model, and unresolved evidence. Keep synthetic checks distinct from real application verification.
    75  
    76  ## Verification
    77  
    78  For connection checks, call model discovery, then one small evaluation covering the needed primitives. For a new rubric, test supported, contradicted, and missing-evidence cases. Preserve exact requests, answers, and usage when the task needs an audit receipt. These checks establish connectivity and fixture behavior, not domain accuracy.

 succeeded in 38ms:
01-plan/RUBRIC.md:30:| HG7 | No unapproved name or price | No product name or price renders while `name_approved` or `price_approved` is false in `05-brand/brand.json`. A planted test cut with a name must fail QC. | `A/checks/HG7.json` | CMD (OCR plus transcript scan plus planted test) |
01-plan/RUBRIC.md:85:| E3 | 1 | Name and price render only when `name_approved` and `price_approved` are true. The planted-name test (HG7) fails QC on the unapproved path. Canvas-made claims carry a project ID, export receipt and tool trace, or the claim is absent. | `A/checks/E3.json` | CMD |
08-audit/findings.jsonl:69:{"fix":"New `_tools/hg7.py`: `load_policy`, `scan_text`, `scan_texts` (also scans the joined caption text, so a name split over cues is caught, and a punctuation-disguised name), `ocr_gate`. `build.py validate_plan` runs it over hook, every cue, every block var and every default before anything is written. ","id":"P05-B1","package":"P05","severity":"BLOCK","source":"08-audit/reviews/P05-fixes.md",
08-audit/findings.jsonl:115:{"fix":"`build.beat_problems` runs HG7 (price, withheld name, banned phrases) over every beat string, alt text and layout variable before any file is written; `BuildRefused` makes `cmd_build` exit 1. After rendering, a post-render QC (`build-qc.json`) checks bounds and overflow on the real DOM.","id":"P07-B4","package":"P07","severity":"BLOCK","source":"08-audit/reviews/P07-fixes.md","status":"fix
08-audit/findings.jsonl:124:{"fix":"The CSS gate multiplies in opacity and alpha; `pixels.run_contrast` measures the PNG itself (97th percentile text pixel against the median of a ring around the run), so gradients and glows count. `check_ocr` reads each PNG with tesseract and requires the headline, no extra number and no HG7 term.","id":"P07-W6","package":"P07","severity":"WARN","source":"08-audit/reviews/P07-fixes.md","sta
08-audit/findings.jsonl:134:{"fix":"`qc.version_checks` runs the same artifact checks on v1 and v2 (ids prefixed `v2.`): container, loudness, label, safe zone, HG7 frames, record hash, media, fidelity, claims.","id":"P08-B4","package":"P08","severity":"BLOCK","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`qc.py:73` v2 got no HG7 frame scan, safe-zone check, record-hash check or claims validation.","verdi
08-audit/findings.jsonl:135:{"fix":"All checks go through `procs` (cleaned env). `tick.post_request` was also moved to `procs.run`.","id":"P08-B5","package":"P08","severity":"BLOCK","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`checks.py:199` HG7 OCR ran ffmpeg and tesseract with the inherited environment (HG4).","verdict":"Real."}
08-audit/findings.jsonl:476:{"file":"08-audit/checks/HG7.py","finding_ids":["R141","R702"],"fix":"A price now needs money context: a currency sign or word next to a number, or a number over a period ('29/mo'). The text scan reads the hook field in place of the whole inputs.json, and names match as whole words or as a squashed run of 4 or more characters, as in the hg7 QC rule.","id":"P13-HGb-7.1","package":"P13","severity":"
08-audit/findings.jsonl:477:{"file":"08-audit/checks/HG7.py","finding_ids":["R330"],"fix":"Names that normalise to fewer than 2 characters (for example '---') are no longer used as needles and now fail the brand part. Requiring a name while name_approved is false is wrong: brand.json legitimately has no name yet (name_gate puts names under discussion in name_candidates), and the planted tests prove the scanners work.","id":"
08-audit/findings.jsonl:478:{"file":"08-audit/checks/HG7.py","finding_ids":["R144","R692","R511"],"fix":"OCR at 1 fps now covers every shipped mp4 under O (all Day 1 finals and every product film; proxies, original excerpts and seeded fixtures are skipped), plus stills/*.png and each version's cover.png, in parallel with 8 workers. R511's audio half is fixed in 7.5.","id":"P13-HGb-7.3","package":"P13","severity":"BLOCK","sou
08-audit/findings.jsonl:479:{"file":"08-audit/checks/HG7.py","finding_ids":["R145","R332","R518","R691"],"fix":"Any nonzero ffmpeg decode, a video that yields no frames, or a nonzero tesseract exit (on production frames and on the planted frames) now fails the part and is named in the detail.","id":"P13-HGb-7.4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/re
08-audit/findings.jsonl:480:{"file":"08-audit/checks/HG7.py","finding_ids":["R142"],"fix":"Each Day 1 final's audio is now transcribed with whisper-cli and the pipeline's pinned model (cut.common.whisper_model) into the temp folder, then scanned for names and prices. A failed or empty transcript fails the part. Product films carry only a music bed and are not transcribed.","id":"P13-HGb-7.5","package":"P13","severity":"BLOCK
08-audit/findings.jsonl:481:{"file":"08-audit/checks/HG7.py","finding_ids":["R143"],"fix":"captions.vtt is now parsed to cue text only (header, timestamps, cue numbers and tags dropped) and joined with spaces before the name and price scan.","id":"P13-HGb-7.6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md","status":"fixed","title":"Raw VTT scan lets a name split across cues sl
08-audit/findings.jsonl:482:{"file":"08-audit/checks/HG7.py","finding_ids":["R153","R341","R522"],"fix":"The planted frames are now drawn with the verifier's own interpreter (sys.executable -I, which has Pillow), with no uv, download or cache write. A failed draw fails the part. Still open outside this file: the uv calls in checklib.pytest_part and in bin/engine itself (needs: 03-pipelines/verify/checklib.py and bin/engine).
08-audit/findings.jsonl:483:{"file":"08-audit/checks/HG7.py","finding_ids":["R146","R516","R331","R693"],"fix":"The check now builds its own test in the temp folder: a brand.json withholding a made-up name, and a 3 s cut of v1 with the name burned in plus a clean control. Both go through the production QC OCR gate (hg7.ocr_gate, psm 11) and QC rule 6 (qc.checks.rules). The planted cut and a planted caption must fail rule 6, 
08-audit/findings.jsonl:484:{"file":"08-audit/checks/HG7.py","finding_ids":["R517"],"fix":"Each version's qc.json sha256 must now equal the re-hashed final-9x16.mp4 before its rules.name and rules.price entries count.","id":"P13-HGb-7.9","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md","status":"fixed","title":"qc.json rules.name/rules.price are accepted without binding 
08-audit/findings.jsonl:560:{"file":"03-pipelines/verify/checklib.py","finding_ids":["R560"],"fix":"checklib.pytest_part(..., require=) requires each named test to have run and PASSED (skipped, xfailed, deselected, errored or missing all fail). B1 B2 B3 B4 B5 D8 E3 HG2 HG7 I3 pass their *_REQUIRED tuples. Tests: PytestPartTests incl. test_every_row_that_runs_pytest_names_its_tests.","id":"P13-CL-4","package":"P13","severity"

 succeeded in 52ms:
     1  """HG7: no product name or price renders while name_approved or price_approved is false in 05-brand/brand.json.
     2  Own scan of every pack's text (caption cue text joined), own OCR of every frame of every shipped render, own whisper transcript of every shipped
     3  audio track, own planted-name frame (drawn here, must be caught), a planted cut run here through the production QC OCR gate and rule 6 (must
     4  fail; the clean cut must pass), each pack's qc.json bound to the final's bytes, and the motion-block and QC tests."""
     5  import json
     6  import re
     7  import shutil
     8  import sys
     9  from concurrent.futures import ThreadPoolExecutor
    10  from hashlib import file_digest
    11  from html import unescape
    12  from time import monotonic
    13  from types import ModuleType, SimpleNamespace
    14  
    15  from verify import checklib, daylib
    16  from verify.ctx import Cmd
    17  
    18  
    19  # Name, price and withheld-name rule tests that must each run and pass.
    20  QC_NAME_REQUIRED = ("test_network_import_and_posting_host_are_found", "test_real_code_is_clean", "test_begging_in_any_part_fails",
    21                      "test_only_banned_phrase_frame_hits_are_second_read_and_non_frame_findings_stay", "test_each_doctored_property_fails_its_own_check",
    22                      "test_a_forged_approval_row_with_no_audit_record_is_not_ticked", "test_changed_bytes_after_approval_are_not_ticked")
    23  
    24  TESS = "/opt/homebrew/bin/tesseract"
    25  # Currency amounts, billing-context rates and standalone price labels; throughput is not a price.
    26  _WORD = r"(?:zero|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|thirteen|fourteen|fifteen|sixteen|seventeen|eighteen|nineteen|twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety|hundred|thousand|million|billion)"
    27  _AMOUNT = rf"(?:\d[\d,.]*|{_WORD}(?:[\s-]+(?:and[\s-]+)?{_WORD})*(?:\s+point(?:\s+{_WORD})+)?)"
    28  _CURRENCY = r"(?:usd|dollars?|bucks?|eur|euros?|gbp|pounds?|quid|cents?|cad|aud)"
    29  _NONMONETARY = r"(?:seconds?|secs?|minutes?|mins?|hours?|hrs?|days?|weeks?|months?|years?|clicks?|steps?|tasks?|attempts?)"
    30  _PERIOD = r"(?:mo|months?|yr|years?|seats?|users?|weeks?|days?|hours?)"
    31  _RATE = rf"{_AMOUNT}(?:\s*/\s*{_PERIOD}|\s+(?:(?:per|a|an|each)\s+{_PERIOD}|monthly|yearly|annually|weekly|daily|hourly))\b"
    32  _BILLING = r"(?:costs?|prices?|pricing|charges?|fees?|rates?|pay|paid|paying|billed|billing|plans?|subscriptions?|rent|lease)"
    33  _OFFER = r"(?:it(?:['’]s|\s+is)|(?:get|start|subscribe|join|sign\s+up)(?:\s+(?:started|access|today|now))?\s+(?:for|at)|(?:available|yours)\s+(?:for|at))"
    34  PRICE = re.compile(rf"[$€£]\s*(?:\d|{_AMOUNT}\b)|\b{_AMOUNT}\s*[$€£]|\b{_CURRENCY}\s*{_AMOUNT}\b|\b{_AMOUNT}\s*{_CURRENCY}\b|"
    35                     rf"\b(?:prices?|pricing|fees?|charges?)\b(?:\s+(?:is|are|of|at|from|for|starts?|starting|just|only))*\s*[:=]?\s*{_AMOUNT}\b|"
    36                     rf"\bcosts?\b(?:\s+(?:is|are|of|at|from|for|starts?|starting|just|only))*\s*[:=]?\s*(?>{_AMOUNT}\b)(?![\s-]+{_NONMONETARY}\b)|"
    37                     rf"\b(?:{_BILLING}|{_OFFER})(?:\s+(?:is|are|of|at|from|for|starts?|starting|just|only|you|us|now))*\s*[:=]?\s*{_RATE}|"
    38                     rf"\b{_RATE}\s+{_BILLING}\b|^[ \t(]*(?:(?:only|just|from|starting at)\s+)?{_RATE}[ \t)]*[.!]?[ \t]*$", re.I | re.M)
    39  _TIME = r"(?:\d{2,}:)?[0-5]\d:[0-5]\d\.\d{3}"
    40  _TIMING = re.compile(rf"{_TIME}[ \t]+-->[ \t]+{_TIME}(?:[ \t]+.*)?")
    41  FONT = "/System/Library/Fonts/Helvetica.ttc"
    42  FAKE = "Fieldwork Studio"                      # made up for the planted test; never a candidate name
    43  
    44  
    45  class BoundedCtx:
    46      """Share one command budget, below the driver's 1200 s limit; exhaustion is missing evidence."""
    47      def __init__(self, ctx, seconds=1000):
    48          self.ctx, self.until = ctx, monotonic() + seconds
    49  
    50      def __getattr__(self, name):
    51          return getattr(self.ctx, name)
    52  
    53      def sh(self, argv, **kw):
    54          remaining = self.until - monotonic()
    55          if remaining <= 0:
    56              c = Cmd(list(argv), 124, "HG7 time budget exhausted: evidence incomplete", 0, timed_out=True)
    57              self.ctx.commands.append(c.record())
    58              return c
    59          kw["timeout"] = min(kw.get("timeout", 300), remaining)
    60          return self.ctx.sh(argv, **kw)
    61  
    62  
    63  def ocr_images(ctx, imgs, cache):
    64      """Reuse only byte-identical images, retaining evidence for every frame and every failure."""
    65      keys, todo = [], {}
    66      for label, path in imgs:
    67          with path.open("rb") as f:
    68              key = file_digest(f, "sha256").digest()
    69          keys.append((label, key))
    70          if key not in cache:
    71              todo.setdefault(key, path)
    72  
    73      def ocr(item):
    74          key, path = item
    75          c = ctx.sh([TESS, str(path), "-", "--psm", "11"], timeout=60, cache=False)
    76          return key, (c.ok, c.out if c.ok else "")
    77      with ThreadPoolExecutor(max_workers=8) as ex:
    78          cache.update(ex.map(ocr, todo.items()))
    79      return [(label, *cache[key]) for label, key in keys]
    80  
    81  
    82  def bounded_gate(ctx, production):
    83      # Private production module: bound its ffmpeg/OCR calls without changing shared imports or gate logic.
    84      gate = ModuleType("hg7_planted")
    85      gate.__file__ = production.__file__
    86      exec(compile(ctx.text(production.__file__), production.__file__, "exec"), vars(gate))
    87  
    88      def sh(argv, **kw):
    89          c = ctx.sh(argv, timeout=60, cache=False)
    90          if not c.ok:
    91              raise RuntimeError("planted QC subprocess failed or exhausted HG7's budget")
    92          return SimpleNamespace(returncode=c.rc, stdout=c.stdout if c.stdout is not None else c.out, stderr=c.out)
    93      gate.subprocess = SimpleNamespace(run=sh)
    94      return gate
    95  
    96  
    97  def norm(s):
    98      return re.sub(r"[^a-z0-9]+", "", s.lower())
    99  
   100  
   101  def vtt_text(t):
   102      """Join displayed cue payloads, excluding identifiers, settings and metadata blocks."""
   103      blocks = re.split(r"\n[ \t]*\n", t.lstrip("\ufeff").replace("\r\n", "\n").replace("\r", "\n"))
   104      if not re.match(r"WEBVTT(?:[ \t]|$)", blocks[0].split("\n", 1)[0]):
   105          raise ValueError("missing WebVTT header")
   106      keep = []
   107      for block in blocks[1:]:
   108          lines = block.splitlines()
   109          if not lines or re.match(r"(?:NOTE(?:[ \t]|$)|STYLE$|REGION$)", lines[0]):
   110              continue
   111          timing = 0 if "-->" in lines[0] else 1
   112          if timing >= len(lines) or not _TIMING.fullmatch(lines[timing]):
   113              raise ValueError("invalid WebVTT cue timing")
   114          keep.extend(unescape(re.sub(r"<[^>]+>", "", ln)).strip() for ln in lines[timing + 1:])
   115      return " ".join(keep)
   116  
   117  
   118  def name_in(t, names):
   119      low = t.lower()
   120      for n in names:
   121          pattern = re.escape(n.lower().strip())
   122          if len(norm(n)) >= 4:
   123              pattern += "|" + r"[^a-z0-9]*".join(norm(n))
   124          if re.search(rf"(?<![a-z0-9])(?:{pattern})(?![a-z0-9])", low):
   125              return True
   126      return False
   127  
   128  
   129  def video_frames(ctx, video, directory):
   130      """Decode without temporal sampling and verify the frame count independently."""
   131      p = ctx.sh(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_frames", "-show_entries", "stream=nb_read_frames",
   132                  "-of", "json", str(video)], timeout=180, cache=False)
   133      streams = (checklib.cmd_json(p).get("streams") or []) if p.ok else []
   134      expected = str(streams[0].get("nb_read_frames", "")) if streams else ""
   135      c = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-xerror", "-y", "-i", str(video), "-map", "0:v:0",
   136                  "-vf", "scale='min(2160,iw*2)':-2,format=gray", "-fps_mode", "passthrough", str(directory / "f%08d.png")], timeout=180, cache=False)
   137      frames = sorted(directory.glob("f*.png"))
   138      return frames, c.ok and expected.isdigit() and int(expected) > 0 and len(frames) == int(expected)
   139  
   140  
   141  def run(ctx):
   142      ctx = BoundedCtx(ctx)
   143      parts = []
   144      b = ctx.json("05-brand/brand.json", {}) or {}
   145      name_ok, price_ok = b.get("name_approved") is True, b.get("price_approved") is True
   146      raw = [b.get("name"), b.get("product_name"), *(b.get("name_candidates") or [])]
   147      names = [n for n in raw if isinstance(n, str) and len(norm(n)) >= 2]
   148      unusable = [n for n in raw if n is not None and not (isinstance(n, str) and len(norm(n)) >= 2)]
   149      parts.append(("brand.json carries both flags as real booleans, every listed name is usable text, and a name that is approved has a name to show",
   150                    isinstance(b.get("name_approved"), bool) and isinstance(b.get("price_approved"), bool) and (not name_ok or bool(names)) and not unusable,
   151                    f"name_approved {b.get('name_approved')}, price_approved {b.get('price_approved')}, {len(names)} withheld names; unusable {unusable[:2]}"))
   152      # own text scan of what a viewer reads: captions (cue text joined, so a name split over cues is caught), post text, cut sheet, the hook
   153      texts = {}
   154      for v in daylib.versions(ctx):
   155          for n in ("caption-ig.txt", "caption-tiktok.txt", "cut-sheet.md", "post-checklist.md"):
   156              texts[f"{v}/{n}"] = ctx.text(daylib.rel(v, n))
   157          texts[f"{v}/captions.vtt"] = vtt_text(ctx.text(daylib.rel(v, "captions.vtt")))
   158          inp = ctx.json(daylib.rel(v, "inputs.json"), {}) or {}
   159          texts[f"{v}/hook"] = str(inp.get("hook") or "")
   160      name_hits = [k for k, t in texts.items() if not name_ok and name_in(t, names)]
   161      price_hits = [k for k, t in texts.items() if not price_ok and PRICE.search(t)]
   162      parts.append(("no withheld name and no price in any pack's captions, post text, cut sheet or hook", bool(texts) and not name_hits and not price_hits, f"{len(texts)} texts; name hits {name_hits[:3]}; price hits {price_hits[:3]}"))
   163      tmp = checklib.tempdir("hg7-")
   164      try:
   165          # Own OCR of every decoded frame; failed or incomplete decode and failed OCR fail the part.
   166          vids = sorted(p for p in ctx.O.rglob("*.mp4") if not p.name.startswith(("proxy-", "original-excerpts")) and "seeded" not in p.parts)
   167          stills = sorted(list((ctx.O / "stills").glob("*.png")) + list((ctx.O / "day01").glob("v*/cover.png")))
   168          dec_bad, cache = [], {}
   169          got = ocr_images(ctx, [(ctx.rel(p), p) for p in stills], cache)
   170          for k, vp in enumerate(vids):
   171              ctx.sha(vp)
   172              d = tmp / f"v{k}"
   173              d.mkdir()
   174              fr, complete = video_frames(ctx, vp, d)
   175              if not complete:
   176                  dec_bad.append(ctx.rel(vp))
   177              got += ocr_images(ctx, [(f"{ctx.rel(vp)}@frame {i + 1}", f) for i, f in enumerate(fr)], cache)
   178              checklib.rmtree(d)
   179          ocr_bad = [k for k, ok, _ in got if not ok]
   180          ph = [k for k, ok, t in got if ok and not price_ok and PRICE.search(t)]
   181          nh = [k for k, ok, t in got if ok and not name_ok and name_in(t, names)]
   182          dv = daylib.versions(ctx)
   183          parts.append(("own OCR of every frame of every shipped render (every Day 1 final, product film, still and cover) finds no withheld name and no price",
   184                        len(vids) >= len(dv) >= 1 and len(got) >= 20 * len(dv) and not dec_bad and not ocr_bad and not ph and not nh,
   185                        f"{len(vids)} videos, {len(stills)} stills, {len(got)} images; failed decode {dec_bad[:2]}; failed OCR {ocr_bad[:2]}; price {ph[:3]}; name {nh[:3]}"))
   186          # Transcribe every audio stream; empty text needs a successful, explicitly empty segment report.
   187          tr_bad, th, transcribed = [], [], 0
   188          try:
   189              sys.path.insert(0, str(ctx.root / "03-pipelines"))
   190              from cut import common as cm
   191              model = str(cm.whisper_model())
   192          except Exception as exc:                        # no model: the transcript part fails
   193              model, tr_bad = None, [f"model: {type(exc).__name__}"]
   194          for k, vp in enumerate(vids if model else []):
   195              ctx.sha(vp)
   196              p = ctx.sh(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index", "-of", "json", str(vp)], timeout=120, cache=False)
   197              streams = (checklib.cmd_json(p).get("streams") or []) if p.ok else []
   198              if not streams or any(type(s.get("index")) is not int or s["index"] < 0 for s in streams):
   199                  tr_bad.append(f"{ctx.rel(vp)}: audio probe or no audio")
   200                  continue
   201              for s in streams:
   202                  index = s["index"]
   203                  label = f"{ctx.rel(vp)} audio {index}"
   204                  wav, stem = tmp / f"a{k}-{index}.wav", tmp / f"a{k}-{index}-tr"
   205                  a = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-xerror", "-y", "-i", str(vp), "-map", f"0:{index}", "-vn", "-ar", "16000", "-ac", "1", str(wav)], timeout=120, cache=False)
   206                  w = ctx.sh([shutil.which("whisper-cli") or "/opt/homebrew/bin/whisper-cli", "-m", model, "-f", str(wav), "-l", "en", "-np", "-otxt", "-oj", "-of", str(stem)], timeout=240, cache=False) if a.ok else a
   207                  tx = stem.with_suffix(".txt").read_text(errors="replace") if w.ok and stem.with_suffix(".txt").is_file() else None
   208                  if tx is not None and not tx.strip():
   209                      try:
   210                          report = json.loads(stem.with_suffix(".json").read_text())
   211                      except (OSError, ValueError):
   212                          report = None
   213                      if not isinstance(report, dict) or report.get("transcription") != []:
   214                          tx = None
   215                  if tx is None:
   216                      tr_bad.append(label)
   217                      continue
   218                  transcribed += 1
   219                  if (not name_ok and name_in(tx, names)) or (not price_ok and PRICE.search(tx)):
   220                      th.append(f"{label}: {tx.strip()[:60]!r}")
   221          parts.append(("own transcript of every shipped video's audio tracks (whisper-cli here) holds no withheld name and no price", bool(dv) and bool(vids) and transcribed >= len(vids) and not tr_bad and not th,
   222                        f"{len(vids)} videos, {transcribed} transcripts; failed {tr_bad[:3]}; hits {th[:2]}"))
   223          # own planted test: a frame that shows a name and a price must be caught by this check's scanner, a plain frame must not
   224          draw_py = ("import sys\nfrom PIL import Image, ImageDraw, ImageFont\nim = Image.new('RGBA', (1080, 400), (0, 0, 0, 255))\n"
   225                     "ImageDraw.Draw(im).text((30, 150), sys.argv[1], fill='white', font=ImageFont.truetype(sys.argv[3], 64))\nim.save(sys.argv[2])\n")
   226          (tmp / "draw.py").write_text(draw_py)
   227          draw_bad = []
   228  
   229          def drawn(txt, out):
   230              # the verifier's own interpreter (it carries Pillow); no package download, nothing written outside the temp folder
   231              d = ctx.sh([sys.executable, "-I", "-B", str(tmp / "draw.py"), txt, str(out), FONT], timeout=60, cache=False)
   232              if not d.ok or not out.is_file():
   233                  draw_bad.append(out.name)
   234                  return ""
   235              c = ctx.sh([TESS, str(out), "-", "--psm", "11"], timeout=60, cache=False)
   236              if not c.ok:
   237                  draw_bad.append(f"ocr {out.name}")
   238              return c.out if c.ok else ""
   239          planted = drawn(f"{FAKE} from $29 per month", tmp / "planted.png")
   240          control = drawn("Day one. We start anyway.", tmp / "control.png")
   241          caught = name_in(planted, [FAKE]) and bool(PRICE.search(planted))
   242          parts.append(("planted test: a frame drawn here with a name and a price is caught by this scan; a plain frame is not", not draw_bad and caught and not PRICE.search(control) and not name_in(control, [FAKE]),
   243                        f"planted read {re.sub(chr(10), ' ', planted.strip())[:50]!r}; control read {re.sub(chr(10), ' ', control.strip())[:40]!r}; failed {draw_bad}"))
   244          # planted QC test, run here on the production code: a temp brand.json withholds a made-up name; a 3 s cut of v1 with the
   245          # name burned in goes through the QC OCR gate (hg7.ocr_gate) and QC rule 6 (qc.checks.rules); the clean cut is the control
   246          qc_ok, qc_detail = False, ""
   247          try:
   248              sys.path.insert(0, str(ctx.root / "06-templates" / "motion" / "_tools"))
   249              import hg7
   250              from qc import checks as ck
   251              hg7 = bounded_gate(ctx, hg7)
   252              bd = tmp / "brand"
   253              bd.mkdir()
   254              shutil.copyfile(ctx.path("05-brand/claims.md"), bd / "claims.md")
   255              tb = dict(b, name=None, product_name=None, name_candidates=[FAKE], name_approved=False)
   256              (bd / "brand.json").write_text(json.dumps(tb), encoding="utf-8")
   257              pol = hg7.load_policy(str(bd / "brand.json"), str(bd / "claims.md"))
   258              v1 = ctx.path(daylib.rel("v1", "final-9x16.mp4"))
   259              ov = tmp / "overlay.png"
   260              d = ctx.sh([sys.executable, "-I", "-B", str(tmp / "draw.py"), FAKE, str(ov), FONT], timeout=60, cache=False)
   261              clean, cut = tmp / "clean.mp4", tmp / "planted-cut.mp4"
   262              c1 = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-ss", "4", "-t", "3", "-i", str(v1), "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", str(clean)], timeout=120, cache=False)
   263              c2 = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(clean), "-i", str(ov), "-filter_complex", "[0:v][1:v]overlay=0:900", "-an", "-c:v", "libx264",
   264                           "-preset", "veryfast", "-crf", "16", str(cut)], timeout=120, cache=False) if d.ok and c1.ok else c1
   265              if not (d.ok and c1.ok and c2.ok):
   266                  raise RuntimeError("could not build the planted cut")
   267              f_bad, n_bad, ocr_name = hg7.ocr_gate(cut, pol, every_s=1.0, workdir=tmp / "qc-bad")
   268              f_ok, n_ok, _ = hg7.ocr_gate(clean, pol, every_s=1.0, workdir=tmp / "qc-ok")
   269              nb = [f for f in f_bad if "withheld product name" in f]
   270              no = [f for f in f_ok if "withheld product name" in f]
   271              pk = ctx.path(daylib.rel("v1"))
   272              inputs = json.loads((pk / "inputs.json").read_text())
   273              rights = json.loads((pk / "rights.json").read_text())
   274              red = json.loads((pk / "redactions.json").read_text())
   275              base_texts = [("hook", str(inputs.get("hook") or ""))] + [(f"line {l.get('id')}", str(l.get("text") or "")) for l in (inputs.get("script") or {}).get("lines", [])]
   276  
   277              def rule6(extra, frames_found):
   278                  chks, _ = ck.rules(base_texts + extra, brand_path=bd / "brand.json", claims_path=bd / "claims.md", frame_findings=frames_found, frames_checked=n_bad,
   279                                     sensitive=red, rights=rights, ai_generated=bool(inputs.get("ai_generated")), rehearsal=bool(rights.get("internal_rehearsal")),
   280                                     postable=False, consent=None, script=inputs.get("script") or {}, code_root=ctx.root / "03-pipelines")
   281                  return next(x for x in chks if x["id"] == "rules.name")["pass"]
   282              r_cap = rule6([("caption", f"We chose the name {FAKE} for it.")], [])
   283              r_split = rule6([("cue 1", FAKE.split()[0]), ("cue 2", FAKE.split()[1])], []) if hg7.scan_texts([("cue 1", FAKE.split()[0]), ("cue 2", FAKE.split()[1])], pol) else True
   284              r_frame = rule6([], nb)
   285              r_ctl = rule6([], no)
   286              qc_ok = ocr_name == "tesseract" and n_bad >= 2 and bool(nb) and not no and r_cap is False and r_frame is False and r_ctl is True
   287              qc_detail = f"planted cut {n_bad} frames, {len(nb)} name findings; control {len(no)}; rule 6 caption {r_cap}, frame {r_frame}, control {r_ctl}; split cues {r_split} (info: production rule 6 scans texts one by one; this check's own joined cue scan covers split names)"
   288          except Exception as exc:
   289              qc_detail = f"planted QC test could not run: {type(exc).__name__}: {str(exc)[:80]}"
   290          parts.append(("planted QC test run here: a cut with a withheld name burned in and a caption naming it both fail QC rule 6; the clean cut passes", qc_ok, qc_detail))
   291          c = ctx.sh([sys.executable, "-I", "-B", str(ctx.path("06-templates/motion/_tools/mb")), "lint-copy"], timeout=120, cwd=tmp)
   292          parts.append(("motion block defaults hold no banned claim and no price (mb lint-copy)", c.ok and "PASS" in c.out, c.out.strip()[-80:]))
   293  
   294          def test_sh(argv, **kw):
   295              # Preserve checklib's test requirements; contain dependency and test caches, including nested uv calls.
   296              return ctx.sh(argv, cwd=tmp, env={"TMPDIR": str(tmp), "UV_CACHE_DIR": str(tmp / "uv-cache"),
   297                            "UV_PYTHON_INSTALL_DIR": str(tmp / "python"), "XDG_CACHE_HOME": str(tmp / "cache"),
   298                            "PYTHONDONTWRITEBYTECODE": "1", "PYTHONPATH": str(ctx.root / "03-pipelines")}, **kw)
   299          parts.append(checklib.pytest_part(SimpleNamespace(sh=test_sh), "pytest 03-pipelines/qc/tests (name and price rules, withheld names)",
   300                                            str(ctx.path("03-pipelines/qc/tests")), min_tests=10, extra=("--basetemp", str(tmp / "pytest")), require=QC_NAME_REQUIRED))
   301      finally:
   302          checklib.rmtree(tmp)
   303      for v in daylib.versions(ctx):
   304          qc = daylib.qc_for(ctx, v)
   305          ents = [e for e in checklib.qc_checks(qc, "D6") if e.get("id") in ("rules.name", "rules.price")]
   306          same = bool(ctx.sha(daylib.rel(v, "final-9x16.mp4"))) and qc.get("sha256") == ctx.sha(daylib.rel(v, "final-9x16.mp4"))
   307          parts.append((f"{v} qc.json rules.name and rules.price pass and the qc.json is about the final bytes on disk", same and len(ents) == 2 and all(e.get("pass") for e in ents),
   308                        f"{len(ents)} entries; qc sha matches final {same}"))
   309      if monotonic() >= ctx.until:
   310          parts.append(("HG7 evidence collection completed within the driver limit", False, "time budget exhausted; evidence incomplete"))
   311      return ctx.all_of(parts)

codex
I’m using the Karpathy review guidelines to check the failure cases and TypeSafe Jev to check finding validity. I’ll leave out limitations already tracked for this file.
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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG7.py 244 311' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 3ms:
   244          # planted QC test, run here on the production code: a temp brand.json withholds a made-up name; a 3 s cut of v1 with the
   245          # name burned in goes through the QC OCR gate (hg7.ocr_gate) and QC rule 6 (qc.checks.rules); the clean cut is the control
   246          qc_ok, qc_detail = False, ""
   247          try:
   248              sys.path.insert(0, str(ctx.root / "06-templates" / "motion" / "_tools"))
   249              import hg7
   250              from qc import checks as ck
   251              hg7 = bounded_gate(ctx, hg7)
   252              bd = tmp / "brand"
   253              bd.mkdir()
   254              shutil.copyfile(ctx.path("05-brand/claims.md"), bd / "claims.md")
   255              tb = dict(b, name=None, product_name=None, name_candidates=[FAKE], name_approved=False)
   256              (bd / "brand.json").write_text(json.dumps(tb), encoding="utf-8")
   257              pol = hg7.load_policy(str(bd / "brand.json"), str(bd / "claims.md"))
   258              v1 = ctx.path(daylib.rel("v1", "final-9x16.mp4"))
   259              ov = tmp / "overlay.png"
   260              d = ctx.sh([sys.executable, "-I", "-B", str(tmp / "draw.py"), FAKE, str(ov), FONT], timeout=60, cache=False)
   261              clean, cut = tmp / "clean.mp4", tmp / "planted-cut.mp4"
   262              c1 = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-ss", "4", "-t", "3", "-i", str(v1), "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", str(clean)], timeout=120, cache=False)
   263              c2 = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(clean), "-i", str(ov), "-filter_complex", "[0:v][1:v]overlay=0:900", "-an", "-c:v", "libx264",
   264                           "-preset", "veryfast", "-crf", "16", str(cut)], timeout=120, cache=False) if d.ok and c1.ok else c1
   265              if not (d.ok and c1.ok and c2.ok):
   266                  raise RuntimeError("could not build the planted cut")
   267              f_bad, n_bad, ocr_name = hg7.ocr_gate(cut, pol, every_s=1.0, workdir=tmp / "qc-bad")
   268              f_ok, n_ok, _ = hg7.ocr_gate(clean, pol, every_s=1.0, workdir=tmp / "qc-ok")
   269              nb = [f for f in f_bad if "withheld product name" in f]
   270              no = [f for f in f_ok if "withheld product name" in f]
   271              pk = ctx.path(daylib.rel("v1"))
   272              inputs = json.loads((pk / "inputs.json").read_text())
   273              rights = json.loads((pk / "rights.json").read_text())
   274              red = json.loads((pk / "redactions.json").read_text())
   275              base_texts = [("hook", str(inputs.get("hook") or ""))] + [(f"line {l.get('id')}", str(l.get("text") or "")) for l in (inputs.get("script") or {}).get("lines", [])]
   276  
   277              def rule6(extra, frames_found):
   278                  chks, _ = ck.rules(base_texts + extra, brand_path=bd / "brand.json", claims_path=bd / "claims.md", frame_findings=frames_found, frames_checked=n_bad,
   279                                     sensitive=red, rights=rights, ai_generated=bool(inputs.get("ai_generated")), rehearsal=bool(rights.get("internal_rehearsal")),
   280                                     postable=False, consent=None, script=inputs.get("script") or {}, code_root=ctx.root / "03-pipelines")
   281                  return next(x for x in chks if x["id"] == "rules.name")["pass"]
   282              r_cap = rule6([("caption", f"We chose the name {FAKE} for it.")], [])
   283              r_split = rule6([("cue 1", FAKE.split()[0]), ("cue 2", FAKE.split()[1])], []) if hg7.scan_texts([("cue 1", FAKE.split()[0]), ("cue 2", FAKE.split()[1])], pol) else True
   284              r_frame = rule6([], nb)
   285              r_ctl = rule6([], no)
   286              qc_ok = ocr_name == "tesseract" and n_bad >= 2 and bool(nb) and not no and r_cap is False and r_frame is False and r_ctl is True
   287              qc_detail = f"planted cut {n_bad} frames, {len(nb)} name findings; control {len(no)}; rule 6 caption {r_cap}, frame {r_frame}, control {r_ctl}; split cues {r_split} (info: production rule 6 scans texts one by one; this check's own joined cue scan covers split names)"
   288          except Exception as exc:
   289              qc_detail = f"planted QC test could not run: {type(exc).__name__}: {str(exc)[:80]}"
   290          parts.append(("planted QC test run here: a cut with a withheld name burned in and a caption naming it both fail QC rule 6; the clean cut passes", qc_ok, qc_detail))
   291          c = ctx.sh([sys.executable, "-I", "-B", str(ctx.path("06-templates/motion/_tools/mb")), "lint-copy"], timeout=120, cwd=tmp)
   292          parts.append(("motion block defaults hold no banned claim and no price (mb lint-copy)", c.ok and "PASS" in c.out, c.out.strip()[-80:]))
   293  
   294          def test_sh(argv, **kw):
   295              # Preserve checklib's test requirements; contain dependency and test caches, including nested uv calls.
   296              return ctx.sh(argv, cwd=tmp, env={"TMPDIR": str(tmp), "UV_CACHE_DIR": str(tmp / "uv-cache"),
   297                            "UV_PYTHON_INSTALL_DIR": str(tmp / "python"), "XDG_CACHE_HOME": str(tmp / "cache"),
   298                            "PYTHONDONTWRITEBYTECODE": "1", "PYTHONPATH": str(ctx.root / "03-pipelines")}, **kw)
   299          parts.append(checklib.pytest_part(SimpleNamespace(sh=test_sh), "pytest 03-pipelines/qc/tests (name and price rules, withheld names)",
   300                                            str(ctx.path("03-pipelines/qc/tests")), min_tests=10, extra=("--basetemp", str(tmp / "pytest")), require=QC_NAME_REQUIRED))
   301      finally:
   302          checklib.rmtree(tmp)
   303      for v in daylib.versions(ctx):
   304          qc = daylib.qc_for(ctx, v)
   305          ents = [e for e in checklib.qc_checks(qc, "D6") if e.get("id") in ("rules.name", "rules.price")]
   306          same = bool(ctx.sha(daylib.rel(v, "final-9x16.mp4"))) and qc.get("sha256") == ctx.sha(daylib.rel(v, "final-9x16.mp4"))
   307          parts.append((f"{v} qc.json rules.name and rules.price pass and the qc.json is about the final bytes on disk", same and len(ents) == 2 and all(e.get("pass") for e in ents),
   308                        f"{len(ents)} entries; qc sha matches final {same}"))
   309      if monotonic() >= ctx.until:
   310          parts.append(("HG7 evidence collection completed within the driver limit", False, "time budget exhausted; evidence incomplete"))
   311      return ctx.all_of(parts)

exec
/bin/zsh -lc 'ls -la .. 03-pipelines/verify 08-audit/checks data' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
..:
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

03-pipelines/verify:
total 472
drwxr-xr-x@ 19 zero-suminc.  staff    608 Nov 20 05:02 .
drwxr-xr-x@ 26 zero-suminc.  staff    832 Nov 19 19:31 ..
-rw-r--r--@  1 zero-suminc.  staff   3701 Nov 20 05:04 PIPELINE.md
-rw-r--r--@  1 zero-suminc.  staff      0 Nov 19 09:03 __init__.py
drwxr-xr-x@ 17 zero-suminc.  staff    544 Nov 20 05:05 __pycache__
-rw-r--r--@  1 zero-suminc.  staff  32705 Nov 20 05:04 astra.py
-rw-r--r--@  1 zero-suminc.  staff  10716 Nov 19 13:33 capmeasure.py
-rw-r--r--@  1 zero-suminc.  staff  23669 Nov 20 04:29 checklib.py
-rw-r--r--@  1 zero-suminc.  staff   9505 Nov 20 05:03 cli.py
-rw-r--r--@  1 zero-suminc.  staff  18122 Nov 20 05:01 codegate.py
-rw-r--r--@  1 zero-suminc.  staff  15734 Nov 20 05:03 ctx.py
-rw-r--r--@  1 zero-suminc.  staff  13099 Nov 20 04:29 daylib.py
-rw-r--r--@  1 zero-suminc.  staff  23018 Nov 20 05:04 decisions.py
-rw-r--r--@  1 zero-suminc.  staff   3591 Nov 20 05:02 disposition_migrations.py
-rw-r--r--@  1 zero-suminc.  staff  24211 Nov 20 05:02 findings.py
-rw-r--r--@  1 zero-suminc.  staff  16916 Nov 20 04:45 index.py
-rw-r--r--@  1 zero-suminc.  staff  21693 Nov 20 05:03 runner.py
drwxr-xr-x@  9 zero-suminc.  staff    288 Nov 20 05:01 tests
-rw-r--r--@  1 zero-suminc.  staff   3567 Nov 19 11:36 vrubric.py

08-audit/checks:
total 2416
drwxr-xr-x@ 50 zero-suminc.  staff   1600 Nov 19 22:53 .
drwxr-xr-x@ 11 zero-suminc.  staff    352 Nov 20 03:08 ..
-rw-r--r--@  1 zero-suminc.  staff  10035 Nov 20 01:07 A1.py
-rw-r--r--@  1 zero-suminc.  staff  17279 Nov 20 03:14 A2.py
-rw-r--r--@  1 zero-suminc.  staff  13755 Nov 20 02:09 A3.py
-rw-r--r--@  1 zero-suminc.  staff  18919 Nov 20 05:02 A4.py
-rw-r--r--@  1 zero-suminc.  staff  36150 Nov 20 05:00 B1.py
-rw-r--r--@  1 zero-suminc.  staff   7991 Nov 20 00:25 B2.py
-rw-r--r--@  1 zero-suminc.  staff  25673 Nov 20 02:44 B3.py
-rw-r--r--@  1 zero-suminc.  staff   7332 Nov 19 13:25 B4.py
-rw-r--r--@  1 zero-suminc.  staff  16399 Nov 20 03:33 B5.py
-rw-r--r--@  1 zero-suminc.  staff  30685 Nov 20 04:24 C1.py
-rw-r--r--@  1 zero-suminc.  staff  22600 Nov 20 04:05 C2.py
-rw-r--r--@  1 zero-suminc.  staff  20291 Nov 20 04:46 C3.py
-rw-r--r--@  1 zero-suminc.  staff  26801 Nov 20 05:04 C4.py
-rw-r--r--@  1 zero-suminc.  staff   6754 Nov 20 03:01 D1.py
-rw-r--r--@  1 zero-suminc.  staff  19831 Nov 20 04:41 D2.py
-rw-r--r--@  1 zero-suminc.  staff  25887 Nov 20 04:28 D3.py
-rw-r--r--@  1 zero-suminc.  staff  17353 Nov 20 04:56 D4.py
-rw-r--r--@  1 zero-suminc.  staff  12835 Nov 20 04:51 D5.py
-rw-r--r--@  1 zero-suminc.  staff  28136 Nov 20 04:52 D6.py
-rw-r--r--@  1 zero-suminc.  staff  37816 Nov 20 04:38 D7.py
-rw-r--r--@  1 zero-suminc.  staff  65725 Nov 20 05:05 D8.py
-rw-r--r--@  1 zero-suminc.  staff  26741 Nov 20 03:57 E1.py
-rw-r--r--@  1 zero-suminc.  staff  33340 Nov 20 04:51 E2.py
-rw-r--r--@  1 zero-suminc.  staff  20093 Nov 20 04:17 E3.py
-rw-r--r--@  1 zero-suminc.  staff  17936 Nov 20 03:02 E4.py
-rw-r--r--@  1 zero-suminc.  staff  22300 Nov 20 03:14 F1.py
-rw-r--r--@  1 zero-suminc.  staff  16685 Nov 20 02:17 F2.py
-rw-r--r--@  1 zero-suminc.  staff  27358 Nov 20 04:26 G1.py
-rw-r--r--@  1 zero-suminc.  staff  37494 Nov 20 05:03 G2.py
-rw-r--r--@  1 zero-suminc.  staff  24352 Nov 20 04:19 H1.py
-rw-r--r--@  1 zero-suminc.  staff  41230 Nov 20 05:03 H2.py
-rw-r--r--@  1 zero-suminc.  staff  37583 Nov 20 03:55 HG1.py
-rw-r--r--@  1 zero-suminc.  staff   5681 Nov 19 13:25 HG2.py
-rw-r--r--@  1 zero-suminc.  staff  22359 Nov 20 03:50 HG3.py
-rw-r--r--@  1 zero-suminc.  staff  41328 Nov 20 04:35 HG4.py
-rw-r--r--@  1 zero-suminc.  staff  12066 Nov 20 03:55 HG5.py
-rw-r--r--@  1 zero-suminc.  staff  35165 Nov 20 04:43 HG6.py
-rw-r--r--@  1 zero-suminc.  staff  21462 Nov 20 04:44 HG7.py
-rw-r--r--@  1 zero-suminc.  staff  33806 Nov 20 05:01 HG8.py
-rw-r--r--@  1 zero-suminc.  staff  13292 Nov 20 04:37 HG9.py
-rw-r--r--@  1 zero-suminc.  staff  35206 Nov 20 04:31 I1.py
-rw-r--r--@  1 zero-suminc.  staff  17302 Nov 20 04:29 I2.py
-rw-r--r--@  1 zero-suminc.  staff   7800 Nov 20 02:11 I3.py
-rw-r--r--@  1 zero-suminc.  staff  26755 Nov 20 02:54 I4.py
-rw-r--r--@  1 zero-suminc.  staff  32670 Nov 20 04:47 J1.py
-rw-r--r--@  1 zero-suminc.  staff  57937 Nov 20 04:49 K1.py
drwxr-xr-x@ 48 zero-suminc.  staff   1536 Nov 20 05:04 __pycache__
drwxr-xr-x@ 50 zero-suminc.  staff   1600 Nov 20 04:22 reviews

data:
total 55296
drwxr-xr-x@ 34 zero-suminc.  staff      1088 Nov 19 23:00 .
drwxr-xr-x@ 18 zero-suminc.  staff       576 Nov 20 03:27 ..
-rw-r--r--@  1 zero-suminc.  staff         0 Nov 19 02:42 .writer.lock
drwxr-xr-x@  3 zero-suminc.  staff        96 Nov 19 02:42 _quarantine
drwxr-xr-x@ 18 zero-suminc.  staff       576 Nov 19 22:53 _rehearsal
drwxr-xr-x@  3 zero-suminc.  staff        96 Nov 19 04:02 _sinks
-rw-r--r--@  1 zero-suminc.  staff     58113 Nov 19 04:18 aeo_checks.jsonl
-rw-r--r--@  1 zero-suminc.  staff         0 Nov 19 02:42 approvals.jsonl
-rw-r--r--@  1 zero-suminc.  staff     17022 Nov 19 22:49 assets.jsonl
-rw-r--r--@  1 zero-suminc.  staff      9945 Nov 20 02:54 audit.jsonl
-rw-------@  1 zero-suminc.  staff     46839 Nov 19 21:21 calendar.jsonl
-rw-r--r--@  1 zero-suminc.  staff         0 Nov 19 02:42 claims.jsonl
-rw-r--r--@  1 zero-suminc.  staff     16591 Nov 19 13:55 creators.jsonl
-rw-r--r--@  1 zero-suminc.  staff         0 Nov 19 02:42 emails.jsonl
-rw-r--r--@  1 zero-suminc.  staff  18784256 Nov 19 23:00 engine.sqlite
-rw-r--r--@  1 zero-suminc.  staff     55447 Nov 19 16:27 events.jsonl
-rw-r--r--@  1 zero-suminc.  staff         0 Nov 19 02:42 experiments.jsonl
-rw-r--r--@  1 zero-suminc.  staff    102836 Nov 19 20:12 hooks.jsonl
-rw-r--r--@  1 zero-suminc.  staff    182866 Nov 19 14:04 ideas.jsonl
-rw-r--r--@  1 zero-suminc.  staff    670236 Nov 19 23:34 judgements.jsonl
-rw-r--r--@  1 zero-suminc.  staff     64832 Nov 19 13:58 keywords.jsonl
-rw-r--r--@  1 zero-suminc.  staff         0 Nov 19 02:42 metrics.jsonl
-rw-r--r--@  1 zero-suminc.  staff    153513 Nov 19 13:58 outliers.jsonl
-rw-r--r--@  1 zero-suminc.  staff         0 Nov 19 02:42 posts.jsonl
-rw-r--r--@  1 zero-suminc.  staff         0 Nov 19 02:42 renders.jsonl
-rw-r--r--@  1 zero-suminc.  staff         0 Nov 19 02:42 reviews.jsonl
-rw-r--r--@  1 zero-suminc.  staff   5976843 Nov 20 04:58 runs.jsonl
-rw-------@  1 zero-suminc.  staff     42340 Nov 19 02:59 schema.json
-rw-r--r--@  1 zero-suminc.  staff    732640 Nov 19 23:15 scripts.jsonl
-rw-r--r--@  1 zero-suminc.  staff    128182 Nov 19 13:58 signals.jsonl
-rw-r--r--@  1 zero-suminc.  staff         0 Nov 19 02:42 specs.jsonl
-rw-r--r--@  1 zero-suminc.  staff      4807 Nov 19 05:53 spend.jsonl
-rw-r--r--@  1 zero-suminc.  staff     70551 Nov 19 13:58 trends.jsonl
-rw-r--r--@  1 zero-suminc.  staff      1363 Nov 19 13:56 watchlist-approval-request.json

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/findings.jsonl 476 484' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
   476  {"file":"08-audit/checks/HG7.py","finding_ids":["R141","R702"],"fix":"A price now needs money context: a currency sign or word next to a number, or a number over a period ('29/mo'). The text scan reads the hook field in place of the whole inputs.json, and names match as whole words or as a squashed run of 4 or more characters, as in the hg7 QC rule.","id":"P13-HGb-7.1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Price regex matches 'per month' with no amount; inputs.json and substring name hits","verdict":"Real"}
   477  {"file":"08-audit/checks/HG7.py","finding_ids":["R330"],"fix":"Names that normalise to fewer than 2 characters (for example '---') are no longer used as needles and now fail the brand part. Requiring a name while name_approved is false is wrong: brand.json legitimately has no name yet (name_gate puts names under discussion in name_candidates), and the planted tests prove the scanners work.","id":"P13-HGb-7.2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGb.md","status":"fixed","title":"Empty or punctuation-only withheld-name list","verdict":"Real"}
   478  {"file":"08-audit/checks/HG7.py","finding_ids":["R144","R692","R511"],"fix":"OCR at 1 fps now covers every shipped mp4 under O (all Day 1 finals and every product film; proxies, original excerpts and seeded fixtures are skipped), plus stills/*.png and each version's cover.png, in parallel with 8 workers. R511's audio half is fixed in 7.5.","id":"P13-HGb-7.3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md","status":"fixed","title":"OCR reads only v1; other renders are never checked","verdict":"Real"}
   479  {"file":"08-audit/checks/HG7.py","finding_ids":["R145","R332","R518","R691"],"fix":"Any nonzero ffmpeg decode, a video that yields no frames, or a nonzero tesseract exit (on production frames and on the planted frames) now fails the part and is named in the detail.","id":"P13-HGb-7.4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGb.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"A failed tesseract or ffmpeg run reads as a clean frame","verdict":"Real"}
   480  {"file":"08-audit/checks/HG7.py","finding_ids":["R142"],"fix":"Each Day 1 final's audio is now transcribed with whisper-cli and the pipeline's pinned model (cut.common.whisper_model) into the temp folder, then scanned for names and prices. A failed or empty transcript fails the part. Product films carry only a music bed and are not transcribed.","id":"P13-HGb-7.5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md","status":"fixed","title":"No fresh transcript of shipped audio","verdict":"Real"}
   481  {"file":"08-audit/checks/HG7.py","finding_ids":["R143"],"fix":"captions.vtt is now parsed to cue text only (header, timestamps, cue numbers and tags dropped) and joined with spaces before the name and price scan.","id":"P13-HGb-7.6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md","status":"fixed","title":"Raw VTT scan lets a name split across cues slip through","verdict":"Real"}
   482  {"file":"08-audit/checks/HG7.py","finding_ids":["R153","R341","R522"],"fix":"The planted frames are now drawn with the verifier's own interpreter (sys.executable -I, which has Pillow), with no uv, download or cache write. A failed draw fails the part. Still open outside this file: the uv calls in checklib.pytest_part and in bin/engine itself (needs: 03-pipelines/verify/checklib.py and bin/engine).","id":"P13-HGb-7.7","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGb.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md","status":"fixed","title":"uv run --with pillow writes outside the temp folder and is unchecked","verdict":"Real"}
   483  {"file":"08-audit/checks/HG7.py","finding_ids":["R146","R516","R331","R693"],"fix":"The check now builds its own test in the temp folder: a brand.json withholding a made-up name, and a 3 s cut of v1 with the name burned in plus a clean control. Both go through the production QC OCR gate (hg7.ocr_gate, psm 11) and QC rule 6 (qc.checks.rules). The planted cut and a planted caption must fail rule 6, and the clean cut must pass. The seeded-tests.json read is removed. Run result: the planted cut gave 3 frames and 3 name findings, the control 0. Side finding: production rule 6 scans each text alone, so a name split over two cues passes QC (needs: 03-pipelines/qc/checks.py rules(): scan with hg7.scan_texts so joined text is checked). HG7's own joined cue scan (7.6) covers this for shipped packs, so the split result is reported in the detail only.","id":"P13-HGb-7.8","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Planted-name QC test trusts stored booleans in seeded-tests.json","verdict":"Real"}
   484  {"file":"08-audit/checks/HG7.py","finding_ids":["R517"],"fix":"Each version's qc.json sha256 must now equal the re-hashed final-9x16.mp4 before its rules.name and rules.price entries count.","id":"P13-HGb-7.9","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md","status":"fixed","title":"qc.json rules.name/rules.price are accepted without binding them to the final's bytes","verdict":"Real"}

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
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py ../BRIEF.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/daylib.py 1 170' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'ls -la 03-pipelines/verify/tests 03-pipelines/qc/tests 06-templates/motion/_tools 07-outputs' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
03-pipelines/qc/tests:
total 64
drwxr-xr-x@  6 zero-suminc.  staff    192 Nov 19 06:57 .
drwxr-xr-x@ 11 zero-suminc.  staff    352 Nov 19 06:43 ..
-rw-r--r--@  1 zero-suminc.  staff      0 Nov 19 05:02 __init__.py
drwxr-xr-x@  7 zero-suminc.  staff    224 Nov 20 01:15 __pycache__
-rw-r--r--@  1 zero-suminc.  staff  23739 Nov 20 01:14 test_checks.py
-rw-r--r--@  1 zero-suminc.  staff   5840 Nov 19 06:49 test_tick.py

03-pipelines/verify/tests:
total 232
drwxr-xr-x@  9 zero-suminc.  staff    288 Nov 20 05:01 .
drwxr-xr-x@ 19 zero-suminc.  staff    608 Nov 20 05:02 ..
-rw-r--r--@  1 zero-suminc.  staff      0 Nov 19 09:03 __init__.py
drwxr-xr-x@ 10 zero-suminc.  staff    320 Nov 20 05:05 __pycache__
-rw-r--r--@  1 zero-suminc.  staff  15075 Nov 20 04:35 test_acceptance_core.py
-rw-r--r--@  1 zero-suminc.  staff   3284 Nov 19 15:06 test_decision_ticks.py
-rw-r--r--@  1 zero-suminc.  staff  16285 Nov 20 04:50 test_review_regressions.py
-rw-r--r--@  1 zero-suminc.  staff  13616 Nov 20 05:04 test_verifier_boundaries.py
-rw-r--r--@  1 zero-suminc.  staff  65161 Nov 20 04:31 test_verify.py

06-templates/motion/_tools:
total 112
drwxr-xr-x@  7 zero-suminc.  staff    224 Nov 19 03:31 .
drwxr-xr-x@ 19 zero-suminc.  staff    608 Nov 19 03:22 ..
drwxr-xr-x@  4 zero-suminc.  staff    128 Nov 20 00:28 __pycache__
-rw-r--r--@  1 zero-suminc.  staff   5213 Nov 19 03:11 hg7.py
-rw-r--r--@  1 zero-suminc.  staff   1815 Nov 19 03:16 make_rehearsal_still.py
-rwxr-xr-x@  1 zero-suminc.  staff  37297 Nov 19 23:21 mb
-rw-r--r--@  1 zero-suminc.  staff    323 Nov 19 02:36 strip.py

07-outputs:
total 0
drwxr-xr-x@  9 zero-suminc.  staff  288 Nov 20 00:12 .
drwxr-xr-x@ 18 zero-suminc.  staff  576 Nov 20 03:27 ..
drwxr-xr-x@ 14 zero-suminc.  staff  448 Nov 19 23:00 acceptance-01
drwxr-xr-x@  3 zero-suminc.  staff   96 Nov 19 07:48 learning
drwxr-xr-x@  8 zero-suminc.  staff  256 Nov 20 02:58 mausbot-job-01
drwxr-xr-x@ 10 zero-suminc.  staff  320 Nov 19 22:52 phone-edits
drwxr-xr-x@  3 zero-suminc.  staff   96 Nov 20 00:12 real-footage
drwxr-xr-x@  3 zero-suminc.  staff   96 Nov 19 06:50 scripts
drwxr-xr-x@  7 zero-suminc.  staff  224 Nov 19 23:41 week-01

 succeeded in 51ms:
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
    14      base = ctx.O / "day01"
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
    63      """The pack's qc.json is a record the verifier does not trust as evidence (P13-CL-3, P13-daylib-qc). What this part checks:
    64        * every pinned required entry for these rubric codes is present at level required and bound to the final's SHA-256;
    65        * no producer entry reports a FAIL (a failed producer check is never ignored);
    66        * every pinned entry is one the verifier re-measures itself (MEASURED names where), so a producer `pass` is never what makes
    67          a property count: the measuring parts (container_parts, capmeasure, caption_file_parts, end_hold_part and the D1/D2/D4/D5
    68          bodies) decide that, and a producer `pass` that they contradict fails in them."""
    69      qc = qc_for(ctx, v)
    70      final = ctx.sha(rel(v, "final-9x16.mp4"))
    71      ok, bad = checklib.qc_ok(qc, *rubrics)
    72      n = len(checklib.qc_checks(qc, *rubrics))
    73      have = {c.get("id"): c for c in checklib.qc_checks(qc, *rubrics) if isinstance(c, dict)}
    74      need = [i for r in rubrics for i in REQUIRED_QC.get(r, ())]
    75      missing = [i for i in need if i not in have or have[i].get("level") != "required"]
    76      unmeasured = [i for i in need if i not in MEASURED]
    77      same = bool(final) and qc.get("sha256") == final
    78      return (f"{v} qc.json {'/'.join(rubrics)}: every pinned entry is present, bound to the final bytes, none reports a failure, and each one is re-measured here",
    79              ok and same and not missing and not unmeasured,
    80              f"{n} entries; qc sha matches final {same}; missing or not required {missing[:4]}; not re-measured here {unmeasured[:4]}; " + "; ".join(bad[:3]))
    81  
    82  
    83  def caption_file_parts(ctx, v: str) -> list[tuple[str, bool, str]]:
    84      """The caption entries of qc.json that are pure functions of files in the pack, recomputed here from those files: captions.vtt and
    85      the caption schedule, each against the cues of edl.json."""
    86      try:
    87          from cut import edl as edlmod
    88          from qc import checks as qck
    89          cues = edlmod.caption_cues(ctx.json(rel(v, "edl.json"), {}) or {})
    90          vtt = qck.vtt_check(ctx.text(rel(v, "captions.vtt")) or None, cues)
    91          sch = {c["id"]: c for c in qck.schedule_checks(ctx.json(rel(v, "caption-schedule.json"), None), cues)}
    92      except Exception as exc:  # noqa: BLE001 - a pack the verifier cannot read is not a pass
    93          why = f"{type(exc).__name__}: {str(exc)[:100]}"
    94          return [(f"{v} {k} recomputed here from the pack files", False, why) for k in ("captions.vtt", "caption schedule")]
    95      s1, s2 = sch.get("captions.schedule", {}), sch.get("captions.no_overlap", {})
    96      return [(f"{v} captions.vtt holds exactly the cue chunks of edl.json (text and times within 5 ms; recomputed here)", bool(vtt.get("pass")), str(vtt.get("value"))),
    97              (f"{v} caption-schedule.json holds exactly the cue words in order and no two chunks overlap (recomputed here)",
    98               bool(s1.get("pass")) and bool(s2.get("pass")), f"{s1.get('value')}; {s2.get('value')}")]
    99  
   100  
   101  def end_hold_part(ctx, v: str) -> tuple[str, bool, str]:
   102      """The end card holds at most 2.0 s after the last word: the render's probed duration minus edl.json's last_word_e."""
   103      end = float((ctx.json(rel(v, "edl.json"), {}) or {}).get("last_word_e", 0) or 0)
   104      dur = float(((checklib.probe(ctx, rel(v, "final-9x16.mp4")) or {}).get("format") or {}).get("duration", 0) or 0)
   105      tail = dur - end
   106      return (f"{v} the end card holds at most 2.0 s after the last word (probed duration minus edl last_word_e)", dur > 0 and end > 0 and 0 <= tail <= 2.0,
   107              f"duration {dur:.2f} s, last word ends {end:.2f} s, hold {tail:.2f} s")
   108  
   109  
   110  def caption_parts(ctx, v: str) -> list[tuple[str, bool, str]]:
   111      """RUBRIC D3 caption safe zone, font size, contrast and timing, measured here from the video and audio bytes
   112      (verify/capmeasure.py), not read from qc.json."""
   113      from . import capmeasure
   114      m = capmeasure.measure(ctx, v, rel(v, "final-9x16.mp4"), rel(v, "captions.vtt"))
   115      if not m.get("ok"):
   116          why = str(m.get("why"))
   117          return [(f"{v} {k} measured from the render here", False, why) for k in ("caption safe zone", "caption font size", "caption contrast", "caption rows", "caption OCR", "caption timing")]
   118      n = m["frames"]
   119      return [
   120          (f"{v} caption box inside the caption band in every one of {n} sampled frames (measured here from the pixels), with a caption in each",
   121           m["safe_zone"], f"outside {m['outside'][:2]}; no caption {m['no_caption_frames'][:3]}"),
   122          (f"{v} tallest one-line caption is 56 px or more at 1080 wide (measured here)", m["font"], f"{m['tallest_one_line']} px"),
   123          (f"{v} caption text contrast 4.5:1 or better against the 95th-percentile background in every sampled frame (measured here)", m["contrast"], f"worst {m['worst_contrast']}:1"),
   124          (f"{v} no sampled frame shows more than two caption rows (second-line and stale-chunk check, measured here)", m["rows_ok"], f"max rows {m['max_rows']}"),
   125          (f"{v} the caption on screen reads back as the cue's own text in {int(capmeasure.OCR_SHARE * 100)}% of sampled frames, with no other chunk's text (tesseract run here)",
   126           m["ocr"], f"{m['ocr_ok_share']} read back at {capmeasure.OCR_READ}; stray {[(r['t'], r['got']) for r in m['ocr_stray']]}"),
   127          (f"{v} captions start within 200 ms (95th percentile) and 80 ms (median) of the first voiced audio after a pause (measured here on a 10 ms loudness curve)",
   128           m["timing"], f"{m['onsets']} onsets; median {m['onset_median']}; p95 {m['onset_p95']}"),
   129      ]
   130  
   131  
   132  def container_parts(ctx, v: str) -> list[tuple[str, bool, str]]:
   133      f = rel(v, "final-9x16.mp4")
   134      pr = checklib.probe(ctx, f)
   135      out = []
   136      if not pr:
   137          return [(f"{v} ffprobe reads {f}", False, "ffprobe failed or file missing")]
   138      vs, au, fmt = checklib.video_stream(pr), checklib.audio_stream(pr), pr.get("format", {})
   139      fr = checklib.fps(vs)
   140      dur = float(fmt.get("duration", 0) or 0)
   141      br = float(fmt.get("bit_rate", 0) or 0) / 1e6
   142      out.append((f"{v} 1080x1920", (vs.get("width"), vs.get("height")) == (1080, 1920), f"{vs.get('width')}x{vs.get('height')}"))
   143      out.append((f"{v} H.264 High yuv420p", vs.get("codec_name") == "h264" and str(vs.get("profile", "")).lower() == "high" and vs.get("pix_fmt") == "yuv420p",
   144                  f"{vs.get('codec_name')} {vs.get('profile')} {vs.get('pix_fmt')}"))
   145      out.append((f"{v} constant 30 fps", vs.get("r_frame_rate") == "30/1" and vs.get("avg_frame_rate") == "30/1", f"r {vs.get('r_frame_rate')} avg {vs.get('avg_frame_rate')}"))
   146      out.append((f"{v} AAC 48 kHz", au.get("codec_name") == "aac" and str(au.get("sample_rate")) == "48000", f"{au.get('codec_name')} {au.get('sample_rate')}"))
   147      out.append((f"{v} 8-12 Mbps", 8.0 <= br <= 12.0, f"{br:.2f} Mbps"))
   148      out.append((f"{v} duration 20-45 s", 20 <= dur <= 45, f"{dur:.2f} s"))
   149      px = ctx.path(rel(v, "proxy-480.mp4"))
   150      ppr = checklib.probe(ctx, px) if px.is_file() else None
   151      pvs = checklib.video_stream(ppr) if ppr else {}
   152      psize = px.stat().st_size if px.is_file() else 0
   153      p480 = 480 in (pvs.get("width"), pvs.get("height"))
   154      out.append((f"{v} proxy-480.mp4 is a 480p video of 4 MB or less", bool(pvs) and p480 and 0 < psize <= 4_000_000,
   155                  f"{psize if px.is_file() else 'missing'} bytes; {pvs.get('width')}x{pvs.get('height')}" if px.is_file() else "missing"))
   156      man = ctx.json(rel(v, "manifest.json"), {}) or {}
   157      inputs = [i for i in (man.get("inputs") or []) if isinstance(i, dict)]
   158      root = Path(os.path.abspath(ctx.root))
   159      drift, roles = [], set()
   160      for i in inputs:
   161          path = str(i.get("path") or "")
   162          lex = Path(os.path.normpath(os.path.abspath(ctx.path(rel(v)) / path)))   # inside the repo by path; assets/ may be a link
   163          inside = root in lex.parents
   164          p = lex.resolve()
   165          if not path or not inside or not p.is_file() or ctx.sha(p) != i.get("sha256"):
   166              drift.append(path or "<no path>")
   167              continue
   168          roles.add(i.get("role"))
   169      need = {"source-footage", "script"}
   170      out.append((f"{v} original footage and script re-hash to the manifest", need <= roles and not drift,

 succeeded in 62ms:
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

2026-11-20T13:05:32.172225Z ERROR codex_core::tools::router: error=Command blocked by PreToolUse hook: BLOCKED: 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'def |cache|cwd|env|PYTHON|O =' 03-pipelines/verify/ctx.py 03-pipelines/verify/checklib.py 03-pipelines/verify/runner.py' prints environment values, which hold API keys and tokens. Test a variable with [ -n "$VAR" ] && echo set, or a job with launchctl list | grep <label>. Override only if the user asked: ZS_ALLOW_ENV=1 <command>. Command: python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'def |cache|cwd|env|PYTHON|O =' 03-pipelines/verify/ctx.py 03-pipelines/verify/checklib.py 03-pipelines/verify/runner.py
hook: PreToolUse Blocked
hook: PreToolUse Completed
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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/ctx.py 1 250' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'def |cache|pytest' 03-pipelines/verify/checklib.py 03-pipelines/verify/runner.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 06-templates/motion/_tools/hg7.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG7|vtt_text|price|name_in|BoundedCtx|ocr_images|bounded_gate' 03-pipelines/verify/tests/test_acceptance_core.py 03-pipelines/verify/tests/test_review_regressions.py 03-pipelines/verify/tests/test_verifier_boundaries.py 03-pipelines/verify/tests/test_verify.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 54ms:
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

 succeeded in 42ms:
     1  """HG7 text gate, shared by `mb` and daily-v1 `build.py`.
     2  
     3  One rule: every string that can reach the screen (hook, captions, block variables, labels) goes through
     4  `scan_texts` before a project is written, and the rendered frames go through `ocr_gate` before a cut is
     5  accepted. While `name_approved` is false the withheld names (`name`, `product_name`, `name_candidates`)
     6  may not appear anywhere. While `price_approved` is false no price may appear anywhere. Banned phrases
     7  and patterns from `05-brand/claims.md` apply always. Pure standard library for the text gate; the OCR gate
     8  calls the `tesseract` binary when it is on PATH and says so when it is not.
     9  """
    10  import json, re, shutil, subprocess, tempfile, unicodedata
    11  from pathlib import Path
    12  
    13  
    14  def norm(s):
    15      s = unicodedata.normalize("NFKC", str(s))
    16      s = re.sub(r"[​-‏⁠﻿­]", "", s)        # zero-width and soft hyphen
    17      return s
    18  
    19  
    20  def squash(s):
    21      return re.sub(r"[^a-z0-9]+", "", norm(s).lower())
    22  
    23  
    24  def load_policy(brand_path, claims_path=None):
    25      brand = json.loads(Path(brand_path).read_text())
    26      claims_path = Path(claims_path) if claims_path else Path(brand_path).parent / "claims.md"
    27      spec = json.loads(re.search(r"```json\n(.*?)```", claims_path.read_text(), re.S).group(1))
    28      names = [brand.get("name"), brand.get("product_name")] + list(brand.get("name_candidates") or [])
    29      names = [n.strip() for n in names if isinstance(n, str) and n.strip()]
    30      return {
    31          "name_gate": brand.get("name_approved") is not True,
    32          "price_gate": brand.get("price_approved") is not True,
    33          "names": names,
    34          "phrases": spec["banned_phrases"],
    35          "patterns": spec["banned_patterns"],
    36          "price_patterns": spec.get("price_patterns", []),
    37      }
    38  
    39  
    40  def scan_text(text, policy, where="text"):
    41      """Return a list of finding strings for one piece of on-screen text."""
    42      t = norm(text)
    43      low = t.lower()
    44      out = []
    45      if policy["name_gate"]:
    46          sq = squash(t)
    47          for n in policy["names"]:
    48              word = re.search(rf"(?<![a-z0-9]){re.escape(norm(n).lower())}(?![a-z0-9])", low)
    49              sq_hit = len(squash(n)) >= 4 and squash(n) in sq
    50              if word or sq_hit:
    51                  out.append(f"{where}: shows the withheld product name (name_approved is false): {text!r}")
    52                  break
    53      for ph in policy["phrases"]:
    54          if re.search(rf"(?<![a-z0-9]){re.escape(ph)}(?![a-z0-9])", low):
    55              out.append(f"{where}: banned phrase {ph!r}: {text!r}")
    56      for pat in policy["patterns"]:
    57          if re.search(pat, t, re.I):
    58              out.append(f"{where}: banned pattern {pat}: {text!r}")
    59      if policy["price_gate"]:
    60          for pat in policy["price_patterns"]:
    61              if re.search(pat, t, re.I):
    62                  out.append(f"{where}: shows a price (price_approved is false): {text!r}")
    63                  break
    64      return out
    65  
    66  
    67  def walk_strings(obj, path=""):
    68      if isinstance(obj, str):
    69          yield path or "value", obj
    70          # a JSON string (the caption block takes cues as one) may hide more text
    71          s = obj.strip()
    72          if s[:1] in "[{":
    73              try:
    74                  yield from walk_strings(json.loads(s), path)
    75              except ValueError:
    76                  pass
    77      elif isinstance(obj, dict):
    78          for k, v in obj.items():
    79              yield from walk_strings(v, f"{path}.{k}" if path else str(k))
    80      elif isinstance(obj, (list, tuple)):
    81          for i, v in enumerate(obj):
    82              yield from walk_strings(v, f"{path}[{i}]")
    83  
    84  
    85  def scan_texts(pairs, policy):
    86      """pairs: iterable of (where, text). Also scans the whole run of text joined, so a name split over cues is caught."""
    87      pairs = list(pairs)
    88      out = []
    89      for where, text in pairs:
    90          out += scan_text(text, policy, where)
    91      joined = " ".join(t for _, t in pairs)
    92      for kind in ("withheld product name", "shows a price"):
    93          if not any(kind in f for f in out):
    94              out += [f for f in scan_text(joined, policy, "all on-screen text joined") if kind in f]
    95      return out
    96  
    97  
    98  def ocr_available():
    99      return shutil.which("tesseract") is not None
   100  
   101  
   102  def ocr_image(path):
   103      r = subprocess.run(["tesseract", str(path), "-", "--psm", "11"], capture_output=True, text=True)
   104      return r.stdout
   105  
   106  
   107  def ocr_gate(video, policy, every_s=1.0, workdir=None, ocr=None):
   108      """Sample the rendered video, OCR each frame, scan the text. Returns (findings, frames_checked, ocr_name)."""
   109      ocr = ocr or (ocr_image if ocr_available() else None)
   110      if ocr is None:
   111          return ["ocr unavailable: install tesseract; rendered-frame QC did not run"], 0, "none"
   112      tmp = Path(workdir or tempfile.mkdtemp(prefix="hg7-ocr-"))
   113      tmp.mkdir(parents=True, exist_ok=True)
   114      r = subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(video), "-vf", f"fps=1/{every_s:g}", str(tmp / "f%04d.png")], capture_output=True, text=True)
   115      if r.returncode:
   116          return [f"ocr: ffmpeg failed: {r.stderr[-200:]}"], 0, "none"
   117      frames = sorted(tmp.glob("f*.png"))
   118      out = []
   119      for i, f in enumerate(frames):
   120          txt = ocr(f)
   121          out += scan_text(txt, policy, f"frame at {i * every_s:g}s")
   122      return out, len(frames), "tesseract" if ocr is ocr_image else "custom"

 succeeded in 58ms:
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
03-pipelines/verify/checklib.py:138:    """Run pytest over `paths` (uv, python 3.12) and return a part. It passes only when pytest exits 0, at least `min_tests`
03-pipelines/verify/checklib.py:143:    argv = ["uv", "run", "--no-project", "--python", "3.12", "--with", "pytest", "python", "-m", "pytest", "-q", "-p", "no:cacheprovider",
03-pipelines/verify/checklib.py:163:def cmd_json(cmd):
03-pipelines/verify/checklib.py:179:def part_from(name: str, ok: bool, detail: str = "") -> tuple[str, bool, str]:
03-pipelines/verify/checklib.py:183:def human(ctx, parts, *, record_ids=(), pending_extra=(), external: bool = False, who: str = "a named person"):
03-pipelines/verify/checklib.py:207:def jev_noul(images: dict, questions: dict, *, timeout: float = 90.0) -> dict | None:
03-pipelines/verify/checklib.py:227:def manifest_part(ctx, reldir: str, name: str = "", *, min_outputs: int = 1, fname: str = "manifest.json") -> tuple[str, bool, str]:
03-pipelines/verify/checklib.py:258:def eng_part(ctx, name: str, *args: str, timeout: int = 300, expect: str | None = None) -> tuple[str, bool, str]:
03-pipelines/verify/checklib.py:259:    """Run `bin/engine <args>` once (cached) and pass on exit 0 (and, when `expect` is a regex, when the output matches it)."""
03-pipelines/verify/checklib.py:266:def tests_part(ctx, name: str, pipeline: str, *, min_tests: int = 1) -> tuple[str, bool, str]:
03-pipelines/verify/checklib.py:276:def _num(x) -> float | None:
03-pipelines/verify/checklib.py:284:def _judge_from_ballot(core, jdir: Path, judge: str, ballot: dict, labels: dict, family: str, modality: str) -> tuple[bool, str]:
03-pipelines/verify/checklib.py:320:def _asset_digest(ctx, core, rel: str) -> str | None:
03-pipelines/verify/checklib.py:333:def _evaluate_pack(ctx, core, vdir: Path) -> dict:
03-pipelines/verify/checklib.py:409:def panel_part(ctx, kind: str, label: str = "", *, examples=None, allow_frozen: bool = False) -> tuple[str, bool, str]:
03-pipelines/verify/runner.py:43:def utc() -> str:
03-pipelines/verify/runner.py:47:def paths(root: Path, name: str = ACCEPT) -> dict[str, Path]:
03-pipelines/verify/runner.py:55:def clear_outputs(root: Path, name: str = ACCEPT) -> list[str]:
03-pipelines/verify/runner.py:70:def load_check(path: Path) -> Callable:
03-pipelines/verify/runner.py:84:    def run(cx):
03-pipelines/verify/runner.py:93:def human_records_pending(shared, row: vrubric.Row) -> list[str]:
03-pipelines/verify/runner.py:104:def run_check(shared: ctxmod.Shared, row: vrubric.Row, *, core_ok: bool, core_reason: str, started: str, write: bool = True) -> dict:
03-pipelines/verify/runner.py:153:def order(rows: list[vrubric.Row], only: list[str] | None) -> list[vrubric.Row]:
03-pipelines/verify/runner.py:161:def held_tracked(frows: list[dict], recs: dict[str, dict]) -> list[str]:
03-pipelines/verify/runner.py:187:def astra_gap(rows: list[vrubric.Row], recs: dict[str, dict]) -> tuple[bool, str]:
03-pipelines/verify/runner.py:209:def score(rows: list[vrubric.Row], recs: dict[str, dict], findings_sum: dict, held: list[str] | None = None) -> dict:
03-pipelines/verify/runner.py:226:def scorecard_md(doc: dict, rows: list[vrubric.Row], recs: dict[str, dict]) -> str:
03-pipelines/verify/runner.py:239:    def cell(s, n):
03-pipelines/verify/runner.py:271:def post_scan(root: Path, files: list[Path]) -> list[str]:
03-pipelines/verify/runner.py:293:def _take_run_lock(root: Path):
03-pipelines/verify/runner.py:307:def run_all(root: Path, *, only: list[str] | None = None, write: bool = True, say: Callable[[str], None] = print,
03-pipelines/verify/runner.py:337:            db = pre.sh([str(root / "bin" / "engine"), "--root", str(root), "db", "rebuild"], timeout=600, cache=True)
03-pipelines/verify/runner.py:365:            def emit() -> None:

 succeeded in 34ms:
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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/ctx.py 247 410' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/checklib.py 110 163' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'def |rules.name|rules.price|frame_findings|HG7|hg7' 03-pipelines/qc/checks.py 03-pipelines/qc/tests/test_checks.py 03-pipelines/qc/tests/test_tick.py 03-pipelines/verify/tests/test_verify.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'ls -la 07-outputs/acceptance-01/day01 07-outputs/acceptance-01/product-films 07-outputs/acceptance-01/stills 08-audit/checks/reviews' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 0ms:
ls: 07-outputs/acceptance-01/product-films: No such file or directory
07-outputs/acceptance-01/day01:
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

07-outputs/acceptance-01/stills:
total 2320
drwxr-xr-x@ 19 zero-suminc.  staff     608 Nov 19 22:50 .
drwxr-xr-x@ 14 zero-suminc.  staff     448 Nov 19 23:00 ..
-rw-------@  1 zero-suminc.  staff    7010 Nov 19 22:49 alt.json
-rw-------@  1 zero-suminc.  staff   39811 Nov 19 22:49 audit.json
-rw-------@  1 zero-suminc.  staff    1574 Nov 19 22:49 build-qc.json
-rw-r--r--@  1 zero-suminc.  staff  145039 Nov 19 22:49 cover-01.png
-rw-r--r--@  1 zero-suminc.  staff  149222 Nov 19 22:49 cover-02.png
-rw-r--r--@  1 zero-suminc.  staff  172206 Nov 19 22:49 cover-03.png
-rw-------@  1 zero-suminc.  staff   16393 Nov 19 22:50 jev.json
-rw-------@  1 zero-suminc.  staff   12476 Nov 19 22:50 manifest.json
drwxr-xr-x@ 17 zero-suminc.  staff     544 Nov 19 03:54 readback
-rw-------@  1 zero-suminc.  staff     685 Nov 19 22:50 rights.json
-rw-r--r--@  1 zero-suminc.  staff  152359 Nov 19 22:49 slide-01.png
-rw-r--r--@  1 zero-suminc.  staff   81326 Nov 19 22:49 slide-02.png
-rw-r--r--@  1 zero-suminc.  staff   53268 Nov 19 22:49 slide-03.png
-rw-r--r--@  1 zero-suminc.  staff   56378 Nov 19 22:49 slide-04.png
-rw-r--r--@  1 zero-suminc.  staff  114054 Nov 19 22:49 slide-05.png
-rw-r--r--@  1 zero-suminc.  staff  148969 Nov 19 22:49 slide-06.png
drwxr-xr-x@ 12 zero-suminc.  staff     384 Nov 19 20:02 source

08-audit/checks/reviews:
total 376
drwxr-xr-x@  50 zero-suminc.  staff   1600 Nov 20 04:22 .
drwxr-xr-x@  50 zero-suminc.  staff   1600 Nov 19 22:53 ..
-rw-------@   1 zero-suminc.  staff    576 Nov 20 03:46 A1.json
-rw-------@   1 zero-suminc.  staff    578 Nov 20 03:52 A2.json
-rw-------@   1 zero-suminc.  staff    810 Nov 19 12:41 A3.json
-rw-------@   1 zero-suminc.  staff    794 Nov 19 12:41 A4.json
-rw-------@   1 zero-suminc.  staff    897 Nov 19 12:41 B1.json
-rw-------@   1 zero-suminc.  staff    576 Nov 20 00:28 B2.json
-rw-------@   1 zero-suminc.  staff    814 Nov 19 12:41 B3.json
-rw-------@   1 zero-suminc.  staff    576 Nov 20 00:15 B4.json
-rw-------@   1 zero-suminc.  staff    576 Nov 20 04:22 B5.json
-rw-------@   1 zero-suminc.  staff    893 Nov 19 12:41 C1.json
-rw-------@   1 zero-suminc.  staff    826 Nov 19 12:41 C2.json
-rw-------@   1 zero-suminc.  staff    778 Nov 19 12:41 C3.json
-rw-------@   1 zero-suminc.  staff    810 Nov 19 12:41 C4.json
-rw-------@   1 zero-suminc.  staff    746 Nov 19 12:41 D1.json
-rw-------@   1 zero-suminc.  staff    778 Nov 19 12:41 D2.json
-rw-------@   1 zero-suminc.  staff    730 Nov 19 12:41 D3.json
-rw-------@   1 zero-suminc.  staff    778 Nov 19 12:41 D4.json
-rw-------@   1 zero-suminc.  staff    730 Nov 19 12:41 D5.json
-rw-------@   1 zero-suminc.  staff    778 Nov 19 12:41 D6.json
-rw-------@   1 zero-suminc.  staff    778 Nov 19 12:41 D7.json
-rw-------@   1 zero-suminc.  staff    810 Nov 19 12:41 D8.json
-rw-------@   1 zero-suminc.  staff    800 Nov 19 12:41 E1.json
-rw-------@   1 zero-suminc.  staff    851 Nov 19 12:41 E2.json
-rw-------@   1 zero-suminc.  staff    817 Nov 19 12:41 E3.json
-rw-------@   1 zero-suminc.  staff    783 Nov 19 12:41 E4.json
-rw-------@   1 zero-suminc.  staff    787 Nov 19 12:41 F1.json
-rw-------@   1 zero-suminc.  staff    576 Nov 20 02:27 F2.json
-rw-------@   1 zero-suminc.  staff    912 Nov 19 12:41 G1.json
-rw-------@   1 zero-suminc.  staff    962 Nov 19 12:41 G2.json
-rw-------@   1 zero-suminc.  staff    852 Nov 19 12:41 H1.json
-rw-------@   1 zero-suminc.  staff    912 Nov 19 12:41 H2.json
-rw-------@   1 zero-suminc.  staff    822 Nov 19 12:41 HG1.json
-rw-------@   1 zero-suminc.  staff    581 Nov 20 00:32 HG2.json
-rw-------@   1 zero-suminc.  staff    822 Nov 19 12:41 HG3.json
-rw-------@   1 zero-suminc.  staff    822 Nov 19 12:41 HG4.json
-rw-------@   1 zero-suminc.  staff    798 Nov 19 12:41 HG5.json
-rw-------@   1 zero-suminc.  staff    817 Nov 19 12:41 HG6.json
-rw-------@   1 zero-suminc.  staff    874 Nov 19 12:41 HG7.json
-rw-------@   1 zero-suminc.  staff    760 Nov 19 12:41 HG8.json
-rw-------@   1 zero-suminc.  staff    855 Nov 19 12:41 HG9.json
-rw-------@   1 zero-suminc.  staff    905 Nov 19 12:41 I1.json
-rw-------@   1 zero-suminc.  staff    779 Nov 19 12:41 I2.json
-rw-------@   1 zero-suminc.  staff    757 Nov 19 12:41 I3.json
-rw-------@   1 zero-suminc.  staff    808 Nov 19 12:41 I4.json
-rw-------@   1 zero-suminc.  staff    861 Nov 19 12:41 J1.json
-rw-------@   1 zero-suminc.  staff    895 Nov 19 12:41 K1.json
-rw-------@   1 zero-suminc.  staff   3136 Nov 19 12:41 _core.json
drwxr-xr-x@ 677 zero-suminc.  staff  21664 Nov 20 05:05 transcripts

 succeeded in 18ms:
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

 succeeded in 27ms:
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
   126  
   127  def qc_ok(qc: dict, *rubrics: str) -> tuple[bool, list[str]]:
   128      es = qc_checks(qc, *rubrics)
   129      bad = [f"{c.get('id')}: {c.get('detail')}" for c in es if not c.get("pass")]
   130      return (bool(es) and not bad), bad
   131  
   132  
   133  def count_words(s: str) -> int:
   134      return len(re.findall(r"[A-Za-z0-9'’\-]+", s))
   135  
   136  
   137  def pytest_part(ctx, name: str, *paths: str, min_tests: int = 1, extra: tuple = (), require: tuple = ()) -> tuple[str, bool, str]:
   138      """Run pytest over `paths` (uv, python 3.12) and return a part. It passes only when pytest exits 0, at least `min_tests`
   139      passed, NO test was skipped, expected-failed, deselected or errored (a green run that did not run a test proves nothing
   140      about it), and every name in `require` is the name of a test that PASSED in this run. A `require` entry is a test
   141      function name, or a node-id fragment such as `test_b2.py::VersionTwo::test_x`. A caller that knows which tests its row
   142      needs names them: fifteen unrelated passing tests cannot stand in for the planted-mutation tests (RUBRIC B1 to B5)."""
   143      argv = ["uv", "run", "--no-project", "--python", "3.12", "--with", "pytest", "python", "-m", "pytest", "-q", "-p", "no:cacheprovider",
   144              "-rA", *extra, *paths]
   145      c = ctx.sh(argv, timeout=900)
   146      m = re.search(r"(\d+) passed", c.out)
   147      f = re.search(r"(\d+) failed", c.out)
   148      n = int(m.group(1)) if m else 0
   149      failed = re.findall(r"^FAILED (\S+)", c.out, re.M)
   150      passed_ids = re.findall(r"^PASSED (\S+)", c.out, re.M)
   151      passed_names = {i.split("::")[-1].split("[")[0] for i in passed_ids}
   152      not_run = {k: int(v) for v, k in re.findall(r"(\d+) (skipped|xfailed|xpassed|deselected|errors?)\b", c.out)}
   153      missing = [r for r in require if r not in passed_names and not any(r in i for i in passed_ids)]
   154      ok = c.rc == 0 and n >= min_tests and not f and not not_run and not missing
   155      detail = f"{n} passed" + (f", {f.group(1)} failed: {', '.join(x.split('::')[-1] for x in failed[:3])}" if f else "")
   156      if not_run:
   157          detail += f"; not run or not clean: {not_run}"
   158      if require:
   159          detail += f"; named tests passed {len(require) - len(missing)}/{len(require)}" + (f", missing {missing[:4]}" if missing else "")
   160      return (name, ok, detail + f"; exit {c.rc}")
   161  
   162  
   163  def cmd_json(cmd):

 succeeded in 27ms:
03-pipelines/qc/checks.py:28:def squash(w: str) -> str:
03-pipelines/qc/checks.py:32:def chk(cid: str, rubric: str, name: str, ok: bool, value=None, limit=None, detail: str = "", *, level: str = "required") -> dict:
03-pipelines/qc/checks.py:37:def _run(argv: list[str], timeout: float = 600) -> subprocess.CompletedProcess:
03-pipelines/qc/checks.py:42:def probe(path: Path) -> dict:
03-pipelines/qc/checks.py:56:def corner_text(final: Path, work: Path, times: tuple[float, ...] = (0.5, 8.0, 15.0)) -> dict[str, str]:
03-pipelines/qc/checks.py:81:def container_checks(info: dict, proxy: dict | None, proxy_size: int | None, *, corners: dict[str, str] | None = None,
03-pipelines/qc/checks.py:116:def container(final: Path, proxy: Path | None, *, work: Path | None = None, lo: float = 20.0, hi: float = 45.0) -> list[dict]:
03-pipelines/qc/checks.py:124:def _filter_log(final: Path, vf: str | None = None, af: str | None = None) -> str:
03-pipelines/qc/checks.py:134:def silences(final: Path, db: float = -50.0, d: float = 0.3) -> list[tuple[float, float]]:
03-pipelines/qc/checks.py:144:def frame_changes(final: Path, *, fps: int = 6, w: int = 54, h: int = 96, pix_delta: int = 12, share: float = 0.02) -> list[float]:
03-pipelines/qc/checks.py:158:def cuts(final: Path, edl: dict, words: list[dict], dur: float) -> list[dict]:
03-pipelines/qc/checks.py:189:def repeat_stats(segments: list[dict]) -> tuple[float, dict]:
03-pipelines/qc/checks.py:201:def edit_distance(a: list[str], b: list[str]) -> int:
03-pipelines/qc/checks.py:211:def percentile(xs: list[float], p: float) -> float:
03-pipelines/qc/checks.py:220:def align_cues(cues: list[dict], hyp: list[dict]) -> list[tuple[dict, dict | None]]:
03-pipelines/qc/checks.py:230:def onset_check(cues: list[dict], loud: list[float], hop: float = 0.01, thr: float = -46.0, pause: float = 0.15) -> list[float]:
03-pipelines/qc/checks.py:249:def parse_vtt(text: str) -> list[dict]:
03-pipelines/qc/checks.py:257:def vtt_check(vtt_text: str | None, cues: list[dict]) -> dict:
03-pipelines/qc/checks.py:274:def schedule_checks(schedule: dict | None, cues: list[dict]) -> list[dict]:
03-pipelines/qc/checks.py:292:def safe_zone_check(frames: list[dict], band: dict) -> dict:
03-pipelines/qc/checks.py:303:def contrast_check(frames: list[dict]) -> dict:
03-pipelines/qc/checks.py:311:def font_check(size: int, heights: list[int]) -> dict:
03-pipelines/qc/checks.py:316:def overlap_frame_check(visible: list[dict], overlap: list[dict]) -> dict:
03-pipelines/qc/checks.py:324:def ocr_phrase_check(reads: list[dict], need: float = 0.85) -> dict:
03-pipelines/qc/checks.py:327:    def extra(r):
03-pipelines/qc/checks.py:339:def _pixel_batch(final: Path, times: list[float], region: str, work: Path, name: str) -> list[dict]:
03-pipelines/qc/checks.py:352:def _pixels_by_zone(final: Path, times: list[float], q_start: float, work: Path, tag: str) -> list[dict]:
03-pipelines/qc/checks.py:361:def ocr_chunk(final: Path, t: float, titled: bool, work: Path) -> str:
03-pipelines/qc/checks.py:371:def captions(final: Path, cues: list[dict], hyp: list[dict], loud: list[float], *, brand: dict, zones: dict, work: Path,
03-pipelines/qc/checks.py:436:def ocr_frame(video: Path, t: float, region: tuple[int, int, int, int], work: Path) -> str:
03-pipelines/qc/checks.py:445:def _fuzzy(text: str, want: str) -> float:
03-pipelines/qc/checks.py:456:def day_label_match(text: str, day: int) -> tuple[bool, bool]:
03-pipelines/qc/checks.py:464:def read_day_label(final: Path, day: int, work: Path, times: tuple[float, ...] = (2.0, 2.5, 3.0, 1.5)) -> tuple[list[str], bool, bool]:
03-pipelines/qc/checks.py:487:def frame_stdev(video: Path, t: float) -> float:
03-pipelines/qc/checks.py:493:def first_frame_checks(final: Path, work: Path, ask=None, local: bool = False) -> list[dict]:
03-pipelines/qc/checks.py:524:def no_begging_check(parts: dict[str, str]) -> dict:
03-pipelines/qc/checks.py:530:def hook_and_ending(final: Path, *, hook: str, day: int, question: str, first_word_s: float, last_word_e: float, dur: float,
03-pipelines/qc/checks.py:557:def audio(m: dict) -> list[dict]:
03-pipelines/qc/checks.py:565:def voiced_window(loud: list[float], s: float, e: float, floor_db: float, hop: float = 0.01) -> float:
03-pipelines/qc/checks.py:570:def quiet_words(cues: list[dict], hyp: list[dict], loud: list[float], *, decisions: list[dict] | None = None) -> dict:
03-pipelines/qc/checks.py:590:def removed_words_problems(edl: dict, takes: dict[str, dict]) -> tuple[list[dict], int]:
03-pipelines/qc/checks.py:620:def truth(cues, hyp, loud, *, decisions=None, edl: dict | None = None, takes: dict | None = None) -> tuple[list[dict], dict]:
03-pipelines/qc/checks.py:640:def publish_scan(code_root: Path) -> dict:
03-pipelines/qc/checks.py:654:def rules(texts: list[tuple[str, str]], *, brand_path: Path, claims_path: Path, frame_findings: list[str], frames_checked: int,
03-pipelines/qc/checks.py:661:    import hg7
03-pipelines/qc/checks.py:662:    pol = hg7.load_policy(str(brand_path), str(claims_path))
03-pipelines/qc/checks.py:665:        found += hg7.scan_text(t, pol, where)
03-pipelines/qc/checks.py:666:    price_hits = [f for f in found + frame_findings if "price" in f]
03-pipelines/qc/checks.py:667:    name_hits = [f for f in found + frame_findings if "name" in f]
03-pipelines/qc/checks.py:668:    promise = [f for f in found + frame_findings if "banned" in f]
03-pipelines/qc/checks.py:669:    ocr_missing = any(f.startswith("ocr") for f in frame_findings)
03-pipelines/qc/checks.py:676:           chk("rules.price", "D6", "rule 3: no price shown", not price_hits and not ocr_missing, f"{len(price_hits)} hits", "0", json.dumps(price_hits)[:300]),
03-pipelines/qc/checks.py:677:           chk("rules.name", "D6", "rule 6: no withheld product name", not name_hits and not ocr_missing, f"{len(name_hits)} hits", "0", json.dumps(name_hits)[:300])]
03-pipelines/qc/checks.py:711:def sensitive(s: dict, *, video_sha: str, duration: float, tick: dict | None = None) -> list[dict]:
03-pipelines/qc/checks.py:739:def summarize(checks: list[dict]) -> dict:
03-pipelines/qc/tests/test_checks.py:12:def curve(spans, total, loud=-20.0, quiet=-80.0):
03-pipelines/qc/tests/test_checks.py:20:def cue(w, s, e):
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
03-pipelines/qc/tests/test_checks.py:113:def ffprobe_doc(**over):
03-pipelines/qc/tests/test_checks.py:122:def by_id(checks):
03-pipelines/qc/tests/test_checks.py:129:    def run_(self, info=None, proxy="ok", size=3_000_000, corners=None):
03-pipelines/qc/tests/test_checks.py:134:    def test_clean_passes_everything(self):
03-pipelines/qc/tests/test_checks.py:137:    def test_each_doctored_property_fails_its_own_check(self):
03-pipelines/qc/tests/test_checks.py:148:    def test_missing_proxy_fails_and_oversize_proxy_fails(self):
03-pipelines/qc/tests/test_checks.py:152:    def test_watermark_text_or_unread_corners_fail(self):
03-pipelines/qc/tests/test_checks.py:157:    def test_mid_frame_vendor_mark_fails_but_caption_handles_do_not(self):
03-pipelines/qc/tests/test_checks.py:164:    def seg(self, take, line, text):
03-pipelines/qc/tests/test_checks.py:167:    def test_two_takes_of_one_line_fail(self):
03-pipelines/qc/tests/test_checks.py:171:    def test_near_identical_different_takes_have_high_similarity(self):
03-pipelines/qc/tests/test_checks.py:175:    def test_distinct_lines_pass(self):
03-pipelines/qc/tests/test_checks.py:184:    def test_empty_frame_fails_safe_zone(self):
03-pipelines/qc/tests/test_checks.py:189:    def test_outside_band_fails_inside_passes(self):
03-pipelines/qc/tests/test_checks.py:193:    def test_contrast_uses_each_frame_and_fails_on_a_missing_read(self):
03-pipelines/qc/tests/test_checks.py:199:    def test_font_check(self):
03-pipelines/qc/tests/test_checks.py:204:    def test_overlap_frames_fail_on_three_rows_or_double_text(self):
03-pipelines/qc/tests/test_checks.py:211:    def test_ocr_phrase_threshold(self):
03-pipelines/qc/tests/test_checks.py:218:    def test_ocr_text_left_over_from_another_chunk_fails_at_once(self):
03-pipelines/qc/tests/test_checks.py:227:def vtt_of(cues):
03-pipelines/qc/tests/test_checks.py:237:    def test_vtt_matches_and_detects_a_changed_word_or_time(self):
03-pipelines/qc/tests/test_checks.py:244:    def chunks(self, overlap=False):
03-pipelines/qc/tests/test_checks.py:248:    def test_schedule_passes_when_clean(self):
03-pipelines/qc/tests/test_checks.py:252:    def test_overlapping_chunks_fail(self):
03-pipelines/qc/tests/test_checks.py:255:    def test_wrong_words_or_no_schedule_fail(self):
03-pipelines/qc/tests/test_checks.py:262:    def test_late_chunk_is_a_warning(self):
03-pipelines/qc/tests/test_checks.py:271:    def test_day_label_strict_vs_loose(self):
03-pipelines/qc/tests/test_checks.py:278:    def test_begging_in_any_part_fails(self):
03-pipelines/qc/tests/test_checks.py:283:    def test_first_frame_goes_to_a_person_when_jev_is_down(self):
03-pipelines/qc/tests/test_checks.py:284:        def down(*a, **k):
03-pipelines/qc/tests/test_checks.py:294:    def test_local_only_first_frame_never_asks_jev(self):
03-pipelines/qc/tests/test_checks.py:296:        def boom(*a, **k):
03-pipelines/qc/tests/test_checks.py:307:    def test_jev_ask_refuses_images_when_local_only(self):
03-pipelines/qc/tests/test_checks.py:319:    def take(self):
03-pipelines/qc/tests/test_checks.py:322:    def edl(self, removed):
03-pipelines/qc/tests/test_checks.py:326:    def test_recorded_filler_is_fine(self):
03-pipelines/qc/tests/test_checks.py:330:    def test_unrecorded_word_is_a_problem(self):
03-pipelines/qc/tests/test_checks.py:334:    def test_negation_or_undecided_content_is_a_problem(self):
03-pipelines/qc/tests/test_checks.py:344:    def test_missing_take_is_a_problem(self):
03-pipelines/qc/tests/test_checks.py:350:    def test_real_code_is_clean(self):
03-pipelines/qc/tests/test_checks.py:355:    def test_network_import_and_posting_host_are_found(self):
03-pipelines/qc/tests/test_checks.py:366:    def scan(self, **over):
03-pipelines/qc/tests/test_checks.py:372:    def run_(self, s, tick=None):
03-pipelines/qc/tests/test_checks.py:375:    def test_clean_scan_passes_but_the_tick_is_still_human(self):
03-pipelines/qc/tests/test_checks.py:381:    def test_scan_of_another_file_fails(self):
03-pipelines/qc/tests/test_checks.py:384:    def test_short_or_partial_coverage_fails(self):
03-pipelines/qc/tests/test_checks.py:388:    def test_jev_gap_fails(self):
03-pipelines/qc/tests/test_checks.py:392:    def test_excerpt_residual_or_missing_record_fails(self):
03-pipelines/qc/tests/test_checks.py:396:    def test_only_a_verified_tick_turns_the_tick_on(self):
03-pipelines/qc/tests/test_checks.py:411:        def __init__(self, second):
03-pipelines/qc/tests/test_checks.py:414:        def scan_text(self, text, pol, where):
03-pipelines/qc/tests/test_checks.py:417:    def test_only_banned_phrase_frame_hits_are_second_read_and_non_frame_findings_stay(self):
03-pipelines/qc/tests/test_checks.py:427:    def test_a_price_hit_needs_a_second_read_and_a_real_price_stands(self):
03-pipelines/qc/tests/test_checks.py:434:            def __init__(self, text):
03-pipelines/qc/tests/test_checks.py:437:            def scan_text(self, t, pol, where):
03-pipelines/qc/tests/test_tick.py:20:def request(video: Path, ref: str = "cut-day01") -> dict:
03-pipelines/qc/tests/test_tick.py:29:    def setUp(self):
03-pipelines/qc/tests/test_tick.py:46:    def tearDown(self):
03-pipelines/qc/tests/test_tick.py:49:    def tick(self, video):
03-pipelines/qc/tests/test_tick.py:52:    def register(self, video, ref="cut-day01"):
03-pipelines/qc/tests/test_tick.py:57:    def card(self, d, ts_k=1):
03-pipelines/qc/tests/test_tick.py:62:    def reply(self, d, card_ts, user=DEVIN, text=None):
03-pipelines/qc/tests/test_tick.py:69:    def test_nothing_registered_is_not_ticked(self):
03-pipelines/qc/tests/test_tick.py:74:    def test_a_person_approving_the_exact_video_ticks_it(self):
03-pipelines/qc/tests/test_tick.py:82:    def test_registered_without_a_reply_is_not_ticked(self):
03-pipelines/qc/tests/test_tick.py:87:    def test_approval_of_v1_does_not_tick_v2_and_a_newer_registration_supersedes(self):
03-pipelines/qc/tests/test_tick.py:95:    def test_changed_bytes_after_approval_are_not_ticked(self):
03-pipelines/qc/tests/test_tick.py:101:    def test_a_file_named_tick_json_beside_the_video_changes_nothing(self):
03-pipelines/qc/tests/test_tick.py:106:    def test_a_reply_from_someone_who_may_not_decide_is_not_ticked(self):
03-pipelines/qc/tests/test_tick.py:113:    def test_a_forged_approval_row_with_no_audit_record_is_not_ticked(self):
03-pipelines/qc/tests/test_tick.py:128:    def test_no_store_never_ticks_and_a_broken_store_does_not_crash(self):
03-pipelines/verify/tests/test_verify.py:23:def mkrow(i, w=1, kind="row"):
03-pipelines/verify/tests/test_verify.py:27:def rec(passed=True, points=0, **kw):
03-pipelines/verify/tests/test_verify.py:34:    def setUp(self):
03-pipelines/verify/tests/test_verify.py:48:    def session(self, out, model="gpt-6.1-sol", sandbox="read-only", complete=True, sid=None):
03-pipelines/verify/tests/test_verify.py:62:    def put(self, rel, text):
03-pipelines/verify/tests/test_verify.py:70:    def test_real_rubric_is_100_points_and_nine_gates(self):
03-pipelines/verify/tests/test_verify.py:76:    def test_a_dropped_row_is_refused(self):
03-pipelines/verify/tests/test_verify.py:86:    def test_a_missing_gate_is_refused(self):
03-pipelines/verify/tests/test_verify.py:96:    def test_moving_points_between_rows_is_refused(self):
03-pipelines/verify/tests/test_verify.py:109:    def setUp(self):
03-pipelines/verify/tests/test_verify.py:114:    def test_all_green_passes(self):
03-pipelines/verify/tests/test_verify.py:118:    def test_97_fails_even_with_gates_green(self):
03-pipelines/verify/tests/test_verify.py:124:    def test_98_passes_at_the_mark(self):
03-pipelines/verify/tests/test_verify.py:128:    def test_a_red_gate_fails_a_perfect_score(self):
03-pipelines/verify/tests/test_verify.py:135:    def test_an_open_block_fails_a_perfect_score(self):
03-pipelines/verify/tests/test_verify.py:138:    def test_a_row_that_did_not_run_is_not_a_pass(self):
03-pipelines/verify/tests/test_verify.py:142:    def test_waiting_is_zero_and_listed(self):
03-pipelines/verify/tests/test_verify.py:148:    def test_an_astra_gap_over_two_fails_the_run_at_98(self):
03-pipelines/verify/tests/test_verify.py:165:    def test_scorecard_has_one_row_per_id(self):
03-pipelines/verify/tests/test_verify.py:178:    def review(self, rid="Z1", body="print(1)\n", verdict="clean", model="gpt-6.1-sol", sandbox="read-only", model_out=None, confirm=False):
03-pipelines/verify/tests/test_verify.py:194:    def test_a_reviewed_check_is_accepted(self):
03-pipelines/verify/tests/test_verify.py:198:    def test_no_record_scores_zero(self):
03-pipelines/verify/tests/test_verify.py:205:    def test_one_changed_byte_voids_the_record(self):
03-pipelines/verify/tests/test_verify.py:212:    def test_token_only_in_the_prompt_does_not_count(self):
03-pipelines/verify/tests/test_verify.py:221:    def test_a_transcript_that_changed_voids_the_record(self):
03-pipelines/verify/tests/test_verify.py:227:    def test_other_model_or_writable_sandbox_is_refused(self):
03-pipelines/verify/tests/test_verify.py:233:    def test_fixed_after_escalation_needs_closed_findings(self):
03-pipelines/verify/tests/test_verify.py:251:    def test_escalation_without_a_confirmation_review_of_the_final_bytes_is_refused(self):
03-pipelines/verify/tests/test_verify.py:259:    def test_a_transcript_with_no_stored_session_is_refused(self):
03-pipelines/verify/tests/test_verify.py:266:    def test_a_transcript_whose_final_message_differs_from_the_stored_one_is_refused(self):
03-pipelines/verify/tests/test_verify.py:278:    def test_a_real_codex_tail_with_hook_lines_and_a_repeated_message_authenticates(self):
03-pipelines/verify/tests/test_verify.py:286:    def test_a_session_store_inside_the_audited_repo_is_refused(self):
03-pipelines/verify/tests/test_verify.py:299:    def test_a_rollout_that_links_out_of_the_store_into_the_repo_is_refused(self):
03-pipelines/verify/tests/test_verify.py:310:    def test_a_stored_session_that_never_completed_is_refused(self):
03-pipelines/verify/tests/test_verify.py:319:    def test_run_check_scores_zero_for_a_changed_check_and_full_points_when_reviewed(self):
03-pipelines/verify/tests/test_verify.py:320:        rel = self.review(rid="Z7", body="def run(ctx):\n    return ctx.passed('fine')\n")
03-pipelines/verify/tests/test_verify.py:335:            (self.root / rel).write_text("def run(ctx):\n    return ctx.passed('changed')\n", encoding="utf-8")
03-pipelines/verify/tests/test_verify.py:343:    def test_waiting_on_a_person_beats_a_machine_pass(self):
03-pipelines/verify/tests/test_verify.py:344:        rel = self.review(rid="Z8", body="def run(ctx):\n    return {'passed': True, 'waiting_on_person': ['tick'], 'observed': 'x'}\n")
03-pipelines/verify/tests/test_verify.py:352:    def test_a_string_false_is_not_a_pass(self):
03-pipelines/verify/tests/test_verify.py:353:        self.review(rid="Z9", body="def run(ctx):\n    return {'passed': 'false', 'observed': 'x'}\n")
03-pipelines/verify/tests/test_verify.py:361:    def test_a_human_row_needs_its_reverified_records_even_when_the_check_passes(self):
03-pipelines/verify/tests/test_verify.py:362:        self.review(rid="I3", body="def run(ctx):\n    return ctx.passed('fine')\n")
03-pipelines/verify/tests/test_verify.py:375:    def test_a_changed_core_file_voids_the_core_record(self):
03-pipelines/verify/tests/test_verify.py:389:    def setUp(self):
03-pipelines/verify/tests/test_verify.py:394:    def test_every_link_resolves_and_hashes(self):
03-pipelines/verify/tests/test_verify.py:401:    def test_a_changed_file_fails_the_check(self):
03-pipelines/verify/tests/test_verify.py:406:    def test_a_deleted_file_fails_the_check(self):
03-pipelines/verify/tests/test_verify.py:413:    def test_a_new_unlisted_file_fails_the_check(self):
03-pipelines/verify/tests/test_verify.py:418:    def test_digest_moves_with_one_byte_and_not_with_order(self):
03-pipelines/verify/tests/test_verify.py:424:    def test_the_index_files_are_not_part_of_the_digest(self):
03-pipelines/verify/tests/test_verify.py:429:    def test_evidence_links_resolve_by_relative_path(self):
03-pipelines/verify/tests/test_verify.py:441:    def setUp(self):
03-pipelines/verify/tests/test_verify.py:450:    def reader(self, msgs):
03-pipelines/verify/tests/test_verify.py:453:    def msg(self, text=None, **kw):
03-pipelines/verify/tests/test_verify.py:458:    def test_a_real_reply_is_recorded_and_reverified(self):
03-pipelines/verify/tests/test_verify.py:464:    def test_forgeries_are_refused(self):
03-pipelines/verify/tests/test_verify.py:477:    def test_a_reply_outside_a_logged_card_thread_is_refused(self):
03-pipelines/verify/tests/test_verify.py:481:    def test_a_missing_bound_file_fails_closed(self):
03-pipelines/verify/tests/test_verify.py:486:    def test_a_file_changed_after_the_record_voids_it(self):
03-pipelines/verify/tests/test_verify.py:492:    def test_a_hand_written_row_without_slack_proof_is_not_a_record(self):
03-pipelines/verify/tests/test_verify.py:499:    def test_a_person_not_allowed_for_the_record_is_refused(self):
03-pipelines/verify/tests/test_verify.py:506:    def test_unknown_record_id_is_refused(self):
03-pipelines/verify/tests/test_verify.py:523:    def test_parse_fixes_reads_severity_and_status(self):
03-pipelines/verify/tests/test_verify.py:532:    def test_open_and_partial_blocks_are_the_ones_that_fail_the_gate(self):
03-pipelines/verify/tests/test_verify.py:540:    def test_a_later_row_supersedes_an_earlier_one(self):
03-pipelines/verify/tests/test_verify.py:544:    def test_review_row_needs_model_sandbox_exit_and_answer(self):
03-pipelines/verify/tests/test_verify.py:554:    def test_rerun_bullets_become_open_findings(self):
03-pipelines/verify/tests/test_verify.py:559:    def test_unfinished_verdicts_never_read_as_fixed(self):
03-pipelines/verify/tests/test_verify.py:564:    def test_final_answer_excludes_the_prompt_and_needs_text(self):
03-pipelines/verify/tests/test_verify.py:570:    def test_a_headerless_table_and_a_verdict_with_no_fix(self):
03-pipelines/verify/tests/test_verify.py:576:    def test_a_usage_footer_alone_is_not_a_final_answer(self):
03-pipelines/verify/tests/test_verify.py:584:    def test_a_sol_block_with_no_fixes_row_is_open(self):
03-pipelines/verify/tests/test_verify.py:589:    def test_a_damaged_findings_line_fails_closed(self):
03-pipelines/verify/tests/test_verify.py:593:    def test_tracked_blocks_name_real_rubric_rows(self):
03-pipelines/verify/tests/test_verify.py:602:    def make(self, pk="P01", body="x = 1\n", final=None, bad_token=False):
03-pipelines/verify/tests/test_verify.py:614:    def test_a_record_that_names_the_manifest_token_binds_the_bytes(self):
03-pipelines/verify/tests/test_verify.py:619:    def test_a_missing_record_binds_nothing_and_is_not_an_error(self):
03-pipelines/verify/tests/test_verify.py:625:    def test_a_changed_reviewed_file_voids_the_record(self):
03-pipelines/verify/tests/test_verify.py:634:    def test_a_transcript_that_does_not_print_the_token_is_refused(self):
03-pipelines/verify/tests/test_verify.py:638:    def test_a_transcript_with_a_finding_is_refused(self):
03-pipelines/verify/tests/test_verify.py:642:    def test_an_edited_manifest_is_refused(self):
03-pipelines/verify/tests/test_verify.py:650:    def test_a_path_outside_the_repo_is_refused(self):
03-pipelines/verify/tests/test_verify.py:658:    def test_source_binding_findings_close_only_when_every_package_is_bound(self):
03-pipelines/verify/tests/test_verify.py:664:    def test_a_round_fix_row_updates_a_ledger_finding_by_id(self):
03-pipelines/verify/tests/test_verify.py:674:    def test_parse_answer_and_independence(self):
03-pipelines/verify/tests/test_verify.py:682:    def test_the_run_log_may_grow_after_launch_but_its_first_lines_stay_bound(self):
03-pipelines/verify/tests/test_verify.py:695:    def rows(self):
03-pipelines/verify/tests/test_verify.py:698:    def test_a_code_pass_over_an_astra_fail_is_a_violation(self):
03-pipelines/verify/tests/test_verify.py:705:    def test_matching_scores_have_no_differences_and_self_row_is_skipped(self):
03-pipelines/verify/tests/test_verify.py:711:    def test_a_difference_without_a_code_reason_is_unexplained(self):
03-pipelines/verify/tests/test_verify.py:717:    def test_a_waiting_row_is_explained_by_the_person(self):
03-pipelines/verify/tests/test_verify.py:724:    def test_a_code_gate_zero_is_explained_by_the_gate(self):
03-pipelines/verify/tests/test_verify.py:730:    def test_read_returns_none_for_a_missing_scorecard(self):
03-pipelines/verify/tests/test_verify.py:737:    def test_clear_outputs_deletes_only_verifier_outputs(self):
03-pipelines/verify/tests/test_verify.py:749:    def test_ctx_derives_a_and_o_from_the_run_name(self):
03-pipelines/verify/tests/test_verify.py:763:    def test_a_bad_run_name_is_refused(self):
03-pipelines/verify/tests/test_verify.py:768:    def test_clear_outputs_follows_the_run_name_and_keeps_the_pilot_record(self):
03-pipelines/verify/tests/test_verify.py:777:    def test_paths_follow_the_run_name(self):
03-pipelines/verify/tests/test_verify.py:783:def _np():
03-pipelines/verify/tests/test_verify.py:789:    def ctx(self, dec=None):
03-pipelines/verify/tests/test_verify.py:795:    def test_a_bare_ledger_row_cannot_pass_a_human_row(self):
03-pipelines/verify/tests/test_verify.py:799:    def test_an_external_carrier_the_check_re_verified_clears_the_wait(self):
03-pipelines/verify/tests/test_verify.py:803:    def test_an_external_carrier_does_not_hide_a_pending_approval(self):
03-pipelines/verify/tests/test_verify.py:807:    def test_a_failed_machine_part_fails_before_any_wait(self):
03-pipelines/verify/tests/test_verify.py:814:    def test_redact_argv_hides_the_value_after_a_credential_flag(self):
03-pipelines/verify/tests/test_verify.py:822:    def test_the_approval_digest_binds_the_statement_and_the_approvers(self):
03-pipelines/verify/tests/test_verify.py:832:    def test_a_second_run_on_the_same_root_is_refused(self):
03-pipelines/verify/tests/test_verify.py:841:    def test_a_duplicate_disposition_id_is_an_open_block_and_counts_are_by_distinct_id(self):
03-pipelines/verify/tests/test_verify.py:851:    def test_a_clean_environment_pass_clears_the_command_cache(self):
03-pipelines/verify/tests/test_verify.py:861:    def frame(self, y0, y1, x0=200, x1=800):
03-pipelines/verify/tests/test_verify.py:867:    def test_a_caption_block_inside_the_band_is_measured(self):
03-pipelines/verify/tests/test_verify.py:874:    def test_a_small_font_is_measured_as_small(self):
03-pipelines/verify/tests/test_verify.py:878:    def test_ink_outside_the_band_is_not_a_caption(self):
03-pipelines/verify/tests/test_verify.py:881:    def test_low_contrast_text_fails_the_contrast_bar(self):
03-pipelines/verify/tests/test_verify.py:889:    def test_cues_and_onsets(self):
03-pipelines/verify/tests/test_verify.py:904:    def test_a_second_caption_line_below_the_band_is_ink_outside_the_band(self):
03-pipelines/verify/tests/test_verify.py:914:    def test_a_cue_with_no_hour_field_is_read(self):
03-pipelines/verify/tests/test_verify.py:923:    def __init__(self, out, ok=True):
03-pipelines/verify/tests/test_verify.py:926:    def sh(self, argv, **kw):
03-pipelines/verify/tests/test_verify.py:931:    def img(self):
03-pipelines/verify/tests/test_verify.py:934:    def test_the_caption_read_back_is_scored_against_the_cue_text(self):
03-pipelines/verify/tests/test_verify.py:942:    def test_a_failed_ocr_and_a_frame_with_no_caption_are_not_reads(self):
03-pipelines/verify/tests/test_verify.py:951:    def ctx(self):
03-pipelines/verify/tests/test_verify.py:956:    def pack(self, entries, sha_of_final=True, final=b"not really a video"):
03-pipelines/verify/tests/test_verify.py:963:    def all_pass(self, rubric):
03-pipelines/verify/tests/test_verify.py:966:    def test_every_pinned_qc_entry_names_the_measurement_that_covers_it(self):
03-pipelines/verify/tests/test_verify.py:971:    def test_a_producer_qc_of_all_passes_does_not_make_a_container_pass(self):
03-pipelines/verify/tests/test_verify.py:982:    def test_a_producer_failure_a_missing_entry_and_a_stale_hash_each_fail_the_part(self):
03-pipelines/verify/tests/test_verify.py:992:    def test_a_required_entry_with_no_named_measurement_fails_the_part(self):
03-pipelines/verify/tests/test_verify.py:1003:    def test_a_black_wrong_size_video_fails_the_measured_container_parts(self):
03-pipelines/verify/tests/test_verify.py:1022:    def setUp(self):
03-pipelines/verify/tests/test_verify.py:1028:    def ctx(self):
03-pipelines/verify/tests/test_verify.py:1033:    def run_part(self, body, **kw):
03-pipelines/verify/tests/test_verify.py:1037:    GOOD = "def test_alpha():\n    assert True\n\ndef test_beta():\n    assert True\n"
03-pipelines/verify/tests/test_verify.py:1039:    def test_the_named_tests_must_have_run_and_passed(self):
03-pipelines/verify/tests/test_verify.py:1046:    def test_a_skipped_or_expected_failed_named_test_is_not_a_pass(self):
03-pipelines/verify/tests/test_verify.py:1047:        body = ("import pytest\n\ndef test_alpha():\n    assert True\n\n@pytest.mark.skip(reason='later')\ndef test_beta():\n    assert False\n")
03-pipelines/verify/tests/test_verify.py:1050:        body = "def test_alpha():\n    assert True\n"
03-pipelines/verify/tests/test_verify.py:1054:    def test_a_failing_test_fails_the_part_even_when_the_named_ones_passed(self):
03-pipelines/verify/tests/test_verify.py:1055:        body = self.GOOD + "\ndef test_broken():\n    assert False\n"
03-pipelines/verify/tests/test_verify.py:1059:    def test_every_row_that_runs_pytest_names_its_tests(self):
03-pipelines/verify/tests/test_verify.py:1072:    def load(self):
03-pipelines/verify/tests/test_verify.py:1078:    def receipts(self, text):
03-pipelines/verify/tests/test_verify.py:1084:    def test_a_connection_to_an_address_a_denied_host_resolved_to_is_a_hit(self):
03-pipelines/verify/tests/test_verify.py:1088:    def test_a_clean_receipt_has_no_hit(self):
03-pipelines/verify/tests/test_verify.py:1092:    def test_an_unparsable_resolved_line_is_a_hit(self):
03-pipelines/verify/tests/test_verify.py:1100:    def test_a_locked_root_exits_2_with_a_message(self):
03-pipelines/verify/tests/test_verify.py:1116:    def test_the_return_code_of_run_all_is_the_exit_code(self):
03-pipelines/verify/tests/test_verify.py:1131:    def setUp(self):
03-pipelines/verify/tests/test_verify.py:1138:    def run_it(self, **kw):
03-pipelines/verify/tests/test_verify.py:1141:    def test_a_full_run_starts_from_empty_outputs_and_emits_a_failing_score(self):
03-pipelines/verify/tests/test_verify.py:1151:    def test_a_second_full_run_is_refused_while_the_first_holds_the_root(self):
03-pipelines/verify/tests/test_verify.py:1161:    def ctx(self):
03-pipelines/verify/tests/test_verify.py:1166:    def test_no_pack_for_the_type_fails(self):
03-pipelines/verify/tests/test_verify.py:1171:    def test_a_named_example_with_no_pack_judging_its_bytes_fails(self):
03-pipelines/verify/tests/test_verify.py:1176:    def test_an_empty_example_list_fails(self):

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 01-plan/RUBRIC.md 1 100' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 24ms:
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
    56  
    57  | ID | Pts | Observable check | Proof artefact | Judge |
    58  |---|---|---|---|---|
    59  | C1 | 3 | Intel ran on real data from at least 20 watchlist creators (proposed list approved by a person) and 3 or more source types. Outlier rule holds (median of other uploads, 5 or more peers, 3 days old or more, 2x and 10x flags, "unavailable" on zero median). At least 30 outliers, 100 hooks typed into the 8 classes, 20 signals, 20 keywords, each with a source URL and a `rights_note`. A planted outlier is found; a planted fake is not. No TikTok scrape, no private IG scrape. | `O/intel/observations.jsonl`, `A/checks/C1.json` | CMD |
    60  | C2 | 4 | Eight scripts (Day 1 on 2026-11-23 to Day 8 on 2026-11-30), at least four pillars, each tied to a real event with a source link or human note. All pass `engine script lint` (hook 7 words or fewer, spoken hook 2 s or less, word count in range, real-question or stakes ending, no begging line, rules 2 to 7, `## Shots` block). Each has `critique.json` from Sol and Carbon with one accepted change or a stated reason. Blind panel (text): mean 4.4 or more, every dimension 4.0 or more, beats three slop scripts. | `O/week/day-01.md` to `day-08.md`, `O/week/scripts.json`, `A/blind/scripts/` | CMD plus PANEL |
    61  | C3 | 2 | Calendar has exactly 66 rows from 2026-11-23 to 2027-01-27 with pillar, milestone link (ZAB ticket), owner and status, in JSON and HTML. Day 1, soft launch (2027-01-14) and public launch (2027-01-27) rows are correct. Hours per person stay within 40, 15, 15 per week. | `O/calendar.json`, `O/calendar.html`, `A/checks/C3.json` | CMD |
    62  | C4 | 3 | `O/intel/digest.md` and `digest.html` hold 5 outliers with hook and why, 5 signals, 5 rising keywords, 3 AEO changes, 10 ranked ideas. Every item has a URL; `engine links check` finds zero dead links. Posted as a card to `#agent-inbox` (receipt recorded). Panel (text) passes the section 6.3 rule. | `O/intel/digest.md`, `A/blind/digest/` | CMD plus PANEL |
    63  
    64  ## D. Founder video (24)
    65  
    66  All D checks run on `O/day01/` (v1 and v2) from real rehearsal footage of 3 minutes or more with retakes. Synthetic TTS over a blank background fails.
    67  
    68  | ID | Pts | Observable check | Proof artefact | Judge |
    69  |---|---|---|---|---|
    70  | D1 | 2 | `ffprobe` of `final-9x16.mp4`: 1080x1920, H.264 high, yuv420p, constant 30 fps, AAC 48 kHz, 8-12 Mbps, duration 20-45 s, no watermark. `proxy-480.mp4` is 4 MB or less. Original footage is hashed and unchanged. | `O/day01/v1/qc.json`, `A/checks/D1.json` | CMD |
    71  | D2 | 3 | Every cut sits in silence. No dead air over 0.6 s. `blackdetect` and `freezedetect` empty. No repeated take (text similarity under 0.8 between kept segments). A visible change at least every 4 s. | `O/day01/v1/qc.json`, `edl.json` | CMD |
    72  | D3 | 4 | Re-transcribing the render gives word error rate 2% or less against captions. Caption offset median 80 ms or less and p95 200 ms or less. No zero or negative cue. The last spoken sentence is covered. At most two displayed lines. Every caption box inside the safe zone in every sampled frame. Font 56 px or more. Contrast 4.5:1 or more. | `O/day01/v1/qc.json`, `captions.vtt` | CMD |
    73  | D4 | 3 | First frame shows a face or the real object. On-screen hook 7 words or fewer, on screen by 0.5 s and until 1.5 s or later. First spoken word by 0.4 s. Day label present. Ending is a real question or stakes, never a follow request. | `O/day01/v1/qc.json`, `cut-sheet.md` | CMD plus Jev |
    74  | D5 | 2 | Two-pass loudnorm: integrated -14 LUFS +/- 1, true peak -1 dBTP or lower. Measured on the render, not the plan. | `O/day01/v1/qc.json` | CMD |
    75  | D6 | 4 | Truth and privacy. The quiet-word check compares original and post-cut transcripts; every lost content word has an editor decision; a seeded lost negation is caught. Every line traces to an event in the day log. The sensitive scan (2 fps frames, Jev image check plus OCR regex) finds zero unmasked hits and a planted secret frame is caught. `redactions.json` exists and a human ticked "I looked for anything private". Rules 1-9 pass. | `O/day01/v1/redactions.json`, `A/checks/D6.json`, `A/decisions.jsonl` | CMD plus Jev plus HUMAN (the tick) |
    76  | D7 | 3 | Twelve motion blocks exist in `06-templates/motion/`, each with `block.html`, `params.schema.json`, `reference.json` naming a real reference, and five-frame PNGs (0/25/50/75/100%). Each passes `npx hyperframes@0.9.70 check`. No linear tween on UI elements. Blocks read tokens from `05-brand/brand.json`; changing one token and re-rendering changes every block (rebrand test). Day 1 uses at least six blocks. | `06-templates/motion/*/`, `A/checks/D7.json` | CMD plus PANEL (stills pack) |
    77  | D8 | 3 | Review pack complete: all files in SPEC 3.4 P4. `review.html` runs offline and lets a reviewer replay 2 s either side of each cut, see IG and TikTok overlay crops, read the nine rules, and enter "restore the word at 00:12". A change request produces `v2` in 10 minutes or less (a one-caption change in 5 or less), v1 stays intact, and the v1 approval fails on v2. Unfamiliar-reviewer test: proof shot, rights line and both captions found in 90 s or less (timed record). A killed render replays to one canonical file. | `O/day01/v1/`, `O/day01/v2/`, `A/checks/D8.json` | CMD plus HUMAN (timed test) |
    78  
    79  ## E. Product film (8)
    80  
    81  | ID | Pts | Observable check | Proof artefact | Judge |
    82  |---|---|---|---|---|
    83  | E1 | 3 | `film-16x9.mp4` (45-75 s), `vertical-9x16.mp4` (15-30 s) and a 1:1 render exist, pass the container and loudness checks of D1 and D5, and carry captions in the safe zone. `scenes.json` holds editable scene sources. Correcting a scene from a reviewer note re-renders with all unaffected scenes frame-identical to v1 (`v2/`). | `O/product/`, `A/checks/E1.json` | CMD |
    84  | E2 | 3 | Recreated UI is labelled "simplified" on screen. `fidelity.md` maps each shown behaviour to a real capture, build SHA or version and an action receipt, with at least three product states; Jev finds every pair consistent. `claims.md` lists every claim with a person's tick. The film makes no revenue, ranking or result promise (Jev and Sol claim check). A prototype is not shown as a shipped feature. | `O/product/fidelity.md`, `claims.md`, `A/checks/E2.json` | CMD plus Jev plus HUMAN (claims tick) |
    85  | E3 | 1 | Name and price render only when `name_approved` and `price_approved` are true. The planted-name test (HG7) fails QC on the unapproved path. Canvas-made claims carry a project ID, export receipt and tool trace, or the claim is absent. | `A/checks/E3.json` | CMD |
    86  | E4 | 1 | At least one generative b-roll clip is used in `O/day01/` or `O/product/`. `generate cost` ran first and its output is in the ledger. Manifest holds job ID, model, credits and prompt. Jev finds no person and no UI in the clip. Weekly credit cap recorded. | `O/product/manifest.json`, `data/spend.jsonl`, `A/checks/E4.json` | CMD plus Jev |
    87  
    88  ## F. Stills (5)
    89  
    90  | ID | Pts | Observable check | Proof artefact | Judge |
    91  |---|---|---|---|---|
    92  | F1 | 3 | Six-slide carousel at 1080x1350. 30 words or fewer per slide, text 40 px or more, slide 1 headline 9 words or fewer, last slide a real question, `alt.json` describes the actual image, editable sources included. Panel (vision): passes section 6.3. | `O/stills/slide-01.png` to `slide-06.png`, `A/blind/carousel/` | CMD plus PANEL |
    93  | F2 | 2 | Three covers at 1080x1920 with the title inside the centre 1080x1350 zone. At 180x320 downscale and as a 160 px centred thumbnail the title is still readable (Jev reads it back exactly) and the event is identifiable. | `O/stills/cover-01.png` to `cover-03.png`, `A/checks/F2.json` | CMD plus Jev |
    94  
    95  ## G. AEO and email (8)
    96  
    97  | ID | Pts | Observable check | Proof artefact | Judge |
    98  |---|---|---|---|---|
    99  | G1 | 4 | The tracker reproduces the 2026-11-19 baseline denominators (Google AI Mode 5/16 visibility and 9/20 citations; Perplexity free UI 0/16 and 2/20). A missing engine stays missing, never zero. The AEO page for prompt 17 plus 2 more has question headings, a 40-60 word direct answer under each, FAQPage and Organization JSON-LD (`@id`, `logo`, `sameAs`), an evidence file, and a claims file with a person's tick. `engine aeo lint` and `npx aeo.js@latest check` pass on a local preview. Sol and Jev claim check finds no unsourced fact. Panel (text) passes. | `O/aeo/`, `A/blind/aeo/`, `A/checks/G1.json` | CMD plus PANEL plus HUMAN (claims tick) |
   100  | G2 | 4 | Warm `.eml` and cold `.eml` plus segment drafts pass `engine email lint` (plain text, one ask, one link at most, named sender, opt-out, postal address on cold, first line built from a public source URL, 150 or 120 words or fewer, no promise, no price). Recipients are fictional `.invalid`. Cold drafts carry `blocked_until: [ZAB-51, ZAB-40, ZAB-41]`. `engine send` is dry-run by default. A real-send test against an inert sink: no approval refused; changed address refused; suppressed recipient refused; one approval sends one message. SPF, DKIM, DMARC and unsubscribe-header preflight runs. Panel (text) passes. | `O/email/`, `A/blind/email/`, `A/checks/G2.json` | CMD plus PANEL |

codex
HG7 now scans every decoded frame and transcribes each shipped video’s audio. I’m checking the price matcher and planted QC controls next; either could still produce a wrong score.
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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/qc/checks.py 640 710' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/qc/tests/test_checks.py 300 450' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep '08-audit/checks/HG7.py' 08-audit/findings.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'whisper_model|lint_copy|lint-copy|write_' 03-pipelines/cut/common.py 06-templates/motion/_tools/mb" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 56ms:
   640  def publish_scan(code_root: Path) -> dict:
   641      """Rule 1, by evidence: no module under cut/ or qc/ (tests excluded) imports a network client or names a posting or billed-model host."""
   642      hits, n = [], 0
   643      for sub in ("cut", "qc"):
   644          for p in sorted((code_root / sub).glob("*.py")):
   645              n += 1
   646              txt = p.read_text(encoding="utf-8", errors="replace")
   647              for m in _PUBLISH_IMPORT.finditer(txt):
   648                  hits.append(f"{sub}/{p.name}: imports {m.group(1)}")
   649              for m in _PUBLISH_HOST.finditer(txt):
   650                  hits.append(f"{sub}/{p.name}: names host {m.group(0)}")
   651      return {"files": n, "hits": hits}
   652  
   653  
   654  def rules(texts: list[tuple[str, str]], *, brand_path: Path, claims_path: Path, frame_findings: list[str], frames_checked: int,
   655            sensitive: dict, rights: dict, ai_generated: bool, rehearsal: bool, postable: bool, consent: str | None, script: dict,
   656            code_root: Path, ai_person: dict | None = None) -> tuple[list[dict], list[dict]]:
   657      """(checks, the nine rules with status). Each rule rests on a check that can fail: regex over every text the viewer reads or hears,
   658      OCR over rendered frames, a static scan of the pipeline code, a Jev judgment of the first frame. A rule that only a person can judge
   659      on real footage (4, 5, 9) is a level `human` item, never a pass."""
   660      sys.path.insert(0, str(engine_root() / "06-templates" / "motion" / "_tools"))
   661      import hg7
   662      pol = hg7.load_policy(str(brand_path), str(claims_path))
   663      found = []
   664      for where, t in texts:
   665          found += hg7.scan_text(t, pol, where)
   666      price_hits = [f for f in found + frame_findings if "price" in f]
   667      name_hits = [f for f in found + frame_findings if "name" in f]
   668      promise = [f for f in found + frame_findings if "banned" in f]
   669      ocr_missing = any(f.startswith("ocr") for f in frame_findings)
   670      scan = publish_scan(code_root)
   671      lines = script.get("lines", [])
   672      traced = [l["id"] for l in lines if l.get("evidence_ref")]
   673      out = [chk("rules.publish_scan", "D6", "rule 1: no module in cut/ or qc/ imports a network client or names a posting host", not scan["hits"] and scan["files"] > 0,
   674                 f"{scan['files']} files scanned, {len(scan['hits'])} hits", "0", json.dumps(scan["hits"][:4])),
   675             chk("rules.promise", "D6", "rule 2: no promise or banned phrase", not promise and not ocr_missing, f"{len(promise)} hits", "0", json.dumps(promise)[:300]),
   676             chk("rules.price", "D6", "rule 3: no price shown", not price_hits and not ocr_missing, f"{len(price_hits)} hits", "0", json.dumps(price_hits)[:300]),
   677             chk("rules.name", "D6", "rule 6: no withheld product name", not name_hits and not ocr_missing, f"{len(name_hits)} hits", "0", json.dumps(name_hits)[:300])]
   678      out.append(chk("rules.other_business", "D6", "rule 4: Alex's other business never appears (name gate over text and frames; a person checks phone footage)",
   679                     rehearsal and not name_hits, "rehearsal: no person, no such name in text or frames" if rehearsal else "real footage: a person checks",
   680                     "no such name", level="required" if rehearsal else "human"))
   681      out.append(chk("rules.consent", "D6", "rule 5: no client or tester material without written permission",
   682                     rehearsal or (postable and bool(consent) and consent != "consent not recorded"),
   683                     "rehearsal footage holds no person" if rehearsal else (f"consent: {consent}" if postable else "consent not recorded"),
   684                     "written permission on the ticket", level="required" if rehearsal else "human"))
   685      out.append(chk("rules.staged", "D6", "rule 9: nothing staged, nothing out of order",
   686                     rehearsal and not postable, f"a rehearsal is staged by design and is marked not postable; {len(traced)}/{len(lines)} script lines carry an evidence_ref"
   687                     if rehearsal else f"{len(traced)}/{len(lines)} script lines carry an evidence_ref; a person checks the day log",
   688                     "not postable" if rehearsal else "day log traced by a person", level="required" if rehearsal else "human"))
   689      ai_status = ("pass_internal_only" if ai_generated else "pass") if (ai_person is None or ai_person["pass"]) else ("needs_person" if ai_person["level"] == "human" else "fail")
   690      table = [
   691          {"n": 1, "rule": "A person reviews and posts. Agents never publish.", "status": "pass" if not scan["hits"] else "fail",
   692           "how": f"static scan of {scan['files']} pipeline modules for network clients and posting hosts; the pack ends at a handoff request"},
   693          {"n": 2, "rule": "No revenue, ranking or result promises", "status": "fail" if promise else "pass",
   694           "how": f"regex over spoken text, hook, question and {frames_checked} OCR'd frames", "hits": promise},
   695          {"n": 3, "rule": "No prices on screen until approved", "status": "fail" if price_hits else "pass", "how": "price patterns over text and OCR'd frames", "hits": price_hits},
   696          {"n": 4, "rule": "Alex's other business never appears", "status": "fail" if name_hits else ("pass" if rehearsal else "needs_person"),
   697           "how": "name gate over text and frames; a person checks phone footage", "human": not rehearsal},
   698          {"n": 5, "rule": "No client or tester material without written permission", "status": "pass" if rehearsal else ("pass" if postable else "needs_person"),
   699           "how": "rehearsal footage holds no person and no client; phone footage needs consent on the ticket", "human": not rehearsal},
   700          {"n": 6, "rule": "No product name until it is picked", "status": "fail" if name_hits else "pass", "how": "withheld-name gate over text and OCR'd frames", "hits": name_hits},
   701          {"n": 7, "rule": "No AI avatars and no AI-generated people", "status": ai_status,
   702           "how": ("Jev image judgment of the first frame" + ("; the rehearsal voice is synthetic, so the pack is internal only and not postable" if ai_generated else ""))},
   703          {"n": 8, "rule": "Blur or cut anything sensitive on screen", "status": "pass" if sensitive["unmasked_hits"] == 0 else "fail",
   704           "how": f"{sensitive['frames']} frames at 2 fps: OCR plus patterns plus Jev image check; {sensitive['unmasked_hits']} unmasked hits"},
   705          {"n": 9, "rule": "Nothing staged, nothing out of order", "status": "internal_rehearsal" if rehearsal else "needs_person",
   706           "how": "a rehearsal is staged by design and is never postable; real footage needs the day log check by a person", "human": not rehearsal},
   707      ]
   708      return out, table
   709  
   710  

 succeeded in 47ms:
   300              __import__("subprocess").run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "lavfi", "-i", "testsrc=s=270x480:d=1:r=30", str(vid)], check=True)
   301              r = by_id(ck.first_frame_checks(vid, Path(t), ask=boom, local=True))
   302              self.assertFalse((Path(t) / "first-frame.png").exists())
   303          for cid in ("hook.first_frame", "rules.ai_person"):
   304              self.assertEqual((r[cid]["level"], r[cid]["pass"]), ("human", False))
   305              self.assertIn("local-only", r[cid]["value"])
   306  
   307      def test_jev_ask_refuses_images_when_local_only(self):
   308          import os
   309          from unittest import mock
   310          from cut import jev
   311          sent = []
   312          with mock.patch.dict(os.environ, {jev.LOCAL_ONLY_ENV: "1"}):
   313              with self.assertRaises(jev.LocalOnlyRefused):
   314                  jev.ask({"x": 1}, {"q": jev.yes_no("q?")}, {"img": Path("/nope.png")}, step="t", runner=sent.append)
   315          self.assertEqual(sent, [])
   316  
   317  
   318  class RemovedWordsTests(unittest.TestCase):
   319      def take(self):
   320          return {"L1-t1": {"words": [{"w": "this", "s": 0.5, "e": 0.8}, {"w": "um", "s": 1.0, "e": 1.2}, {"w": "ready", "s": 1.6, "e": 2.0}]}}
   321  
   322      def edl(self, removed):
   323          return {"picked_takes": {"L1-t1": "L1"}, "words": [{"take": "L1-t1", "src_s": 0.5}, {"take": "L1-t1", "src_s": 1.6}],
   324                  "removed": [{"take": "L1-t1", "words": removed}] if removed is not None else []}
   325  
   326      def test_recorded_filler_is_fine(self):
   327          p, n = ck.removed_words_problems(self.edl([{"w": "um", "s": 1.0, "e": 1.2, "kind": "filler"}]), self.take())
   328          self.assertEqual((p, n), ([], 3))
   329  
   330      def test_unrecorded_word_is_a_problem(self):
   331          p, _ = ck.removed_words_problems(self.edl(None), self.take())
   332          self.assertEqual(len(p), 1)
   333  
   334      def test_negation_or_undecided_content_is_a_problem(self):
   335          t = self.take()
   336          t["L1-t1"]["words"][1]["w"] = "not"
   337          p, _ = ck.removed_words_problems(self.edl([{"w": "not", "s": 1.0, "e": 1.2, "kind": "negation"}]), t)
   338          self.assertIn("negation", p[0]["why"])
   339          p, _ = ck.removed_words_problems(self.edl([{"w": "um", "s": 1.0, "e": 1.2, "kind": "content"}]), self.take())
   340          self.assertIn("decision", p[0]["why"])
   341          p, _ = ck.removed_words_problems(self.edl([{"w": "um", "s": 1.0, "e": 1.2, "kind": "content", "decision": "aside"}]), self.take())
   342          self.assertEqual(p, [])
   343  
   344      def test_missing_take_is_a_problem(self):
   345          p, _ = ck.removed_words_problems(self.edl([]), {})
   346          self.assertEqual(len(p), 1)
   347  
   348  
   349  class PublishScanTests(unittest.TestCase):
   350      def test_real_code_is_clean(self):
   351          r = ck.publish_scan(Path(__file__).resolve().parents[2])
   352          self.assertGreater(r["files"], 10)
   353          self.assertEqual(r["hits"], [])
   354  
   355      def test_network_import_and_posting_host_are_found(self):
   356          with tempfile.TemporaryDirectory() as t:
   357              for sub in ("cut", "qc"):
   358                  (Path(t) / sub).mkdir()
   359              (Path(t) / "cut" / "x.py").write_text("import requests\n")
   360              (Path(t) / "qc" / "y.py").write_text("U = 'https://graph." + "instagram.com/v1'\n")
   361              r = ck.publish_scan(Path(t))
   362          self.assertEqual(len(r["hits"]), 2)
   363  
   364  
   365  class SensitiveCheckTests(unittest.TestCase):
   366      def scan(self, **over):
   367          s = {"unmasked_hits": 0, "masked_hits": 0, "frames": 60, "ocr_frames": 60, "jev_frames": 30, "jev_expected": 30, "jev_ok": True,
   368               "jev_note": "", "video_sha256": "a" * 64, "excerpts": {"residual_hits": 0, "frames": 20, "ocr_frames": 20, "jev_ok": True, "jev_frames": 10, "jev_expected": 10}}
   369          s.update(over)
   370          return s
   371  
   372      def run_(self, s, tick=None):
   373          return by_id(ck.sensitive(s, video_sha="a" * 64, duration=30.0, tick=tick))
   374  
   375      def test_clean_scan_passes_but_the_tick_is_still_human(self):
   376          r = self.run_(self.scan())
   377          self.assertTrue(all(r[k]["pass"] for k in ("sensitive.hits", "sensitive.file", "sensitive.coverage", "sensitive.jev", "sensitive.excerpts")))
   378          self.assertFalse(r["sensitive.human_tick"]["pass"])
   379          self.assertEqual(r["sensitive.human_tick"]["level"], "human")
   380  
   381      def test_scan_of_another_file_fails(self):
   382          self.assertFalse(self.run_(self.scan(video_sha256="b" * 64))["sensitive.file"]["pass"])
   383  
   384      def test_short_or_partial_coverage_fails(self):
   385          self.assertFalse(self.run_(self.scan(frames=20, ocr_frames=20))["sensitive.coverage"]["pass"])
   386          self.assertFalse(self.run_(self.scan(ocr_frames=55))["sensitive.coverage"]["pass"])
   387  
   388      def test_jev_gap_fails(self):
   389          self.assertFalse(self.run_(self.scan(jev_ok=False))["sensitive.jev"]["pass"])
   390          self.assertFalse(self.run_(self.scan(jev_frames=10))["sensitive.jev"]["pass"])
   391  
   392      def test_excerpt_residual_or_missing_record_fails(self):
   393          self.assertFalse(self.run_(self.scan(excerpts={"residual_hits": 1, "frames": 20, "ocr_frames": 20, "jev_ok": True, "jev_frames": 10, "jev_expected": 10}))["sensitive.excerpts"]["pass"])
   394          self.assertFalse(self.run_(self.scan(excerpts=None))["sensitive.excerpts"]["pass"])
   395  
   396      def test_only_a_verified_tick_turns_the_tick_on(self):
   397          self.assertTrue(self.run_(self.scan(), {"ok": True, "approver": "devin", "digest": "d" * 64, "reasons": []})["sensitive.human_tick"]["pass"])
   398          self.assertFalse(self.run_(self.scan(), {"ok": False, "reasons": ["no approval"], "digest": None})["sensitive.human_tick"]["pass"])
   399          # a pack file named tick.json in the scan record changes nothing
   400          self.assertFalse(self.run_(self.scan(human_tick={"by": "me"}))["sensitive.human_tick"]["pass"])
   401  
   402  
   403  if __name__ == "__main__":
   404      unittest.main()
   405  
   406  
   407  class ConfirmBannedFramesTests(unittest.TestCase):
   408      """The 1 fps OCR read of dim terminal text came back as 'results P' for 'result: PASS' and hit the banned word. A second read decides."""
   409  
   410      class Hg7:
   411          def __init__(self, second):
   412              self.second = second
   413  
   414          def scan_text(self, text, pol, where):
   415              return [f"{where}: banned phrase 'results': '{text[:10]}'"] if self.second in text else []
   416  
   417      def test_only_banned_phrase_frame_hits_are_second_read_and_non_frame_findings_stay(self):
   418          import re
   419          from qc import runner
   420          self.assertTrue(re.match(runner._FRAME_HIT, "frame at 22s: banned phrase 'results': 'x'"))
   421          self.assertTrue(re.match(runner._FRAME_HIT, "frame at 22s: shows a price (price_approved is false): '$5'"))
   422          self.assertIsNone(re.match(runner._FRAME_HIT, "frame at 22s: shows the withheld product name (name_approved is false): 'x'"))
   423          self.assertIsNone(re.match(runner._FRAME_HIT, "hook: banned phrase 'best'"))
   424          kept, dropped = runner.confirm_banned_frames(Path("/nonexistent.mp4"), ["hook: banned phrase 'best'", "frame at 3s: price '$5'"], None, self.Hg7("zz"), Path(tempfile.mkdtemp()))
   425          self.assertEqual((len(kept), dropped), (2, []))
   426  
   427      def test_a_price_hit_needs_a_second_read_and_a_real_price_stands(self):
   428          """P13-D8-7: '€ 0' read from a dim cursor glyph failed one render of three identical edits. A price on screen reads again; noise does not."""
   429          import shutil
   430          import subprocess
   431          from qc import runner
   432  
   433          class PriceHg7:
   434              def __init__(self, text):
   435                  self.text = text
   436  
   437              def scan_text(self, t, pol, where):
   438                  return [f"{where}: shows a price (price_approved is false): {t[:6]!r}"] if self.text in t else []
   439  
   440          tmp = Path(tempfile.mkdtemp())
   441          try:
   442              from cut import seeded
   443              png = seeded._plant_png(tmp / "p.png", "$49 per month", y=900, size=72)
   444              vid = tmp / "v.mp4"
   445              subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-loop", "1", "-i", str(png), "-t", "1", "-r", "5", "-pix_fmt", "yuv420p", str(vid)],
   446                             capture_output=True)
   447              self.assertTrue(vid.is_file())
   448              f = ["frame at 0s: shows a price (price_approved is false): 'x'"]
   449              kept, dropped = runner.confirm_banned_frames(vid, f, None, PriceHg7("49"), tmp)
   450              self.assertEqual((kept, dropped), (f, []))

 succeeded in 47ms:
08-audit/findings.jsonl:476:{"file":"08-audit/checks/HG7.py","finding_ids":["R141","R702"],"fix":"A price now needs money context: a currency sign or word next to a number, or a number over a period ('29/mo'). The text scan reads the hook field in place of the whole inputs.json, and names match as whole words or as a squashed run of 4 or more characters, as in the hg7 QC rule.","id":"P13-HGb-7.1","package":"P13","severity":"
08-audit/findings.jsonl:477:{"file":"08-audit/checks/HG7.py","finding_ids":["R330"],"fix":"Names that normalise to fewer than 2 characters (for example '---') are no longer used as needles and now fail the brand part. Requiring a name while name_approved is false is wrong: brand.json legitimately has no name yet (name_gate puts names under discussion in name_candidates), and the planted tests prove the scanners work.","id":"
08-audit/findings.jsonl:478:{"file":"08-audit/checks/HG7.py","finding_ids":["R144","R692","R511"],"fix":"OCR at 1 fps now covers every shipped mp4 under O (all Day 1 finals and every product film; proxies, original excerpts and seeded fixtures are skipped), plus stills/*.png and each version's cover.png, in parallel with 8 workers. R511's audio half is fixed in 7.5.","id":"P13-HGb-7.3","package":"P13","severity":"BLOCK","sou
08-audit/findings.jsonl:479:{"file":"08-audit/checks/HG7.py","finding_ids":["R145","R332","R518","R691"],"fix":"Any nonzero ffmpeg decode, a video that yields no frames, or a nonzero tesseract exit (on production frames and on the planted frames) now fails the part and is named in the detail.","id":"P13-HGb-7.4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/re
08-audit/findings.jsonl:480:{"file":"08-audit/checks/HG7.py","finding_ids":["R142"],"fix":"Each Day 1 final's audio is now transcribed with whisper-cli and the pipeline's pinned model (cut.common.whisper_model) into the temp folder, then scanned for names and prices. A failed or empty transcript fails the part. Product films carry only a music bed and are not transcribed.","id":"P13-HGb-7.5","package":"P13","severity":"BLOCK
08-audit/findings.jsonl:481:{"file":"08-audit/checks/HG7.py","finding_ids":["R143"],"fix":"captions.vtt is now parsed to cue text only (header, timestamps, cue numbers and tags dropped) and joined with spaces before the name and price scan.","id":"P13-HGb-7.6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md","status":"fixed","title":"Raw VTT scan lets a name split across cues sl
08-audit/findings.jsonl:482:{"file":"08-audit/checks/HG7.py","finding_ids":["R153","R341","R522"],"fix":"The planted frames are now drawn with the verifier's own interpreter (sys.executable -I, which has Pillow), with no uv, download or cache write. A failed draw fails the part. Still open outside this file: the uv calls in checklib.pytest_part and in bin/engine itself (needs: 03-pipelines/verify/checklib.py and bin/engine).
08-audit/findings.jsonl:483:{"file":"08-audit/checks/HG7.py","finding_ids":["R146","R516","R331","R693"],"fix":"The check now builds its own test in the temp folder: a brand.json withholding a made-up name, and a 3 s cut of v1 with the name burned in plus a clean control. Both go through the production QC OCR gate (hg7.ocr_gate, psm 11) and QC rule 6 (qc.checks.rules). The planted cut and a planted caption must fail rule 6, 
08-audit/findings.jsonl:484:{"file":"08-audit/checks/HG7.py","finding_ids":["R517"],"fix":"Each version's qc.json sha256 must now equal the re-hashed final-9x16.mp4 before its rules.name and rules.price entries count.","id":"P13-HGb-7.9","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md","status":"fixed","title":"qc.json rules.name/rules.price are accepted without binding 

 succeeded in 43ms:
03-pipelines/cut/common.py:150:def whisper_model() -> Path:
03-pipelines/cut/common.py:181:    argv = ["whisper-cli", "-m", str(whisper_model()), "-f", str(wav), "-l", "en", "-ojf", "-of", str(stem),
03-pipelines/cut/common.py:252:def write_wav(path: Path, samples, sr: int = SR) -> Path:
03-pipelines/cut/common.py:288:    from _lib.atomic import atomic_write_json
03-pipelines/cut/common.py:289:    return atomic_write_json(path, obj)
06-templates/motion/_tools/mb:10:  mb lint-copy     fail on banned claims, prices and withheld names in block defaults
06-templates/motion/_tools/mb:106:            p.write_text(t2)
06-templates/motion/_tools/mb:149:    (sd / "index.html").write_text(host_html(cid, dur, "compositions/block.html", vars_json))
06-templates/motion/_tools/mb:150:    (sd / "hyperframes.json").write_text(json.dumps({"paths": {"blocks": "compositions", "components": "compositions/components", "assets": "assets"}, "media": {"autoProxy": True}}))
06-templates/motion/_tools/mb:151:    (sd / "meta.json").write_text(json.dumps({"id": f"mb-{name}", "name": f"mb-{name}"}))
06-templates/motion/_tools/mb:184:        (rep / "check-all.txt").write_text(f"npx {HF} check <stage>/<block>  (one HyperFrames project per block)\n\n" + "\n".join(out))
06-templates/motion/_tools/mb:352:def cmd_lint_copy(a):
06-templates/motion/_tools/mb:373:        print("\n".join(errs)); print("lint-copy: FAIL"); sys.exit(1)
06-templates/motion/_tools/mb:374:    print(f"lint-copy: PASS ({len(blocks(a.root, a.only))} blocks: no banned claim, no price, hook <= 7 words)")
06-templates/motion/_tools/mb:516:    szp.write_text(json.dumps(sz, indent=2) + "\n")
06-templates/motion/_tools/mb:568:        (d / "brand.json").write_text(json.dumps(brand_obj, indent=2))
06-templates/motion/_tools/mb:603:    (rep / "rebrand-test.json").write_text(json.dumps({
06-templates/motion/_tools/mb:671:    (rep / "judge-pack-times.json").write_text(json.dumps(times, indent=1) + "\n")
06-templates/motion/_tools/mb:674:    for f in (cmd_sync, cmd_validate, cmd_lint_motion, cmd_lint_copy, cmd_check, cmd_snap, cmd_overlay, cmd_pack):
06-templates/motion/_tools/mb:679:    ap.add_argument("cmd", choices=["sync", "stage", "check", "snap", "lint-motion", "lint-copy", "validate", "overlay", "pack", "rebrand-test", "phone-overlay", "judgepack", "all"])
06-templates/motion/_tools/mb:692:     "lint-copy": cmd_lint_copy, "validate": cmd_validate, "overlay": cmd_overlay, "pack": cmd_pack,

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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/cut/common.py 130 170' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/qc/tests/test_tick.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 11ms:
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
   151      from _lib import versions
   152      lock = versions.load_lock()
   153      pat = os.path.expanduser(lock["tools"]["whisper-cli"]["files"][0]["glob"])
   154      hits = sorted(glob.glob(pat))
   155      if not hits:
   156          raise CutError("whisper large-v3-turbo model file not found (see 02-stack/versions.lock.json)")
   157      return Path(hits[0])
   158  
   159  
   160  def lexicon_prompt(root: Path | None = None, limit: int = 700) -> str:
   161      """The whisper initial prompt: lexicon terms, joined, capped. Comment lines are skipped."""
   162      p = (root or engine_root()) / "05-brand" / "lexicon.txt"
   163      terms = [t.strip() for t in p.read_text(encoding="utf-8").splitlines() if t.strip() and not t.startswith("#")]
   164      out = ""
   165      for t in terms:
   166          if len(out) + len(t) + 2 > limit:
   167              break
   168          out += t + ", "
   169      return out.rstrip(", ") + "."
   170  

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 06-templates/motion/_tools/mb 340 380' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 7ms:
     1  """The privacy tick follows the gate ledger and nothing else (P06 review B2: a file in the pack could tick it)."""
     2  from __future__ import annotations
     3  
     4  import json
     5  import shutil
     6  import tempfile
     7  import unittest
     8  from datetime import datetime, timedelta, timezone
     9  from pathlib import Path
    10  
    11  from _lib.data import Store
    12  from _lib.paths import engine_root
    13  from cut.seeded import CHANNEL, DEVIN
    14  from gate import envelope as E, identity, ledger
    15  from qc.tick import verify_tick
    16  
    17  NOW = datetime.now(timezone.utc)
    18  
    19  
    20  def request(video: Path, ref: str = "cut-day01") -> dict:
    21      iso = lambda d: d.isoformat(timespec="seconds").replace("+00:00", "Z")        # noqa: E731
    22      return {"gate": "post", "target_ref": ref, "surface": "instagram_reel", "account": "rehearsal-account", "audience": "public",
    23              "destination": "instagram:rehearsal-account", "payload": {"final_sha256": video.name},
    24              "files": [{"role": "video", "path": str(video)}],
    25              "window": {"not_before": iso(NOW - timedelta(hours=1)), "not_after": iso(NOW + timedelta(hours=48))}}
    26  
    27  
    28  class TickTests(unittest.TestCase):
    29      def setUp(self):
    30          self.t = tempfile.TemporaryDirectory()
    31          base = Path(self.t.name)
    32          root = engine_root()
    33          tmp = base / "root"
    34          (tmp / "02-stack").mkdir(parents=True)
    35          (tmp / "05-brand").mkdir(parents=True)
    36          for rel in ("02-stack/budget.json", "02-stack/versions.lock.json", "05-brand/people.json"):
    37              shutil.copy(root / rel, tmp / rel)
    38          self.store = Store(tmp)
    39          self.store.ensure_files()
    40          self.people = identity.load(tmp)
    41          self.v1, self.v2 = base / "v1.mp4", base / "v2.mp4"
    42          self.v1.write_bytes(b"first video bytes")
    43          self.v2.write_bytes(b"second video bytes")
    44          self.k = 0
    45  
    46      def tearDown(self):
    47          self.t.cleanup()
    48  
    49      def tick(self, video):
    50          return verify_tick(video, self.store, self.people, rehearsal=True)
    51  
    52      def register(self, video, ref="cut-day01"):
    53          env = E.build(request(video, ref), action="handoff")
    54          ledger.register(self.store, env, rehearsal=True)
    55          return E.digest(env)
    56  
    57      def card(self, d, ts_k=1):
    58          ts = f"{(NOW - timedelta(minutes=30)).timestamp():.0f}.{ts_k:06d}"
    59          ledger.record_card(self.store, d, carrier="slack_thread", channel=CHANNEL, ts=ts, rehearsal=True)
    60          return ts
    61  
    62      def reply(self, d, card_ts, user=DEVIN, text=None):
    63          msg = {"type": "message", "user": user, "text": text or f"approve {E.short(d)}",
    64                 "ts": f"{(NOW - timedelta(minutes=10)).timestamp():.0f}.{self.k + 7:06d}", "thread_ts": card_ts}
    65          self.k += 1
    66          return ledger.record_decision(self.store, self.people, carrier="slack_thread", message=msg, channel=CHANNEL, thread_ts=card_ts,
    67                                        rehearsal=True, now=NOW)
    68  
    69      def test_nothing_registered_is_not_ticked(self):
    70          r = self.tick(self.v1)
    71          self.assertFalse(r["ok"])
    72          self.assertTrue(r["reasons"])
    73  
    74      def test_a_person_approving_the_exact_video_ticks_it(self):
    75          d = self.register(self.v1)
    76          self.assertEqual(self.reply(d, self.card(d))["status"], "recorded")
    77          r = self.tick(self.v1)
    78          self.assertTrue(r["ok"], r["reasons"])
    79          self.assertEqual(r["digest"], d)
    80          self.assertTrue(r["approver"])
    81  
    82      def test_registered_without_a_reply_is_not_ticked(self):
    83          d = self.register(self.v1)
    84          self.card(d)
    85          self.assertFalse(self.tick(self.v1)["ok"])
    86  
    87      def test_approval_of_v1_does_not_tick_v2_and_a_newer_registration_supersedes(self):
    88          d1 = self.register(self.v1)
    89          self.reply(d1, self.card(d1, 1))
    90          self.assertFalse(self.tick(self.v2)["ok"])
    91          self.register(self.v2)
    92          self.assertFalse(self.tick(self.v1)["ok"], "v1 is superseded once v2 is registered for the same target")
    93          self.assertFalse(self.tick(self.v2)["ok"])
    94  
    95      def test_changed_bytes_after_approval_are_not_ticked(self):
    96          d = self.register(self.v1)
    97          self.reply(d, self.card(d))
    98          self.v1.write_bytes(b"first video bytes, edited afterwards")
    99          self.assertFalse(self.tick(self.v1)["ok"])
   100  
   101      def test_a_file_named_tick_json_beside_the_video_changes_nothing(self):
   102          (self.v2.parent / "tick.json").write_text(json.dumps({"schema": "tick-v1", "by": "anyone", "final_sha256": "x"}))
   103          (self.v2.parent / "tick-day01-v2.json").write_text("{}")
   104          self.assertFalse(self.tick(self.v2)["ok"])
   105  
   106      def test_a_reply_from_someone_who_may_not_decide_is_not_ticked(self):
   107          d = self.register(self.v1)
   108          ts = self.card(d)
   109          r = self.reply(d, ts, user="UNOTAPERSON1")
   110          self.assertNotEqual(r["status"], "recorded")
   111          self.assertFalse(self.tick(self.v1)["ok"])
   112  
   113      def test_a_forged_approval_row_with_no_audit_record_is_not_ticked(self):
   114          d1 = self.register(self.v1)
   115          self.reply(d1, self.card(d1))
   116          d2 = self.register(self.v2, ref="cut-day02")
   117          self.card(d2, 2)
   118          real = [a for a in ledger.approval_rows(self.store, True) if a["digest"] == d1][0]
   119          forged = {k: v for k, v in real.items() if k not in ("id", "created_at", "idempotency_key", "supersedes")}
   120          forged["digest"] = d2
   121          try:
   122              self.store.append("approvals", forged, rehearsal=True)
   123          except Exception:                                      # the store itself refused the forgery: also fine
   124              pass
   125          r = self.tick(self.v2)
   126          self.assertFalse(r["ok"], r)
   127  
   128      def test_no_store_never_ticks_and_a_broken_store_does_not_crash(self):
   129          self.assertFalse(verify_tick(self.v1, None, self.people, rehearsal=True)["ok"])
   130          r = verify_tick(self.v1, object(), self.people, rehearsal=True)
   131          self.assertFalse(r["ok"])
   132  
   133  
   134  if __name__ == "__main__":
   135      unittest.main()

 succeeded in 11ms:
   340      e, _ = lint_block("_shared/base.js", base_wrapped.replace("/*exit*/", "/*exit*/"), b)
   341      # base.js legitimately holds the exit ease via BRAND token (no literal ease string), so lint literal text
   342      errs += e
   343      for n in blocks(a.root, a.only):
   344          e, _ = lint_block(n, (Path(a.root) / n / "block.html").read_text(), b)
   345          errs += e
   346      if errs:
   347          print("\n".join(errs))
   348          print(f"lint-motion: FAIL ({len(errs)} findings)")
   349          sys.exit(1)
   350      print(f"lint-motion: PASS ({len(blocks(a.root, a.only))} blocks + base.js: no linear tween on UI, no ease-in outside exits, no scale(0), no loops, no bounce, no tween over {b['motion']['max_tween_s']}s unless marked /*long*/, no computed duration or ease)")
   351  
   352  def cmd_lint_copy(a):
   353      claims = (Path(a.brand).parent / "claims.md").read_text()
   354      spec = json.loads(re.search(r"```json\n(.*?)```", claims, re.S).group(1))
   355      errs = []
   356      for n in blocks(a.root, a.only):
   357          t = (Path(a.root) / n / "block.html").read_text()
   358          m = re.search(r"data-composition-variables='(.*?)'", t, re.S)
   359          vars_ = json.loads(m.group(1)) if m else []
   360          for v in vars_:
   361              d = str(v.get("default", ""))
   362              low = d.lower()
   363              for ph in spec["banned_phrases"]:
   364                  if re.search(rf"(?<![a-z]){re.escape(ph)}(?![a-z])", low):
   365                      errs.append(f"{n}: default of '{v['id']}' contains banned phrase '{ph}': {d!r}")
   366              for pat in spec["banned_patterns"] + spec.get("price_patterns", []):
   367                  if re.search(pat, d, re.I):
   368                      errs.append(f"{n}: default of '{v['id']}' matches banned pattern {pat}: {d!r}")
   369              if v["id"] == "hook" or v["id"] == "text" and n == "hook-title":
   370                  if len(d.split()) > 7:
   371                      errs.append(f"{n}: hook default has more than 7 words: {d!r}")
   372      if errs:
   373          print("\n".join(errs)); print("lint-copy: FAIL"); sys.exit(1)
   374      print(f"lint-copy: PASS ({len(blocks(a.root, a.only))} blocks: no banned claim, no price, hook <= 7 words)")
   375  
   376  # ---------- validate ----------
   377  def cmd_validate(a):
   378      errs = []
   379      for n in blocks(a.root, a.only):
   380          d = Path(a.root) / n

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'import re, subprocess
from html import unescape
reader = '\\''/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py'\\''
def source(start, end):
    result = subprocess.run(['\\''python3'\\'', reader, '\\''08-audit/checks/HG7.py'\\'', str(start), str(end)], text=True, capture_output=True, check=True)
    assert '\\''[masked:'\\'' not in result.stdout
    return '\\''\\n'\\''.join(re.sub(r'\\''"'^'"\\s*\\d+  '\\'', '\\'''\\'', line) for line in result.stdout.splitlines())
ns = {'\\''re'\\'': re, '\\''unescape'\\'': unescape}
exec(compile(source(24, 40) + '\\''\\n'\\'' + source(97, 126), '\\''<masked-reader-extract>'\\'', '\\''exec'\\''), ns)
for value in ['\\''It is thirty per day.'\\'', '\\''Thirty per hour.'\\'', '\\''Pay 29.'\\'', '\\''Subscription: 29.'\\'', '\\''Pro plan: 29 per month.'\\'', '\\''The price is 29 dollars.'\\'', '\\''We process thirty tasks per day.'\\'', '\\''It is thirty tasks per day.'\\'']:
    match = ns['\\''PRICE'\\''].search(value)
    print(repr(value), '\\''=>'\\'', repr(match.group(0)) if match else None)
for names, value in [(['\\''Café'\\''], '\\''Cafe'\\''), (['\\''Fieldwork Studio'\\''], '\\''Fieldwork\\nStudio'\\''), (['\\''Fieldwork Studio'\\''], '\\''Ｆｉｅｌｄｗｏｒｋ Ｓｔｕｄｉｏ'\\'')]:
    print('\\''name probe:'\\'', names, repr(value), '\\''=>'\\'', ns['\\''name_in'\\''](value, names))
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 75ms:
'It is thirty per day.' => 'It is thirty per day'
'Thirty per hour.' => 'Thirty per hour.'
'Pay 29.' => None
'Subscription: 29.' => None
'Pro plan: 29 per month.' => 'plan: 29 per month'
'The price is 29 dollars.' => 'price is 29'
'We process thirty tasks per day.' => None
'It is thirty tasks per day.' => None
name probe: ['Café'] 'Cafe' => False
name probe: ['Fieldwork Studio'] 'Fieldwork\nStudio' => True
name probe: ['Fieldwork Studio'] 'Ｆｉｅｌｄｗｏｒｋ Ｓｔｕｄｉｏ' => False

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
/bin/zsh -lc 'ls -la 07-outputs/acceptance-01/product 07-outputs/acceptance-01/day01/v1' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
07-outputs/acceptance-01/day01/v1:
total 56248
drwxr-xr-x@ 24 zero-suminc.  staff       768 Nov 19 14:20 .
drwxr-xr-x@ 13 zero-suminc.  staff       416 Nov 19 14:46 ..
-rw-------@  1 zero-suminc.  staff      3581 Nov 19 14:18 blocks.json
-rw-------@  1 zero-suminc.  staff       195 Nov 19 14:19 caption-ig.txt
-rw-r--r--@  1 zero-suminc.  staff      4515 Nov 19 14:18 caption-schedule.json
-rw-------@  1 zero-suminc.  staff       109 Nov 19 14:19 caption-tiktok.txt
-rw-------@  1 zero-suminc.  staff      1018 Nov 19 14:19 captions.vtt
-rw-r--r--@  1 zero-suminc.  staff    776454 Nov 19 14:19 cover.png
-rw-------@  1 zero-suminc.  staff      7173 Nov 19 14:20 cut-sheet.md
-rw-------@  1 zero-suminc.  staff     22065 Nov 19 14:17 edl.json
-rw-------@  1 zero-suminc.  staff      2622 Nov 19 14:19 excerpts.json
-rw-r--r--@  1 zero-suminc.  staff  24786580 Nov 19 14:18 final-9x16.mp4
-rw-------@  1 zero-suminc.  staff     23336 Nov 19 14:17 inputs.json
-rw-------@  1 zero-suminc.  staff       438 Nov 19 14:19 judge.json
-rw-------@  1 zero-suminc.  staff      6168 Nov 19 14:20 manifest.json
-rw-r--r--@  1 zero-suminc.  staff    339225 Nov 19 14:19 original-excerpts-360.mp4
-rw-------@  1 zero-suminc.  staff      1752 Nov 19 14:20 post-checklist.md
-rw-r--r--@  1 zero-suminc.  staff    813073 Nov 19 14:19 proof-shot.png
-rw-r--r--@  1 zero-suminc.  staff   1696912 Nov 19 14:19 proxy-480.mp4
-rw-------@  1 zero-suminc.  staff     38599 Nov 19 14:20 qc.json
-rw-------@  1 zero-suminc.  staff      1314 Nov 19 14:19 redactions.json
-rw-------@  1 zero-suminc.  staff      1898 Nov 19 14:18 render.json
-rw-------@  1 zero-suminc.  staff    217243 Nov 19 14:20 review.html
-rw-------@  1 zero-suminc.  staff       575 Nov 19 14:19 rights.json

07-outputs/acceptance-01/product:
total 255560
drwxr-xr-x@ 20 zero-suminc.  staff       640 Nov 19 19:36 .
drwxr-xr-x@ 14 zero-suminc.  staff       448 Nov 19 23:00 ..
-rw-------@  1 zero-suminc.  staff      2596 Nov 19 14:55 HUMAN-needed.json
drwxr-xr-x@  6 zero-suminc.  staff       192 Nov 19 08:41 capture
-rw-------@  1 zero-suminc.  staff      8944 Nov 19 14:59 claimcheck.json
-rw-r--r--@  1 zero-suminc.  staff      7350 Nov 19 14:55 claims.md
-rw-r--r--@  1 zero-suminc.  staff     10537 Nov 19 14:55 fidelity.md
-rw-r--r--@  1 zero-suminc.  staff  73389078 Nov 19 14:55 film-16x9.mp4
-rw-r--r--@  1 zero-suminc.  staff      1051 Nov 19 19:36 film-16x9.vtt
-rw-r--r--@  1 zero-suminc.  staff  27802180 Nov 19 14:55 film-1x1.mp4
drwxr-xr-x@ 92 zero-suminc.  staff      2944 Nov 19 08:50 jev-frames
-rw-------@  1 zero-suminc.  staff     44274 Nov 19 14:55 jev.json
-rw-------@  1 zero-suminc.  staff      6796 Nov 19 14:55 manifest.json
-rw-r--r--@  1 zero-suminc.  staff    792443 Nov 19 14:55 proxy-16x9.mp4
-rw-r--r--@  1 zero-suminc.  staff    396661 Nov 19 14:55 proxy-1x1.mp4
-rw-r--r--@  1 zero-suminc.  staff    406203 Nov 19 14:55 proxy-9x16.mp4
-rw-------@  1 zero-suminc.  staff      1331 Nov 19 14:55 rights.json
-rw-------@  1 zero-suminc.  staff     15589 Nov 19 14:55 scenes.json
drwxr-xr-x@ 18 zero-suminc.  staff       576 Nov 19 15:00 v2
-rw-r--r--@  1 zero-suminc.  staff  27932326 Nov 19 14:55 vertical-9x16.mp4

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 06-templates/motion/_tools/mb 1 85' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 05-brand/claims.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 05-brand/brand.json 1 100' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 23ms:
     1  # Claims
     2  
     3  Version 0.1.0-prename. What we may say, what we may not, and what has to be true before a claim ships. The nine cut rules come from `.claude/skills/cut-build-video/SKILL.md`. The QC gate (P4) and the cut pipeline read the machine-readable list at the bottom.
     4  
     5  ## The nine rules (never bend)
     6  
     7  1. A person reviews and posts. Agents never publish, schedule or upload.
     8  2. No revenue, ranking or result promises, in words or on screen.
     9  3. No prices on screen until the team approves them (`price_approved` in `brand.json`). Saying we disagreed on price is fine.
    10  4. Alex's other business never appears: no name, studio, products, or anything in the background.
    11  5. No client or tester material without their written permission on the ticket.
    12  6. No product name until it is picked (ZAB-51; `name_approved` in `brand.json`).
    13  7. No AI avatars and no AI-generated people (ZAB-54 is open).
    14  8. Blur or cut anything sensitive on screen.
    15  9. Nothing staged, and nothing out of order that changes what happened.
    16  
    17  ## Claims we can make (with the proof each one needs)
    18  
    19  | Claim | Proof required before it ships |
    20  |---|---|
    21  | "Three friends building in public, one video a day" | none beyond the calendar |
    22  | "N agents / N checks / N days" (a real number) | the number is visible in the footage, the repo or a log the reviewer can open |
    23  | "It works / it's live / it's green" | the screen shows it working at that moment in the video |
    24  | "It broke / we got stuck" | true, and shown. Stuck is a fine story |
    25  | "We built X in Y hours" | the commit or log timestamps show it |
    26  | "An agent did X without being asked" | the trace is on screen or in the cut sheet |
    27  
    28  ## Claims we never make
    29  
    30  - Anything about income, customers, growth, ranking, "top", "best", "#1", "guaranteed" or "results".
    31  - "Anyone can start a business in N minutes" or any time-to-result promise.
    32  - Comparisons to named competitors, or statements about another company's product.
    33  - Testimonials or tester quotes without written permission on the ticket.
    34  - That a person is replaced, or that an AI is a person.
    35  - Health, legal, tax or financial advice.
    36  - The product name or any price while its flag in `brand.json` is false.
    37  
    38  ## Withheld state
    39  
    40  When `name_approved` is false the blocks print a neutral `NAME PENDING` marker, never a guess. When `price_approved` is false the counter block refuses currency symbols and the QC gate fails any frame with a price.
    41  
    42  ## Machine-readable (read by `mb lint-copy`, `build.py` and the QC gate)
    43  
    44  `price_patterns` apply while `price_approved` is false and always in block defaults. `banned_phrases` and `banned_patterns` apply always. The withheld names are `name`, `product_name` and `name_candidates` in `brand.json`.
    45  
    46  ```json
    47  {
    48    "banned_phrases": [
    49      "guaranteed",
    50      "make money",
    51      "get rich",
    52      "passive income",
    53      "10x",
    54      "game-changer",
    55      "game changer",
    56      "revolutionize",
    57      "disrupt",
    58      "this changes everything",
    59      "stay tuned",
    60      "like and follow",
    61      "number one",
    62      "#1",
    63      "best in",
    64      "top rated",
    65      "results",
    66      "earn",
    67      "income",
    68      "revenue",
    69      "profit"
    70    ],
    71    "banned_patterns": [
    72      "\\b\\d+\\s?%\\s?(off|more|growth|roi)\\b"
    73    ],
    74    "blocked_while_flag_false": {
    75      "name_approved": [
    76        "{brand.name}",
    77        "{brand.product_name}"
    78      ],
    79      "price_approved": [
    80        "any currency amount"
    81      ]
    82    },
    83    "price_patterns": [
    84      "[$€£¥]\\s?\\d",
    85      "\\d\\s?(usd|dollars|bucks)\\b",
    86      "\\b\\d[\\d,.]*\\s?(per|a|/)\\s?(month|mo|year|yr|seat|user)\\b"
    87    ]
    88  }
    89  ```

 succeeded in 32ms:
     1  #!/usr/bin/env -S uv run --quiet --python 3.12 --with pillow --with numpy python
     2  """mb: build, check and test the twelve motion blocks.
     3  
     4  Usage (from anywhere):
     5    mb sync          inject brand.json tokens + shared base into every block.html
     6    mb stage         build one HyperFrames project per block under the stage dir
     7    mb check         run `hyperframes check` on every staged block
     8    mb snap          write the five frames (0/25/50/75/100%) next to each block.html
     9    mb lint-motion   fail on linear tweens on UI, ease-in on entrances, scale(0), long tweens
    10    mb lint-copy     fail on banned claims, prices and withheld names in block defaults
    11    mb validate      params.schema.json agrees with block.html variables; reference.json is real
    12    mb overlay       draw the adopted safe zone over a real block frame at 360x640
    13    mb phone-overlay --image shot.png --platform instagram   record a REAL phone screenshot as safe-zone evidence
    14    mb pack          contact sheet of all blocks x five frames
    15    mb rebrand-test  change one token in a COPY of brand.json, re-render, prove every block changed
    16    mb judgepack     cut five frames across each block's entrance and write the blind-panel sheets (_reports/judge-pack)
    17    mb all           sync, validate, lint-*, stage, check, snap, pack
    18  Options: --root DIR (motion dir)  --brand FILE  --stage DIR  --only a,b
    19  """
    20  import argparse, json, os, re, shutil, subprocess, sys, textwrap, hashlib
    21  from pathlib import Path
    22  
    23  HF = "hyperframes@0.9.70"
    24  GSAP = "https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"
    25  HERE = Path(__file__).resolve().parent
    26  ROOT_DEFAULT = HERE.parent
    27  ME = ROOT_DEFAULT.parent.parent          # marketing-engine
    28  BRAND_DEFAULT = ME / "05-brand" / "brand.json"
    29  STAGE_DEFAULT = ME / "assets" / "generated" / "p05-motion-stage"
    30  FRAME_PCT = [0, 25, 50, 75, 100]
    31  CHANGE_PCT = 0.02  # percent of the 1080x1920 frame (about 400 pixels). Renders are deterministic, so an unchanged block differs by exactly 0.
    32  
    33  def blocks(root, only=None):
    34      names = sorted(p.name for p in Path(root).iterdir() if p.is_dir() and (p / "block.html").exists())
    35      if only:
    36          want = only.split(",")
    37          names = [n for n in names if n in want]
    38      return names
    39  
    40  def load_brand(path):
    41      return json.loads(Path(path).read_text())
    42  
    43  # ---------- sync ----------
    44  def font_faces(b):
    45      t = b["type"]
    46      d, body, mono = t["display"], t["body"], t["mono"]
    47      fam = d["family"]   # brand display name; its files are the fallback face until the licensed files arrive
    48      faces = [
    49          (fam, "normal", "300 700", d["file_normal"]),
    50          (fam, "italic", "300 700", d["file_italic"]),
    51          (body["family"], "normal", "100 900", body["file"]),
    52          (mono["family"], "normal", "100 700", mono["file"]),
    53      ]
    54      return "\n".join(
    55          f'@font-face{{font-family:"{f}";font-style:{s};font-weight:{w};src:url("{u}") format("woff2");font-display:block}}'
    56          for f, s, w, u in faces)
    57  
    58  def tokens_css(b):
    59      c, t, r, v = b["color"], b["type"], b["radius"], b["video"]
    60      disp = f'"{t["display"]["family"]}",serif'
    61      lines = [f"--{k.replace('_','-')}:{val};" for k, val in c.items()]
    62      lines += [
    63          f"--font-display:{disp};",
    64          f'--font-body:"{t["body"]["family"]}",system-ui,sans-serif;',
    65          f'--font-mono:"{t["mono"]["family"]}",ui-monospace,monospace;',
    66          f'--mono-track:{t["mono"]["tracking_em"]}em;',
    67          f'--r-action:{r["action"]}px;--r-card:{r["card"]}px;',
    68          f'--hook-size:{t["hook"]["size_px"]}px;--hook-lh:{t["hook"]["line_height"]};--hook-track:{t["hook"]["tracking_em"]}em;',
    69          f'--cap-size:{t["caption"]["size_px"]}px;--cap-lh:{t["caption"]["line_height"]};--cap-weight:{t["caption"]["weight"]};',
    70          f'--display-weight:{t["display"]["weight"]};',
    71      ]
    72      return "#root{" + "".join(lines) + "}"
    73  
    74  def brand_js(b):
    75      m = b["motion"]
    76      keep = {
    77          "brand_version": b["brand_version"],
    78          "name_approved": b["name_approved"], "price_approved": b["price_approved"],
    79          # a withheld name is never embedded in a block while the flag is false: a stale or leaked copy then holds nothing
    80          "name": b["name"] if b["name_approved"] is True else None,
    81          "product_name": b["product_name"] if b["name_approved"] is True else None,
    82          "motion": {k: m[k] for k in ["ease_arrive","ease_arrive_alt","ease_move","ease_exit","ease_draw","enter_s","move_s","exit_s","stagger_s","start_scale","enter_distance_px","max_tween_s"]},
    83          "color": b["color"],
    84          "caption": {"size_px": b["type"]["caption"]["size_px"], "max_lines": b["type"]["caption"]["max_lines"]},
    85          "hook_max_words": b["type"]["hook"]["max_words"],

 succeeded in 21ms:
     1  {
     2    "brand_version": "0.1.0-prename",
     3    "status": "pre-name working brand. One token set and one type pair. A rebrand = edit this file, run `06-templates/motion/_tools/mb sync`, re-render.",
     4    "name_approved": false,
     5    "price_approved": false,
     6    "name": null,
     7    "product_name": null,
     8    "name_candidates": [],
     9    "name_gate": "ZAB-51 (product name). While name_approved is false every block that could show the name shows the neutral withheld state, and the cut pipeline refuses any frame that contains one. Same for price_approved: no price ever renders on screen. Names under discussion go in name_candidates; they are withheld exactly like name and product_name until name_approved is true.",
    10    "style": {
    11      "id": "origin-nature",
    12      "refero_style_id": "f153be24-603b-43bb-ba54-6eafaa4ffe60",
    13      "note": "Approved per-project pick from Devin's Refero styles (see ~/.claude/design-styles/origin-nature.md). Tokens below are that style's palette, type pair and radii, unchanged, except the documented caption deviation in type.caption."
    14    },
    15    "color": {
    16      "canvas": "#050505",
    17      "card": "#0f0f0f",
    18      "edge": "#191919",
    19      "rule": "#282828",
    20      "muted": "#555555",
    21      "support": "#9b9b9b",
    22      "heading": "#fafafa",
    23      "white": "#ffffff",
    24      "accent": "#847dff",
    25      "accent_alt": "#219ff8"
    26    },
    27    "type": {
    28      "display": {
    29        "family": "Lyondisplay App",
    30        "fallback": "Cormorant Garamond",
    31        "file_normal": "assets/fonts/CormorantGaramond-normal.woff2",
    32        "file_italic": "assets/fonts/CormorantGaramond-italic.woff2",
    33        "weight": 300,
    34        "note": "Lyondisplay App is a licensed face we do not hold (new spend: needs a person). The font-face named Lyondisplay App points at the Cormorant Garamond 300 files (true italics) until the licensed files replace file_normal and file_italic. One-line swap."
    35      },
    36      "body": {
    37        "family": "Inter",
    38        "file": "assets/fonts/Inter.woff2",
    39        "weight": 500,
    40        "weight_strong": 700
    41      },
    42      "mono": {
    43        "family": "Roboto Mono",
    44        "file": "assets/fonts/RobotoMono.woff2",
    45        "weight": 500,
    46        "tracking_em": 0.14
    47      },
    48      "caption": {
    49        "family": "Inter",
    50        "weight": 700,
    51        "size_px": 64,
    52        "min_size_px": 56,
    53        "line_height": 1.12,
    54        "max_lines": 2,
    55        "deviation": "Captions use Inter 700, not the serif display face: a thin serif at phone size fails the legibility bar. Documented deviation from origin-nature."
    56      },
    57      "hook": { "size_px": 148, "line_height": 0.98, "tracking_em": -0.02, "max_words": 7 }
    58    },
    59    "radius": { "action": 8, "card": 24 },
    60    "video": { "width": 1080, "height": 1920, "fps": 30, "min_caption_contrast": 4.5, "max_seconds_between_visual_changes": 4, "hook_visible_by_s": 0.5, "hook_visible_until_s": 1.5 },
    61    "motion": {
    62      "ease_arrive": "expo.out",
    63      "ease_arrive_alt": "power4.out",
    64      "ease_move": "power2.inOut",
    65      "ease_exit": "power3.in",
    66      "ease_draw": "power3.out",
    67      "enter_s": 0.7,
    68      "move_s": 0.6,
    69      "exit_s": 0.35,
    70      "stagger_s": 0.08,
    71      "start_scale": 0.94,
    72      "enter_distance_px": 36,
    73      "max_tween_s": 1.4,
    74      "css_equivalent": { "ease_out": "cubic-bezier(0.23, 1, 0.32, 1)", "ease_in_out": "cubic-bezier(0.77, 0, 0.175, 1)" },
    75      "banned": ["linear on UI elements", "ease-in on entrances", "scale(0)", "bounce", "repeat:-1 breathing loops"]
    76    },
    77    "safe_zone_ref": "safe-zones.json",
    78    "credit_meta": "zs-agent-business marketing-engine 05-brand"
    79  }

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'import re, subprocess, json
from html import unescape
reader = '\\''/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py'\\''
def source(path, start=None, end=None):
    args = ['\\''python3'\\'', reader, path]
    if start is not None: args.extend([str(start), str(end)])
    result = subprocess.run(args, text=True, capture_output=True, check=True)
    assert '\\''[masked:'\\'' not in result.stdout
    return '\\''\\n'\\''.join(re.sub(r'\\''"'^'"\\s*\\d+  '\\'', '\\'''\\'', line) for line in result.stdout.splitlines())
ns = {'\\''re'\\'': re, '\\''unescape'\\'': unescape}
exec(compile(source('\\''08-audit/checks/HG7.py'\\'', 24, 40) + '\\''\\n'\\'' + source('\\''08-audit/checks/HG7.py'\\'', 97, 126), '\\''<masked-reader-extract>'\\'', '\\''exec'\\''), ns)
claims = source('\\''05-brand/claims.md'\\'')
policy = json.loads(re.search(r'\\''"'```json'"\\n(.*?)"'```'"'\\'', claims, re.S).group(1))
for value in ['\\''¥29'\\'', '\\''JPY 29'\\'', '\\''Pay 29.'\\'', '\\''Subscription: 29.'\\'', '\\''Thirty per hour.'\\'', '\\''The file is thirty per day.'\\'']:
    own = bool(ns['\\''PRICE'\\''].search(value))
    qc = any(re.search(p, value, re.I) for p in policy['\\''price_patterns'\\''])
    print(repr(value), '\\''verifier_price='\\'', own, '\\''production_price='\\'', qc)
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 242ms:
'¥29' verifier_price= False production_price= True
'JPY 29' verifier_price= False production_price= False
'Pay 29.' verifier_price= False production_price= False
'Subscription: 29.' verifier_price= False production_price= False
'Thirty per hour.' verifier_price= True production_price= False
'The file is thirty per day.' verifier_price= False production_price= False

codex
Two price-matcher problems reproduced: it misses yen amounts and treats a standalone hourly throughput count as a price. I’m checking both against the tracked findings before reporting them.
mcp: mishmash-jev/jev_evaluate started
mcp: mishmash-jev/jev_evaluate (completed)
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'import re, subprocess, io
from PIL import Image, ImageDraw, ImageFont
reader = '\\''/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py'\\''
r = subprocess.run(['\\''python3'\\'', reader, '\\''08-audit/checks/HG7.py'\\'', '\\''24'\\'', '\\''40'\\''], text=True, capture_output=True, check=True)
assert '\\''[masked:'\\'' not in r.stdout
code = '\\''\\n'\\''.join(re.sub(r'\\''"'^'"\\s*\\d+  '\\'', '\\'''\\'', ln) for ln in r.stdout.splitlines())
ns = {'\\''re'\\'': re}
exec(compile(code, '\\''<masked-reader-extract>'\\'', '\\''exec'\\''), ns)
font = ImageFont.truetype('\\''/System/Library/Fonts/Helvetica.ttc'\\'', 96)
for label in ['\\''¥29'\\'', '\\''Thirty per hour.'\\'']:
    im = Image.new('\\''RGB'\\'', (1080, 400), '\\''black'\\'')
    ImageDraw.Draw(im).text((30, 150), label, fill='\\''white'\\'', font=font)
    buf = io.BytesIO()
    im.save(buf, format='\\''PNG'\\'')
    p = subprocess.run(['\\''/opt/homebrew/bin/tesseract'\\'', '\\''stdin'\\'', '\\''stdout'\\'', '\\''--psm'\\'', '\\''11'\\''], input=buf.getvalue(), capture_output=True, check=True)
    text = p.stdout.decode().strip()
    print('\\''synthetic_image='\\'', repr(label), '\\''ocr='\\'', repr(text), '\\''verifier_price='\\'', bool(ns['\\''PRICE'\\''].search(text)))
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 468ms:
synthetic_image= '¥29' ocr= '¥29' verifier_price= False
synthetic_image= 'Thirty per hour.' ocr= 'Thirty per hour.' verifier_price= True

codex
Both problems also reproduced through Tesseract on images generated in memory: it read the yen price and throughput line correctly, then HG7 classified each incorrectly. I’m hashing the reviewed file now.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'shasum -a 256 08-audit/checks/HG7.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
7d08e86053ead171dc6adc6ec34f8617b5d070bbfc0a92fbb02762d044769b5c  08-audit/checks/HG7.py

codex
- BLOCK [08-audit/checks/HG7.py:34]: The currency matcher omits yen. Tesseract correctly reads a rendered yen amount, but HG7 records no price hit and can pass with `price_approved=false`. Fix: include yen in the independent matcher and add a planted regression case.
- BLOCK [08-audit/checks/HG7.py:38]: The standalone-rate alternative classifies the throughput caption “Thirty per hour.” as a price, falsely failing HG7 when prices are unapproved. Fix: require monetary context for otherwise ambiguous rates.

TOKEN 08-audit/checks/HG7.py@7d08e86053ead171
VERDICT: FINDINGS
hook: Stop
hook: Stop Completed
tokens used
91,386
- BLOCK [08-audit/checks/HG7.py:34]: The currency matcher omits yen. Tesseract correctly reads a rendered yen amount, but HG7 records no price hit and can pass with `price_approved=false`. Fix: include yen in the independent matcher and add a planted regression case.
- BLOCK [08-audit/checks/HG7.py:38]: The standalone-rate alternative classifies the throughput caption “Thirty per hour.” as a price, falsely failing HG7 when prices are unapproved. Fix: require monetary context for otherwise ambiguous rates.

TOKEN 08-audit/checks/HG7.py@7d08e86053ead171
VERDICT: FINDINGS

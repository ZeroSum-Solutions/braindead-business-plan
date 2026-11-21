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
session id: 01a1f93e-4235-76f1-a4cc-d605e63e979e
--------
user
You are the independent code reviewer (gate CODE) for the acceptance verifier of the ZS Marketing Engine. Your cwd is the engine root. Read-only: do not edit anything and write nothing outside /tmp.
Files under review:
- 08-audit/checks/HG5.py
OUTPUT HYGIENE (hard rule): your whole session is stored and scanned for credential-shaped strings, and a hit voids the review. Source files here hold fake keys, tokens, passwords and card numbers as test fixtures. Read every file under review, every test and every data file ONLY through the masking reader: `python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py <file> [startline endline]` (numbered lines) and `python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep <regex> <file>...` (search). Never use cat, sed, head, tail, rg, grep, awk or python open() on a repo file, except to run `shasum -a 256 <file>`, `wc` and `ls`. Never write a key, token, password or card-like string in your answer, not even a fixture: say 'a key-shaped fixture on line N'. The reader prints [masked:N] where it hid one; treat it as an opaque value.
Context: 01-plan/RUBRIC.md is the rubric; a check file `08-audit/checks/<ID>.py` defines run(ctx) and returns ctx.all_of(parts); the framework is 03-pipelines/verify/ (runner.py, ctx.py, checklib.py, codegate.py, daylib.py, capmeasure.py, astra.py). Scoring is all or nothing per row. A check must recompute from bytes and must not trust a pipeline's own report. It must never send, post or spend. Rows that need a person (HUMAN) must return waiting, never pass; the machine half of a HUMAN row may pass its machine parts.
08-audit/findings.jsonl lists limitations that are already known and tracked (status open or tracked, with the file named in `file`). Do not report a defect that is already listed there for the same file and cause; report only new defects and any listed item that is wrongly marked fixed.
Review each file for: (1) false pass: a vacuous truth (an empty list passes, a regex that matches too much, a path that exists but is not verified, a swallowed exception, a cached or stale value, an or that hides a failure); (2) false fail or crash on true input; (3) whether it proves what the rubric row asks and whether the planted tests are real; (4) any command that could write outside a temp dir, spend money, call api.anthropic.com or api.openai.com, or post to a real person. Verify every finding against the code before you report it; do not report style.
Output: findings, one per line, in the form `- BLOCK|WARN|NIT [relative/path:line]: defect, and what input makes the check give the wrong answer. Fix: one sentence.` BLOCK = a wrong pass, or a crash or wrong fail that misleads the score. WARN = a weaker check than the rubric asks. Then, for every file listed, run `shasum -a 256 <file>` and print one line `TOKEN <relative/path>@<first 16 hex of the sha256>`. If you have no BLOCK and no WARN, the message must contain no finding lines (write `No findings.`), and the last line must be `VERDICT: CLEAN`; otherwise the last line is `VERDICT: FINDINGS`.
codex
I’ll review HG5 against the rubric and framework, use the masking reader for all repository content, and check findings against the tracked limitations.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /Users/zero-suminc./.codex/plugins/cache/openai-curated-remote/superpowers/7.0.1/skills/using-superpowers/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 379ms:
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
/bin/zsh -lc pwd in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine

exec
/bin/zsh -lc 'ls -la AGENTS.md CLAUDE.md ../AGENTS.md ../BRIEF.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 0ms:
ls: AGENTS.md: No such file or directory
ls: CLAUDE.md: No such file or directory
-rw-r--r--@ 1 zero-suminc.  staff   3240 Nov 19 02:25 ../AGENTS.md
-rw-r--r--@ 1 zero-suminc.  staff  10114 Nov 19 02:25 ../BRIEF.md

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep HG5 01-plan/RUBRIC.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /Users/zero-suminc./.codex/skills/karpathy-guidelines/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG5.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG5|HG-5|H[.]G[.]5' 08-audit/findings.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 133ms:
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

 succeeded in 209ms:
01-plan/RUBRIC.md:28:| HG5 | Rights line on every shipped asset | Every file in `O/` that a person could post has a `rights.json` with inputs, source, licence, scope and AI disclosure. | `A/checks/HG5.json` | CMD |

 succeeded in 324ms:
08-audit/findings.jsonl:337:{"file":"08-audit/checks/D1.py","finding_ids":["R052"],"fix":"Manifest must name role source-footage inputs; ffprobe must find a video stream in each and each must re-hash. The 3-minute minimum belongs to HG5, not the D1 row.","id":"P13-D1-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md","status":"fixed","title":"original footage not proven","verdict
08-audit/findings.jsonl:464:{"file":"08-audit/checks/HG5.py","finding_ids":["R134","R690"],"fix":"The scan now also covers .eml, .html/.htm, .jsonld, .xml, .txt, .vtt and .srt anywhere under O (only the per-version review.html and the top-level planning calendar.html are internal). The run covers 237 files, all with a rights.json.","id":"P13-HGb-5.1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transc
08-audit/findings.jsonl:465:{"file":"08-audit/checks/HG5.py","finding_ids":["R513","R135"],"fix":"An evidence path is excluded only when it resolves inside 07-outputs/acceptance-01/day01/seeded/ with no '..'. Any other declared path (for example v1/final-9x16.mp4) stays in the rights scan.","id":"P13-HGb-5.2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md; 08-audit/chec
08-audit/findings.jsonl:466:{"file":"08-audit/checks/HG5.py","finding_ids":["R339","R136","R700"],"fix":"inputs must be a non-empty list of non-blank strings, and the other fields must be non-blank strings. A path must exist exactly; a glob runs only when the input itself writes '*'; '..' is refused; BRIEF.md is now checked. The lookup in the enclosing repo stays, because sell/, research/ and BRIEF.md really live one level a
08-audit/findings.jsonl:467:{"file":"08-audit/checks/HG5.py","finding_ids":["R338","R696"],"fix":"The regex is now grouped (not ... post/publish, a whole-word 'internal' or 'never posted'). A scope that also says it may be posted (approved/ready/cleared to post, post to the grid/feed/...) fails. A manifest with no postable key is still accepted: the aeo, email, product and learning manifests have no such key, and the rubric 
08-audit/findings.jsonl:468:{"file":"08-audit/checks/HG5.py","finding_ids":["R521","R701","R342"],"fix":"The check now requires v1 and v2 and loops over daylib.versions(ctx). A negated 'no Higgsfield' no longer triggers the job-ID rule. R342's eml and seeded points are fixed in 5.1 and 5.2. Comparing manifest.rights to rights.json is not asked by HG5.","id":"P13-HGb-5.5","package":"P13","severity":"BLOCK","source":"08-audit/
08-audit/findings.jsonl:628:{"file":"08-audit/checks/HG5.py","fix":"HG5 counts .md as postable; it now fails honestly on 07-outputs/acceptance-01/week (no rights.json).","id":"P13S-B11","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Rights inventory excludes Markdown","verdict":"Real"}

 succeeded in 399ms:
     1  """HG5: a rights line on every shipped asset. Walks every file under ctx.O that a person could post (media, PDFs, AEO pages, email drafts and Markdown scripts and captions)
     2  and finds the nearest rights.json at or above its folder. Each rights.json must carry inputs, source, licence, scope and an AI disclosure,
     3  inputs that name repo paths must exist, generated clips must name their job IDs, and an internal rehearsal must say it is not for posting
     4  and match its manifest's postable flag. Files the pack declares as test evidence (seeded-tests.json) are excluded and counted."""
     5  import re
     6  from pathlib import Path
     7  
     8  O = "07-outputs/acceptance-01"
     9  MEDIA = {".mp4", ".mov", ".webm", ".mkv", ".m4v", ".avi", ".mpeg", ".mpg", ".ogv",
    10           ".m4a", ".mp3", ".wav", ".aac", ".flac", ".ogg", ".oga", ".opus", ".aiff",
    11           ".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", ".avif", ".heic", ".heif", ".bmp", ".tif", ".tiff",
    12           ".pdf", ".docx", ".pptx", ".xlsx", ".zip"}
    13  # text a person could post or send: email drafts, web pages and their structured data and feeds, caption files
    14  POST_TEXT = {".eml", ".html", ".htm", ".xhtml", ".json", ".jsonld", ".xml", ".txt", ".vtt", ".srt", ".md", ".markdown", ".csv", ".tsv", ".rtf"}
    15  INTERNAL_DATA = {".jsonl", ".fp"}  # ledgers and pipeline fingerprints
    16  # Exact internal report paths, schema markers and complete top-level fields.
    17  INTERNAL_JSON = {
    18      "manifest.json": ("review-manifest-v1", "schema acceptance base phase o_digest file_count files evidence note"),
    19      "calendar.json": ("calendar-v1.0.0", "version built_for first_day last_day go_live soft_launch target_hours_per_week rows weeks"),
    20      "day01/approval-demo.json": ("approval-demo-v1", "schema day store v1_digest v2_digest digests_differ steps changed_fields v1_approval_allows_v1 v1_approval_fails_on_v2 tick_steps tick_follows_ledger_only note"),
    21      "day01/human-open.json": ("human-open-v1", "schema day packs items note"),
    22      "day01/recovery-test.json": ("recovery-test-v1", "schema day version ok after_kill replay edl_replay"),
    23      "day01/seeded-tests.json": ("seeded-tests-v1", "schema day pack ran_at tests all_caught"),
    24      **{f"day01/change-request-v{v}.json": ("change-request-v1", "schema from_version to_version note resolved wall_s limit_s within_limit v1_unchanged v1_manifest_sha256 v2_manifest_sha256") for v in (2, 3)},
    25  }
    26  # internal review pages that are never posted (the per-version review page and the top-level planning calendar)
    27  INTERNAL_FILES = {"review.html", "calendar.html", "day01/v1/review.html", "day01/v2/review.html", "day01/v3/review.html", "day01/.lock"}
    28  FIELDS = ("inputs", "source", "licence", "scope", "ai_disclosure")
    29  ACTION = r"(?:post(?:ed|ing|able|s)?|publish(?:ed|ing|able)?|publication|upload(?:ed|ing|s)?|shar(?:e|ed|ing)|releas(?:e|ed|ing)|send(?:ing)?|sent|distribution)"
    30  PERMISSION = r"(?:approved|ready|cleared|ok|okay|fine|free|allowed|permitted|authori[sz]ed)"
    31  SCOPE_CLAUSE = re.compile(
    32      rf"[.;,\n]|\b(?:but|however)\b|\band\b(?=\s+(?:public(?:ly)?\s+)?{ACTION}\s+(?:(?:is|are)\s+)?{PERMISSION}\b)", re.I)
    33  PROHIBITION = re.compile(
    34      rf"\b(?:not\s+(?:(?:yet\s+)?{PERMISSION}\s+(?:to|for)\s+|for\s+|to\s+)?|never\s+|no\s+(?:permission\s+to\s+)?|"
    35      rf"(?:do|may|can|must|should|will|shall|could|would)\s+not\s+|cannot\s+)(?:be\s+)?(?:public(?:ly)?\s+)?{ACTION}\b"
    36      rf"(?:\s*(?:and|or|/)\s*(?:public(?:ly)?\s+)?{ACTION}\b)*"
    37      rf"(?:\s+(?:(?:is|are)\s+)?{PERMISSION}\b)?(?!\s+(?:restrictions?|prohibitions?|bans?|limits?)\b)|"
    38      rf"\b{ACTION}\s+(?:(?:is|are)\s+)?(?:not\s+{PERMISSION}|prohibited|forbidden|banned)\b", re.I)
    39  USAGE_RESTRICTION = re.compile(
    40      r"\b(?:no|not\s+for)\s+(?:(?:commercial|external)\s+use|resale|modifications?)\b"
    41      r"(?:\s+(?:(?:is|are)\s+)?(?:allowed|permitted))?(?=\s*(?:[.;,]|$|\band\b))", re.I)
    42  INTERNAL_PERMISSION = re.compile(
    43      rf"\b{PERMISSION}\s+for\s+internal[ -]+(?:review|use|rehearsal)(?:[ -]+only)?(?=\s*(?:[.;]|$))", re.I)
    44  HIGGSFIELD_UNUSED = re.compile(
    45      r"(?:no\s+higgsfield(?:\s+(?:media|generation|assets?|footage|clips?|images?|videos?))?"
    46      r"(?:\s+(?:(?:was|were)\s+)?used)?|higgsfield\s+(?:(?:was|is)\s+)?(?:not|never)\s+used|"
    47      r"higgsfield\s+(?:has|had)\s+(?:not|never)\s+been\s+used|"
    48      r"(?:(?:we|i)\s+)?(?:did|do)\s+not\s+use\s+higgsfield)"
    49      r"(?:\s+(?:for|in|to\s+(?:create|produce|make|generate))\s+(?:this|these|the)\s+"
    50      r"(?:assets?|packs?|rehearsals?|projects?|videos?|clips?|images?|footage))?", re.I)
    51  
    52  
    53  def internal_json(ctx, relb, rel):
    54      record = INTERNAL_JSON.get(relb)
    55      if not record:
    56          return False
    57      doc = ctx.json(rel)
    58      marker, fields = record
    59      return isinstance(doc, dict) and (doc.get("schema") or doc.get("version")) == marker and set(doc) == set(fields.split())
    60  
    61  
    62  def higgsfield_used(rights):
    63      inputs = rights.get("inputs")
    64      texts = [str(rights.get(k, "")) for k in ("ai_disclosure", "source", "licence")]
    65      if isinstance(inputs, list):
    66          texts.extend(i for i in inputs if isinstance(i, str))
    67      else:
    68          texts.append(str(inputs))
    69      for text in texts:
    70          text = text.casefold().replace("’", "'").replace("wasn't", "was not").replace("isn't", "is not").replace("didn't", "did not")
    71          for clause in re.split(r"[.;,\n]", text):
    72              if "higgsfield" in clause and not HIGGSFIELD_UNUSED.fullmatch(clause.strip()):
    73                  return True
    74      return False
    75  
    76  
    77  def input_path(value):
    78      """A trailing ' (note)' annotates a path; quote a literal path ending that way."""
    79      value = value.strip()
    80      if value.startswith(('"', "'", "`")):
    81          m = re.fullmatch(r"([\"'`])(.+?)\1(?:\s+\([^\n]*\))?", value)
    82          return m.group(2) if m else value
    83      return re.sub(r"\s+\([^()\n]*\)$", "", value)
    84  
    85  
    86  def rehearsal_scope(scope):
    87      scope = scope.casefold().replace("’", "'").replace("can't", "cannot").replace("won't", "will not")
    88      scope = re.sub(r"\b(\w+)n't\b", r"\1 not", scope)
    89      internal_only = re.search(r"\binternal(?:[ -]+(?:review|use|rehearsal))?[ -]+only\b|\bonly for internal\b", scope)
    90      scope = INTERNAL_PERMISSION.sub(" ", scope)
    91      clauses = [PROHIBITION.subn(" ", clause) for clause in SCOPE_CLAUSE.split(scope)]
    92      rest = ";".join(text for text, _ in clauses)
    93      prohibitions = sum(count for _, count in clauses)
    94      rest = re.sub(r"\bbefore any public post\b", " ", rest)
    95      rest = USAGE_RESTRICTION.sub(" ", rest)
    96      # Unclassified publication clauses and leftover negation do not establish a prohibition.
    97      return bool(prohibitions or internal_only) and not re.search(
    98          rf"\b(?:{ACTION}|{PERMISSION}|not|never|no|without|except|unless)\b", rest)
    99  
   100  
   101  def run(ctx):
   102      parts = []
   103      base = ctx.path(ctx.O)
   104      output = base.relative_to(ctx.root).as_posix()
   105      seeded = f"{output}/day01/seeded/"
   106      ev = set()
   107      st = ctx.json(f"{output}/day01/seeded-tests.json", {}) or {}
   108      for t in st.get("tests", []):
   109          for e in t.get("evidence") or []:
   110              pe = f"{output}/day01/{e}"
   111              if isinstance(e, str) and pe.startswith(seeded) and ".." not in e:
   112                  ev.add(pe)
   113      files, unclassified = [], []
   114      directory_links = [output] if base.is_symlink() else []
   115      for p in sorted(base.rglob("*")):
   116          if p.is_symlink() and p.is_dir():
   117              directory_links.append(p.relative_to(ctx.root).as_posix())
   118              continue
   119          if not p.is_file() or p.name == ".DS_Store":
   120              continue
   121          rel = p.relative_to(ctx.root).as_posix()
   122          relb = p.relative_to(base)
   123          if relb.as_posix() in INTERNAL_FILES or rel in ev:
   124              continue
   125          if p.suffix.lower() == ".json" and not p.is_symlink() and internal_json(ctx, relb.as_posix(), rel):
   126              continue
   127          if p.suffix.lower() in MEDIA | POST_TEXT:
   128              files.append((p, rel))
   129          elif p.suffix.lower() not in INTERNAL_DATA:
   130              unclassified.append(rel)
   131      excluded = [r for r in ev if ctx.path(r).is_file()]
   132      parts.append(("no directory symlinks hide deliverables", not directory_links, f"directory symlinks {directory_links[:4]}"))
   133      parts.append(("every deliverable has a classified format", not unclassified, f"unclassified {unclassified[:4]}"))
   134      rights_by_dir = {}
   135      uncovered = []
   136      for p, rel in files:
   137          d = p.parent
   138          found = None
   139          while True:
   140              rj = d / "rights.json"
   141              if rj.is_file():
   142                  found = ctx.rel(rj)
   143                  break
   144              if d == base or base not in d.parents:
   145                  break
   146              d = d.parent
   147          if found:
   148              rights_by_dir.setdefault(found, []).append(rel)
   149          else:
   150              uncovered.append(rel)
   151      parts.append((f"every postable file under {output} has a rights.json at or above its folder", bool(files) and not uncovered,
   152                    f"{len(files)} postable files under {len(rights_by_dir)} rights files; {len(excluded)} declared test evidence; uncovered {uncovered[:4]}"))
   153      bad, internal_bad, missing_in, job_bad = [], [], [], []
   154      for rj, covered in sorted(rights_by_dir.items()):
   155          r = ctx.json(rj, {}) or {}
   156          ins = r.get("inputs")
   157          empty = [k for k in FIELDS if k != "inputs" and not (isinstance(r.get(k), str) and r.get(k).strip())]
   158          if not (isinstance(ins, list) and ins and all(isinstance(i, str) and i.strip() for i in ins)):
   159              empty.insert(0, "inputs")
   160          if empty:
   161              bad.append(f"{rj}: empty or malformed {empty}")
   162          for i in ins if isinstance(ins, list) else []:
   163              if not isinstance(i, str):
   164                  continue
   165              pth = input_path(i)
   166              if re.match(r"^[a-z][a-z0-9+.-]*://", pth, re.I) or not ("/" in pth or Path(pth).suffix):
   167                  continue
   168              if Path(pth).is_absolute() or ".." in Path(pth).parts:
   169                  missing_in.append(f"{rj}: {pth} (absolute path or parent segment)")
   170                  continue
   171              # Inputs may be relative to the engine or its containing repository.
   172              bases = (Path(ctx.root), Path(ctx.root).parent)
   173              hit = any((b / pth).exists() for b in bases)
   174              if not hit and any(c in pth for c in "*?["):
   175                  hit = any(any(p.exists() for p in b.glob(pth)) for b in bases)
   176              if not hit:
   177                  missing_in.append(f"{rj}: {pth}")
   178          ids = r.get("job_ids")
   179          if higgsfield_used(r) and not (isinstance(ids, list) and ids and all(isinstance(i, str) and i.strip() for i in ids)):
   180              job_bad.append(rj)
   181          if r.get("internal_rehearsal"):
   182              sc = str(r.get("scope", ""))
   183              if not rehearsal_scope(sc):
   184                  internal_bad.append(f"{rj}: scope does not say not for posting, or also says it may be posted")
   185              man = ctx.json(rj.replace("rights.json", "manifest.json"), {}) or {}
   186              if "postable" in man and man["postable"] is not False:
   187                  internal_bad.append(f"{rj}: rehearsal but manifest postable is {man['postable']}")
   188      parts.append(("each rights.json has inputs, source, licence, scope and AI disclosure, all non-empty", not bad, "; ".join(bad[:3])))
   189      parts.append(("every repo path named in a rights.json input exists", not missing_in, "; ".join(missing_in[:3])))
   190      parts.append(("a rights line that records Higgsfield use names its job IDs", not job_bad, "; ".join(job_bad)))
   191      parts.append(("every rehearsal rights.json says it is not for posting, and its manifest agrees (postable false)", not internal_bad, "; ".join(internal_bad[:3])))
   192      vs = sorted(p.name for p in (base / "day01").glob("v*") if p.is_dir())
   193      parts.append(("Day 1 has at least v1 and v2", "v1" in vs and "v2" in vs, f"versions {vs}"))
   194      for v in vs:
   195          man = ctx.json(f"{output}/day01/{v}/manifest.json", {}) or {}
   196          parts.append((f"{v} the rights line is in the pack's own post-checklist and manifest", "Rights:" in ctx.text(f"{output}/day01/{v}/post-checklist.md") and bool(man.get("rights")),
   197                        f"manifest rights {str(man.get('rights'))[:40]}"))
   198      return ctx.all_of(parts)

codex
I’m applying the Karpathy review guidelines to verify concrete failure cases. HG5 checks file coverage, rights fields, input paths, job IDs and rehearsal scopes; I’ll test those boundaries against the tracked findings.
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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 01-plan/RUBRIC.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py ../BRIEF.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py ../AGENTS.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/findings.jsonl 460 470' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/ctx.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/checklib.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 171ms:
   460  {"file":"08-audit/checks/HG4.py","finding_ids":["R500"],"fix":"Only event == model_call rows are counted, at least one is required, and each must carry a non-empty hosts list. Exact equality with `models audit` is not required because the live log grows while checks run.","id":"P13-HG4-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md","status":"fixed","title":"n counts every run row, so a log with only start rows passes","verdict":"Real"}
   461  {"file":"08-audit/checks/HG4.py","finding_ids":["R327"],"fix":"envsafe.tool_env and clean_env are now called with an explicit parent mapping, and os.environ is never touched. A scan of every subprocess call site for tool_env use is not added; the env_report check in HG4-6 covers the model children.","id":"P13-HG4-5","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGa.md","status":"fixed","title":"The test mutates os.environ in the shared runner process","verdict":"Real"}
   462  {"file":"08-audit/checks/HG4.py","finding_ids":["R132","R314","R501","R675"],"fix":"The probe now starts a real child through ctx.sh without env -i and lists which billed key names it sees (must be []). Every model_call row's env_report.billed_keys_present must be exactly false. No launchd plist or .env file may name a billed key.","id":"P13-HG4-6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGa.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGa.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md; 08-audit/checks/reviews/transcripts/audit-grok-HGa.md","status":"fixed","title":"`env -i` clears the env inside the probe, so 'absent' is always printed","verdict":"Real"}
   463  {"file":"08-audit/checks/HG4.py","finding_ids":["R133","R316","R498","R674"],"fix":"Zero hits are now required across bin, 02-stack, 03-pipelines and 04-agents. Python is checked by AST: billed URLs or host literals anywhere except deny-named assignments and docstrings, plus Anthropic/OpenAI clients without base_url. Shell/JS and bin scripts are checked for scheme URLs, case-insensitively.","id":"P13-HG4-7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGa.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGa.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md; 08-audit/checks/reviews/transcripts/audit-grok-HGa.md","status":"fixed","title":"len(code) <= 3 lets up to three files call billed hosts, and bin/02-stack/04-agents and SDK clients are not scanned","verdict":"Real"}
   464  {"file":"08-audit/checks/HG5.py","finding_ids":["R134","R690"],"fix":"The scan now also covers .eml, .html/.htm, .jsonld, .xml, .txt, .vtt and .srt anywhere under O (only the per-version review.html and the top-level planning calendar.html are internal). The run covers 237 files, all with a rights.json.","id":"P13-HGb-5.1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Postable-file scan skips email, AEO and other text deliverables outside pages/","verdict":"Real"}
   465  {"file":"08-audit/checks/HG5.py","finding_ids":["R513","R135"],"fix":"An evidence path is excluded only when it resolves inside 07-outputs/acceptance-01/day01/seeded/ with no '..'. Any other declared path (for example v1/final-9x16.mp4) stays in the rights scan.","id":"P13-HGb-5.2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md; 08-audit/checks/reviews/transcripts/round1-HGb.md","status":"fixed","title":"Any path listed as evidence in seeded-tests.json skips the rights check","verdict":"Real"}
   466  {"file":"08-audit/checks/HG5.py","finding_ids":["R339","R136","R700"],"fix":"inputs must be a non-empty list of non-blank strings, and the other fields must be non-blank strings. A path must exist exactly; a glob runs only when the input itself writes '*'; '..' is refused; BRIEF.md is now checked. The lookup in the enclosing repo stays, because sell/, research/ and BRIEF.md really live one level above the engine root.","id":"P13-HGb-5.3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGb.md; 08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Input validation: prefix glob, non-list or blank fields, and BRIEF.md skipped","verdict":"Real"}
   467  {"file":"08-audit/checks/HG5.py","finding_ids":["R338","R696"],"fix":"The regex is now grouped (not ... post/publish, a whole-word 'internal' or 'never posted'). A scope that also says it may be posted (approved/ready/cleared to post, post to the grid/feed/...) fails. A manifest with no postable key is still accepted: the aeo, email, product and learning manifests have no such key, and the rubric does not ask for it, so requiring it would fail valid packs.","id":"P13-HGb-5.4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Rehearsal scope regex accepts any 'internal', even 'internal, approved to post'","verdict":"Real"}
   468  {"file":"08-audit/checks/HG5.py","finding_ids":["R521","R701","R342"],"fix":"The check now requires v1 and v2 and loops over daylib.versions(ctx). A negated 'no Higgsfield' no longer triggers the job-ID rule. R342's eml and seeded points are fixed in 5.1 and 5.2. Comparing manifest.rights to rights.json is not asked by HG5.","id":"P13-HGb-5.5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGb.md","status":"fixed","title":"Hardcoded v1-v3 loop fails a valid two-version pack","verdict":"Real"}
   469  {"file":"08-audit/checks/HG6.py","finding_ids":["R512","R139","R688"],"fix":"When a pack's rights declare a filmed or recorded person, the Day 1 frames are asked whether a person looks AI-generated. When the rights say no person was recorded (as today), any person still fails. The Day 1 UI question was not added: the footage is a real terminal screen replay, and HG6 bans generated screens, not captured ones.","id":"P13-HGb-6.1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md; 08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Day 1 frame question rejects any real person, not only a generated one","verdict":"Real"}
   470  {"file":"08-audit/checks/HG6.py","finding_ids":["R694"],"fix":"The manifest, intent and weekly-cap credits must each be a real number (not bool) before they are compared for equality.","id":"P13-HGb-6.2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Missing credits compare equal (None == None == None)","verdict":"Real"}

 succeeded in 263ms:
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

 succeeded in 303ms:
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

 succeeded in 317ms:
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

 succeeded in 350ms:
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
   101  
   102  ## H. Measure and learn (6)
   103  
   104  | ID | Pts | Observable check | Proof artefact | Judge |
   105  |---|---|---|---|---|
   106  | H1 | 3 | Replay metrics for at least 10 rehearsal posts at 24 h, 48 h and 7 d. Each metric keeps numerator, denominator, source, timezone and window. Missing shows "unavailable", never zero. A late first read cannot fill a missed window. Duplicate imports dedupe; conflicting readings both stay. Every post joins to its spec; an orphan post fails verify. Hold is never inferred from average watch. Lift normalisation matches a hand calculation on a seeded set. | `data/_rehearsal/metrics.jsonl`, `A/checks/H1.json` | CMD |
   107  | H2 | 3 | `O/learning/dashboard.html` leads with `BRIEF.md` section 8 business measures (paid pilots, accepted work, cash, calls, citations) before asset counts. Rehearsal data sits in a separate labelled view. `monday.md` has winners and losers with shared spec fields, one experiment with a stop rule, three proposed changes, and "not tuned" for calibration below 30 posts. Every figure matches the SQL (spot check of 10). | `O/learning/`, `A/checks/H2.json` | CMD plus HUMAN (Monday review read-through) |
   108  
   109  ## I. Judging and audit (9)
   110  
   111  | ID | Pts | Observable check | Proof artefact | Judge |
   112  |---|---|---|---|---|
   113  | I1 | 3 | The judge panel is calibrated per asset type: 3 anchors and 3 slop controls; a judge counts only if it ranks every anchor above every slop control; invalid judges are dropped and logged. Each judge's accepted modality is probed and recorded (text, frames, video). At least three families active. The blind pack contains no model, prompt or QC names (lint). Key sealed until verdicts lock. Removing a ballot or changing the candidate hash makes the check fail. | `04-agents/judges/`, `A/blind/calibration.json`, `A/checks/I1.json` | CMD |
   114  | I2 | 3 | For every video, still, script, email and AEO example, each judge's mean is 4.4 or more, every dimension 4.0 or more, the candidate beats the matched comparison cut and all three slop controls. Ties and missing data fail. Each judge cites a timestamp per dimension and one observation from the last third. | `A/blind/*/verdicts.json`, `A/blind/summary.json` | PANEL |
   115  | I3 | 1 | Human "would post as is" score of 4 or 5 per example type, signed by the named person (videos: Devin and one of Alex or Meagan; AEO: Meagan; email: the ZAB-55 approver, Devin until it settles). Both complete films played with sound at phone size. The record is a human message in `A/decisions.jsonl`; the gate tests prove a model cannot write it. | `A/decisions.jsonl` | HUMAN |
   116  | I4 | 2 | GPT-6.2 Astra reads the evidence files (not the scorecard) and scores this rubric. Its total is within 2 points of the code score. Every difference is explained. No criterion Astra marks failed is marked passed by code. | `A/astra-scorecard.md`, `A/checks/I4.json` | ASTRA |
   117  
   118  ## J. Operations (2)
   119  
   120  | ID | Pts | Observable check | Proof artefact | Judge |
   121  |---|---|---|---|---|
   122  | J1 | 2 | Nine launchd plists `com.zs.zab.engine.*` exist in `02-stack/launchd/`, pass `plutil -lint`, and are installed and loaded (`launchctl print` shows each). Each job is idempotent, persists its slot date and last-success watermark, and catches up once after a sleep. A failed job posts one line to `#agent-alerts` with a log path (receipt). Dry-run of the Monday job writes `runs` rows. A quiet scan makes no model call. | `A/checks/J1.json`, `02-stack/launchd/` | CMD |
   123  
   124  ## K. OpenMausBot sandbox pilot (2)
   125  
   126  | ID | Pts | Observable check | Proof artefact | Judge |
   127  |---|---|---|---|---|
   128  | K1 | 2 | The pilot runs from `/Users/zero-suminc./projects/tools/third-party/OpenMausBot` (Apache-2.0; pinned HEAD recorded) with: Ask approval, "Ask every time" for sends, analytics off, no Composio, tunnel, relay or Cloud, engines `claude` and `codex` only, no `ANTHROPIC_API_KEY` in the child environment, token caps, and an inert send target. Five receipts with command output: (a) a scheduled routine fires; (b) an approval card reaches a phone over a private route; (c) a send is refused without a card; (d) no billed `api.anthropic.com`/`api.openai.com` use and no billing key (subscription CLI traffic is allowed); (e) a token cap stops a runaway test. Whether auto-update can be turned off is recorded. If a check fails the pilot closes and the failure is named; that outcome with an honest receipt still passes K1 only if the failure is real and recorded, never hidden. Nothing in the engine (bin, pipelines, agents, brand, templates, launchd, `09-mausbot`) depends on the pilot: no file names its state folder, ports 18899/18900, inert sink or `02-stack/openmausbot`. Production MausBot use (`09-mausbot`, `gate/mausbot.py`) is not the pilot; it is scored by its own rows and never counts toward K1. | `A/openmausbot/receipts/`, `A/checks/K1.json` | CMD plus ASTRA |
   129  
   130  ---
   131  
   132  ## Point table
   133  
   134  | Section | Points | Rows |
   135  |---|---|---|
   136  | A Foundation and data | 10 | A1 2, A2 3, A3 3, A4 2 |
   137  | B Gates and approvals | 14 | B1 3, B2 4, B3 3, B4 2, B5 2 |
   138  | C Intel, plan, script, calendar | 12 | C1 3, C2 4, C3 2, C4 3 |
   139  | D Founder video | 24 | D1 2, D2 3, D3 4, D4 3, D5 2, D6 4, D7 3, D8 3 |
   140  | E Product film | 8 | E1 3, E2 3, E3 1, E4 1 |
   141  | F Stills | 5 | F1 3, F2 2 |
   142  | G AEO and email | 8 | G1 4, G2 4 |
   143  | H Measure and learn | 6 | H1 3, H2 3 |
   144  | I Judging and audit | 9 | I1 3, I2 3, I3 1, I4 2 |
   145  | J Operations | 2 | J1 2 |
   146  | K OpenMausBot pilot | 2 | K1 2 |
   147  | **Total** | **100** | **Pass 98** |
   148  
   149  ## Where a human is the only way to score
   150  
   151  Rows that need a person's signed record: B3 (one genuine approval), D6 (privacy tick), D8 (timed reviewer test), E2 (claims tick), G1 (claims tick), H2 (Monday read-through), I3 (would-post scores). These are listed in SPEC 6.4. The gate tests prove a model cannot write them. If a person has not answered by Gate A, the row stays at 0 and the run is reported as "waiting on a person", not failed by the machine. The 98 mark cannot be reached without those records; that is intended.
   152  
   153  ## Mapping to the source specs
   154  
   155  | Merged row | Fable | Astra |
   156  |---|---|---|
   157  | A1-A4 | foundation criteria in A | R01 |
   158  | B1-B5, HG1-HG2 | HG1, HG2, gate criteria | R02-R04 |
   159  | C1-C4 | intel, plan, script criteria | R05, R06 |
   160  | D1-D8 | founder video criteria | R07-R09 |
   161  | E1-E4 | product film criteria | R10 |
   162  | F1-F2 | stills criteria | R10 |
   163  | G1-G2 | AEO and email criteria | R11, R12 |
   164  | H1-H2 | measure and learn criteria | R13 |
   165  | I1-I4 | judge and audit criteria | R14, R15 |
   166  | J1, K1 | ops criteria | optional experiment |

 succeeded in 324ms:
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
   146      # Captured test stdout precedes pytest's own final report and proves no result.
   147      headers = list(re.finditer(r"^=+ short test summary info =+[ \t]*$", c.out, re.M))
   148      report = c.out[headers[-1].end():] if headers else ""
   149      summaries = re.findall(r"^(?:=+ )?\d+ [^\n]+ in \d+(?:\.\d+)?s[^\n]*$", report, re.M)
   150      summary = summaries[-1] if summaries else ""
   151      m = re.search(r"(\d+) passed", summary)
   152      f = re.search(r"(\d+) failed", summary)
   153      n = int(m.group(1)) if m else 0
   154      failed = re.findall(r"^FAILED (\S+)", report, re.M)
   155      passed_ids = re.findall(r"^PASSED (\S+)", report, re.M)
   156      passed_names = {i.split("[", 1)[0].split("::")[-1] for i in passed_ids}
   157      not_run = {k: int(v) for v, k in re.findall(r"(\d+) (skipped|xfailed|xpassed|deselected|errors?)\b", summary)}
   158      missing = [r for r in require if r not in passed_names and not ("::" in r and any(
   159          re.search(r"(?:^|/|::)" + re.escape(r) + r"(?=$|::)", i.split("[", 1)[0]) for i in passed_ids))]
   160      ok = c.ok and n >= min_tests and not f and not not_run and not missing
   161      detail = f"{n} passed" + (f", {f.group(1)} failed: {', '.join(x.split('::')[-1] for x in failed[:3])}" if f else "")
   162      if not_run:
   163          detail += f"; not run or not clean: {not_run}"
   164      if require:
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
   181          except ValueError:
   182              return {}
   183  
   184  
   185  def part_from(name: str, ok: bool, detail: str = "") -> tuple[str, bool, str]:
   186      return (name, bool(ok), detail[:240])
   187  
   188  
   189  def human(ctx, parts, *, record_ids=(), pending_extra=(), external: bool = False, who: str = "a named person"):
   190      """A row with a HUMAN half. Machine parts fail the row when they fail; when they all hold and a person's signed
   191      record is missing the row is `waiting on a person` (earns 0, says exactly what is missing).
   192  
   193      Only a record that `decisions.status` re-verified on Slack (state `recorded` in `ctx.shared.dec`, see
   194      decisions.verify_row) clears the wait. A call that names no record id cannot pass: a bare ledger row such as
   195      {"decision": "approve", "carrier": "slack_thread"} is not a signed record.
   196  
   197      A record whose carrier is another pipeline (the gate ledger for B3 and D6, the product tick for E2, the watchlist
   198      approval for C1) is passed as `external=True` only when the check itself just re-verified that carrier from the
   199      live thread and bytes; a check that has no pending item and did not verify its carrier cannot pass by saying so."""
   200      r = ctx.all_of(parts)
   201      if not r["passed"]:
   202          return r
   203      dec = getattr(ctx.shared, "dec", {}) or {}
   204      pending = [i for i in record_ids if dec.get(i, {}).get("state") != "recorded"] + list(pending_extra)
   205      if not record_ids and not external and not pending:
   206          pending = ["no re-verified signed record is named for this row (a ledger row alone does not count; the check must "
   207                     "name a decisions record id)"]
   208      if pending:
   209          return ctx.waiting(r["observed"], f"{who}: {'; '.join(pending)} (see 08-audit/acceptance-01/decisions.jsonl)", parts=r.get("parts"))
   210      return r
   211  
   212  
   213  def jev_noul(images: dict, questions: dict, *, timeout: float = 90.0) -> dict | None:
   214      """One TypeSafe Jev call through the `jev-decide` CLI (it holds the key). `images` maps a reference (6-32 chars of
   215      [A-Za-z0-9._:-]) to a PNG path; each question says 'in state key frame'. Returns {question: probability} or None on any failure."""
   216      import subprocess
   217      from _lib import envsafe
   218      if len(images) != 1 or not questions:          # the questions name one state key `frame`: one image per call
   219          return None
   220      payload = json.dumps({"state": {"frame": next(iter(images))}, "questions": questions, "timeout": timeout,
   221                            "images": {k: str(v) for k, v in images.items()}})
   222      env, _ = envsafe.clean_env(keep=("TYPESAFE_API_KEY",))        # no billed key or posting token reaches the child
   223      try:
   224          r = subprocess.run(["jev-decide"], input=payload, capture_output=True, text=True, timeout=timeout + 40, env=env)
   225          ans = json.loads(r.stdout).get("answers", {}) if r.returncode == 0 else {}
   226          if not isinstance(ans, dict) or not set(questions) <= set(ans):
   227              return None
   228          return {q: float(ans[q]["noul"]) for q in questions}
   229      except (OSError, ValueError, KeyError, TypeError, subprocess.TimeoutExpired):
   230          return None
   231  
   232  
   233  def manifest_part(ctx, reldir: str, name: str = "", *, min_outputs: int = 1, fname: str = "manifest.json") -> tuple[str, bool, str]:
   234      """Re-hash every output and every hashed input listed in `<reldir>/manifest.json` from the bytes. Paths resolve
   235      against the manifest's own folder only; a listed output, or a listed input that carries a sha256, that is missing
   236      fails. An input without a path (an asset id) is not a file to re-hash."""
   237      man = ctx.json(f"{reldir}/{fname}", {}) or {}
   238      if not isinstance(man, dict):
   239          man = {}
   240      base = ctx.path(reldir)
   241      bad, n = [], 0
   242      for side in ("outputs", "inputs"):
   243          for e in man.get(side, []) or []:
   244              if not isinstance(e, dict):
   245                  bad.append(f"{side} entry {str(e)[:40]} is not an object")
   246                  continue
   247              p = e.get("path") or ""
   248              if not p:
   249                  if side == "outputs":
   250                      bad.append("an output has no path")
   251                  continue
   252              f = base / p
   253              if not f.is_file():
   254                  if side == "outputs" or e.get("sha256"):
   255                      bad.append(f"{p} missing")
   256                  continue
   257              n += 1
   258              if ctx.sha(f) != e.get("sha256"):
   259                  bad.append(f"{p} changed since the manifest")
   260      outs = len(man.get("outputs", []) or [])
   261      return (name or f"{reldir}/{fname} re-hashes", bool(man) and outs >= min_outputs and not bad, f"{outs} outputs, {n} files re-hashed; {'; '.join(bad[:3]) or 'all match'}")
   262  
   263  
   264  def eng_part(ctx, name: str, *args: str, timeout: int = 300, expect: str | None = None) -> tuple[str, bool, str]:
   265      """Run `bin/engine <args>` once (cached) and pass on exit 0 (and, when `expect` is a regex, when the output matches it)."""
   266      r = ctx.engine(*args, timeout=timeout)
   267      ok = r.ok and (expect is None or bool(re.search(expect, r.out)))
   268      tail = [ln for ln in r.out.strip().splitlines() if ln.strip()][-1:] or [""]
   269      return (name, ok, f"exit {r.rc}; {tail[0][:150]}")
   270  
   271  
   272  def tests_part(ctx, name: str, pipeline: str, *, min_tests: int = 1) -> tuple[str, bool, str]:
   273      """`bin/engine test --only <pipeline>` (unittest): exit 0 and at least `min_tests` tests ran and were not skipped."""
   274      r = ctx.engine("test", "--only", pipeline, timeout=900)
   275      n = sum(int(x) for x in re.findall(r"Ran (\d+) tests?", r.out))
   276      skipped = sum(int(x) for x in re.findall(r"skipped=(\d+)", r.out))
   277      xfail = sum(int(x) for x in re.findall(r"expected failures=(\d+)", r.out))
   278      real = n - skipped - xfail
   279      return (name, r.ok and real >= min_tests, f"ran {n} tests, {skipped} skipped, {xfail} expected failures; exit {r.rc}")
   280  
   281  
   282  def _num(x) -> float | None:
   283      return float(x) if isinstance(x, (int, float)) and not isinstance(x, bool) else None
   284  
   285  
   286  DIMENSIONS = ("opening_clarity", "truthful_proof", "visual_continuity", "phone_readability", "pacing_structure", "voice")
   287  ROLES = ("candidate", "comparison", "slop-1", "slop-2", "slop-3")
   288  
   289  
   290  def _judge_from_ballot(core, jdir: Path, judge: str, ballot: dict, labels: dict, family: str, modality: str) -> tuple[bool, str]:
   291      """Recompute one judge's rule from the raw ballot (SPEC 6.3): the ballot must be valid for the folder the judge saw (all six
   292      dimensions as integers 1-5, a citation per dimension that points inside the item, a note, a last-third observation), the
   293      candidate's mean 4.4+, every dimension 4+, strictly above the comparison and all three slop controls, and ranked first."""
   294      labels = {str(k): str(v) for k, v in (labels or {}).items()}
   295      if sorted(labels.values()) != sorted(ROLES):
   296          return False, f"{judge}: the key's labels do not name exactly {list(ROLES)}"
   297      if not family or ballot.get("family") != family:
   298          return False, f"{judge}: ballot family {ballot.get('family')!r}, roster {family!r}"
   299      if (ballot.get("inputs_consumed") or {}).get("modality") != modality or ballot.get("modality") != modality:
   300          return False, f"{judge}: the ballot does not record the {modality} modality it consumed"
   301      try:
   302          errs = core.validate_ballot(ballot, labels=list(labels), extents=core.extents_for_judge(jdir))
   303      except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
   304          return False, f"{judge}: cannot validate the ballot against its folder ({type(exc).__name__}: {str(exc)[:80]})"
   305      if errs:
   306          return False, f"{judge}: ballot invalid: {errs[0][:140]}"
   307      means = core.ballot_means(ballot)
   308      by_role = {labels[lab]: m for lab, m in means.items()}
   309      cl = next(lab for lab, r in labels.items() if r == "candidate")
   310      cs = ballot["items"][cl]["scores"]
   311      fails = []
   312      if by_role["candidate"] < 4.4:
   313          fails.append(f"mean {by_role['candidate']}")
   314      low = [d for d in DIMENSIONS if cs[d] < 4]
   315      if low:
   316          fails.append(f"dimensions under 4: {low}")
   317      ties = [r for r in ROLES[1:] if not by_role["candidate"] > by_role[r]]
   318      if ties:
   319          fails.append(f"candidate not strictly above {ties}")
   320      rk = ballot["ranking"]
   321      if rk[0] != cl:
   322          fails.append("candidate not ranked first")
   323      return (not fails), f"{judge}: " + ("; ".join(fails) or f"mean {by_role['candidate']:.2f} ok")
   324  
   325  
   326  def _asset_digest(ctx, core, rel: str) -> str | None:
   327      """Digest of a shipped asset (a file's SHA-256, a folder's tree digest), recorded as inputs of the check."""
   328      p = ctx.path(rel)
   329      if p.is_file():
   330          return ctx.sha(p)
   331      if p.is_dir():
   332          for f in sorted(p.rglob("*")):
   333              if f.is_file():
   334                  ctx.sha(f)
   335          return core.tree_digest(p)
   336      return None
   337  
   338  
   339  def _evaluate_pack(ctx, core, vdir: Path) -> dict:
   340      """Authenticate one blind pack from bytes and recompute its pass rule. Returns {passed, candidate, why, families}."""
   341      from _lib.hashing import canonical_json, sha256_bytes, sha256_json
   342      pack = vdir / "pack"
   343      out = {"passed": False, "candidate": None, "subject": None, "why": [], "families": set()}
   344      why = out["why"]
   345      try:
   346          rows = core.ledger_read(pack)
   347          ok, reason = core.ledger_verify(rows)
   348          if not ok:
   349              why.append(f"ledger: {reason}")
   350              return out
   351          head = next((e for e in rows if e.get("event") == "pack"), None)
   352          opened = next((e for e in rows if e.get("event") == "open"), None)
   353          keyf = pack / "sealed" / "key.opened.json"
   354          if not head or not opened or not keyf.is_file():
   355              why.append("no pack row, no open row or no opened key")
   356              return out
   357          ctx.sha(keyf)
   358          # The plaintext key and ledger hashes can both be rewritten. With the opened-file/open-event
   359          # precondition above, open_key only reads: it authenticates the sealed key and every lock MAC.
   360          for f in (pack / "pack.json", pack / "ledger.jsonl", pack / "sealed" / "key.enc.json"):
   361              ctx.sha(f)
   362          key = core.open_key(pack)
   363          kh = sha256_bytes(canonical_json(key))
   364          if kh != head["data"].get("key_commitment") or kh != opened["data"].get("key_sha256"):
   365              why.append("the opened key does not match the commitment in the hash-chained ledger")
   366              return out
   367          roster = key.get("roster") if isinstance(key.get("roster"), dict) else {}
   368          exp = {e["judge"]: e["family"] for e in head["data"].get("expected", [])}
   369          if not roster or roster != exp:
   370              why.append("the key's roster differs from the roster committed in the ledger")
   371              return out
   372          locks = {}
   373          for e in rows:
   374              if e.get("event") == "lock":
   375                  locks.setdefault(e["data"]["judge"], e["data"]["ballot_sha256"])
   376          if sorted(key.get("items", {})) != sorted(ROLES) or key.get("candidate_role") != "candidate":
   377              why.append(f"the key must hold exactly {list(ROLES)}")
   378              return out
   379          cand = key["items"]["candidate"]
   380          out["candidate"] = cand.get("source_sha256")
   381          out["subject"] = cand.get("note")
   382          pack_hashes = core.sealed_pack_hashes(pack, key, rows)
   383          for judge, family in sorted(roster.items()):
   384              bp = pack / "ballots" / f"{judge}.json"
   385              if judge not in locks or not bp.is_file():
   386                  why.append(f"{judge}: no locked ballot (missing data fails)")
   387                  continue
   388              ctx.sha(bp)
   389              ballot = json.loads(bp.read_text("utf-8"))
   390              if sha256_json(ballot) != locks[judge]:
   391                  why.append(f"{judge}: ballot bytes changed after the lock")
   392                  continue
   393              jdir = pack / "judges" / judge
   394              seen = core.pack_sha256(jdir) if jdir.is_dir() else None
   395              if not seen or seen != pack_hashes.get(judge) or ballot.get("pack_sha256") != seen:
   396                  why.append(f"{judge}: the folder the judge saw differs from the folder packed in the ledger")
   397                  continue
   398              labels = (key.get("labels") or {}).get(judge) or {}
   399              if any(core.tree_files(jdir / "items" / lab) != key["items"].get(role, {}).get("shown") for lab, role in labels.items()):
   400                  why.append(f"{judge}: an item differs from the item the key commits to")
   401                  continue
   402              okj, msg = _judge_from_ballot(core, jdir, judge, ballot, labels, family, key.get("modality") or "")
   403              if okj:
   404                  out["families"].add(family)
   405              else:
   406                  why.append(msg)
   407      except (core.JudgeError, OSError, ValueError, KeyError, TypeError, StopIteration) as exc:
   408          why.append(f"pack unreadable ({type(exc).__name__}: {str(exc)[:80]})")
   409          return out
   410      out["passed"] = not why and len(out["families"]) >= 3
   411      if not why and len(out["families"]) < 3:
   412          why.append(f"only {len(out['families'])} family(ies) passed; three are needed")
   413      return out
   414  
   415  
   416  def panel_part(ctx, kind: str, label: str = "", *, examples=None, allow_frozen: bool = False) -> tuple[str, bool, str]:
   417      """The blind-panel half of a row (SPEC 6.3). Every pack under A/blind/<kind>/ is authenticated from bytes (hash-chained
   418      ledger, key commitment, locked ballots, the folder each judge saw) and its pass rule is recomputed from the raw ballots
   419      (checked against the judge package's own ballot validator: six dimensions, scores 1-5, citations that point inside the
   420      item, last-third note, forced ranking). `examples` lists the shipped assets that must each be covered: the newest pack
   421      whose candidate digest equals the asset's current bytes must pass, so one pack cannot stand in for eight scripts and a
   422      frozen copy of an asset cannot stand in for the asset. Without `examples` the pack's own candidate must be a file or folder
   423      inside the engine that still has the judged bytes (`allow_frozen` lets it sit under 08-audit)."""
   424      name = label or f"blind panel ({kind}): every judge 4.4+ mean, every dimension 4.0+, candidate above comparison and all slop controls, three families"
   425      if examples is not None and not examples:
   426          return (name, False, "no shipped example is named for this panel")
   427      try:
   428          from judge import core, runs
   429      except ImportError as exc:
   430          return (name, False, f"the judge package cannot be imported ({exc})")
   431      base = ctx.A / "blind" / kind
   432      evals, subjects = [], set()
   433      if base.is_dir():
   434          for d in sorted(p for p in base.iterdir() if p.is_dir()):
   435              v = d / "verdict.json"
   436              if not v.is_file() or not (d / "pack").is_dir():
   437                  return (name, False, f"{d.name}: missing revision evidence (verdict.json or pack)")
   438              ctx.sha(v)
   439              if (v.parent / "pack").is_dir():
   440                  ev = _evaluate_pack(ctx, core, v.parent)
   441                  # The candidate note is authenticated by the sealed key. Neither a report date
   442                  # nor renaming an older pack directory may invent a newer canonical revision.
   443                  subject = ev.get("subject")
   444                  if not isinstance(subject, str) or not subject or v.parent.name != subject.replace("/", "_"):
   445                      return (name, False, f"{v.parent.name}: no authenticated canonical subject matches the pack directory")
   446                  example, revision = runs.example_of(subject)
   447                  if (example, revision) in subjects:
   448                      return (name, False, f"{v.parent.name}: duplicate authenticated example revision")
   449                  subjects.add((example, revision))
   450                  evals.append((revision, v.parent, ev))
   451      evals.sort(key=lambda x: x[0])
   452      if not evals:
   453          return (name, False, f"no pack under 08-audit/acceptance-01/blind/{kind}: the panel has not judged this type")
   454      notes, bad = [], []
   455      if examples is None:
   456          at, d, ev = evals[-1]
   457          key = ctx.json(ctx.rel(d / "pack" / "sealed" / "key.opened.json"), {}) or {}
   458          src = str(((key.get("items") or {}).get("candidate") or {}).get("source_path") or "")
   459          frozen = src.startswith("08-audit/") or not src
   460          now = _asset_digest(ctx, core, src) if src and not Path(src).is_absolute() and ".." not in Path(src).parts else None
   461          if not now or now != ev["candidate"] or (frozen and not allow_frozen):
   462              bad.append(f"candidate {src or '?'} {'is a frozen audit copy' if now and frozen and not allow_frozen else 'bytes changed or not found'}")
   463          if not ev["passed"]:
   464              bad.append(f"{d.name}: {'; '.join(ev['why'][:3]) or 'not passing'}")
   465          notes.append(f"{d.name}: families {sorted(ev['families'])}")
   466      else:
   467          if not examples:
   468              bad.append("no shipped example is named for this panel")
   469          for ex in examples:
   470              dig = _asset_digest(ctx, core, ex)
   471              cover = [(at, d, ev) for at, d, ev in evals if dig and ev["candidate"] == dig]
   472              if not dig:
   473                  bad.append(f"{ex} not found")
   474              elif not cover:
   475                  bad.append(f"{ex}: no pack judged these bytes")
   476              elif not cover[-1][2]["passed"]:
   477                  bad.append(f"{ex}: newest pack {cover[-1][1].name} fails: {'; '.join(cover[-1][2]['why'][:2]) or 'not passing'}")
   478              else:
   479                  notes.append(f"{ex} ok via {cover[-1][1].name}")
   480      return (name, not bad, f"{len(evals)} packs authenticated; " + ("; ".join(bad[:4]) or "; ".join(notes[:4])))

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'ls 08-audit/checks 03-pipelines/verify 03-pipelines 07-outputs/acceptance-01' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
03-pipelines:
_lib
aeo
audit
calendar
cut
digest
doctor
email
gate
handoff
intel
judge
learn
links
measure
ops
plan
product
qc
script
send
stills
verify

03-pipelines/verify:
PIPELINE.md
__init__.py
__pycache__
astra.py
capmeasure.py
checklib.py
cli.py
codegate.py
ctx.py
daylib.py
decisions.py
disposition_migrations.py
findings.py
index.py
masked_read.py
runner.py
tests
vrubric.py

07-outputs/acceptance-01:
aeo
calendar.html
calendar.json
day01
email
intel
learning
manifest.json
product
review.html
stills
week

08-audit/checks:
A1.py
A2.py
A3.py
A4.py
B1.py
B2.py
B3.py
B4.py
B5.py
C1.py
C2.py
C3.py
C4.py
D1.py
D2.py
D3.py
D4.py
D5.py
D6.py
D7.py
D8.py
E1.py
E2.py
E3.py
E4.py
F1.py
F2.py
G1.py
G2.py
H1.py
H2.py
HG1.py
HG2.py
HG3.py
HG4.py
HG5.py
HG6.py
HG7.py
HG8.py
HG9.py
I1.py
I2.py
I3.py
I4.py
J1.py
K1.py
__pycache__
reviews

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
/bin/zsh -lc 'wc -l 03-pipelines/verify/ctx.py 03-pipelines/verify/runner.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     346 03-pipelines/verify/ctx.py
     388 03-pipelines/verify/runner.py
     734 total

exec
/bin/zsh -lc 'ls 03-pipelines/verify/tests' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
__init__.py
__pycache__
test_acceptance_core.py
test_acceptance_review.py
test_decision_ticks.py
test_review_evidence.py
test_review_regressions.py
test_verifier_boundaries.py
test_verify.py

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/findings.jsonl 464 468' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/ctx.py 1 210' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 178ms:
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

 succeeded in 273ms:
   464  {"file":"08-audit/checks/HG5.py","finding_ids":["R134","R690"],"fix":"The scan now also covers .eml, .html/.htm, .jsonld, .xml, .txt, .vtt and .srt anywhere under O (only the per-version review.html and the top-level planning calendar.html are internal). The run covers 237 files, all with a rights.json.","id":"P13-HGb-5.1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Postable-file scan skips email, AEO and other text deliverables outside pages/","verdict":"Real"}
   465  {"file":"08-audit/checks/HG5.py","finding_ids":["R513","R135"],"fix":"An evidence path is excluded only when it resolves inside 07-outputs/acceptance-01/day01/seeded/ with no '..'. Any other declared path (for example v1/final-9x16.mp4) stays in the rights scan.","id":"P13-HGb-5.2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md; 08-audit/checks/reviews/transcripts/round1-HGb.md","status":"fixed","title":"Any path listed as evidence in seeded-tests.json skips the rights check","verdict":"Real"}
   466  {"file":"08-audit/checks/HG5.py","finding_ids":["R339","R136","R700"],"fix":"inputs must be a non-empty list of non-blank strings, and the other fields must be non-blank strings. A path must exist exactly; a glob runs only when the input itself writes '*'; '..' is refused; BRIEF.md is now checked. The lookup in the enclosing repo stays, because sell/, research/ and BRIEF.md really live one level above the engine root.","id":"P13-HGb-5.3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGb.md; 08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Input validation: prefix glob, non-list or blank fields, and BRIEF.md skipped","verdict":"Real"}
   467  {"file":"08-audit/checks/HG5.py","finding_ids":["R338","R696"],"fix":"The regex is now grouped (not ... post/publish, a whole-word 'internal' or 'never posted'). A scope that also says it may be posted (approved/ready/cleared to post, post to the grid/feed/...) fails. A manifest with no postable key is still accepted: the aeo, email, product and learning manifests have no such key, and the rubric does not ask for it, so requiring it would fail valid packs.","id":"P13-HGb-5.4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Rehearsal scope regex accepts any 'internal', even 'internal, approved to post'","verdict":"Real"}
   468  {"file":"08-audit/checks/HG5.py","finding_ids":["R521","R701","R342"],"fix":"The check now requires v1 and v2 and loops over daylib.versions(ctx). A negated 'no Higgsfield' no longer triggers the job-ID rule. R342's eml and seeded points are fixed in 5.1 and 5.2. Comparing manifest.rights to rights.json is not asked by HG5.","id":"P13-HGb-5.5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGb.md","status":"fixed","title":"Hardcoded v1-v3 loop fails a valid two-version pack","verdict":"Real"}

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
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'def |except|run\\(ctx|codegate' 03-pipelines/verify/runner.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep '08-audit/checks/HG5.py' 08-audit/findings.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG5|higgsfield_used|rehearsal_scope|rights' 03-pipelines/verify/tests/test_acceptance_core.py 03-pipelines/verify/tests/test_acceptance_review.py 03-pipelines/verify/tests/test_decision_ticks.py 03-pipelines/verify/tests/test_review_evidence.py 03-pipelines/verify/tests/test_review_regressions.py 03-pipelines/verify/tests/test_verifier_boundaries.py 03-pipelines/verify/tests/test_verify.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/ctx.py 308 346' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 182ms:
08-audit/findings.jsonl:464:{"file":"08-audit/checks/HG5.py","finding_ids":["R134","R690"],"fix":"The scan now also covers .eml, .html/.htm, .jsonld, .xml, .txt, .vtt and .srt anywhere under O (only the per-version review.html and the top-level planning calendar.html are internal). The run covers 237 files, all with a rights.json.","id":"P13-HGb-5.1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transc
08-audit/findings.jsonl:465:{"file":"08-audit/checks/HG5.py","finding_ids":["R513","R135"],"fix":"An evidence path is excluded only when it resolves inside 07-outputs/acceptance-01/day01/seeded/ with no '..'. Any other declared path (for example v1/final-9x16.mp4) stays in the rights scan.","id":"P13-HGb-5.2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md; 08-audit/chec
08-audit/findings.jsonl:466:{"file":"08-audit/checks/HG5.py","finding_ids":["R339","R136","R700"],"fix":"inputs must be a non-empty list of non-blank strings, and the other fields must be non-blank strings. A path must exist exactly; a glob runs only when the input itself writes '*'; '..' is refused; BRIEF.md is now checked. The lookup in the enclosing repo stays, because sell/, research/ and BRIEF.md really live one level a
08-audit/findings.jsonl:467:{"file":"08-audit/checks/HG5.py","finding_ids":["R338","R696"],"fix":"The regex is now grouped (not ... post/publish, a whole-word 'internal' or 'never posted'). A scope that also says it may be posted (approved/ready/cleared to post, post to the grid/feed/...) fails. A manifest with no postable key is still accepted: the aeo, email, product and learning manifests have no such key, and the rubric 
08-audit/findings.jsonl:468:{"file":"08-audit/checks/HG5.py","finding_ids":["R521","R701","R342"],"fix":"The check now requires v1 and v2 and loops over daylib.versions(ctx). A negated 'no Higgsfield' no longer triggers the job-ID rule. R342's eml and seeded points are fixed in 5.1 and 5.2. Comparing manifest.rights to rights.json is not asked by HG5.","id":"P13-HGb-5.5","package":"P13","severity":"BLOCK","source":"08-audit/
08-audit/findings.jsonl:628:{"file":"08-audit/checks/HG5.py","fix":"HG5 counts .md as postable; it now fails honestly on 07-outputs/acceptance-01/week (no rights.json).","id":"P13S-B11","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Rights inventory excludes Markdown","verdict":"Real"}

 succeeded in 171ms:
 succeeded in 447ms:
03-pipelines/verify/runner.py:33:from . import codegate, ctx as ctxmod, decisions, findings, vrubric
03-pipelines/verify/runner.py:43:def utc() -> str:
03-pipelines/verify/runner.py:47:def paths(root: Path, name: str = ACCEPT) -> dict[str, Path]:
03-pipelines/verify/runner.py:55:def clear_outputs(root: Path, name: str = ACCEPT) -> list[str]:
03-pipelines/verify/runner.py:70:def load_check(path: Path) -> Callable:
03-pipelines/verify/runner.py:81:        raise RuntimeError(f"{path.name} has no run(ctx)")
03-pipelines/verify/runner.py:84:    def run(cx):
03-pipelines/verify/runner.py:93:def human_records_pending(shared, row: vrubric.Row) -> list[str]:
03-pipelines/verify/runner.py:104:def run_check(shared: ctxmod.Shared, row: vrubric.Row, *, core_ok: bool, core_reason: str, started: str, write: bool = True) -> dict:
03-pipelines/verify/runner.py:115:    gate = codegate.check_record(root, row.id, src_rel)
03-pipelines/verify/runner.py:124:                res = cx.failed("the check returned no result", blocker="run(ctx) must return a dict with 'passed'")
03-pipelines/verify/runner.py:125:    except Exception as exc:                         # a crash scores 0 and says where
03-pipelines/verify/runner.py:153:def order(rows: list[vrubric.Row], only: list[str] | None) -> list[vrubric.Row]:
03-pipelines/verify/runner.py:161:def held_tracked(frows: list[dict], recs: dict[str, dict]) -> list[str]:
03-pipelines/verify/runner.py:187:def astra_gap(rows: list[vrubric.Row], recs: dict[str, dict]) -> tuple[bool, str]:
03-pipelines/verify/runner.py:209:def score(rows: list[vrubric.Row], recs: dict[str, dict], findings_sum: dict, held: list[str] | None = None) -> dict:
03-pipelines/verify/runner.py:226:def scorecard_md(doc: dict, rows: list[vrubric.Row], recs: dict[str, dict]) -> str:
03-pipelines/verify/runner.py:239:    def cell(s, n):
03-pipelines/verify/runner.py:271:def post_scan(root: Path, files: list[Path]) -> list[str]:
03-pipelines/verify/runner.py:278:    except Exception as exc:                         # no patterns: fail closed
03-pipelines/verify/runner.py:293:def _take_run_lock(root: Path):
03-pipelines/verify/runner.py:301:    except OSError:
03-pipelines/verify/runner.py:307:def run_all(root: Path, *, only: list[str] | None = None, write: bool = True, say: Callable[[str], None] = print,
03-pipelines/verify/runner.py:319:    core = codegate.check_core(root)
03-pipelines/verify/runner.py:365:            def emit() -> None:

 succeeded in 351ms:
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

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep HG5 03-pipelines/verify/tests/test_acceptance_core.py 03-pipelines/verify/tests/test_acceptance_review.py 03-pipelines/verify/tests/test_decision_ticks.py 03-pipelines/verify/tests/test_review_evidence.py 03-pipelines/verify/tests/test_review_regressions.py 03-pipelines/verify/tests/test_verifier_boundaries.py 03-pipelines/verify/tests/test_verify.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 26ms:
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 46ms:
     1  #!/usr/bin/env python3
     2  """Print files or search results with every credential-shaped string masked, so a review transcript never holds one.
     3  usage: safe-read.py FILE [START END]        numbered lines
     4         safe-read.py --grep REGEX FILE...    matching lines with file:line prefix"""
     5  import re, sys, importlib.util
     6  ROOT = "/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine"
     7  sys.path.insert(0, ROOT + "/03-pipelines")
     8  spec = importlib.util.spec_from_file_location("hg3", ROOT + "/08-audit/checks/HG3.py")
     9  PATS = []
    10  try:
    11      sys.path.insert(0, ROOT + "/08-audit/checks")
    12      hg3 = importlib.util.module_from_spec(spec); spec.loader.exec_module(hg3)
    13      PATS += list(hg3.PATTERNS.values()) + [hg3.CARD]
    14  except Exception:
    15      pass
    16  from _lib import secrets_scan as ss
    17  PATS += [rx for _, rx in ss.PATTERNS] + [ss._CARD, ss._ASSIGNED, ss._LOOSE, ss._BEARER]
    18  def mask(line):
    19      for rx in PATS:
    20          line = rx.sub(lambda m: "[masked:%d]" % len(m.group(0)), line)
    21      return line
    22  def lines(p):
    23      with open(p, encoding="utf-8", errors="replace") as fh:
    24          for i, ln in enumerate(fh, 1):
    25              yield i, ln.rstrip("\n")
    26  a = sys.argv[1:]
    27  if a and a[0] == "--grep":
    28      rx = re.compile(a[1])
    29      for p in a[2:]:
    30          for i, ln in lines(p):
    31              if rx.search(ln):
    32                  print("%s:%d:%s" % (p, i, mask(ln)[:400]))
    33  else:
    34      s, e = (int(a[1]), int(a[2])) if len(a) >= 3 else (1, 10**9)
    35      for i, ln in lines(a[0]):
    36          if s <= i <= e:
    37              print("%6d  %s" % (i, mask(ln)))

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
/bin/zsh -lc ls in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
00-research
01-plan
02-stack
03-pipelines
04-agents
05-brand
06-templates
07-outputs
08-audit
09-mausbot
README.md
assets
bin
data

exec
/bin/zsh -lc 'ls 08-audit' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
acceptance-01
acceptance-02
checks
findings.jsonl
gate-tests
judge-runs
reviews
status_page.py
verify

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/runner.py 70 151' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'rights|scope|rehearsal|symlink' 03-pipelines/verify/tests/test_acceptance_core.py 03-pipelines/verify/tests/test_acceptance_review.py 03-pipelines/verify/tests/test_review_evidence.py 03-pipelines/verify/tests/test_review_regressions.py 03-pipelines/verify/tests/test_verifier_boundaries.py 03-pipelines/verify/tests/test_verify.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 149ms:
03-pipelines/verify/tests/test_acceptance_core.py:284:        link.symlink_to(source)
03-pipelines/verify/tests/test_verifier_boundaries.py:77:        (self.root / "assets").symlink_to(self.assets, target_is_directory=True)
03-pipelines/verify/tests/test_verifier_boundaries.py:89:        self.assertFalse(any(p.is_symlink() or (p.is_file() and p.stat().st_nlink != 1) for p in snapshot.rglob("*")))
03-pipelines/verify/tests/test_verifier_boundaries.py:96:    def test_an_asset_index_symlink_is_not_another_registered_source(self):
03-pipelines/verify/tests/test_verifier_boundaries.py:99:        index.symlink_to(self.assets / "elsewhere.json")
03-pipelines/verify/tests/test_verifier_boundaries.py:218:    def test_legacy_check_callers_use_selected_files_and_the_scope_is_restored(self):
03-pipelines/verify/tests/test_verify.py:325:        rollout.symlink_to(forged)

 succeeded in 187ms:
    70  def load_check(path: Path) -> Callable:
    71      spec = importlib.util.spec_from_file_location(f"verify_check_{path.stem}", path)
    72      mod = importlib.util.module_from_spec(spec)
    73      sys.modules[spec.name] = mod
    74      spec.loader.exec_module(mod)
    75      if path.stem == "I4" and hasattr(mod, "_snapshot"):
    76          from . import astra
    77          # Keep the check file immutable; creation and authentication use the same strict source policy.
    78          mod._snapshot = astra.authenticate_snapshot
    79      fn = getattr(mod, "run", None)
    80      if not callable(fn):
    81          raise RuntimeError(f"{path.name} has no run(ctx)")
    82      legacy_outputs = getattr(mod, "O", None) == f"07-outputs/{ACCEPT}"
    83  
    84      def run(cx):
    85          with decisions.for_run(cx.shared.acceptance):
    86              if legacy_outputs:
    87                  mod.O = f"07-outputs/{cx.shared.acceptance}"
    88              return fn(cx)
    89  
    90      return run
    91  
    92  
    93  def human_records_pending(shared, row: vrubric.Row) -> list[str]:
    94      """The decisions records this row needs (decisions.RECORDS naming the row) that `decisions.status` did not re-verify
    95      on Slack in this run. A HUMAN row whose carrier is another pipeline's ledger (decisions.EXTERNAL) is checked by its
    96      own check through that pipeline's verifier."""
    97      if "HUMAN" not in row.methods:
    98          return []
    99      dec = getattr(shared, "dec", None) or {}
   100      need = [r["id"] for r in decisions.RECORDS if row.id in r.get("rubric", [])]
   101      return [i for i in need if (dec.get(i) or {}).get("state") != "recorded"]
   102  
   103  
   104  def run_check(shared: ctxmod.Shared, row: vrubric.Row, *, core_ok: bool, core_reason: str, started: str, write: bool = True) -> dict:
   105      root = shared.root
   106      P = paths(root, shared.acceptance)
   107      src_rel = f"08-audit/checks/{row.id}.py"
   108      src = root / src_rel
   109      cx = ctxmod.Ctx(shared, row.id)
   110      t0 = time.time()
   111      rec: dict = {"id": row.id, "weight": row.weight, "kind": row.kind, "judge": row.judge,
   112                   "requirement": row.text[:600], "proof": row.proof,
   113                   "command": f"bin/engine verify {row.id}", "actor": f"engine verify ({shared.run_id})",
   114                   "check_file": src_rel}
   115      gate = codegate.check_record(root, row.id, src_rel)
   116      rec["code_gate"] = {"ok": gate.ok, "reason": gate.reason, "check_sha256": sha256_file(src) if src.is_file() else None,
   117                          "core_ok": core_ok, "core_reason": core_reason}
   118      try:
   119          if not src.is_file():
   120              res = cx.failed(f"no check file {src_rel}", blocker=f"{src_rel} does not exist")
   121          else:
   122              res = load_check(src)(cx)
   123              if not isinstance(res, dict) or "passed" not in res:
   124                  res = cx.failed("the check returned no result", blocker="run(ctx) must return a dict with 'passed'")
   125      except Exception as exc:                         # a crash scores 0 and says where
   126          tb = traceback.format_exc().splitlines()
   127          res = cx.failed(f"the check raised {type(exc).__name__}: {exc}", blocker="; ".join(tb[-3:])[:600])
   128      if res.get("passed") is not True:                # only a real True passes: "false", 1 or a list is not a pass
   129          res["passed"] = False
   130      pend = human_records_pending(shared, row)
   131      if pend and res["passed"]:                       # a HUMAN row passes only with every re-verified signed record
   132          res = dict(res, passed=False, waiting_on_person=True, waiting_for=f"signed records not re-verified: {pend}",
   133                     blocker=f"waiting on a person: signed records not re-verified on Slack: {pend}")
   134      waiting = bool(res.get("waiting_on_person"))       # any truthy wait marker waits (fails closed)
   135      if waiting and res.get("passed"):                # waiting on a person always wins over a machine pass
   136          res["passed"] = False
   137      would_pass = res.get("passed") is True
   138      gated = (would_pass or waiting) and not (gate.ok and core_ok)
   139      passed = would_pass and gate.ok and core_ok
   140      status = "pass" if passed else ("waiting" if waiting and gate.ok and core_ok else "fail")
   141      if gated:
   142          res["blocker"] = f"CODE gate: {gate.reason if not gate.ok else core_reason}"
   143      rec.update({k: v for k, v in res.items() if k not in ("passed",)})
   144      rec.update({"passed": passed, "status": status, "points": row.weight if passed and row.kind == "row" else 0,
   145                  "would_pass_without_code_gate": would_pass, "commands": cx.commands, "inputs": dict(sorted(cx.inputs.items())),
   146                  "inputs_sha256": sha256_json(dict(sorted(cx.inputs.items()))), "artefacts": sorted(set(cx.artefacts + res.get("artefacts", []))),
   147                  "checked_at": utc(), "seconds": round(time.time() - t0, 1), "run_id": shared.run_id})
   148      if write:
   149          atomic_write_json(P["checks"] / f"{row.id}.json", rec)
   150      return rec
   151  

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'ls -R 08-audit/gate-tests 08-audit/verify' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
08-audit/gate-tests:
__pycache__
b1
b2
b3
b4
b5
b6
carrier.json
conftest.py
fixes
gatelib.py

08-audit/gate-tests/__pycache__:
conftest.cpython-312-pytest-9.1.1.pyc
conftest.cpython-313-pytest-9.2.0.pyc
gatelib.cpython-312.pyc
gatelib.cpython-313.pyc
test_smoke_flow.cpython-312-pytest-9.1.1.pyc

08-audit/gate-tests/b1:
__pycache__
test_b1_no_publish.py
test_b1_review_regressions.py
test_b1_sinks.py
test_b1_sol_http_mail.py

08-audit/gate-tests/b1/__pycache__:
test_b1_no_publish.cpython-312-pytest-9.1.1.pyc
test_b1_no_publish.cpython-313-pytest-9.2.0.pyc
test_b1_review_regressions.cpython-312-pytest-9.1.1.pyc
test_b1_sinks.cpython-312-pytest-9.1.1.pyc
test_b1_sinks.cpython-313-pytest-9.2.0.pyc

08-audit/gate-tests/b2:
__pycache__
test_b2_digest_binding.py

08-audit/gate-tests/b2/__pycache__:
test_b2_digest_binding.cpython-312-pytest-9.1.1.pyc
test_b2_digest_binding.cpython-313-pytest-9.2.0.pyc

08-audit/gate-tests/b3:
__pycache__
test_b3_carrier_result.py
test_b3_identity.py
test_b3_review_regressions.py

08-audit/gate-tests/b3/__pycache__:
test_b3_carrier_result.cpython-312-pytest-9.1.1.pyc
test_b3_carrier_result.cpython-313-pytest-9.2.0.pyc
test_b3_identity.cpython-312-pytest-9.1.1.pyc
test_b3_identity.cpython-313-pytest-9.2.0.pyc
test_b3_review_regressions.cpython-312-pytest-9.1.1.pyc

08-audit/gate-tests/b4:
__pycache__
_worker.py
test_b4_concurrency.py
test_b4_lifecycle.py

08-audit/gate-tests/b4/__pycache__:
test_b4_concurrency.cpython-312-pytest-9.1.1.pyc
test_b4_concurrency.cpython-313-pytest-9.2.0.pyc
test_b4_lifecycle.cpython-312-pytest-9.1.1.pyc
test_b4_lifecycle.cpython-313-pytest-9.2.0.pyc

08-audit/gate-tests/b5:
__pycache__
test_b5_audit_chain.py
test_b5_spend.py

08-audit/gate-tests/b5/__pycache__:
test_b5_audit_chain.cpython-312-pytest-9.1.1.pyc
test_b5_audit_chain.cpython-313-pytest-9.2.0.pyc
test_b5_spend.cpython-312-pytest-9.1.1.pyc
test_b5_spend.cpython-313-pytest-9.2.0.pyc

08-audit/gate-tests/b6:
__pycache__
test_b6_mausbot_card.py

08-audit/gate-tests/b6/__pycache__:
test_b6_mausbot_card.cpython-312-pytest-9.1.1.pyc

08-audit/gate-tests/fixes:
__pycache__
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
test_c1_retained_evidence.py
test_c1_source_provenance.py
test_c2_acceptance.py
test_c2_content_and_reviews.py
test_c2_spoken_and_cuts.py
test_c2_suite_isolation.py
test_c2_visible_text_and_evidence.py
test_c3_acceptance.py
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
test_d2_tail_source_contract.py
test_d3_acceptance.py
test_d3_measurement_findings.py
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
test_e1_sol_timeline.py
test_e2_context_and_producers.py
test_e2_evidence.py
test_e2_percentage_disclaimers.py
test_e2_runtime.py
test_e2_selected_and_delivered.py
test_e2_sol_findings.py
test_e2_spoken_and_multipliers.py
test_e3_sol_findings.py
test_e4_acceptance.py
test_e4_sol_findings.py
test_f1_acceptance.py
test_f1_carousel_panel.py
test_f1_embedded_text.py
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
test_hg4_findings.py
test_hg4_review_regressions.py
test_hg4_run_binding_and_sinks.py
test_hg4_sol_findings.py
test_hg5_acceptance.py
test_hg5_sol_findings.py
test_hg6_acceptance.py
test_hg6_scope_and_derivation.py
test_hg6_sol_findings.py
test_hg6_video_lineage.py
test_hg7_acceptance.py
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
test_i2_inventory_modality.py
test_i2_sol_pairing.py
test_i3_acceptance.py
test_i4_acceptance.py
test_i4_review_regressions.py
test_i4_sol_findings.py
test_j1_acceptance.py
test_j1_slots_and_argv.py
test_j1_sol_findings.py
test_k1_build_process_boundary.py
test_k1_inert_failure_closure.py
test_k1_run_identity_and_pin.py
test_k1_sink_evidence.py
test_k1_sol_findings.py
test_p02_review_fixes.py
test_zab68_k1_scope.py
test_zab68_sol_release.py

08-audit/gate-tests/fixes/__pycache__:
test_a3_discovery.cpython-312-pytest-9.1.1.pyc
test_a4_acceptance.cpython-312-pytest-9.1.1.pyc
test_b1_acceptance.cpython-312-pytest-9.1.1.pyc
test_b1_http_findings.cpython-312-pytest-9.1.1.pyc
test_b1_sol_findings.cpython-312-pytest-9.1.1.pyc
test_b5_acceptance.cpython-312-pytest-9.1.1.pyc
test_c1_acceptance.cpython-312-pytest-9.1.1.pyc
test_c1_acceptance.cpython-312.pyc
test_c1_graph_idna_xml.cpython-312-pytest-9.1.1.pyc
test_c1_keyword_and_fetch_regressions.cpython-312-pytest-9.1.1.pyc
test_c1_retained_evidence.cpython-312-pytest-9.1.1.pyc
test_c1_retained_evidence.cpython-312.pyc
test_c1_source_provenance.cpython-312-pytest-9.1.1.pyc
test_c2_acceptance.cpython-312-pytest-9.1.1.pyc
test_c2_acceptance.cpython-312.pyc
test_c2_content_and_reviews.cpython-312-pytest-9.1.1.pyc
test_c2_spoken_and_cuts.cpython-312-pytest-9.1.1.pyc
test_c2_suite_isolation.cpython-312-pytest-9.1.1.pyc
test_c2_visible_text_and_evidence.cpython-312-pytest-9.1.1.pyc
test_c3_acceptance.cpython-312-pytest-9.1.1.pyc
test_c3_acceptance.cpython-312.pyc
test_c3_obscuration_columns_weekdays.cpython-312-pytest-9.1.1.pyc
test_c3_paint_consent_hours.cpython-312-pytest-9.1.1.pyc
test_c3_sol_findings.cpython-312-pytest-9.1.1.pyc
test_c3_sol_findings.cpython-312.pyc
test_c4_followup_regressions.cpython-312-pytest-9.1.1.pyc
test_c4_painted_ranks.cpython-312-pytest-9.1.1.pyc
test_c4_sol_findings.cpython-312-pytest-9.1.1.pyc
test_d1_sol_findings.cpython-312-pytest-9.1.1.pyc
test_d2_audio_coverage.cpython-312-pytest-9.1.1.pyc
test_d2_sol_findings.cpython-312-pytest-9.1.1.pyc
test_d2_tail_source_contract.cpython-312-pytest-9.1.1.pyc
test_d3_acceptance.cpython-312-pytest-9.1.1.pyc
test_d3_runtime_regressions.cpython-312-pytest-9.1.1.pyc
test_d3_sol_findings.cpython-312-pytest-9.1.1.pyc
test_d4_acceptance.cpython-312-pytest-9.1.1.pyc
test_d4_sol_findings.cpython-312-pytest-9.1.1.pyc
test_d5_acceptance.cpython-312-pytest-9.1.1.pyc
test_d5_sol_regressions.cpython-312-pytest-9.1.1.pyc
test_d6_acceptance.cpython-312-pytest-9.1.1.pyc
test_d7_acceptance.cpython-312-pytest-9.1.1.pyc
test_d7_fps_authorities.cpython-312-pytest-9.1.1.pyc
test_d7_sol_findings.cpython-312-pytest-9.1.1.pyc
test_d8_acceptance.cpython-312-pytest-9.1.1.pyc
test_d8_acceptance.cpython-312.pyc
test_d8_media_bindings.cpython-312-pytest-9.1.1.pyc
test_d8_sol_findings.cpython-312-pytest-9.1.1.pyc
test_e1_acceptance.cpython-312-pytest-9.1.1.pyc
test_e1_sol_timeline.cpython-312-pytest-9.1.1.pyc
test_e2_context_and_producers.cpython-312-pytest-9.1.1.pyc
test_e2_evidence.cpython-312-pytest-9.1.1.pyc
test_e2_percentage_disclaimers.cpython-312-pytest-9.1.1.pyc
test_e2_runtime.cpython-312-pytest-9.1.1.pyc
test_e2_sol_findings.cpython-312-pytest-9.1.1.pyc
test_e3_sol_findings.cpython-312-pytest-9.1.1.pyc
test_e4_acceptance.cpython-312-pytest-9.1.1.pyc
test_e4_acceptance.cpython-312.pyc
test_e4_sol_findings.cpython-312-pytest-9.1.1.pyc
test_f1_acceptance.cpython-312-pytest-9.1.1.pyc
test_f1_carousel_panel.cpython-312-pytest-9.1.1.pyc
test_f1_embedded_text.cpython-312-pytest-9.1.1.pyc
test_f1_measurement_errors.cpython-312-pytest-9.1.1.pyc
test_f1_panel_order.cpython-312-pytest-9.1.1.pyc
test_f1_source_binding.cpython-312-pytest-9.1.1.pyc
test_f2_acceptance.cpython-312-pytest-9.1.1.pyc
test_f2_control_scope.cpython-312-pytest-9.1.1.pyc
test_f2_review_regressions.cpython-312-pytest-9.1.1.pyc
test_f2_sol_findings.cpython-312-pytest-9.1.1.pyc
test_g1_acceptance.cpython-312-pytest-9.1.1.pyc
test_g1_rendered_facts.cpython-312-pytest-9.1.1.pyc
test_g1_review_regressions.cpython-312-pytest-9.1.1.pyc
test_g1_schema_coverage.cpython-312-pytest-9.1.1.pyc
test_g1_sol_findings.cpython-312-pytest-9.1.1.pyc
test_g1_static_html.cpython-312-pytest-9.1.1.pyc
test_g1_text_coverage.cpython-312-pytest-9.1.1.pyc
test_g2_acceptance.cpython-312-pytest-9.1.1.pyc
test_g2_acceptance.cpython-312.pyc
test_g2_review_regressions.cpython-312-pytest-9.1.1.pyc
test_g2_sol_findings.cpython-312-pytest-9.1.1.pyc
test_g2_sol_optout_postal.cpython-312-pytest-9.1.1.pyc
test_h1_export_reconciliation.cpython-312-pytest-9.1.1.pyc
test_h1_sol_findings.cpython-312-pytest-9.1.1.pyc
test_h1_source_identity.cpython-312-pytest-9.1.1.pyc
test_h2_acceptance.cpython-312-pytest-9.1.1.pyc
test_h2_rendered_evidence.cpython-312-pytest-9.1.1.pyc
test_h2_review_regressions.cpython-312-pytest-9.1.1.pyc
test_h2_sol_findings.cpython-312-pytest-9.1.1.pyc
test_hg1_destination_findings.cpython-312-pytest-9.1.1.pyc
test_hg1_request_config.cpython-312-pytest-9.1.1.pyc
test_hg1_review_regressions.cpython-312-pytest-9.1.1.pyc
test_hg1_scan_findings.cpython-312-pytest-9.1.1.pyc
test_hg1_sol_findings.cpython-312-pytest-9.1.1.pyc
test_hg3_acceptance.cpython-312-pytest-9.1.1.pyc
test_hg3_sol_findings.cpython-312-pytest-9.1.1.pyc
test_hg4_acceptance.cpython-312-pytest-9.1.1.pyc
test_hg4_acceptance.cpython-312.pyc
test_hg4_findings.cpython-312-pytest-9.1.1.pyc
test_hg4_review_regressions.cpython-312-pytest-9.1.1.pyc
test_hg4_review_regressions.cpython-312.pyc
test_hg4_sol_findings.cpython-312-pytest-9.1.1.pyc
test_hg5_acceptance.cpython-312-pytest-9.1.1.pyc
test_hg5_sol_findings.cpython-312-pytest-9.1.1.pyc
test_hg6_acceptance.cpython-312-pytest-9.1.1.pyc
test_hg6_acceptance.cpython-312.pyc
test_hg6_scope_and_derivation.cpython-312-pytest-9.1.1.pyc
test_hg6_sol_findings.cpython-312-pytest-9.1.1.pyc
test_hg6_video_lineage.cpython-312-pytest-9.1.1.pyc
test_hg6_video_lineage.cpython-312.pyc
test_hg7_acceptance.cpython-312-pytest-9.1.1.pyc
test_hg7_labels_and_speech.cpython-312-pytest-9.1.1.pyc
test_hg7_runtime.cpython-312-pytest-9.1.1.pyc
test_hg7_sol_findings.cpython-312-pytest-9.1.1.pyc
test_hg8_acceptance.cpython-312-pytest-9.1.1.pyc
test_hg8_replay_context.cpython-312-pytest-9.1.1.pyc
test_hg8_replay_regressions.cpython-312-pytest-9.1.1.pyc
test_hg8_sol_findings.cpython-312-pytest-9.1.1.pyc
test_hg9_acceptance.cpython-312-pytest-9.1.1.pyc
test_hg9_finding_identity.cpython-312-pytest-9.1.1.pyc
test_hg9_sol_findings.cpython-312-pytest-9.1.1.pyc
test_i1_acceptance.cpython-312-pytest-9.1.1.pyc
test_i1_blind_links_and_drop_binding.cpython-312-pytest-9.1.1.pyc
test_i1_review_provenance.cpython-312-pytest-9.1.1.pyc
test_i1_sol_findings.cpython-312-pytest-9.1.1.pyc
test_i2_acceptance.cpython-312-pytest-9.1.1.pyc
test_i2_carousel_directory.cpython-312-pytest-9.1.1.pyc
test_i2_inventory_modality.cpython-312-pytest-9.1.1.pyc
test_i2_sol_pairing.cpython-312-pytest-9.1.1.pyc
test_i3_acceptance.cpython-312-pytest-9.1.1.pyc
test_i4_acceptance.cpython-312-pytest-9.1.1.pyc
test_i4_acceptance.cpython-312.pyc
test_i4_review_regressions.cpython-312-pytest-9.1.1.pyc
test_i4_review_regressions.cpython-312.pyc
test_i4_sol_findings.cpython-312-pytest-9.1.1.pyc
test_j1_acceptance.cpython-312-pytest-9.1.1.pyc
test_j1_acceptance.cpython-312.pyc
test_j1_sol_findings.cpython-312-pytest-9.1.1.pyc
test_k1_run_identity_and_pin.cpython-312-pytest-9.1.1.pyc
test_k1_sink_evidence.cpython-312-pytest-9.1.1.pyc
test_k1_sol_findings.cpython-312-pytest-9.1.1.pyc
test_k1_sol_findings.cpython-312.pyc
test_p02_review_fixes.cpython-312-pytest-9.1.1.pyc
test_p02_review_fixes.cpython-313-pytest-9.2.0.pyc
test_zab68_k1_scope.cpython-312-pytest-9.1.1.pyc
test_zab68_sol_release.cpython-312-pytest-9.1.1.pyc

08-audit/verify:
astra
run.lock

08-audit/verify/astra:
aeo-email-measure.md
aeo-email-measure.receipt.json
foundation.md
foundation.receipt.json
gates.md
gates.receipt.json
intel.md
intel.receipt.json
judging-ops.md
judging-ops.receipt.json
product-stills.md
product-stills.receipt.json
video-a.md
video-a.receipt.json
video-b.md
video-b.receipt.json

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/tests/test_acceptance_review.py 1 110' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 69ms:
     1  """Regression proofs for the six acceptance-core review findings."""
     2  import json
     3  import shlex
     4  from pathlib import Path
     5  from types import SimpleNamespace
     6  from unittest import mock
     7  
     8  from judge import core
     9  from verify import checklib, codegate, ctx, findings, index
    10  from verify.tests import test_verify as fixtures
    11  from verify.tests import test_review_evidence as evidence
    12  
    13  
    14  class RequiredTestEvidenceTests(fixtures.Tmp):
    15      def part(self, node, required, **flags):
    16          report = f"=========================== short test summary info ============================\nPASSED {node}\n1 passed in 0.01s\n"
    17          command = ctx.Cmd([], 0, report, 0.01, **flags)
    18          return checklib.pytest_part(SimpleNamespace(sh=lambda *a, **kw: command), "tests", "test_sample.py",
    19                                      require=(required,))
    20  
    21      def test_a_longer_test_name_cannot_satisfy_a_required_name(self):
    22          for node in ("test_sample.py::test_required_placeholder", "test_sample.py::test_other[test_required]",
    23                       "test_sample.py::test_other[case::test_required[nested]]"):
    24              with self.subTest(node=node):
    25                  self.assertFalse(self.part(node, "test_required")[1])
    26  
    27      def test_node_fragments_must_have_complete_components(self):
    28          for node in ("test_sample.py::Suite::test_required_placeholder", "prefix_test_sample.py::Suite::test_required"):
    29              with self.subTest(node=node):
    30                  self.assertFalse(self.part(node, "test_sample.py::Suite::test_required")[1])
    31  
    32      def test_complete_names_and_parameterized_node_fragments_still_pass(self):
    33          node = "tests/test_sample.py::Suite::test_required[case]"
    34          for required in ("test_required", "Suite::test_required", "test_sample.py::Suite::test_required"):
    35              with self.subTest(required=required):
    36                  self.assertTrue(self.part(node, required)[1])
    37  
    38      def test_truncated_successful_output_is_not_test_evidence(self):
    39          self.assertFalse(self.part("test_sample.py::test_required", "test_required", truncated=True)[1])
    40  
    41      def test_timed_out_successful_output_is_not_test_evidence(self):
    42          self.assertFalse(self.part("test_sample.py::test_required", "test_required", timed_out=True)[1])
    43  
    44      def test_captured_test_stdout_cannot_invent_a_required_pass_or_test_count(self):
    45          output = ('----- Captured stdout call -----\nPASSED test_sample.py::test_required\n50 passed in 0.01s\n'
    46                    '=========================== short test summary info ============================\n'
    47                    'PASSED test_sample.py::test_other\n1 passed in 0.01s\n')
    48          command = ctx.Cmd([], 0, output, 0.01)
    49          context = SimpleNamespace(sh=lambda *a, **kw: command)
    50          for required, minimum in (("test_required", 1), ("test_other", 2)):
    51              with self.subTest(required=required):
    52                  self.assertFalse(checklib.pytest_part(context, "tests", "test_sample.py", min_tests=minimum,
    53                                                       require=(required,))[1])
    54  
    55  
    56  class MissingPanelEvidenceTests(evidence.PanelRevisionTests):
    57      def test_a_newer_failure_cannot_be_hidden_by_deleting_its_verdict(self):
    58          self.panel(2, "2026-01-01", passed=True)
    59          newest = self.panel(10, "2026-01-02", passed=False)
    60          (newest / "verdict.json").unlink()
    61          candidate = core.open_key(self.pack)["items"]["candidate"]["source_path"]
    62          for options in ({}, {"examples": [candidate]}):
    63              with self.subTest(options=options):
    64                  result = checklib.panel_part(self.ctx, "script", **options)
    65                  self.assertFalse(result[1], result[2])
    66  
    67      def test_a_revision_directory_without_a_pack_fails_closed(self):
    68          self.panel(2, "2026-01-01", passed=True)
    69          incomplete = self.base / "example-r10"
    70          incomplete.mkdir()
    71          (incomplete / "verdict.json").write_text("{}")
    72          result = checklib.panel_part(self.ctx, "script")
    73          self.assertFalse(result[1], result[2])
    74  
    75  
    76  class RoundDispositionTests(fixtures.Tmp):
    77      TITLE = "a.py:10: missing authorization check"
    78  
    79      def compile(self, fixes):
    80          self.put(findings.FINDINGS, json.dumps({"id": "P13-B1", "package": "P13", "severity": "BLOCK",
    81                                                "status": "open", "title": self.TITLE}) + "\n")
    82          self.put(findings.ROUND_FIXES["P13"], fixes)
    83          with mock.patch.object(findings, "PACKAGES", []), mock.patch.object(findings, "TRACKED", {}):
    84              return findings.current(findings.compile_findings(self.root))
    85  
    86      def test_an_unrelated_spelling_fix_cannot_close_an_authorization_block(self):
    87          rows = self.compile("| B1 | a.py:10: spelling mistake | FIXED | corrected spelling |\n")
    88          self.assertEqual(rows["P13-B1"]["status"], "open")
    89  
    90      def test_duplicate_round_dispositions_leave_the_finding_open(self):
    91          row = f"| B1 | {self.TITLE} | FIXED | authorization tested |\n"
    92          rows = self.compile(row + row)
    93          self.assertEqual(rows["P13-B1"]["status"], "open")
    94  
    95      def test_an_authenticated_round_disposition_still_closes_its_finding(self):
    96          rows = self.compile(f"| B1 | {self.TITLE} | FIXED | authorization tested |\n")
    97          self.assertEqual(rows["P13-B1"]["status"], "fixed")
    98  
    99      def test_a_round_disposition_can_bind_a_paraphrase_by_fingerprint(self):
   100          fingerprint = findings.finding_fingerprint("BLOCK", self.TITLE)
   101          rows = self.compile("| # | Finding | Verdict | Fix | Fingerprint |\n"
   102                              f"| B1 | authorization bypass | FIXED | authorization tested | {fingerprint} |\n")
   103          self.assertEqual(rows["P13-B1"]["status"], "fixed")
   104          rows = self.compile("| # | Finding | Verdict | Fix | Fingerprint |\n"
   105                              f"| B1 | {self.TITLE} | FIXED | tested | {'0' * 64} |\n")
   106          self.assertEqual(rows["P13-B1"]["status"], "open")
   107  
   108      def test_rejected_or_removed_dispositions_cannot_reuse_a_previous_compiled_close(self):
   109          valid = f"| B1 | {self.TITLE} | FIXED | authorization tested |\n"
   110          closed = self.compile(valid)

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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/conftest.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg5_acceptance.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg5_sol_findings.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'rights|HG5|rehearsal' 01-plan/SPEC.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 24ms:
01-plan/SPEC.md:59:| Rehearsal vs real Day 1 | Test footage counts before Day 1 | Whole package marked `internal_rehearsal` | Acceptance-01 uses rehearsal footage and is marked `internal_rehearsal`. The real Day 1 cut is a separate live attestation (L1). | Honest about what a fixture proves. |
01-plan/SPEC.md:60:| Where private data lives | Rows carry `rights_note` | Separate private namespace for rehearsal data | Rehearsal rows go in `data/_rehearsal/` and are excluded from live totals. | Dashboard totals stay true. |
01-plan/SPEC.md:70:- The 100-point rubric scores everything the machine can prove by **acceptance-01**: real research data, real baseline data, rehearsal footage, replayed metrics clearly labelled, authenticated human decisions.
01-plan/SPEC.md:85:| Finding the original proof shot, rights line and both captions from the review page | 90 seconds or less for an unfamiliar reviewer |
01-plan/SPEC.md:121:- Every shipped asset has a rights line: inputs, source, licence/permission, usage scope, AI disclosure and job IDs where they apply.
01-plan/SPEC.md:215:**P1 `intel` (Sunday 18:00).** Read the person-picked watchlist (20 creators; the machine may suggest, a person adds). Pull posts: YouTube RSS (keyless), `youtube-transcript-api`, IG Graph Business Discovery once an IG professional account exists, human drops for TikTok and private IG. Score outliers: views divided by the median of the creator's *other* uploads, 5 or more comparison posts, skip po
01-plan/SPEC.md:242:Review pack in `07-outputs/.../vN/`: `manifest.json`, `cut-sheet.md`, `edl.json`, `qc.json`, `judge.json`, `redactions.json`, `rights.json`, `cover.png`, `proxy-480.mp4`, `captions.vtt`, `caption-ig.txt`, `caption-tiktok.txt`, `post-checklist.md` (adds "turn on the AI label" when `ai_generated` is true), `review.html`. The review page runs offline: original and proposed cut side by side at any tim
01-plan/SPEC.md:260:JSONL in `data/` (append-only, in git) is the source of truth. `data/engine.sqlite` (git-ignored) is rebuilt by `engine db rebuild`. Every row has `id`, `created_at`, `source_url`, `rights_note`. Tables: `creators`, `outliers`, `hooks`, `signals`, `trends`, `keywords`, `events`, `ideas`, `scripts`, `specs` (the generation spec: template, blocks, caption style, length, first-frame type, prompt vers
01-plan/SPEC.md:262:`manifest.json` per run: `run_id`, `pipeline`, `inputs[{path, sha256}]`, `models`, `prompt_versions`, `tools` (versions), `higgsfield[{job_id, model, credits, prompt}]`, `ai_generated`, `outputs[{path, sha256}]`, `rights{inputs, source, licence, scope}`, `qc`, `judge`, `approval_ref`.
01-plan/SPEC.md:293:| RIGHTS | Client or tester material; any person on camera | Written permission on file | `rights.json` names the record |
01-plan/SPEC.md:347:| 2 | Day 1 video | `O/day01/final-9x16.mp4` and the review pack files | Real phone footage of a team member, 3 minutes or more with retakes, marked `internal_rehearsal`. Synthetic blank-background TTS fails. |
01-plan/SPEC.md:356:| 11 | Dashboard and Monday review | `O/learning/dashboard.html`, `monday.md` | SQLite; replay data in a separate rehearsal view |
01-plan/SPEC.md:392:| L1 | The real Day 1 cut (not rehearsal) passes the D-section checks and the blind panel, approved by two people | After 2026-11-23 |
01-plan/SPEC.md:404:- **P0, by Sunday 2026-11-22 18:00 (Gate A, Day 1 can run):** doctor, data, ingest and normalise, transcribe, takes, EDL, `daily-v1` with six blocks (`hook-title`, `day-label`, `word-caption`, `lower-third`, `name-reveal`, `end-question`), QC core, review card, human approval read, hand-off, sensitive scan, scripts for Days 1-8, calendar seed, rules lint, gate negative tests, judge-lite, rehearsal
01-plan/SPEC.md:493:$ME/data/          *.jsonl, _rehearsal/, engine.sqlite (ignored), inbox.txt

 succeeded in 34ms:
     1  """HG5 scope and non-use regressions; only temporary packs, no verifier runner."""
     2  import importlib.util
     3  import json
     4  import sys
     5  import tempfile
     6  import unittest
     7  from pathlib import Path
     8  
     9  ENGINE = Path(__file__).resolve().parents[3]
    10  sys.path.insert(0, str(ENGINE / "03-pipelines"))
    11  from verify.ctx import Ctx, Shared
    12  
    13  spec = importlib.util.spec_from_file_location("hg5_sol_findings", ENGINE / "08-audit/checks/HG5.py")
    14  hg5 = importlib.util.module_from_spec(spec)
    15  spec.loader.exec_module(hg5)
    16  
    17  
    18  class HG5SolFindings(unittest.TestCase):
    19      def setUp(self):
    20          tmp = tempfile.TemporaryDirectory(prefix="hg5-sol-")
    21          self.addCleanup(tmp.cleanup)
    22          self.root = Path(tmp.name)
    23          shared = Shared(self.root, "hg5-sol", acceptance="acceptance-02")
    24          self.addCleanup(shared.close)
    25          self.ctx = Ctx(shared, "HG5")
    26          self.rights = {"inputs": ["Owner recording"], "source": "Owner recording",
    27                         "licence": "Owner permission", "scope": "Internal only. Not for posting.",
    28                         "ai_disclosure": "No generated media", "internal_rehearsal": True}
    29          for acceptance in ("acceptance-01", "acceptance-02"):
    30              for version in ("v1", "v2"):
    31                  self.write_pack(self.root / "07-outputs" / acceptance / "day01" / version)
    32  
    33      def write(self, path, value):
    34          path.parent.mkdir(parents=True, exist_ok=True)
    35          path.write_text(value if isinstance(value, str) else json.dumps(value))
    36  
    37      def write_pack(self, path):
    38          self.write(path / "final.mp4", "video")
    39          self.write(path / "rights.json", self.rights)
    40          self.write(path / "manifest.json", {"rights": self.rights, "postable": False})
    41          self.write(path / "post-checklist.md", "Rights: owner recording")
    42  
    43      def test_uncovered_caption_in_selected_output_fails(self):
    44          caption = self.ctx.O / "unlicensed" / "caption.md"
    45          self.write(caption, "Public caption")
    46          result = hg5.run(self.ctx)
    47          self.assertFalse(result["passed"])
    48          self.assertIn(caption.relative_to(self.root).as_posix(), result["blocker"])
    49  
    50      def test_unselected_output_does_not_affect_selected_pack(self):
    51          self.write(self.root / "07-outputs/acceptance-01/unlicensed/caption.md", "Public caption")
    52          self.assertTrue(hg5.run(self.ctx)["passed"])
    53  
    54      def test_selected_seeded_evidence_is_excluded(self):
    55          self.write(self.ctx.O / "day01/seeded/evidence.mp4", "Test video")
    56          self.write(self.ctx.O / "day01/seeded-tests.json", {
    57              "schema": "seeded-tests-v1", "day": 1, "pack": "v2", "ran_at": "test",
    58              "tests": [{"evidence": ["seeded/evidence.mp4"]}], "all_caught": True})
    59          result = hg5.run(self.ctx)
    60          self.assertTrue(result["passed"])
    61          self.assertIn("1 declared test evidence", result["observed"])
    62  
    63      def test_unselected_seed_record_cannot_exempt_selected_media(self):
    64          self.write(self.ctx.O / "day01/seeded/evidence.mp4", "Postable video")
    65          self.write(self.root / "07-outputs/acceptance-01/day01/seeded-tests.json", {
    66              "schema": "seeded-tests-v1", "day": 1, "pack": "v2", "ran_at": "test",
    67              "tests": [{"evidence": ["seeded/evidence.mp4"]}], "all_caught": True})
    68          self.assertFalse(hg5.run(self.ctx)["passed"])
    69  
    70      def test_versions_are_discovered_in_selected_output(self):
    71          self.write_pack(self.ctx.O / "day01/v4")
    72          self.write(self.ctx.O / "day01/v4/post-checklist.md", "No rights line")
    73          result = hg5.run(self.ctx)
    74          self.assertFalse(result["passed"])
    75          self.assertIn("v4 the rights line", result["blocker"])
    76  
    77      def test_selected_pack_still_needs_v1_and_v2(self):
    78          (self.ctx.O / "day01/v2").rename(self.ctx.O / "day01/v3")
    79          result = hg5.run(self.ctx)
    80          self.assertFalse(result["passed"])
    81          self.assertIn("Day 1 has at least v1 and v2", result["blocker"])
    82  
    83      def test_explicit_video_non_use_needs_no_job_ids(self):
    84          for disclosure in ("Higgsfield was not used in this video.",
    85                             "Higgsfield wasn't used in this video.",
    86                             "No Higgsfield footage was used in these videos.",
    87                             "We did not use Higgsfield to create this video."):
    88              with self.subTest(disclosure=disclosure):
    89                  self.assertFalse(hg5.higgsfield_used({"ai_disclosure": disclosure}))
    90                  self.rights["ai_disclosure"] = disclosure
    91                  for version in ("v1", "v2"):
    92                      self.write(self.ctx.O / "day01" / version / "rights.json", self.rights)
    93                  self.assertTrue(hg5.run(self.ctx)["passed"])
    94  
    95      def test_video_non_use_cannot_hide_actual_use(self):
    96          for disclosure in ("Higgsfield was not used in this video's intro.",
    97                             "Higgsfield was not used in this video without permission.",
    98                             "Higgsfield was not used in this video; generated with Higgsfield.",
    99                             "It is not true that Higgsfield was not used in this video."):
   100              with self.subTest(disclosure=disclosure):
   101                  self.assertTrue(hg5.higgsfield_used({"ai_disclosure": disclosure}))
   102          for field in ("source", "licence", "inputs"):
   103              with self.subTest(field=field):
   104                  rights = {"ai_disclosure": "Higgsfield was not used in this video.",
   105                            field: ["Higgsfield generated footage"] if field == "inputs" else "Higgsfield generated footage"}
   106                  self.assertTrue(hg5.higgsfield_used(rights))
   107  
   108  
   109  if __name__ == "__main__":
   110      unittest.main()

 succeeded in 173ms:
     1  """HG5 rights regressions use temporary packs, never the verifier runner."""
     2  import importlib.util
     3  import json
     4  import sys
     5  import tempfile
     6  import unittest
     7  from pathlib import Path
     8  
     9  ENGINE = Path(__file__).resolve().parents[3]
    10  sys.path.insert(0, str(ENGINE / "03-pipelines"))
    11  from verify.ctx import Ctx, Shared
    12  
    13  spec = importlib.util.spec_from_file_location("hg5_acceptance", ENGINE / "08-audit/checks/HG5.py")
    14  hg5 = importlib.util.module_from_spec(spec)
    15  spec.loader.exec_module(hg5)
    16  
    17  
    18  class HG5Acceptance(unittest.TestCase):
    19      def setUp(self):
    20          tmp = tempfile.TemporaryDirectory(prefix="hg5-test-")
    21          self.addCleanup(tmp.cleanup)
    22          self.root = Path(tmp.name) / "repo" / "marketing-engine"
    23          shared = Shared(self.root, "hg5-regression")
    24          self.addCleanup(shared.close)
    25          self.ctx = Ctx(shared, "HG5")
    26          self.rights = {"inputs": ["assets/raw/source.mp4"], "source": "Owner recording",
    27                         "licence": "Owner permission", "scope": "Internal rehearsal. Not for posting.",
    28                         "ai_disclosure": "No generated media", "internal_rehearsal": True}
    29          self.write("assets/raw/source.mp4", "source")
    30          for v in ("v1", "v2"):
    31              self.pack = f"{hg5.O}/day01/{v}"
    32              self.write(f"{self.pack}/final.mp4", "video")
    33              self.write(f"{self.pack}/post-checklist.md", "Rights: owner recording")
    34              self.write(f"{self.pack}/manifest.json", {"rights": self.rights, "postable": False})
    35              self.save_rights()
    36  
    37      def write(self, rel, value):
    38          p = self.root / rel
    39          p.parent.mkdir(parents=True, exist_ok=True)
    40          p.write_text(value if isinstance(value, str) else json.dumps(value))
    41          return p
    42  
    43      def save_rights(self):
    44          self.write(f"{self.pack}/rights.json", self.rights)
    45  
    46      def passed(self):
    47          return hg5.run(self.ctx)["passed"]
    48  
    49      def test_valid_pack_and_exact_internal_pages(self):
    50          self.write(f"{hg5.O}/review.html", "review index")
    51          self.write(f"{hg5.O}/calendar.html", "planning calendar")
    52          self.assertTrue(self.passed())
    53  
    54      def test_nested_review_page_is_not_exempt(self):
    55          self.write(f"{hg5.O}/unlicensed/review.html", "publishable page")
    56          self.assertFalse(self.passed())
    57  
    58      def test_hidden_postable_media_is_not_exempt(self):
    59          self.write(f"{hg5.O}/unlicensed/.extra.webm", "video")
    60          self.assertFalse(self.passed())
    61  
    62      def test_supported_postable_formats_need_rights(self):
    63          for suffix in (".webm", ".avif", ".ogg", ".mkv"):
    64              with self.subTest(suffix=suffix):
    65                  p = self.write(f"{hg5.O}/unlicensed/asset{suffix}", "media")
    66                  self.assertFalse(self.passed())
    67                  p.unlink()
    68  
    69      def test_supported_format_with_rights_passes(self):
    70          self.write(f"{self.pack}/extra.webm", "video")
    71          self.assertTrue(self.passed())
    72  
    73      def test_unclassified_deliverable_fails_even_with_rights(self):
    74          self.write(f"{self.pack}/extra.unknown", "unclassified")
    75          self.assertFalse(self.passed())
    76  
    77      def test_complete_filename_with_spaces_exists(self):
    78          self.write("assets/raw/session one.mp4", "source")
    79          self.rights["inputs"] = ["assets/raw/session one.mp4"]
    80          self.save_rights()
    81          self.assertTrue(self.passed())
    82  
    83      def test_existing_prefix_does_not_validate_missing_full_filename(self):
    84          self.write("assets/raw/session", "prefix")
    85          self.rights["inputs"] = ["assets/raw/session one.mp4"]
    86          self.save_rights()
    87          self.assertFalse(self.passed())
    88  
    89      def test_annotations_follow_complete_paths(self):
    90          self.write("assets/raw/session one.mp4", "source")
    91          self.rights["inputs"] = ["assets/raw/session one.mp4 (original recording)"]
    92          self.save_rights()
    93          self.assertTrue(self.passed())
    94  
    95      def test_parentheses_inside_filename_are_preserved(self):
    96          self.write("assets/raw/session (one).mp4", "source")
    97          self.rights["inputs"] = ["assets/raw/session (one).mp4"]
    98          self.save_rights()
    99          self.assertTrue(self.passed())
   100  
   101      def test_literal_trailing_parentheses_can_be_quoted(self):
   102          self.write("assets/raw/session one.mp4 (original)", "source")
   103          self.rights["inputs"] = ['"assets/raw/session one.mp4 (original)"']
   104          self.save_rights()
   105          self.assertTrue(self.passed())
   106  
   107      def test_any_repo_directory_is_checked(self):
   108          for name in ("data/nonexistent.jsonl", "new directory/missing.json"):
   109              with self.subTest(name=name):
   110                  self.rights["inputs"] = [name]
   111                  self.save_rights()
   112                  self.assertFalse(self.passed())
   113  
   114      def test_existing_engine_and_parent_repo_paths_pass(self):
   115          self.write("data/observations.jsonl", "{}")
   116          self.write("../BRIEF.md", "Owner brief")
   117          self.rights["inputs"] = ["data/observations.jsonl", "BRIEF.md", "marketing-engine/assets/raw/source.mp4"]
   118          self.save_rights()
   119          self.assertTrue(self.passed())
   120  
   121      def test_external_urls_and_source_descriptions_are_not_local_paths(self):
   122          self.rights["inputs"] = ["https://example.invalid/video.mp4", "Owner recording"]
   123          self.save_rights()
   124          self.assertTrue(self.passed())
   125  
   126      def test_rehearsal_negated_permission_is_a_prohibition(self):
   127          for scope in ("Internal review; not approved to post", "Internal review; not ready to publish",
   128                        "Internal review; may not be published", "Internal review; cannot be posted",
   129                        "Internal review; do not post to the feed", "Internal review only",
   130                        "A person approves the film before any public post. Not for posting."):
   131              with self.subTest(scope=scope):
   132                  self.rights["scope"] = scope
   133                  self.save_rights()
   134                  self.assertTrue(self.passed())
   135  
   136      def test_rehearsal_permission_or_double_negation_fails(self):
   137          for scope in ("Internal review; may be published", "Internal review only; can be posted",
   138                        "Not for posting; publication is allowed", "Internal review; not not approved to post",
   139                        "Internal review only; not forbidden to post", "May not be published; approved to post",
   140                        "Internal review only; no approval needed before posting",
   141                        "Internal review only; no approval needed before any public post",
   142                        "Internal review only; no posting restrictions",
   143                        "Not for posting; approved before any public post"):
   144              with self.subTest(scope=scope):
   145                  self.rights["scope"] = scope
   146                  self.save_rights()
   147                  self.assertFalse(self.passed())
   148  
   149      def test_directory_symlink_cannot_hide_unlicensed_media(self):
   150          clip = self.write("../unlicensed/clip.mp4", "unlicensed video")
   151          (self.root / hg5.O / "linked").symlink_to(clip.parent, target_is_directory=True)
   152          self.assertFalse(self.passed())
   153  
   154      def test_directory_symlink_cycle_fails(self):
   155          (self.root / hg5.O / "cycle").symlink_to(self.root / hg5.O, target_is_directory=True)
   156          self.assertFalse(self.passed())
   157  
   158      def test_symlinked_output_root_fails(self):
   159          base = self.root / hg5.O
   160          target = self.root / "actual-outputs"
   161          base.rename(target)
   162          base.symlink_to(target, target_is_directory=True)
   163          self.assertFalse(self.passed())
   164  
   165      def test_rehearsal_upload_permissions_fail(self):
   166          for scope in ("Internal review only. Can be uploaded to Instagram.",
   167                        "Internal review only; may upload to YouTube",
   168                        "Not for posting; uploading to Instagram is permitted",
   169                        "Internal review only; upload is allowed"):
   170              with self.subTest(scope=scope):
   171                  self.rights["scope"] = scope
   172                  self.save_rights()
   173                  self.assertFalse(self.passed())
   174  
   175      def test_rehearsal_upload_prohibitions_pass(self):
   176          for scope in ("Must not be uploaded", "No uploads", "Uploading is prohibited"):
   177              with self.subTest(scope=scope):
   178                  self.rights["scope"] = scope
   179                  self.save_rights()
   180                  self.assertTrue(self.passed())
   181  
   182      def test_rehearsal_additional_usage_restrictions_pass(self):
   183          for scope in ("Not for posting; no commercial use.",
   184                        "Not for posting; not for commercial use.",
   185                        "Internal review only; no resale; no modifications."):
   186              with self.subTest(scope=scope):
   187                  self.rights["scope"] = scope
   188                  self.save_rights()
   189                  self.assertTrue(self.passed())
   190  
   191      def test_usage_restrictions_do_not_hide_publication_permissions(self):
   192          for scope in ("No commercial use", "Not for posting; no commercial use; uploads permitted",
   193                        "Internal review only; no commercial use; no posting restrictions",
   194                        "Internal review only; no modifications permitted; can upload",
   195                        "Internal review only; not no commercial use"):
   196              with self.subTest(scope=scope):
   197                  self.rights["scope"] = scope
   198                  self.save_rights()
   199                  self.assertFalse(self.passed())
   200  
   201      def test_literal_glob_characters_in_existing_input_paths_pass(self):
   202          for name in ("source[original].mp4", "source?.mp4", "source*.mp4"):
   203              with self.subTest(name=name):
   204                  self.write(f"assets/raw/{name}", "source")
   205                  self.rights["inputs"] = [f"assets/raw/{name}"]
   206                  self.save_rights()
   207                  self.assertTrue(self.passed())
   208  
   209      def test_input_globs_still_require_an_existing_match(self):
   210          for name, expected in (("source*.mp4", True), ("missing[12].mp4", False)):
   211              with self.subTest(name=name):
   212                  self.rights["inputs"] = [f"assets/raw/{name}"]
   213                  self.save_rights()
   214                  self.assertEqual(self.passed(), expected)
   215  
   216      def test_publishable_json_requires_ancestor_rights(self):
   217          page = {"@context": "https://schema.org", "@type": "WebPage", "name": "Public page"}
   218          for name in ("public-page.json", "public-page.jsonld", "manifest.json", "review.json"):
   219              with self.subTest(name=name):
   220                  p = self.write(f"{hg5.O}/unlicensed/{name}", page)
   221                  self.assertFalse(self.passed())
   222                  p.unlink()
   223          self.write(f"{self.pack}/public-page.json", page)
   224          self.assertTrue(self.passed())
   225  
   226      def test_only_verified_internal_json_is_exempt(self):
   227          rel = f"{hg5.O}/day01/seeded-tests.json"
   228          self.write(rel, {"schema": "seeded-tests-v1", "day": 1, "pack": "v2",
   229                           "ran_at": "test", "tests": [], "all_caught": True})
   230          self.assertTrue(self.passed())
   231          self.write(rel, {"schema": "seeded-tests-v1", "day": 1, "pack": "v2",
   232                           "ran_at": "test", "tests": [], "all_caught": True,
   233                           "@context": "https://schema.org", "@type": "WebPage"})
   234          self.assertFalse(self.passed())
   235          self.write(rel, {"tests": []})
   236          self.assertFalse(self.passed())
   237  
   238      def test_internal_review_permission_is_not_publication_permission(self):
   239          for scope in ("Not postable; approved for internal review only",
   240                        "Approved for internal review only",
   241                        "Not for posting; cleared for internal use",
   242                        "Not for posting; permitted for internal rehearsal only"):
   243              with self.subTest(scope=scope):
   244                  self.rights["scope"] = scope
   245                  self.save_rights()
   246                  self.assertTrue(self.passed())
   247  
   248      def test_internal_permission_does_not_hide_publication_or_double_negation(self):
   249          for scope in ("Not postable; approved for internal review only; approved to publish",
   250                        "Not postable; approved for internal review and publication",
   251                        "Not postable; approved for internal review and Instagram",
   252                        "Not postable; approved for internal review, Instagram",
   253                        "Not postable; not approved for internal review only",
   254                        "Not postable; approved for internal review only unless posted"):
   255              with self.subTest(scope=scope):
   256                  self.rights["scope"] = scope
   257                  self.save_rights()
   258                  self.assertFalse(self.passed())
   259  
   260      def test_negated_higgsfield_use_needs_no_job_ids(self):
   261          for disclosure in ("No Higgsfield", "No Higgsfield media was used.",
   262                             "No Higgsfield, only original footage.", "Higgsfield wasn't used.",
   263                             "Higgsfield was not used", "Higgsfield is not used for this asset.",
   264                             "Higgsfield has not been used.", "Higgsfield was never used.",
   265                             "We did not use Higgsfield."):
   266              with self.subTest(disclosure=disclosure):
   267                  self.rights["ai_disclosure"] = disclosure
   268                  self.save_rights()
   269                  self.assertTrue(self.passed())
   270  
   271      def test_actual_higgsfield_use_still_requires_job_ids(self):
   272          for disclosure in ("Generated with Higgsfield.",
   273                             "Higgsfield was not used. Later generated with Higgsfield.",
   274                             "Higgsfield was not used only for editing.",
   275                             "Higgsfield was not used for editing.",
   276                             "Higgsfield was not used without permission.",
   277                             "It is not true that Higgsfield was not used."):
   278              with self.subTest(disclosure=disclosure):
   279                  self.rights["ai_disclosure"] = disclosure
   280                  self.save_rights()
   281                  self.assertFalse(self.passed())
   282          self.rights["ai_disclosure"] = "Higgsfield was not used."
   283          self.rights["source"] = "Higgsfield generated clip"
   284          self.save_rights()
   285          self.assertFalse(self.passed())
   286          self.rights["job_ids"] = ["generation-job"]
   287          self.save_rights()
   288          self.assertTrue(self.passed())
   289  
   290      def test_deliverable_symlink_to_seeded_evidence_needs_its_own_rights(self):
   291          fixture = self.write(f"{hg5.O}/day01/seeded/evidence.mp4", "test video")
   292          self.write(f"{hg5.O}/day01/seeded-tests.json", {
   293              "schema": "seeded-tests-v1", "day": 1, "pack": "v2", "ran_at": "test",
   294              "tests": [{"evidence": ["seeded/evidence.mp4"]}], "all_caught": True})
   295          self.assertTrue(self.passed())
   296          rel = f"{hg5.O}/unlicensed/final.mp4"
   297          link = self.root / rel
   298          link.parent.mkdir(parents=True)
   299          link.symlink_to(fixture)
   300          result = hg5.run(self.ctx)
   301          self.assertFalse(result["passed"])
   302          self.assertIn(rel, result["blocker"])
   303          self.write(f"{hg5.O}/unlicensed/rights.json", self.rights)
   304          self.assertTrue(self.passed())
   305  
   306      def test_complete_negated_upload_permission_is_a_prohibition(self):
   307          for scope in ("Internal review only. No uploads allowed.",
   308                        "Internal review only. No uploads are permitted.",
   309                        "No posting or uploads allowed.", "No uploads authorized."):
   310              with self.subTest(scope=scope):
   311                  self.rights["scope"] = scope
   312                  self.save_rights()
   313                  self.assertTrue(self.passed())
   314  
   315      def test_negated_upload_permission_does_not_hide_other_permissions(self):
   316          for scope in ("Internal review only. No uploads allowed; approved to publish.",
   317                        "Internal review only. No uploads permitted and posting allowed.",
   318                        "Internal review only. No uploads allowed without approval.",
   319                        "Internal review only. Not no uploads allowed.",
   320                        "Internal review only. No uploads allowed; no posting restrictions."):
   321              with self.subTest(scope=scope):
   322                  self.rights["scope"] = scope
   323                  self.save_rights()
   324                  self.assertFalse(self.passed())
   325  
   326      def test_higgsfield_job_ids_reject_malformed_or_blank_values(self):
   327          self.rights["ai_disclosure"] = "Generated with Higgsfield."
   328          for ids in (None, [], [None], [""], [" \t\n"], True, 1, "generation-job",
   329                      {"job": "generation-job"}, ["generation-job", None],
   330                      ["generation-job", " "], [False]):
   331              with self.subTest(ids=ids):
   332                  self.rights["job_ids"] = ids
   333                  self.save_rights()
   334                  self.assertFalse(self.passed())
   335  
   336      def test_higgsfield_job_ids_accept_nonblank_string_lists(self):
   337          self.rights["ai_disclosure"] = "Generated with Higgsfield."
   338          for ids in (["generation-job"], ["generation-job", "another-job"]):
   339              with self.subTest(ids=ids):
   340                  self.rights["job_ids"] = ids
   341                  self.save_rights()
   342                  self.assertTrue(self.passed())
   343  
   344      def test_separate_publication_permissions_conflict_with_rehearsal(self):
   345          for separator in (", ", "; ", ". ", "\n", " and ", " but "):
   346              for permission in ("publication is approved", "uploads are permitted", "posting allowed"):
   347                  scope = f"Not for posting{separator}{permission}"
   348                  with self.subTest(scope=scope):
   349                      self.rights["scope"] = scope
   350                      self.save_rights()
   351                      self.assertFalse(self.passed())
   352  
   353      def test_external_use_restrictions_reinforce_rehearsal(self):
   354          for scope in ("Not for posting; not for external use.",
   355                        "Not for posting, no external use.",
   356                        "Internal review only; no external use permitted.",
   357                        "Not for posting and not for external use."):
   358              with self.subTest(scope=scope):
   359                  self.rights["scope"] = scope
   360                  self.save_rights()
   361                  self.assertTrue(self.passed())
   362  
   363      def test_external_restrictions_do_not_hide_permissions_or_double_negation(self):
   364          for scope in ("Not for posting; not for external use; publication is approved",
   365                        "Not for posting, no external use, uploads are permitted",
   366                        "Internal review only; not not for external use."):
   367              with self.subTest(scope=scope):
   368                  self.rights["scope"] = scope
   369                  self.save_rights()
   370                  self.assertFalse(self.passed())
   371  
   372      def test_complete_negative_use_with_asset_creation_suffix_needs_no_jobs(self):
   373          for disclosure in ("No Higgsfield media was used to create these assets",
   374                             "Higgsfield was not used to create this asset.",
   375                             "We did not use Higgsfield to produce the assets.",
   376                             "No Higgsfield footage was used in these assets."):
   377              with self.subTest(disclosure=disclosure):
   378                  self.rights["ai_disclosure"] = disclosure
   379                  self.save_rights()
   380                  self.assertTrue(self.passed())
   381  
   382      def test_negative_creation_suffix_does_not_hide_affirmative_higgsfield_use(self):
   383          negative = "No Higgsfield media was used to create these assets"
   384          for disclosure in (f"{negative}; generated with Higgsfield.",
   385                             f"{negative} and generated with Higgsfield.",
   386                             f"{negative} without permission.",
   387                             f"It is not true that {negative}.",
   388                             "No Higgsfield media was used to create only these assets."):
   389              with self.subTest(disclosure=disclosure):
   390                  self.rights["ai_disclosure"] = disclosure
   391                  self.save_rights()
   392                  self.assertFalse(self.passed())
   393          for field in ("source", "licence", "inputs"):
   394              with self.subTest(field=field):
   395                  self.rights["ai_disclosure"] = negative
   396                  original = self.rights[field]
   397                  self.rights[field] = ["Higgsfield generated media"] if field == "inputs" else "Higgsfield generated media"
   398                  self.save_rights()
   399                  self.assertFalse(self.passed())
   400                  self.rights["job_ids"] = ["generation-job"]
   401                  self.save_rights()
   402                  self.assertTrue(self.passed())
   403                  self.rights.pop("job_ids")
   404                  self.rights[field] = original
   405  
   406  
   407  if __name__ == "__main__":
   408      unittest.main()

 succeeded in 174ms:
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

codex
The existing tests cover scope wording, selected output runs and symlinked deliverables. I’m checking whether they also catch rights files that resolve to a different pack and test evidence that is later shipped.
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
/bin/zsh -lc 'ls 07-outputs/acceptance-01/day01/v1 07-outputs/acceptance-01/day01/v2 07-outputs/acceptance-01/aeo' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
07-outputs/acceptance-01/aeo:
HUMAN-needed.json
aeojs-check.json
claim-check-jev-requests.json
claim-check-sol-round1.json
claim-check-sol.json
claim-check.json
evidence
gaps.json
jev-answers-round1.json
jev-answers.json
lint.json
manifest.json
observations-baseline.jsonl
observations.jsonl
pages
preview
replay-baseline-drop-perplexity.json
replay-baseline.json
review.json
rights.json
site-fixes
track-summary.json

07-outputs/acceptance-01/day01/v1:
blocks.json
caption-ig.txt
caption-schedule.json
caption-tiktok.txt
captions.vtt
cover.png
cut-sheet.md
edl.json
excerpts.json
final-9x16.mp4
inputs.json
judge.json
manifest.json
original-excerpts-360.mp4
post-checklist.md
proof-shot.png
proxy-480.mp4
qc.json
redactions.json
render.json
review.html
rights.json

07-outputs/acceptance-01/day01/v2:
blocks.json
caption-ig.txt
caption-schedule.json
caption-tiktok.txt
captions.vtt
cover.png
cut-sheet.md
edl.json
excerpts.json
final-9x16.mp4
inputs.json
judge.json
manifest.json
original-excerpts-360.mp4
post-checklist.md
proof-shot.png
proxy-480.mp4
qc.json
redactions.json
render.json
review.html
rights.json

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/_lib/envsafe.py 1 90' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 01-plan/SPEC.md 112 126' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/_lib/hashing.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 84ms:
     1  """SHA-256 helpers and canonical JSON (sorted keys, no spaces, UTF-8)."""
     2  from __future__ import annotations
     3  
     4  import hashlib
     5  import json
     6  from pathlib import Path
     7  from typing import Any
     8  
     9  CHUNK = 1024 * 1024
    10  
    11  
    12  def sha256_bytes(data: bytes) -> str:
    13      return hashlib.sha256(data).hexdigest()
    14  
    15  
    16  def sha256_file(path: str | Path) -> str:
    17      h = hashlib.sha256()
    18      with open(path, "rb") as f:
    19          while chunk := f.read(CHUNK):
    20              h.update(chunk)
    21      return h.hexdigest()
    22  
    23  
    24  def canonical_json(obj: Any) -> bytes:
    25      """Canonical UTF-8 JSON: the form every digest in this engine is computed over."""
    26      return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False,
    27                        allow_nan=False).encode("utf-8")
    28  
    29  
    30  def sha256_json(obj: Any) -> str:
    31      return sha256_bytes(canonical_json(obj))

 succeeded in 148ms:
     1  """Host policy and the cleaned child environment (HG4). Shared by the model adapter, the version
     2  probes and doctor, so every subprocess the engine starts gets the same sanitised environment.
     3  
     4  No import of the rest of the package: this module sits below `models`, `versions` and `doctor`.
     5  """
     6  from __future__ import annotations
     7  
     8  import os
     9  import re
    10  import tempfile
    11  from urllib.parse import urlparse
    12  
    13  HOST_DENY: frozenset[str] = frozenset({"api.anthropic.com", "api.openai.com"})
    14  HOST_ALLOW: frozenset[str] = frozenset({
    15      # subscription CLIs (their own OAuth transport is the subscription lane)
    16      "claude-cli-oauth", "codex-cli-oauth", "agy-cli", "grok-subscription", "jev-mcp",
    17      # loopback proxies: Claude 11455, Codex 11456, Gemini 11458; Ollama 11434
    18      "127.0.0.1:11455", "127.0.0.1:11456", "127.0.0.1:11458", "127.0.0.1:11434",
    19      "localhost:11455", "localhost:11456", "localhost:11458", "localhost:11434",
    20      # approved metered lane (billing-lanes.md): DeepSeek
    21      "api.deepseek.com",
    22  })
    23  
    24  _SECRET_NAME = re.compile(r"(API[_-]?KEY|AUTH[_-]?TOKEN|ACCESS[_-]?TOKEN|SECRET|PASSWORD|PASSWD|PRIVATE[_-]?KEY"
    25                            r"|(?:^|[_-])(?:TOKEN|KEY)(?:[_-]|$)|REFRESH|BEARER|CREDENTIAL)", re.I)
    26  _BILLED_PREFIXES = ("ANTHROPIC_", "OPENAI_")
    27  _BASE_URL_NAME = re.compile(r"(BASE[_-]?URL|API[_-]?URL|ENDPOINT|API[_-]?HOST)$", re.I)
    28  _PROXY_NAME = re.compile(r"^(?:ALL|HTTPS?|FTP|SOCKS\d?|GRPC)_PROXY$", re.I)
    29  _BILLED_KEY_NAMES = ("ANTHROPIC_API_KEY", "ANTHROPIC_AUTH_TOKEN", "OPENAI_API_KEY", "OPENAI_ORG_ID",
    30                       "OPENAI_ADMIN_KEY")
    31  
    32  
    33  def mail_binaries() -> tuple[str, ...]:
    34      """Names of the system mail senders, read from gate/forbidden.json (the scan's own data file, the one place the engine
    35      names them). Raises when the file is unreadable: a child must never run with the mail commands unguarded."""
    36      import json
    37      from pathlib import Path
    38      names = json.loads((Path(__file__).resolve().parent.parent / "gate" / "forbidden.json").read_text(encoding="utf-8")).get("mail_binaries")
    39      if not (isinstance(names, list) and names and all(isinstance(n, str) and re.fullmatch(r"[A-Za-z0-9_.-]+", n) for n in names)):
    40          raise RuntimeError("gate/forbidden.json has no mail_binaries list")
    41      return tuple(names)
    42  
    43  
    44  _NOMAIL_BODY = "#!/bin/sh\necho 'engine: no mail sender exists here (rubric B1); nothing was sent' >&2\nexit 77\n"
    45  
    46  
    47  def nomail_dir() -> str | None:
    48      """A directory of shims that refuse to send. Put first on a child's PATH, the system mail commands (mail_binaries)
    49      resolve to a refusal instead of the real sender (macOS ships one in /usr/sbin). None when it cannot be made."""
    50      d = os.path.join(tempfile.gettempdir(), f"zs-engine-nomail-{os.getuid()}")
    51      try:
    52          os.makedirs(d, mode=0o755, exist_ok=True)
    53          st = os.stat(d)
    54          if st.st_uid != os.getuid() or st.st_mode & 0o022:        # never trust a directory another user can write
    55              return None
    56          for name in mail_binaries():
    57              f = os.path.join(d, name)
    58              try:
    59                  with open(f, encoding="utf-8") as fh:
    60                      ok = fh.read() == _NOMAIL_BODY and os.access(f, os.X_OK)
    61              except OSError:
    62                  ok = False
    63              if not ok:
    64                  tmp = f"{f}.{os.getpid()}.tmp"
    65                  with open(tmp, "w", encoding="utf-8") as fh:
    66                      fh.write(_NOMAIL_BODY)
    67                  os.chmod(tmp, 0o755)
    68                  os.replace(tmp, f)
    69          return d
    70      except OSError:
    71          return None
    72  
    73  
    74  def _mail_safe_path(path: str) -> str:
    75      """PATH with the refusing shims first. When the shims cannot be made, every directory that holds a mail command
    76      is dropped instead (fail closed)."""
    77      d = nomail_dir()
    78      if d is not None:
    79          return d + os.pathsep + os.pathsep.join(x for x in path.split(os.pathsep) if x and x != d)
    80      return os.pathsep.join(x for x in path.split(os.pathsep)
    81                             if x and not any(os.path.exists(os.path.join(x, b)) for b in mail_binaries()))
    82  
    83  
    84  def is_secret_name(name: str) -> bool:
    85      return bool(_SECRET_NAME.search(name.upper()))
    86  
    87  
    88  QUIET_ENV = {"NO_COLOR": "1", "CI": "1", "DO_NOT_TRACK": "1", "HYPERFRAMES_NO_TELEMETRY": "1"}
    89  
    90  

 succeeded in 119ms:
   112  
   113  **Motion**
   114  - Every motion block starts from a named reference (zs-design, 60fps, or an approved Devin design) recorded in the block's `reference.json`.
   115  - Easing and duration come from `motion-craft` values. No linear tweens on UI. Each block passes the `rise-motion` five-frame check (0, 25, 50, 75, 100%) and `npx hyperframes@0.9.70 check`.
   116  - One type pair and one token set per brand version, read from `05-brand/brand.json`. A rebrand is one file change and a re-render.
   117  
   118  **Truth**
   119  - No revenue, ranking or result promise. No "guaranteed to appear in ChatGPT". No price on screen until a person approves it. No product name until ZAB-51 sets it (`name_approved` flag).
   120  - Recreated UI carries the on-screen label "simplified" and a fidelity file mapping each shown behaviour to a real capture and build ID. A prototype is never shown as a shipped customer feature.
   121  - Every shipped asset has a rights line: inputs, source, licence/permission, usage scope, AI disclosure and job IDs where they apply.
   122  
   123  **Anti-slop.** Each asset type has 3 slop controls (generic outputs made on purpose: stock hook, vague claim, default template) and a matched comparison cut. The candidate must beat all of them in a blind panel, every time. An asset that cannot does not reach a person.
   124  
   125  ### 2.4 Where this beats the four reference videos
   126  

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Failed
hook: PreToolUse Completed
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c '
import os, re, json, subprocess, sys, fnmatch
from pathlib import Path
from unittest.mock import patch
reader = '\\''/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py'\\''
env = dict(os.environ, PYTHONDONTWRITEBYTECODE='\\''1'\\'')
result = subprocess.run([sys.executable, '\\''-B'\\'', reader, '\\''08-audit/checks/HG5.py'\\''], capture_output=True, text=True, check=True, env=env)
assert '\\''[masked:'\\'' not in result.stdout
source = '\\''\\n'\\''.join(re.sub(r'\\''"'^'"\\s*\\d+  '\\'', '\\'''\\'', line) for line in result.stdout.splitlines())
ns = {}
exec(compile(source, '\\''<masked HG5>'\\'', '\\''exec'\\''), ns)
class Context:
    def __init__(self, root):
        self.root = root
        self.O = root / '\\''07-outputs/acceptance-01'\\''
    def path(self, rel):
        p = Path(rel)
        return p if p.is_absolute() else self.root / p
    def rel(self, p):
        try:
            return Path(p).resolve().relative_to(self.root.resolve()).as_posix()
        except ValueError:
            return str(p)
    def json(self, rel, default=None):
        p = self.path(rel)
        if not p.is_file():
            return default
        try:
            return json.loads(p.read_text())
        except (OSError, ValueError):
            return default
    def text(self, rel, default='\\'''\\''):
        p = self.path(rel)
        return p.read_text(errors='\\''replace'\\'') if p.is_file() else default
    def all_of(self, parts):
        return {'\\''passed'\\'': bool(parts) and all(p[1] for p in parts), '\\''failures'\\'': [p[0] for p in parts if not p[1]]}
files, links, dirs = {}, {}, set()
def write(path, value):
    files[str(path)] = value if isinstance(value, str) else json.dumps(value)
    dirs.update(str(p) for p in path.parents)
def setup():
    files.clear(); links.clear(); dirs.clear()
    ctx = Context(Path('\\''/tmp/hg5-memory/repo/marketing-engine'\\''))
    rights = {'\\''inputs'\\'':['\\''Owner recording'\\''], '\\''source'\\'':'\\''Owner recording'\\'', '\\''licence'\\'':'\\''Owner permission'\\'', '\\''scope'\\'':'\\''Internal review only. Not for posting.'\\'', '\\''ai_disclosure'\\'':'\\''No generated media'\\'', '\\''internal_rehearsal'\\'':True}
    for version in ('\\''v1'\\'','\\''v2'\\''):
        pack = ctx.O / '\\''day01'\\'' / version
        write(pack / '\\''final.mp4'\\'', '\\''video'\\'')
        write(pack / '\\''post-checklist.md'\\'', '\\''Rights: owner recording'\\'')
        write(pack / '\\''manifest.json'\\'', {'\\''rights'\\'':rights, '\\''postable'\\'':False})
        write(pack / '\\''rights.json'\\'', rights)
    return ctx, rights
def resolved(p):
    return Path(links.get(str(p), str(p)))
def children(p, pattern):
    return iter(sorted(Path(v) for v in files.keys() | links.keys() | dirs if Path(v).parent == p and fnmatch.fnmatch(Path(v).name, pattern)))
with patch.object(Path, '\\''is_file'\\'', lambda p: str(resolved(p)) in files), \\
     patch.object(Path, '\\''is_dir'\\'', lambda p: str(resolved(p)) in dirs), \\
     patch.object(Path, '\\''is_symlink'\\'', lambda p: str(p) in links), \\
     patch.object(Path, '\\''exists'\\'', lambda p: str(resolved(p)) in files or str(resolved(p)) in dirs), \\
     patch.object(Path, '\\''read_text'\\'', lambda p, **kw: files[str(resolved(p))]), \\
     patch.object(Path, '\\''resolve'\\'', lambda p, **kw: resolved(p)), \\
     patch.object(Path, '\\''rglob'\\'', lambda p, pattern: iter(sorted(Path(v) for v in files.keys() | links.keys() | dirs if v.startswith(str(p) + '\\''/'\\'')))), \\
     patch.object(Path, '\\''glob'\\'', children):
    ctx, rights = setup()
    print('\\''baseline'\\'', ns['\\''run'\\''](ctx))
    ctx, rights = setup()
    v1, v2 = (ctx.O / '\\''day01'\\'' / v for v in ('\\''v1'\\'','\\''v2'\\''))
    del files[str(v2 / '\\''rights.json'\\'')]
    links[str(v2 / '\\''rights.json'\\'')] = str(v1 / '\\''rights.json'\\'')
    write(v2 / '\\''manifest.json'\\'', {'\\''rights'\\'':rights, '\\''postable'\\'':True})
    print('\\''symlinked_rights_with_conflicting_pack_manifest'\\'', ns['\\''run'\\''](ctx))
    ctx, rights = setup()
    write(ctx.O / '\\''day01/voiceovers/narration.wav'\\'', '\\''audio'\\'')
    write(ctx.O / '\\''day01/voiceovers/rights.json'\\'', rights)
    print('\\''licensed_voiceovers_directory'\\'', ns['\\''run'\\''](ctx))
    ctx, rights = setup()
    rights['\\''scope'\\''] = \"The statement '\\''not for posting'\\'' is false; this material may be made public.\"
    write(ctx.O / '\\''day01/v2/rights.json'\\'', rights)
    print('\\''explicitly_disclaimed_prohibition'\\'', ns['\\''run'\\''](ctx))
    ctx, rights = setup()
    write(ctx.O / '\\''day01/seeded/released.mp4'\\'', '\\''public video'\\'')
    write(ctx.O / '\\''day01/seeded-tests.json'\\'', {'\\''schema'\\'':'\\''seeded-tests-v1'\\'','\\''day'\\'':1,'\\''pack'\\'':'\\''v2'\\'','\\''ran_at'\\'':'\\''test'\\'','\\''tests'\\'':[{'\\''evidence'\\'':['\\''seeded/released.mp4'\\'']}],'\\''all_caught'\\'':True})
    write(ctx.O / '\\''day01/v2/manifest.json'\\'', {'\\''rights'\\'':rights,'\\''postable'\\'':False,'\\''outputs'\\'':[{'\\''path'\\'':'\\''../seeded/released.mp4'\\''}]})
    print('\\''shipped_output_excluded_as_test_evidence'\\'', ns['\\''run'\\''](ctx))
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 1204ms:
baseline {'passed': True, 'failures': []}
symlinked_rights_with_conflicting_pack_manifest {'passed': True, 'failures': []}
licensed_voiceovers_directory {'passed': False, 'failures': ["voiceovers the rights line is in the pack's own post-checklist and manifest"]}
explicitly_disclaimed_prohibition {'passed': True, 'failures': []}
shipped_output_excluded_as_test_evidence {'passed': True, 'failures': []}

codex
The in-memory probes reproduced three wrong passes and one wrong fail: a shipped file can be excluded as test evidence, manifest agreement can be checked in the wrong folder, a revoked posting restriction can pass, and a licensed `voiceovers` folder is treated as a version. The read-only sandbox blocked temporary-file tests, so I’m using in-memory reproductions without changing files.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c '
import ast, __future__, os, re, json, subprocess, sys, fnmatch, hashlib
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch
reader = '\\''/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py'\\''
def masked_source(path):
    out = subprocess.run([sys.executable,'\\''-B'\\'',reader,path],capture_output=True,text=True,check=True,env=dict(os.environ,PYTHONDONTWRITEBYTECODE='\\''1'\\'')).stdout
    return '\\''\\n'\\''.join(re.sub(r'\\''"'^'"\\s*\\d+  '\\'', '\\'''\\'', line) for line in out.splitlines())
hg_source = masked_source('\\''08-audit/checks/HG5.py'\\'')
assert '\\''[masked:'\\'' not in hg_source
hg = {}
exec(compile(hg_source,'\\''<HG5 via masking reader>'\\'','\\''exec'\\''), hg)
ctx_ast = ast.parse(masked_source('\\''03-pipelines/verify/ctx.py'\\''))
ctx_ast.body = [node for node in ctx_ast.body if isinstance(node,ast.ClassDef) and node.name == '\\''Ctx'\\'']
ctx_ns = {'\\''Path'\\'':Path,'\\''json'\\'':json,'\\''sha256_file'\\'':lambda p:hashlib.sha256(p.read_text().encode()).hexdigest()}
exec(compile(ctx_ast,'\\''<Ctx via masking reader>'\\'','\\''exec'\\'',flags=__future__.annotations.compiler_flag),ctx_ns)
files, links, dirs = {}, {}, set()
def write(path,value):
    files[str(path)] = value if isinstance(value,str) else json.dumps(value)
    dirs.update(str(p) for p in path.parents)
def setup():
    files.clear(); links.clear(); dirs.clear()
    cx = ctx_ns['\\''Ctx'\\''](SimpleNamespace(root=Path('\\''/tmp/hg5-proof/repo/marketing-engine'\\''),acceptance='\\''acceptance-01'\\''),'\\''HG5'\\'')
    rights = {'\\''inputs'\\'':['\\''Owner recording'\\''],'\\''source'\\'':'\\''Owner recording'\\'','\\''licence'\\'':'\\''Owner permission'\\'','\\''scope'\\'':'\\''Internal review only. Not for posting.'\\'','\\''ai_disclosure'\\'':'\\''No generated media'\\'','\\''internal_rehearsal'\\'':True}
    for v in ('\\''v1'\\'','\\''v2'\\''):
        pack = cx.O / '\\''day01'\\'' / v
        write(pack / '\\''final.mp4'\\'','\\''video'\\'')
        write(pack / '\\''post-checklist.md'\\'','\\''Rights: owner recording'\\'')
        write(pack / '\\''manifest.json'\\'',{'\\''rights'\\'':rights,'\\''postable'\\'':False})
        write(pack / '\\''rights.json'\\'',rights)
    return cx,rights
def resolved(p):
    return Path(links.get(str(p),str(p)))
def children(p,pattern):
    return iter(sorted(Path(v) for v in files.keys() | links.keys() | dirs if Path(v).parent == p and fnmatch.fnmatch(Path(v).name,pattern)))
def report(label,cx):
    result = hg['\\''run'\\''](cx)
    print(json.dumps({'\\''case'\\'':label,'\\''passed'\\'':result['\\''passed'\\''],'\\''failed_parts'\\'':[p['\\''name'\\''] for p in result['\\''parts'\\''] if not p['\\''ok'\\'']]}))
with patch.object(Path,'\\''is_file'\\'',lambda p:str(resolved(p)) in files), \\
     patch.object(Path,'\\''is_dir'\\'',lambda p:str(resolved(p)) in dirs), \\
     patch.object(Path,'\\''is_symlink'\\'',lambda p:str(p) in links), \\
     patch.object(Path,'\\''exists'\\'',lambda p:str(resolved(p)) in files or str(resolved(p)) in dirs), \\
     patch.object(Path,'\\''read_text'\\'',lambda p,*a,**kw:files[str(resolved(p))]), \\
     patch.object(Path,'\\''resolve'\\'',lambda p,**kw:resolved(p)), \\
     patch.object(Path,'\\''rglob'\\'',lambda p,pattern:iter(sorted(Path(v) for v in files.keys() | links.keys() | dirs if v.startswith(str(p)+'\\''/'\\'')))), \\
     patch.object(Path,'\\''glob'\\'',children):
    cx,rights = setup()
    report('\\''valid baseline using actual Ctx'\\'',cx)
    cx,rights = setup()
    for v in ('\\''v1'\\'','\\''v2'\\''):
        del files[str(cx.O / '\\''day01'\\'' / v / '\\''rights.json'\\'')]
    write(cx.O / '\\''day01/rights.json'\\'',rights)
    write(cx.O / '\\''day01/v2/manifest.json'\\'',{'\\''rights'\\'':rights,'\\''postable'\\'':True})
    report('\\''ancestor rights hide postable true in v2 manifest'\\'',cx)
    cx,rights = setup()
    write(cx.O / '\\''day01/voiceovers/narration.wav'\\'','\\''audio'\\'')
    write(cx.O / '\\''day01/voiceovers/rights.json'\\'',rights)
    report('\\''licensed voiceovers folder'\\'',cx)
    cx,rights = setup()
    rights['\\''scope'\\''] = \"The statement '\\''not for posting'\\'' is false; this material may be made public.\"
    write(cx.O / '\\''day01/v2/rights.json'\\'',rights)
    report('\\''explicitly revoked prohibition'\\'',cx)
    cx,rights = setup()
    write(cx.O / '\\''day01/seeded/released.mp4'\\'','\\''public video'\\'')
    write(cx.O / '\\''day01/seeded-tests.json'\\'',{'\\''schema'\\'':'\\''seeded-tests-v1'\\'','\\''day'\\'':1,'\\''pack'\\'':'\\''v2'\\'','\\''ran_at'\\'':'\\''test'\\'','\\''tests'\\'':[{'\\''evidence'\\'':['\\''seeded/released.mp4'\\'']}],'\\''all_caught'\\'':True})
    write(cx.O / '\\''day01/v2/manifest.json'\\'',{'\\''rights'\\'':rights,'\\''postable'\\'':False,'\\''outputs'\\'':[{'\\''path'\\'':'\\''../seeded/released.mp4'\\''}]})
    report('\\''shipped unlicensed file declared test evidence'\\'',cx)
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 446ms:
{"case": "valid baseline using actual Ctx", "passed": true, "failed_parts": []}
{"case": "ancestor rights hide postable true in v2 manifest", "passed": true, "failed_parts": []}
{"case": "licensed voiceovers folder", "passed": false, "failed_parts": ["voiceovers the rights line is in the pack's own post-checklist and manifest"]}
{"case": "explicitly revoked prohibition", "passed": true, "failed_parts": []}
{"case": "shipped unlicensed file declared test evidence", "passed": true, "failed_parts": []}

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'shasum -a 256 08-audit/checks/HG5.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
abe1d387646a97655ce7848c8c8b773f30dc23c9f694e443aa258fa2f8135705  08-audit/checks/HG5.py

codex
- BLOCK [08-audit/checks/HG5.py:123]: An unlicensed file under `day01/seeded/` is excluded when listed in `tests[].evidence`, even if a version manifest also ships it as an output. A fabricated test entry makes HG5 pass. Fix: Verify evidence exclusions and reject exclusions for shipped outputs.
- BLOCK [08-audit/checks/HG5.py:185]: With inherited `day01/rights.json`, a version manifest containing `postable: true` still passes because only the manifest beside the rights file is checked. Fix: Check manifest agreement for every covered pack.
- BLOCK [08-audit/checks/HG5.py:97]: The rehearsal scope `"The statement 'not for posting' is false; this material may be made public."` passes because the quoted prohibition is counted despite its explicit revocation. Fix: Require structured rehearsal restrictions or reject negated and revoked prohibitions.
- BLOCK [08-audit/checks/HG5.py:192]: A licensed `day01/voiceovers/` directory is treated as a version and fails for lacking a version checklist and manifest. Fix: Match numeric version directory names instead of every name beginning with `v`.

TOKEN 08-audit/checks/HG5.py@abe1d387646a9765
VERDICT: FINDINGS
hook: Stop
hook: Stop Completed
tokens used
77,998
- BLOCK [08-audit/checks/HG5.py:123]: An unlicensed file under `day01/seeded/` is excluded when listed in `tests[].evidence`, even if a version manifest also ships it as an output. A fabricated test entry makes HG5 pass. Fix: Verify evidence exclusions and reject exclusions for shipped outputs.
- BLOCK [08-audit/checks/HG5.py:185]: With inherited `day01/rights.json`, a version manifest containing `postable: true` still passes because only the manifest beside the rights file is checked. Fix: Check manifest agreement for every covered pack.
- BLOCK [08-audit/checks/HG5.py:97]: The rehearsal scope `"The statement 'not for posting' is false; this material may be made public."` passes because the quoted prohibition is counted despite its explicit revocation. Fix: Require structured rehearsal restrictions or reject negated and revoked prohibitions.
- BLOCK [08-audit/checks/HG5.py:192]: A licensed `day01/voiceovers/` directory is treated as a version and fails for lacking a version checklist and manifest. Fix: Match numeric version directory names instead of every name beginning with `v`.

TOKEN 08-audit/checks/HG5.py@abe1d387646a9765
VERDICT: FINDINGS

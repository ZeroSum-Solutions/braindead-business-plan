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
session id: 01a1f88a-b633-7012-be88-ae7e76130d6d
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
I’ll check HG5 against the rubric and framework using the masking reader, confirm any defects against the code, and hash the file.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /Users/zero-suminc./.codex/plugins/cache/openai-curated-remote/superpowers/7.0.1/skills/using-superpowers/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 235ms:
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

codex
I’m using the review guidelines to check for scoring errors and exclude limitations already tracked for HG5.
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
/bin/zsh -lc 'ls -la AGENTS.md ../AGENTS.md ../../AGENTS.md BRIEF.md ../BRIEF.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 0ms:
ls: ../../AGENTS.md: No such file or directory
ls: AGENTS.md: No such file or directory
ls: BRIEF.md: No such file or directory
-rw-r--r--@ 1 zero-suminc.  staff   3240 Nov 19 02:25 ../AGENTS.md
-rw-r--r--@ 1 zero-suminc.  staff  10114 Nov 19 02:25 ../BRIEF.md

exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG5|hard.gate|Hard.gate' 01-plan/RUBRIC.md 08-audit/findings.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /Users/zero-suminc./.codex/skills/karpathy-guidelines/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG5.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 120ms:
01-plan/RUBRIC.md:3:100 points. **Pass mark 98.** Nine hard gates must also be green. No open BLOCK finding.
01-plan/RUBRIC.md:20:## Hard gates (pass or the whole run fails, whatever the points)
01-plan/RUBRIC.md:28:| HG5 | Rights line on every shipped asset | Every file in `O/` that a person could post has a `rights.json` with inputs, source, licence, scope and AI disclosure. | `A/checks/HG5.json` | CMD |
08-audit/findings.jsonl:337:{"file":"08-audit/checks/D1.py","finding_ids":["R052"],"fix":"Manifest must name role source-footage inputs; ffprobe must find a video stream in each and each must re-hash. The 3-minute minimum belongs to HG5, not the D1 row.","id":"P13-D1-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md","status":"fixed","title":"original footage not proven","verdict
08-audit/findings.jsonl:464:{"file":"08-audit/checks/HG5.py","finding_ids":["R134","R690"],"fix":"The scan now also covers .eml, .html/.htm, .jsonld, .xml, .txt, .vtt and .srt anywhere under O (only the per-version review.html and the top-level planning calendar.html are internal). The run covers 237 files, all with a rights.json.","id":"P13-HGb-5.1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transc
08-audit/findings.jsonl:465:{"file":"08-audit/checks/HG5.py","finding_ids":["R513","R135"],"fix":"An evidence path is excluded only when it resolves inside 07-outputs/acceptance-01/day01/seeded/ with no '..'. Any other declared path (for example v1/final-9x16.mp4) stays in the rights scan.","id":"P13-HGb-5.2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md; 08-audit/chec
08-audit/findings.jsonl:466:{"file":"08-audit/checks/HG5.py","finding_ids":["R339","R136","R700"],"fix":"inputs must be a non-empty list of non-blank strings, and the other fields must be non-blank strings. A path must exist exactly; a glob runs only when the input itself writes '*'; '..' is refused; BRIEF.md is now checked. The lookup in the enclosing repo stays, because sell/, research/ and BRIEF.md really live one level a
08-audit/findings.jsonl:467:{"file":"08-audit/checks/HG5.py","finding_ids":["R338","R696"],"fix":"The regex is now grouped (not ... post/publish, a whole-word 'internal' or 'never posted'). A scope that also says it may be posted (approved/ready/cleared to post, post to the grid/feed/...) fails. A manifest with no postable key is still accepted: the aeo, email, product and learning manifests have no such key, and the rubric 
08-audit/findings.jsonl:468:{"file":"08-audit/checks/HG5.py","finding_ids":["R521","R701","R342"],"fix":"The check now requires v1 and v2 and loops over daylib.versions(ctx). A negated 'no Higgsfield' no longer triggers the job-ID rule. R342's eml and seeded points are fixed in 5.1 and 5.2. Comparing manifest.rights to rights.json is not asked by HG5.","id":"P13-HGb-5.5","package":"P13","severity":"BLOCK","source":"08-audit/
08-audit/findings.jsonl:607:{"file":"03-pipelines/verify/runner.py","finding_ids":["R752"],"fix":"run_all already rebuilds with findings.compile_findings(root) from the review files; a missing or incomplete package review makes hard gate HG9 red (HG9.py review-completeness part), which fails the run.","id":"P13-B2-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-b.md","statu
08-audit/findings.jsonl:628:{"file":"08-audit/checks/HG5.py","fix":"HG5 counts .md as postable; it now fails honestly on 07-outputs/acceptance-01/week (no rights.json).","id":"P13S-B11","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Rights inventory excludes Markdown","verdict":"Real"}

 succeeded in 97ms:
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

 succeeded in 92ms:
     1  """HG5: a rights line on every shipped asset. Walks every file under 07-outputs/acceptance-01 that a person could post (media, PDFs, AEO pages, email drafts and Markdown scripts and captions)
     2  and finds the nearest rights.json at or above its folder. Each rights.json must carry inputs, source, licence, scope and an AI disclosure,
     3  inputs that name repo paths must exist, generated clips must name their job IDs, and an internal rehearsal must say it is not for posting
     4  and match its manifest's postable flag. Files the pack declares as test evidence (seeded-tests.json) are excluded and counted."""
     5  import re
     6  from pathlib import Path
     7  
     8  from verify import daylib
     9  
    10  O = "07-outputs/acceptance-01"
    11  MEDIA = {".mp4", ".mov", ".webm", ".mkv", ".m4v", ".avi", ".mpeg", ".mpg", ".ogv",
    12           ".m4a", ".mp3", ".wav", ".aac", ".flac", ".ogg", ".oga", ".opus", ".aiff",
    13           ".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", ".avif", ".heic", ".heif", ".bmp", ".tif", ".tiff",
    14           ".pdf", ".docx", ".pptx", ".xlsx", ".zip"}
    15  # text a person could post or send: email drafts, web pages and their structured data and feeds, caption files
    16  POST_TEXT = {".eml", ".html", ".htm", ".xhtml", ".json", ".jsonld", ".xml", ".txt", ".vtt", ".srt", ".md", ".markdown", ".csv", ".tsv", ".rtf"}
    17  INTERNAL_DATA = {".jsonl", ".fp"}  # ledgers and pipeline fingerprints
    18  # Exact internal report paths, schema markers and complete top-level fields.
    19  INTERNAL_JSON = {
    20      "manifest.json": ("review-manifest-v1", "schema acceptance base phase o_digest file_count files evidence note"),
    21      "calendar.json": ("calendar-v1.0.0", "version built_for first_day last_day go_live soft_launch target_hours_per_week rows weeks"),
    22      "day01/approval-demo.json": ("approval-demo-v1", "schema day store v1_digest v2_digest digests_differ steps changed_fields v1_approval_allows_v1 v1_approval_fails_on_v2 tick_steps tick_follows_ledger_only note"),
    23      "day01/human-open.json": ("human-open-v1", "schema day packs items note"),
    24      "day01/recovery-test.json": ("recovery-test-v1", "schema day version ok after_kill replay edl_replay"),
    25      "day01/seeded-tests.json": ("seeded-tests-v1", "schema day pack ran_at tests all_caught"),
    26      **{f"day01/change-request-v{v}.json": ("change-request-v1", "schema from_version to_version note resolved wall_s limit_s within_limit v1_unchanged v1_manifest_sha256 v2_manifest_sha256") for v in (2, 3)},
    27  }
    28  # internal review pages that are never posted (the per-version review page and the top-level planning calendar)
    29  INTERNAL_FILES = {"review.html", "calendar.html", "day01/v1/review.html", "day01/v2/review.html", "day01/v3/review.html", "day01/.lock"}
    30  # seeded test fixtures live only in this folder; an evidence path anywhere else is not excluded
    31  SEEDED = "07-outputs/acceptance-01/day01/seeded/"
    32  FIELDS = ("inputs", "source", "licence", "scope", "ai_disclosure")
    33  ACTION = r"(?:post(?:ed|ing|able|s)?|publish(?:ed|ing|able)?|publication|upload(?:ed|ing|s)?|shar(?:e|ed|ing)|releas(?:e|ed|ing)|send(?:ing)?|sent|distribution)"
    34  PERMISSION = r"(?:approved|ready|cleared|ok|okay|fine|free|allowed|permitted|authori[sz]ed)"
    35  PROHIBITION = re.compile(
    36      rf"\b(?:not\s+(?:(?:yet\s+)?{PERMISSION}\s+(?:to|for)\s+|for\s+|to\s+)?|never\s+|no\s+(?:permission\s+to\s+)?|"
    37      rf"(?:do|may|can|must|should|will|shall|could|would)\s+not\s+|cannot\s+)(?:be\s+)?(?:public(?:ly)?\s+)?{ACTION}\b"
    38      rf"(?:\s*(?:,|and|or|/)\s*(?:public(?:ly)?\s+)?{ACTION}\b)*(?!\s+(?:restrictions?|prohibitions?|bans?|limits?)\b)|"
    39      rf"\b{ACTION}\s+(?:(?:is|are)\s+)?(?:not\s+{PERMISSION}|prohibited|forbidden|banned)\b", re.I)
    40  USAGE_RESTRICTION = re.compile(
    41      r"\b(?:no|not\s+for)\s+(?:commercial\s+use|resale|modifications?)\b"
    42      r"(?:\s+(?:(?:is|are)\s+)?(?:allowed|permitted))?(?=\s*(?:[.;,]|$|\band\b))", re.I)
    43  INTERNAL_PERMISSION = re.compile(
    44      rf"\b{PERMISSION}\s+for\s+internal[ -]+(?:review|use|rehearsal)(?:[ -]+only)?(?=\s*(?:[.;]|$))", re.I)
    45  HIGGSFIELD_UNUSED = re.compile(
    46      r"(?:no\s+higgsfield(?:\s+(?:media|generation|assets?|footage|clips?|images?|videos?))?"
    47      r"(?:\s+(?:(?:was|were)\s+)?used)?|higgsfield\s+(?:(?:was|is)\s+)?(?:not|never)\s+used|"
    48      r"higgsfield\s+(?:has|had)\s+(?:not|never)\s+been\s+used|"
    49      r"(?:(?:we|i)\s+)?(?:did|do)\s+not\s+use\s+higgsfield)"
    50      r"(?:\s+(?:for|in)\s+(?:this|the)\s+(?:asset|pack|rehearsal|project))?", re.I)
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
    89      rest, prohibitions = PROHIBITION.subn(" ", scope)
    90      internal_only = re.search(r"\binternal(?:[ -]+(?:review|use|rehearsal))?[ -]+only\b|\bonly for internal\b", scope)
    91      rest = re.sub(r"\bbefore any public post\b", " ", rest)
    92      rest = USAGE_RESTRICTION.sub(" ", rest)
    93      rest = INTERNAL_PERMISSION.sub(" ", rest)
    94      # Unclassified publication clauses and leftover negation do not establish a prohibition.
    95      return bool(prohibitions or internal_only) and not re.search(
    96          rf"\b(?:{ACTION}|{PERMISSION}|not|never|no|without|except|unless)\b", rest)
    97  
    98  
    99  def run(ctx):
   100      parts = []
   101      base = ctx.path(O)
   102      ev = set()
   103      st = ctx.json(f"{O}/day01/seeded-tests.json", {}) or {}
   104      for t in st.get("tests", []):
   105          for e in t.get("evidence") or []:
   106              pe = f"{O}/day01/{e}"
   107              if isinstance(e, str) and pe.startswith(SEEDED) and ".." not in e:
   108                  ev.add(pe)
   109      files, unclassified = [], []
   110      directory_links = [O] if base.is_symlink() else []
   111      for p in sorted(base.rglob("*")):
   112          if p.is_symlink() and p.is_dir():
   113              directory_links.append(p.relative_to(ctx.root).as_posix())
   114              continue
   115          if not p.is_file() or p.name == ".DS_Store":
   116              continue
   117          rel = ctx.rel(p)
   118          relb = p.relative_to(base)
   119          if relb.as_posix() in INTERNAL_FILES or rel in ev:
   120              continue
   121          if p.suffix.lower() == ".json" and not p.is_symlink() and internal_json(ctx, relb.as_posix(), rel):
   122              continue
   123          if p.suffix.lower() in MEDIA | POST_TEXT:
   124              files.append((p, rel))
   125          elif p.suffix.lower() not in INTERNAL_DATA:
   126              unclassified.append(rel)
   127      excluded = [r for r in ev if ctx.path(r).is_file()]
   128      parts.append(("no directory symlinks hide deliverables", not directory_links, f"directory symlinks {directory_links[:4]}"))
   129      parts.append(("every deliverable has a classified format", not unclassified, f"unclassified {unclassified[:4]}"))
   130      rights_by_dir = {}
   131      uncovered = []
   132      for p, rel in files:
   133          d = p.parent
   134          found = None
   135          while True:
   136              rj = d / "rights.json"
   137              if rj.is_file():
   138                  found = ctx.rel(rj)
   139                  break
   140              if d == base or base not in d.parents:
   141                  break
   142              d = d.parent
   143          if found:
   144              rights_by_dir.setdefault(found, []).append(rel)
   145          else:
   146              uncovered.append(rel)
   147      parts.append(("every postable file under 07-outputs/acceptance-01 has a rights.json at or above its folder", bool(files) and not uncovered,
   148                    f"{len(files)} postable files under {len(rights_by_dir)} rights files; {len(excluded)} declared test evidence; uncovered {uncovered[:4]}"))
   149      bad, internal_bad, missing_in, job_bad = [], [], [], []
   150      for rj, covered in sorted(rights_by_dir.items()):
   151          r = ctx.json(rj, {}) or {}
   152          ins = r.get("inputs")
   153          empty = [k for k in FIELDS if k != "inputs" and not (isinstance(r.get(k), str) and r.get(k).strip())]
   154          if not (isinstance(ins, list) and ins and all(isinstance(i, str) and i.strip() for i in ins)):
   155              empty.insert(0, "inputs")
   156          if empty:
   157              bad.append(f"{rj}: empty or malformed {empty}")
   158          for i in ins if isinstance(ins, list) else []:
   159              if not isinstance(i, str):
   160                  continue
   161              pth = input_path(i)
   162              if re.match(r"^[a-z][a-z0-9+.-]*://", pth, re.I) or not ("/" in pth or Path(pth).suffix):
   163                  continue
   164              if Path(pth).is_absolute() or ".." in Path(pth).parts:
   165                  missing_in.append(f"{rj}: {pth} (absolute path or parent segment)")
   166                  continue
   167              # Inputs may be relative to the engine or its containing repository.
   168              bases = (Path(ctx.root), Path(ctx.root).parent)
   169              hit = any((b / pth).exists() for b in bases)
   170              if not hit and any(c in pth for c in "*?["):
   171                  hit = any(any(p.exists() for p in b.glob(pth)) for b in bases)
   172              if not hit:
   173                  missing_in.append(f"{rj}: {pth}")
   174          if higgsfield_used(r) and not r.get("job_ids"):
   175              job_bad.append(rj)
   176          if r.get("internal_rehearsal"):
   177              sc = str(r.get("scope", ""))
   178              if not rehearsal_scope(sc):
   179                  internal_bad.append(f"{rj}: scope does not say not for posting, or also says it may be posted")
   180              man = ctx.json(rj.replace("rights.json", "manifest.json"), {}) or {}
   181              if "postable" in man and man["postable"] is not False:
   182                  internal_bad.append(f"{rj}: rehearsal but manifest postable is {man['postable']}")
   183      parts.append(("each rights.json has inputs, source, licence, scope and AI disclosure, all non-empty", not bad, "; ".join(bad[:3])))
   184      parts.append(("every repo path named in a rights.json input exists", not missing_in, "; ".join(missing_in[:3])))
   185      parts.append(("a rights line that records Higgsfield use names its job IDs", not job_bad, "; ".join(job_bad)))
   186      parts.append(("every rehearsal rights.json says it is not for posting, and its manifest agrees (postable false)", not internal_bad, "; ".join(internal_bad[:3])))
   187      vs = daylib.versions(ctx)
   188      parts.append(("Day 1 has at least v1 and v2", "v1" in vs and "v2" in vs, f"versions {vs}"))
   189      for v in vs:
   190          r = ctx.json(f"{O}/day01/{v}/rights.json", {}) or {}
   191          man = ctx.json(f"{O}/day01/{v}/manifest.json", {}) or {}
   192          parts.append((f"{v} the rights line is in the pack's own post-checklist and manifest", "Rights:" in ctx.text(f"{O}/day01/{v}/post-checklist.md") and bool(man.get("rights")),
   193                        f"manifest rights {str(man.get('rights'))[:40]}"))
   194      return ctx.all_of(parts)

hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'case "$(git config --get remote.origin.url)" in *github.com*ZeroSum-Solutions/zs-agent-business*) echo '"'Expected origin confirmed';; *) echo 'Origin mismatch';; esac" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 17ms:
Expected origin confirmed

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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/ctx.py 1 280' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/daylib.py 1 240' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 01-plan/RUBRIC.md 1 145' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py ../BRIEF.md 1 210' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/findings.jsonl 458 471' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py ../AGENTS.md 1 180' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 101ms:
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
   132      """State shared by every check of one run: the command cache, the file hash cache, the prefetch pool."""
   133  
   134      def __init__(self, root: Path, run_id: str, acceptance: str = ACCEPT):
   135          if not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,63}", str(acceptance)):
   136              raise ValueError(f"bad run name {acceptance!r}: lower-case letters, digits and dashes only")
   137          self.root = root
   138          self.run_id = run_id
   139          self.acceptance = acceptance              # the --run name: A and O are derived from it, not fixed to acceptance-01
   140          self._cmds: dict[tuple, Future] = {}
   141          self._lock = threading.Lock()
   142          self._shas: dict[tuple, str] = {}         # (path, inode, size, mtime_ns) -> sha256: a changed file is hashed again
   143          self.pool = ThreadPoolExecutor(max_workers=3, thread_name_prefix="verify-prefetch")
   144          self.results: dict[str, dict] = {}        # check id -> record, filled by the runner as checks finish
   145  
   146      def close(self) -> None:
   147          self.pool.shutdown(wait=False, cancel_futures=True)
   148  
   149  
   150  class Ctx:
   151      def __init__(self, shared: Shared, rid: str):
   152          self.shared = shared
   153          self.rid = rid
   154          self.root = shared.root
   155          self.O = self.root / "07-outputs" / shared.acceptance
   156          self.A = self.root / "08-audit" / shared.acceptance
   157          self.commands: list[dict] = []
   158          self.inputs: dict[str, str] = {}
   159          self.artefacts: list[str] = []
   160          self.notes: list[str] = []
   161          self.parse_errors: list[str] = []          # malformed evidence lines met by `jsonl`; `all_of` fails on any
   162          self._ran: set[tuple] = set()              # command keys this check already ran: a repeat runs again
   163          self.nocache = False                       # True: every command of this context runs fresh (a reproducibility pass)
   164  
   165      # ---- files -------------------------------------------------------------------------------------------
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
   216      def jsonl(self, rel: str | Path, *, strict: bool = True) -> list[dict]:
   217          """The JSON object rows of a JSONL file. A non-empty line that does not parse to an object is left out and, when
   218          `strict`, recorded in `parse_errors`, which fails the check in `all_of` (a torn or planted row cannot hide)."""
   219          out = []
   220          for n, ln in enumerate(self.text(rel).splitlines(), 1):
   221              ln = ln.strip()
   222              if not ln:
   223                  continue
   224              try:
   225                  row = json.loads(ln)
   226              except ValueError:
   227                  row = None
   228              if isinstance(row, dict):
   229                  out.append(row)
   230              elif strict:
   231                  self.parse_errors.append(f"{self.rel(self.path(rel))}:{n}: not a JSON object: {redact(ln[:60])}")
   232          return out
   233  
   234      def files(self, rel: str, pattern: str = "*") -> list[Path]:
   235          base = self.path(rel)
   236          return sorted(p for p in base.glob(pattern) if p.is_file()) if base.is_dir() else []
   237  
   238      def art(self, *rels: str | Path) -> None:
   239          for r in rels:
   240              s = self.rel(r)
   241              if s not in self.artefacts:
   242                  self.artefacts.append(s)
   243  
   244      # ---- commands ----------------------------------------------------------------------------------------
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
   273             cache: bool = True, async_: bool = False) -> Cmd:
   274          """Run `argv` (once per verify run when `cache`) and record it in this check's proof. The shared result serves a
   275          check's first call only: when the same check runs the same command again (after a planted change), it runs again."""
   276          key = (tuple(argv), str(cwd or ""), tuple(sorted((env or {}).items())))
   277          if cache and (key in self._ran or self.nocache):
   278              cache = False
   279          self._ran.add(key)
   280          if not cache:

 succeeded in 129ms:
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

 succeeded in 144ms:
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
   128  | K1 | 2 | The pilot runs from `/Users/zero-suminc./projects/tools/third-party/OpenMausBot` (Apache-2.0; pinned HEAD recorded) with: Ask approval, "Ask every time" for sends, analytics off, no Composio, tunnel, relay or Cloud, engines `claude` and `codex` only, no `ANTHROPIC_API_KEY` in the child environment, token caps, and an inert send target. Five receipts with command output: (a) a scheduled routine fires; (b) an approval card reaches a phone over a private route; (c) a send is refused without a card; (d) no billed `api.anthropic.com`/`api.openai.com` use and no billing key (subscription CLI traffic is allowed); (e) a token cap stops a runaway test. Whether auto-update can be turned off is recorded. If a check fails the pilot closes and the failure is named; that outcome with an honest receipt still passes K1 only if the failure is real and recorded, never hidden. Nothing in the engine depends on the pilot. | `A/openmausbot/receipts/`, `A/checks/K1.json` | CMD plus ASTRA |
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

 succeeded in 135ms:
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

 succeeded in 186ms:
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
   171                  f"{len(inputs)} inputs; roles hashed {sorted(r for r in roles if r)}; changed or outside the repo {drift}"))
   172      return out
   173  
   174  
   175  def human_tick_pending(ctx, what: str) -> list[str]:
   176      """The D6 private-content tick, re-verified through the gate ledger for the exact v1 final bytes (qc/tick.py
   177      verify_tick: registered request for this SHA-256, Slack card, current approval from an allowed person, audit row,
   178      clean cross-check and hash chain). A bare approvals.jsonl row does not clear it. Returns [] when the tick holds."""
   179      final = ctx.path(rel("v1", "final-9x16.mp4"))
   180      if not final.is_file():
   181          return [f"{what} (v1 final-9x16.mp4 is missing)"]
   182      try:
   183          from _lib.data import Store
   184          from gate import identity
   185          from qc.tick import verify_tick
   186          ctx.sha(final)
   187          res = verify_tick(final, Store(ctx.root), identity.load(ctx.root), rehearsal=False)
   188      except Exception as exc:  # noqa: BLE001 - an unreadable ledger is "not ticked"
   189          return [f"{what} (ledger not readable: {type(exc).__name__})"]
   190      return [] if res.get("ok") else [f"{what} (gate ledger: {'; '.join(res.get('reasons') or ['no approval'])[:200]})"]

 succeeded in 171ms:
   458  {"file":"08-audit/checks/HG4.py","finding_ids":["R130"],"fix":"Both run logs are parsed line by line, and any malformed or non-object line fails the part.","id":"P13-HG4-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGa.md","status":"fixed","title":"ctx.jsonl silently drops malformed rows","verdict":"Real"}
   459  {"file":"08-audit/checks/HG4.py","finding_ids":["R131","R673"],"fix":"Only destination-named fields (host(s), endpoint(s), url, base_url, endpoint_hosts, destination) are checked, case-folded, against the deny list. Error text is no longer matched.","id":"P13-HG4-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGa.md; 08-audit/checks/reviews/transcripts/audit-grok-HGa.md","status":"fixed","title":"The blob search is case-sensitive and matches diagnostic text","verdict":"Real"}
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
   471  {"file":"08-audit/checks/HG6.py","finding_ids":["R137","R328","R510"],"fix":"Five frames spread over each generated clip are now decoded from clip.mp4 into a temp folder with ffmpeg. A failed decode fails the part, and each frame gets a fresh person-and-UI Jev call. The recorded-frame part also fails a missing png_sha256.","id":"P13-HGb-6.3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGb.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md","status":"fixed","title":"Fresh Jev runs on saved PNGs, not on frames decoded from the clip","verdict":"Real"}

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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/daylib.py 1 48' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/findings.jsonl 464 468' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/ctx.py 1 260' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'ls 08-audit/checks 08-audit/gate-tests 03-pipelines/verify 03-pipelines/tests tests 07-outputs/acceptance-01/day01' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 0ms:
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
findings.py
index.py
runner.py
tests
vrubric.py

07-outputs/acceptance-01/day01:
approval-demo.json
change-request-v2.json
change-request-v3.json
human-open.json
recovery-test.json
seeded
seeded-tests.json
v1
v2
v3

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
ls: 03-pipelines/tests: No such file or directory
ls: tests: No such file or directory

 succeeded in 113ms:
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

 succeeded in 190ms:
   464  {"file":"08-audit/checks/HG5.py","finding_ids":["R134","R690"],"fix":"The scan now also covers .eml, .html/.htm, .jsonld, .xml, .txt, .vtt and .srt anywhere under O (only the per-version review.html and the top-level planning calendar.html are internal). The run covers 237 files, all with a rights.json.","id":"P13-HGb-5.1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Postable-file scan skips email, AEO and other text deliverables outside pages/","verdict":"Real"}
   465  {"file":"08-audit/checks/HG5.py","finding_ids":["R513","R135"],"fix":"An evidence path is excluded only when it resolves inside 07-outputs/acceptance-01/day01/seeded/ with no '..'. Any other declared path (for example v1/final-9x16.mp4) stays in the rights scan.","id":"P13-HGb-5.2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md; 08-audit/checks/reviews/transcripts/round1-HGb.md","status":"fixed","title":"Any path listed as evidence in seeded-tests.json skips the rights check","verdict":"Real"}
   466  {"file":"08-audit/checks/HG5.py","finding_ids":["R339","R136","R700"],"fix":"inputs must be a non-empty list of non-blank strings, and the other fields must be non-blank strings. A path must exist exactly; a glob runs only when the input itself writes '*'; '..' is refused; BRIEF.md is now checked. The lookup in the enclosing repo stays, because sell/, research/ and BRIEF.md really live one level above the engine root.","id":"P13-HGb-5.3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGb.md; 08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Input validation: prefix glob, non-list or blank fields, and BRIEF.md skipped","verdict":"Real"}
   467  {"file":"08-audit/checks/HG5.py","finding_ids":["R338","R696"],"fix":"The regex is now grouped (not ... post/publish, a whole-word 'internal' or 'never posted'). A scope that also says it may be posted (approved/ready/cleared to post, post to the grid/feed/...) fails. A manifest with no postable key is still accepted: the aeo, email, product and learning manifests have no such key, and the rubric does not ask for it, so requiring it would fail valid packs.","id":"P13-HGb-5.4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Rehearsal scope regex accepts any 'internal', even 'internal, approved to post'","verdict":"Real"}
   468  {"file":"08-audit/checks/HG5.py","finding_ids":["R521","R701","R342"],"fix":"The check now requires v1 and v2 and loops over daylib.versions(ctx). A negated 'no Higgsfield' no longer triggers the job-ID rule. R342's eml and seeded points are fixed in 5.1 and 5.2. Comparing manifest.rights to rights.json is not asked by HG5.","id":"P13-HGb-5.5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGb.md","status":"fixed","title":"Hardcoded v1-v3 loop fails a valid two-version pack","verdict":"Real"}

 succeeded in 270ms:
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
   132      """State shared by every check of one run: the command cache, the file hash cache, the prefetch pool."""
   133  
   134      def __init__(self, root: Path, run_id: str, acceptance: str = ACCEPT):
   135          if not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,63}", str(acceptance)):
   136              raise ValueError(f"bad run name {acceptance!r}: lower-case letters, digits and dashes only")
   137          self.root = root
   138          self.run_id = run_id
   139          self.acceptance = acceptance              # the --run name: A and O are derived from it, not fixed to acceptance-01
   140          self._cmds: dict[tuple, Future] = {}
   141          self._lock = threading.Lock()
   142          self._shas: dict[tuple, str] = {}         # (path, inode, size, mtime_ns) -> sha256: a changed file is hashed again
   143          self.pool = ThreadPoolExecutor(max_workers=3, thread_name_prefix="verify-prefetch")
   144          self.results: dict[str, dict] = {}        # check id -> record, filled by the runner as checks finish
   145  
   146      def close(self) -> None:
   147          self.pool.shutdown(wait=False, cancel_futures=True)
   148  
   149  
   150  class Ctx:
   151      def __init__(self, shared: Shared, rid: str):
   152          self.shared = shared
   153          self.rid = rid
   154          self.root = shared.root
   155          self.O = self.root / "07-outputs" / shared.acceptance
   156          self.A = self.root / "08-audit" / shared.acceptance
   157          self.commands: list[dict] = []
   158          self.inputs: dict[str, str] = {}
   159          self.artefacts: list[str] = []
   160          self.notes: list[str] = []
   161          self.parse_errors: list[str] = []          # malformed evidence lines met by `jsonl`; `all_of` fails on any
   162          self._ran: set[tuple] = set()              # command keys this check already ran: a repeat runs again
   163          self.nocache = False                       # True: every command of this context runs fresh (a reproducibility pass)
   164  
   165      # ---- files -------------------------------------------------------------------------------------------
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
   216      def jsonl(self, rel: str | Path, *, strict: bool = True) -> list[dict]:
   217          """The JSON object rows of a JSONL file. A non-empty line that does not parse to an object is left out and, when
   218          `strict`, recorded in `parse_errors`, which fails the check in `all_of` (a torn or planted row cannot hide)."""
   219          out = []
   220          for n, ln in enumerate(self.text(rel).splitlines(), 1):
   221              ln = ln.strip()
   222              if not ln:
   223                  continue
   224              try:
   225                  row = json.loads(ln)
   226              except ValueError:
   227                  row = None
   228              if isinstance(row, dict):
   229                  out.append(row)
   230              elif strict:
   231                  self.parse_errors.append(f"{self.rel(self.path(rel))}:{n}: not a JSON object: {redact(ln[:60])}")
   232          return out
   233  
   234      def files(self, rel: str, pattern: str = "*") -> list[Path]:
   235          base = self.path(rel)
   236          return sorted(p for p in base.glob(pattern) if p.is_file()) if base.is_dir() else []
   237  
   238      def art(self, *rels: str | Path) -> None:
   239          for r in rels:
   240              s = self.rel(r)
   241              if s not in self.artefacts:
   242                  self.artefacts.append(s)
   243  
   244      # ---- commands ----------------------------------------------------------------------------------------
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
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 07-outputs/acceptance-01/day01/v1/rights.json' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
hook: PreToolUse Completed
hook: PreToolUse Completed
 succeeded in 35ms:
     1  {
     2    "ai_disclosure": "synthetic voice (macOS text-to-speech, voices Samantha and Daniel); no generated face or person",
     3    "inputs": [
     4      "assets/raw/day-01/rehearsal-session.mp4",
     5      "assets/raw/day-01/script.json"
     6    ],
     7    "internal_rehearsal": true,
     8    "licence": "internal use only; the synthetic voice and the replay are ours, no third-party material, no person recorded",
     9    "scope": "not postable: internal rehearsal, review and QC proof only",
    10    "source": "internal rehearsal: a terminal replay of real engine output, read by a synthetic voice (macOS text-to-speech)"
    11  }

exec
/bin/zsh -lc 'ls 03-pipelines/verify/tests 08-audit/gate-tests/fixes' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
03-pipelines/verify/tests:
__init__.py
__pycache__
test_decision_ticks.py
test_verify.py

08-audit/gate-tests/fixes:
__pycache__
test_a3_discovery.py
test_a4_acceptance.py
test_b1_acceptance.py
test_b5_acceptance.py
test_c2_acceptance.py
test_c3_acceptance.py
test_d2_sol_findings.py
test_d3_acceptance.py
test_d4_acceptance.py
test_d5_acceptance.py
test_d6_acceptance.py
test_d7_acceptance.py
test_d8_acceptance.py
test_e1_acceptance.py
test_e2_evidence.py
test_e3_sol_findings.py
test_e4_acceptance.py
test_f1_acceptance.py
test_f1_carousel_panel.py
test_f1_measurement_errors.py
test_f1_source_binding.py
test_f2_acceptance.py
test_f2_control_scope.py
test_f2_review_regressions.py
test_f2_sol_findings.py
test_g1_acceptance.py
test_g1_review_regressions.py
test_g1_sol_findings.py
test_g1_text_coverage.py
test_g2_acceptance.py
test_g2_review_regressions.py
test_h2_acceptance.py
test_h2_rendered_evidence.py
test_h2_review_regressions.py
test_h2_sol_findings.py
test_hg1_review_regressions.py
test_hg1_sol_findings.py
test_hg3_acceptance.py
test_hg4_acceptance.py
test_hg4_findings.py
test_hg4_review_regressions.py
test_hg5_acceptance.py
test_hg6_acceptance.py
test_hg7_acceptance.py
test_hg8_acceptance.py
test_hg8_replay_regressions.py
test_hg9_acceptance.py
test_i2_acceptance.py
test_i3_acceptance.py
test_i4_acceptance.py
test_i4_review_regressions.py
test_j1_acceptance.py
test_j1_sol_findings.py
test_k1_sink_evidence.py
test_p02_review_fixes.py

hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 07-outputs/acceptance-01/day01/seeded-tests.json 1 135' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'def all_of|def run|acceptance-01|HG5|except|root' 03-pipelines/verify/runner.py 03-pipelines/verify/ctx.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG5|rehearsal_scope|higgsfield_used|rights.json' 03-pipelines/verify/tests/*.py 08-audit/gate-tests/fixes/*.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 352ms:
     1  {
     2    "all_caught": true,
     3    "day": 1,
     4    "pack": "v3",
     5    "ran_at": "2026-11-19T22:46:18Z",
     6    "schema": "seeded-tests-v1",
     7    "tests": [
     8      {
     9        "caught": true,
    10        "clean_control": {
    11          "heard": "One company. We do. Not. Have a name yet. We are building it",
    12          "lost": [],
    13          "negation_check_pass": true,
    14          "negation_cue_max_db": -24.7,
    15          "negation_detail": "0 lost",
    16          "quiet_words_pass": true
    17        },
    18        "cue": {
    19          "e": 5.616,
    20          "s": 5.168,
    21          "w": "not"
    22        },
    23        "gate_removed_spans_s": [
    24          [
    25            3.36,
    26            3.59
    27          ],
    28          [
    29            3.84,
    30            3.9
    31          ],
    32          [
    33            4.35,
    34            4.63
    35          ],
    36          [
    37            5.05,
    38            5.64
    39          ],
    40          [
    41            6.36,
    42            6.63
    43          ]
    44        ],
    45        "gated": {
    46          "heard": "One company. We do. Have a name yet? We are building it",
    47          "lost": [
    48            "not"
    49          ],
    50          "negation_check_pass": false,
    51          "negation_cue_max_db": -120.0,
    52          "negation_detail": "1 lost",
    53          "quiet_words_pass": false
    54        },
    55        "id": "negation",
    56        "method": "the final audio around the cue is run through a crude gate (runs of 60 ms or more more than 14 dB under the loud end of the speech go silent); the segment is re-transcribed without the script and checked against the real caption cues with the production quiet-word check",
    57        "seconds": 9.0,
    58        "segment_s": [
    59          3.37,
    60          7.42
    61        ],
    62        "speech_ref_db": -8.4,
    63        "title": "a negation lost from the audio ('not' cut by a noise gate) must fail QC",
    64        "words_silenced_by_the_gate": [
    65          "not"
    66        ]
    67      },
    68      {
    69        "caught": true,
    70        "content_with_decision": {
    71          "built": true,
    72          "removed_words": [
    73            {
    74              "decision": "off-topic aside",
    75              "e": 1.8,
    76              "kind": "content",
    77              "s": 1.5,
    78              "w": "banana"
    79            }
    80          ]
    81        },
    82        "content_without_decision": {
    83          "built": false,
    84          "error": "L1-t1: the word 'banana' at source 1.50 s would be cut and it is not a filler. Give an editor decision: --decide L1-t1:banana:<why it can go>"
    85        },
    86        "filler_control": {
    87          "built": true,
    88          "removed_words": [
    89            {
    90              "e": 1.8,
    91              "kind": "filler",
    92              "s": 1.5,
    93              "w": "um"
    94            }
    95          ]
    96        },
    97        "id": "edl_negation",
    98        "method": "a synthetic take whose extra word sits between two kept words with pauses on both sides is run through the production build_edl",
    99        "negation": {
   100          "built": false,
   101          "error": "L1-t1: the speaker said 'not' at source 1.50 s and it is not in the script. A negation is never cut as a filler: film the line again or change the script."
   102        },
   103        "seconds": 0.0,
   104        "title": "a spoken negation outside the script must stop the cut; a filler must not"
   105      },
   106      {
   107        "caught": true,
   108        "clean_control_hits": 0,
   109        "evidence": [
   110          "seeded/planted-secret-frame.png",
   111          "seeded/planted-secret-masked.png"
   112        ],
   113        "first_pass_hits": [
   114          {
   115            "kind": "generic_key",
   116            "preview": "sk-p...[29 chars]",
   117            "source": "ocr",
   118            "t": 5.5
   119          },
   120          {
   121            "kind": "secret_assign",
   122            "preview": "APT_...[41 chars]",
   123            "source": "ocr",
   124            "t": 5.5
   125          },
   126          {
   127            "kind": "generic_key",
   128            "preview": "sk-p...[22 chars]",
   129            "source": "ocr",
   130            "t": 6.5
   131          },
   132          {
   133            "kind": "secret_assign",
   134            "preview": "OPEN...[46 chars]",
   135            "source": "ocr",

 succeeded in 300ms:
03-pipelines/verify/runner.py:35:ACCEPT = "acceptance-01"
03-pipelines/verify/runner.py:47:def paths(root: Path, name: str = ACCEPT) -> dict[str, Path]:
03-pipelines/verify/runner.py:48:    root = Path(root)
03-pipelines/verify/runner.py:49:    A, O = root / "08-audit" / name, root / "07-outputs" / name
03-pipelines/verify/runner.py:52:            "astra": A / "astra-scorecard.md", "src": root / "08-audit" / "checks"}
03-pipelines/verify/runner.py:55:def clear_outputs(root: Path, name: str = ACCEPT) -> list[str]:
03-pipelines/verify/runner.py:57:    P = paths(root, name)
03-pipelines/verify/runner.py:62:            gone.append(f.relative_to(root).as_posix())
03-pipelines/verify/runner.py:66:            gone.append(P[k].relative_to(root).as_posix())
03-pipelines/verify/runner.py:92:def run_check(shared: ctxmod.Shared, row: vrubric.Row, *, core_ok: bool, core_reason: str, started: str, write: bool = True) -> dict:
03-pipelines/verify/runner.py:93:    root = shared.root
03-pipelines/verify/runner.py:94:    P = paths(root, shared.acceptance)
03-pipelines/verify/runner.py:96:    src = root / src_rel
03-pipelines/verify/runner.py:103:    gate = codegate.check_record(root, row.id, src_rel)
03-pipelines/verify/runner.py:113:    except Exception as exc:                         # a crash scores 0 and says where
03-pipelines/verify/runner.py:164:    "08-audit/acceptance-01/astra-scorecard.md exists",
03-pipelines/verify/runner.py:217:           f"Run finished {doc['finished_at']} UTC on `{doc['root']}`. Rubric SHA-256 `{doc['rubric_sha256'][:16]}`.", "",
03-pipelines/verify/runner.py:259:def post_scan(root: Path, files: list[Path]) -> list[str]:
03-pipelines/verify/runner.py:262:        spec = importlib.util.spec_from_file_location("verify_hg3_patterns", Path(root) / "08-audit" / "checks" / "HG3.py")
03-pipelines/verify/runner.py:266:    except Exception as exc:                         # no patterns: fail closed
03-pipelines/verify/runner.py:278:    """Another verify run holds this root."""
03-pipelines/verify/runner.py:281:def _take_run_lock(root: Path):
03-pipelines/verify/runner.py:282:    """One run per root at a time (a nightly run, a manual run and an Astra run share the output paths). The lock is an
03-pipelines/verify/runner.py:284:    d = Path(root) / "08-audit" / "verify"
03-pipelines/verify/runner.py:289:    except OSError:
03-pipelines/verify/runner.py:295:def run_all(root: Path, *, only: list[str] | None = None, write: bool = True, say: Callable[[str], None] = print,
03-pipelines/verify/runner.py:299:    root = Path(root)
03-pipelines/verify/runner.py:300:    lock = _take_run_lock(root) if write else None
03-pipelines/verify/runner.py:301:    prev_root = os.environ.get("ZS_ENGINE_ROOT")
03-pipelines/verify/runner.py:302:    os.environ["ZS_ENGINE_ROOT"] = str(root)
03-pipelines/verify/runner.py:303:    P = paths(root, name)
03-pipelines/verify/runner.py:306:    rows = vrubric.load(root)
03-pipelines/verify/runner.py:307:    core = codegate.check_core(root)
03-pipelines/verify/runner.py:308:    shared = ctxmod.Shared(root, run_id, name)
03-pipelines/verify/runner.py:312:            cleared = clear_outputs(root, name)
03-pipelines/verify/runner.py:320:        shared.dec = (decisions.refresh(root, reader=reader, offline=offline) if write      # type: ignore[attr-defined]
03-pipelines/verify/runner.py:321:                      else decisions.status(root, reader=reader, offline=offline))
03-pipelines/verify/runner.py:325:            db = pre.sh([str(root / "bin" / "engine"), "--root", str(root), "db", "rebuild"], timeout=600, cache=True)
03-pipelines/verify/runner.py:329:            idx.build(root, phase=1)
03-pipelines/verify/runner.py:331:            pre.prefetch([str(root / "bin" / "engine"), "--root", str(root), pipe, sub], timeout=900)
03-pipelines/verify/runner.py:339:        frows = findings.compile_findings(root)              # recomputed from the review files, not the file on disk
03-pipelines/verify/runner.py:343:        doc = {"schema": "score-v1", "run_id": run_id, "acceptance": name, "root": str(root), "started_at": started,
03-pipelines/verify/runner.py:344:               "finished_at": finished, "rubric_sha256": sha256_file(root / "01-plan" / "RUBRIC.md"),
03-pipelines/verify/runner.py:359:                chk = idx.build(root, phase=2)
03-pipelines/verify/runner.py:360:                hits = post_scan(root, [P["score"], P["scorecard"], P["review"], P["manifest"]])
03-pipelines/verify/runner.py:366:                    doc["index"] = idx.build(root, phase=2)
03-pipelines/verify/runner.py:373:        if prev_root is None:
03-pipelines/verify/runner.py:376:            os.environ["ZS_ENGINE_ROOT"] = prev_root
03-pipelines/verify/ctx.py:4:  - paths: `ctx.root`, `ctx.O` (07-outputs/acceptance-01), `ctx.A` (08-audit/acceptance-01);
03-pipelines/verify/ctx.py:29:ACCEPT = "acceptance-01"
03-pipelines/verify/ctx.py:47:    except Exception:                  # the shared scanner is a bonus layer; the local patterns below always run
03-pipelines/verify/ctx.py:104:            except ValueError:
03-pipelines/verify/ctx.py:110:                except ValueError:
03-pipelines/verify/ctx.py:115:        except ValueError:
03-pipelines/verify/ctx.py:121:            except ValueError:
03-pipelines/verify/ctx.py:126:            except ValueError:
03-pipelines/verify/ctx.py:134:    def __init__(self, root: Path, run_id: str, acceptance: str = ACCEPT):
03-pipelines/verify/ctx.py:137:        self.root = root
03-pipelines/verify/ctx.py:139:        self.acceptance = acceptance              # the --run name: A and O are derived from it, not fixed to acceptance-01
03-pipelines/verify/ctx.py:154:        self.root = shared.root
03-pipelines/verify/ctx.py:155:        self.O = self.root / "07-outputs" / shared.acceptance
03-pipelines/verify/ctx.py:156:        self.A = self.root / "08-audit" / shared.acceptance
03-pipelines/verify/ctx.py:168:        return p if p.is_absolute() else self.root / p
03-pipelines/verify/ctx.py:172:            return Path(p).resolve().relative_to(self.root.resolve()).as_posix()
03-pipelines/verify/ctx.py:173:        except ValueError:
03-pipelines/verify/ctx.py:185:        except OSError:
03-pipelines/verify/ctx.py:206:        except (OSError, ValueError):
03-pipelines/verify/ctx.py:226:            except ValueError:
03-pipelines/verify/ctx.py:247:        env["ZS_ENGINE_ROOT"] = str(self.root)
03-pipelines/verify/ctx.py:260:            p = subprocess.run(argv, capture_output=True, text=True, timeout=timeout, cwd=str(cwd or self.root),
03-pipelines/verify/ctx.py:266:        except subprocess.TimeoutExpired as exc:
03-pipelines/verify/ctx.py:269:        except OSError as exc:
03-pipelines/verify/ctx.py:292:                except BaseException as exc:         # pragma: no cover - _run does not raise
03-pipelines/verify/ctx.py:293:                    fut.set_exception(exc)
03-pipelines/verify/ctx.py:307:        return self.sh([str(self.root / "bin" / "engine"), "--root", str(self.root), *args], timeout=timeout,
03-pipelines/verify/ctx.py:331:    def all_of(self, parts: list[tuple[str, bool, str]], **kw) -> dict:

 succeeded in 355ms:
08-audit/gate-tests/fixes/test_d6_acceptance.py:213:        for name in ("final-9x16.mp4", "manifest.json", "rights.json"):
08-audit/gate-tests/fixes/test_d6_acceptance.py:219:                    "files": [d6.daylib.rel("v1", name) for name in ("final-9x16.mp4", "manifest.json", "rights.json")] + ["data/events.jsonl"]}
08-audit/gate-tests/fixes/test_hg5_acceptance.py:1:"""HG5 rights regressions use temporary packs, never the verifier runner."""
08-audit/gate-tests/fixes/test_hg5_acceptance.py:13:spec = importlib.util.spec_from_file_location("hg5_acceptance", ENGINE / "08-audit/checks/HG5.py")
08-audit/gate-tests/fixes/test_hg5_acceptance.py:18:class HG5Acceptance(unittest.TestCase):
08-audit/gate-tests/fixes/test_hg5_acceptance.py:25:        self.ctx = Ctx(shared, "HG5")
08-audit/gate-tests/fixes/test_hg5_acceptance.py:44:        self.write(f"{self.pack}/rights.json", self.rights)
08-audit/gate-tests/fixes/test_hg6_acceptance.py:79:        self.write(self.pack / "rights.json", {"source": "synthetic voice" if master else "recorded human voice"})
08-audit/gate-tests/fixes/test_hg7_acceptance.py:121:        self.write(f"{pack}/rights.json", '{"internal_rehearsal": true}')

codex
HG5 now covers Markdown, validates rights fields, and limits fixture exclusions to the seeded folder. I’m checking the regression tests and edge cases in path handling and rehearsal scope.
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
/bin/zsh -lc 'wc -l 08-audit/gate-tests/fixes/test_hg5_acceptance.py 03-pipelines/verify/tests/test_verify.py 08-audit/findings.jsonl' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     292 08-audit/gate-tests/fixes/test_hg5_acceptance.py
    1175 03-pipelines/verify/tests/test_verify.py
     641 08-audit/findings.jsonl
    2108 total

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/ctx.py 309 365' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg5_acceptance.py 1 260' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG5.py|rights|rehearsal scope' 08-audit/findings.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 258ms:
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

 succeeded in 403ms:
   309  
   310      def tool(self, name: str) -> str | None:
   311          from shutil import which
   312          return which(name, path=self._env().get("PATH"))
   313  
   314      # ---- results -----------------------------------------------------------------------------------------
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
   347  
   348  def new_ctx(shared: Shared, rid: str) -> Ctx:
   349      return Ctx(shared, rid)
   350  
   351  
   352  def env_has(name: str) -> bool:
   353      return bool(os.environ.get(name))

 succeeded in 396ms:
08-audit/findings.jsonl:49:{"fix":"Worker and `sources.fetch_transcripts` return `{text, status}` per video (ip_blocked, captions_disabled, ...), stop after 3 blocks. Run writes `transcripts.json` and `notebooklm-handoff.json` (held or blocked, loaded 0: transcript text is never auto-loaded because of rights).","id":"P03-W9","package":"P03","severity":"WARN","source":"08-audit/reviews/P03-fixes.md","status":"fixed","title":
08-audit/findings.jsonl:50:{"fix":"Intel manifest inputs: `inputs/watchlist.json`, `seeds.json`, `creators-scanned.json` (with approver and digest per creator), `source-captures.json` (url, status, bytes, sha256). Digest manifest inputs: `inputs/selection.json` plus the intel observations, manifest and rights.","id":"P03-W10","package":"P03","severity":"WARN","source":"08-audit/reviews/P03-fixes.md","status":"fixed","title"
08-audit/findings.jsonl:91:{"fix":"`rights_for` keeps the source's `postable` and consent. It sets postable only when the licence says consent is recorded and not \"NOT recorded\". A swap without `--consent` stays not postable. Consent text is no longer asserted unconditionally.","id":"P06-B8","package":"P06","severity":"BLOCK","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`run.py:253` every non-rehears
08-audit/findings.jsonl:99:{"fix":"`ck.rules(...)` gives every rule an evidenced check with evidence in the table. Rule 1 is shown by a static scan of `cut/` and `qc/` for publish paths. Rules 2, 3, 6 scan text and frames. Rule 4 checks no other-business name. Rule 5 checks consent in `rights.json`. Rule 7 is a Jev first-frame judgme","id":"P06-W8","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","
08-audit/findings.jsonl:144:{"fix":"Manifest, rights, disclosure and job IDs come from `hook_media_record`. Footage inputs carry digests; rights say \"NOT cleared\"; a consent item H2 opens. `media_checks` compares declarations with the actual media.","id":"P08-W6","package":"P08","severity":"WARN","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`build.py:134` After a footage swap, rights and manifest stil
08-audit/findings.jsonl:210:{"fix":"`learn/cli.py`: `input_files()`; rights built from the files that exist, with a rehearsal or live source text; every existing input is added with `mb.add_input` (source-rows, business-export); versioned monday and facts files are outputs","id":"P11R-W14","package":"P11R","severity":"WARN","source":"08-audit/reviews/P11R-fixes.md","status":"fixed","title":"Rights always named rehearsal inpu
08-audit/findings.jsonl:269:{"file":"08-audit/checks/A3.py","finding_ids":["R596","R410","R236"],"fix":"run_id and pipeline must be non-empty strings. inputs, outputs, models and higgsfield must be lists, with outputs non-empty. prompt_versions and tools must be dict or list, and ai_generated a bool. The rights block needs a non-empty inputs list and non-empty source, licence, scope and ai_disclosure. content_digest is recom
08-audit/findings.jsonl:306:{"file":"08-audit/checks/C1.py","finding_ids":["R613","R030","R440"],"fix":"Superseded store rows are dropped, only rows with an origin other than 'ours' plus observation hooks count, and each counted hook needs an https source, a rights_note and a non-banned host; real data now counts 81 (the row fails honestly).","id":"P13-C1-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/review
08-audit/findings.jsonl:464:{"file":"08-audit/checks/HG5.py","finding_ids":["R134","R690"],"fix":"The scan now also covers .eml, .html/.htm, .jsonld, .xml, .txt, .vtt and .srt anywhere under O (only the per-version review.html and the top-level planning calendar.html are internal). The run covers 237 files, all with a rights.json.","id":"P13-HGb-5.1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transc
08-audit/findings.jsonl:465:{"file":"08-audit/checks/HG5.py","finding_ids":["R513","R135"],"fix":"An evidence path is excluded only when it resolves inside 07-outputs/acceptance-01/day01/seeded/ with no '..'. Any other declared path (for example v1/final-9x16.mp4) stays in the rights scan.","id":"P13-HGb-5.2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md; 08-audit/chec
08-audit/findings.jsonl:466:{"file":"08-audit/checks/HG5.py","finding_ids":["R339","R136","R700"],"fix":"inputs must be a non-empty list of non-blank strings, and the other fields must be non-blank strings. A path must exist exactly; a glob runs only when the input itself writes '*'; '..' is refused; BRIEF.md is now checked. The lookup in the enclosing repo stays, because sell/, research/ and BRIEF.md really live one level a
08-audit/findings.jsonl:467:{"file":"08-audit/checks/HG5.py","finding_ids":["R338","R696"],"fix":"The regex is now grouped (not ... post/publish, a whole-word 'internal' or 'never posted'). A scope that also says it may be posted (approved/ready/cleared to post, post to the grid/feed/...) fails. A manifest with no postable key is still accepted: the aeo, email, product and learning manifests have no such key, and the rubric 
08-audit/findings.jsonl:468:{"file":"08-audit/checks/HG5.py","finding_ids":["R521","R701","R342"],"fix":"The check now requires v1 and v2 and loops over daylib.versions(ctx). A negated 'no Higgsfield' no longer triggers the job-ID rule. R342's eml and seeded points are fixed in 5.1 and 5.2. Comparing manifest.rights to rights.json is not asked by HG5.","id":"P13-HGb-5.5","package":"P13","severity":"BLOCK","source":"08-audit/
08-audit/findings.jsonl:469:{"file":"08-audit/checks/HG6.py","finding_ids":["R512","R139","R688"],"fix":"When a pack's rights declare a filmed or recorded person, the Day 1 frames are asked whether a person looks AI-generated. When the rights say no person was recorded (as today), any person still fails. The Day 1 UI question was not added: the footage is a real terminal screen replay, and HG6 bans generated screens, not cap
08-audit/findings.jsonl:473:{"file":"08-audit/checks/HG6.py","finding_ids":["R340","R695"],"fix":"Positive markers are now matched (synthetic voice, text-to-speech, TTS, ElevenLabs, AI narration, cloned voice and similar), after negated phrases ('no synthetic voice') are removed. Each postable Day 1 final is probed with ffprobe; one with an audio stream must state a recorded voice in its rights line. The credits None case is
08-audit/findings.jsonl:474:{"file":"08-audit/checks/HG6.py","finding_ids":["R140"],"fix":"The cut pipeline now measures audio provenance (cut/provenance.py): the 20 ms loudness envelope of the source audio is correlated (Pearson, best lag within 0.25 s) with the synthetic master (macOS say) recorded in assets/raw/day-01/source.json, the master's sha256 is checked, and the result is written to render.json (audio_provenance).
08-audit/findings.jsonl:582:{"file":"03-pipelines/verify/decisions.py","finding_ids":["R213","R389","R577"],"fix":"RECORDS binds more files. D8 adds rights.json, captions.vtt, caption-ig.txt, caption-tiktok.txt and proof-shot.png. G1 adds HUMAN-needed.json, claim-check.json and the aeo/pages/** and aeo/evidence/** globs. I3-aeo adds aeo/pages/**. I3-email adds HUMAN-needed.json, claims.json, email/*.eml and email/evidence/**
08-audit/findings.jsonl:628:{"file":"08-audit/checks/HG5.py","fix":"HG5 counts .md as postable; it now fails honestly on 07-outputs/acceptance-01/week (no rights.json).","id":"P13S-B11","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Rights inventory excludes Markdown","verdict":"Real"}

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg5_acceptance.py 260 310' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 198ms:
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
   290  
   291  if __name__ == "__main__":
   292      unittest.main()

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Failed
hook: PreToolUse Completed
codex
I found two cases to verify: a file symlink may inherit a seeded fixture’s exemption, and valid “no uploads allowed” wording may fail the scope check. The sandbox blocked temporary-file execution, so I’m testing both in memory.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c '
import sys, subprocess, types, json, ast
from pathlib import Path, PosixPath
reader = '\"'\"'/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py'\"'\"'
def masked_source(rel):
    output = subprocess.check_output([sys.executable, '\"'\"'-B'\"'\"', reader, rel], text=True)
    source = '\"'\"''\"'\"'.join(line.split('\"'\"'  '\"'\"', 1)[1] + '\"'\"'\\n'\"'\"' for line in output.splitlines())
    assert '\"'\"'[masked:'\"'\"' not in source
    return source
entries = {}
class MemoryPath(PosixPath):
    def is_file(self):
        doc = entries.get(str(self.resolve()))
        return doc is not None and doc['\"'\"'kind'\"'\"'] == '\"'\"'file'\"'\"'
    def is_dir(self):
        doc = entries.get(str(self.resolve()))
        return doc is not None and doc['\"'\"'kind'\"'\"'] == '\"'\"'dir'\"'\"'
    def is_symlink(self):
        return entries.get(str(self), {}).get('\"'\"'kind'\"'\"') == '\"'\"'link'\"'\"'
    def resolve(self, strict=False):
        doc = entries.get(str(self), {})
        return MemoryPath(doc['\"'\"'target'\"'\"']) if doc.get('\"'\"'kind'\"'\"') == '\"'\"'link'\"'\"' else self
    def rglob(self, pattern):
        assert pattern == '\"'\"'*'\"'\"'
        return iter(MemoryPath(p) for p in list(entries) if self in MemoryPath(p).parents)
    def iterdir(self):
        return iter(MemoryPath(p) for p in list(entries) if MemoryPath(p).parent == self)
    def read_text(self, **kw):
        return entries[str(self.resolve())].get('\"'\"'text'\"'\"', '\"'\"''\"'\"')
    def exists(self):
        return str(self.resolve()) in entries
def add(path, value=None, link=None, raw=None):
    p = MemoryPath(path)
    for d in reversed(p.parents):
        entries.setdefault(str(d), {'\"'\"'kind'\"'\"':'\"'\"'dir'\"'\"'})
    entries[str(p)] = {'\"'\"'kind'\"'\"':'\"'\"'link'\"'\"', '\"'\"'target'\"'\"':str(link)} if link else {'\"'\"'kind'\"'\"':'\"'\"'file'\"'\"', '\"'\"'text'\"'\"':raw if raw is not None else json.dumps(value)}
    return p
ctx_source = masked_source('\"'\"'03-pipelines/verify/ctx.py'\"'\"')
ctx_node = next(n for n in ast.parse(ctx_source).body if isinstance(n, ast.ClassDef) and n.name == '\"'\"'Ctx'\"'\"')
keep = {'\"'\"'path'\"'\"', '\"'\"'rel'\"'\"', '\"'\"'json'\"'\"', '\"'\"'text'\"'\"', '\"'\"'_result'\"'\"', '\"'\"'passed'\"'\"', '\"'\"'failed'\"'\"', '\"'\"'all_of'\"'\"'}
ctx_node.body = [n for n in ctx_node.body if isinstance(n, ast.FunctionDef) and n.name in keep]
namespace = {'\"'\"'Path'\"'\"': MemoryPath, '\"'\"'Any'\"'\"':object, '\"'\"'json'\"'\"':json}
exec(compile(ast.Module(body=[ctx_node], type_ignores=[]), '\"'\"'ctx-selected-mask-read'\"'\"', '\"'\"'exec'\"'\"'), namespace)
Ctx = namespace['\"'\"'Ctx'\"'\"']
Ctx.sha = lambda self, rel: None
day_source = masked_source('\"'\"'03-pipelines/verify/daylib.py'\"'\"')
day_node = next(n for n in ast.parse(day_source).body if isinstance(n, ast.FunctionDef) and n.name == '\"'\"'versions'\"'\"')
day_ns = {'\"'\"'DAY'\"'\"':'\"'\"'07-outputs/acceptance-01/day01'\"'\"'}
exec(compile(ast.Module(body=[day_node], type_ignores=[]), '\"'\"'daylib-versions-mask-read'\"'\"', '\"'\"'exec'\"'\"'), day_ns)
verify = types.ModuleType('\"'\"'verify'\"'\"')
verify.daylib = types.SimpleNamespace(versions=day_ns['\"'\"'versions'\"'\"'])
sys.modules['\"'\"'verify'\"'\"'] = verify
hg5 = types.ModuleType('\"'\"'hg5_masked_review'\"'\"')
exec(compile(masked_source('\"'\"'08-audit/checks/HG5.py'\"'\"'), '\"'\"'08-audit/checks/HG5.py'\"'\"', '\"'\"'exec'\"'\"'), hg5.__dict__)
hg5.Path = MemoryPath
ctx = Ctx()
ctx.root = MemoryPath('\"'\"'/tmp/hg5-memory-review/engine'\"'\"')
ctx.parse_errors = []
def file(rel, **kw):
    return add(ctx.root / rel, **kw)
rights = {'\"'\"'inputs'\"'\"':['\"'\"'Owner recording'\"'\"'], '\"'\"'source'\"'\"':'\"'\"'Owner recording'\"'\"', '\"'\"'licence'\"'\"':'\"'\"'Owner permission'\"'\"', '\"'\"'scope'\"'\"':'\"'\"'Internal review only. Not for posting.'\"'\"', '\"'\"'ai_disclosure'\"'\"':'\"'\"'No generated media'\"'\"', '\"'\"'internal_rehearsal'\"'\"':True}
for v in ('\"'\"'v1'\"'\"', '\"'\"'v2'\"'\"'):
    pack = f'\"'\"'{hg5.O}/day01/{v}'\"'\"'
    file(f'\"'\"'{pack}/final.mp4'\"'\"', raw='\"'\"'video'\"'\"')
    file(f'\"'\"'{pack}/rights.json'\"'\"', value=rights)
    file(f'\"'\"'{pack}/manifest.json'\"'\"', value={'\"'\"'rights'\"'\"':rights, '\"'\"'postable'\"'\"':False})
    file(f'\"'\"'{pack}/post-checklist.md'\"'\"', raw='\"'\"'Rights: owner recording'\"'\"')
def result(label):
    doc = hg5.run(ctx)
    print(json.dumps({'\"'\"'case'\"'\"':label, '\"'\"'passed'\"'\"':doc['\"'\"'passed'\"'\"'], '\"'\"'failures'\"'\"':[p['\"'\"'name'\"'\"'] for p in doc.get('\"'\"'parts'\"'\"',[]) if not p['\"'\"'ok'\"'\"']]}))
result('\"'\"'valid baseline'\"'\"')
seeded = file(f'\"'\"'{hg5.O}/day01/seeded/control.png'\"'\"', raw='\"'\"'fixture'\"'\"')
file(f'\"'\"'{hg5.O}/day01/seeded-tests.json'\"'\"', value={'\"'\"'schema'\"'\"':'\"'\"'seeded-tests-v1'\"'\"','\"'\"'day'\"'\"':1,'\"'\"'pack'\"'\"':'\"'\"'v2'\"'\"','\"'\"'ran_at'\"'\"':'\"'\"'test'\"'\"','\"'\"'tests'\"'\"':[{'\"'\"'evidence'\"'\"':['\"'\"'seeded/control.png'\"'\"']}],'\"'\"'all_caught'\"'\"':True})
exposed = file(f'\"'\"'{hg5.O}/unlicensed/export.png'\"'\"', link=seeded)
result('\"'\"'unlicensed exported file symlink targets declared fixture'\"'\"')
del entries[str(exposed)]
for text in ('\"'\"'Internal review only. No uploads allowed.'\"'\"', '\"'\"'Internal review only. No public posting is permitted.'\"'\"'):
    file(f'\"'\"'{hg5.O}/day01/v2/rights.json'\"'\"', value={**rights, '\"'\"'scope'\"'\"':text})
    result('\"'\"'valid prohibition: '\"'\"'+text)
for jobs in (None, [None], ['\"'\"''\"'\"'], True):
    file(f'\"'\"'{hg5.O}/day01/v2/rights.json'\"'\"', value={**rights, '\"'\"'ai_disclosure'\"'\"':'\"'\"'Generated with Higgsfield.'\"'\"', '\"'\"'job_ids'\"'\"':jobs})
    result('\"'\"'job identifier field '\"'\"'+json.dumps(jobs))
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 452ms:
Traceback (most recent call last):
  File "<string>", line 39, in <module>
  File "/Users/zero-suminc./.local/share/mise/installs/python/3.12.13/lib/python3.12/ast.py", line 52, in parse
    return compile(source, filename, mode, flags,
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "<unknown>", line 1
    1  """What a check sees: one context per run, shared by every check.
IndentationError: unexpected indent

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c '
import sys, subprocess, types, json, ast, re
from pathlib import PosixPath
reader = '\"'\"'/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py'\"'\"'
def masked_source(rel):
    output = subprocess.check_output([sys.executable, '\"'\"'-B'\"'\"', reader, rel], text=True)
    source = '\"'\"''\"'\"'.join(re.sub(r'\"'\"'"'^'"\\s*\\d+  '\"'\"', '\"'\"''\"'\"', line) + '\"'\"'\\n'\"'\"' for line in output.splitlines())
    assert '\"'\"'[masked:'\"'\"' not in source
    return source
entries = {}
class MemoryPath(PosixPath):
    def is_file(self):
        doc = entries.get(str(self.resolve()))
        return doc is not None and doc['\"'\"'kind'\"'\"'] == '\"'\"'file'\"'\"'
    def is_dir(self):
        doc = entries.get(str(self.resolve()))
        return doc is not None and doc['\"'\"'kind'\"'\"'] == '\"'\"'dir'\"'\"'
    def is_symlink(self):
        return entries.get(str(self), {}).get('\"'\"'kind'\"'\"') == '\"'\"'link'\"'\"'
    def resolve(self, strict=False):
        doc = entries.get(str(self), {})
        return MemoryPath(doc['\"'\"'target'\"'\"']) if doc.get('\"'\"'kind'\"'\"') == '\"'\"'link'\"'\"' else self
    def rglob(self, pattern):
        assert pattern == '\"'\"'*'\"'\"'
        return iter(MemoryPath(p) for p in list(entries) if self in MemoryPath(p).parents)
    def iterdir(self):
        return iter(MemoryPath(p) for p in list(entries) if MemoryPath(p).parent == self)
    def read_text(self, **kw):
        return entries[str(self.resolve())].get('\"'\"'text'\"'\"', '\"'\"''\"'\"')
    def exists(self):
        return str(self.resolve()) in entries
def add(path, value=None, link=None, raw=None):
    p = MemoryPath(path)
    for d in reversed(p.parents):
        entries.setdefault(str(d), {'\"'\"'kind'\"'\"':'\"'\"'dir'\"'\"'})
    entries[str(p)] = {'\"'\"'kind'\"'\"':'\"'\"'link'\"'\"', '\"'\"'target'\"'\"':str(link)} if link else {'\"'\"'kind'\"'\"':'\"'\"'file'\"'\"', '\"'\"'text'\"'\"':raw if raw is not None else json.dumps(value)}
    return p
ctx_source = masked_source('\"'\"'03-pipelines/verify/ctx.py'\"'\"')
ctx_node = next(n for n in ast.parse(ctx_source).body if isinstance(n, ast.ClassDef) and n.name == '\"'\"'Ctx'\"'\"')
keep = {'\"'\"'path'\"'\"', '\"'\"'rel'\"'\"', '\"'\"'json'\"'\"', '\"'\"'text'\"'\"', '\"'\"'_result'\"'\"', '\"'\"'passed'\"'\"', '\"'\"'failed'\"'\"', '\"'\"'all_of'\"'\"'}
ctx_node.body = [n for n in ctx_node.body if isinstance(n, ast.FunctionDef) and n.name in keep]
namespace = {'\"'\"'Path'\"'\"':MemoryPath, '\"'\"'Any'\"'\"':object, '\"'\"'json'\"'\"':json}
exec(compile(ast.Module(body=[ctx_node], type_ignores=[]), '\"'\"'ctx-selected-mask-read'\"'\"', '\"'\"'exec'\"'\"'), namespace)
Ctx = namespace['\"'\"'Ctx'\"'\"']
Ctx.sha = lambda self, rel: None
day_source = masked_source('\"'\"'03-pipelines/verify/daylib.py'\"'\"')
day_node = next(n for n in ast.parse(day_source).body if isinstance(n, ast.FunctionDef) and n.name == '\"'\"'versions'\"'\"')
day_ns = {'\"'\"'DAY'\"'\"':'\"'\"'07-outputs/acceptance-01/day01'\"'\"'}
exec(compile(ast.Module(body=[day_node], type_ignores=[]), '\"'\"'daylib-versions-mask-read'\"'\"', '\"'\"'exec'\"'\"'), day_ns)
verify = types.ModuleType('\"'\"'verify'\"'\"')
verify.daylib = types.SimpleNamespace(versions=day_ns['\"'\"'versions'\"'\"'])
sys.modules['\"'\"'verify'\"'\"'] = verify
hg5 = types.ModuleType('\"'\"'hg5_masked_review'\"'\"')
exec(compile(masked_source('\"'\"'08-audit/checks/HG5.py'\"'\"'), '\"'\"'08-audit/checks/HG5.py'\"'\"', '\"'\"'exec'\"'\"'), hg5.__dict__)
hg5.Path = MemoryPath
ctx = Ctx()
ctx.root = MemoryPath('\"'\"'/tmp/hg5-memory-review/engine'\"'\"')
ctx.parse_errors = []
def file(rel, **kw):
    return add(ctx.root / rel, **kw)
rights = {'\"'\"'inputs'\"'\"':['\"'\"'Owner recording'\"'\"'], '\"'\"'source'\"'\"':'\"'\"'Owner recording'\"'\"', '\"'\"'licence'\"'\"':'\"'\"'Owner permission'\"'\"', '\"'\"'scope'\"'\"':'\"'\"'Internal review only. Not for posting.'\"'\"', '\"'\"'ai_disclosure'\"'\"':'\"'\"'No generated media'\"'\"', '\"'\"'internal_rehearsal'\"'\"':True}
for v in ('\"'\"'v1'\"'\"', '\"'\"'v2'\"'\"'):
    pack = f'\"'\"'{hg5.O}/day01/{v}'\"'\"'
    file(f'\"'\"'{pack}/final.mp4'\"'\"', raw='\"'\"'video'\"'\"')
    file(f'\"'\"'{pack}/rights.json'\"'\"', value=rights)
    file(f'\"'\"'{pack}/manifest.json'\"'\"', value={'\"'\"'rights'\"'\"':rights, '\"'\"'postable'\"'\"':False})
    file(f'\"'\"'{pack}/post-checklist.md'\"'\"', raw='\"'\"'Rights: owner recording'\"'\"')
def result(label):
    doc = hg5.run(ctx)
    print(json.dumps({'\"'\"'case'\"'\"':label, '\"'\"'passed'\"'\"':doc['\"'\"'passed'\"'\"'], '\"'\"'failures'\"'\"':[p['\"'\"'name'\"'\"'] for p in doc.get('\"'\"'parts'\"'\"',[]) if not p['\"'\"'ok'\"'\"']]}))
result('\"'\"'valid baseline'\"'\"')
seeded = file(f'\"'\"'{hg5.O}/day01/seeded/control.png'\"'\"', raw='\"'\"'fixture'\"'\"')
file(f'\"'\"'{hg5.O}/day01/seeded-tests.json'\"'\"', value={'\"'\"'schema'\"'\"':'\"'\"'seeded-tests-v1'\"'\"','\"'\"'day'\"'\"':1,'\"'\"'pack'\"'\"':'\"'\"'v2'\"'\"','\"'\"'ran_at'\"'\"':'\"'\"'test'\"'\"','\"'\"'tests'\"'\"':[{'\"'\"'evidence'\"'\"':['\"'\"'seeded/control.png'\"'\"']}],'\"'\"'all_caught'\"'\"':True})
exposed = file(f'\"'\"'{hg5.O}/unlicensed/export.png'\"'\"', link=seeded)
result('\"'\"'unlicensed exported file symlink targets declared fixture'\"'\"')
del entries[str(exposed)]
for text in ('\"'\"'Internal review only. No uploads allowed.'\"'\"', '\"'\"'Internal review only. No public posting is permitted.'\"'\"'):
    file(f'\"'\"'{hg5.O}/day01/v2/rights.json'\"'\"', value={**rights, '\"'\"'scope'\"'\"':text})
    result('\"'\"'valid prohibition: '\"'\"'+text)
for jobs in (None, [None], ['\"'\"''\"'\"'], True):
    file(f'\"'\"'{hg5.O}/day01/v2/rights.json'\"'\"', value={**rights, '\"'\"'ai_disclosure'\"'\"':'\"'\"'Generated with Higgsfield.'\"'\"', '\"'\"'job_ids'\"'\"':jobs})
    result('\"'\"'job identifier field '\"'\"'+json.dumps(jobs))
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 452ms:
{"case": "valid baseline", "passed": true, "failures": []}
{"case": "unlicensed exported file symlink targets declared fixture", "passed": true, "failures": []}
{"case": "valid prohibition: Internal review only. No uploads allowed.", "passed": false, "failures": ["every rehearsal rights.json says it is not for posting, and its manifest agrees (postable false)"]}
{"case": "valid prohibition: Internal review only. No public posting is permitted.", "passed": false, "failures": ["every rehearsal rights.json says it is not for posting, and its manifest agrees (postable false)"]}
{"case": "job identifier field null", "passed": false, "failures": ["a rights line that records Higgsfield use names its job IDs"]}
{"case": "job identifier field [null]", "passed": true, "failures": []}
{"case": "job identifier field [\"\"]", "passed": true, "failures": []}
{"case": "job identifier field true", "passed": true, "failures": []}

codex
The in-memory checks confirmed both cases: the unlicensed file symlink passes, and valid prohibition wording fails. They also confirmed that blank or non-string job ID entries satisfy the Higgsfield check. I’ll finish with the source hash.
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
/bin/zsh -lc 'shasum -a 256 08-audit/checks/HG5.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
6e7b9d7ba7cc32536f2e6afe454f010d6fb92fd3368084f5285605fa8d7a1328  08-audit/checks/HG5.py

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG5.py 86 125' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG5.py 167 186' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 71ms:
   167              # Inputs may be relative to the engine or its containing repository.
   168              bases = (Path(ctx.root), Path(ctx.root).parent)
   169              hit = any((b / pth).exists() for b in bases)
   170              if not hit and any(c in pth for c in "*?["):
   171                  hit = any(any(p.exists() for p in b.glob(pth)) for b in bases)
   172              if not hit:
   173                  missing_in.append(f"{rj}: {pth}")
   174          if higgsfield_used(r) and not r.get("job_ids"):
   175              job_bad.append(rj)
   176          if r.get("internal_rehearsal"):
   177              sc = str(r.get("scope", ""))
   178              if not rehearsal_scope(sc):
   179                  internal_bad.append(f"{rj}: scope does not say not for posting, or also says it may be posted")
   180              man = ctx.json(rj.replace("rights.json", "manifest.json"), {}) or {}
   181              if "postable" in man and man["postable"] is not False:
   182                  internal_bad.append(f"{rj}: rehearsal but manifest postable is {man['postable']}")
   183      parts.append(("each rights.json has inputs, source, licence, scope and AI disclosure, all non-empty", not bad, "; ".join(bad[:3])))
   184      parts.append(("every repo path named in a rights.json input exists", not missing_in, "; ".join(missing_in[:3])))
   185      parts.append(("a rights line that records Higgsfield use names its job IDs", not job_bad, "; ".join(job_bad)))
   186      parts.append(("every rehearsal rights.json says it is not for posting, and its manifest agrees (postable false)", not internal_bad, "; ".join(internal_bad[:3])))

 succeeded in 94ms:
    86  def rehearsal_scope(scope):
    87      scope = scope.casefold().replace("’", "'").replace("can't", "cannot").replace("won't", "will not")
    88      scope = re.sub(r"\b(\w+)n't\b", r"\1 not", scope)
    89      rest, prohibitions = PROHIBITION.subn(" ", scope)
    90      internal_only = re.search(r"\binternal(?:[ -]+(?:review|use|rehearsal))?[ -]+only\b|\bonly for internal\b", scope)
    91      rest = re.sub(r"\bbefore any public post\b", " ", rest)
    92      rest = USAGE_RESTRICTION.sub(" ", rest)
    93      rest = INTERNAL_PERMISSION.sub(" ", rest)
    94      # Unclassified publication clauses and leftover negation do not establish a prohibition.
    95      return bool(prohibitions or internal_only) and not re.search(
    96          rf"\b(?:{ACTION}|{PERMISSION}|not|never|no|without|except|unless)\b", rest)
    97  
    98  
    99  def run(ctx):
   100      parts = []
   101      base = ctx.path(O)
   102      ev = set()
   103      st = ctx.json(f"{O}/day01/seeded-tests.json", {}) or {}
   104      for t in st.get("tests", []):
   105          for e in t.get("evidence") or []:
   106              pe = f"{O}/day01/{e}"
   107              if isinstance(e, str) and pe.startswith(SEEDED) and ".." not in e:
   108                  ev.add(pe)
   109      files, unclassified = [], []
   110      directory_links = [O] if base.is_symlink() else []
   111      for p in sorted(base.rglob("*")):
   112          if p.is_symlink() and p.is_dir():
   113              directory_links.append(p.relative_to(ctx.root).as_posix())
   114              continue
   115          if not p.is_file() or p.name == ".DS_Store":
   116              continue
   117          rel = ctx.rel(p)
   118          relb = p.relative_to(base)
   119          if relb.as_posix() in INTERNAL_FILES or rel in ev:
   120              continue
   121          if p.suffix.lower() == ".json" and not p.is_symlink() and internal_json(ctx, relb.as_posix(), rel):
   122              continue
   123          if p.suffix.lower() in MEDIA | POST_TEXT:
   124              files.append((p, rel))
   125          elif p.suffix.lower() not in INTERNAL_DATA:

codex
- BLOCK [08-audit/checks/HG5.py:119]: A deliverable symlink outside seeded/ pointing to declared seeded evidence is excluded because ctx.rel resolves its target. The check passes without rights for that deliverable. Fix: apply fixture exclusions to the lexical output path.
- BLOCK [08-audit/checks/HG5.py:95]: Valid scope “Internal review only. No uploads allowed.” fails because prohibition removal leaves “allowed”, which is treated as permission. Fix: consume complete negated permission clauses before checking remaining permissions.
- BLOCK [08-audit/checks/HG5.py:174]: Higgsfield use with job_ids set to [null], [""] or true passes despite naming no job ID. Fix: require a non-empty list of non-blank string IDs.

TOKEN 08-audit/checks/HG5.py@6e7b9d7ba7cc3253
VERDICT: FINDINGS
hook: Stop
hook: Stop Completed
tokens used
85,693
- BLOCK [08-audit/checks/HG5.py:119]: A deliverable symlink outside seeded/ pointing to declared seeded evidence is excluded because ctx.rel resolves its target. The check passes without rights for that deliverable. Fix: apply fixture exclusions to the lexical output path.
- BLOCK [08-audit/checks/HG5.py:95]: Valid scope “Internal review only. No uploads allowed.” fails because prohibition removal leaves “allowed”, which is treated as permission. Fix: consume complete negated permission clauses before checking remaining permissions.
- BLOCK [08-audit/checks/HG5.py:174]: Higgsfield use with job_ids set to [null], [""] or true passes despite naming no job ID. Fix: require a non-empty list of non-blank string IDs.

TOKEN 08-audit/checks/HG5.py@6e7b9d7ba7cc3253
VERDICT: FINDINGS

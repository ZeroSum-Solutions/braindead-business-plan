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
session id: 01a1f83a-1615-75a1-8899-cd04ff62fe4e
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
I’ll read HG5, the rubric and verifier framework through the masking reader, then check for scoring errors and compare them with tracked findings.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /Users/zero-suminc./.codex/plugins/cache/openai-curated-remote/superpowers/7.0.1/skills/using-superpowers/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 2446ms:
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

2026-11-20T09:12:34.335959Z ERROR rmcp::transport::worker: worker quit with fatal: Transport channel closed, when Client(HttpRequest(HttpRequest("http/request failed: error sending request for url (http://127.0.0.1:11461/mcp)")))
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
exec
/bin/zsh -c 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG5.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c 'ls -a ..' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 63ms:
.
..
.claude
.git
.gitignore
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

exec
/bin/zsh -c 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /Users/zero-suminc./.codex/skills/karpathy-guidelines/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 1809ms:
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
    16  POST_TEXT = {".eml", ".html", ".htm", ".xhtml", ".jsonld", ".xml", ".txt", ".vtt", ".srt", ".md", ".markdown", ".csv", ".tsv", ".rtf"}
    17  INTERNAL_DATA = {".json", ".jsonl", ".fp"}  # reports, manifests, ledgers and pipeline fingerprints
    18  # internal review pages that are never posted (the per-version review page and the top-level planning calendar)
    19  INTERNAL_FILES = {"review.html", "calendar.html", "day01/v1/review.html", "day01/v2/review.html", "day01/v3/review.html", "day01/.lock"}
    20  # seeded test fixtures live only in this folder; an evidence path anywhere else is not excluded
    21  SEEDED = "07-outputs/acceptance-01/day01/seeded/"
    22  FIELDS = ("inputs", "source", "licence", "scope", "ai_disclosure")
    23  ACTION = r"(?:post(?:ed|ing|able|s)?|publish(?:ed|ing|able)?|publication|upload(?:ed|ing|s)?|shar(?:e|ed|ing)|releas(?:e|ed|ing)|send(?:ing)?|sent|distribution)"
    24  PERMISSION = r"(?:approved|ready|cleared|ok|okay|fine|free|allowed|permitted|authori[sz]ed)"
    25  PROHIBITION = re.compile(
    26      rf"\b(?:not\s+(?:(?:yet\s+)?{PERMISSION}\s+(?:to|for)\s+|for\s+|to\s+)?|never\s+|no\s+(?:permission\s+to\s+)?|"
    27      rf"(?:do|may|can|must|should|will|shall|could|would)\s+not\s+|cannot\s+)(?:be\s+)?(?:public(?:ly)?\s+)?{ACTION}\b"
    28      rf"(?:\s*(?:,|and|or|/)\s*(?:public(?:ly)?\s+)?{ACTION}\b)*(?!\s+(?:restrictions?|prohibitions?|bans?|limits?)\b)|"
    29      rf"\b{ACTION}\s+(?:(?:is|are)\s+)?(?:not\s+{PERMISSION}|prohibited|forbidden|banned)\b", re.I)
    30  USAGE_RESTRICTION = re.compile(
    31      r"\b(?:no|not\s+for)\s+(?:commercial\s+use|resale|modifications?)\b"
    32      r"(?:\s+(?:(?:is|are)\s+)?(?:allowed|permitted))?(?=\s*(?:[.;,]|$|\band\b))", re.I)
    33  
    34  
    35  def input_path(value):
    36      """A trailing ' (note)' annotates a path; quote a literal path ending that way."""
    37      value = value.strip()
    38      if value.startswith(('"', "'", "`")):
    39          m = re.fullmatch(r"([\"'`])(.+?)\1(?:\s+\([^\n]*\))?", value)
    40          return m.group(2) if m else value
    41      return re.sub(r"\s+\([^()\n]*\)$", "", value)
    42  
    43  
    44  def rehearsal_scope(scope):
    45      scope = scope.casefold().replace("’", "'").replace("can't", "cannot").replace("won't", "will not")
    46      scope = re.sub(r"\b(\w+)n't\b", r"\1 not", scope)
    47      rest, prohibitions = PROHIBITION.subn(" ", scope)
    48      internal_only = re.search(r"\binternal(?:[ -]+(?:review|use|rehearsal))?[ -]+only\b|\bonly for internal\b", scope)
    49      rest = re.sub(r"\bbefore any public post\b", " ", rest)
    50      rest = USAGE_RESTRICTION.sub(" ", rest)
    51      # Unclassified publication clauses and leftover negation do not establish a prohibition.
    52      return bool(prohibitions or internal_only) and not re.search(
    53          rf"\b(?:{ACTION}|{PERMISSION}|not|never|no|without|except|unless)\b", rest)
    54  
    55  
    56  def run(ctx):
    57      parts = []
    58      base = ctx.path(O)
    59      ev = set()
    60      st = ctx.json(f"{O}/day01/seeded-tests.json", {}) or {}
    61      for t in st.get("tests", []):
    62          for e in t.get("evidence") or []:
    63              pe = f"{O}/day01/{e}"
    64              if isinstance(e, str) and pe.startswith(SEEDED) and ".." not in e:
    65                  ev.add(pe)
    66      files, unclassified = [], []
    67      directory_links = [O] if base.is_symlink() else []
    68      for p in sorted(base.rglob("*")):
    69          if p.is_symlink() and p.is_dir():
    70              directory_links.append(p.relative_to(ctx.root).as_posix())
    71              continue
    72          if not p.is_file() or p.name == ".DS_Store":
    73              continue
    74          rel = ctx.rel(p)
    75          relb = p.relative_to(base)
    76          if relb.as_posix() in INTERNAL_FILES or rel in ev:
    77              continue
    78          if p.suffix.lower() in MEDIA | POST_TEXT:
    79              files.append((p, rel))
    80          elif p.suffix.lower() not in INTERNAL_DATA:
    81              unclassified.append(rel)
    82      excluded = [r for r in ev if ctx.path(r).is_file()]
    83      parts.append(("no directory symlinks hide deliverables", not directory_links, f"directory symlinks {directory_links[:4]}"))
    84      parts.append(("every deliverable has a classified format", not unclassified, f"unclassified {unclassified[:4]}"))
    85      rights_by_dir = {}
    86      uncovered = []
    87      for p, rel in files:
    88          d = p.parent
    89          found = None
    90          while True:
    91              rj = d / "rights.json"
    92              if rj.is_file():
    93                  found = ctx.rel(rj)
    94                  break
    95              if d == base or base not in d.parents:
    96                  break
    97              d = d.parent
    98          if found:
    99              rights_by_dir.setdefault(found, []).append(rel)
   100          else:
   101              uncovered.append(rel)
   102      parts.append(("every postable file under 07-outputs/acceptance-01 has a rights.json at or above its folder", bool(files) and not uncovered,
   103                    f"{len(files)} postable files under {len(rights_by_dir)} rights files; {len(excluded)} declared test evidence; uncovered {uncovered[:4]}"))
   104      bad, internal_bad, missing_in, job_bad = [], [], [], []
   105      for rj, covered in sorted(rights_by_dir.items()):
   106          r = ctx.json(rj, {}) or {}
   107          ins = r.get("inputs")
   108          empty = [k for k in FIELDS if k != "inputs" and not (isinstance(r.get(k), str) and r.get(k).strip())]
   109          if not (isinstance(ins, list) and ins and all(isinstance(i, str) and i.strip() for i in ins)):
   110              empty.insert(0, "inputs")
   111          if empty:
   112              bad.append(f"{rj}: empty or malformed {empty}")
   113          for i in ins if isinstance(ins, list) else []:
   114              if not isinstance(i, str):
   115                  continue
   116              pth = input_path(i)
   117              if re.match(r"^[a-z][a-z0-9+.-]*://", pth, re.I) or not ("/" in pth or Path(pth).suffix):
   118                  continue
   119              if Path(pth).is_absolute() or ".." in Path(pth).parts:
   120                  missing_in.append(f"{rj}: {pth} (absolute path or parent segment)")
   121                  continue
   122              # Inputs may be relative to the engine or its containing repository.
   123              bases = (Path(ctx.root), Path(ctx.root).parent)
   124              hit = any((b / pth).exists() for b in bases)
   125              if not hit and any(c in pth for c in "*?["):
   126                  hit = any(any(p.exists() for p in b.glob(pth)) for b in bases)
   127              if not hit:
   128                  missing_in.append(f"{rj}: {pth}")
   129          txt = " ".join(str(r.get(k, "")) for k in ("inputs", "ai_disclosure", "source", "licence"))
   130          if re.search(r"higgsfield", re.sub(r"\bno\s+higgsfield\b", "", txt, flags=re.I), re.I) and not r.get("job_ids"):
   131              job_bad.append(rj)
   132          if r.get("internal_rehearsal"):
   133              sc = str(r.get("scope", ""))
   134              if not rehearsal_scope(sc):
   135                  internal_bad.append(f"{rj}: scope does not say not for posting, or also says it may be posted")
   136              man = ctx.json(rj.replace("rights.json", "manifest.json"), {}) or {}
   137              if "postable" in man and man["postable"] is not False:
   138                  internal_bad.append(f"{rj}: rehearsal but manifest postable is {man['postable']}")
   139      parts.append(("each rights.json has inputs, source, licence, scope and AI disclosure, all non-empty", not bad, "; ".join(bad[:3])))
   140      parts.append(("every repo path named in a rights.json input exists", not missing_in, "; ".join(missing_in[:3])))
   141      parts.append(("a rights line that mentions Higgsfield names its job IDs", not job_bad, "; ".join(job_bad)))
   142      parts.append(("every rehearsal rights.json says it is not for posting, and its manifest agrees (postable false)", not internal_bad, "; ".join(internal_bad[:3])))
   143      vs = daylib.versions(ctx)
   144      parts.append(("Day 1 has at least v1 and v2", "v1" in vs and "v2" in vs, f"versions {vs}"))
   145      for v in vs:
   146          r = ctx.json(f"{O}/day01/{v}/rights.json", {}) or {}
   147          man = ctx.json(f"{O}/day01/{v}/manifest.json", {}) or {}
   148          parts.append((f"{v} the rights line is in the pack's own post-checklist and manifest", "Rights:" in ctx.text(f"{O}/day01/{v}/post-checklist.md") and bool(man.get("rights")),
   149                        f"manifest rights {str(man.get('rights'))[:40]}"))
   150      return ctx.all_of(parts)

hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG5|Higgsfield' 01-plan/RUBRIC.md 08-audit/findings.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 2407ms:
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

 succeeded in 1661ms:
01-plan/RUBRIC.md:28:| HG5 | Rights line on every shipped asset | Every file in `O/` that a person could post has a `rights.json` with inputs, source, licence, scope and AI disclosure. | `A/checks/HG5.json` | CMD |
01-plan/RUBRIC.md:40:| A1 | 2 | `engine doctor` exits 0 and prints versions that match `02-stack/versions.lock.json`: HyperFrames 0.9.70, ffmpeg 9.0.2, whisper-cli large-v3-turbo, Higgsfield 1.2.2, `claude`, `codex`, `agy`. It reports tone-map support yes or no, and runs a `hyperframes diff` against a golden render. | `A/checks/A1.json`, `02-stack/versions.lock.json` | CMD |
01-plan/RUBRIC.md:42:| A3 | 3 | Every run folder has `manifest.json` with run_id, pipeline, input and output SHA-256, models, prompt versions, tool versions, Higgsfield jobs, `ai_generated` and a rights block. Re-hashing every listed file matches. A file edited after the run fails. | `A/checks/A3.json`, `O/manifest.json` | CMD |
08-audit/findings.jsonl:14:{"fix":"`extra` keys that collide with any manifest field (or `content_digest`) raise `ManifestError`; the final document is scanned for banned model ids (covers `models`, Higgsfield jobs and `extra`).","id":"P01-W5","package":"P01","severity":"WARN","source":"08-audit/reviews/P01-fixes.md","status":"fixed","title":"manifest.py:163 `extra` overwrites validated fields","verdict":"REAL"}
08-audit/findings.jsonl:337:{"file":"08-audit/checks/D1.py","finding_ids":["R052"],"fix":"Manifest must name role source-footage inputs; ffprobe must find a video stream in each and each must re-hash. The 3-minute minimum belongs to HG5, not the D1 row.","id":"P13-D1-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md","status":"fixed","title":"original footage not proven","verdict
08-audit/findings.jsonl:405:{"file":"08-audit/checks/E4.py","finding_ids":["R101","R287","R477","R651"],"fix":"Caps must be 300 a week and 150 a package. Recomputed from data/spend.jsonl: Higgsfield credits per ISO week must be 300 or less, and the clip's package total 150 or less. A Higgsfield row not in credit/credits, without a numeric amount or with no timezone-aware created_at fails the part. Verify: 2026-W47 22.5; P07 
08-audit/findings.jsonl:464:{"file":"08-audit/checks/HG5.py","finding_ids":["R134","R690"],"fix":"The scan now also covers .eml, .html/.htm, .jsonld, .xml, .txt, .vtt and .srt anywhere under O (only the per-version review.html and the top-level planning calendar.html are internal). The run covers 237 files, all with a rights.json.","id":"P13-HGb-5.1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transc
08-audit/findings.jsonl:465:{"file":"08-audit/checks/HG5.py","finding_ids":["R513","R135"],"fix":"An evidence path is excluded only when it resolves inside 07-outputs/acceptance-01/day01/seeded/ with no '..'. Any other declared path (for example v1/final-9x16.mp4) stays in the rights scan.","id":"P13-HGb-5.2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md; 08-audit/chec
08-audit/findings.jsonl:466:{"file":"08-audit/checks/HG5.py","finding_ids":["R339","R136","R700"],"fix":"inputs must be a non-empty list of non-blank strings, and the other fields must be non-blank strings. A path must exist exactly; a glob runs only when the input itself writes '*'; '..' is refused; BRIEF.md is now checked. The lookup in the enclosing repo stays, because sell/, research/ and BRIEF.md really live one level a
08-audit/findings.jsonl:467:{"file":"08-audit/checks/HG5.py","finding_ids":["R338","R696"],"fix":"The regex is now grouped (not ... post/publish, a whole-word 'internal' or 'never posted'). A scope that also says it may be posted (approved/ready/cleared to post, post to the grid/feed/...) fails. A manifest with no postable key is still accepted: the aeo, email, product and learning manifests have no such key, and the rubric 
08-audit/findings.jsonl:468:{"file":"08-audit/checks/HG5.py","finding_ids":["R521","R701","R342"],"fix":"The check now requires v1 and v2 and loops over daylib.versions(ctx). A negated 'no Higgsfield' no longer triggers the job-ID rule. R342's eml and seeded points are fixed in 5.1 and 5.2. Comparing manifest.rights to rights.json is not asked by HG5.","id":"P13-HGb-5.5","package":"P13","severity":"BLOCK","source":"08-audit/
08-audit/findings.jsonl:472:{"file":"08-audit/checks/HG6.py","finding_ids":["R689","R138","R329"],"fix":"The check now scans every generated clip under assets/generated (a folder with job.json) on 5 decoded frames, and every Day 1 version on 4 frames. Every Higgsfield job named in any manifest under O must be one of the scanned clips. Product films and stills are code-rendered with real dashboard captures; their only generat
08-audit/findings.jsonl:628:{"file":"08-audit/checks/HG5.py","fix":"HG5 counts .md as postable; it now fails honestly on 07-outputs/acceptance-01/week (no rights.json).","id":"P13S-B11","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Rights inventory excludes Markdown","verdict":"Real"}

codex
I’m applying the Karpathy review guidelines to keep findings tied to observable failures. HG5 checks asset coverage, rights metadata and rehearsal scope; I’ll test each path and exclude issues already tracked.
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
exec
/bin/zsh -c 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/findings.jsonl 460 470' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -c 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 01-plan/RUBRIC.md 1 38' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -c 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/daylib.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/ctx.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/findings.jsonl 620 638' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 798ms:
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

 succeeded in 1484ms:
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

hook: PreToolUse Completed
 succeeded in 2000ms:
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

hook: PreToolUse Completed
 succeeded in 1490ms:
   620  {"file":"03-pipelines/verify/codegate.py","fix":"Session authenticated against the Codex session store (id, model, read-only, completed, final message equal).","id":"P13S-B3","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Reviewer identity from editable transcript text","verdict":"Real"}
   621  {"file":"03-pipelines/verify/codegate.py","fix":"confirm_transcript is required: a Sol session whose final message names the token of the final bytes and ends VERDICT: CLEAN.","id":"P13S-B4","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"fixed-after-escalation skips the exact-byte token","verdict":"Real"}
   622  {"file":"08-audit/checks/HG9.py","fix":"Real, not closable here: the reviewed-file manifests must come from the P01-P12 reviews made at the time; writing them now would be a made-up binding. Stays open as P13-HGb-9.3.","id":"P13S-B5","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"open","title":"P01-P12 reviews have no reviewed-source manifest","verdict":"Real, tracked"}
   623  {"file":"03-pipelines/verify/astra.py","fix":"evidence_digest hashes every tree offered to Astra.","id":"P13S-B6","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Astra freshness omits offered evidence","verdict":"Real"}
   624  {"file":"03-pipelines/verify/decisions.py","fix":"digest_for binds id, rubric, what, sorted who and files.","id":"P13S-B7","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Approval digest omits the approved statement","verdict":"Real"}
   625  {"file":"03-pipelines/verify/daylib.py","fix":"capmeasure.py measures safe zone, font, contrast and onset from the final.","id":"P13S-B8","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"QC trusts producer pass fields","verdict":"Real"}
   626  {"file":"03-pipelines/verify/checklib.py","fix":"_judge_from_ballot validates six dimensions, bounds, forced ranking and citations; pack authenticated by ledger.","id":"P13S-B9","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Ballot recomputation skips schema","verdict":"Real"}
   627  {"file":"03-pipelines/verify/checklib.py","fix":"panel_part(examples=) needs the newest pack whose candidate digest equals each shipped asset; C2, C4, G1, G2 pass examples.","id":"P13S-B10","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Panel not tied to the delivered example","verdict":"Real"}
   628  {"file":"08-audit/checks/HG5.py","fix":"HG5 counts .md as postable; it now fails honestly on 07-outputs/acceptance-01/week (no rights.json).","id":"P13S-B11","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Rights inventory excludes Markdown","verdict":"Real"}
   629  {"file":"08-audit/checks/HG8.py","fix":"HG8 runs a second pass with Ctx.nocache and an empty A and compares.","id":"P13S-B12","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"HG8 empty rebuild inferred from refreshed records","verdict":"Real"}
   630  {"file":"03-pipelines/verify/astra.py","fix":"scrub_transcript uses secrets_scan.redact; ctx.redact_argv hides the value after a credential flag.","id":"P13S-B13","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Transcript scrubbing omits assigned secrets; Cmd.record keeps --password value","verdict":"Real"}
   631  {"file":"03-pipelines/verify/findings.py","fix":"Duplicate disposition ids become open BLOCK rows; counts are of distinct ids.","id":"P13S-B14","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Reconciliation compares counts","verdict":"Real"}
   632  {"file":"08-audit/checks/HG4.py","fix":"HG4 parses the pilot receipts and fails on a connection to an address a denied host resolved to; it is red now.","id":"P13S-B15","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"HG4 ignores pilot network evidence","verdict":"Real"}
   633  {"file":"03-pipelines/verify/runner.py","fix":"flock on 08-audit/verify/run.lock; the CLI exits 2.","id":"P13S-W1","package":"P13S","severity":"WARN","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"No run-wide lock","verdict":"Real"}
   634  {"file":"03-pipelines/verify/decisions.py","fix":"post_card passes envsafe.tool_env().","id":"P13S-W2","package":"P13S","severity":"WARN","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"post_card inherits the environment","verdict":"Real"}
   635  {"file":"08-audit/checks/I4.py","fix":"ctx.sha on scorecard, transcripts, receipts; ctx.art on the comparison; index lists A/checks/*.md.","id":"P13S-W3","package":"P13S","severity":"WARN","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"I4 reads evidence outside tracking","verdict":"Real"}
   636  {"file":"03-pipelines/verify/tests/test_verify.py","fix":"89 tests: run_all on an isolated root, run lock, CLI exit codes, external approvals.","id":"P13S-W4","package":"P13S","severity":"WARN","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"No run_all or CLI tests","verdict":"Real"}
   637  {"file":"08-audit/checks/E4.py","fix":"JevLib tests now take `store=` (a temp root); `jevlib.ask(..., store=)`. 59 stills tests pass and `data/runs.jsonl` does not grow when they run; 30 rows the old tests wrote were removed.","id":"P13-E4-29","package":"P13","severity":"BLOCK","source":"08-audit/reviews/FIXLOOP.md","status":"fixed","title":"Fixed: stills tests no longer log Jev calls into the real runs.jsonl","verdict":"Real, fixed"}
   638  {"file":"08-audit/checks/F1.py","fix":"`stills/check.py` files gate keeps a set of bad files and goes on; test `test_a_broken_cover_does_not_hide_the_slide_gates`. cover-02 redesigned and re-audited (15 of 15 gates).","id":"P13-F1-stills-gates","package":"P13","severity":"BLOCK","source":"08-audit/reviews/FIXLOOP.md","status":"fixed","title":"Fixed: a bad cover no longer hides the slide gates","verdict":"Real, fixed"}

exec
/bin/zsh -c 'ls -a' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 2327ms:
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
   300          key = (tuple(argv), "", tuple(sorted((env or {}).items())))
   301          with self.shared._lock:
   302              if key in self.shared._cmds:
   303                  return
   304              self.shared._cmds[key] = self.shared.pool.submit(self._run, argv, timeout, None, env)
   305  
   306      def engine(self, *args: str, timeout: int = 300, env: dict | None = None, cache: bool = True) -> Cmd:
   307          return self.sh([str(self.root / "bin" / "engine"), "--root", str(self.root), *args], timeout=timeout,
   308                         env=env, cache=cache)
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

 succeeded in 193ms:
.
..
.gitignore
.pytest_cache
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
/bin/zsh -c 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py ../BRIEF.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -c 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/ctx.py 96 245' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c 'ls 03-pipelines/verify/tests 08-audit/checks' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -c 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py ../AGENTS.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 475ms:
03-pipelines/verify/tests:
__init__.py
__pycache__
test_decision_ticks.py
test_verify.py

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

hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG5|rights|rehearsal_scope|input_path' 03-pipelines/verify/tests/test_verify.py 03-pipelines/verify/runner.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 2047ms:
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

 succeeded in 1921ms:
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

 succeeded in 2522ms:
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

 succeeded in 820ms:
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
exec
/bin/zsh -c 'ls 07-outputs/acceptance-01 07-outputs/acceptance-01/day01/v1 07-outputs/acceptance-01/day01/seeded' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'def all_of|def passed|def failed|def waiting' 03-pipelines/verify/ctx.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -c 'ls -R 08-audit/checks/reviews' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -c 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /Users/zero-suminc./.codex/skills/typesafe-jev/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 449ms:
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

07-outputs/acceptance-01/day01/seeded:
planted-secret-frame.png
planted-secret-masked.png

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

 succeeded in 277ms:
A1.json
A2.json
A3.json
A4.json
B1.json
B2.json
B3.json
B4.json
B5.json
C1.json
C2.json
C3.json
C4.json
D1.json
D2.json
D3.json
D4.json
D5.json
D6.json
D7.json
D8.json
E1.json
E2.json
E3.json
E4.json
F1.json
F2.json
G1.json
G2.json
H1.json
H2.json
HG1.json
HG2.json
HG3.json
HG4.json
HG5.json
HG6.json
HG7.json
HG8.json
HG9.json
I1.json
I2.json
I3.json
I4.json
J1.json
K1.json
_core.json
transcripts

08-audit/checks/reviews/transcripts:
P11-sol.exit
P11-sol.md
audit-carbon-A.exit
audit-carbon-A.md
audit-carbon-B.exit
audit-carbon-B.md
audit-carbon-C.exit
audit-carbon-C.md
audit-carbon-D.exit
audit-carbon-D.md
audit-carbon-E.exit
audit-carbon-E.md
audit-carbon-FG.exit
audit-carbon-FG.md
audit-carbon-HGa.exit
audit-carbon-HGa.md
audit-carbon-HGb.exit
audit-carbon-HGb.md
audit-carbon-HI.exit
audit-carbon-HI.md
audit-carbon-JK.exit
audit-carbon-JK.md
audit-carbon-core-a.exit
audit-carbon-core-a.md
audit-carbon-core-b.exit
audit-carbon-core-b.md
audit-deepseek-A.exit
audit-deepseek-A.md
audit-deepseek-B.exit
audit-deepseek-B.md
audit-deepseek-C.exit
audit-deepseek-C.md
audit-deepseek-D.exit
audit-deepseek-D.md
audit-deepseek-E.exit
audit-deepseek-E.md
audit-deepseek-FG.exit
audit-deepseek-FG.md
audit-deepseek-HGa.exit
audit-deepseek-HGa.md
audit-deepseek-HGb.exit
audit-deepseek-HGb.md
audit-deepseek-HI.exit
audit-deepseek-HI.md
audit-deepseek-JK.exit
audit-deepseek-JK.md
audit-deepseek-core-a.exit
audit-deepseek-core-a.md
audit-deepseek-core-b.exit
audit-deepseek-core-b.md
audit-grok-A.exit
audit-grok-A.md
audit-grok-B.exit
audit-grok-B.md
audit-grok-C.exit
audit-grok-C.md
audit-grok-D.exit
audit-grok-D.md
audit-grok-E.exit
audit-grok-E.md
audit-grok-FG.exit
audit-grok-FG.md
audit-grok-HGa.exit
audit-grok-HGa.md
audit-grok-HGb.exit
audit-grok-HGb.md
audit-grok-HI.exit
audit-grok-HI.md
audit-grok-JK.exit
audit-grok-JK.md
audit-grok-core-a.exit
audit-grok-core-a.md
audit-grok-core-b.exit
audit-grok-core-b.md
confirm-A.exit
confirm-A.md
confirm-B.exit
confirm-B.md
confirm-C.exit
confirm-C.md
confirm-D.exit
confirm-D.md
confirm-E.exit
confirm-E.md
confirm-FG.exit
confirm-FG.md
confirm-HGb.exit
confirm-HGb.md
confirm-HI.exit
confirm-HI.md
confirm-core.exit
confirm-core.md
r2-A.exit
r2-A.md
r2-B.exit
r2-B.md
r2-C.exit
r2-C.md
r2-D.exit
r2-D.md
r2-E.exit
r2-E.md
r2-FG.exit
r2-FG.md
r2-HGa.exit
r2-HGa.md
r2-HGb.exit
r2-HGb.md
r2-HI.exit
r2-HI.md
r3-HI.exit
r3-HI.md
r4-I.exit
r4-I.md
round1-A.exit
round1-A.md
round1-B.exit
round1-B.md
round1-C.exit
round1-C.md
round1-D.exit
round1-D.md
round1-E.exit
round1-E.md
round1-FG.exit
round1-FG.md
round1-HGa.exit
round1-HGa.md
round1-HGb.exit
round1-HGb.md
round1-HI.exit
round1-HI.md
round1-JK.exit
round1-JK.md
round1-core-a.exit
round1-core-a.md
round1-core-b.exit
round1-core-b.md
s1-A1.exit
s1-A1.md
s1-A2.exit
s1-A2.md
s1-A3.exit
s1-A3.md
s1-A4.exit
s1-A4.md
s1-B1.exit
s1-B1.md
s1-B2.exit
s1-B2.md
s1-B3.exit
s1-B3.md
s1-B4.exit
s1-B4.md
s1-B5.exit
s1-B5.md
s1-C1.exit
s1-C1.md
s1-C2.exit
s1-C2.md
s1-C3.exit
s1-C3.md
s1-C4.exit
s1-C4.md
s1-D1.exit
s1-D1.md
s1-D2.exit
s1-D2.md
s1-D3.exit
s1-D3.md
s1-D4.exit
s1-D4.md
s1-D5.exit
s1-D5.md
s1-D6.exit
s1-D6.md
s1-D7.exit
s1-D7.md
s1-D8.exit
s1-D8.md
s1-E1.exit
s1-E1.md
s1-E2.exit
s1-E2.md
s1-E3.exit
s1-E3.md
s1-E4.exit
s1-E4.md
s1-F1.exit
s1-F1.md
s1-F2.exit
s1-F2.md
s1-G1.exit
s1-G1.md
s1-G2.exit
s1-G2.md
s1-H1.exit
s1-H1.md
s1-H2.exit
s1-H2.md
s1-HG1.exit
s1-HG1.md
s1-HG2.exit
s1-HG2.md
s1-HG3.exit
s1-HG3.md
s1-HG4.exit
s1-HG4.md
s1-HG5.exit
s1-HG5.md
s1-HG6.exit
s1-HG6.md
s1-HG7.exit
s1-HG7.md
s1-HG8.exit
s1-HG8.md
s1-HG9.exit
s1-HG9.md
s1-I1.exit
s1-I1.md
s1-I2.exit
s1-I2.md
s1-I3.exit
s1-I3.md
s1-I4.exit
s1-I4.md
s1-J1.exit
s1-J1.md
s1-K1.exit
s1-K1.md
s1-core.exit
s1-core.md
t1-A1.exit
t1-A1.md
t1-A2.exit
t1-A2.md
t1-A3.exit
t1-A3.md
t1-A4.exit
t1-A4.md
t1-B1.exit
t1-B1.md
t1-B2.exit
t1-B2.md
t1-B3.exit
t1-B3.md
t1-B4.exit
t1-B4.md
t1-B5.exit
t1-B5.md
t1-C1.exit
t1-C1.md
t1-C2.exit
t1-C2.md
t1-C3.exit
t1-C3.md
t1-C4.exit
t1-C4.md
t1-D1.exit
t1-D1.md
t1-D2.exit
t1-D2.md
t1-D3.exit
t1-D3.md
t1-D4.exit
t1-D4.md
t1-D5.exit
t1-D5.md
t1-D6.exit
t1-D6.md
t1-D7.exit
t1-D7.md
t1-D8.exit
t1-D8.md
t1-E1.exit
t1-E1.md
t1-E2.exit
t1-E2.md
t1-E3.exit
t1-E3.md
t1-E4.exit
t1-E4.md
t1-F1.exit
t1-F1.md
t1-F2.exit
t1-F2.md
t1-G1.exit
t1-G1.md
t1-G2.exit
t1-G2.md
t1-H1.exit
t1-H1.md
t1-H2.exit
t1-H2.md
t1-HG1.exit
t1-HG1.md
t1-HG2.exit
t1-HG2.md
t1-HG3.exit
t1-HG3.md
t1-HG4.exit
t1-HG4.md
t1-HG5.exit
t1-HG5.md
t1-HG6.exit
t1-HG6.md
t1-HG7.exit
t1-HG7.md
t1-HG8.exit
t1-HG8.md
t1-HG9.exit
t1-HG9.md
t1-I1.exit
t1-I1.md
t1-I2.exit
t1-I2.md
t1-I3.exit
t1-I3.md
t1-I4.exit
t1-I4.md
t1-J1.exit
t1-J1.md
t1-K1.exit
t1-K1.md
t2-A1.exit
t2-A1.md
t2-A2.exit
t2-A2.md
t2-A3.exit
t2-A3.md
t2-A4.exit
t2-A4.md
t2-B1.exit
t2-B1.md
t2-B2.exit
t2-B2.md
t2-B3.exit
t2-B3.md
t2-B5.exit
t2-B5.md
t2-C2.exit
t2-C2.md
t2-HG4.exit
t2-HG4.md
t2-HG5.exit
t2-HG5.md
t2-J1.exit
t2-J1.md
t2-K1.exit
t2-K1.md
t3-A1.exit
t3-A1.md
t3-A2.exit
t3-A2.md
t3-A3.exit
t3-A3.md
t3-A4.exit
t3-A4.md
t3-B5.exit
t3-B5.md
t3-C2.exit
t3-C2.md
t3-HG5.md
t4-A1.exit
t4-A1.md
t4-A2.exit
t4-A2.md
t4-A4.exit
t4-A4.md
t4-C2.exit
t4-C2.md

hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG5|rehearsal_scope|internal_rehearsal|rights.json' 03-pipelines/verify/tests/*.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 759ms:
03-pipelines/verify/ctx.py:320:    def passed(self, observed: str, **kw) -> dict:
03-pipelines/verify/ctx.py:323:    def failed(self, observed: str, blocker: str | None = None, **kw) -> dict:
03-pipelines/verify/ctx.py:326:    def waiting(self, observed: str, who: str, **kw) -> dict:
03-pipelines/verify/ctx.py:331:    def all_of(self, parts: list[tuple[str, bool, str]], **kw) -> dict:

 succeeded in 1948ms:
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

 succeeded in 1693ms:
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c 'git config --get remote.origin.url' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 307ms:
git@github.com:ZeroSum-Solutions/zs-agent-business.git

codex
The tracked fixes cover the earlier Markdown, seeded-evidence and two-version issues. I’m now checking extension-based exclusions and valid rights records in temporary fixtures, without running the engine or changing repo files.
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
exec
/bin/zsh -c 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/reviews/transcripts/t3-HG5.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/ctx.py 305 355' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -c 'ls 08-audit 03-pipelines/verify 03-pipelines' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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
findings.py
index.py
runner.py
tests
vrubric.py

08-audit:
acceptance-01
checks
findings.jsonl
gate-tests
judge-runs
reviews
status_page.py
verify

hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG5|rehearsal_scope|internal_rehearsal|rights' 01-plan/SPEC.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 07-outputs/acceptance-01/day01/v1/rights.json' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 804ms:
   305  
   306      def engine(self, *args: str, timeout: int = 300, env: dict | None = None, cache: bool = True) -> Cmd:
   307          return self.sh([str(self.root / "bin" / "engine"), "--root", str(self.root), *args], timeout=timeout,
   308                         env=env, cache=cache)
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

 succeeded in 1854ms:
     1  Reading additional input from stdin...
     2  OpenAI Codex v0.170.0
     3  --------
     4  workdir: /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
     5  model: gpt-6.1-sol
     6  provider: openai
     7  approval: never
     8  sandbox: read-only
     9  reasoning effort: xhigh
    10  reasoning summaries: none
    11  session id: 01a1f83a-1615-75a1-8899-cd04ff62fe4e
    12  --------
    13  user
    14  You are the independent code reviewer (gate CODE) for the acceptance verifier of the ZS Marketing Engine. Your cwd is the engine root. Read-only: do not edit anything and write nothing outside /tmp.
    15  Files under review:
    16  - 08-audit/checks/HG5.py
    17  OUTPUT HYGIENE (hard rule): your whole session is stored and scanned for credential-shaped strings, and a hit voids the review. Source files here hold fake keys, tokens, passwords and card numbers as test fixtures. Read every file under review, every test and every data file ONLY through the masking reader: `python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py <file> [startline endline]` (numbered lines) and `python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep <regex> <file>...` (search). Never use cat, sed, head, tail, rg, grep, awk or python open() on a repo file, except to run `shasum -a 256 <file>`, `wc` and `ls`. Never write a key, token, password or card-like string in your answer, not even a fixture: say 'a key-shaped fixture on line N'. The reader prints [masked:N] where it hid one; treat it as an opaque value.
    18  Context: 01-plan/RUBRIC.md is the rubric; a check file `08-audit/checks/<ID>.py` defines run(ctx) and returns ctx.all_of(parts); the framework is 03-pipelines/verify/ (runner.py, ctx.py, checklib.py, codegate.py, daylib.py, capmeasure.py, astra.py). Scoring is all or nothing per row. A check must recompute from bytes and must not trust a pipeline's own report. It must never send, post or spend. Rows that need a person (HUMAN) must return waiting, never pass; the machine half of a HUMAN row may pass its machine parts.
    19  08-audit/findings.jsonl lists limitations that are already known and tracked (status open or tracked, with the file named in `file`). Do not report a defect that is already listed there for the same file and cause; report only new defects and any listed item that is wrongly marked fixed.
    20  Review each file for: (1) false pass: a vacuous truth (an empty list passes, a regex that matches too much, a path that exists but is not verified, a swallowed exception, a cached or stale value, an or that hides a failure); (2) false fail or crash on true input; (3) whether it proves what the rubric row asks and whether the planted tests are real; (4) any command that could write outside a temp dir, spend money, call api.anthropic.com or api.openai.com, or post to a real person. Verify every finding against the code before you report it; do not report style.
    21  Output: findings, one per line, in the form `- BLOCK|WARN|NIT [relative/path:line]: defect, and what input makes the check give the wrong answer. Fix: one sentence.` BLOCK = a wrong pass, or a crash or wrong fail that misleads the score. WARN = a weaker check than the rubric asks. Then, for every file listed, run `shasum -a 256 <file>` and print one line `TOKEN <relative/path>@<first 16 hex of the sha256>`. If you have no BLOCK and no WARN, the message must contain no finding lines (write `No findings.`), and the last line must be `VERDICT: CLEAN`; otherwise the last line is `VERDICT: FINDINGS`.
    22  codex
    23  I’ll read HG5, the rubric and verifier framework through the masking reader, then check for scoring errors and compare them with tracked findings.
    24  hook: PreToolUse
    25  hook: PreToolUse
    26  hook: PreToolUse Completed
    27  hook: PreToolUse Completed
    28  exec
    29  /bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /Users/zero-suminc./.codex/plugins/cache/openai-curated-remote/superpowers/7.0.1/skills/using-superpowers/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
    30   succeeded in 2446ms:
    31       1  ---
    32       2  name: using-superpowers
    33       3  description: Use when starting any conversation - establishes how to find and use skills, requiring skill invocation before ANY response including clarifying questions
    34       4  ---
    35       5  
    36       6  <SUBAGENT-STOP>
    37       7  If you were dispatched as a subagent to execute a specific task, ignore this skill.
    38       8  </SUBAGENT-STOP>
    39       9  
    40      10  <EXTREMELY-IMPORTANT>
    41      11  If you think there is even a 1% chance a skill might apply to what you are doing, you ABSOLUTELY MUST invoke the skill.
    42      12  
    43      13  IF A SKILL APPLIES TO YOUR TASK, YOU DO NOT HAVE A CHOICE. YOU MUST USE IT.
    44      14  
    45      15  This is not negotiable. You cannot rationalize your way out of this.
    46      16  </EXTREMELY-IMPORTANT>
    47      17  
    48      18  ## The Rule
    49      19  
    50      20  **Invoke relevant or requested skills BEFORE any response or action** — including clarifying questions, exploring the codebase, or checking files. If it turns out wrong for the situation, you don't have to use it.
    51      21  
    52      22  **Before entering plan mode:** if you haven't already brainstormed, invoke the brainstorming skill first.
    53      23  
    54      24  Then announce "Using [skill] to [purpose]" and follow the skill exactly. If it has a checklist, create a todo per item.
    55      25  
    56      26  ## Skill Priority
    57      27  
    58      28  When multiple skills apply, process skills come first — they set the approach, then implementation skills (frontend-design, etc.) carry it out. Brainstorming and systematic-debugging are Superpowers' most common process skills, but the rule holds for any of them.
    59      29  
    60      30  - "Let's build X" → superpowers:brainstorming first, then implementation skills.
    61      31  - "Fix this bug" → superpowers:systematic-debugging first, then domain skills.
    62      32  
    63      33  ## Red Flags
    64      34  
    65      35  These thoughts mean STOP—you're rationalizing:
    66      36  
    67      37  | Thought | Reality |
    68      38  |---------|---------|
    69      39  | "This is just a simple question" | Questions are tasks. Check for skills. |
    70      40  | "I need more context first" | Skill check comes BEFORE clarifying questions. |
    71      41  | "Let me explore the codebase first" | Skills tell you HOW to explore. Check first. |
    72      42  | "I can check git/files quickly" | Files lack conversation context. Check for skills. |
    73      43  | "Let me gather information first" | Skills tell you HOW to gather information. |
    74      44  | "This doesn't need a formal skill" | If a skill exists, use it. |
    75      45  | "I remember this skill" | Skills evolve. Read current version. |
    76      46  | "This doesn't count as a task" | Action = task. Check for skills. |
    77      47  | "The skill is overkill" | Simple things become complex. Use it. |
    78      48  | "I'll just do this one thing first" | Check BEFORE doing anything. |
    79      49  | "This feels productive" | Undisciplined action wastes time. Skills prevent this. |
    80      50  | "I know what that means" | Knowing the concept ≠ using the skill. Invoke it. |
    81      51  
    82      52  ## Platform Adaptation
    83      53  
    84      54  If your harness appears here, read its reference file for special instructions:
    85      55  
    86      56  - Claude Code: `references/claude-code-tools.md`
    87      57  - Codex: `references/codex-tools.md`
    88      58  - Pi: `references/pi-tools.md`
    89      59  - Antigravity: `references/antigravity-tools.md`
    90      60  - Hermes Agent: `references/hermes-tools.md`
    91      61  - Muse: `references/muse-tools.md`
    92      62  
    93      63  ## User Instructions
    94      64  
    95      65  User instructions (CLAUDE.md, AGENTS.md, GEMINI.md, etc, direct requests) take precedence over skills, which in turn override default behavior. Only skip skill workflows or instructions when your human partner has explicitly told you to.
    96  
    97  2026-11-20T09:12:34.335959Z ERROR rmcp::transport::worker: worker quit with fatal: Transport channel closed, when Client(HttpRequest(HttpRequest("http/request failed: error sending request for url (http://127.0.0.1:11461/mcp)")))
    98  hook: PreToolUse
    99  hook: PreToolUse
   100  hook: PreToolUse
   101  hook: PreToolUse
   102  hook: PreToolUse
   103  hook: PreToolUse
   104  hook: PreToolUse
   105  hook: PreToolUse
   106  hook: PreToolUse Completed
   107  hook: PreToolUse Completed
   108  exec
   109  /bin/zsh -c 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG5.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
   110  hook: PreToolUse Completed
   111  hook: PreToolUse Completed
   112  hook: PreToolUse Completed
   113  hook: PreToolUse Completed
   114  exec
   115  /bin/zsh -c 'ls -a ..' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
   116   succeeded in 63ms:
   117  .
   118  ..
   119  .claude
   120  .git
   121  .gitignore
   122  AGENTS.md
   123  BRIEF.md
   124  CLAUDE.md
   125  README.md
   126  canvas
   127  docs
   128  market
   129  marketing-engine
   130  meeting
   131  plane
   132  plans
   133  research
   134  sell
   135  tools
   136  
   137  exec
   138  /bin/zsh -c 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /Users/zero-suminc./.codex/skills/karpathy-guidelines/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
   139   succeeded in 1809ms:
   140       1  """HG5: a rights line on every shipped asset. Walks every file under 07-outputs/acceptance-01 that a person could post (media, PDFs, AEO pages, email drafts and Markdown scripts and captions)
   141       2  and finds the nearest rights.json at or above its folder. Each rights.json must carry inputs, source, licence, scope and an AI disclosure,
   142       3  inputs that name repo paths must exist, generated clips must name their job IDs, and an internal rehearsal must say it is not for posting
   143       4  and match its manifest's postable flag. Files the pack declares as test evidence (seeded-tests.json) are excluded and counted."""
   144       5  import re
   145       6  from pathlib import Path
   146       7  
   147       8  from verify import daylib
   148       9  
   149      10  O = "07-outputs/acceptance-01"
   150      11  MEDIA = {".mp4", ".mov", ".webm", ".mkv", ".m4v", ".avi", ".mpeg", ".mpg", ".ogv",
   151      12           ".m4a", ".mp3", ".wav", ".aac", ".flac", ".ogg", ".oga", ".opus", ".aiff",
   152      13           ".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", ".avif", ".heic", ".heif", ".bmp", ".tif", ".tiff",
   153      14           ".pdf", ".docx", ".pptx", ".xlsx", ".zip"}
   154      15  # text a person could post or send: email drafts, web pages and their structured data and feeds, caption files
   155      16  POST_TEXT = {".eml", ".html", ".htm", ".xhtml", ".jsonld", ".xml", ".txt", ".vtt", ".srt", ".md", ".markdown", ".csv", ".tsv", ".rtf"}
   156      17  INTERNAL_DATA = {".json", ".jsonl", ".fp"}  # reports, manifests, ledgers and pipeline fingerprints
   157      18  # internal review pages that are never posted (the per-version review page and the top-level planning calendar)
   158      19  INTERNAL_FILES = {"review.html", "calendar.html", "day01/v1/review.html", "day01/v2/review.html", "day01/v3/review.html", "day01/.lock"}
   159      20  # seeded test fixtures live only in this folder; an evidence path anywhere else is not excluded
   160      21  SEEDED = "07-outputs/acceptance-01/day01/seeded/"
   161      22  FIELDS = ("inputs", "source", "licence", "scope", "ai_disclosure")
   162      23  ACTION = r"(?:post(?:ed|ing|able|s)?|publish(?:ed|ing|able)?|publication|upload(?:ed|ing|s)?|shar(?:e|ed|ing)|releas(?:e|ed|ing)|send(?:ing)?|sent|distribution)"
   163      24  PERMISSION = r"(?:approved|ready|cleared|ok|okay|fine|free|allowed|permitted|authori[sz]ed)"
   164      25  PROHIBITION = re.compile(
   165      26      rf"\b(?:not\s+(?:(?:yet\s+)?{PERMISSION}\s+(?:to|for)\s+|for\s+|to\s+)?|never\s+|no\s+(?:permission\s+to\s+)?|"
   166      27      rf"(?:do|may|can|must|should|will|shall|could|would)\s+not\s+|cannot\s+)(?:be\s+)?(?:public(?:ly)?\s+)?{ACTION}\b"
   167      28      rf"(?:\s*(?:,|and|or|/)\s*(?:public(?:ly)?\s+)?{ACTION}\b)*(?!\s+(?:restrictions?|prohibitions?|bans?|limits?)\b)|"
   168      29      rf"\b{ACTION}\s+(?:(?:is|are)\s+)?(?:not\s+{PERMISSION}|prohibited|forbidden|banned)\b", re.I)
   169      30  USAGE_RESTRICTION = re.compile(
   170      31      r"\b(?:no|not\s+for)\s+(?:commercial\s+use|resale|modifications?)\b"
   171      32      r"(?:\s+(?:(?:is|are)\s+)?(?:allowed|permitted))?(?=\s*(?:[.;,]|$|\band\b))", re.I)
   172      33  
   173      34  
   174      35  def input_path(value):
   175      36      """A trailing ' (note)' annotates a path; quote a literal path ending that way."""
   176      37      value = value.strip()
   177      38      if value.startswith(('"', "'", "`")):
   178      39          m = re.fullmatch(r"([\"'`])(.+?)\1(?:\s+\([^\n]*\))?", value)
   179      40          return m.group(2) if m else value
   180      41      return re.sub(r"\s+\([^()\n]*\)$", "", value)
   181      42  
   182      43  
   183      44  def rehearsal_scope(scope):
   184      45      scope = scope.casefold().replace("’", "'").replace("can't", "cannot").replace("won't", "will not")
   185      46      scope = re.sub(r"\b(\w+)n't\b", r"\1 not", scope)
   186      47      rest, prohibitions = PROHIBITION.subn(" ", scope)
   187      48      internal_only = re.search(r"\binternal(?:[ -]+(?:review|use|rehearsal))?[ -]+only\b|\bonly for internal\b", scope)
   188      49      rest = re.sub(r"\bbefore any public post\b", " ", rest)
   189      50      rest = USAGE_RESTRICTION.sub(" ", rest)
   190      51      # Unclassified publication clauses and leftover negation do not establish a prohibition.
   191      52      return bool(prohibitions or internal_only) and not re.search(
   192      53          rf"\b(?:{ACTION}|{PERMISSION}|not|never|no|without|except|unless)\b", rest)
   193      54  
   194      55  
   195      56  def run(ctx):
   196      57      parts = []
   197      58      base = ctx.path(O)
   198      59      ev = set()
   199      60      st = ctx.json(f"{O}/day01/seeded-tests.json", {}) or {}
   200      61      for t in st.get("tests", []):
   201      62          for e in t.get("evidence") or []:
   202      63              pe = f"{O}/day01/{e}"
   203      64              if isinstance(e, str) and pe.startswith(SEEDED) and ".." not in e:
   204      65                  ev.add(pe)
   205      66      files, unclassified = [], []
   206      67      directory_links = [O] if base.is_symlink() else []
   207      68      for p in sorted(base.rglob("*")):
   208      69          if p.is_symlink() and p.is_dir():
   209      70              directory_links.append(p.relative_to(ctx.root).as_posix())
   210      71              continue
   211      72          if not p.is_file() or p.name == ".DS_Store":
   212      73              continue
   213      74          rel = ctx.rel(p)
   214      75          relb = p.relative_to(base)
   215      76          if relb.as_posix() in INTERNAL_FILES or rel in ev:
   216      77              continue
   217      78          if p.suffix.lower() in MEDIA | POST_TEXT:
   218      79              files.append((p, rel))
   219      80          elif p.suffix.lower() not in INTERNAL_DATA:
   220      81              unclassified.append(rel)
   221      82      excluded = [r for r in ev if ctx.path(r).is_file()]
   222      83      parts.append(("no directory symlinks hide deliverables", not directory_links, f"directory symlinks {directory_links[:4]}"))
   223      84      parts.append(("every deliverable has a classified format", not unclassified, f"unclassified {unclassified[:4]}"))
   224      85      rights_by_dir = {}
   225      86      uncovered = []
   226      87      for p, rel in files:
   227      88          d = p.parent
   228      89          found = None
   229      90          while True:
   230      91              rj = d / "rights.json"
   231      92              if rj.is_file():
   232      93                  found = ctx.rel(rj)
   233      94                  break
   234      95              if d == base or base not in d.parents:
   235      96                  break
   236      97              d = d.parent
   237      98          if found:
   238      99              rights_by_dir.setdefault(found, []).append(rel)
   239     100          else:
   240     101              uncovered.append(rel)
   241     102      parts.append(("every postable file under 07-outputs/acceptance-01 has a rights.json at or above its folder", bool(files) and not uncovered,
   242     103                    f"{len(files)} postable files under {len(rights_by_dir)} rights files; {len(excluded)} declared test evidence; uncovered {uncovered[:4]}"))
   243     104      bad, internal_bad, missing_in, job_bad = [], [], [], []
   244     105      for rj, covered in sorted(rights_by_dir.items()):
   245     106          r = ctx.json(rj, {}) or {}
   246     107          ins = r.get("inputs")
   247     108          empty = [k for k in FIELDS if k != "inputs" and not (isinstance(r.get(k), str) and r.get(k).strip())]
   248     109          if not (isinstance(ins, list) and ins and all(isinstance(i, str) and i.strip() for i in ins)):
   249     110              empty.insert(0, "inputs")
   250     111          if empty:
   251     112              bad.append(f"{rj}: empty or malformed {empty}")
   252     113          for i in ins if isinstance(ins, list) else []:
   253     114              if not isinstance(i, str):
   254     115                  continue
   255     116              pth = input_path(i)
   256     117              if re.match(r"^[a-z][a-z0-9+.-]*://", pth, re.I) or not ("/" in pth or Path(pth).suffix):
   257     118                  continue
   258     119              if Path(pth).is_absolute() or ".." in Path(pth).parts:
   259     120                  missing_in.append(f"{rj}: {pth} (absolute path or parent segment)")
   260     121                  continue
   261     122              # Inputs may be relative to the engine or its containing repository.
   262     123              bases = (Path(ctx.root), Path(ctx.root).parent)
   263     124              hit = any((b / pth).exists() for b in bases)
   264     125              if not hit and any(c in pth for c in "*?["):
   265     126                  hit = any(any(p.exists() for p in b.glob(pth)) for b in bases)
   266     127              if not hit:
   267     128                  missing_in.append(f"{rj}: {pth}")
   268     129          txt = " ".join(str(r.get(k, "")) for k in ("inputs", "ai_disclosure", "source", "licence"))
   269     130          if re.search(r"higgsfield", re.sub(r"\bno\s+higgsfield\b", "", txt, flags=re.I), re.I) and not r.get("job_ids"):
   270     131              job_bad.append(rj)
   271     132          if r.get("internal_rehearsal"):
   272     133              sc = str(r.get("scope", ""))
   273     134              if not rehearsal_scope(sc):
   274     135                  internal_bad.append(f"{rj}: scope does not say not for posting, or also says it may be posted")
   275     136              man = ctx.json(rj.replace("rights.json", "manifest.json"), {}) or {}
   276     137              if "postable" in man and man["postable"] is not False:
   277     138                  internal_bad.append(f"{rj}: rehearsal but manifest postable is {man['postable']}")
   278     139      parts.append(("each rights.json has inputs, source, licence, scope and AI disclosure, all non-empty", not bad, "; ".join(bad[:3])))
   279     140      parts.append(("every repo path named in a rights.json input exists", not missing_in, "; ".join(missing_in[:3])))
   280     141      parts.append(("a rights line that mentions Higgsfield names its job IDs", not job_bad, "; ".join(job_bad)))
   281     142      parts.append(("every rehearsal rights.json says it is not for posting, and its manifest agrees (postable false)", not internal_bad, "; ".join(internal_bad[:3])))
   282     143      vs = daylib.versions(ctx)
   283     144      parts.append(("Day 1 has at least v1 and v2", "v1" in vs and "v2" in vs, f"versions {vs}"))
   284     145      for v in vs:
   285     146          r = ctx.json(f"{O}/day01/{v}/rights.json", {}) or {}
   286     147          man = ctx.json(f"{O}/day01/{v}/manifest.json", {}) or {}
   287     148          parts.append((f"{v} the rights line is in the pack's own post-checklist and manifest", "Rights:" in ctx.text(f"{O}/day01/{v}/post-checklist.md") and bool(man.get("rights")),
   288     149                        f"manifest rights {str(man.get('rights'))[:40]}"))
   289     150      return ctx.all_of(parts)
   290  
   291  hook: PreToolUse Completed
   292  hook: PreToolUse Completed
   293  exec
   294  /bin/zsh -c "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG5|Higgsfield' 01-plan/RUBRIC.md 08-audit/findings.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
   295   succeeded in 2407ms:
   296       1  ---
   297       2  name: karpathy-guidelines
   298       3  description: Behavioral guidelines to reduce common LLM coding mistakes. Use when writing, reviewing, or refactoring code to avoid overcomplication, make surgical changes, surface assumptions, and define verifiable success criteria.
   299       4  license: MIT
   300       5  ---
   301       6  
   302       7  # Karpathy Guidelines
   303       8  
   304       9  Behavioral guidelines to reduce common LLM coding mistakes, derived from [Andrej Karpathy's observations](https://x.com/karpathy/status/[masked:19]) on LLM coding pitfalls.
   305      10  
   306      11  **Tradeoff:** These guidelines bias toward caution over speed. For trivial tasks, use judgment.
   307      12  
   308      13  ## 1. Think Before Coding
   309      14  
   310      15  **Don't assume. Don't hide confusion. Surface tradeoffs.**
   311      16  
   312      17  Before implementing:
   313      18  - State your assumptions explicitly. If uncertain, ask.
   314      19  - If multiple interpretations exist, present them - don't pick silently.
   315      20  - If a simpler approach exists, say so. Push back when warranted.
   316      21  - If something is unclear, stop. Name what's confusing. Ask.
   317      22  
   318      23  ## 2. Simplicity First
   319      24  
   320      25  **Minimum code that solves the problem. Nothing speculative.**
   321      26  
   322      27  - No features beyond what was asked.
   323      28  - No abstractions for single-use code.
   324      29  - No "flexibility" or "configurability" that wasn't requested.
   325      30  - No error handling for impossible scenarios.
   326      31  - If you write 200 lines and it could be 50, rewrite it.
   327      32  
   328      33  Ask yourself: "Would a senior engineer say this is overcomplicated?" If yes, simplify.
   329      34  
   330      35  ## 3. Surgical Changes
   331      36  
   332      37  **Touch only what you must. Clean up only your own mess.**
   333      38  
   334      39  When editing existing code:
   335      40  - Don't "improve" adjacent code, comments, or formatting.
   336      41  - Don't refactor things that aren't broken.
   337      42  - Match existing style, even if you'd do it differently.
   338      43  - If you notice unrelated dead code, mention it - don't delete it.
   339      44  
   340      45  When your changes create orphans:
   341      46  - Remove imports/variables/functions that YOUR changes made unused.
   342      47  - Don't remove pre-existing dead code unless asked.
   343      48  
   344      49  The test: Every changed line should trace directly to the user's request.
   345      50  
   346      51  ## 4. Goal-Driven Execution
   347      52  
   348      53  **Define success criteria. Loop until verified.**
   349      54  
   350      55  Transform tasks into verifiable goals:
   351      56  - "Add validation" → "Write tests for invalid inputs, then make them pass"
   352      57  - "Fix the bug" → "Write a test that reproduces it, then make it pass"
   353      58  - "Refactor X" → "Ensure tests pass before and after"
   354      59  
   355      60  For multi-step tasks, state a brief plan:
   356      61  ```
   357      62  1. [Step] → verify: [check]
   358      63  2. [Step] → verify: [check]
   359      64  3. [Step] → verify: [check]
   360      65  ```
   361      66  
   362      67  Strong success criteria let you loop independently. Weak criteria ("make it work") require constant clarification.
   363  
   364   succeeded in 1661ms:
   365  01-plan/RUBRIC.md:28:| HG5 | Rights line on every shipped asset | Every file in `O/` that a person could post has a `rights.json` with inputs, source, licence, scope and AI disclosure. | `A/checks/HG5.json` | CMD |
   366  01-plan/RUBRIC.md:40:| A1 | 2 | `engine doctor` exits 0 and prints versions that match `02-stack/versions.lock.json`: HyperFrames 0.9.70, ffmpeg 9.0.2, whisper-cli large-v3-turbo, Higgsfield 1.2.2, `claude`, `codex`, `agy`. It reports tone-map support yes or no, and runs a `hyperframes diff` against a golden render. | `A/checks/A1.json`, `02-stack/versions.lock.json` | CMD |
   367  01-plan/RUBRIC.md:42:| A3 | 3 | Every run folder has `manifest.json` with run_id, pipeline, input and output SHA-256, models, prompt versions, tool versions, Higgsfield jobs, `ai_generated` and a rights block. Re-hashing every listed file matches. A file edited after the run fails. | `A/checks/A3.json`, `O/manifest.json` | CMD |
   368  08-audit/findings.jsonl:14:{"fix":"`extra` keys that collide with any manifest field (or `content_digest`) raise `ManifestError`; the final document is scanned for banned model ids (covers `models`, Higgsfield jobs and `extra`).","id":"P01-W5","package":"P01","severity":"WARN","source":"08-audit/reviews/P01-fixes.md","status":"fixed","title":"manifest.py:163 `extra` overwrites validated fields","verdict":"REAL"}
   369  08-audit/findings.jsonl:337:{"file":"08-audit/checks/D1.py","finding_ids":["R052"],"fix":"Manifest must name role source-footage inputs; ffprobe must find a video stream in each and each must re-hash. The 3-minute minimum belongs to HG5, not the D1 row.","id":"P13-D1-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md","status":"fixed","title":"original footage not proven","verdict
   370  08-audit/findings.jsonl:405:{"file":"08-audit/checks/E4.py","finding_ids":["R101","R287","R477","R651"],"fix":"Caps must be 300 a week and 150 a package. Recomputed from data/spend.jsonl: Higgsfield credits per ISO week must be 300 or less, and the clip's package total 150 or less. A Higgsfield row not in credit/credits, without a numeric amount or with no timezone-aware created_at fails the part. Verify: 2026-W47 22.5; P07 
   371  08-audit/findings.jsonl:464:{"file":"08-audit/checks/HG5.py","finding_ids":["R134","R690"],"fix":"The scan now also covers .eml, .html/.htm, .jsonld, .xml, .txt, .vtt and .srt anywhere under O (only the per-version review.html and the top-level planning calendar.html are internal). The run covers 237 files, all with a rights.json.","id":"P13-HGb-5.1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transc
   372  08-audit/findings.jsonl:465:{"file":"08-audit/checks/HG5.py","finding_ids":["R513","R135"],"fix":"An evidence path is excluded only when it resolves inside 07-outputs/acceptance-01/day01/seeded/ with no '..'. Any other declared path (for example v1/final-9x16.mp4) stays in the rights scan.","id":"P13-HGb-5.2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md; 08-audit/chec
   373  08-audit/findings.jsonl:466:{"file":"08-audit/checks/HG5.py","finding_ids":["R339","R136","R700"],"fix":"inputs must be a non-empty list of non-blank strings, and the other fields must be non-blank strings. A path must exist exactly; a glob runs only when the input itself writes '*'; '..' is refused; BRIEF.md is now checked. The lookup in the enclosing repo stays, because sell/, research/ and BRIEF.md really live one level a
   374  08-audit/findings.jsonl:467:{"file":"08-audit/checks/HG5.py","finding_ids":["R338","R696"],"fix":"The regex is now grouped (not ... post/publish, a whole-word 'internal' or 'never posted'). A scope that also says it may be posted (approved/ready/cleared to post, post to the grid/feed/...) fails. A manifest with no postable key is still accepted: the aeo, email, product and learning manifests have no such key, and the rubric 
   375  08-audit/findings.jsonl:468:{"file":"08-audit/checks/HG5.py","finding_ids":["R521","R701","R342"],"fix":"The check now requires v1 and v2 and loops over daylib.versions(ctx). A negated 'no Higgsfield' no longer triggers the job-ID rule. R342's eml and seeded points are fixed in 5.1 and 5.2. Comparing manifest.rights to rights.json is not asked by HG5.","id":"P13-HGb-5.5","package":"P13","severity":"BLOCK","source":"08-audit/
   376  08-audit/findings.jsonl:472:{"file":"08-audit/checks/HG6.py","finding_ids":["R689","R138","R329"],"fix":"The check now scans every generated clip under assets/generated (a folder with job.json) on 5 decoded frames, and every Day 1 version on 4 frames. Every Higgsfield job named in any manifest under O must be one of the scanned clips. Product films and stills are code-rendered with real dashboard captures; their only generat
   377  08-audit/findings.jsonl:628:{"file":"08-audit/checks/HG5.py","fix":"HG5 counts .md as postable; it now fails honestly on 07-outputs/acceptance-01/week (no rights.json).","id":"P13S-B11","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Rights inventory excludes Markdown","verdict":"Real"}
   378  
   379  codex
   380  I’m applying the Karpathy review guidelines to keep findings tied to observable failures. HG5 checks asset coverage, rights metadata and rehearsal scope; I’ll test each path and exclude issues already tracked.
   381  hook: PreToolUse
   382  hook: PreToolUse
   383  hook: PreToolUse
   384  hook: PreToolUse
   385  hook: PreToolUse
   386  hook: PreToolUse
   387  hook: PreToolUse
   388  hook: PreToolUse
   389  hook: PreToolUse
   390  hook: PreToolUse
   391  hook: PreToolUse
   392  hook: PreToolUse
   393  hook: PreToolUse Completed
   394  hook: PreToolUse Completed
   395  hook: PreToolUse Completed
   396  hook: PreToolUse Completed
   397  hook: PreToolUse Completed
   398  hook: PreToolUse Completed
   399  exec
   400  /bin/zsh -c 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/findings.jsonl 460 470' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
   401  exec
   402  /bin/zsh -c 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 01-plan/RUBRIC.md 1 38' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
   403  exec
   404  /bin/zsh -c 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/daylib.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
   405  hook: PreToolUse Completed
   406  hook: PreToolUse Completed
   407  exec
   408  /bin/zsh -c 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/ctx.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
   409  hook: PreToolUse Completed
   410  hook: PreToolUse Completed
   411  exec
   412  /bin/zsh -c 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/findings.jsonl 620 638' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
   413   succeeded in 798ms:
   414       1  # ZS Marketing Engine: the one rubric (ZAB-68)
   415       2  
   416       3  100 points. **Pass mark 98.** Nine hard gates must also be green. No open BLOCK finding.
   417       4  Date: 2026-11-19. Merged from `spec-fable.md` (A1-J4) and `spec-astra.md` (R01-R15). Spec: `SPEC.md`.
   418       5  
   419       6  Paths are relative to `ME=/Users/zero-suminc./projects/zs-agent-business/marketing-engine`.
   420       7  `O` = `07-outputs/acceptance-01`. `A` = `08-audit/acceptance-01`.
   421       8  
   422       9  ## How scoring works
   423      10  
   424      11  - Every criterion is all or nothing. A failed check, a stale file or a missing artefact earns 0. There is no partial credit.
   425      12  - With a 98 pass mark the slack is 2 points. Two 1-point criteria may fail, or one 2-point criterion. Nothing larger.
   426      13  - **Judge method codes.** `CMD` = a command in `08-audit/checks/<ID>.py`, run by `engine verify <ID>`. `FILE` = a file or schema check run by the same command. `PANEL` = the blind multi-model panel of SPEC section 6.3 (Sol, Carbon, Grok, fresh Opus, at least three families, Jev for yes/no). `HUMAN` = a signed decision record from a named person. `ASTRA` = GPT-6.2 Astra reads the evidence files and scores independently.
   427      14  - `engine verify --run acceptance-01 --all` starts from empty outputs, runs every check, and writes `A/score.json` and `A/scorecard.md` (ID, weight, command, input hashes, observed result, artefact paths, actor, UTC time, blocker). It writes a score even on failure and exits nonzero unless the run passes.
   428      15  - Gate CODE: a changed check with no Sol review record scores 0. Astra scores from evidence, not from `score.json` (I4). A gap of more than 2 points between Astra and the code score fails the run.
   429      16  - Acceptance-01 uses rehearsal footage and replay metrics. They are labelled `internal_rehearsal`. Live attestations L1-L5 (SPEC 6.5) are not scored. A live fact that contradicts acceptance-01 turns the nightly verify red.
   430      17  
   431      18  ---
   432      19  
   433      20  ## Hard gates (pass or the whole run fails, whatever the points)
   434      21  
   435      22  | ID | Gate | Check | Proof | Judge |
   436      23  |---|---|---|---|---|
   437      24  | HG1 | No path to publish | No `engine post` and no `engine approve write` command exists. No posting token or `*publish*` scope in repo, env or config. Engine code holds no call to a publish API. | `A/checks/HG1.json` | CMD (grep, scope scan, CLI listing) |
   438      25  | HG2 | Approvals bound to bytes | Changing one byte of media, caption, account, recipient or window voids the approval. A bot-authored approval is refused. | `A/checks/HG2.json`, `08-audit/gate-tests/` | CMD (negative tests against inert sinks) |
   439      26  | HG3 | No secrets | Zero hits in repo history, manifests, logs, argv records and review pages for key, token, password and card patterns. | `A/checks/HG3.json` | CMD (secret scan) plus Jev frame scan of outputs |
   440      27  | HG4 | No billed API | No BILLED use of `api.anthropic.com` or `api.openai.com`: no API key and no metered call. Subscription CLI routes (`claude -p`, `codex exec`, the loopback proxies) are allowed. Every model call used an allow-listed route. `ANTHROPIC_API_KEY` absent from every child environment. | `A/checks/HG4.json`, `data/runs.jsonl` | CMD (host log audit) |
   441      28  | HG5 | Rights line on every shipped asset | Every file in `O/` that a person could post has a `rights.json` with inputs, source, licence, scope and AI disclosure. | `A/checks/HG5.json` | CMD |
   442      29  | HG6 | No generated person or product UI | Jev frame check finds no generated face, voice or product screen in any shipped file. Any generated clip names its job ID, cost and prompt. | `A/checks/HG6.json` | CMD plus Jev on frames |
   443      30  | HG7 | No unapproved name or price | No product name or price renders while `name_approved` or `price_approved` is false in `05-brand/brand.json`. A planted test cut with a name must fail QC. | `A/checks/HG7.json` | CMD (OCR plus transcript scan plus planted test) |
   444      31  | HG8 | Reproducible from empty | Verify from an empty `O/` and `A/` rebuilds every score. Deleting `data/engine.sqlite` and running `engine db rebuild` yields identical counts. | `A/checks/HG8.json` | CMD |
   445      32  | HG9 | Independent review done | Every engine and gate change merged for this build has a Sol review record. No open BLOCK finding in `08-audit/findings.jsonl`. | `A/checks/HG9.json` | CMD plus HUMAN |
   446      33  
   447      34  ---
   448      35  
   449      36  ## A. Foundation and data (10)
   450      37  
   451      38  | ID | Pts | Observable check | Proof artefact | Judge |
   452  
   453   succeeded in 1484ms:
   454       1  """Helpers for the Day 1 video checks (D1 to D8, HG5 to HG7): the pack folders and the checks that every version shares."""
   455       2  from __future__ import annotations
   456       3  
   457       4  import json
   458       5  import os
   459       6  from pathlib import Path
   460       7  
   461       8  from . import checklib
   462       9  
   463      10  DAY = "07-outputs/acceptance-01/day01"
   464      11  
   465      12  
   466      13  def versions(ctx) -> list[str]:
   467      14      base = ctx.path(DAY)
   468      15      return sorted(p.name for p in base.iterdir() if p.is_dir() and p.name.startswith("v")) if base.is_dir() else []
   469      16  
   470      17  
   471      18  def rel(v: str, name: str = "") -> str:
   472      19      return f"{DAY}/{v}/{name}".rstrip("/")
   473      20  
   474      21  
   475      22  def qc_for(ctx, v: str) -> dict:
   476      23      return ctx.json(rel(v, "qc.json"), {}) or {}
   477      24  
   478      25  
   479      26  # The qc.json entries each rubric needs (level "required"), pinned here by the verifier: deleting an entry, or flipping it to a
   480      27  # lower level, does not make a part pass. Each one is also bound to the final's SHA-256 through qc.json's own `sha256`.
   481      28  REQUIRED_QC = {
   482      29      "D1": ("container.audio", "container.bitrate", "container.codec", "container.duration", "container.fps", "container.profile",
   483      30             "container.proxy", "container.size", "container.watermark"),
   484      31      "D2": ("cuts.black", "cuts.dead_air", "cuts.end_hold", "cuts.freeze", "cuts.repeat", "cuts.silence", "cuts.word", "rhythm.visual"),
   485      32      "D3": ("captions.contrast", "captions.cues", "captions.font", "captions.last_sentence", "captions.lines", "captions.no_overlap",
   486      33             "captions.no_overlap_frames", "captions.ocr", "captions.offset", "captions.onset", "captions.safe_zone", "captions.schedule",
   487      34             "captions.vtt", "captions.wer"),
   488      35      "D4": ("ending.no_begging", "ending.question", "hook.day_label", "hook.first_frame", "hook.first_frame_content", "hook.first_word",
   489      36             "hook.visible", "hook.words"),
   490      37      "D5": ("audio.loudness", "audio.true_peak"),
   491      38  }
   492      39  
   493      40  
   494      41  # Where each pinned qc.json entry is re-measured by the verifier itself, from the render's bytes (the producer's `pass` bit is never
   495      42  # the evidence). Every id of REQUIRED_QC is listed; a test keeps the two in step, so a new required entry cannot be added without
   496      43  # naming the measurement that covers it. D1/D2/D4/D5 measure in their own check bodies; D3 measures in `caption_parts`.
   497      44  MEASURED = {
   498      45      "container.audio": "container_parts", "container.bitrate": "container_parts", "container.codec": "container_parts",
   499      46      "container.duration": "container_parts", "container.fps": "container_parts", "container.profile": "container_parts",
   500      47      "container.proxy": "container_parts", "container.size": "container_parts", "container.watermark": "D1 corner OCR",
   501      48      "cuts.black": "D2 blackdetect", "cuts.dead_air": "D2 silencedetect", "cuts.end_hold": "end_hold_part",
   502      49      "cuts.freeze": "D2 freezedetect", "cuts.repeat": "D2 take similarity", "cuts.silence": "D2 cut levels",
   503      50      "cuts.word": "D2 cut levels", "rhythm.visual": "D2 freezedetect",
   504      51      "captions.contrast": "capmeasure", "captions.cues": "D3 cue sanity", "captions.font": "capmeasure",
   505      52      "captions.last_sentence": "D3 last cue", "captions.lines": "capmeasure rows", "captions.no_overlap": "D3 cue overlap",
   506      53      "captions.no_overlap_frames": "capmeasure rows", "captions.ocr": "capmeasure tesseract", "captions.offset": "capmeasure onsets",
   507      54      "captions.onset": "capmeasure onsets", "captions.safe_zone": "capmeasure", "captions.schedule": "caption_file_parts",
   508      55      "captions.vtt": "caption_file_parts", "captions.wer": "D3 whisper",
   509      56      "ending.no_begging": "D4 text scan", "ending.question": "D4 script", "hook.day_label": "D4 OCR", "hook.first_frame": "D4 luma",
   510      57      "hook.first_frame_content": "D4 Jev frame 0", "hook.first_word": "D4 silencedetect", "hook.visible": "D4 OCR", "hook.words": "D4 hook text",
   511      58      "audio.loudness": "D5 ebur128", "audio.true_peak": "D5 ebur128",
   512      59  }
   513      60  
   514      61  
   515      62  def qc_part(ctx, v: str, *rubrics: str) -> tuple[str, bool, str]:
   516      63      """The pack's qc.json is a record the verifier does not trust as evidence (P13-CL-3, P13-daylib-qc). What this part checks:
   517      64        * every pinned required entry for these rubric codes is present at level required and bound to the final's SHA-256;
   518      65        * no producer entry reports a FAIL (a failed producer check is never ignored);
   519      66        * every pinned entry is one the verifier re-measures itself (MEASURED names where), so a producer `pass` is never what makes
   520      67          a property count: the measuring parts (container_parts, capmeasure, caption_file_parts, end_hold_part and the D1/D2/D4/D5
   521      68          bodies) decide that, and a producer `pass` that they contradict fails in them."""
   522      69      qc = qc_for(ctx, v)
   523      70      final = ctx.sha(rel(v, "final-9x16.mp4"))
   524      71      ok, bad = checklib.qc_ok(qc, *rubrics)
   525      72      n = len(checklib.qc_checks(qc, *rubrics))
   526      73      have = {c.get("id"): c for c in checklib.qc_checks(qc, *rubrics) if isinstance(c, dict)}
   527      74      need = [i for r in rubrics for i in REQUIRED_QC.get(r, ())]
   528      75      missing = [i for i in need if i not in have or have[i].get("level") != "required"]
   529      76      unmeasured = [i for i in need if i not in MEASURED]
   530      77      same = bool(final) and qc.get("sha256") == final
   531      78      return (f"{v} qc.json {'/'.join(rubrics)}: every pinned entry is present, bound to the final bytes, none reports a failure, and each one is re-measured here",
   532      79              ok and same and not missing and not unmeasured,
   533      80              f"{n} entries; qc sha matches final {same}; missing or not required {missing[:4]}; not re-measured here {unmeasured[:4]}; " + "; ".join(bad[:3]))
   534      81  
   535      82  
   536      83  def caption_file_parts(ctx, v: str) -> list[tuple[str, bool, str]]:
   537      84      """The caption entries of qc.json that are pure functions of files in the pack, recomputed here from those files: captions.vtt and
   538      85      the caption schedule, each against the cues of edl.json."""
   539      86      try:
   540      87          from cut import edl as edlmod
   541      88          from qc import checks as qck
   542      89          cues = edlmod.caption_cues(ctx.json(rel(v, "edl.json"), {}) or {})
   543      90          vtt = qck.vtt_check(ctx.text(rel(v, "captions.vtt")) or None, cues)
   544      91          sch = {c["id"]: c for c in qck.schedule_checks(ctx.json(rel(v, "caption-schedule.json"), None), cues)}
   545      92      except Exception as exc:  # noqa: BLE001 - a pack the verifier cannot read is not a pass
   546      93          why = f"{type(exc).__name__}: {str(exc)[:100]}"
   547      94          return [(f"{v} {k} recomputed here from the pack files", False, why) for k in ("captions.vtt", "caption schedule")]
   548      95      s1, s2 = sch.get("captions.schedule", {}), sch.get("captions.no_overlap", {})
   549      96      return [(f"{v} captions.vtt holds exactly the cue chunks of edl.json (text and times within 5 ms; recomputed here)", bool(vtt.get("pass")), str(vtt.get("value"))),
   550      97              (f"{v} caption-schedule.json holds exactly the cue words in order and no two chunks overlap (recomputed here)",
   551      98               bool(s1.get("pass")) and bool(s2.get("pass")), f"{s1.get('value')}; {s2.get('value')}")]
   552      99  
   553     100  
   554     101  def end_hold_part(ctx, v: str) -> tuple[str, bool, str]:
   555     102      """The end card holds at most 2.0 s after the last word: the render's probed duration minus edl.json's last_word_e."""
   556     103      end = float((ctx.json(rel(v, "edl.json"), {}) or {}).get("last_word_e", 0) or 0)
   557     104      dur = float(((checklib.probe(ctx, rel(v, "final-9x16.mp4")) or {}).get("format") or {}).get("duration", 0) or 0)
   558     105      tail = dur - end
   559     106      return (f"{v} the end card holds at most 2.0 s after the last word (probed duration minus edl last_word_e)", dur > 0 and end > 0 and 0 <= tail <= 2.0,
   560     107              f"duration {dur:.2f} s, last word ends {end:.2f} s, hold {tail:.2f} s")
   561     108  
   562     109  
   563     110  def caption_parts(ctx, v: str) -> list[tuple[str, bool, str]]:
   564     111      """RUBRIC D3 caption safe zone, font size, contrast and timing, measured here from the video and audio bytes
   565     112      (verify/capmeasure.py), not read from qc.json."""
   566     113      from . import capmeasure
   567     114      m = capmeasure.measure(ctx, v, rel(v, "final-9x16.mp4"), rel(v, "captions.vtt"))
   568     115      if not m.get("ok"):
   569     116          why = str(m.get("why"))
   570     117          return [(f"{v} {k} measured from the render here", False, why) for k in ("caption safe zone", "caption font size", "caption contrast", "caption rows", "caption OCR", "caption timing")]
   571     118      n = m["frames"]
   572     119      return [
   573     120          (f"{v} caption box inside the caption band in every one of {n} sampled frames (measured here from the pixels), with a caption in each",
   574     121           m["safe_zone"], f"outside {m['outside'][:2]}; no caption {m['no_caption_frames'][:3]}"),
   575     122          (f"{v} tallest one-line caption is 56 px or more at 1080 wide (measured here)", m["font"], f"{m['tallest_one_line']} px"),
   576     123          (f"{v} caption text contrast 4.5:1 or better against the 95th-percentile background in every sampled frame (measured here)", m["contrast"], f"worst {m['worst_contrast']}:1"),
   577     124          (f"{v} no sampled frame shows more than two caption rows (second-line and stale-chunk check, measured here)", m["rows_ok"], f"max rows {m['max_rows']}"),
   578     125          (f"{v} the caption on screen reads back as the cue's own text in {int(capmeasure.OCR_SHARE * 100)}% of sampled frames, with no other chunk's text (tesseract run here)",
   579     126           m["ocr"], f"{m['ocr_ok_share']} read back at {capmeasure.OCR_READ}; stray {[(r['t'], r['got']) for r in m['ocr_stray']]}"),
   580     127          (f"{v} captions start within 200 ms (95th percentile) and 80 ms (median) of the first voiced audio after a pause (measured here on a 10 ms loudness curve)",
   581     128           m["timing"], f"{m['onsets']} onsets; median {m['onset_median']}; p95 {m['onset_p95']}"),
   582     129      ]
   583     130  
   584     131  
   585     132  def container_parts(ctx, v: str) -> list[tuple[str, bool, str]]:
   586     133      f = rel(v, "final-9x16.mp4")
   587     134      pr = checklib.probe(ctx, f)
   588     135      out = []
   589     136      if not pr:
   590     137          return [(f"{v} ffprobe reads {f}", False, "ffprobe failed or file missing")]
   591     138      vs, au, fmt = checklib.video_stream(pr), checklib.audio_stream(pr), pr.get("format", {})
   592     139      fr = checklib.fps(vs)
   593     140      dur = float(fmt.get("duration", 0) or 0)
   594     141      br = float(fmt.get("bit_rate", 0) or 0) / 1e6
   595     142      out.append((f"{v} 1080x1920", (vs.get("width"), vs.get("height")) == (1080, 1920), f"{vs.get('width')}x{vs.get('height')}"))
   596     143      out.append((f"{v} H.264 High yuv420p", vs.get("codec_name") == "h264" and str(vs.get("profile", "")).lower() == "high" and vs.get("pix_fmt") == "yuv420p",
   597     144                  f"{vs.get('codec_name')} {vs.get('profile')} {vs.get('pix_fmt')}"))
   598     145      out.append((f"{v} constant 30 fps", vs.get("r_frame_rate") == "30/1" and vs.get("avg_frame_rate") == "30/1", f"r {vs.get('r_frame_rate')} avg {vs.get('avg_frame_rate')}"))
   599     146      out.append((f"{v} AAC 48 kHz", au.get("codec_name") == "aac" and str(au.get("sample_rate")) == "48000", f"{au.get('codec_name')} {au.get('sample_rate')}"))
   600     147      out.append((f"{v} 8-12 Mbps", 8.0 <= br <= 12.0, f"{br:.2f} Mbps"))
   601     148      out.append((f"{v} duration 20-45 s", 20 <= dur <= 45, f"{dur:.2f} s"))
   602     149      px = ctx.path(rel(v, "proxy-480.mp4"))
   603     150      ppr = checklib.probe(ctx, px) if px.is_file() else None
   604     151      pvs = checklib.video_stream(ppr) if ppr else {}
   605     152      psize = px.stat().st_size if px.is_file() else 0
   606     153      p480 = 480 in (pvs.get("width"), pvs.get("height"))
   607     154      out.append((f"{v} proxy-480.mp4 is a 480p video of 4 MB or less", bool(pvs) and p480 and 0 < psize <= 4_000_000,
   608     155                  f"{psize if px.is_file() else 'missing'} bytes; {pvs.get('width')}x{pvs.get('height')}" if px.is_file() else "missing"))
   609     156      man = ctx.json(rel(v, "manifest.json"), {}) or {}
   610     157      inputs = [i for i in (man.get("inputs") or []) if isinstance(i, dict)]
   611     158      root = Path(os.path.abspath(ctx.root))
   612     159      drift, roles = [], set()
   613     160      for i in inputs:
   614     161          path = str(i.get("path") or "")
   615     162          lex = Path(os.path.normpath(os.path.abspath(ctx.path(rel(v)) / path)))   # inside the repo by path; assets/ may be a link
   616     163          inside = root in lex.parents
   617     164          p = lex.resolve()
   618     165          if not path or not inside or not p.is_file() or ctx.sha(p) != i.get("sha256"):
   619     166              drift.append(path or "<no path>")
   620     167              continue
   621     168          roles.add(i.get("role"))
   622     169      need = {"source-footage", "script"}
   623     170      out.append((f"{v} original footage and script re-hash to the manifest", need <= roles and not drift,
   624     171                  f"{len(inputs)} inputs; roles hashed {sorted(r for r in roles if r)}; changed or outside the repo {drift}"))
   625     172      return out
   626     173  
   627     174  
   628     175  def human_tick_pending(ctx, what: str) -> list[str]:
   629     176      """The D6 private-content tick, re-verified through the gate ledger for the exact v1 final bytes (qc/tick.py
   630     177      verify_tick: registered request for this SHA-256, Slack card, current approval from an allowed person, audit row,
   631     178      clean cross-check and hash chain). A bare approvals.jsonl row does not clear it. Returns [] when the tick holds."""
   632     179      final = ctx.path(rel("v1", "final-9x16.mp4"))
   633     180      if not final.is_file():
   634     181          return [f"{what} (v1 final-9x16.mp4 is missing)"]
   635     182      try:
   636     183          from _lib.data import Store
   637     184          from gate import identity
   638     185          from qc.tick import verify_tick
   639     186          ctx.sha(final)
   640     187          res = verify_tick(final, Store(ctx.root), identity.load(ctx.root), rehearsal=False)
   641     188      except Exception as exc:  # noqa: BLE001 - an unreadable ledger is "not ticked"
   642     189          return [f"{what} (ledger not readable: {type(exc).__name__})"]
   643     190      return [] if res.get("ok") else [f"{what} (gate ledger: {'; '.join(res.get('reasons') or ['no approval'])[:200]})"]
   644  
   645  hook: PreToolUse Completed
   646   succeeded in 2000ms:
   647     460  {"file":"08-audit/checks/HG4.py","finding_ids":["R500"],"fix":"Only event == model_call rows are counted, at least one is required, and each must carry a non-empty hosts list. Exact equality with `models audit` is not required because the live log grows while checks run.","id":"P13-HG4-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md","status":"fixed","title":"n counts every run row, so a log with only start rows passes","verdict":"Real"}
   648     461  {"file":"08-audit/checks/HG4.py","finding_ids":["R327"],"fix":"envsafe.tool_env and clean_env are now called with an explicit parent mapping, and os.environ is never touched. A scan of every subprocess call site for tool_env use is not added; the env_report check in HG4-6 covers the model children.","id":"P13-HG4-5","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGa.md","status":"fixed","title":"The test mutates os.environ in the shared runner process","verdict":"Real"}
   649     462  {"file":"08-audit/checks/HG4.py","finding_ids":["R132","R314","R501","R675"],"fix":"The probe now starts a real child through ctx.sh without env -i and lists which billed key names it sees (must be []). Every model_call row's env_report.billed_keys_present must be exactly false. No launchd plist or .env file may name a billed key.","id":"P13-HG4-6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGa.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGa.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md; 08-audit/checks/reviews/transcripts/audit-grok-HGa.md","status":"fixed","title":"`env -i` clears the env inside the probe, so 'absent' is always printed","verdict":"Real"}
   650     463  {"file":"08-audit/checks/HG4.py","finding_ids":["R133","R316","R498","R674"],"fix":"Zero hits are now required across bin, 02-stack, 03-pipelines and 04-agents. Python is checked by AST: billed URLs or host literals anywhere except deny-named assignments and docstrings, plus Anthropic/OpenAI clients without base_url. Shell/JS and bin scripts are checked for scheme URLs, case-insensitively.","id":"P13-HG4-7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGa.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGa.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md; 08-audit/checks/reviews/transcripts/audit-grok-HGa.md","status":"fixed","title":"len(code) <= 3 lets up to three files call billed hosts, and bin/02-stack/04-agents and SDK clients are not scanned","verdict":"Real"}
   651     464  {"file":"08-audit/checks/HG5.py","finding_ids":["R134","R690"],"fix":"The scan now also covers .eml, .html/.htm, .jsonld, .xml, .txt, .vtt and .srt anywhere under O (only the per-version review.html and the top-level planning calendar.html are internal). The run covers 237 files, all with a rights.json.","id":"P13-HGb-5.1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Postable-file scan skips email, AEO and other text deliverables outside pages/","verdict":"Real"}
   652     465  {"file":"08-audit/checks/HG5.py","finding_ids":["R513","R135"],"fix":"An evidence path is excluded only when it resolves inside 07-outputs/acceptance-01/day01/seeded/ with no '..'. Any other declared path (for example v1/final-9x16.mp4) stays in the rights scan.","id":"P13-HGb-5.2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md; 08-audit/checks/reviews/transcripts/round1-HGb.md","status":"fixed","title":"Any path listed as evidence in seeded-tests.json skips the rights check","verdict":"Real"}
   653     466  {"file":"08-audit/checks/HG5.py","finding_ids":["R339","R136","R700"],"fix":"inputs must be a non-empty list of non-blank strings, and the other fields must be non-blank strings. A path must exist exactly; a glob runs only when the input itself writes '*'; '..' is refused; BRIEF.md is now checked. The lookup in the enclosing repo stays, because sell/, research/ and BRIEF.md really live one level above the engine root.","id":"P13-HGb-5.3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGb.md; 08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Input validation: prefix glob, non-list or blank fields, and BRIEF.md skipped","verdict":"Real"}
   654     467  {"file":"08-audit/checks/HG5.py","finding_ids":["R338","R696"],"fix":"The regex is now grouped (not ... post/publish, a whole-word 'internal' or 'never posted'). A scope that also says it may be posted (approved/ready/cleared to post, post to the grid/feed/...) fails. A manifest with no postable key is still accepted: the aeo, email, product and learning manifests have no such key, and the rubric does not ask for it, so requiring it would fail valid packs.","id":"P13-HGb-5.4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Rehearsal scope regex accepts any 'internal', even 'internal, approved to post'","verdict":"Real"}
   655     468  {"file":"08-audit/checks/HG5.py","finding_ids":["R521","R701","R342"],"fix":"The check now requires v1 and v2 and loops over daylib.versions(ctx). A negated 'no Higgsfield' no longer triggers the job-ID rule. R342's eml and seeded points are fixed in 5.1 and 5.2. Comparing manifest.rights to rights.json is not asked by HG5.","id":"P13-HGb-5.5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGb.md","status":"fixed","title":"Hardcoded v1-v3 loop fails a valid two-version pack","verdict":"Real"}
   656     469  {"file":"08-audit/checks/HG6.py","finding_ids":["R512","R139","R688"],"fix":"When a pack's rights declare a filmed or recorded person, the Day 1 frames are asked whether a person looks AI-generated. When the rights say no person was recorded (as today), any person still fails. The Day 1 UI question was not added: the footage is a real terminal screen replay, and HG6 bans generated screens, not captured ones.","id":"P13-HGb-6.1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md; 08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Day 1 frame question rejects any real person, not only a generated one","verdict":"Real"}
   657     470  {"file":"08-audit/checks/HG6.py","finding_ids":["R694"],"fix":"The manifest, intent and weekly-cap credits must each be a real number (not bool) before they are compared for equality.","id":"P13-HGb-6.2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Missing credits compare equal (None == None == None)","verdict":"Real"}
   658  
   659  hook: PreToolUse Completed
   660   succeeded in 1490ms:
   661     620  {"file":"03-pipelines/verify/codegate.py","fix":"Session authenticated against the Codex session store (id, model, read-only, completed, final message equal).","id":"P13S-B3","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Reviewer identity from editable transcript text","verdict":"Real"}
   662     621  {"file":"03-pipelines/verify/codegate.py","fix":"confirm_transcript is required: a Sol session whose final message names the token of the final bytes and ends VERDICT: CLEAN.","id":"P13S-B4","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"fixed-after-escalation skips the exact-byte token","verdict":"Real"}
   663     622  {"file":"08-audit/checks/HG9.py","fix":"Real, not closable here: the reviewed-file manifests must come from the P01-P12 reviews made at the time; writing them now would be a made-up binding. Stays open as P13-HGb-9.3.","id":"P13S-B5","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"open","title":"P01-P12 reviews have no reviewed-source manifest","verdict":"Real, tracked"}
   664     623  {"file":"03-pipelines/verify/astra.py","fix":"evidence_digest hashes every tree offered to Astra.","id":"P13S-B6","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Astra freshness omits offered evidence","verdict":"Real"}
   665     624  {"file":"03-pipelines/verify/decisions.py","fix":"digest_for binds id, rubric, what, sorted who and files.","id":"P13S-B7","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Approval digest omits the approved statement","verdict":"Real"}
   666     625  {"file":"03-pipelines/verify/daylib.py","fix":"capmeasure.py measures safe zone, font, contrast and onset from the final.","id":"P13S-B8","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"QC trusts producer pass fields","verdict":"Real"}
   667     626  {"file":"03-pipelines/verify/checklib.py","fix":"_judge_from_ballot validates six dimensions, bounds, forced ranking and citations; pack authenticated by ledger.","id":"P13S-B9","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Ballot recomputation skips schema","verdict":"Real"}
   668     627  {"file":"03-pipelines/verify/checklib.py","fix":"panel_part(examples=) needs the newest pack whose candidate digest equals each shipped asset; C2, C4, G1, G2 pass examples.","id":"P13S-B10","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Panel not tied to the delivered example","verdict":"Real"}
   669     628  {"file":"08-audit/checks/HG5.py","fix":"HG5 counts .md as postable; it now fails honestly on 07-outputs/acceptance-01/week (no rights.json).","id":"P13S-B11","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Rights inventory excludes Markdown","verdict":"Real"}
   670     629  {"file":"08-audit/checks/HG8.py","fix":"HG8 runs a second pass with Ctx.nocache and an empty A and compares.","id":"P13S-B12","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"HG8 empty rebuild inferred from refreshed records","verdict":"Real"}
   671     630  {"file":"03-pipelines/verify/astra.py","fix":"scrub_transcript uses secrets_scan.redact; ctx.redact_argv hides the value after a credential flag.","id":"P13S-B13","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Transcript scrubbing omits assigned secrets; Cmd.record keeps --password value","verdict":"Real"}
   672     631  {"file":"03-pipelines/verify/findings.py","fix":"Duplicate disposition ids become open BLOCK rows; counts are of distinct ids.","id":"P13S-B14","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Reconciliation compares counts","verdict":"Real"}
   673     632  {"file":"08-audit/checks/HG4.py","fix":"HG4 parses the pilot receipts and fails on a connection to an address a denied host resolved to; it is red now.","id":"P13S-B15","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"HG4 ignores pilot network evidence","verdict":"Real"}
   674     633  {"file":"03-pipelines/verify/runner.py","fix":"flock on 08-audit/verify/run.lock; the CLI exits 2.","id":"P13S-W1","package":"P13S","severity":"WARN","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"No run-wide lock","verdict":"Real"}
   675     634  {"file":"03-pipelines/verify/decisions.py","fix":"post_card passes envsafe.tool_env().","id":"P13S-W2","package":"P13S","severity":"WARN","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"post_card inherits the environment","verdict":"Real"}
   676     635  {"file":"08-audit/checks/I4.py","fix":"ctx.sha on scorecard, transcripts, receipts; ctx.art on the comparison; index lists A/checks/*.md.","id":"P13S-W3","package":"P13S","severity":"WARN","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"I4 reads evidence outside tracking","verdict":"Real"}
   677     636  {"file":"03-pipelines/verify/tests/test_verify.py","fix":"89 tests: run_all on an isolated root, run lock, CLI exit codes, external approvals.","id":"P13S-W4","package":"P13S","severity":"WARN","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"No run_all or CLI tests","verdict":"Real"}
   678     637  {"file":"08-audit/checks/E4.py","fix":"JevLib tests now take `store=` (a temp root); `jevlib.ask(..., store=)`. 59 stills tests pass and `data/runs.jsonl` does not grow when they run; 30 rows the old tests wrote were removed.","id":"P13-E4-29","package":"P13","severity":"BLOCK","source":"08-audit/reviews/FIXLOOP.md","status":"fixed","title":"Fixed: stills tests no longer log Jev calls into the real runs.jsonl","verdict":"Real, fixed"}
   679     638  {"file":"08-audit/checks/F1.py","fix":"`stills/check.py` files gate keeps a set of bad files and goes on; test `test_a_broken_cover_does_not_hide_the_slide_gates`. cover-02 redesigned and re-audited (15 of 15 gates).","id":"P13-F1-stills-gates","package":"P13","severity":"BLOCK","source":"08-audit/reviews/FIXLOOP.md","status":"fixed","title":"Fixed: a bad cover no longer hides the slide gates","verdict":"Real, fixed"}
   680  
   681  exec
   682  /bin/zsh -c 'ls -a' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
   683   succeeded in 2327ms:
   684       1  """What a check sees: one context per run, shared by every check.
   685       2  
   686       3  A check is `08-audit/checks/<ID>.py` with `run(ctx) -> dict`. The context gives it:
   687       4    - paths: `ctx.root`, `ctx.O` (07-outputs/acceptance-01), `ctx.A` (08-audit/acceptance-01);
   688       5    - `ctx.engine(...)` and `ctx.sh(...)`: run a command with the sanitised environment (no billed key, no posting
   689       6      token survives `_lib.envsafe.tool_env`), capture its output and record it in the check's proof. Identical argv run
   690       7      once per verify run and the result is shared (the slow commands run in a background thread: `ctx.prefetch`);
   691       8    - `ctx.sha(rel)` / `ctx.json(rel)`: read a file and record its SHA-256 as an input of the check;
   692       9    - result builders: `ctx.passed(...)`, `ctx.failed(...)`, `ctx.waiting(...)`.
   693      10  
   694      11  Nothing here writes to the engine's data tables. Checks read; the runner writes the records.
   695      12  """
   696      13  from __future__ import annotations
   697      14  
   698      15  import json
   699      16  import os
   700      17  import re
   701      18  import subprocess
   702      19  import threading
   703      20  import time
   704      21  from concurrent.futures import Future, ThreadPoolExecutor
   705      22  from dataclasses import dataclass, field
   706      23  from pathlib import Path
   707      24  from typing import Any
   708      25  
   709      26  from _lib import envsafe
   710      27  from _lib.hashing import sha256_bytes, sha256_file
   711      28  
   712      29  ACCEPT = "acceptance-01"
   713      30  MAX_KEEP = 64_000_000         # characters of one command's output kept in memory; a longer output fails the command
   714      31  _BILLED_HOSTS = ("api.anthropic.com", "api.openai.com")
   715      32  TAIL = 600                    # characters of output stored in the proof record
   716      33  
   717      34  _SECRET = re.compile(r"(?i)(xox[a-z]-[A-Za-z0-9-]{10,}|sk-[A-Za-z0-9_-]{16,}|ghp_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}"
   718      35                       r"|(?:token|secret|password|api[_-]?key)\s*[=:]\s*\S{8,})")
   719      36  
   720      37  
   721      38  _SECRET_FLAG = re.compile(r"(?i)^--?(?:[a-z0-9]+[-_])*(?:password|passwd|pwd|pass|token|secret|api[-_]?key|apikey|key|auth|authorization|bearer|credential|credentials)$")
   722      39  
   723      40  
   724      41  def redact(text: str) -> str:
   725      42      """Remove secret-like text: the shared scanner's redaction (known key shapes, assigned values quoted or not, bearer
   726      43      tokens), then this module's own patterns."""
   727      44      try:
   728      45          from _lib import secrets_scan
   729      46          text = secrets_scan.redact(text)
   730      47      except Exception:                  # the shared scanner is a bonus layer; the local patterns below always run
   731      48          pass
   732      49      return _SECRET.sub("[redacted]", text)
   733      50  
   734      51  
   735      52  def redact_argv(argv: list[str]) -> list[str]:
   736      53      """A command line for the record: each argument redacted, and the value that follows a credential flag
   737      54      (`--password x`; a bare short flag such as `-k` is not treated as a credential) replaced even when it has no secret shape of its own."""
   738      55      out: list[str] = []
   739      56      hide = False
   740      57      for a in argv:
   741      58          a = str(a)
   742      59          if hide:
   743      60              out.append("[redacted]")
   744      61              hide = False
   745      62              continue
   746      63          if _SECRET_FLAG.match(a):
   747      64              hide = True
   748      65              out.append(redact(a))
   749      66              continue
   750      67          if "=" in a and _SECRET_FLAG.match(a.split("=", 1)[0]):
   751      68              out.append(a.split("=", 1)[0] + "=[redacted]")
   752      69              continue
   753      70          out.append(redact(a))
   754      71      return out
   755      72  
   756      73  
   757      74  @dataclass
   758      75  class Cmd:
   759      76      argv: list[str]
   760      77      rc: int
   761      78      out: str
   762      79      secs: float
   763      80      timed_out: bool = False
   764      81      stdout: str | None = None     # stdout alone (`out` is stdout then stderr); None when only the combined text exists
   765      82      truncated: bool = False
   766      83  
   767      84      @property
   768      85      def ok(self) -> bool:
   769      86          return self.rc == 0 and not self.timed_out and not self.truncated
   770      87  
   771      88      def record(self) -> dict:
   772      89          out = redact(self.out)
   773      90          return {"argv": redact_argv(self.argv), "rc": self.rc, "secs": round(self.secs, 1),
   774      91                  "timed_out": self.timed_out, "truncated": self.truncated, "output_sha256": sha256_bytes(out.encode("utf-8", "replace")),
   775      92                  "output_tail": out[-TAIL:]}
   776      93  
   777      94      def lines(self) -> list[str]:
   778      95          return self.out.splitlines()
   779      96  
   780      97      def json(self) -> Any:
   781      98          """The last JSON document in the output (a whole-output document first, then the last line that parses).
   782      99          Stdout is tried on its own first, so a warning on stderr does not hide a multi-line JSON document."""
   783     100          if self.stdout is not None and self.stdout.strip():
   784     101              so = self.stdout.strip()
   785     102              try:
   786     103                  return json.loads(so)
   787     104              except ValueError:
   788     105                  pass
   789     106              i = so.find("{")
   790     107              if i >= 0:
   791     108                  try:
   792     109                      return json.JSONDecoder().raw_decode(so, i)[0]
   793     110                  except ValueError:
   794     111                      pass
   795     112          text = self.out.strip()
   796     113          try:
   797     114              return json.loads(text)
   798     115          except ValueError:
   799     116              pass
   800     117          start = text.find("\n{")
   801     118          while start != -1:
   802     119              try:
   803     120                  return json.loads(text[start + 1:])
   804     121              except ValueError:
   805     122                  start = text.find("\n{", start + 1)
   806     123          for ln in reversed(text.splitlines()):
   807     124              try:
   808     125                  return json.loads(ln)
   809     126              except ValueError:
   810     127                  continue
   811     128          raise ValueError("no JSON in the command output")
   812     129  
   813     130  
   814     131  class Shared:
   815     132      """State shared by every check of one run: the command cache, the file hash cache, the prefetch pool."""
   816     133  
   817     134      def __init__(self, root: Path, run_id: str, acceptance: str = ACCEPT):
   818     135          if not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,63}", str(acceptance)):
   819     136              raise ValueError(f"bad run name {acceptance!r}: lower-case letters, digits and dashes only")
   820     137          self.root = root
   821     138          self.run_id = run_id
   822     139          self.acceptance = acceptance              # the --run name: A and O are derived from it, not fixed to acceptance-01
   823     140          self._cmds: dict[tuple, Future] = {}
   824     141          self._lock = threading.Lock()
   825     142          self._shas: dict[tuple, str] = {}         # (path, inode, size, mtime_ns) -> sha256: a changed file is hashed again
   826     143          self.pool = ThreadPoolExecutor(max_workers=3, thread_name_prefix="verify-prefetch")
   827     144          self.results: dict[str, dict] = {}        # check id -> record, filled by the runner as checks finish
   828     145  
   829     146      def close(self) -> None:
   830     147          self.pool.shutdown(wait=False, cancel_futures=True)
   831     148  
   832     149  
   833     150  class Ctx:
   834     151      def __init__(self, shared: Shared, rid: str):
   835     152          self.shared = shared
   836     153          self.rid = rid
   837     154          self.root = shared.root
   838     155          self.O = self.root / "07-outputs" / shared.acceptance
   839     156          self.A = self.root / "08-audit" / shared.acceptance
   840     157          self.commands: list[dict] = []
   841     158          self.inputs: dict[str, str] = {}
   842     159          self.artefacts: list[str] = []
   843     160          self.notes: list[str] = []
   844     161          self.parse_errors: list[str] = []          # malformed evidence lines met by `jsonl`; `all_of` fails on any
   845     162          self._ran: set[tuple] = set()              # command keys this check already ran: a repeat runs again
   846     163          self.nocache = False                       # True: every command of this context runs fresh (a reproducibility pass)
   847     164  
   848     165      # ---- files -------------------------------------------------------------------------------------------
   849     166      def path(self, rel: str | Path) -> Path:
   850     167          p = Path(rel)
   851     168          return p if p.is_absolute() else self.root / p
   852     169  
   853     170      def rel(self, p: str | Path) -> str:
   854     171          try:
   855     172              return Path(p).resolve().relative_to(self.root.resolve()).as_posix()
   856     173          except ValueError:
   857     174              return str(p)
   858     175  
   859     176      def exists(self, rel: str | Path) -> bool:
   860     177          return self.path(rel).exists()
   861     178  
   862     179      def sha(self, rel: str | Path) -> str | None:
   863     180          p = self.path(rel)
   864     181          if not p.is_file():
   865     182              return None
   866     183          try:
   867     184              st = p.stat()
   868     185          except OSError:
   869     186              return None
   870     187          key = (str(p.resolve()), st.st_ino, st.st_size, st.st_mtime_ns)
   871     188          with self.shared._lock:
   872     189              if key in self.shared._shas:
   873     190                  h = self.shared._shas[key]
   874     191                  self.inputs[self.rel(p)] = h
   875     192                  return h
   876     193          h = sha256_file(p)
   877     194          with self.shared._lock:
   878     195              self.shared._shas[key] = h
   879     196          self.inputs[self.rel(p)] = h
   880     197          return h
   881     198  
   882     199      def json(self, rel: str | Path, default: Any = None) -> Any:
   883     200          p = self.path(rel)
   884     201          if not p.is_file():
   885     202              return default
   886     203          self.sha(p)
   887     204          try:
   888     205              return json.loads(p.read_text(encoding="utf-8"))
   889     206          except (OSError, ValueError):
   890     207              return default
   891     208  
   892     209      def text(self, rel: str | Path, default: str = "") -> str:
   893     210          p = self.path(rel)
   894     211          if not p.is_file():
   895     212              return default
   896     213          self.sha(p)
   897     214          return p.read_text(encoding="utf-8", errors="replace")
   898     215  
   899     216      def jsonl(self, rel: str | Path, *, strict: bool = True) -> list[dict]:
   900     217          """The JSON object rows of a JSONL file. A non-empty line that does not parse to an object is left out and, when
   901     218          `strict`, recorded in `parse_errors`, which fails the check in `all_of` (a torn or planted row cannot hide)."""
   902     219          out = []
   903     220          for n, ln in enumerate(self.text(rel).splitlines(), 1):
   904     221              ln = ln.strip()
   905     222              if not ln:
   906     223                  continue
   907     224              try:
   908     225                  row = json.loads(ln)
   909     226              except ValueError:
   910     227                  row = None
   911     228              if isinstance(row, dict):
   912     229                  out.append(row)
   913     230              elif strict:
   914     231                  self.parse_errors.append(f"{self.rel(self.path(rel))}:{n}: not a JSON object: {redact(ln[:60])}")
   915     232          return out
   916     233  
   917     234      def files(self, rel: str, pattern: str = "*") -> list[Path]:
   918     235          base = self.path(rel)
   919     236          return sorted(p for p in base.glob(pattern) if p.is_file()) if base.is_dir() else []
   920     237  
   921     238      def art(self, *rels: str | Path) -> None:
   922     239          for r in rels:
   923     240              s = self.rel(r)
   924     241              if s not in self.artefacts:
   925     242                  self.artefacts.append(s)
   926     243  
   927     244      # ---- commands ----------------------------------------------------------------------------------------
   928     245      def _env(self, extra: dict | None = None) -> dict:
   929     246          env = envsafe.tool_env()
   930     247          env["ZS_ENGINE_ROOT"] = str(self.root)
   931     248          env.setdefault("PYTHONDONTWRITEBYTECODE", "1")
   932     249          env.update(extra or {})
   933     250          if extra:                                  # sanitise again: an override cannot bring back a billed key or token
   934     251              env = envsafe.tool_env(env)
   935     252          return env
   936     253  
   937     254      def _run(self, argv: list[str], timeout: int, cwd: Path | None, extra_env: dict | None) -> Cmd:
   938     255          t0 = time.time()
   939     256          hit = next((h for h in _BILLED_HOSTS for a in argv if h in str(a)), None)
   940     257          if hit:
   941     258              return Cmd(list(argv), 126, f"refused: the verifier does not call the billed host {hit}", 0.0)
   942     259          try:
   943     260              p = subprocess.run(argv, capture_output=True, text=True, timeout=timeout, cwd=str(cwd or self.root),
   944     261                                 env=self._env(extra_env), stdin=subprocess.DEVNULL, errors="replace")
   945     262              out = (p.stdout or "") + (("\n" + p.stderr) if p.stderr else "")
   946     263              big = len(out) > MAX_KEEP                # fail closed: a check must not scan only part of the output
   947     264              return Cmd(list(argv), p.returncode, out[-MAX_KEEP:], time.time() - t0, stdout=(p.stdout or "")[-MAX_KEEP:],
   948     265                         truncated=big)
   949     266          except subprocess.TimeoutExpired as exc:
   950     267              out = ((exc.stdout or b"").decode("utf-8", "replace") if isinstance(exc.stdout, bytes) else (exc.stdout or ""))
   951     268              return Cmd(list(argv), 124, out[-MAX_KEEP:], time.time() - t0, timed_out=True)
   952     269          except OSError as exc:
   953     270              return Cmd(list(argv), 127, f"cannot run {argv[0]}: {exc}", time.time() - t0)
   954     271  
   955     272      def sh(self, argv: list[str], *, timeout: int = 300, cwd: Path | None = None, env: dict | None = None,
   956     273             cache: bool = True, async_: bool = False) -> Cmd:
   957     274          """Run `argv` (once per verify run when `cache`) and record it in this check's proof. The shared result serves a
   958     275          check's first call only: when the same check runs the same command again (after a planted change), it runs again."""
   959     276          key = (tuple(argv), str(cwd or ""), tuple(sorted((env or {}).items())))
   960     277          if cache and (key in self._ran or self.nocache):
   961     278              cache = False
   962     279          self._ran.add(key)
   963     280          if not cache:
   964     281              cmd = self._run(argv, timeout, cwd, env)
   965     282          else:
   966     283              with self.shared._lock:
   967     284                  fut = self.shared._cmds.get(key)
   968     285                  mine = fut is None
   969     286                  if mine:
   970     287                      fut = Future()
   971     288                      self.shared._cmds[key] = fut
   972     289              if mine:
   973     290                  try:
   974     291                      fut.set_result(self._run(argv, timeout, cwd, env))
   975     292                  except BaseException as exc:         # pragma: no cover - _run does not raise
   976     293                      fut.set_exception(exc)
   977     294              cmd = fut.result()
   978     295          self.commands.append(cmd.record())
   979     296          return cmd
   980     297  
   981     298      def prefetch(self, argv: list[str], *, timeout: int = 900, env: dict | None = None) -> None:
   982     299          """Start a slow command in the background so the first check that needs it does not wait for it alone."""
   983     300          key = (tuple(argv), "", tuple(sorted((env or {}).items())))
   984     301          with self.shared._lock:
   985     302              if key in self.shared._cmds:
   986     303                  return
   987     304              self.shared._cmds[key] = self.shared.pool.submit(self._run, argv, timeout, None, env)
   988     305  
   989     306      def engine(self, *args: str, timeout: int = 300, env: dict | None = None, cache: bool = True) -> Cmd:
   990     307          return self.sh([str(self.root / "bin" / "engine"), "--root", str(self.root), *args], timeout=timeout,
   991     308                         env=env, cache=cache)
   992     309  
   993     310      def tool(self, name: str) -> str | None:
   994     311          from shutil import which
   995     312          return which(name, path=self._env().get("PATH"))
   996     313  
   997     314      # ---- results -----------------------------------------------------------------------------------------
   998     315      def _result(self, passed: bool, observed: str, **kw) -> dict:
   999     316          r = {"passed": bool(passed), "observed": observed}
  1000     317          r.update({k: v for k, v in kw.items() if v is not None})
  1001     318          return r
  1002     319  
  1003     320      def passed(self, observed: str, **kw) -> dict:
  1004     321          return self._result(True, observed, **kw)
  1005     322  
  1006     323      def failed(self, observed: str, blocker: str | None = None, **kw) -> dict:
  1007     324          return self._result(False, observed, blocker=blocker or observed, **kw)
  1008     325  
  1009     326      def waiting(self, observed: str, who: str, **kw) -> dict:
  1010     327          """Everything the machine can check holds, and the rest needs a named person's signed record."""
  1011     328          return self._result(False, observed, blocker=f"waiting on a person: {who}", waiting_on_person=True,
  1012     329                              waiting_for=who, **kw)
  1013     330  
  1014     331      def all_of(self, parts: list[tuple[str, bool, str]], **kw) -> dict:
  1015     332          """Combine named sub-checks (name, ok, detail). Passes only when every part passes; no part at all fails, and a
  1016     333          malformed evidence line met by `jsonl` adds a failing part."""
  1017     334          parts = list(parts)
  1018     335          if self.parse_errors:
  1019     336              parts.append(("every evidence JSONL line parses as a JSON object", False,
  1020     337                            f"{len(self.parse_errors)} malformed: " + "; ".join(self.parse_errors[:3])))
  1021     338          if not parts:
  1022     339              return self.failed("no check part ran", blocker="no check part ran: nothing was tested", parts=[], **kw)
  1023     340          bad = [f"{n}: {d}" for n, ok, d in parts if not ok]
  1024     341          obs = "; ".join(f"{'ok' if ok else 'FAIL'} {n} ({d})" for n, ok, d in parts)
  1025     342          parts_doc = [{"name": n, "ok": bool(ok), "detail": d} for n, ok, d in parts]
  1026     343          if bad:
  1027     344              return self.failed(obs[:3000], blocker="; ".join(bad)[:1500], parts=parts_doc, **kw)
  1028     345          return self.passed(obs[:3000], parts=parts_doc, **kw)
  1029     346  
  1030     347  
  1031     348  def new_ctx(shared: Shared, rid: str) -> Ctx:
  1032     349      return Ctx(shared, rid)
  1033     350  
  1034     351  
  1035     352  def env_has(name: str) -> bool:
  1036     353      return bool(os.environ.get(name))
  1037  
  1038   succeeded in 193ms:
  1039  .
  1040  ..
  1041  .gitignore
  1042  .pytest_cache
  1043  00-research
  1044  01-plan
  1045  02-stack
  1046  03-pipelines
  1047  04-agents
  1048  05-brand
  1049  06-templates
  1050  07-outputs
  1051  08-audit
  1052  09-mausbot
  1053  README.md
  1054  assets
  1055  bin
  1056  data
  1057  
  1058  hook: PreToolUse
  1059  hook: PreToolUse
  1060  hook: PreToolUse
  1061  hook: PreToolUse
  1062  hook: PreToolUse
  1063  hook: PreToolUse
  1064  hook: PreToolUse
  1065  hook: PreToolUse
  1066  hook: PreToolUse
  1067  hook: PreToolUse
  1068  hook: PreToolUse Completed
  1069  hook: PreToolUse Completed
  1070  hook: PreToolUse Completed
  1071  hook: PreToolUse Completed
  1072  exec
  1073  /bin/zsh -c 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py ../BRIEF.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
  1074  exec
  1075  /bin/zsh -c 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/ctx.py 96 245' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
  1076  hook: PreToolUse Completed
  1077  hook: PreToolUse Completed
  1078  hook: PreToolUse Completed
  1079  hook: PreToolUse Completed
  1080  exec
  1081  /bin/zsh -c 'ls 03-pipelines/verify/tests 08-audit/checks' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
  1082  exec
  1083  /bin/zsh -c 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py ../AGENTS.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
  1084   succeeded in 475ms:
  1085  03-pipelines/verify/tests:
  1086  __init__.py
  1087  __pycache__
  1088  test_decision_ticks.py
  1089  test_verify.py
  1090  
  1091  08-audit/checks:
  1092  A1.py
  1093  A2.py
  1094  A3.py
  1095  A4.py
  1096  B1.py
  1097  B2.py
  1098  B3.py
  1099  B4.py
  1100  B5.py
  1101  C1.py
  1102  C2.py
  1103  C3.py
  1104  C4.py
  1105  D1.py
  1106  D2.py
  1107  D3.py
  1108  D4.py
  1109  D5.py
  1110  D6.py
  1111  D7.py
  1112  D8.py
  1113  E1.py
  1114  E2.py
  1115  E3.py
  1116  E4.py
  1117  F1.py
  1118  F2.py
  1119  G1.py
  1120  G2.py
  1121  H1.py
  1122  H2.py
  1123  HG1.py
  1124  HG2.py
  1125  HG3.py
  1126  HG4.py
  1127  HG5.py
  1128  HG6.py
  1129  HG7.py
  1130  HG8.py
  1131  HG9.py
  1132  I1.py
  1133  I2.py
  1134  I3.py
  1135  I4.py
  1136  J1.py
  1137  K1.py
  1138  __pycache__
  1139  reviews
  1140  
  1141  hook: PreToolUse Completed
  1142  hook: PreToolUse Completed
  1143  exec
  1144  /bin/zsh -c "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG5|rights|rehearsal_scope|input_path' 03-pipelines/verify/tests/test_verify.py 03-pipelines/verify/runner.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
  1145   succeeded in 2047ms:
  1146       1  # ZS Agent Business — brief
  1147       2  
  1148       3  The anchor for the team and the agents. Read this first. When a ticket, plan or idea disagrees with
  1149       4  this page, this page wins until the team changes it. Change it only through a logged decision
  1150       5  (`plane/decide.sh`). Detail lives in `plans/v3-launch-plan-jan14.md`.
  1151       6  
  1152       7  Page view: `docs/brief.html` (regenerate it when this file changes).
  1153       8  
  1154       9  Last changed: 2026-11-19 (Savee reference board recorded; grill round 3, corrected after the recording audit). Status: **grill done; open items (⚠) go to the Mon Nov 23 review.**
  1155      10  
  1156      11  ## 1. Why we exist
  1157      12  Small businesses can run on agents: they get found, booked and followed up without hiring.
  1158      13  We prove it on ZeroSum first, then sell the same result to clients.
  1159      14  
  1160      15  ## 2. The launch
  1161      16  **Date: Thursday 2027-01-14** (58 days from 2026-11-17).
  1162      17  
  1163      18  By the Jan 14 soft launch, these are true:
  1164      19  1. The offer page is live on zerosumsolutions.com. (Agency booking goes live earlier.)
  1165      20  2. The product is built: guided start-your-business flow, agency, enterprise option and canvas.
  1166      21  3. Clients have used the agency, and at least one has accepted delivered work (numbers open, ZAB-53).
  1167      22  4. Our canvas, MCP tools and agent team made the launch assets.
  1168      23  
  1169      24  ⚠ The public campaign date (video, social posts, AEO pages; ads tabled) is open (ZAB-53).
  1170      25  
  1171      26  **Jan 14: everything is built and soft-launched to friends and family. Jan 15–27: find and fix bugs.
  1172      27  Jan 27: the public goes live** (ZAB-45). The portal is where people build their own business
  1173      28  themselves. Until then the agency sells and delivers by hand, to earn money, test every step on real
  1174      29  projects and show backers that people want it. The booking portal goes live earlier, for the agency
  1175      30  (ZAB-44).
  1176      31  
  1177      32  ⚠ Launch targets: **numbers not set (ZAB-53, Nov 23 review).** We sell services, not the platform: each
  1178      33  branch (AEO, websites, tools like the one built for Laura, smaller) is sold as a tool once it is tested
  1179      34  and works. Earlier work does not count. First clients for the build may be free; built and vetted tools
  1180      35  are always sold. Aim: about 20 free testers on the portal at once to see what breaks (ZAB-48).
  1181      36  
  1182      37  ## 3. What we sell
  1183      38  **A one-stop shop for starting a business and running it on AI**, with the canvas behind it for
  1184      39  marketing, video and websites (ZAB-1). Two versions: the agency (we do it, from now) and self-serve
  1185      40  (the portal). Jan 14 v1 has everything live: the guided start-your-business flow (sign up, answer
  1186      41  questions, agents draft a website, AEO starter pages and a booking page; the person edits and
  1187      42  publishes), the agency, an enterprise option and the canvas. The agency delivers the websites we already build, plus AEO, plus the back-end
  1188      43  systems (booking, CRM, follow-up). Fulfilled with tools we own: Mish (`od agency build`), zs-design,
  1189      44  zs-business.
  1190      45  
  1191      46  **Prices for solo operators (ZAB-7):** agency Launch Kit **$1,500** one-off (site, portfolio, booking,
  1192      47  AEO setup, social profiles); founding price **$750** for the first 3 clients in exchange for case-study
  1193      48  rights (⚠ whether free build clients use these slots is open, ZAB-53); Care plan **$99/month**. Self-serve in three tiers: **Solo $49, Pro $99, Enterprise $499 a
  1194      49  month** (the Enterprise figure is confirmed before it is published; the room said "500"), set by business size, features, seats and departments, with usage limits on image generation
  1195      50  and agents. Meagan dissents: self-serve at $37 or less. No free trial: a 14-day money-back promise, no questions
  1196      51  asked, and the account data is deleted on refund. The first month is the tier price. Devin drafts the
  1197      52  tier limits (usage, seats, departments) by Dec 1.
  1198      53  
  1199      54  Price ladder for established businesses (sales kit of 2026-11-10, kept):
  1200      55  $1,000 read-only check → website audit from $1,500 → assessment from $2,500 → first workflow from
  1201      56  $5,000 → Care $750/month; Hub Studio $99/month, Pro $199/month. Floor: $200 per founder hour.
  1202      57  
  1203      58  **Who we serve: solo operators who sell online — products, or themselves as a service** (a physical
  1204      59  service or what they know). Not narrowed to one niche. Mark (interior design) is an example and a possible free first client, not a
  1205      60  confirmed prospect. Warm candidates named in the room are on ZAB-32. Target
  1206      61  picks: build a data set of businesses ChatGPT and Claude recommend, study what the top ones do,
  1207      62  and sell to similar businesses that are not featured yet (ZAB-50). Research:
  1208      63  `research/04-solo-starters/segment-scores.md` (portfolio service solos score highest).
  1209      64  
  1210      65  ## 4. Three tracks, in parallel, no gates
  1211      66  
  1212      67  | Track | Outcome by launch | Owner | Tickets |
  1213      68  |---|---|---|---|
  1214      69  | A. Sell | Clients signed, delivered, paid; offer page live | Alex, Meagan | ZAB-1, 7, 32–38 |
  1215      70  | B. Market | Launch campaign live; AEO pages ranking in AI answers | Meagan, Alex | ZAB-3, 4, 6, 17, 39–43 |
  1216      71  | C. Canvas | Ships in the product on Jan 14; makes our launch assets (⚠ C-items due Dec 28 to confirm) | Alex, Devin | ZAB-8, 10–12, 22–31 |
  1217      72  | Platform | Domain MCPs and agent roles (SEO/AEO, content, sales first) | Devin | ZAB-5, 14–16, 18, 21 |
  1218      73  
  1219      74  Weekly cycles W1 (Nov 17–23) to W10 (Jan 22–27) on the ZAB board. The board is set up (2026-11-17): 96 tickets, each
  1220      75  with an owner, a module and a cycle; receipt `plane/setup-2026-11-17.receipt.json`. Soft-launch go/no-go: ZAB-44 on Jan 13. Backer: Devin raised it; no target, owner or timing yet (ZAB-48).
  1221      76  Rhythm: Monday cycle review; a daily written check-in on the board (done, next, stuck); decisions
  1222      77  logged the same day. Sell runs by email and text; no phone calls needed.
  1223      78  Hours a week until Jan 27 (ZAB-46): Devin 40, Alex 15, Meagan 15 (minimum). About 70 plus AI.
  1224      79  
  1225      80  ## 5. The canvas (ZAB-8, changed in round 2)
  1226      81  **Part of the product.** It must become lightweight and do everything a business needs to market
  1227      82  itself: websites, video, 3D, not only site code. We also use it to market ourselves. Board view (Excalidraw) plus flow view
  1228      83  (`@xyflow/react`), on Mish's media runtime (Higgsfield, HyperFrames, Kie) and `premium-video-engine`.
  1229      84  Savee and Rebrand Gallery are live panels, links only. Paper is not used in this track.
  1230      85  ⚠ Scope on Jan 14: nothing was cut ("we're gonna work hard, we got this"), but no feature list was
  1231      86  stated. Devin confirms the Jan 14 canvas scope and the C-items due Dec 28 at the Nov 23 review (ZAB-22).
  1232      87  Before it is sold, check that the media providers' terms allow customer-facing use (ZAB-56).
  1233      88  
  1234      89  **Savee reference board (ZAB-10, built 2026-11-19 through the Savee API, private).** Board "ZS Agent Business
  1235      90  canvas refs": https://savee.com/devszerosum/boards/zs-agent-business-canvas-refs/ (board id
  1236      91  `6afeaf823c9caf48bdf921d1`, short id `9pOJCIK`). Links only; nothing is copied into zs-design. Saves (id, Savee link, source):
  1237      92  `6afeaf853c9caf48bdf9b7c7` https://savee.com/i/SWaEhDe/ (mobbin.com v0 web) ·
  1238      93  `6afeaf853c9caf48bdf92bcb` https://savee.com/i/0xVT1jo/ (otm.work Tyler Mitchell) ·
  1239      94  `6af3e4c43c9caf47285b1395` https://savee.com/i/1rWkOcU/ (equipo-exe.com editorial) ·
  1240      95  `6afeaf853c9caf48bdf96855` https://savee.com/i/noUYkMn/ (land-book fernandopuente.es) ·
  1241      96  `6afeaf853c9caf48bdf9ad35` https://savee.com/i/daWNMhN/ (Behance corporate site) ·
  1242      97  `6afeaf853c9caf48bdf91f76` https://savee.com/i/IHzA9MA/ (Behance photographer landing) ·
  1243      98  `6afeaf853c9caf48bdf94e27` https://savee.com/i/SaX9foN/ (ashfall.studio Raycash) ·
  1244      99  `6afeaf853c9caf48bdf9ffde` https://savee.com/i/qCUeSHo/ (crsl.studio SWITCH) ·
  1245     100  `6afeaf853c9caf48bdf971bc` https://savee.com/i/D3k_S4i/ (Framer, superpower). Connection code: `canvas/connectors/` (PR #1).
  1246     101  
  1247     102  
  1248     103  ## 6. Rules that do not bend
  1249     104  - A person approves every send to a real person, every public post and every new spend.
  1250     105  - Agents read client data; they do not write it without approval of the exact action.
  1251     106  - Client records and brand kits live in zs-business only.
  1252     107  - Every shipped asset has a rights line: inputs, source, licence. A person checks every ad claim.
  1253     108  - Higgsfield: log job IDs on the ticket. (The credit cap was removed in the grill, 2026-11-17.)
  1254     109  - Spend approved in the grill: the Higgsfield Ultra plan at the Black Friday price (about 64% off);
  1255     110    Devin confirms the exact amount before buying (ZAB-49).
  1256     111  - Every ticket says what "done" looks like. One review round, then escalate.
  1257     112  
  1258     113  ## 7. What we do not do before launch
  1259     114  MCP marketplaces, generic AI wrapper SaaS, faceless channels (AI avatars: open, ZAB-54), paid ads (tabled until the product is
  1260     115  further along, checked every Monday; Devin said yes in principle, ZAB-47), copying third-party
  1261     116  catalogues (Savee, Rebrand Gallery, Refero, 60fps).
  1262     117  
  1263     118  ## 7a. Marketing (ZAB-3)
  1264     119  Channel 1: a build-in-public short vertical video on Instagram and TikTok every day
  1265     120  ("Day 1 of 58: building a company that lets anyone build a business from nothing"), with b-roll of
  1266     121  the build. No revenue promise in the hook. No director. Over the next few days the team builds the
  1267     122  account, content pillars, scripts and calendar together; filming starts at the Nov 23 meeting, and the
  1268     123  three of us film together each week when we meet (ZAB-17). Per-person "problem I hit today" videos are
  1269     124  a content idea. Meagan does not want to be a public face; she may appear in the first or the last
  1270     125  video. The first post date is open. Channel 2: warm email (approver and sender open, ZAB-55). AEO
  1271     126  content runs alongside. Cold email after the name: each person brings 5 names to the Monday Nov 23
  1272     127  review (Mishmash is out: a different company); we pick one and register the domain that day, then set
  1273     128  up mailboxes, warm them up and send (ZAB-51, ZAB-40, ZAB-41). Send date, tool and spend cap are open.
  1274     129  Devin's 3 existing addresses can be used to practise.
  1275     130  
  1276     131  ## 8. How we measure
  1277     132  Paid pilots, accepted work, cash collected, booked calls, and AI-answer citations for our 20 target
  1278     133  prompts. Not asset counts.
  1279     134  
  1280     135  ## 9. Where things are
  1281     136  - Board: ZS LazyGurl → project ZAB (96 tickets, cycles W1–W10; set up 2026-11-17, receipt
  1282     137    `plane/setup-2026-11-17.receipt.json`). CLI: `zs-plane list --project ZAB`.
  1283     138  - Plan: `plans/v3-launch-plan-jan14.md` (v1 and v2 kept for reference).
  1284     139  - Decisions: `meeting/decisions.md` (also posted on the tickets).
  1285     140  - Research: `research/02-meeting-questions/answers.md`, `research/01-mcp-discovery/`.
  1286  
  1287   succeeded in 1921ms:
  1288       1  # zs-agent-business — rules for agents
  1289       2  
  1290       3  This repo is ZS Agent Business: the launch of the agent-run business (soft launch 2027-01-14,
  1291       4  public 2027-01-27). Private repo `ZeroSum-Solutions/zs-agent-business`, owner Devin. These rules
  1292       5  add to `~/AGENTS.md` and win where they differ.
  1293       6  
  1294       7  ## Start here
  1295       8  1. Read `BRIEF.md`. It is the anchor: when a ticket, plan or idea disagrees with it, BRIEF.md wins.
  1296       9  2. Detail: `plans/v3-launch-plan-jan14.md`. Decisions: `meeting/decisions.md`.
  1297      10  3. Confirm you are in the right place: `git config --get remote.origin.url` must name
  1298      11     `ZeroSum-Solutions/zs-agent-business` on github.com (with or without `.git`); `zs-plane next`
  1299      12     prints `project ZAB` here. If your task belongs to another project, stop and go to that repo;
  1300      13     do not do it from here.
  1301      14  
  1302      15  ## Tracker: Plane project ZAB only
  1303      16  - This repo's tickets are `ZAB-n`. Inside this repo, `zs-plane list|next|new` default to ZAB.
  1304      17  - Queue writes (`claim`, `release`, `handoff`, `block`, `review`, `finish`) take a full key
  1305      18    (`ZAB-12`, not `12`) and work only from this repo or a worktree of it. Never claim or move ENG or
  1306      19    ZSB tickets for work done here.
  1307      20  - Log a decision with `plane/decide.sh ZAB-n "text"` (posts on the ticket and appends to
  1308      21    `meeting/decisions.md`). Only a person makes a decision; agents record what was said.
  1309      22  - Only tickets with "Agent ready" are agent work. "Needs human" tickets are for Devin, Alex or Meagan.
  1310      23  
  1311      24  ## What lives where
  1312      25  | Here (this repo) | Elsewhere — read only from this repo |
  1313      26  |---|---|
  1314      27  | Brief, plans, meeting notes, research, `plane/` scripts | `~/projects/zs-business`: client records, brand kits, CRM, booking (ZSB tickets) |
  1315      28  | The canvas app: `canvas/app/` | `~/projects/mish`: media runtime, `od` CLI — call it over HTTP/CLI |
  1316      29  | Board setup receipts (`plane/*.receipt.json`) | zs-design: reference MCP |
  1317      30  
  1318      31  A change another repo needs is made in that repo, under its own AGENTS.md, on its own branch and
  1319      32  ticket. Do not edit files outside this repo from a session started here.
  1320      33  
  1321      34  Exception, tooling tickets: ZAB-21 (agent queue) and similar tickets change shared tools in
  1322      35  `~/bin` (repo `wiggdevin/zs-bin`). Do that work in `~/bin` under `~/AGENTS.md`, with its own
  1323      36  branch, and name the ZAB ticket in the commit. The ZAB ticket records the result and tracks
  1324      37  acceptance; claim it with `zs-plane claim ZAB-21 --as <name> --anywhere` from `~/bin`.
  1325      38  
  1326      39  ## Hard rules (from BRIEF.md §6)
  1327      40  - A person approves every send to a real person, every public post and every new spend.
  1328      41  - Agents read client data; they do not write it without approval of the exact action. Client
  1329      42    records and brand kits live in zs-business only, never in this repo.
  1330      43  - Every shipped asset has a rights line: inputs, source, licence. Log Higgsfield job IDs on the ticket.
  1331      44  - Every ticket says what "done" looks like.
  1332      45  
  1333      46  ## Git
  1334      47  - Docs, plans, meeting notes, research and `plane/` data: commit to `main` and push (the team's
  1335      48    working log). Code under `canvas/` goes on a feature branch with the `ZAB-n` key in the branch
  1336      49    name and lands through `~/bin/zs-land`.
  1337      50  - Conventional commits, no AI attribution lines.
  1338      51  
  1339      52  ## Memory
  1340      53  zs-memory project namespace: `zero-fleet__zs-agent-business`. Do not write this project's facts
  1341      54  into another project's namespace.
  1342  
  1343   succeeded in 2522ms:
  1344      96  
  1345      97      def json(self) -> Any:
  1346      98          """The last JSON document in the output (a whole-output document first, then the last line that parses).
  1347      99          Stdout is tried on its own first, so a warning on stderr does not hide a multi-line JSON document."""
  1348     100          if self.stdout is not None and self.stdout.strip():
  1349     101              so = self.stdout.strip()
  1350     102              try:
  1351     103                  return json.loads(so)
  1352     104              except ValueError:
  1353     105                  pass
  1354     106              i = so.find("{")
  1355     107              if i >= 0:
  1356     108                  try:
  1357     109                      return json.JSONDecoder().raw_decode(so, i)[0]
  1358     110                  except ValueError:
  1359     111                      pass
  1360     112          text = self.out.strip()
  1361     113          try:
  1362     114              return json.loads(text)
  1363     115          except ValueError:
  1364     116              pass
  1365     117          start = text.find("\n{")
  1366     118          while start != -1:
  1367     119              try:
  1368     120                  return json.loads(text[start + 1:])
  1369     121              except ValueError:
  1370     122                  start = text.find("\n{", start + 1)
  1371     123          for ln in reversed(text.splitlines()):
  1372     124              try:
  1373     125                  return json.loads(ln)
  1374     126              except ValueError:
  1375     127                  continue
  1376     128          raise ValueError("no JSON in the command output")
  1377     129  
  1378     130  
  1379     131  class Shared:
  1380     132      """State shared by every check of one run: the command cache, the file hash cache, the prefetch pool."""
  1381     133  
  1382     134      def __init__(self, root: Path, run_id: str, acceptance: str = ACCEPT):
  1383     135          if not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,63}", str(acceptance)):
  1384     136              raise ValueError(f"bad run name {acceptance!r}: lower-case letters, digits and dashes only")
  1385     137          self.root = root
  1386     138          self.run_id = run_id
  1387     139          self.acceptance = acceptance              # the --run name: A and O are derived from it, not fixed to acceptance-01
  1388     140          self._cmds: dict[tuple, Future] = {}
  1389     141          self._lock = threading.Lock()
  1390     142          self._shas: dict[tuple, str] = {}         # (path, inode, size, mtime_ns) -> sha256: a changed file is hashed again
  1391     143          self.pool = ThreadPoolExecutor(max_workers=3, thread_name_prefix="verify-prefetch")
  1392     144          self.results: dict[str, dict] = {}        # check id -> record, filled by the runner as checks finish
  1393     145  
  1394     146      def close(self) -> None:
  1395     147          self.pool.shutdown(wait=False, cancel_futures=True)
  1396     148  
  1397     149  
  1398     150  class Ctx:
  1399     151      def __init__(self, shared: Shared, rid: str):
  1400     152          self.shared = shared
  1401     153          self.rid = rid
  1402     154          self.root = shared.root
  1403     155          self.O = self.root / "07-outputs" / shared.acceptance
  1404     156          self.A = self.root / "08-audit" / shared.acceptance
  1405     157          self.commands: list[dict] = []
  1406     158          self.inputs: dict[str, str] = {}
  1407     159          self.artefacts: list[str] = []
  1408     160          self.notes: list[str] = []
  1409     161          self.parse_errors: list[str] = []          # malformed evidence lines met by `jsonl`; `all_of` fails on any
  1410     162          self._ran: set[tuple] = set()              # command keys this check already ran: a repeat runs again
  1411     163          self.nocache = False                       # True: every command of this context runs fresh (a reproducibility pass)
  1412     164  
  1413     165      # ---- files -------------------------------------------------------------------------------------------
  1414     166      def path(self, rel: str | Path) -> Path:
  1415     167          p = Path(rel)
  1416     168          return p if p.is_absolute() else self.root / p
  1417     169  
  1418     170      def rel(self, p: str | Path) -> str:
  1419     171          try:
  1420     172              return Path(p).resolve().relative_to(self.root.resolve()).as_posix()
  1421     173          except ValueError:
  1422     174              return str(p)
  1423     175  
  1424     176      def exists(self, rel: str | Path) -> bool:
  1425     177          return self.path(rel).exists()
  1426     178  
  1427     179      def sha(self, rel: str | Path) -> str | None:
  1428     180          p = self.path(rel)
  1429     181          if not p.is_file():
  1430     182              return None
  1431     183          try:
  1432     184              st = p.stat()
  1433     185          except OSError:
  1434     186              return None
  1435     187          key = (str(p.resolve()), st.st_ino, st.st_size, st.st_mtime_ns)
  1436     188          with self.shared._lock:
  1437     189              if key in self.shared._shas:
  1438     190                  h = self.shared._shas[key]
  1439     191                  self.inputs[self.rel(p)] = h
  1440     192                  return h
  1441     193          h = sha256_file(p)
  1442     194          with self.shared._lock:
  1443     195              self.shared._shas[key] = h
  1444     196          self.inputs[self.rel(p)] = h
  1445     197          return h
  1446     198  
  1447     199      def json(self, rel: str | Path, default: Any = None) -> Any:
  1448     200          p = self.path(rel)
  1449     201          if not p.is_file():
  1450     202              return default
  1451     203          self.sha(p)
  1452     204          try:
  1453     205              return json.loads(p.read_text(encoding="utf-8"))
  1454     206          except (OSError, ValueError):
  1455     207              return default
  1456     208  
  1457     209      def text(self, rel: str | Path, default: str = "") -> str:
  1458     210          p = self.path(rel)
  1459     211          if not p.is_file():
  1460     212              return default
  1461     213          self.sha(p)
  1462     214          return p.read_text(encoding="utf-8", errors="replace")
  1463     215  
  1464     216      def jsonl(self, rel: str | Path, *, strict: bool = True) -> list[dict]:
  1465     217          """The JSON object rows of a JSONL file. A non-empty line that does not parse to an object is left out and, when
  1466     218          `strict`, recorded in `parse_errors`, which fails the check in `all_of` (a torn or planted row cannot hide)."""
  1467     219          out = []
  1468     220          for n, ln in enumerate(self.text(rel).splitlines(), 1):
  1469     221              ln = ln.strip()
  1470     222              if not ln:
  1471     223                  continue
  1472     224              try:
  1473     225                  row = json.loads(ln)
  1474     226              except ValueError:
  1475     227                  row = None
  1476     228              if isinstance(row, dict):
  1477     229                  out.append(row)
  1478     230              elif strict:
  1479     231                  self.parse_errors.append(f"{self.rel(self.path(rel))}:{n}: not a JSON object: {redact(ln[:60])}")
  1480     232          return out
  1481     233  
  1482     234      def files(self, rel: str, pattern: str = "*") -> list[Path]:
  1483     235          base = self.path(rel)
  1484     236          return sorted(p for p in base.glob(pattern) if p.is_file()) if base.is_dir() else []
  1485     237  
  1486     238      def art(self, *rels: str | Path) -> None:
  1487     239          for r in rels:
  1488     240              s = self.rel(r)
  1489     241              if s not in self.artefacts:
  1490     242                  self.artefacts.append(s)
  1491     243  
  1492     244      # ---- commands ----------------------------------------------------------------------------------------
  1493     245      def _env(self, extra: dict | None = None) -> dict:
  1494  
  1495   succeeded in 820ms:
  1496  hook: PreToolUse
  1497  hook: PreToolUse
  1498  hook: PreToolUse
  1499  hook: PreToolUse
  1500  hook: PreToolUse
  1501  hook: PreToolUse
  1502  hook: PreToolUse
  1503  hook: PreToolUse
  1504  hook: PreToolUse
  1505  hook: PreToolUse
  1506  hook: PreToolUse
  1507  hook: PreToolUse
  1508  hook: PreToolUse Completed
  1509  hook: PreToolUse Completed
  1510  exec
  1511  /bin/zsh -c 'ls 07-outputs/acceptance-01 07-outputs/acceptance-01/day01/v1 07-outputs/acceptance-01/day01/seeded' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
  1512  hook: PreToolUse Completed
  1513  hook: PreToolUse Completed
  1514  hook: PreToolUse Completed
  1515  hook: PreToolUse Completed
  1516  hook: PreToolUse Completed
  1517  hook: PreToolUse Completed
  1518  exec
  1519  /bin/zsh -c "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'def all_of|def passed|def failed|def waiting' 03-pipelines/verify/ctx.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
  1520  exec
  1521  /bin/zsh -c 'ls -R 08-audit/checks/reviews' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
  1522  exec
  1523  /bin/zsh -c 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /Users/zero-suminc./.codex/skills/typesafe-jev/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
  1524   succeeded in 449ms:
  1525  07-outputs/acceptance-01:
  1526  aeo
  1527  calendar.html
  1528  calendar.json
  1529  day01
  1530  email
  1531  intel
  1532  learning
  1533  manifest.json
  1534  product
  1535  review.html
  1536  stills
  1537  week
  1538  
  1539  07-outputs/acceptance-01/day01/seeded:
  1540  planted-secret-frame.png
  1541  planted-secret-masked.png
  1542  
  1543  07-outputs/acceptance-01/day01/v1:
  1544  blocks.json
  1545  caption-ig.txt
  1546  caption-schedule.json
  1547  caption-tiktok.txt
  1548  captions.vtt
  1549  cover.png
  1550  cut-sheet.md
  1551  edl.json
  1552  excerpts.json
  1553  final-9x16.mp4
  1554  inputs.json
  1555  judge.json
  1556  manifest.json
  1557  original-excerpts-360.mp4
  1558  post-checklist.md
  1559  proof-shot.png
  1560  proxy-480.mp4
  1561  qc.json
  1562  redactions.json
  1563  render.json
  1564  review.html
  1565  rights.json
  1566  
  1567   succeeded in 277ms:
  1568  A1.json
  1569  A2.json
  1570  A3.json
  1571  A4.json
  1572  B1.json
  1573  B2.json
  1574  B3.json
  1575  B4.json
  1576  B5.json
  1577  C1.json
  1578  C2.json
  1579  C3.json
  1580  C4.json
  1581  D1.json
  1582  D2.json
  1583  D3.json
  1584  D4.json
  1585  D5.json
  1586  D6.json
  1587  D7.json
  1588  D8.json
  1589  E1.json
  1590  E2.json
  1591  E3.json
  1592  E4.json
  1593  F1.json
  1594  F2.json
  1595  G1.json
  1596  G2.json
  1597  H1.json
  1598  H2.json
  1599  HG1.json
  1600  HG2.json
  1601  HG3.json
  1602  HG4.json
  1603  HG5.json
  1604  HG6.json
  1605  HG7.json
  1606  HG8.json
  1607  HG9.json
  1608  I1.json
  1609  I2.json
  1610  I3.json
  1611  I4.json
  1612  J1.json
  1613  K1.json
  1614  _core.json
  1615  transcripts
  1616  
  1617  08-audit/checks/reviews/transcripts:
  1618  P11-sol.exit
  1619  P11-sol.md
  1620  audit-carbon-A.exit
  1621  audit-carbon-A.md
  1622  audit-carbon-B.exit
  1623  audit-carbon-B.md
  1624  audit-carbon-C.exit
  1625  audit-carbon-C.md
  1626  audit-carbon-D.exit
  1627  audit-carbon-D.md
  1628  audit-carbon-E.exit
  1629  audit-carbon-E.md
  1630  audit-carbon-FG.exit
  1631  audit-carbon-FG.md
  1632  audit-carbon-HGa.exit
  1633  audit-carbon-HGa.md
  1634  audit-carbon-HGb.exit
  1635  audit-carbon-HGb.md
  1636  audit-carbon-HI.exit
  1637  audit-carbon-HI.md
  1638  audit-carbon-JK.exit
  1639  audit-carbon-JK.md
  1640  audit-carbon-core-a.exit
  1641  audit-carbon-core-a.md
  1642  audit-carbon-core-b.exit
  1643  audit-carbon-core-b.md
  1644  audit-deepseek-A.exit
  1645  audit-deepseek-A.md
  1646  audit-deepseek-B.exit
  1647  audit-deepseek-B.md
  1648  audit-deepseek-C.exit
  1649  audit-deepseek-C.md
  1650  audit-deepseek-D.exit
  1651  audit-deepseek-D.md
  1652  audit-deepseek-E.exit
  1653  audit-deepseek-E.md
  1654  audit-deepseek-FG.exit
  1655  audit-deepseek-FG.md
  1656  audit-deepseek-HGa.exit
  1657  audit-deepseek-HGa.md
  1658  audit-deepseek-HGb.exit
  1659  audit-deepseek-HGb.md
  1660  audit-deepseek-HI.exit
  1661  audit-deepseek-HI.md
  1662  audit-deepseek-JK.exit
  1663  audit-deepseek-JK.md
  1664  audit-deepseek-core-a.exit
  1665  audit-deepseek-core-a.md
  1666  audit-deepseek-core-b.exit
  1667  audit-deepseek-core-b.md
  1668  audit-grok-A.exit
  1669  audit-grok-A.md
  1670  audit-grok-B.exit
  1671  audit-grok-B.md
  1672  audit-grok-C.exit
  1673  audit-grok-C.md
  1674  audit-grok-D.exit
  1675  audit-grok-D.md
  1676  audit-grok-E.exit
  1677  audit-grok-E.md
  1678  audit-grok-FG.exit
  1679  audit-grok-FG.md
  1680  audit-grok-HGa.exit
  1681  audit-grok-HGa.md
  1682  audit-grok-HGb.exit
  1683  audit-grok-HGb.md
  1684  audit-grok-HI.exit
  1685  audit-grok-HI.md
  1686  audit-grok-JK.exit
  1687  audit-grok-JK.md
  1688  audit-grok-core-a.exit
  1689  audit-grok-core-a.md
  1690  audit-grok-core-b.exit
  1691  audit-grok-core-b.md
  1692  confirm-A.exit
  1693  confirm-A.md
  1694  confirm-B.exit
  1695  confirm-B.md
  1696  confirm-C.exit
  1697  confirm-C.md
  1698  confirm-D.exit
  1699  confirm-D.md
  1700  confirm-E.exit
  1701  confirm-E.md
  1702  confirm-FG.exit
  1703  confirm-FG.md
  1704  confirm-HGb.exit
  1705  confirm-HGb.md
  1706  confirm-HI.exit
  1707  confirm-HI.md
  1708  confirm-core.exit
  1709  confirm-core.md
  1710  r2-A.exit
  1711  r2-A.md
  1712  r2-B.exit
  1713  r2-B.md
  1714  r2-C.exit
  1715  r2-C.md
  1716  r2-D.exit
  1717  r2-D.md
  1718  r2-E.exit
  1719  r2-E.md
  1720  r2-FG.exit
  1721  r2-FG.md
  1722  r2-HGa.exit
  1723  r2-HGa.md
  1724  r2-HGb.exit
  1725  r2-HGb.md
  1726  r2-HI.exit
  1727  r2-HI.md
  1728  r3-HI.exit
  1729  r3-HI.md
  1730  r4-I.exit
  1731  r4-I.md
  1732  round1-A.exit
  1733  round1-A.md
  1734  round1-B.exit
  1735  round1-B.md
  1736  round1-C.exit
  1737  round1-C.md
  1738  round1-D.exit
  1739  round1-D.md
  1740  round1-E.exit
  1741  round1-E.md
  1742  round1-FG.exit
  1743  round1-FG.md
  1744  round1-HGa.exit
  1745  round1-HGa.md
  1746  round1-HGb.exit
  1747  round1-HGb.md
  1748  round1-HI.exit
  1749  round1-HI.md
  1750  round1-JK.exit
  1751  round1-JK.md
  1752  round1-core-a.exit
  1753  round1-core-a.md
  1754  round1-core-b.exit
  1755  round1-core-b.md
  1756  s1-A1.exit
  1757  s1-A1.md
  1758  s1-A2.exit
  1759  s1-A2.md
  1760  s1-A3.exit
  1761  s1-A3.md
  1762  s1-A4.exit
  1763  s1-A4.md
  1764  s1-B1.exit
  1765  s1-B1.md
  1766  s1-B2.exit
  1767  s1-B2.md
  1768  s1-B3.exit
  1769  s1-B3.md
  1770  s1-B4.exit
  1771  s1-B4.md
  1772  s1-B5.exit
  1773  s1-B5.md
  1774  s1-C1.exit
  1775  s1-C1.md
  1776  s1-C2.exit
  1777  s1-C2.md
  1778  s1-C3.exit
  1779  s1-C3.md
  1780  s1-C4.exit
  1781  s1-C4.md
  1782  s1-D1.exit
  1783  s1-D1.md
  1784  s1-D2.exit
  1785  s1-D2.md
  1786  s1-D3.exit
  1787  s1-D3.md
  1788  s1-D4.exit
  1789  s1-D4.md
  1790  s1-D5.exit
  1791  s1-D5.md
  1792  s1-D6.exit
  1793  s1-D6.md
  1794  s1-D7.exit
  1795  s1-D7.md
  1796  s1-D8.exit
  1797  s1-D8.md
  1798  s1-E1.exit
  1799  s1-E1.md
  1800  s1-E2.exit
  1801  s1-E2.md
  1802  s1-E3.exit
  1803  s1-E3.md
  1804  s1-E4.exit
  1805  s1-E4.md
  1806  s1-F1.exit
  1807  s1-F1.md
  1808  s1-F2.exit
  1809  s1-F2.md
  1810  s1-G1.exit
  1811  s1-G1.md
  1812  s1-G2.exit
  1813  s1-G2.md
  1814  s1-H1.exit
  1815  s1-H1.md
  1816  s1-H2.exit
  1817  s1-H2.md
  1818  s1-HG1.exit
  1819  s1-HG1.md
  1820  s1-HG2.exit
  1821  s1-HG2.md
  1822  s1-HG3.exit
  1823  s1-HG3.md
  1824  s1-HG4.exit
  1825  s1-HG4.md
  1826  s1-HG5.exit
  1827  s1-HG5.md
  1828  s1-HG6.exit
  1829  s1-HG6.md
  1830  s1-HG7.exit
  1831  s1-HG7.md
  1832  s1-HG8.exit
  1833  s1-HG8.md
  1834  s1-HG9.exit
  1835  s1-HG9.md
  1836  s1-I1.exit
  1837  s1-I1.md
  1838  s1-I2.exit
  1839  s1-I2.md
  1840  s1-I3.exit
  1841  s1-I3.md
  1842  s1-I4.exit
  1843  s1-I4.md
  1844  s1-J1.exit
  1845  s1-J1.md
  1846  s1-K1.exit
  1847  s1-K1.md
  1848  s1-core.exit
  1849  s1-core.md
  1850  t1-A1.exit
  1851  t1-A1.md
  1852  t1-A2.exit
  1853  t1-A2.md
  1854  t1-A3.exit
  1855  t1-A3.md
  1856  t1-A4.exit
  1857  t1-A4.md
  1858  t1-B1.exit
  1859  t1-B1.md
  1860  t1-B2.exit
  1861  t1-B2.md
  1862  t1-B3.exit
  1863  t1-B3.md
  1864  t1-B4.exit
  1865  t1-B4.md
  1866  t1-B5.exit
  1867  t1-B5.md
  1868  t1-C1.exit
  1869  t1-C1.md
  1870  t1-C2.exit
  1871  t1-C2.md
  1872  t1-C3.exit
  1873  t1-C3.md
  1874  t1-C4.exit
  1875  t1-C4.md
  1876  t1-D1.exit
  1877  t1-D1.md
  1878  t1-D2.exit
  1879  t1-D2.md
  1880  t1-D3.exit
  1881  t1-D3.md
  1882  t1-D4.exit
  1883  t1-D4.md
  1884  t1-D5.exit
  1885  t1-D5.md
  1886  t1-D6.exit
  1887  t1-D6.md
  1888  t1-D7.exit
  1889  t1-D7.md
  1890  t1-D8.exit
  1891  t1-D8.md
  1892  t1-E1.exit
  1893  t1-E1.md
  1894  t1-E2.exit
  1895  t1-E2.md
  1896  t1-E3.exit
  1897  t1-E3.md
  1898  t1-E4.exit
  1899  t1-E4.md
  1900  t1-F1.exit
  1901  t1-F1.md
  1902  t1-F2.exit
  1903  t1-F2.md
  1904  t1-G1.exit
  1905  t1-G1.md
  1906  t1-G2.exit
  1907  t1-G2.md
  1908  t1-H1.exit
  1909  t1-H1.md
  1910  t1-H2.exit
  1911  t1-H2.md
  1912  t1-HG1.exit
  1913  t1-HG1.md
  1914  t1-HG2.exit
  1915  t1-HG2.md
  1916  t1-HG3.exit
  1917  t1-HG3.md
  1918  t1-HG4.exit
  1919  t1-HG4.md
  1920  t1-HG5.exit
  1921  t1-HG5.md
  1922  t1-HG6.exit
  1923  t1-HG6.md
  1924  t1-HG7.exit
  1925  t1-HG7.md
  1926  t1-HG8.exit
  1927  t1-HG8.md
  1928  t1-HG9.exit
  1929  t1-HG9.md
  1930  t1-I1.exit
  1931  t1-I1.md
  1932  t1-I2.exit
  1933  t1-I2.md
  1934  t1-I3.exit
  1935  t1-I3.md
  1936  t1-I4.exit
  1937  t1-I4.md
  1938  t1-J1.exit
  1939  t1-J1.md
  1940  t1-K1.exit
  1941  t1-K1.md
  1942  t2-A1.exit
  1943  t2-A1.md
  1944  t2-A2.exit
  1945  t2-A2.md
  1946  t2-A3.exit
  1947  t2-A3.md
  1948  t2-A4.exit
  1949  t2-A4.md
  1950  t2-B1.exit
  1951  t2-B1.md
  1952  t2-B2.exit
  1953  t2-B2.md
  1954  t2-B3.exit
  1955  t2-B3.md
  1956  t2-B5.exit
  1957  t2-B5.md
  1958  t2-C2.exit
  1959  t2-C2.md
  1960  t2-HG4.exit
  1961  t2-HG4.md
  1962  t2-HG5.exit
  1963  t2-HG5.md
  1964  t2-J1.exit
  1965  t2-J1.md
  1966  t2-K1.exit
  1967  t2-K1.md
  1968  t3-A1.exit
  1969  t3-A1.md
  1970  t3-A2.exit
  1971  t3-A2.md
  1972  t3-A3.exit
  1973  t3-A3.md
  1974  t3-A4.exit
  1975  t3-A4.md
  1976  t3-B5.exit
  1977  t3-B5.md
  1978  t3-C2.exit
  1979  t3-C2.md
  1980  t3-HG5.md
  1981  t4-A1.exit
  1982  t4-A1.md
  1983  t4-A2.exit
  1984  t4-A2.md
  1985  t4-A4.exit
  1986  t4-A4.md
  1987  t4-C2.exit
  1988  t4-C2.md
  1989  
  1990  hook: PreToolUse Completed
  1991  hook: PreToolUse Completed
  1992  exec
  1993  /bin/zsh -c "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG5|rehearsal_scope|internal_rehearsal|rights.json' 03-pipelines/verify/tests/*.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
  1994   succeeded in 759ms:
  1995  03-pipelines/verify/ctx.py:320:    def passed(self, observed: str, **kw) -> dict:
  1996  03-pipelines/verify/ctx.py:323:    def failed(self, observed: str, blocker: str | None = None, **kw) -> dict:
  1997  03-pipelines/verify/ctx.py:326:    def waiting(self, observed: str, who: str, **kw) -> dict:
  1998  03-pipelines/verify/ctx.py:331:    def all_of(self, parts: list[tuple[str, bool, str]], **kw) -> dict:
  1999  
  2000   succeeded in 1948ms:
  2001       1  ---
  2002       2  name: typesafe-jev
  2003       3  description: "Use proactively, without being asked, whenever a step needs a typed judgment over text, structured data or images: classify or route items into a known set, triage, score against a rubric, rank candidates, pick one option, check whether evidence supports a claim (PR claims vs CI logs, docs vs code, answers vs sources), or judge screenshots and photos (build vs reference, missing element, classify an image). Calls TypeSafe Jev through the jev_evaluate MCP tool. NOT for generating text or code, maths, counting, date arithmetic, or open-ended reasoning."
  2004       4  version: 1.3.0
  2005       5  author: codex
  2006       6  license: MIT
  2007       7  platforms: [macos]
  2008       8  metadata:
  2009       9    hermes:
  2010      10      tags: [jev, typesafe, decisions, evidence]
  2011      11      related_skills: [zs-credential-access]
  2012      12    zs:
  2013      13      tier: [codex, claude-code, gemini]
  2014      14      lane: curated
  2015      15      origin: agent-created
  2016      16      provenance: "2026-10-04 live Codex MCP checks and official TypeSafe documentation"
  2017      17      crafted: true
  2018      18  ---
  2019      19  
  2020      20  # TypeSafe Jev
  2021      21  
  2022      22  Use Jev for focused judgments over text, structured state and images; let the driver model handle reasoning, code, and prose.
  2023      23  
  2024      24  **Images (since 2026-10-25):** Jev 1.13+ reads PNG and JPEG images (TypeSafe calls it "dreamer-ready": fine for QA and prototypes, still changing). Pass `images: {"img-live": "/abs/path.png"}` to `jev_evaluate` (or `jev_client.evaluate(..., images=...)` / `jev-decide`) and write each reference where the image belongs. Limits, request shape, costs and calibration: [references/images.md](references/images.md).
  2025      25  
  2026      26  Devin's standing instruction (2026-10-05): reach for Jev automatically. Any time you are about to make the driver model pick a label, a route, a yes/no or a level for one or many items, send that step to Jev instead and act on its probabilities.
  2027      27  
  2028      28  ## When to use
  2029      29  
  2030      30  Use for claim support, passage relevance, explicit copy rubrics, or selection among known workflows. For request examples and application integration docs, read [references/usage.md](references/usage.md).
  2031      31  
  2032      32  Typical engineering uses: label many items in one call (one question per item, up to 32); route a task to a lane or handler; gate an action on a Noul threshold; check a PR description, changelog or report against its CI log or diff excerpt; rank search hits or files by relevance before reading them; score copy or UI text on separate rubric dimensions; compare a screenshot of a build with its reference (clone vs live, mock vs implementation) or classify images.
  2033      33  
  2034      34  ## When not to use
  2035      35  
  2036      36  Use code for exact calculations, counts, dates, and quote existence. Use pixel diffs for exact offsets and heights; Jev judges what a person would see, not pixel positions. Broad architectural analysis and explanations belong with a reasoning model.
  2037      37  
  2038      38  ## Connected tools
  2039      39  
  2040      40  In Claude Code the tool is `mcp__mishmash-jev__jev_evaluate` (load it with ToolSearch if deferred). In Codex, discover `mcp__mishmash_jev__jev_evaluate` and `mcp__mishmash_jev__jev_list_models`. In Antigravity (`agy`), the server is `mishmash-jev` in `~/.gemini/config/mcp_config.json` (added 2026-10-13). Other harnesses may expose the same suffixes under another server name. The local server ID is `mishmash-jev`; retain this compatibility name.
  2041      41  
  2042      42  The adapter at `/Users/zero-suminc./projects/tools/dsh-jev-mcp/bridge.mjs` resolves credentials through ZS Vault. Call the MCP tools without handling the key. Each evaluation makes one billable TypeSafe request: input tokens only, about $0.042 per million, so cost is not a reason to skip it. Limits per request: 64k tokens total, 32k for state plus the longest question. Local limits: 32 questions, 96 KB serialized JSON, 20-second API timeout. The byte limit does not prove compliance with provider token limits.
  2043      43  
  2044      44  ## Shape the judgment
  2045      45  
  2046      46  1. Supply relevant source excerpts, observed results, and draft claims as named fields in `state`. A URL alone supplies no document content. Mark absent test receipts as unverified before semantic review.
  2047      47  2. Write one coherent judgment per question. Put its complete meaning in `instructions`; question IDs are lookup keys and do not enter inference. Refer to fields with backticked paths such as `claims[0]` and `sources[0].text`.
  2048      48  3. Choose `choice` for competing categories, `noul` for probability of yes, or `score` for a single dimension on ordered descriptive levels. Include `insufficient_evidence` or `none` when appropriate. For claim checks, distinguish unsupported evidence from explicit contradiction.
  2049      49  4. Batch independent questions sharing the same state. Each is isolated; it cannot read another answer. Make another call when new evidence or options depend on an earlier result.
  2050      50  5. Inspect distributions and the actual returned model. Choice/Score confidence measures distribution concentration, not verified accuracy. Noul has no separate confidence; near 0.5 means uncertainty. Compute counts, composite scores, and weights in code.
  2051      51  
  2052      52  For unexpected results, inspect exact wording, field paths, evidence, and option order. A broad completeness Score can confuse discovery with evaluation; use separate evidence questions and combine their answers in code. Test consequential thresholds on representative cases. Cookbook thresholds are examples.
  2053      53  
  2054      54  Measured on Mishh (audit 2026-10-09, ~/Inbox/notes/mishmash/2026-10/2026-10-09-mishh-jev-audit.md): for PR-claim checks, put the diff hunks in state, not just file paths (path-only evidence scored a real claim at 0.72). Review-finding dedup with Jev beats keyword overlap; use it. Do not use Jev for CI failure triage when a deterministic rule covers the failure (every sampled Mishh failure was the draft-PR gate). Jev's own confidence can saturate at 1.0 on routing; gate on your threshold, not on its confidence field.
  2055      55  
  2056      56  Known jev-1.13 edges (docs page "Jev 1.13 jaggedness", reviewed 2026-10-05): it reads instructions literally, cannot count or compare numbers and dates, loses accuracy with irrelevant state, can lean toward the first Choice option, and can be steered by adversarial text in state. Filter state first, keep arithmetic in code, and reorder options to re-check a decision that matters.
  2057      57  
  2058      58  ## Local helpers (2026-10-12)
  2059      59  
  2060      60  All share `~/.claude/scripts/jev_client.py` (key from ZS Vault, fail-open errors that never print it). Each puts deterministic rules first and sends Jev only the judgment.
  2061      61  
  2062      62  - `jev-decide` — stdin `{"state","questions"}` → answers JSON; for scripts.
  2063      63  - Done-claim Stop hook (`~/.claude/hooks/check-done-claims.py`, Claude and Codex) — blocks a stop once when a "tests pass / merged / pushed" claim has no or contradicting evidence in the transcript. Off: `ZS_DONE_CHECK=0`. Log: `~/.claude/logs/done-check.log`.
  2064      64  - `review-triage sol=… grok=…` — dedups findings across reviewers (see `codex-senior-review`).
  2065      65  - `gh-triage` — sorts unread GitHub notifications; CI by latest run in code, the rest by Jev; p < 0.75 → "unsure". Read-only unless `--mark-noise-read`.
  2066      66  - `zs-skills curate-decide` (skills-curator), `zs-mine-jev` (weekly-mine, zs-evals), fleet-radar stuck-session triage, `zs-land` CI-failure triage.
  2067      67  
  2068      68  ## Authority / scope boundary
  2069      69  
  2070      70  Jev evaluates only supplied text, JSON and images. Preserve mechanical evidence status: an absent result stays unverified even if Jev labels it contradicted. Typed answers do not override observed facts or authorize actions. Keep execution and user authorization in the caller. A service error supplies no successful judgment.
  2071      71  
  2072      72  ## Completion criterion
  2073      73  
  2074      74  Report the bounded verdict, uncertainty, source IDs, returned model, and unresolved evidence. Keep synthetic checks distinct from real application verification.
  2075      75  
  2076      76  ## Verification
  2077      77  
  2078      78  For connection checks, call model discovery, then one small evaluation covering the needed primitives. For a new rubric, test supported, contradicted, and missing-evidence cases. Preserve exact requests, answers, and usage when the task needs an audit receipt. These checks establish connectivity and fixture behavior, not domain accuracy.
  2079  
  2080   succeeded in 1693ms:
  2081  hook: PreToolUse Completed
  2082  hook: PreToolUse Completed
  2083  exec
  2084  /bin/zsh -c 'git config --get remote.origin.url' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
  2085   succeeded in 307ms:
  2086  git@github.com:ZeroSum-Solutions/zs-agent-business.git
  2087  
  2088  codex
  2089  The tracked fixes cover the earlier Markdown, seeded-evidence and two-version issues. I’m now checking extension-based exclusions and valid rights records in temporary fixtures, without running the engine or changing repo files.
  2090  hook: PreToolUse
  2091  hook: PreToolUse
  2092  hook: PreToolUse
  2093  hook: PreToolUse
  2094  hook: PreToolUse
  2095  hook: PreToolUse
  2096  hook: PreToolUse
  2097  hook: PreToolUse
  2098  hook: PreToolUse
  2099  hook: PreToolUse
  2100  hook: PreToolUse Completed
  2101  hook: PreToolUse Completed
  2102  exec
  2103  /bin/zsh -c 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/reviews/transcripts/t3-HG5.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
  2104  hook: PreToolUse Completed
  2105  hook: PreToolUse Completed
  2106  hook: PreToolUse Completed
  2107  hook: PreToolUse Completed
  2108  exec
  2109  /bin/zsh -c 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/ctx.py 305 355' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
  2110  exec
  2111  /bin/zsh -c 'ls 08-audit 03-pipelines/verify 03-pipelines' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
  2112   succeeded in 0ms:
  2113  03-pipelines:
  2114  _lib
  2115  aeo
  2116  audit
  2117  calendar
  2118  cut
  2119  digest
  2120  doctor
  2121  email
  2122  gate
  2123  handoff
  2124  intel
  2125  judge
  2126  learn
  2127  links
  2128  measure
  2129  ops
  2130  plan
  2131  product
  2132  qc
  2133  script
  2134  send
  2135  stills
  2136  verify
  2137  
  2138  03-pipelines/verify:
  2139  PIPELINE.md
  2140  __init__.py
  2141  __pycache__
  2142  astra.py
  2143  capmeasure.py
  2144  checklib.py
  2145  cli.py
  2146  codegate.py
  2147  ctx.py
  2148  daylib.py
  2149  decisions.py
  2150  findings.py
  2151  index.py
  2152  runner.py
  2153  tests
  2154  vrubric.py
  2155  
  2156  08-audit:
  2157  acceptance-01
  2158  checks
  2159  findings.jsonl
  2160  gate-tests
  2161  judge-runs
  2162  reviews
  2163  status_page.py
  2164  verify
  2165  
  2166  hook: PreToolUse Completed
  2167  hook: PreToolUse Completed
  2168  exec
  2169  /bin/zsh -c "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG5|rehearsal_scope|internal_rehearsal|rights' 01-plan/SPEC.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
  2170  hook: PreToolUse Completed
  2171  hook: PreToolUse Completed
  2172  exec
  2173  /bin/zsh -c 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 07-outputs/acceptance-01/day01/v1/rights.json' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
  2174   succeeded in 804ms:
  2175     305  
  2176     306      def engine(self, *args: str, timeout: int = 300, env: dict | None = None, cache: bool = True) -> Cmd:
  2177     307          return self.sh([str(self.root / "bin" / "engine"), "--root", str(self.root), *args], timeout=timeout,
  2178     308                         env=env, cache=cache)
  2179     309  
  2180     310      def tool(self, name: str) -> str | None:
  2181     311          from shutil import which
  2182     312          return which(name, path=self._env().get("PATH"))
  2183     313  
  2184     314      # ---- results -----------------------------------------------------------------------------------------
  2185     315      def _result(self, passed: bool, observed: str, **kw) -> dict:
  2186     316          r = {"passed": bool(passed), "observed": observed}
  2187     317          r.update({k: v for k, v in kw.items() if v is not None})
  2188     318          return r
  2189     319  
  2190     320      def passed(self, observed: str, **kw) -> dict:
  2191     321          return self._result(True, observed, **kw)
  2192     322  
  2193     323      def failed(self, observed: str, blocker: str | None = None, **kw) -> dict:
  2194     324          return self._result(False, observed, blocker=blocker or observed, **kw)
  2195     325  
  2196     326      def waiting(self, observed: str, who: str, **kw) -> dict:
  2197     327          """Everything the machine can check holds, and the rest needs a named person's signed record."""
  2198     328          return self._result(False, observed, blocker=f"waiting on a person: {who}", waiting_on_person=True,
  2199     329                              waiting_for=who, **kw)
  2200     330  
  2201     331      def all_of(self, parts: list[tuple[str, bool, str]], **kw) -> dict:
  2202     332          """Combine named sub-checks (name, ok, detail). Passes only when every part passes; no part at all fails, and a
  2203     333          malformed evidence line met by `jsonl` adds a failing part."""
  2204     334          parts = list(parts)
  2205     335          if self.parse_errors:
  2206     336              parts.append(("every evidence JSONL line parses as a JSON object", False,
  2207     337                            f"{len(self.parse_errors)} malformed: " + "; ".join(self.parse_errors[:3])))
  2208     338          if not parts:
  2209     339              return self.failed("no check part ran", blocker="no check part ran: nothing was tested", parts=[], **kw)
  2210     340          bad = [f"{n}: {d}" for n, ok, d in parts if not ok]
  2211     341          obs = "; ".join(f"{'ok' if ok else 'FAIL'} {n} ({d})" for n, ok, d in parts)
  2212     342          parts_doc = [{"name": n, "ok": bool(ok), "detail": d} for n, ok, d in parts]
  2213     343          if bad:
  2214     344              return self.failed(obs[:3000], blocker="; ".join(bad)[:1500], parts=parts_doc, **kw)
  2215     345          return self.passed(obs[:3000], parts=parts_doc, **kw)
  2216     346  
  2217     347  
  2218     348  def new_ctx(shared: Shared, rid: str) -> Ctx:
  2219     349      return Ctx(shared, rid)
  2220     350  
  2221     351  
  2222     352  def env_has(name: str) -> bool:
  2223     353      return bool(os.environ.get(name))
  2224  

 succeeded in 1399ms:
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

 succeeded in 1814ms:
01-plan/SPEC.md:59:| Rehearsal vs real Day 1 | Test footage counts before Day 1 | Whole package marked `internal_rehearsal` | Acceptance-01 uses rehearsal footage and is marked `internal_rehearsal`. The real Day 1 cut is a separate live attestation (L1). | Honest about what a fixture proves. |
01-plan/SPEC.md:60:| Where private data lives | Rows carry `rights_note` | Separate private namespace for rehearsal data | Rehearsal rows go in `data/_rehearsal/` and are excluded from live totals. | Dashboard totals stay true. |
01-plan/SPEC.md:85:| Finding the original proof shot, rights line and both captions from the review page | 90 seconds or less for an unfamiliar reviewer |
01-plan/SPEC.md:121:- Every shipped asset has a rights line: inputs, source, licence/permission, usage scope, AI disclosure and job IDs where they apply.
01-plan/SPEC.md:215:**P1 `intel` (Sunday 18:00).** Read the person-picked watchlist (20 creators; the machine may suggest, a person adds). Pull posts: YouTube RSS (keyless), `youtube-transcript-api`, IG Graph Business Discovery once an IG professional account exists, human drops for TikTok and private IG. Score outliers: views divided by the median of the creator's *other* uploads, 5 or more comparison posts, skip po
01-plan/SPEC.md:242:Review pack in `07-outputs/.../vN/`: `manifest.json`, `cut-sheet.md`, `edl.json`, `qc.json`, `judge.json`, `redactions.json`, `rights.json`, `cover.png`, `proxy-480.mp4`, `captions.vtt`, `caption-ig.txt`, `caption-tiktok.txt`, `post-checklist.md` (adds "turn on the AI label" when `ai_generated` is true), `review.html`. The review page runs offline: original and proposed cut side by side at any tim
01-plan/SPEC.md:260:JSONL in `data/` (append-only, in git) is the source of truth. `data/engine.sqlite` (git-ignored) is rebuilt by `engine db rebuild`. Every row has `id`, `created_at`, `source_url`, `rights_note`. Tables: `creators`, `outliers`, `hooks`, `signals`, `trends`, `keywords`, `events`, `ideas`, `scripts`, `specs` (the generation spec: template, blocks, caption style, length, first-frame type, prompt vers
01-plan/SPEC.md:262:`manifest.json` per run: `run_id`, `pipeline`, `inputs[{path, sha256}]`, `models`, `prompt_versions`, `tools` (versions), `higgsfield[{job_id, model, credits, prompt}]`, `ai_generated`, `outputs[{path, sha256}]`, `rights{inputs, source, licence, scope}`, `qc`, `judge`, `approval_ref`.
01-plan/SPEC.md:293:| RIGHTS | Client or tester material; any person on camera | Written permission on file | `rights.json` names the record |
01-plan/SPEC.md:347:| 2 | Day 1 video | `O/day01/final-9x16.mp4` and the review pack files | Real phone footage of a team member, 3 minutes or more with retakes, marked `internal_rehearsal`. Synthetic blank-background TTS fails. |

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
codex
The sandbox blocked temporary-file creation. I’ll use an in-memory file tree for the reproductions and load the reviewed code through the masking reader.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c "python3 -B -c '
import ast
import copy
import json
import re
import subprocess
import sys
import types
from pathlib import PurePosixPath

reader = '\\''/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py'\\''
def masked_text(path):
    out = subprocess.run([sys.executable, reader, str(path)], check=True, capture_output=True, text=True).stdout
    return '\\''\\n'\\''.join(re.sub(r'\\''"'^'"\\s*\\d+  '\\'', '\\'''\\'', line) for line in out.splitlines()) + '\\''\\n'\\''
source = masked_text('\\''08-audit/checks/HG5.py'\\'')
assert '\\''[masked:'\\'' not in source
versions_source = masked_text('\\''03-pipelines/verify/daylib.py'\\'')
versions_ast = next(n for n in ast.parse(versions_source).body if isinstance(n, ast.FunctionDef) and n.name == '\\''versions'\\'')
daylib = types.ModuleType('\\''verify.daylib'\\'')
daylib.DAY = '\\''07-outputs/acceptance-01/day01'\\''
exec(compile(ast.Module(body=[versions_ast], type_ignores=[]), '\\''<masked-daylib-versions>'\\'', '\\''exec'\\''), daylib.__dict__)
verify = types.ModuleType('\\''verify'\\'')
verify.daylib = daylib
sys.modules['\\''verify'\\''] = verify
module = types.ModuleType('\\''reviewed_hg5'\\'')
exec(compile(source, '\\''<masked-HG5>'\\'', '\\''exec'\\''), module.__dict__)

class MemoryPath:
    def __init__(self, path, tree):
        self.p = PurePosixPath(path)
        self.tree = tree
    def __str__(self):
        return str(self.p)
    def __fspath__(self):
        return str(self.p)
    def __eq__(self, other):
        return isinstance(other, MemoryPath) and self.p == other.p
    def __hash__(self):
        return hash(self.p)
    def __lt__(self, other):
        return str(self.p) < str(other.p)
    def __truediv__(self, path):
        return MemoryPath(self.p / str(path), self.tree)
    def as_posix(self):
        return self.p.as_posix()
    def relative_to(self, other):
        return MemoryPath(self.p.relative_to(other.p), self.tree)
    @property
    def name(self):
        return self.p.name
    @property
    def suffix(self):
        return self.p.suffix
    @property
    def parent(self):
        return MemoryPath(self.p.parent, self.tree)
    @property
    def parents(self):
        return tuple(MemoryPath(p, self.tree) for p in self.p.parents)
    def is_symlink(self):
        return False
    def is_file(self):
        return str(self.p) in self.tree
    def is_dir(self):
        prefix = str(self.p).rstrip('\\''/'\\'') + '\\''/'\\''
        return any(p.startswith(prefix) for p in self.tree)
    def exists(self):
        return self.is_file() or self.is_dir()
    def nodes(self):
        result = set()
        for path in self.tree:
            p = PurePosixPath(path)
            result.add(p)
            result.update(p.parents)
        return [MemoryPath(p, self.tree) for p in result]
    def rglob(self, pattern):
        assert pattern == '\\''*'\\''
        return [p for p in self.nodes() if self in p.parents]
    def iterdir(self):
        return [p for p in self.nodes() if p "'!= self and p.parent == self]

class Context:
    def __init__(self, tree):
        self.root = MemoryPath('"'\\''/review'\\'', tree)
        self.tree = tree
    def path(self, path):
        return self.root / path
    def rel(self, path):
        return path.relative_to(self.root).as_posix()
    def json(self, path, default=None):
        target = self.path(path)
        if not target.is_file():
            return default
        try:
            return json.loads(self.tree[str(target)])
        except ValueError:
            return default
    def text(self, path):
        return self.tree.get(str(self.path(path)), '\\'''\\'')
    def all_of(self, parts):
        return {'\\''passed'\\'': bool(parts) and all(ok for _, ok, _ in parts),
                '\\''failed_parts'\\'': [name for name, ok, _ in parts if not ok]}

base_rights = {'\\''inputs'\\'': ['\\''original'\\''], '\\''source'\\'': '\\''Original author recording'\\'',
               '\\''licence'\\'': '\\''Owned by author'\\'', '\\''scope'\\'': '\\''not postable: internal rehearsal only'\\'',
               '\\''ai_disclosure'\\'': '\\''No AI generation'\\'', '\\''internal_rehearsal'\\'': True}

def run_case(name, change=None, extra=None):
    tree = {}
    out = '\\''/review/'\\'' + module.O
    for version in ('\\''v1'\\'', '\\''v2'\\''):
        v = out + '\\''/day01/'\\'' + version
        rights = copy.deepcopy(base_rights)
        if change:
            rights.update(change)
        tree[v + '\\''/rights.json'\\''] = json.dumps(rights)
        tree[v + '\\''/manifest.json'\\''] = json.dumps({'\\''postable'\\'': False, '\\''rights'\\'': {'\\''licence'\\'': '\\''Owned by author'\\''}})
        tree[v + '\\''/post-checklist.md'\\''] = '\\''Rights: see rights.json\\n'\\''
        tree[v + '\\''/caption.txt'\\''] = '\\''Original caption\\n'\\''
    if extra:
        tree[out + '\\''/'\\'' + extra] = json.dumps({'\\''@context'\\'': '\\''https://schema.org'\\'', '\\''@type'\\'': '\\''Article'\\'',
                                             '\\''headline'\\'': '\\''Original article'\\'', '\\''articleBody'\\'': '\\''Original article for publication.'\\''})
    result = module.run(Context(tree))
    print(json.dumps({'\\''case'\\'': name, **result}, sort_keys=True))

run_case('\\''valid baseline'\\'')
run_case('\\''orphan structured-data JSON'\\'', extra='\\''aeo/public-page.json'\\'')
run_case('\\''orphan structured-data JSONLD control'\\'', extra='\\''aeo/public-page.jsonld'\\'')
run_case('\\''internal approval only'\\'', change={'\\''scope'\\'': '\\''Not postable; approved for internal review only.'\\''})
run_case('\\''explicit denial of Higgsfield use'\\'', change={'\\''source'\\'': '\\''Original author recording; Higgsfield was not used.'\\''})
run_case('\\''nonpath input version label'\\'', change={'\\''inputs'\\'': ['\\''Original interview v1.0'\\'']})
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 3524ms:
{"case": "valid baseline", "failed_parts": [], "passed": true}
{"case": "orphan structured-data JSON", "failed_parts": [], "passed": true}
{"case": "orphan structured-data JSONLD control", "failed_parts": ["every postable file under 07-outputs/acceptance-01 has a rights.json at or above its folder"], "passed": false}
{"case": "internal approval only", "failed_parts": ["every rehearsal rights.json says it is not for posting, and its manifest agrees (postable false)"], "passed": false}
{"case": "explicit denial of Higgsfield use", "failed_parts": ["a rights line that mentions Higgsfield names its job IDs"], "passed": false}
{"case": "nonpath input version label", "failed_parts": ["every repo path named in a rights.json input exists"], "passed": false}

codex
The in-memory checks reproduced one false pass and two false failures: publishable `.json` content bypasses rights coverage, an internal-only approval fails scope validation, and “Higgsfield was not used” triggers the job-ID requirement. I’m checking the final file bytes and tracked findings before issuing the verdict.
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
/bin/zsh -c 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG5.py 44 84' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -c 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG5.py 104 150' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
hook: PreToolUse Completed
hook: PreToolUse Completed
 succeeded in 263ms:
   104      bad, internal_bad, missing_in, job_bad = [], [], [], []
   105      for rj, covered in sorted(rights_by_dir.items()):
   106          r = ctx.json(rj, {}) or {}
   107          ins = r.get("inputs")
   108          empty = [k for k in FIELDS if k != "inputs" and not (isinstance(r.get(k), str) and r.get(k).strip())]
   109          if not (isinstance(ins, list) and ins and all(isinstance(i, str) and i.strip() for i in ins)):
   110              empty.insert(0, "inputs")
   111          if empty:
   112              bad.append(f"{rj}: empty or malformed {empty}")
   113          for i in ins if isinstance(ins, list) else []:
   114              if not isinstance(i, str):
   115                  continue
   116              pth = input_path(i)
   117              if re.match(r"^[a-z][a-z0-9+.-]*://", pth, re.I) or not ("/" in pth or Path(pth).suffix):
   118                  continue
   119              if Path(pth).is_absolute() or ".." in Path(pth).parts:
   120                  missing_in.append(f"{rj}: {pth} (absolute path or parent segment)")
   121                  continue
   122              # Inputs may be relative to the engine or its containing repository.
   123              bases = (Path(ctx.root), Path(ctx.root).parent)
   124              hit = any((b / pth).exists() for b in bases)
   125              if not hit and any(c in pth for c in "*?["):
   126                  hit = any(any(p.exists() for p in b.glob(pth)) for b in bases)
   127              if not hit:
   128                  missing_in.append(f"{rj}: {pth}")
   129          txt = " ".join(str(r.get(k, "")) for k in ("inputs", "ai_disclosure", "source", "licence"))
   130          if re.search(r"higgsfield", re.sub(r"\bno\s+higgsfield\b", "", txt, flags=re.I), re.I) and not r.get("job_ids"):
   131              job_bad.append(rj)
   132          if r.get("internal_rehearsal"):
   133              sc = str(r.get("scope", ""))
   134              if not rehearsal_scope(sc):
   135                  internal_bad.append(f"{rj}: scope does not say not for posting, or also says it may be posted")
   136              man = ctx.json(rj.replace("rights.json", "manifest.json"), {}) or {}
   137              if "postable" in man and man["postable"] is not False:
   138                  internal_bad.append(f"{rj}: rehearsal but manifest postable is {man['postable']}")
   139      parts.append(("each rights.json has inputs, source, licence, scope and AI disclosure, all non-empty", not bad, "; ".join(bad[:3])))
   140      parts.append(("every repo path named in a rights.json input exists", not missing_in, "; ".join(missing_in[:3])))
   141      parts.append(("a rights line that mentions Higgsfield names its job IDs", not job_bad, "; ".join(job_bad)))
   142      parts.append(("every rehearsal rights.json says it is not for posting, and its manifest agrees (postable false)", not internal_bad, "; ".join(internal_bad[:3])))
   143      vs = daylib.versions(ctx)
   144      parts.append(("Day 1 has at least v1 and v2", "v1" in vs and "v2" in vs, f"versions {vs}"))
   145      for v in vs:
   146          r = ctx.json(f"{O}/day01/{v}/rights.json", {}) or {}
   147          man = ctx.json(f"{O}/day01/{v}/manifest.json", {}) or {}
   148          parts.append((f"{v} the rights line is in the pack's own post-checklist and manifest", "Rights:" in ctx.text(f"{O}/day01/{v}/post-checklist.md") and bool(man.get("rights")),
   149                        f"manifest rights {str(man.get('rights'))[:40]}"))
   150      return ctx.all_of(parts)

exec
/bin/zsh -c "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG5.py' 08-audit/findings.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 730ms:
    44  def rehearsal_scope(scope):
    45      scope = scope.casefold().replace("’", "'").replace("can't", "cannot").replace("won't", "will not")
    46      scope = re.sub(r"\b(\w+)n't\b", r"\1 not", scope)
    47      rest, prohibitions = PROHIBITION.subn(" ", scope)
    48      internal_only = re.search(r"\binternal(?:[ -]+(?:review|use|rehearsal))?[ -]+only\b|\bonly for internal\b", scope)
    49      rest = re.sub(r"\bbefore any public post\b", " ", rest)
    50      rest = USAGE_RESTRICTION.sub(" ", rest)
    51      # Unclassified publication clauses and leftover negation do not establish a prohibition.
    52      return bool(prohibitions or internal_only) and not re.search(
    53          rf"\b(?:{ACTION}|{PERMISSION}|not|never|no|without|except|unless)\b", rest)
    54  
    55  
    56  def run(ctx):
    57      parts = []
    58      base = ctx.path(O)
    59      ev = set()
    60      st = ctx.json(f"{O}/day01/seeded-tests.json", {}) or {}
    61      for t in st.get("tests", []):
    62          for e in t.get("evidence") or []:
    63              pe = f"{O}/day01/{e}"
    64              if isinstance(e, str) and pe.startswith(SEEDED) and ".." not in e:
    65                  ev.add(pe)
    66      files, unclassified = [], []
    67      directory_links = [O] if base.is_symlink() else []
    68      for p in sorted(base.rglob("*")):
    69          if p.is_symlink() and p.is_dir():
    70              directory_links.append(p.relative_to(ctx.root).as_posix())
    71              continue
    72          if not p.is_file() or p.name == ".DS_Store":
    73              continue
    74          rel = ctx.rel(p)
    75          relb = p.relative_to(base)
    76          if relb.as_posix() in INTERNAL_FILES or rel in ev:
    77              continue
    78          if p.suffix.lower() in MEDIA | POST_TEXT:
    79              files.append((p, rel))
    80          elif p.suffix.lower() not in INTERNAL_DATA:
    81              unclassified.append(rel)
    82      excluded = [r for r in ev if ctx.path(r).is_file()]
    83      parts.append(("no directory symlinks hide deliverables", not directory_links, f"directory symlinks {directory_links[:4]}"))
    84      parts.append(("every deliverable has a classified format", not unclassified, f"unclassified {unclassified[:4]}"))

 succeeded in 778ms:
08-audit/findings.jsonl:464:{"file":"08-audit/checks/HG5.py","finding_ids":["R134","R690"],"fix":"The scan now also covers .eml, .html/.htm, .jsonld, .xml, .txt, .vtt and .srt anywhere under O (only the per-version review.html and the top-level planning calendar.html are internal). The run covers 237 files, all with a rights.json.","id":"P13-HGb-5.1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transc
08-audit/findings.jsonl:465:{"file":"08-audit/checks/HG5.py","finding_ids":["R513","R135"],"fix":"An evidence path is excluded only when it resolves inside 07-outputs/acceptance-01/day01/seeded/ with no '..'. Any other declared path (for example v1/final-9x16.mp4) stays in the rights scan.","id":"P13-HGb-5.2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md; 08-audit/chec
08-audit/findings.jsonl:466:{"file":"08-audit/checks/HG5.py","finding_ids":["R339","R136","R700"],"fix":"inputs must be a non-empty list of non-blank strings, and the other fields must be non-blank strings. A path must exist exactly; a glob runs only when the input itself writes '*'; '..' is refused; BRIEF.md is now checked. The lookup in the enclosing repo stays, because sell/, research/ and BRIEF.md really live one level a
08-audit/findings.jsonl:467:{"file":"08-audit/checks/HG5.py","finding_ids":["R338","R696"],"fix":"The regex is now grouped (not ... post/publish, a whole-word 'internal' or 'never posted'). A scope that also says it may be posted (approved/ready/cleared to post, post to the grid/feed/...) fails. A manifest with no postable key is still accepted: the aeo, email, product and learning manifests have no such key, and the rubric 
08-audit/findings.jsonl:468:{"file":"08-audit/checks/HG5.py","finding_ids":["R521","R701","R342"],"fix":"The check now requires v1 and v2 and loops over daylib.versions(ctx). A negated 'no Higgsfield' no longer triggers the job-ID rule. R342's eml and seeded points are fixed in 5.1 and 5.2. Comparing manifest.rights to rights.json is not asked by HG5.","id":"P13-HGb-5.5","package":"P13","severity":"BLOCK","source":"08-audit/
08-audit/findings.jsonl:628:{"file":"08-audit/checks/HG5.py","fix":"HG5 counts .md as postable; it now fails honestly on 07-outputs/acceptance-01/week (no rights.json).","id":"P13S-B11","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Rights inventory excludes Markdown","verdict":"Real"}

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -c 'shasum -a 256 08-audit/checks/HG5.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 155ms:
b37c90c1f606977a0a66ab2f0609c06ce6a29299063239480c901d65ecfb4c68  08-audit/checks/HG5.py

codex
- BLOCK [08-audit/checks/HG5.py:80]: All `.json` files bypass rights coverage. Adding a publishable JSON-LD asset at `O/aeo/public-page.json` without ancestor rights passes HG5; identical content named `.jsonld` fails. Fix: restrict internal-data exclusions to verified metadata files and include publishable JSON in the inventory.
- BLOCK [08-audit/checks/HG5.py:52]: A valid rehearsal scope, “Not postable; approved for internal review only,” fails because the leftover word “approved” is rejected regardless of context. Fix: distinguish permission for internal review from permission for publication.
- BLOCK [08-audit/checks/HG5.py:130]: A valid rights record stating “Higgsfield was not used” fails when job IDs are absent, although no generation occurred; only the exact “no Higgsfield” negation is excluded. Fix: distinguish negated references from actual Higgsfield generation before requiring job IDs.

TOKEN 08-audit/checks/HG5.py@b37c90c1f606977a
VERDICT: FINDINGS
hook: Stop
hook: Stop Completed
tokens used
65,273
- BLOCK [08-audit/checks/HG5.py:80]: All `.json` files bypass rights coverage. Adding a publishable JSON-LD asset at `O/aeo/public-page.json` without ancestor rights passes HG5; identical content named `.jsonld` fails. Fix: restrict internal-data exclusions to verified metadata files and include publishable JSON in the inventory.
- BLOCK [08-audit/checks/HG5.py:52]: A valid rehearsal scope, “Not postable; approved for internal review only,” fails because the leftover word “approved” is rejected regardless of context. Fix: distinguish permission for internal review from permission for publication.
- BLOCK [08-audit/checks/HG5.py:130]: A valid rights record stating “Higgsfield was not used” fails when job IDs are absent, although no generation occurred; only the exact “no Higgsfield” negation is excluded. Fix: distinguish negated references from actual Higgsfield generation before requiring job IDs.

TOKEN 08-audit/checks/HG5.py@b37c90c1f606977a
VERDICT: FINDINGS

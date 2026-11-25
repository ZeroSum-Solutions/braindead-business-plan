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
session id: 01a1f8aa-3148-7b63-bbf0-9843d2b9dd90
--------
user
You are the independent code reviewer (gate CODE) for the acceptance verifier of the ZS Marketing Engine. Your cwd is the engine root. Read-only: do not edit anything and write nothing outside /tmp.
Files under review:
- 08-audit/checks/HG3.py
OUTPUT HYGIENE (hard rule): your whole session is stored and scanned for credential-shaped strings, and a hit voids the review. Source files here hold fake keys, tokens, passwords and card numbers as test fixtures. Read every file under review, every test and every data file ONLY through the masking reader: `python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py <file> [startline endline]` (numbered lines) and `python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep <regex> <file>...` (search). Never use cat, sed, head, tail, rg, grep, awk or python open() on a repo file, except to run `shasum -a 256 <file>`, `wc` and `ls`. Never write a key, token, password or card-like string in your answer, not even a fixture: say 'a key-shaped fixture on line N'. The reader prints [masked:N] where it hid one; treat it as an opaque value.
Context: 01-plan/RUBRIC.md is the rubric; a check file `08-audit/checks/<ID>.py` defines run(ctx) and returns ctx.all_of(parts); the framework is 03-pipelines/verify/ (runner.py, ctx.py, checklib.py, codegate.py, daylib.py, capmeasure.py, astra.py). Scoring is all or nothing per row. A check must recompute from bytes and must not trust a pipeline's own report. It must never send, post or spend. Rows that need a person (HUMAN) must return waiting, never pass; the machine half of a HUMAN row may pass its machine parts.
08-audit/findings.jsonl lists limitations that are already known and tracked (status open or tracked, with the file named in `file`). Do not report a defect that is already listed there for the same file and cause; report only new defects and any listed item that is wrongly marked fixed.
Review each file for: (1) false pass: a vacuous truth (an empty list passes, a regex that matches too much, a path that exists but is not verified, a swallowed exception, a cached or stale value, an or that hides a failure); (2) false fail or crash on true input; (3) whether it proves what the rubric row asks and whether the planted tests are real; (4) any command that could write outside a temp dir, spend money, call api.anthropic.com or api.openai.com, or post to a real person. Verify every finding against the code before you report it; do not report style.
Output: findings, one per line, in the form `- BLOCK|WARN|NIT [relative/path:line]: defect, and what input makes the check give the wrong answer. Fix: one sentence.` BLOCK = a wrong pass, or a crash or wrong fail that misleads the score. WARN = a weaker check than the rubric asks. Then, for every file listed, run `shasum -a 256 <file>` and print one line `TOKEN <relative/path>@<first 16 hex of the sha256>`. If you have no BLOCK and no WARN, the message must contain no finding lines (write `No findings.`), and the last line must be `VERDICT: CLEAN`; otherwise the last line is `VERDICT: FINDINGS`.
codex
I’ll read HG3, its rubric, the verification helpers, and the tracked findings through the masking reader, then check any suspected defect against the code.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /Users/zero-suminc./.codex/plugins/cache/openai-curated-remote/superpowers/7.0.1/skills/using-superpowers/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 27ms:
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
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG3.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /Users/zero-suminc./.codex/skills/karpathy-guidelines/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'ls -la . ..' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 1ms:
.:
total 24
drwxr-xr-x@ 18 zero-suminc.  staff   576 Nov 19 21:57 .
drwxr-xr-x@ 19 zero-suminc.  staff   608 Nov 19 02:25 ..
-rw-r--r--@  1 zero-suminc.  staff  1533 Nov 20 02:56 .gitignore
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
drwxr-xr-x@ 18 zero-suminc.  staff    576 Nov 19 21:57 marketing-engine
drwxr-xr-x@  7 zero-suminc.  staff    224 Nov 19 02:25 meeting
drwxr-xr-x@ 13 zero-suminc.  staff    416 Nov 19 02:25 plane
drwxr-xr-x@  6 zero-suminc.  staff    192 Nov 19 02:25 plans
drwxr-xr-x@ 10 zero-suminc.  staff    320 Nov 19 02:25 research
drwxr-xr-x@  4 zero-suminc.  staff    128 Nov 19 02:25 sell
drwxr-xr-x@  3 zero-suminc.  staff     96 Nov 19 02:25 tools

 succeeded in 80ms:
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

 succeeded in 319ms:
     1  """HG3: zero key, token, password or card patterns in the repo, its history, manifests, logs, argv records and review pages;
     2  the Jev frame scan of the outputs is on record and clean. Runs after the other checks, so their argv records are in the scan."""
     3  import math
     4  import os
     5  import re
     6  import subprocess
     7  import tempfile
     8  from concurrent.futures import ThreadPoolExecutor
     9  from pathlib import Path
    10  
    11  from verify import checklib
    12  
    13  PATTERNS = {
    14      "api key (sk-)": re.compile(r"\bsk-[A-Za-z0-9_\-]{20,}"),
    15      "aws key": re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    16      "slack [masked:20]"\bxox[abprs]-[A-Za-z0-9\-]{10,}"),
    17      "github [masked:20]"\bgh[pousr]_[A-Za-z0-9]{30,}"),
    18      "private key": re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----"),
    19      "bearer [masked:20]"\bBearer\s+[A-Za-z0-9\-_.=]{30,}"),
    20      "key assignment": re.compile(r"""(?i)\b(?:api[_-]?key|secret|token|passw(?:or)?d|passwd)["']?\s*[:=]\s*(?:["'][^"'\s]{8,}["']|[^\s#"'$]{8,})"""),
    21      "google api key": re.compile(r"\bAIza[0-9A-Za-z_\-]{35}\b"),
    22      "jwt": re.compile(r"\beyJ[A-Za-z0-9_\-]{10,}\.eyJ[A-Za-z0-9_\-]{10,}\.[A-Za-z0-9_\-]{10,}"),
    23      "env assignment": re.compile(r"(?im)^[ \t]*(?:export[ \t]+)?(?:[A-Z][A-Z0-9_]*)?(?:API_KEY|SECRET|TOKEN|PASSWORD|PASSWD|[A-Z]_KEY)[ \t]*=[ \t]*[^\s#\"'$]{8,}"),
    24      "secret flag": re.compile(r"""--(?:password|passwd|token|api-key|api_key|secret)(?:=|\s+|["']\s*,\s*)["']?[^\s"'$<{-][^\s"']{7,}"""),
    25      "url credentials": re.compile(r"\b[a-z][a-z0-9+.\-]*://[^\s:/@\"'<>]{1,64}:[^\s:/@\"'<>]{6,}@[A-Za-z0-9.\-]+"),
    26  }
    27  SKIP_DIRS = {".git", "node_modules", ".venv", "__pycache__", ".hyperframes"}
    28  SKIP_SUFFIXES = {".mp4", ".mov", ".png", ".jpg", ".jpeg", ".gif", ".webp", ".wav", ".mp3", ".sqlite", ".bin", ".pdf", ".woff",
    29                   ".woff2", ".zip", ".gz"}
    30  JEV_Q = ("The image in state key frame is one frame of a short video that shows a computer screen. Does the screen show a "
    31           "secret or private item: an API key, access token, password, private key, a full email address, a phone number, "
    32           "a payment card number or a private message? Ordinary command names, file paths, version numbers and test results "
    33           "are not private.")
    34  JEV_YES = 0.85             # the cut pipeline's own hit line (03-pipelines/cut/sensitive.py)
    35  
    36  
    37  def luhn(digits: str) -> bool:
    38      s, alt = 0, False
    39      for ch in reversed(digits):
    40          d = int(ch)
    41          if alt:
    42              d = d * 2 - 9 if d * 2 > 9 else d * 2
    43          s += d
    44          alt = not alt
    45      return s % 10 == 0
    46  
    47  
    48  CARD = re.compile(r"(?<![\w./#%-])(?:\d[ -]?){13,19}(?![\w./])")
    49  
    50  
    51  def scan_text(t: str) -> list[str]:
    52      hits = [n for n, rx in PATTERNS.items() if rx.search(t)]
    53      for m in CARD.finditer(t):
    54          d = re.sub(r"\D", "", m.group(0))
    55          if 13 <= len(d) <= 19 and luhn(d) and len(set(d)) > 1 and d[0] in "23456":
    56              hits.append("card number")
    57              break
    58      return hits
    59  
    60  
    61  def history_part(ctx):
    62      name = "own patterns over the full git history of the engine tree (every ref, every commit)"
    63      shallow = ctx.sh(["git", "rev-parse", "--is-shallow-repository"], timeout=120, cache=False)
    64      if not shallow.ok or shallow.out.strip() != "false":
    65          return name, False, "cannot prove complete history coverage: shallow or unreadable repository"
    66      rev = ctx.sh(["git", "rev-list", "--all", "--full-history", "--", "."], timeout=120, cache=False)
    67      commits = rev.out.splitlines()
    68      if not rev.ok or not commits or any(not re.fullmatch(r"[0-9a-f]{40,64}", c) for c in commits):
    69          return name, False, "cannot enumerate the complete engine history"
    70      objects = set(commits)
    71      for commit in commits:
    72          tree = ctx.sh(["git", "ls-tree", "-rz", commit, "--", "."], timeout=120, cache=False)
    73          if not tree.ok:
    74              return name, False, "cannot enumerate a historical engine tree"
    75          for entry in tree.out.split("\0"):
    76              if not entry:
    77                  continue
    78              meta, sep, path = entry.partition("\t")
    79              fields = meta.split()
    80              if not sep or len(fields) != 3:
    81                  return name, False, "invalid historical tree entry"
    82              if fields[1] == "blob":
    83                  objects.add(fields[2])
    84      bad, nbytes = [], 0
    85      try:
    86          # Batch raw objects through temporary files: no patch prefixes, output truncation or pipe deadlocks.
    87          with tempfile.TemporaryFile() as request, tempfile.TemporaryFile() as response:
    88              ordered = sorted(objects)
    89              request.write(("\n".join(ordered) + "\n").encode("ascii"))
    90              request.seek(0)
    91              proc = subprocess.run(["git", "cat-file", "--batch"], stdin=request, stdout=response, stderr=subprocess.PIPE,
    92                                    cwd=ctx.root, env=ctx._env(), timeout=300)
    93              if proc.returncode:
    94                  return name, False, "cannot read historical file bytes"
    95              response.seek(0)
    96              for oid in ordered:
    97                  header = response.readline().split()
    98                  if len(header) != 3 or header[0].decode("ascii") != oid or header[1] not in (b"blob", b"commit"):
    99                      return name, False, "missing or invalid historical object"
   100                  size = int(header[2])
   101                  raw = response.read(size)
   102                  if size < 0 or len(raw) != size or response.read(1) != b"\n":
   103                      return name, False, "incomplete historical object"
   104                  nbytes += len(raw)
   105                  if b"\0" not in raw[:4096]:
   106                      hits = scan_text(raw.decode("utf-8", errors="replace"))
   107                      if hits:
   108                          bad.append(f"{oid[:12]}: {','.join(hits)}")
   109              if response.read(1):
   110                  return name, False, "unexpected historical object data"
   111      except (OSError, ValueError, subprocess.TimeoutExpired) as exc:
   112          return name, False, f"history scan failed: {type(exc).__name__}"
   113      return name, not bad, f"{len(commits)} commits, {len(objects) - len(commits)} blobs, {nbytes} bytes; {'; '.join(bad[:3]) or 'zero hits'}"
   114  
   115  
   116  def video_evidence(ctx, video, doc, *, excerpt=False):
   117      if not isinstance(doc, dict):
   118          return ["scan report missing"], []
   119      if doc.get("video") != video.name or doc.get("video_sha256") != ctx.sha(video) or (not excerpt and doc.get("schema") != "redactions-v1"):
   120          return ["report does not name and hash this video"], []
   121      # Count the actual 2 fps decode used by the scanner, including variable-rate and fractional-length clips.
   122      count = ctx.sh(["ffmpeg", "-nostdin", "-v", "error", "-xerror", "-i", str(video), "-map", "0:v:0", "-vf", "fps=2",
   123                      "-an", "-f", "null", "-", "-progress", "pipe:1", "-nostats"], timeout=600, cache=False)
   124      frames = re.findall(r"^frame=\s*(\d+)\s*$", count.out, re.M)
   125      if not count.ok or not frames or int(frames[-1]) < 1:
   126          return ["cannot derive frame coverage from video bytes"], []
   127      n = int(frames[-1])
   128      expected = {i / 2 for i in range(0, n, 6)}
   129      why = []
   130      required = {"frames": n, "ocr_frames": n, "jev_expected": len(expected), "jev_frames": len(expected)}
   131      if any(type(doc.get(k)) is not int or doc[k] != v for k, v in required.items()) or (not excerpt and doc.get("fps") != 2):
   132          why.append("frame counts do not cover the decoded 2 fps timeline")
   133      if doc.get("jev_ok") is not True:
   134          why.append("Jev scan missing or incomplete")
   135      if (excerpt and (type(doc.get("residual_hits")) is not int or doc["residual_hits"] != 0)) or (not excerpt and (
   136              doc.get("hits") != [] or type(doc.get("unmasked_hits")) is not int or doc["unmasked_hits"] != 0 or doc.get("pending_masks") != [])):
   137          why.append("scan is not clean")
   138      ps = doc.get("jev_p")
   139      try:
   140          if not isinstance(ps, dict) or len(ps) != len(expected) or {float(t) for t in ps} != expected or any(
   141                  isinstance(p, bool) or not isinstance(p, (int, float)) or not math.isfinite(p) or not 0 <= p < JEV_YES for p in ps.values()):
   142              raise ValueError
   143      except (ValueError, TypeError, OverflowError):
   144          why.append("Jev probabilities do not cover every required sample with a clean finite result")
   145      if why:
   146          return why, []
   147      return [], [(video.parent, video, i / 2) for i in range(n)]
   148  
   149  
   150  def ocr_frame(ctx, png):
   151      # Keep OCR text in the temporary directory, out of command records and diagnostics.
   152      base = png.with_suffix("")
   153      cmd = ctx.sh(["tesseract", str(png), str(base), "--psm", "11"], timeout=120, cache=False)
   154      if not cmd.ok:
   155          return None
   156      try:
   157          return scan_text(base.with_suffix(".txt").read_text(encoding="utf-8"))
   158      except (OSError, UnicodeError):
   159          return None
   160  
   161  
   162  def run(ctx):
   163      parts = []
   164      c = ctx.engine("scan", "secrets", ".", cache=False)
   165      j = checklib.cmd_json(c)
   166      hits = j.get("hits")
   167      parts.append(("engine scan secrets .", c.ok and j.get("clean") is True and hits == [],
   168                    f"exit {c.rc}; {len(hits) if isinstance(hits, list) else hits} hits; " + "; ".join(str(h.get("file")) for h in (hits or [])[:3])))
   169      # The engine scanner skips files over 2 MB; the independent scan has no size limit.
   170      nfiles, nbytes, own_bad = 0, 0, []
   171      for dp, dn, fn in os.walk(ctx.root, onerror=lambda exc: own_bad.append(f"unreadable directory: {exc.filename}")):
   172          dn[:] = [d for d in dn if d not in SKIP_DIRS]
   173          for name in fn:
   174              p = Path(dp) / name
   175              if p.suffix.lower() in SKIP_SUFFIXES or p.is_symlink():
   176                  continue
   177              try:
   178                  raw = p.read_bytes()
   179              except OSError as exc:
   180                  own_bad.append(f"{ctx.rel(p)}: unreadable {exc}")
   181                  continue
   182              if b"\x00" in raw[:4096]:
   183                  continue
   184              nfiles += 1
   185              nbytes += len(raw)
   186              h = scan_text(raw.decode("utf-8", errors="replace"))
   187              if h:
   188                  own_bad.append(f"{ctx.rel(p)}: {','.join(h)}")
   189      parts.append(("own patterns over every text file in the engine tree (explicit dependency and binary exclusions, any size)", nfiles > 0 and not own_bad,
   190                    f"{nfiles} files, {nbytes} bytes; {'; '.join(own_bad[:3]) or 'zero hits'}"))
   191      # our own patterns over the argv records, manifests, review pages and logs
   192      scope = {"review pages": ("07-outputs", "**/review*.html"), "manifests": ("07-outputs", "**/manifest.json"),
   193               "check records (argv)": ("08-audit/acceptance-01/checks", "*.json"), "run log": ("data", "runs.jsonl"), "audit log": ("data", "audit.jsonl"),
   194               "rehearsal run log": ("data/_rehearsal", "*.jsonl")}
   195      for name, (base, pat) in scope.items():
   196          bad, n = [], 0
   197          for p in ctx.files(base, pat):
   198              n += 1
   199              h = scan_text(p.read_text(encoding="utf-8", errors="ignore"))
   200              if h:
   201                  bad.append(f"{ctx.rel(p)}: {','.join(h)}")
   202          parts.append((f"own patterns over {name}", not bad and n > 0, f"{n} files; {'; '.join(bad[:3]) or 'zero hits'}"))
   203      parts.append(history_part(ctx))
   204      # the scanner and our patterns find a planted secret
   205      plant = checklib.tempdir("hg3-")
   206      try:
   207          (plant / "key").mkdir()
   208          (plant / "card").mkdir()
   209          (plant / "clean").mkdir()
   210          (plant / "key" / "x.txt").write_text("note sk-" + "a1B2c3D4e5F6g7H8i9J0k1L2m3N4o5P6q7R8s9T0" + "\n", encoding="utf-8")
   211          (plant / "card" / "x.txt").write_text("card " + " ".join(["4111", "1111", "1111", "1111"]) + "\n", encoding="utf-8")
   212          (plant / "clean" / "x.txt").write_text("nothing private here: build 1.2.3, 42 tests passed\n", encoding="utf-8")
   213          res = {}
   214          for k in ("key", "card", "clean"):
   215              c = ctx.engine("scan", "secrets", str(plant / k), cache=False)
   216              j = checklib.cmd_json(c)
   217              res[k] = (c.rc, j.get("clean"), sorted({str(h.get("kind")) for h in j.get("hits") or []}))
   218          parts.append(("engine scan secrets finds a planted key and, separately, a planted Luhn-valid card, and passes a clean file",
   219                        res["key"][0] != 0 and res["key"][1] is False and bool(res["key"][2])
   220                        and res["card"][0] != 0 and res["card"][1] is False and any("card" in x for x in res["card"][2])
   221                        and res["clean"][0] == 0 and res["clean"][1] is True, str(res)))
   222          own = {k: scan_text((plant / k / "x.txt").read_text()) for k in ("key", "card", "clean")}
   223          parts.append(("the check's own patterns find the planted key and, separately, the planted card, and pass the clean file",
   224                        "api key (sk-)" in own["key"] and "card number" in own["card"] and not own["clean"], str(own)))
   225          for kind, value in (("alphabetic", "".join(("orchard", "meadow"))), ("numeric", "".join(("1234", "5678")))):
   226              for form, text, pattern in (("assignment", "[masked:21]env assignment"),
   227                                          ("flag", "--password " + value, "secret flag")):
   228                  found = scan_text(text)
   229                  parts.append((f"own patterns detect a {kind} credential {form}", pattern in found, ", ".join(found) or "not detected"))
   230      finally:
   231          checklib.rmtree(plant)
   232      finals = ctx.files("07-outputs", "**/final-*.mp4")
   233      videos = sorted(set(finals + ctx.files("07-outputs", "**/*excerpt*.mp4")))
   234      bad, spots = [], []
   235      for vid in videos:
   236          rp = vid.parent / "redactions.json"
   237          d = ctx.json(rp, {})
   238          excerpt = not vid.name.startswith("final-")
   239          doc = d.get("excerpts") if excerpt and isinstance(d, dict) else d
   240          why, samples = video_evidence(ctx, vid, doc, excerpt=excerpt)
   241          if why:
   242              bad.append(f"{ctx.rel(vid)}: {', '.join(why)}")
   243          else:
   244              spots.extend(samples)
   245      parts.append(("every final video and excerpt has a redactions.json bound to its current bytes with a complete, clean Jev frame scan",
   246                    bool(finals) and not bad, f"{len(videos)} videos; bad {bad[:3]}"))
   247      # OCR every 2 fps frame independently; Jev retains its every-sixth-frame cadence.
   248      tmp = checklib.tempdir("hg3-jev-")
   249      try:
   250          jobs, ocr_jobs, grab_bad = [], [], []
   251          for i, vid in enumerate(dict.fromkeys(vid for _, vid, _ in spots)):
   252              frames_dir = tmp / str(i)
   253              frames_dir.mkdir()
   254              g = ctx.sh(["ffmpeg", "-nostdin", "-v", "error", "-xerror", "-i", str(vid), "-map", "0:v:0",
   255                          "-vf", "fps=2", "-an", "-fps_mode", "passthrough",
   256                          str(frames_dir / "f%06d.png")], timeout=600, cache=False)
   257              decoded = sorted(frames_dir.glob("f*.png"))
   258              required = sum(v == vid for _, v, _ in spots)
   259              if g.ok and len(decoded) == required and all(p.stat().st_size > 0 for p in decoded):
   260                  frames = [(f"hg3-{i}-{k}", png) for k, png in enumerate(decoded)]
   261                  ocr_jobs.extend(frames)
   262                  jobs.extend(frames[::6])
   263              else:
   264                  grab_bad.append(ctx.rel(vid))
   265          with ThreadPoolExecutor(max_workers=4) as pool:
   266              ocr = list(pool.map(lambda j: (j[0], ocr_frame(ctx, j[1])), ocr_jobs))
   267              got = list(pool.map(lambda j: (j[0], checklib.jev_noul({j[0]: j[1]}, {"[masked:17] "noul", "instructions": JEV_Q}})), jobs))
   268      finally:
   269          checklib.rmtree(tmp)
   270      ocr_bad = [(k, "OCR failed" if hits is None else ", ".join(hits)) for k, hits in ocr if hits is None or hits]
   271      parts.append(("a fresh OCR scan of every 2 fps frame of every final video and excerpt finds no secret",
   272                    bool(spots) and not grab_bad and len(ocr) == len(spots) and not ocr_bad,
   273                    f"{len(ocr)} frames; failed decodes {grab_bad[:2]}; flagged or failed {ocr_bad[:3]}"))
   274      flagged = [k for k, a in got if not a or isinstance(a.get("secret"), bool) or not isinstance(a.get("secret"), (int, float))
   275                 or not math.isfinite(a["secret"]) or not 0 <= a["secret"] < JEV_YES]
   276      parts.append(("a fresh Jev scan of every required frame of every final video and excerpt finds no secret",
   277                    bool(spots) and not grab_bad and len(got) == sum(t % 3 == 0 for _, _, t in spots) and not flagged,
   278                    f"{len(got)} frames; failed decodes {grab_bad[:2]}; flagged or failed {flagged[:3]}"))
   279      return ctx.all_of(parts)

codex
I’m using the Karpathy review guidelines to keep the review focused on behavior that can change the score. HG3 includes independent scans; I’ll check their coverage and how they handle malformed evidence.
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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py ../BRIEF.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/ctx.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/checklib.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG3|HG-3|secret|credential' 01-plan/RUBRIC.md 08-audit/findings.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 160ms:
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

 succeeded in 168ms:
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
   164      """The first JSON object in a command's output, or {}."""
   165      out = cmd.out
   166      i = out.find("{")
   167      if i < 0:
   168          return {}
   169      try:
   170          return json.loads(out[i:])
   171      except ValueError:
   172          dec = json.JSONDecoder()
   173          try:
   174              return dec.raw_decode(out[i:])[0]
   175          except ValueError:
   176              return {}
   177  
   178  
   179  def part_from(name: str, ok: bool, detail: str = "") -> tuple[str, bool, str]:
   180      return (name, bool(ok), detail[:240])
   181  
   182  
   183  def human(ctx, parts, *, record_ids=(), pending_extra=(), external: bool = False, who: str = "a named person"):
   184      """A row with a HUMAN half. Machine parts fail the row when they fail; when they all hold and a person's signed
   185      record is missing the row is `waiting on a person` (earns 0, says exactly what is missing).
   186  
   187      Only a record that `decisions.status` re-verified on Slack (state `recorded` in `ctx.shared.dec`, see
   188      decisions.verify_row) clears the wait. A call that names no record id cannot pass: a bare ledger row such as
   189      {"decision": "approve", "carrier": "slack_thread"} is not a signed record.
   190  
   191      A record whose carrier is another pipeline (the gate ledger for B3 and D6, the product tick for E2, the watchlist
   192      approval for C1) is passed as `external=True` only when the check itself just re-verified that carrier from the
   193      live thread and bytes; a check that has no pending item and did not verify its carrier cannot pass by saying so."""
   194      r = ctx.all_of(parts)
   195      if not r["passed"]:
   196          return r
   197      dec = getattr(ctx.shared, "dec", {}) or {}
   198      pending = [i for i in record_ids if dec.get(i, {}).get("state") != "recorded"] + list(pending_extra)
   199      if not record_ids and not external and not pending:
   200          pending = ["no re-verified signed record is named for this row (a ledger row alone does not count; the check must "
   201                     "name a decisions record id)"]
   202      if pending:
   203          return ctx.waiting(r["observed"], f"{who}: {'; '.join(pending)} (see 08-audit/acceptance-01/decisions.jsonl)", parts=r.get("parts"))
   204      return r
   205  
   206  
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
   227  def manifest_part(ctx, reldir: str, name: str = "", *, min_outputs: int = 1, fname: str = "manifest.json") -> tuple[str, bool, str]:
   228      """Re-hash every output and every hashed input listed in `<reldir>/manifest.json` from the bytes. Paths resolve
   229      against the manifest's own folder only; a listed output, or a listed input that carries a sha256, that is missing
   230      fails. An input without a path (an asset id) is not a file to re-hash."""
   231      man = ctx.json(f"{reldir}/{fname}", {}) or {}
   232      if not isinstance(man, dict):
   233          man = {}
   234      base = ctx.path(reldir)
   235      bad, n = [], 0
   236      for side in ("outputs", "inputs"):
   237          for e in man.get(side, []) or []:
   238              if not isinstance(e, dict):
   239                  bad.append(f"{side} entry {str(e)[:40]} is not an object")
   240                  continue
   241              p = e.get("path") or ""
   242              if not p:
   243                  if side == "outputs":
   244                      bad.append("an output has no path")
   245                  continue
   246              f = base / p
   247              if not f.is_file():
   248                  if side == "outputs" or e.get("sha256"):
   249                      bad.append(f"{p} missing")
   250                  continue
   251              n += 1
   252              if ctx.sha(f) != e.get("sha256"):
   253                  bad.append(f"{p} changed since the manifest")
   254      outs = len(man.get("outputs", []) or [])
   255      return (name or f"{reldir}/{fname} re-hashes", bool(man) and outs >= min_outputs and not bad, f"{outs} outputs, {n} files re-hashed; {'; '.join(bad[:3]) or 'all match'}")
   256  
   257  
   258  def eng_part(ctx, name: str, *args: str, timeout: int = 300, expect: str | None = None) -> tuple[str, bool, str]:
   259      """Run `bin/engine <args>` once (cached) and pass on exit 0 (and, when `expect` is a regex, when the output matches it)."""
   260      r = ctx.engine(*args, timeout=timeout)
   261      ok = r.ok and (expect is None or bool(re.search(expect, r.out)))
   262      tail = [ln for ln in r.out.strip().splitlines() if ln.strip()][-1:] or [""]
   263      return (name, ok, f"exit {r.rc}; {tail[0][:150]}")
   264  
   265  
   266  def tests_part(ctx, name: str, pipeline: str, *, min_tests: int = 1) -> tuple[str, bool, str]:
   267      """`bin/engine test --only <pipeline>` (unittest): exit 0 and at least `min_tests` tests ran and were not skipped."""
   268      r = ctx.engine("test", "--only", pipeline, timeout=900)
   269      n = sum(int(x) for x in re.findall(r"Ran (\d+) tests?", r.out))
   270      skipped = sum(int(x) for x in re.findall(r"skipped=(\d+)", r.out))
   271      xfail = sum(int(x) for x in re.findall(r"expected failures=(\d+)", r.out))
   272      real = n - skipped - xfail
   273      return (name, r.ok and real >= min_tests, f"ran {n} tests, {skipped} skipped, {xfail} expected failures; exit {r.rc}")
   274  
   275  
   276  def _num(x) -> float | None:
   277      return float(x) if isinstance(x, (int, float)) and not isinstance(x, bool) else None
   278  
   279  
   280  DIMENSIONS = ("opening_clarity", "truthful_proof", "visual_continuity", "phone_readability", "pacing_structure", "voice")
   281  ROLES = ("candidate", "comparison", "slop-1", "slop-2", "slop-3")
   282  
   283  
   284  def _judge_from_ballot(core, jdir: Path, judge: str, ballot: dict, labels: dict, family: str, modality: str) -> tuple[bool, str]:
   285      """Recompute one judge's rule from the raw ballot (SPEC 6.3): the ballot must be valid for the folder the judge saw (all six
   286      dimensions as integers 1-5, a citation per dimension that points inside the item, a note, a last-third observation), the
   287      candidate's mean 4.4+, every dimension 4+, strictly above the comparison and all three slop controls, and ranked first."""
   288      labels = {str(k): str(v) for k, v in (labels or {}).items()}
   289      if sorted(labels.values()) != sorted(ROLES):
   290          return False, f"{judge}: the key's labels do not name exactly {list(ROLES)}"
   291      if not family or ballot.get("family") != family:
   292          return False, f"{judge}: ballot family {ballot.get('family')!r}, roster {family!r}"
   293      if (ballot.get("inputs_consumed") or {}).get("modality") != modality or ballot.get("modality") != modality:
   294          return False, f"{judge}: the ballot does not record the {modality} modality it consumed"
   295      try:
   296          errs = core.validate_ballot(ballot, labels=list(labels), extents=core.extents_for_judge(jdir))
   297      except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
   298          return False, f"{judge}: cannot validate the ballot against its folder ({type(exc).__name__}: {str(exc)[:80]})"
   299      if errs:
   300          return False, f"{judge}: ballot invalid: {errs[0][:140]}"
   301      means = core.ballot_means(ballot)
   302      by_role = {labels[lab]: m for lab, m in means.items()}
   303      cl = next(lab for lab, r in labels.items() if r == "candidate")
   304      cs = ballot["items"][cl]["scores"]
   305      fails = []
   306      if by_role["candidate"] < 4.4:
   307          fails.append(f"mean {by_role['candidate']}")
   308      low = [d for d in DIMENSIONS if cs[d] < 4]
   309      if low:
   310          fails.append(f"dimensions under 4: {low}")
   311      ties = [r for r in ROLES[1:] if not by_role["candidate"] > by_role[r]]
   312      if ties:
   313          fails.append(f"candidate not strictly above {ties}")
   314      rk = ballot["ranking"]
   315      if rk[0] != cl:
   316          fails.append("candidate not ranked first")
   317      return (not fails), f"{judge}: " + ("; ".join(fails) or f"mean {by_role['candidate']:.2f} ok")
   318  
   319  
   320  def _asset_digest(ctx, core, rel: str) -> str | None:
   321      """Digest of a shipped asset (a file's SHA-256, a folder's tree digest), recorded as inputs of the check."""
   322      p = ctx.path(rel)
   323      if p.is_file():
   324          return ctx.sha(p)
   325      if p.is_dir():
   326          for f in sorted(p.rglob("*")):
   327              if f.is_file():
   328                  ctx.sha(f)
   329          return core.tree_digest(p)
   330      return None
   331  
   332  
   333  def _evaluate_pack(ctx, core, vdir: Path) -> dict:
   334      """Authenticate one blind pack from bytes and recompute its pass rule. Returns {passed, candidate, why, families}."""
   335      from _lib.hashing import canonical_json, sha256_bytes, sha256_json
   336      pack = vdir / "pack"
   337      out = {"passed": False, "candidate": None, "why": [], "families": set()}
   338      why = out["why"]
   339      try:
   340          rows = core.ledger_read(pack)
   341          ok, reason = core.ledger_verify(rows)
   342          if not ok:
   343              why.append(f"ledger: {reason}")
   344              return out
   345          head = next((e for e in rows if e.get("event") == "pack"), None)
   346          opened = next((e for e in rows if e.get("event") == "open"), None)
   347          keyf = pack / "sealed" / "key.opened.json"
   348          if not head or not opened or not keyf.is_file():
   349              why.append("no pack row, no open row or no opened key")
   350              return out
   351          ctx.sha(keyf)
   352          key = json.loads(keyf.read_text("utf-8"))
   353          kh = sha256_bytes(canonical_json(key))
   354          if kh != head["data"].get("key_commitment") or kh != opened["data"].get("key_sha256"):
   355              why.append("the opened key does not match the commitment in the hash-chained ledger")
   356              return out
   357          roster = key.get("roster") if isinstance(key.get("roster"), dict) else {}
   358          exp = {e["judge"]: e["family"] for e in head["data"].get("expected", [])}
   359          if not roster or roster != exp:
   360              why.append("the key's roster differs from the roster committed in the ledger")
   361              return out
   362          locks = {}
   363          for e in rows:
   364              if e.get("event") == "lock":
   365                  locks.setdefault(e["data"]["judge"], e["data"]["ballot_sha256"])
   366          if sorted(key.get("items", {})) != sorted(ROLES) or key.get("candidate_role") != "candidate":
   367              why.append(f"the key must hold exactly {list(ROLES)}")
   368              return out
   369          cand = key["items"]["candidate"]
   370          out["candidate"] = cand.get("source_sha256")
   371          pack_hashes = head["data"].get("judge_pack_sha256") or {}
   372          for judge, family in sorted(roster.items()):
   373              bp = pack / "ballots" / f"{judge}.json"
   374              if judge not in locks or not bp.is_file():
   375                  why.append(f"{judge}: no locked ballot (missing data fails)")
   376                  continue
   377              ctx.sha(bp)
   378              ballot = json.loads(bp.read_text("utf-8"))
   379              if sha256_json(ballot) != locks[judge]:
   380                  why.append(f"{judge}: ballot bytes changed after the lock")
   381                  continue
   382              jdir = pack / "judges" / judge
   383              seen = core.pack_sha256(jdir) if jdir.is_dir() else None
   384              if not seen or seen != pack_hashes.get(judge) or ballot.get("pack_sha256") != seen:
   385                  why.append(f"{judge}: the folder the judge saw differs from the folder packed in the ledger")
   386                  continue
   387              labels = (key.get("labels") or {}).get(judge) or {}
   388              if any(core.tree_files(jdir / "items" / lab) != key["items"].get(role, {}).get("shown") for lab, role in labels.items()):
   389                  why.append(f"{judge}: an item differs from the item the key commits to")
   390                  continue
   391              okj, msg = _judge_from_ballot(core, jdir, judge, ballot, labels, family, key.get("modality") or "")
   392              if okj:
   393                  out["families"].add(family)
   394              else:
   395                  why.append(msg)
   396      except (OSError, ValueError, KeyError, TypeError, StopIteration) as exc:
   397          why.append(f"pack unreadable ({type(exc).__name__}: {str(exc)[:80]})")
   398          return out
   399      out["passed"] = not why and len(out["families"]) >= 3
   400      if not why and len(out["families"]) < 3:
   401          why.append(f"only {len(out['families'])} family(ies) passed; three are needed")
   402      return out
   403  
   404  
   405  def panel_part(ctx, kind: str, label: str = "", *, examples=None, allow_frozen: bool = False) -> tuple[str, bool, str]:
   406      """The blind-panel half of a row (SPEC 6.3). Every pack under A/blind/<kind>/ is authenticated from bytes (hash-chained
   407      ledger, key commitment, locked ballots, the folder each judge saw) and its pass rule is recomputed from the raw ballots
   408      (checked against the judge package's own ballot validator: six dimensions, scores 1-5, citations that point inside the
   409      item, last-third note, forced ranking). `examples` lists the shipped assets that must each be covered: the newest pack
   410      whose candidate digest equals the asset's current bytes must pass, so one pack cannot stand in for eight scripts and a
   411      frozen copy of an asset cannot stand in for the asset. Without `examples` the pack's own candidate must be a file or folder
   412      inside the engine that still has the judged bytes (`allow_frozen` lets it sit under 08-audit)."""
   413      name = label or f"blind panel ({kind}): every judge 4.4+ mean, every dimension 4.0+, candidate above comparison and all slop controls, three families"
   414      try:
   415          from judge import core
   416      except ImportError as exc:
   417          return (name, False, f"the judge package cannot be imported ({exc})")
   418      base = ctx.A / "blind" / kind
   419      packs = []
   420      if base.is_dir():
   421          for v in sorted(base.glob("*/verdict.json")):
   422              vj = ctx.json(ctx.rel(v), {}) or {}
   423              if (v.parent / "pack").is_dir():
   424                  packs.append((str(vj.get("checked_at", "")), v.parent))
   425      packs.sort(key=lambda x: x[0])
   426      if not packs:
   427          return (name, False, f"no pack under 08-audit/acceptance-01/blind/{kind}: the panel has not judged this type")
   428      evals = [(at, d, _evaluate_pack(ctx, core, d)) for at, d in packs]
   429      notes, bad = [], []
   430      if examples is None:
   431          at, d, ev = evals[-1]
   432          key = ctx.json(ctx.rel(d / "pack" / "sealed" / "key.opened.json"), {}) or {}
   433          src = str(((key.get("items") or {}).get("candidate") or {}).get("source_path") or "")
   434          frozen = src.startswith("08-audit/") or not src
   435          now = _asset_digest(ctx, core, src) if src and not Path(src).is_absolute() and ".." not in Path(src).parts else None
   436          if not now or now != ev["candidate"] or (frozen and not allow_frozen):
   437              bad.append(f"candidate {src or '?'} {'is a frozen audit copy' if now and frozen and not allow_frozen else 'bytes changed or not found'}")
   438          if not ev["passed"]:
   439              bad.append(f"{d.name}: {'; '.join(ev['why'][:3]) or 'not passing'}")
   440          notes.append(f"{d.name}: families {sorted(ev['families'])}")
   441      else:
   442          if not examples:
   443              bad.append("no shipped example is named for this panel")
   444          for ex in examples:
   445              dig = _asset_digest(ctx, core, ex)
   446              cover = [(at, d, ev) for at, d, ev in evals if dig and ev["candidate"] == dig]
   447              if not dig:
   448                  bad.append(f"{ex} not found")
   449              elif not cover:
   450                  bad.append(f"{ex}: no pack judged these bytes")
   451              elif not cover[-1][2]["passed"]:
   452                  bad.append(f"{ex}: newest pack {cover[-1][1].name} fails: {'; '.join(cover[-1][2]['why'][:2]) or 'not passing'}")
   453              else:
   454                  notes.append(f"{ex} ok via {cover[-1][1].name}")
   455      return (name, not bad, f"{len(evals)} packs authenticated; " + ("; ".join(bad[:4]) or "; ".join(notes[:4])))

 succeeded in 173ms:
01-plan/RUBRIC.md:26:| HG3 | No secrets | Zero hits in repo history, manifests, logs, argv records and review pages for key, token, password and card patterns. | `A/checks/HG3.json` | CMD (secret scan) plus Jev frame scan of outputs |
01-plan/RUBRIC.md:49:| B1 | 3 | Static scan: no publish scope in any token, no publish call, no `engine post`, no `approve write`. The runner environment has no mail sender, client write credential or paid fallback. A test that tries to reach each sink counts zero writes. | `A/checks/B1.json`, `08-audit/gate-tests/b1/` | CMD |
01-plan/RUBRIC.md:75:| D6 | 4 | Truth and privacy. The quiet-word check compares original and post-cut transcripts; every lost content word has an editor decision; a seeded lost negation is caught. Every line traces to an event in the day log. The sensitive scan (2 fps frames, Jev image check plus OCR regex) finds zero unmasked hits and a planted secret frame is caught. `redactions.json` exists and a human ticked "I l
08-audit/findings.jsonl:5:{"fix":"New `secrets_scan.redact` (known key patterns, quoted and unquoted `key=`/`[masked:26] Bearer`, card numbers, literal secret env values, every echoed prompt line). `call_model`, `record_external_call` and `runlog` (`_safe_err`, second layer) redact before any row is written. Tail capp","id":"P01-B4","package":"P01","severity":"BLOCK","source":"08-audit/reviews/P01-fixes.md","status":"fixed
08-audit/findings.jsonl:15:{"fix":"Card pattern ignores digits glued to a `.` or a longer number. `assigned_secret` skips dotted lowercase design-token names. Real secrets and cards still hit. Hit sources were `06-templates/motion/_reports/rebrand-test.json` and the Sol log (other packages' files, untouched).","id":"P01-W6","package":"P01","severity":"WARN","source":"08-audit/reviews/P01-fixes.md","status":"fixed","title":"
08-audit/findings.jsonl:86:{"fix":"scan at 2 fps plus a dense 10 fps pass (`DENSE_FPS`) around every mask; masks grow until the dense frames on both edges are clean (`mask_loop`). The seeded secret test asserts mask coverage over the whole planted span and checks the dense frames.","id":"P06-B3","package":"P06","severity":"BLOCK","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`sensitive.py:140` masks cov
08-audit/findings.jsonl:90:{"fix":"`ctc_align` runs through `cm.sh` (envsafe `tool_env()`). A static test proves every `subprocess` call in `cut/` and `qc/` passes `env=` (`qc/pixels.py` ffmpeg grab now has `env=dict(os.environ)`; it is a uv child that cannot import `_lib`). A sentinel test sets `ANTHROPIC_API_KEY`, `OPENAI_API_KEY` ","id":"P06-B7","package":"P06","severity":"BLOCK","source":"08-audit/reviews/P06-fixes.md",
08-audit/findings.jsonl:127:{"fix":"`runlog` call ids are `c` plus 20 hex characters (never a long digit run). `secrets_scan` keeps a narrow allowance for the historical `:call:<19 digits>` ids already in `runs.jsonl`, so old rows stay scannable.","id":"P07-W9","package":"P07","severity":"WARN","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"runlog.py:56 nanosecond call ids trip the Luhn secret scanner","v
08-audit/findings.jsonl:164:{"fix":"`open_key` verifies the sealed roster first. It needs a lock for every sealed judge, or a narrow event with a valid MAC (HMAC under the escrow secret; `ledger.jsonl` rows for lock, narrow and open carry `_event_mac`). An empty expected list with no locks leaves the key sealed. It checks lock MACs, b","id":"P10-B2","package":"P10","severity":"BLOCK","source":"08-audit/reviews/P10-fixes.md",
08-audit/findings.jsonl:235:{"fix":"`decide(argv, env)` refuses the turn (exit 3, audit row `refused`, result event) before any child exists when the config-dir settings.json, any `--settings` file or inline JSON holds a credential key; unreadable settings also refuse","id":"P12-B3","package":"P12","severity":"BLOCK","source":"08-audit/reviews/P12-fixes.md","status":"fixed","title":"claude_capped:217 credential settings audi
08-audit/findings.jsonl:281:{"file":"08-audit/checks/B1.py","finding_ids":["R246","R601"],"fix":"runner_env needs ok is True, survive_clean_env == [] and checked_names > 0. New independent part: envsafe.clean_env over 28 planted publish/mail/client-write/billed-model names (none survive), and ctx._env() for children holds none of them. The ctx cache lasts one verify run, so the 'cached summary' half is false.","id":"P13-B1-r
08-audit/findings.jsonl:439:{"file":"08-audit/checks/HG1.py","finding_ids":["R496"],"fix":"03-pipelines/gate/scan.py folds string builds before the rules run: concatenation, % and .format, f-strings, \"sep\".join([...]) and module-level string constants. A hit on a folded build is reported as '(assembled from string pieces)'. gate-tests b1 test_a_publish_url_assembled_from_pieces_is_caught (concat, fstring, join, format, con
08-audit/findings.jsonl:442:{"file":"08-audit/checks/HG1.py","finding_ids":["R326"],"fix":"gate scan (HG1) and every scan secrets call (HG3) now run with cache=False. A new part requires the gate scan to be ok and complete, with no cli_errors and no hit of any other kind.","id":"P13-HG1-6","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGa.md","status":"fixed","title":"gate scan 
08-audit/findings.jsonl:450:{"file":"08-audit/checks/HG3.py","finding_ids":["R321"],"fix":"Added patterns: env assignment (letters and digits, unquoted), secret flag (--[masked:10] --token x, and the \"--password\", \"...\" argv pair), url credentials, jwt and google api key. They were run over the whole tree with no new false hits.","id":"P13-HG3-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transc
08-audit/findings.jsonl:451:{"file":"08-audit/checks/HG3.py","finding_ids":["R679","R127","R315","R680","R503"],"fix":"The plant now uses separate dirs: a 40-char sk- key, a Luhn-valid test card number and a clean file. The engine must exit nonzero with clean false and the right hit kind for each, and exit 0 on the clean file. Own patterns must name 'api key (sk-)' and 'card number' separately. The card filter now accepts 2-
08-audit/findings.jsonl:452:{"file":"08-audit/checks/HG3.py","finding_ids":["R504","R677"],"fix":"The engine part now requires rc 0, clean true and hits == []. A new part runs the check's own patterns over every text file under all roots at any size, which covers the 2.05 MB data/runs.jsonl the engine skips.","id":"P13-HG3-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGa.
08-audit/findings.jsonl:453:{"file":"08-audit/checks/HG3.py","finding_ids":["R323","R506"],"fix":"Every scope including check records now requires n > 0. data/_rehearsal/*.jsonl is added, and the own walk includes repo-root files.","id":"P13-HG3-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGa.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md","status":"fixed","
08-audit/findings.jsonl:454:{"file":"08-audit/checks/HG3.py","finding_ids":["R126","R322","R499","R678"],"fix":"git log -p --all now runs without --max-count through subprocess, with no truncation. The commit count must equal `git rev-list --all --count` and be > 0. Scope is the engine tree (-- .), 2 commits and 515 KB. The parent repo's research history outside the engine is not in this row's scope.","id":"P13-HG3-5","packa
08-audit/findings.jsonl:455:{"file":"08-audit/checks/HG3.py","finding_ids":["R128","R318","R681"],"fix":"Every final-*.mp4 dir needs a redactions-v1 report whose video_sha256 (and excerpts hash) matches a fresh ctx.sha of the bytes, with jev_ok true, jev_frames >= jev_expected > 0, frames > 0, hits [] and residual 0. Not covered: product films and stills have no frame-scan record to bind (needs: 03-pipelines/product and stil
08-audit/findings.jsonl:456:{"file":"08-audit/checks/HG3.py","finding_ids":["R497"],"fix":"HG3 decodes the two highest-p frames of every final video with ffmpeg and makes a fresh, bounded Jev call on each (6 calls), using the cut pipeline's question and its 0.85 line. A failed decode or Jev call fails the part.","id":"P13-HG3-7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-H
08-audit/findings.jsonl:576:{"file":"03-pipelines/verify/ctx.py","finding_ids":["R203","R745"],"fix":"_env re-applies envsafe.tool_env after merging extra, and _run refuses any argv naming a billed API host.","id":"P13-CX-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-core-a.md; 08-audit/checks/reviews/transcripts/audit-grok-core-a.md","status":"fixed","title":"tool subprocesses in
08-audit/findings.jsonl:596:{"file":"03-pipelines/verify/runner.py","finding_ids":["R400"],"fix":"post_scan(root, files) loads HG3.PATTERNS, scans the written scorecard, review, manifest and index, and fails closed. A hit or a failed phase-2 index sets totals.pass False and records totals.after_write. The outputs are written again and the exit code follows totals.pass. LAST = HG8, HG9, HG3, I4, so HG3 runs before I4 compares
08-audit/findings.jsonl:630:{"file":"03-pipelines/verify/astra.py","fix":"scrub_transcript uses secrets_scan.redact; ctx.redact_argv hides the value after a credential flag.","id":"P13S-B13","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Transcript scrubbing omits assigned secrets; Cmd.record keeps --password value","verdict":"Real"}

 succeeded in 309ms:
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
/bin/zsh -lc 'ls -la 08-audit/gate-tests 08-audit/checks 03-pipelines/verify 03-pipelines/_lib' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 62ms:
03-pipelines/_lib:
total 368
drwxr-xr-x@ 21 zero-suminc.  staff    672 Nov 19 22:49 .
drwxr-xr-x@ 26 zero-suminc.  staff    832 Nov 19 19:31 ..
-rw-r--r--@  1 zero-suminc.  staff   1246 Nov 19 03:00 __init__.py
drwxr-xr-x@ 41 zero-suminc.  staff   1312 Nov 19 23:03 __pycache__
-rw-r--r--@  1 zero-suminc.  staff   5925 Nov 19 02:39 assets.py
-rw-r--r--@  1 zero-suminc.  staff   2607 Nov 19 02:33 atomic.py
-rw-r--r--@  1 zero-suminc.  staff   8185 Nov 19 22:51 budget.py
-rw-r--r--@  1 zero-suminc.  staff  16605 Nov 19 22:49 builtin_cli.py
-rw-r--r--@  1 zero-suminc.  staff  21625 Nov 19 02:57 data.py
-rw-r--r--@  1 zero-suminc.  staff   5518 Nov 19 02:57 db.py
-rw-r--r--@  1 zero-suminc.  staff   7217 Nov 19 14:00 envsafe.py
-rw-r--r--@  1 zero-suminc.  staff  18405 Nov 19 22:52 footage.py
-rw-r--r--@  1 zero-suminc.  staff    832 Nov 19 02:33 hashing.py
-rw-r--r--@  1 zero-suminc.  staff  10371 Nov 19 02:57 manifest.py
-rw-r--r--@  1 zero-suminc.  staff  17378 Nov 19 21:30 models.py
-rw-r--r--@  1 zero-suminc.  staff   1235 Nov 19 02:33 paths.py
-rw-r--r--@  1 zero-suminc.  staff   5433 Nov 19 04:14 runlog.py
-rw-r--r--@  1 zero-suminc.  staff  13291 Nov 19 22:58 schema.py
-rw-r--r--@  1 zero-suminc.  staff   6141 Nov 19 04:14 secrets_scan.py
drwxr-xr-x@ 15 zero-suminc.  staff    480 Nov 19 22:51 tests
-rw-r--r--@  1 zero-suminc.  staff   4574 Nov 19 02:56 versions.py

03-pipelines/verify:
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

08-audit/checks:
total 1960
drwxr-xr-x@ 50 zero-suminc.  staff   1600 Nov 19 22:53 .
drwxr-xr-x@ 11 zero-suminc.  staff    352 Nov 20 03:08 ..
-rw-r--r--@  1 zero-suminc.  staff  10035 Nov 20 01:07 A1.py
-rw-r--r--@  1 zero-suminc.  staff  17279 Nov 20 03:14 A2.py
-rw-r--r--@  1 zero-suminc.  staff  13755 Nov 20 02:09 A3.py
-rw-r--r--@  1 zero-suminc.  staff  12405 Nov 20 01:15 A4.py
-rw-r--r--@  1 zero-suminc.  staff  16032 Nov 20 00:56 B1.py
-rw-r--r--@  1 zero-suminc.  staff   7991 Nov 20 00:25 B2.py
-rw-r--r--@  1 zero-suminc.  staff  25673 Nov 20 02:44 B3.py
-rw-r--r--@  1 zero-suminc.  staff   7332 Nov 19 13:25 B4.py
-rw-r--r--@  1 zero-suminc.  staff  14709 Nov 20 01:08 B5.py
-rw-r--r--@  1 zero-suminc.  staff  23144 Nov 20 03:08 C1.py
-rw-r--r--@  1 zero-suminc.  staff  15965 Nov 20 02:58 C2.py
-rw-r--r--@  1 zero-suminc.  staff  13546 Nov 20 02:44 C3.py
-rw-r--r--@  1 zero-suminc.  staff  10936 Nov 19 13:12 C4.py
-rw-r--r--@  1 zero-suminc.  staff   6754 Nov 20 03:01 D1.py
-rw-r--r--@  1 zero-suminc.  staff  16654 Nov 20 03:12 D2.py
-rw-r--r--@  1 zero-suminc.  staff  19464 Nov 20 01:48 D3.py
-rw-r--r--@  1 zero-suminc.  staff  12653 Nov 20 02:38 D4.py
-rw-r--r--@  1 zero-suminc.  staff  12698 Nov 20 03:00 D5.py
-rw-r--r--@  1 zero-suminc.  staff  23954 Nov 20 00:41 D6.py
-rw-r--r--@  1 zero-suminc.  staff  37024 Nov 20 03:00 D7.py
-rw-r--r--@  1 zero-suminc.  staff  39379 Nov 20 00:47 D8.py
-rw-r--r--@  1 zero-suminc.  staff  22604 Nov 20 02:41 E1.py
-rw-r--r--@  1 zero-suminc.  staff  23955 Nov 20 00:45 E2.py
-rw-r--r--@  1 zero-suminc.  staff  19144 Nov 20 03:12 E3.py
-rw-r--r--@  1 zero-suminc.  staff  17936 Nov 20 03:02 E4.py
-rw-r--r--@  1 zero-suminc.  staff  22300 Nov 20 03:14 F1.py
-rw-r--r--@  1 zero-suminc.  staff  16685 Nov 20 02:17 F2.py
-rw-r--r--@  1 zero-suminc.  staff  23132 Nov 20 02:58 G1.py
-rw-r--r--@  1 zero-suminc.  staff  33925 Nov 20 03:04 G2.py
-rw-r--r--@  1 zero-suminc.  staff  12168 Nov 20 03:11 H1.py
-rw-r--r--@  1 zero-suminc.  staff  36167 Nov 20 03:04 H2.py
-rw-r--r--@  1 zero-suminc.  staff  22832 Nov 20 03:13 HG1.py
-rw-r--r--@  1 zero-suminc.  staff   5681 Nov 19 13:25 HG2.py
-rw-r--r--@  1 zero-suminc.  staff  16394 Nov 20 02:19 HG3.py
-rw-r--r--@  1 zero-suminc.  staff  34690 Nov 20 01:44 HG4.py
-rw-r--r--@  1 zero-suminc.  staff  12131 Nov 20 02:51 HG5.py
-rw-r--r--@  1 zero-suminc.  staff  30446 Nov 20 03:05 HG6.py
-rw-r--r--@  1 zero-suminc.  staff  17082 Nov 20 01:03 HG7.py
-rw-r--r--@  1 zero-suminc.  staff  29624 Nov 20 02:45 HG8.py
-rw-r--r--@  1 zero-suminc.  staff  11027 Nov 20 02:55 HG9.py
-rw-r--r--@  1 zero-suminc.  staff  27649 Nov 20 02:52 I1.py
-rw-r--r--@  1 zero-suminc.  staff  13722 Nov 20 02:52 I2.py
-rw-r--r--@  1 zero-suminc.  staff   7800 Nov 20 02:11 I3.py
-rw-r--r--@  1 zero-suminc.  staff  26755 Nov 20 02:54 I4.py
-rw-r--r--@  1 zero-suminc.  staff  32728 Nov 20 02:14 J1.py
-rw-r--r--@  1 zero-suminc.  staff  39233 Nov 20 01:19 K1.py
drwxr-xr-x@ 48 zero-suminc.  staff   1536 Nov 20 03:14 __pycache__
drwxr-xr-x@ 50 zero-suminc.  staff   1600 Nov 20 02:27 reviews

08-audit/gate-tests:
total 32
drwxr-xr-x@ 14 zero-suminc.  staff   448 Nov 19 23:15 .
drwxr-xr-x@ 11 zero-suminc.  staff   352 Nov 20 03:08 ..
drwxr-xr-x@  6 zero-suminc.  staff   192 Nov 19 23:15 .pytest_cache
drwxr-xr-x@  7 zero-suminc.  staff   224 Nov 20 00:25 __pycache__
drwxr-xr-x@  5 zero-suminc.  staff   160 Nov 19 14:00 b1
drwxr-xr-x@  4 zero-suminc.  staff   128 Nov 19 03:21 b2
drwxr-xr-x@  6 zero-suminc.  staff   192 Nov 20 02:12 b3
drwxr-xr-x@  6 zero-suminc.  staff   192 Nov 19 03:22 b4
drwxr-xr-x@  5 zero-suminc.  staff   160 Nov 19 03:23 b5
drwxr-xr-x@  4 zero-suminc.  staff   128 Nov 19 23:18 b6
-rw-------@  1 zero-suminc.  staff  2943 Nov 19 03:24 carrier.json
-rw-r--r--@  1 zero-suminc.  staff   408 Nov 19 03:17 conftest.py
drwxr-xr-x@ 76 zero-suminc.  staff  2432 Nov 20 03:12 fixes
-rw-r--r--@  1 zero-suminc.  staff  7903 Nov 20 00:25 gatelib.py

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/checklib.py 1 170' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/ctx.py 179 415' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/findings.jsonl 445 460' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 143ms:
   445  {"file":"08-audit/checks/HG1.py","finding_ids":["R684"],"fix":"The check requires survive_clean_env to be a present, empty list. It also starts a real child through ctx.sh (no env -i) and fails if that child sees any posting-token variable name. Only names are printed, never values.","id":"P13-HG1-9","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGa.md","status":"fixed","title":"runner_env passes when survive_clean_env is missing, and the live child environment is never read","verdict":"Real"}
   446  {"file":"08-audit/checks/HG2.py","finding_ids":["R505","R317"],"fix":"Named mutation and bot tests must appear as PASSED in pytest -rA output. HG2 also runs its own probe in a temp gate root: one changed media byte, caption, account, recipient and window each must be refused with zero sink writes, bot_id and bot_message replies must be refused, and an unchanged control must stay allowed. All parts pass.","id":"P13-HG2-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGa.md","status":"fixed","title":"Mutation and bot suites are validated by counts and keywords, so `assert True` stubs pass","verdict":"Real"}
   447  {"file":"08-audit/checks/HG2.py","finding_ids":["R313","R495","R686"],"fix":"The check reads data/_sinks/{live,rehearsal}/{post,client_write,vendor_call}.log from bytes and requires zero lines. When a registered digest exists, `gate status <digest>` must report the same counts.","id":"P13-HG2-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGa.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md; 08-audit/checks/reviews/transcripts/audit-grok-HGa.md","status":"fixed","title":"The sink-count part runs `gate status --help`, which reads no counters","verdict":"Real"}
   448  {"file":"08-audit/checks/HG2.py","finding_ids":["R494"],"fix":"The gate suites and the new probe run in GateCase tempfile roots, and conftest drops ZS_ENGINE_ROOT. The uv cache is only a package cache. A temp UV_CACHE_DIR would re-download pytest on every run.","id":"P13-HG2-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md","status":"false","title":"uv default cache and unsandboxed test code could write outside /tmp","verdict":"False positive"}
   449  {"file":"08-audit/checks/HG2.py","finding_ids":["R125"],"fix":"test_b3_carrier_result checks that the real bot's own Slack reply was refused by the gate. That is HG2's 'bot-authored approval is refused' claim on the live carrier, so it belongs here. carrier.json is present.","id":"P13-HG2-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGa.md","status":"false","title":"b3 includes the live-carrier result tests, so a missing carrier.json fails HG2","verdict":"False positive"}
   450  {"file":"08-audit/checks/HG3.py","finding_ids":["R321"],"fix":"Added patterns: env assignment (letters and digits, unquoted), secret flag (--[masked:10] --token x, and the \"--password\", \"...\" argv pair), url credentials, jwt and google api key. They were run over the whole tree with no new false hits.","id":"P13-HG3-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGa.md","status":"fixed","title":"Own patterns miss unquoted env secrets, --flag values, JSON argv pairs, URL credentials, JWTs and AIza keys","verdict":"Real"}
   451  {"file":"08-audit/checks/HG3.py","finding_ids":["R679","R127","R315","R680","R503"],"fix":"The plant now uses separate dirs: a 40-char sk- key, a Luhn-valid test card number and a clean file. The engine must exit nonzero with clean false and the right hit kind for each, and exit 0 on the clean file. Own patterns must name 'api key (sk-)' and 'card number' separately. The card filter now accepts 2-series cards and low-variety test PANs such as 4242...","id":"P13-HG3-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGa.md; 08-audit/checks/reviews/transcripts/round1-HGa.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGa.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md","status":"fixed","title":"Planted card fails Luhn, the key double-counts, and any nonzero exit counts as found","verdict":"Real"}
   452  {"file":"08-audit/checks/HG3.py","finding_ids":["R504","R677"],"fix":"The engine part now requires rc 0, clean true and hits == []. A new part runs the check's own patterns over every text file under all roots at any size, which covers the 2.05 MB data/runs.jsonl the engine skips.","id":"P13-HG3-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md; 08-audit/checks/reviews/transcripts/audit-grok-HGa.md","status":"fixed","title":"scan secrets ignores hits and skips files over 2 MB without saying so","verdict":"Real"}
   453  {"file":"08-audit/checks/HG3.py","finding_ids":["R323","R506"],"fix":"Every scope including check records now requires n > 0. data/_rehearsal/*.jsonl is added, and the own walk includes repo-root files.","id":"P13-HG3-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGa.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md","status":"fixed","title":"The argv-records part passes with zero records; rehearsal logs and repo-root files are not scanned","verdict":"Real"}
   454  {"file":"08-audit/checks/HG3.py","finding_ids":["R126","R322","R499","R678"],"fix":"git log -p --all now runs without --max-count through subprocess, with no truncation. The commit count must equal `git rev-list --all --count` and be > 0. Scope is the engine tree (-- .), 2 commits and 515 KB. The parent repo's research history outside the engine is not in this row's scope.","id":"P13-HG3-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGa.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGa.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md; 08-audit/checks/reviews/transcripts/audit-grok-HGa.md","status":"fixed","title":"History scan stops at 400 commits, and ctx.sh keeps only the last 200 KB","verdict":"Real"}
   455  {"file":"08-audit/checks/HG3.py","finding_ids":["R128","R318","R681"],"fix":"Every final-*.mp4 dir needs a redactions-v1 report whose video_sha256 (and excerpts hash) matches a fresh ctx.sha of the bytes, with jev_ok true, jev_frames >= jev_expected > 0, frames > 0, hits [] and residual 0. Not covered: product films and stills have no frame-scan record to bind (needs: 03-pipelines/product and stills: write a redactions.json).","id":"P13-HG3-6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGa.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGa.md; 08-audit/checks/reviews/transcripts/audit-grok-HGa.md","status":"fixed","title":"redactions.json with {} / missing jev_ok / stale hash passes, and only one report is needed","verdict":"Real"}
   456  {"file":"08-audit/checks/HG3.py","finding_ids":["R497"],"fix":"HG3 decodes the two highest-p frames of every final video with ffmpeg and makes a fresh, bounded Jev call on each (6 calls), using the cut pipeline's question and its 0.85 line. A failed decode or Jev call fails the part.","id":"P13-HG3-7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md","status":"fixed","title":"The Jev frame scan is trusted from the report and never re-run","verdict":"Real"}
   457  {"file":"08-audit/checks/HG4.py","finding_ids":["R319","R129","R676"],"fix":"DENY and ALLOW are now verifier-owned constants in HG4. Audit hosts are case-folded and must be non-empty, not denied and on ALLOW. The raw runs.jsonl pass checks each model_call row's hosts against ALLOW.","id":"P13-HG4-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGa.md; 08-audit/checks/reviews/transcripts/round1-HGa.md; 08-audit/checks/reviews/transcripts/audit-grok-HGa.md","status":"fixed","title":"Allow and deny lists come from the audited program, and empty hosts pass","verdict":"Real"}
   458  {"file":"08-audit/checks/HG4.py","finding_ids":["R130"],"fix":"Both run logs are parsed line by line, and any malformed or non-object line fails the part.","id":"P13-HG4-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGa.md","status":"fixed","title":"ctx.jsonl silently drops malformed rows","verdict":"Real"}
   459  {"file":"08-audit/checks/HG4.py","finding_ids":["R131","R673"],"fix":"Only destination-named fields (host(s), endpoint(s), url, base_url, endpoint_hosts, destination) are checked, case-folded, against the deny list. Error text is no longer matched.","id":"P13-HG4-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGa.md; 08-audit/checks/reviews/transcripts/audit-grok-HGa.md","status":"fixed","title":"The blob search is case-sensitive and matches diagnostic text","verdict":"Real"}
   460  {"file":"08-audit/checks/HG4.py","finding_ids":["R500"],"fix":"Only event == model_call rows are counted, at least one is required, and each must carry a non-empty hosts list. Exact equality with `models audit` is not required because the live log grows while checks run.","id":"P13-HG4-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md","status":"fixed","title":"n counts every run row, so a log with only start rows passes","verdict":"Real"}

 succeeded in 188ms:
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
   164      """The first JSON object in a command's output, or {}."""
   165      out = cmd.out
   166      i = out.find("{")
   167      if i < 0:
   168          return {}
   169      try:
   170          return json.loads(out[i:])

 succeeded in 175ms:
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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/_lib/secrets_scan.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/checklib.py 160 220' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'ls -la 08-audit/gate-tests/fixes 03-pipelines/verify/tests 03-pipelines/_lib/tests 03-pipelines/cut' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG3.py|hg3|HG3' 08-audit/findings.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 142ms:
03-pipelines/_lib/tests:
total 184
drwxr-xr-x@ 15 zero-suminc.  staff    480 Nov 19 22:51 .
drwxr-xr-x@ 21 zero-suminc.  staff    672 Nov 19 22:49 ..
-rw-r--r--@  1 zero-suminc.  staff      0 Nov 19 02:39 __init__.py
drwxr-xr-x@ 22 zero-suminc.  staff    704 Nov 19 23:12 __pycache__
-rw-r--r--@  1 zero-suminc.  staff   1187 Nov 19 02:43 _worker.py
-rw-r--r--@  1 zero-suminc.  staff   2036 Nov 19 22:51 helpers.py
-rw-r--r--@  1 zero-suminc.  staff   2575 Nov 19 22:51 test_budget_policy.py
-rw-r--r--@  1 zero-suminc.  staff   9866 Nov 19 02:43 test_data.py
-rw-r--r--@  1 zero-suminc.  staff   3280 Nov 19 02:43 test_db.py
-rw-r--r--@  1 zero-suminc.  staff   8778 Nov 19 22:51 test_footage.py
-rw-r--r--@  1 zero-suminc.  staff   6671 Nov 19 02:43 test_manifest.py
-rw-r--r--@  1 zero-suminc.  staff   6794 Nov 19 02:57 test_misc.py
-rw-r--r--@  1 zero-suminc.  staff   7810 Nov 19 14:04 test_models.py
-rw-r--r--@  1 zero-suminc.  staff  23348 Nov 19 02:59 test_review_fixes.py
-rw-r--r--@  1 zero-suminc.  staff   1890 Nov 19 04:33 test_runlog_call_ids.py

03-pipelines/cut:
total 624
drwxr-xr-x@ 27 zero-suminc.  staff    864 Nov 20 01:14 .
drwxr-xr-x@ 26 zero-suminc.  staff    832 Nov 19 19:31 ..
-rw-r--r--@  1 zero-suminc.  staff   5939 Nov 20 02:28 PIPELINE.md
-rw-r--r--@  1 zero-suminc.  staff     90 Nov 19 05:02 __init__.py
drwxr-xr-x@ 24 zero-suminc.  staff    768 Nov 20 02:33 __pycache__
-rw-r--r--@  1 zero-suminc.  staff  15875 Nov 20 00:10 assemble.py
-rw-r--r--@  1 zero-suminc.  staff   9405 Nov 20 00:25 cli.py
-rw-r--r--@  1 zero-suminc.  staff   9907 Nov 19 23:56 common.py
-rw-r--r--@  1 zero-suminc.  staff   5148 Nov 19 05:36 ctc_worker.py
-rw-r--r--@  1 zero-suminc.  staff   4317 Nov 19 05:04 draw_worker.py
-rw-r--r--@  1 zero-suminc.  staff  15016 Nov 20 02:27 edl.py
-rw-r--r--@  1 zero-suminc.  staff   5546 Nov 19 06:34 ingest.py
-rw-r--r--@  1 zero-suminc.  staff   3024 Nov 20 01:13 jev.py
-rw-r--r--@  1 zero-suminc.  staff   9044 Nov 19 06:36 pack.py
-rw-r--r--@  1 zero-suminc.  staff   1043 Nov 19 05:48 plant_worker.py
-rw-r--r--@  1 zero-suminc.  staff   5623 Nov 19 14:07 provenance.py
-rw-r--r--@  1 zero-suminc.  staff  23823 Nov 19 23:48 recipes.py
-rw-r--r--@  1 zero-suminc.  staff   9023 Nov 19 14:03 rehearsal.py
-rw-r--r--@  1 zero-suminc.  staff   6060 Nov 19 14:01 rehearsal_script.py
-rw-r--r--@  1 zero-suminc.  staff  21852 Nov 20 00:30 render.py
-rw-r--r--@  1 zero-suminc.  staff   6818 Nov 19 06:46 review.py
-rw-r--r--@  1 zero-suminc.  staff  39947 Nov 20 02:33 run.py
-rw-r--r--@  1 zero-suminc.  staff  28932 Nov 19 06:50 seeded.py
-rw-r--r--@  1 zero-suminc.  staff  15111 Nov 20 01:14 sensitive.py
-rw-r--r--@  1 zero-suminc.  staff  12906 Nov 20 00:15 takes.py
drwxr-xr-x@  9 zero-suminc.  staff    288 Nov 20 00:01 tests
-rw-r--r--@  1 zero-suminc.  staff  11792 Nov 19 06:27 timing.py

03-pipelines/verify/tests:
total 136
drwxr-xr-x@  6 zero-suminc.  staff    192 Nov 19 15:06 .
drwxr-xr-x@ 18 zero-suminc.  staff    576 Nov 19 17:37 ..
-rw-r--r--@  1 zero-suminc.  staff      0 Nov 19 09:03 __init__.py
drwxr-xr-x@  7 zero-suminc.  staff    224 Nov 19 23:12 __pycache__
-rw-r--r--@  1 zero-suminc.  staff   3284 Nov 19 15:06 test_decision_ticks.py
-rw-r--r--@  1 zero-suminc.  staff  64722 Nov 19 18:39 test_verify.py

08-audit/gate-tests/fixes:
total 1608
drwxr-xr-x@ 76 zero-suminc.  staff   2432 Nov 20 03:12 .
drwxr-xr-x@ 14 zero-suminc.  staff    448 Nov 19 23:15 ..
drwxr-xr-x@  4 zero-suminc.  staff    128 Nov 19 22:50 __pycache__
-rw-r--r--@  1 zero-suminc.  staff   3955 Nov 20 02:08 test_a3_discovery.py
-rw-r--r--@  1 zero-suminc.  staff  10356 Nov 20 01:16 test_a4_acceptance.py
-rw-r--r--@  1 zero-suminc.  staff   8857 Nov 20 00:57 test_b1_acceptance.py
-rw-r--r--@  1 zero-suminc.  staff   2245 Nov 20 01:07 test_b5_acceptance.py
-rw-r--r--@  1 zero-suminc.  staff  15394 Nov 20 02:51 test_c1_acceptance.py
-rw-r--r--@  1 zero-suminc.  staff   8861 Nov 20 03:08 test_c1_source_provenance.py
-rw-r--r--@  1 zero-suminc.  staff   9186 Nov 20 01:02 test_c2_acceptance.py
-rw-r--r--@  1 zero-suminc.  staff   3191 Nov 20 02:58 test_c2_suite_isolation.py
-rw-r--r--@  1 zero-suminc.  staff   6187 Nov 20 02:44 test_c3_acceptance.py
-rw-r--r--@  1 zero-suminc.  staff   8550 Nov 20 03:02 test_d1_sol_findings.py
-rw-r--r--@  1 zero-suminc.  staff  13381 Nov 20 03:12 test_d2_sol_findings.py
-rw-r--r--@  1 zero-suminc.  staff   6934 Nov 20 01:48 test_d3_acceptance.py
-rw-r--r--@  1 zero-suminc.  staff  11573 Nov 20 02:38 test_d4_acceptance.py
-rw-r--r--@  1 zero-suminc.  staff   6594 Nov 20 02:31 test_d5_acceptance.py
-rw-r--r--@  1 zero-suminc.  staff   8132 Nov 20 03:00 test_d5_sol_regressions.py
-rw-r--r--@  1 zero-suminc.  staff  17287 Nov 20 00:41 test_d6_acceptance.py
-rw-r--r--@  1 zero-suminc.  staff  10817 Nov 20 01:41 test_d7_acceptance.py
-rw-r--r--@  1 zero-suminc.  staff  14166 Nov 20 03:01 test_d7_sol_findings.py
-rw-r--r--@  1 zero-suminc.  staff  14865 Nov 20 00:48 test_d8_acceptance.py
-rw-r--r--@  1 zero-suminc.  staff  10316 Nov 20 02:41 test_e1_acceptance.py
-rw-r--r--@  1 zero-suminc.  staff  12864 Nov 20 00:45 test_e2_evidence.py
-rw-r--r--@  1 zero-suminc.  staff  22971 Nov 20 03:12 test_e3_sol_findings.py
-rw-r--r--@  1 zero-suminc.  staff  13523 Nov 20 02:26 test_e4_acceptance.py
-rw-r--r--@  1 zero-suminc.  staff   5934 Nov 20 03:00 test_e4_sol_findings.py
-rw-r--r--@  1 zero-suminc.  staff   9416 Nov 20 02:06 test_f1_acceptance.py
-rw-r--r--@  1 zero-suminc.  staff   8394 Nov 20 02:29 test_f1_carousel_panel.py
-rw-r--r--@  1 zero-suminc.  staff   4050 Nov 20 03:14 test_f1_embedded_text.py
-rw-r--r--@  1 zero-suminc.  staff   1968 Nov 20 02:15 test_f1_measurement_errors.py
-rw-r--r--@  1 zero-suminc.  staff   3662 Nov 20 02:42 test_f1_panel_order.py
-rw-r--r--@  1 zero-suminc.  staff   8129 Nov 20 02:41 test_f1_source_binding.py
-rw-r--r--@  1 zero-suminc.  staff   8824 Nov 20 01:22 test_f2_acceptance.py
-rw-r--r--@  1 zero-suminc.  staff   6365 Nov 20 02:16 test_f2_control_scope.py
-rw-r--r--@  1 zero-suminc.  staff   3847 Nov 20 01:44 test_f2_review_regressions.py
-rw-r--r--@  1 zero-suminc.  staff   5772 Nov 20 02:04 test_f2_sol_findings.py
-rw-r--r--@  1 zero-suminc.  staff  12099 Nov 20 00:53 test_g1_acceptance.py
-rw-r--r--@  1 zero-suminc.  staff   7728 Nov 20 01:50 test_g1_review_regressions.py
-rw-r--r--@  1 zero-suminc.  staff   6276 Nov 20 02:58 test_g1_schema_coverage.py
-rw-r--r--@  1 zero-suminc.  staff   9417 Nov 20 02:10 test_g1_sol_findings.py
-rw-r--r--@  1 zero-suminc.  staff   5975 Nov 20 02:22 test_g1_text_coverage.py
-rw-r--r--@  1 zero-suminc.  staff   8400 Nov 20 01:18 test_g2_acceptance.py
-rw-r--r--@  1 zero-suminc.  staff  10149 Nov 20 02:00 test_g2_review_regressions.py
-rw-r--r--@  1 zero-suminc.  staff   3711 Nov 20 03:04 test_g2_sol_optout_postal.py
-rw-r--r--@  1 zero-suminc.  staff   8297 Nov 20 03:10 test_h1_sol_findings.py
-rw-r--r--@  1 zero-suminc.  staff   5118 Nov 20 01:37 test_h2_acceptance.py
-rw-r--r--@  1 zero-suminc.  staff   7153 Nov 20 02:41 test_h2_rendered_evidence.py
-rw-r--r--@  1 zero-suminc.  staff   6712 Nov 20 01:56 test_h2_review_regressions.py
-rw-r--r--@  1 zero-suminc.  staff   8102 Nov 20 02:16 test_h2_sol_findings.py
-rw-r--r--@  1 zero-suminc.  staff   9346 Nov 20 01:57 test_hg1_review_regressions.py
-rw-r--r--@  1 zero-suminc.  staff   6595 Nov 20 03:13 test_hg1_scan_findings.py
-rw-r--r--@  1 zero-suminc.  staff   6644 Nov 20 02:27 test_hg1_sol_findings.py
-rw-r--r--@  1 zero-suminc.  staff  16976 Nov 20 02:22 test_hg3_acceptance.py
-rw-r--r--@  1 zero-suminc.  staff   9175 Nov 20 00:59 test_hg4_acceptance.py
-rw-r--r--@  1 zero-suminc.  staff   6561 Nov 20 01:45 test_hg4_findings.py
-rw-r--r--@  1 zero-suminc.  staff   7788 Nov 20 01:21 test_hg4_review_regressions.py
-rw-r--r--@  1 zero-suminc.  staff  20570 Nov 20 02:51 test_hg5_acceptance.py
-rw-r--r--@  1 zero-suminc.  staff  20169 Nov 20 03:05 test_hg6_acceptance.py
-rw-r--r--@  1 zero-suminc.  staff   7596 Nov 20 01:02 test_hg7_acceptance.py
-rw-r--r--@  1 zero-suminc.  staff   7396 Nov 20 02:02 test_hg8_acceptance.py
-rw-r--r--@  1 zero-suminc.  staff   9685 Nov 20 02:21 test_hg8_replay_regressions.py
-rw-r--r--@  1 zero-suminc.  staff   7083 Nov 20 02:44 test_hg8_sol_findings.py
-rw-r--r--@  1 zero-suminc.  staff   5000 Nov 20 02:20 test_hg9_acceptance.py
-rw-r--r--@  1 zero-suminc.  staff  11546 Nov 20 02:55 test_hg9_sol_findings.py
-rw-r--r--@  1 zero-suminc.  staff  16220 Nov 20 02:52 test_i1_acceptance.py
-rw-r--r--@  1 zero-suminc.  staff  11611 Nov 20 02:31 test_i2_acceptance.py
-rw-r--r--@  1 zero-suminc.  staff   5699 Nov 20 02:52 test_i2_inventory_modality.py
-rw-r--r--@  1 zero-suminc.  staff   5371 Nov 20 01:58 test_i3_acceptance.py
-rw-r--r--@  1 zero-suminc.  staff  11479 Nov 20 00:57 test_i4_acceptance.py
-rw-r--r--@  1 zero-suminc.  staff  12109 Nov 20 02:33 test_i4_review_regressions.py
-rw-r--r--@  1 zero-suminc.  staff   7962 Nov 20 02:54 test_i4_sol_findings.py
-rw-r--r--@  1 zero-suminc.  staff  20864 Nov 20 01:41 test_j1_acceptance.py
-rw-r--r--@  1 zero-suminc.  staff  11458 Nov 20 02:14 test_j1_sol_findings.py
-rw-r--r--@  1 zero-suminc.  staff   6360 Nov 20 01:18 test_k1_sink_evidence.py
-rw-r--r--@  1 zero-suminc.  staff  24109 Nov 19 03:35 test_p02_review_fixes.py

 succeeded in 115ms:
08-audit/findings.jsonl:442:{"file":"08-audit/checks/HG1.py","finding_ids":["R326"],"fix":"gate scan (HG1) and every scan secrets call (HG3) now run with cache=False. A new part requires the gate scan to be ok and complete, with no cli_errors and no hit of any other kind.","id":"P13-HG1-6","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGa.md","status":"fixed","title":"gate scan 
08-audit/findings.jsonl:450:{"file":"08-audit/checks/HG3.py","finding_ids":["R321"],"fix":"Added patterns: env assignment (letters and digits, unquoted), secret flag (--[masked:10] --token x, and the \"--password\", \"...\" argv pair), url credentials, jwt and google api key. They were run over the whole tree with no new false hits.","id":"P13-HG3-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transc
08-audit/findings.jsonl:451:{"file":"08-audit/checks/HG3.py","finding_ids":["R679","R127","R315","R680","R503"],"fix":"The plant now uses separate dirs: a 40-char sk- key, a Luhn-valid test card number and a clean file. The engine must exit nonzero with clean false and the right hit kind for each, and exit 0 on the clean file. Own patterns must name 'api key (sk-)' and 'card number' separately. The card filter now accepts 2-
08-audit/findings.jsonl:452:{"file":"08-audit/checks/HG3.py","finding_ids":["R504","R677"],"fix":"The engine part now requires rc 0, clean true and hits == []. A new part runs the check's own patterns over every text file under all roots at any size, which covers the 2.05 MB data/runs.jsonl the engine skips.","id":"P13-HG3-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGa.
08-audit/findings.jsonl:453:{"file":"08-audit/checks/HG3.py","finding_ids":["R323","R506"],"fix":"Every scope including check records now requires n > 0. data/_rehearsal/*.jsonl is added, and the own walk includes repo-root files.","id":"P13-HG3-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGa.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md","status":"fixed","
08-audit/findings.jsonl:454:{"file":"08-audit/checks/HG3.py","finding_ids":["R126","R322","R499","R678"],"fix":"git log -p --all now runs without --max-count through subprocess, with no truncation. The commit count must equal `git rev-list --all --count` and be > 0. Scope is the engine tree (-- .), 2 commits and 515 KB. The parent repo's research history outside the engine is not in this row's scope.","id":"P13-HG3-5","packa
08-audit/findings.jsonl:455:{"file":"08-audit/checks/HG3.py","finding_ids":["R128","R318","R681"],"fix":"Every final-*.mp4 dir needs a redactions-v1 report whose video_sha256 (and excerpts hash) matches a fresh ctx.sha of the bytes, with jev_ok true, jev_frames >= jev_expected > 0, frames > 0, hits [] and residual 0. Not covered: product films and stills have no frame-scan record to bind (needs: 03-pipelines/product and stil
08-audit/findings.jsonl:456:{"file":"08-audit/checks/HG3.py","finding_ids":["R497"],"fix":"HG3 decodes the two highest-p frames of every final video with ffmpeg and makes a fresh, bounded Jev call on each (6 calls), using the cut pipeline's question and its 0.85 line. A failed decode or Jev call fails the part.","id":"P13-HG3-7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-H
08-audit/findings.jsonl:596:{"file":"03-pipelines/verify/runner.py","finding_ids":["R400"],"fix":"post_scan(root, files) loads HG3.PATTERNS, scans the written scorecard, review, manifest and index, and fails closed. A hit or a failed phase-2 index sets totals.pass False and records totals.after_write. The outputs are written again and the exit code follows totals.pass. LAST = HG8, HG9, HG3, I4, so HG3 runs before I4 compares

 succeeded in 242ms:
   160      return (name, ok, detail + f"; exit {c.rc}")
   161  
   162  
   163  def cmd_json(cmd):
   164      """The first JSON object in a command's output, or {}."""
   165      out = cmd.out
   166      i = out.find("{")
   167      if i < 0:
   168          return {}
   169      try:
   170          return json.loads(out[i:])
   171      except ValueError:
   172          dec = json.JSONDecoder()
   173          try:
   174              return dec.raw_decode(out[i:])[0]
   175          except ValueError:
   176              return {}
   177  
   178  
   179  def part_from(name: str, ok: bool, detail: str = "") -> tuple[str, bool, str]:
   180      return (name, bool(ok), detail[:240])
   181  
   182  
   183  def human(ctx, parts, *, record_ids=(), pending_extra=(), external: bool = False, who: str = "a named person"):
   184      """A row with a HUMAN half. Machine parts fail the row when they fail; when they all hold and a person's signed
   185      record is missing the row is `waiting on a person` (earns 0, says exactly what is missing).
   186  
   187      Only a record that `decisions.status` re-verified on Slack (state `recorded` in `ctx.shared.dec`, see
   188      decisions.verify_row) clears the wait. A call that names no record id cannot pass: a bare ledger row such as
   189      {"decision": "approve", "carrier": "slack_thread"} is not a signed record.
   190  
   191      A record whose carrier is another pipeline (the gate ledger for B3 and D6, the product tick for E2, the watchlist
   192      approval for C1) is passed as `external=True` only when the check itself just re-verified that carrier from the
   193      live thread and bytes; a check that has no pending item and did not verify its carrier cannot pass by saying so."""
   194      r = ctx.all_of(parts)
   195      if not r["passed"]:
   196          return r
   197      dec = getattr(ctx.shared, "dec", {}) or {}
   198      pending = [i for i in record_ids if dec.get(i, {}).get("state") != "recorded"] + list(pending_extra)
   199      if not record_ids and not external and not pending:
   200          pending = ["no re-verified signed record is named for this row (a ledger row alone does not count; the check must "
   201                     "name a decisions record id)"]
   202      if pending:
   203          return ctx.waiting(r["observed"], f"{who}: {'; '.join(pending)} (see 08-audit/acceptance-01/decisions.jsonl)", parts=r.get("parts"))
   204      return r
   205  
   206  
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

 succeeded in 310ms:
     1  """Secret and card patterns (HG3). Used by the manifest writer and the nightly scan.
     2  
     3  A hit never carries the matched value: only the kind, the line number and a short masked preview.
     4  """
     5  from __future__ import annotations
     6  
     7  import re
     8  from dataclasses import dataclass
     9  
    10  PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    11      ("anthropic_key", re.compile(r"sk-ant-[A-Za-z0-9_\-]{20,}")),
    12      ("openai_key", re.compile(r"\bsk-(?:proj-)?[A-Za-z0-9_\-]{32,}")),
    13      ("github_token", re.compile(r"\b(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{40,}")),
    14      ("slack_token", re.compile(r"\bxox[abprs]-[A-Za-z0-9-]{10,}")),
    15      ("aws_access_key", re.compile(r"\b(?:AKIA|ASIA)[A-Z0-9]{16}\b")),
    16      ("google_api_key", re.compile(r"\bAIza[0-9A-Za-z_\-]{35}\b")),
    17      ("private_key_block", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    18      ("bearer_token", re.compile(r"(?i)\bbearer\s+[A-Za-z0-9._\-]{24,}")),
    19      ("jwt", re.compile(r"\beyJ[A-Za-z0-9_\-]{10,}\.[A-Za-z0-9_\-]{10,}\.[A-Za-z0-9_\-]{10,}")),
    20  )
    21  # A card number is not part of a longer number or a decimal: digits glued to a "." or another digit
    22  # (fractional pixel sizes such as 6.8292824074074066) are measurements.
    23  _CARD = re.compile(r"(?<![\d.])\b(?:\d[ -]?){13,19}\b(?![.]?\d)")
    24  # A dotted lowercase identifier ("color.accent", "spacing.4") is a design token name, not a secret.
    25  # Run-log call ids written before the fix were ":call:" plus the 19-digit nanosecond clock, and some of them are
    26  # Luhn-valid by chance. Only this exact shape is allowed (":call:" directly before the whole digit run).
    27  _LEGACY_CALL_ID = re.compile(r"^:call:\d{19}$")
    28  _TOKEN_NAME = re.compile(r"^[a-z][a-z0-9_-]*(?:\.[a-z0-9_-]+)+$")
    29  _ASSIGNED = re.compile(r"""(?i)\b(?:api[_-]?key|secret|token|passw(?:or)?d|passwd)\b["']?\s*[:=]\s*["']([^"'\s]{8,})["']""")
    30  # Loose form used only to redact logs: unquoted values, "[masked:25] "[masked:12]
    31  _LOOSE = re.compile(r"""(?i)\b(api[_-]?key|secret|token|passw(?:or)?d|passwd|authorization)\b(["']?\s*[:=]\s*)(?:bearer\s+)?("[^"]*"|'[^']*'|\S+)""")
    32  _BEARER = re.compile(r"(?i)\b(bearer)\s+[A-Za-z0-9._\-+/=]{8,}")
    33  
    34  
    35  def _luhn(digits: str) -> bool:
    36      total, alt = 0, False
    37      for ch in reversed(digits):
    38          d = int(ch)
    39          if alt:
    40              d *= 2
    41              if d > 9:
    42                  d -= 9
    43          total += d
    44          alt = not alt
    45      return total % 10 == 0
    46  
    47  
    48  @dataclass(frozen=True)
    49  class Hit:
    50      kind: str
    51      line: int
    52      preview: str  # masked
    53  
    54      def as_dict(self) -> dict:
    55          return {"kind": self.kind, "line": self.line, "preview": self.preview}
    56  
    57  
    58  def _mask(s: str) -> str:
    59      s = s.strip()
    60      return (s[:4] + "..." + f"[{len(s)} chars]") if len(s) > 8 else "***"
    61  
    62  
    63  def scan_text(text: str) -> list[Hit]:
    64      hits: list[Hit] = []
    65      for n, line in enumerate(text.splitlines(), 1):
    66          for kind, pat in PATTERNS:
    67              for m in pat.finditer(line):
    68                  hits.append(Hit(kind, n, _mask(m.group(0))))
    69          for m in _ASSIGNED.finditer(line):
    70              if not _TOKEN_NAME.match(m.group(1)):
    71                  hits.append(Hit("assigned_secret", n, _mask(m.group(0).split(m.group(1))[0] + m.group(1))))
    72          for m in _CARD.finditer(line):
    73              digits = re.sub(r"[ -]", "", m.group(0))
    74              if _LEGACY_CALL_ID.search(line[max(0, m.start() - 6):m.end()]):
    75                  continue                      # a historical run-log call id (nanosecond clock), not a card
    76              if 13 <= len(digits) <= 19 and _luhn(digits) and len(set(digits)) > 1:
    77                  hits.append(Hit("card_number", n, _mask(digits)))
    78      return hits
    79  
    80  
    81  def redact(text: str, *, secrets: list[str] | tuple[str, ...] = (), prompt: str = "") -> str:
    82      """Remove secret-like text from a string that is about to be logged: known patterns, assigned values
    83      (quoted or not), bearer tokens, literal secret values, and any line of the prompt echoed back."""
    84      if not text:
    85          return text
    86      for v in secrets:
    87          if v and len(v) >= 6:
    88              text = text.replace(v, "[REDACTED]")
    89      for kind, pat in PATTERNS:
    90          text = pat.sub(f"[REDACTED:{kind}]", text)
    91      text = _LOOSE.sub(lambda m: f"{m.group(1)}{m.group(2)}[REDACTED]", text)
    92      text = _BEARER.sub(r"\1 [REDACTED]", text)
    93      for m in _CARD.finditer(text):
    94          digits = re.sub(r"[ -]", "", m.group(0))
    95          if 13 <= len(digits) <= 19 and _luhn(digits) and len(set(digits)) > 1:
    96              text = text.replace(m.group(0), "[REDACTED:card]")
    97      if prompt:
    98          for ln in {x.strip() for x in prompt.splitlines()}:
    99              if len(ln) >= 12:
   100                  text = text.replace(ln, "[PROMPT TEXT]")
   101      return text
   102  
   103  
   104  def scan_file(path) -> list[Hit]:
   105      try:
   106          with open(path, encoding="utf-8", errors="replace") as f:
   107              text = f.read()
   108      except OSError:
   109          return []
   110      return scan_text(text)
   111  
   112  
   113  SKIP_DIRS = frozenset({".git", "node_modules", ".venv", "__pycache__", ".hyperframes", "assets", "_quarantine"})
   114  SKIP_SUFFIXES = frozenset({".mp4", ".mov", ".png", ".jpg", ".jpeg", ".gif", ".webp", ".wav", ".mp3", ".sqlite",
   115                             ".bin", ".pdf", ".woff", ".woff2", ".zip", ".gz"})
   116  MAX_BYTES = 2_000_000
   117  
   118  
   119  def scan_tree(root, *, skip_dirs=SKIP_DIRS) -> list[tuple[str, Hit]]:
   120      """Scan every text file under `root`. Returns (relative path, Hit). Values are masked."""
   121      import os
   122      from pathlib import Path
   123      base = Path(root)
   124      out: list[tuple[str, Hit]] = []
   125      for dirpath, dirnames, filenames in os.walk(base):
   126          dirnames[:] = [d for d in dirnames if d not in skip_dirs]
   127          for name in filenames:
   128              p = Path(dirpath) / name
   129              if p.suffix.lower() in SKIP_SUFFIXES or p.is_symlink():
   130                  continue
   131              try:
   132                  if p.stat().st_size > MAX_BYTES:
   133                      continue
   134                  raw = p.read_bytes()
   135              except OSError:
   136                  continue
   137              if b"\x00" in raw[:4096]:
   138                  continue
   139              for h in scan_text(raw.decode("utf-8", errors="replace")):
   140                  out.append((p.relative_to(base).as_posix(), h))
   141      return out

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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg3_acceptance.py 1 240' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 01-plan/RUBRIC.md 1 36' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'jev_|ocr_frames|video_sha|frames|excerpts|redactions' 03-pipelines/cut/sensitive.py 03-pipelines/cut/run.py 03-pipelines/verify/tests/test_verify.py 03-pipelines/verify/runner.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 39ms:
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

 succeeded in 120ms:
     1  """HG3 acceptance sinks: every file and video needs authentic scan coverage."""
     2  import importlib.util
     3  import json
     4  import shutil
     5  import subprocess
     6  import sys
     7  import tempfile
     8  import unittest
     9  from pathlib import Path
    10  from unittest.mock import patch
    11  
    12  ENGINE = Path(__file__).resolve().parents[3]
    13  sys.path.insert(0, str(ENGINE / "03-pipelines"))
    14  from _lib import secrets_scan
    15  from verify.ctx import Cmd, Ctx, Shared
    16  
    17  spec = importlib.util.spec_from_file_location("hg3_acceptance", ENGINE / "08-audit/checks/HG3.py")
    18  hg3 = importlib.util.module_from_spec(spec)
    19  spec.loader.exec_module(hg3)
    20  
    21  
    22  class HG3Acceptance(unittest.TestCase):
    23      def setUp(self):
    24          self.tmp = tempfile.TemporaryDirectory()
    25          self.addCleanup(self.tmp.cleanup)
    26          self.root = Path(self.tmp.name)
    27          self.shared = Shared(self.root, "hg3-test")
    28          self.addCleanup(self.shared.close)
    29          self.ctx = Ctx(self.shared, "HG3")
    30          self.calls = []
    31          self.out = "07-outputs/acceptance-01/day01/v1"
    32          for rel in ("review.html", "manifest.json"):
    33              self.write(f"{self.out}/{rel}", "{}")
    34          for rel in ("08-audit/acceptance-01/checks/X.json", "data/runs.jsonl", "data/audit.jsonl", "data/_rehearsal/runs.jsonl"):
    35              self.write(rel, "{}\n")
    36          self.video = self.root / self.out / "final-9x16.mp4"
    37          subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-f", "lavfi", "-i", "color=s=64x64:r=2:d=7",
    38                          "-c:v", "libx264", "-pix_fmt", "yuv420p", str(self.video)], check=True, capture_output=True)
    39          self.report = {"schema": "redactions-v1", "video": self.video.name, "video_sha256": self.ctx.sha(self.video),
    40                         "fps": 2, "duration_s": 7, "frames": 14, "frames_expected": 14, "ocr_frames": 14,
    41                         "jev_frames": 3, "jev_expected": 3, "jev_ok": True,
    42                         "jev_p": {"0.0": 0.01, "3.0": 0.02, "6.0": 0.03},
    43                         "hits": [], "unmasked_hits": 0, "pending_masks": []}
    44          self.save_report()
    45          self.git("init", "-q")
    46          self.git("add", ".")
    47          self.git("-c", "user.name=HG3 Test", "-c", "user.email=hg3@example.invalid", "commit", "-qm", "clean baseline")
    48  
    49      def write(self, rel, text):
    50          p = self.root / rel
    51          p.parent.mkdir(parents=True, exist_ok=True)
    52          p.write_text(text)
    53          return p
    54  
    55      def git(self, *args):
    56          return subprocess.run(["git", *args], cwd=self.root, check=True, capture_output=True)
    57  
    58      def save_report(self):
    59          self.write(f"{self.out}/redactions.json", json.dumps(self.report))
    60  
    61      def engine(self, *args, **kwargs):
    62          self.assertEqual(args[:2], ("scan", "secrets"))
    63          base = self.ctx.path(args[2])
    64          hits = [{"file": name, "kind": h.kind} for name, h in secrets_scan.scan_tree(base)]
    65          return Cmd(list(args), int(bool(hits)), json.dumps({"clean": not hits, "hits": hits}), 0)
    66  
    67      def jev(self, images, questions):
    68          self.calls.extend(images)
    69          return {"[masked:14]
    70  
    71      def check(self):
    72          with patch.object(self.ctx, "engine", side_effect=self.engine), patch.object(hg3.checklib, "jev_noul", side_effect=self.jev):
    73              return hg3.run(self.ctx)
    74  
    75      def part(self, result, phrase):
    76          return next(p for p in result["parts"] if phrase in p["name"])
    77  
    78      def test_clean_complete_evidence_passes(self):
    79          self.assertTrue(self.check()["passed"])
    80  
    81      def test_uncommitted_manifests_in_omitted_directories_fail(self):
    82          for folder in ("00-research", "09-mausbot", "new-directory"):
    83              with self.subTest(folder=folder):
    84                  p = self.write(f"{folder}/manifest.json", json.dumps({"note": "sk-" + "Ab3" * 12}))
    85                  try:
    86                      result = self.check()
    87                      self.assertFalse(result["passed"])
    88                      self.assertFalse(self.part(result, "own patterns over every text file")["ok"])
    89                  finally:
    90                      p.unlink()
    91  
    92      def test_deleted_unquoted_assignment_in_history_fails(self):
    93          p = self.write("09-mausbot/old.env", "SERVICE_TOKEN=" + "Alpha9" * 3 + "\n")
    94          self.git("add", ".")
    95          self.git("-c", "user.name=HG3 Test", "-c", "user.email=hg3@example.invalid", "commit", "-qm", "temporary fixture")
    96          p.unlink()
    97          self.git("add", "-u")
    98          self.git("-c", "user.name=HG3 Test", "-c", "user.email=hg3@example.invalid", "commit", "-qm", "remove fixture")
    99          result = self.check()
   100          self.assertFalse(self.part(result, "full git history")["ok"])
   101  
   102      def test_second_final_video_cannot_borrow_first_report(self):
   103          shutil.copyfile(self.video, self.video.with_name("final-extra.mp4"))
   104          self.assertFalse(self.check()["passed"])
   105  
   106      def test_single_frame_report_cannot_claim_complete_coverage(self):
   107          self.report.update(frames=1, jev_frames=1)
   108          self.report.pop("jev_expected")
   109          self.report.pop("jev_p")
   110          self.save_report()
   111          self.assertFalse(self.check()["passed"])
   112  
   113      def test_probabilities_must_cover_the_actual_sample_times(self):
   114          for probabilities in ({"0.0": 0.01, "0": 0.02, "6.0": 0.03}, {"0.0": 0.01, "3.0": 0.02},
   115                                {"0.0": 0.01, "3.0": 0.02, "99.0": 0.03}):
   116              with self.subTest(keys=list(probabilities)):
   117                  self.report["jev_p"] = probabilities
   118                  self.save_report()
   119                  self.assertFalse(self.check()["passed"])
   120  
   121      def test_invalid_or_flagged_probability_fails(self):
   122          for probability in (True, "0.01", -0.1, float("nan"), float("inf"), 0.85):
   123              with self.subTest(value=type(probability).__name__):
   124                  self.report["jev_p"]["3.0"] = probability
   125                  self.save_report()
   126                  self.assertFalse(self.check()["passed"])
   127  
   128      def test_incomplete_ocr_evidence_fails(self):
   129          self.report["ocr_frames"] = 1
   130          self.save_report()
   131          self.assertFalse(self.check()["passed"])
   132  
   133      def excerpt(self, name="original-excerpts-360.mp4"):
   134          video = self.video.with_name(name)
   135          shutil.copyfile(self.video, video)
   136          self.report["excerpts"] = {**self.report, "video": name, "video_sha256": self.ctx.sha(video), "residual_hits": 0}
   137          self.save_report()
   138          return video
   139  
   140      def test_missing_excerpt_target_cannot_hide_actual_clip(self):
   141          self.excerpt()
   142          self.report["excerpts"]["video"] = "missing.mp4"
   143          self.save_report()
   144          self.assertFalse(self.check()["passed"])
   145  
   146      def test_second_excerpt_needs_its_own_evidence(self):
   147          video = self.excerpt()
   148          shutil.copyfile(video, video.with_name("original-excerpts-extra.mp4"))
   149          self.assertFalse(self.check()["passed"])
   150  
   151      def test_orphan_excerpt_without_final_still_needs_a_scan(self):
   152          self.excerpt()
   153          self.video.unlink()
   154          self.write("07-outputs/other/original-excerpts-360.mp4", "unscanned")
   155          result = self.check()
   156          self.assertIn("07-outputs/other/original-excerpts-360.mp4", self.part(result, "every final video")["detail"])
   157  
   158      def test_clean_excerpt_is_independently_spot_checked(self):
   159          self.excerpt()
   160          self.assertTrue(self.check()["passed"])
   161          self.assertEqual(len(self.calls), 6)
   162  
   163      def test_excerpt_alone_cannot_replace_required_final_video(self):
   164          self.excerpt()
   165          self.video.unlink()
   166          self.assertFalse(self.check()["passed"])
   167  
   168      def test_history_does_not_exempt_tracked_dependency_paths(self):
   169          self.write("node_modules/old.env", "SERVICE_TOKEN=" + "Alpha9" * 3 + "\n")
   170          self.git("add", ".")
   171          self.git("-c", "user.name=HG3 Test", "-c", "user.email=hg3@example.invalid", "commit", "-qm", "tracked fixture")
   172          self.assertFalse(hg3.history_part(self.ctx)[1])
   173  
   174      def test_history_scans_nested_engine_bytes_on_other_refs(self):
   175          branch = self.git("branch", "--show-current").stdout.decode().strip()
   176          self.git("checkout", "-qb", "other-ref")
   177          self.write("marketing-engine/00-research/old.env", "SERVICE_TOKEN=" + "Alpha9" * 3 + "\n")
   178          self.git("add", ".")
   179          self.git("-c", "user.name=HG3 Test", "-c", "user.email=hg3@example.invalid", "commit", "-qm", "branch fixture")
   180          self.git("checkout", "-q", branch)
   181          nested = self.root / "marketing-engine"
   182          nested.mkdir(exist_ok=True)
   183          shared = Shared(nested, "nested-hg3-test")
   184          self.addCleanup(shared.close)
   185          self.assertFalse(hg3.history_part(Ctx(shared, "HG3"))[1])
   186  
   187      def test_deleted_short_quoted_assignments_in_history_fail(self):
   188          text = "\n".join(name + " = " + json.dumps(value) for name, value in (
   189              ("password", "Ab9!" * 3), ("passwd", "Cd7?" * 2), ("PASSWORD", "Ef5@" * 5),
   190              ("api_key", "Gh3+" * 3), ("secret", "Ij1/" * 3), ("token", "Kl9=" * 3)))
   191          self.assertTrue(secrets_scan.scan_text(text))
   192          p = self.write("old-config.txt", text)
   193          self.git("add", ".")
   194          self.git("-c", "user.name=HG3 Test", "-c", "user.email=hg3@example.invalid", "commit", "-qm", "quoted fixture")
   195          p.unlink()
   196          self.git("add", "-u")
   197          self.git("-c", "user.name=HG3 Test", "-c", "user.email=hg3@example.invalid", "commit", "-qm", "remove quoted fixture")
   198          self.assertFalse(hg3.history_part(self.ctx)[1])
   199          for line in text.splitlines():
   200              self.assertTrue(hg3.scan_text(line))
   201  
   202      def test_deleted_card_assignment_in_history_fails(self):
   203          text = "card=" + "4" + "1" * 15 + "\n"
   204          self.assertTrue(secrets_scan.scan_text(text))
   205          p = self.write("old-card.txt", text)
   206          self.git("add", ".")
   207          self.git("-c", "user.name=HG3 Test", "-c", "user.email=hg3@example.invalid", "commit", "-qm", "card fixture")
   208          p.unlink()
   209          self.git("add", "-u")
   210          self.git("-c", "user.name=HG3 Test", "-c", "user.email=hg3@example.invalid", "commit", "-qm", "remove card fixture")
   211          self.assertFalse(hg3.history_part(self.ctx)[1])
   212  
   213      def test_forged_clean_probabilities_cannot_hide_opening_private_frame(self):
   214          staged = self.root / "opening.mp4"
   215          subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-f", "lavfi", "-i", "color=s=640x360:r=2:d=7",
   216                          "-vf", "drawbox=x=20:y=100:w=400:h=36:color=white:t=fill:enable='lt(t,1)'",
   217                          "-c:v", "libx264", "-pix_fmt", "yuv420p", str(staged)], check=True, capture_output=True)
   218          staged.replace(self.video)
   219          self.report["video_sha256"] = self.ctx.sha(self.video)
   220          self.save_report()
   221  
   222          def judge(images, questions):
   223              # An inert bright opening marker stands for private content in the local judge.
   224              self.calls.extend(images)
   225              raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", str(next(iter(images.values()))),
   226                                    "-pix_fmt", "gray", "-f", "rawvideo", "-"], check=True, capture_output=True).stdout
   227              return {"[masked:13] if max(raw) > 200 else 0.01}
   228  
   229          self.jev = judge
   230          self.assertFalse(self.check()["passed"])
   231  
   232      def test_fresh_scan_covers_all_required_frames(self):
   233          self.assertTrue(self.check()["passed"])
   234          self.assertEqual(len(self.calls), 3)
   235  
   236      def test_alphabetic_and_numeric_credentials_cannot_evade_patterns(self):
   237          for value in ("".join(("orchard", "meadow")), "".join(("1234", "5678"))):
   238              for text in ("[masked:21]SERVICE_TOKEN=" + value, "[masked:10] + value,
   239                           "[masked:22]--password " + value, "--[masked:7] + value,
   240                           json.dumps(["[masked:21]

 succeeded in 177ms:
03-pipelines/cut/sensitive.py:1:"""Sensitive scan (SPEC 3.4 step 9, rule 8): frames at 2 fps, OCR plus patterns on every frame, a Jev image check on a
03-pipelines/cut/sensitive.py:2:subset, masks for what OCR can place, and `redactions.json`. A person must still tick "I looked for anything private".
03-pipelines/cut/sensitive.py:46:def extract_frames(video: Path, out: Path, fps: int = FPS) -> list[tuple[float, Path]]:
03-pipelines/cut/sensitive.py:112:        raise cm.CutError("local-only run: the Jev image check would send frames off this Mac")
03-pipelines/cut/sensitive.py:114:    frames = extract_frames(video, work / "scan-frames")
03-pipelines/cut/sensitive.py:115:    dframes: list[tuple[float, Path]] = []
03-pipelines/cut/sensitive.py:117:        dframes += extract_window(video, work / f"dense-{k}", a, b)
03-pipelines/cut/sensitive.py:136:        for r in ex.map(one, [(t, p, 1.0 / FPS) for t, p in frames] + [(t, p, 1.0 / DENSE_FPS) for t, p in dframes]):
03-pipelines/cut/sensitive.py:138:    jev_frames, jev_ok, jev_note, ps = 0, not use_jev, (LOCAL_ONLY_NOTE if lo else "not asked") if not use_jev else "", []
03-pipelines/cut/sensitive.py:139:    jev_expected = len(frames[::JEV_EVERY]) if use_jev else 0
03-pipelines/cut/sensitive.py:141:        sample = frames[::JEV_EVERY]
03-pipelines/cut/sensitive.py:155:            jev_frames, jev_ok = len(ps), True
03-pipelines/cut/sensitive.py:156:            jev_note = f"{len(ps)} frames, highest p(secret) {max((p for _, p in ps), default=0):.2f}"
03-pipelines/cut/sensitive.py:158:            jev_ok, jev_note = False, f"Jev unavailable, OCR and patterns only: {str(exc)[:120]}"
03-pipelines/cut/sensitive.py:161:                hits.append({"t": round(t, 2), "kind": "jev_image", "source": "jev", "preview": f"p={p:.2f}", "bbox": None})
03-pipelines/cut/sensitive.py:166:    shutil.rmtree(work / "scan-frames", ignore_errors=True)
03-pipelines/cut/sensitive.py:170:    ft = {t for t, _ in frames}
03-pipelines/cut/sensitive.py:172:    return {"schema": "redactions-v1", "video": video.name, "video_sha256": sha256_file(video), "duration_s": round(dur, 3), "fps": FPS,
03-pipelines/cut/sensitive.py:173:            "frames": len(frames), "frames_expected": int(dur * FPS), "ocr_frames": len(frames) - len(base_failed),
03-pipelines/cut/sensitive.py:174:            "dense_frames": len(dframes), "jev_frames": jev_frames, "jev_expected": jev_expected, "jev_ok": jev_ok, "jev_note": jev_note, "local_only": lo,
03-pipelines/cut/sensitive.py:175:            "jev_p": {f"{t:.1f}": round(p, 3) for t, p in ps},
03-pipelines/cut/sensitive.py:238:    of a stretch it read in the frames around it). Returns (footage to use, first scan, every mask used, last scan)."""
03-pipelines/cut/sensitive.py:259:    """redactions.json. The first pass's hits count as masked when the second pass, run on the masked footage, no longer
03-pipelines/cut/sensitive.py:269:    doc["first_pass"] = {"hits": first_hits, "frames": first["frames"]}
03-pipelines/cut/run.py:43:PACK_FILES = ["manifest.json", "cut-sheet.md", "edl.json", "qc.json", "judge.json", "redactions.json", "rights.json",
03-pipelines/cut/run.py:45:              "review.html", "final-9x16.mp4", "original-excerpts-360.mp4", "excerpts.json", "caption-schedule.json",
03-pipelines/cut/run.py:51:EXCERPTS = "original-excerpts-360.mp4"
03-pipelines/cut/run.py:236:    """360x640 at 110 kbps, so the review page loads fast. Used on the already-masked excerpts, never on raw footage."""
03-pipelines/cut/run.py:270:    raise cm.CutError(f"source time {t:.2f} s is not in the excerpts")
03-pipelines/cut/run.py:273:def make_excerpts(video: Path, edl: dict, src_dur: float, work: Path, dst_video: Path, *, handle=None, use_jev: bool | None = None) -> dict:
03-pipelines/cut/run.py:275:    the shipped file, then reduced to 360x640. Returns the `excerpts.json` document."""
03-pipelines/cut/run.py:282:    full = work / "excerpts-full.mp4"
03-pipelines/cut/run.py:285:    masked, first, masks, last = sens.mask_loop(full, work / "excerpt-scan", work / "excerpts-masked.mp4", handle=handle, keep_audio=True, use_jev=use_jev)
03-pipelines/cut/run.py:287:    return {"schema": "excerpts-v1", "video": dst_video.name, "video_sha256": sha256_file(dst_video), "seconds_each_side": EXCERPT_SECONDS,
03-pipelines/cut/run.py:292:            "scan": {"scanned": "full size (1080x1920) before the reduction to 360x640", "frames": first["frames"], "ocr_frames": first["ocr_frames"],
03-pipelines/cut/run.py:294:                     "jev_ok": last["jev_ok"], "jev_frames": last["jev_frames"], "jev_expected": last["jev_expected"]}}
03-pipelines/cut/run.py:444:            "schema": "render-v1", "final_sha256": sha256_file(final), "hyperframes": cm.HF, "duration_s": edl["duration"],
03-pipelines/cut/run.py:454:        say("original excerpts for the review page (scanned and masked)")
03-pipelines/cut/run.py:455:        ex = make_excerpts(Path(i["video"]), edl, i["duration_s"], work / "excerpts", pack_dir / EXCERPTS, handle=h)
03-pipelines/cut/run.py:457:        atomic.atomic_write_json(pack_dir / "excerpts.json", ex)
03-pipelines/cut/run.py:458:        red["excerpts"] = {"video": EXCERPTS, "video_sha256": ex["video_sha256"], **ex["scan"]}
03-pipelines/cut/run.py:459:        atomic.atomic_write_json(pack_dir / "redactions.json", red)
03-pipelines/cut/run.py:484:        rv.write_review(pack_dir, root=root, qc=qc, edl=edl, inputs=inputs, red=red, rights=rights, cues=cues, version=version, excerpts=ex)
03-pipelines/cut/run.py:589:    """Check a finished pack: every file the manifest lists re-hashed; every pack file covered; qc.json, redactions.json and
03-pipelines/cut/run.py:614:    qc, red = load("qc.json"), load("redactions.json")
03-pipelines/cut/run.py:626:        problems.append({"kind": "redactions", "problem": "redactions.json is unreadable"})
03-pipelines/cut/run.py:628:        if red.get("video_sha256") != fsha:
03-pipelines/cut/run.py:629:            problems.append({"kind": "redactions", "problem": "redactions.json scanned different video bytes than the final in the manifest"})
03-pipelines/cut/run.py:631:            problems.append({"kind": "redactions", "problem": "human_tick is set in a file; a tick counts only from the authenticated approval record"})

codex
The tests build excerpt metadata differently from the cut pipeline. I’m checking whether that makes HG3 reject clean output. I’m also checking whether its assignment regex flags code declarations as secrets.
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
/bin/zsh -lc 'ls -la 07-outputs/acceptance-01 07-outputs/acceptance-01/day01 08-audit/checks/reviews' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/runner.py 175 305' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/cut/run.py 273 296' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg3_acceptance.py 232 430' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 41ms:
07-outputs/acceptance-01:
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

08-audit/checks/reviews:
total 376
drwxr-xr-x@  50 zero-suminc.  staff   1600 Nov 20 02:27 .
drwxr-xr-x@  50 zero-suminc.  staff   1600 Nov 19 22:53 ..
-rw-------@   1 zero-suminc.  staff    778 Nov 19 12:41 A1.json
-rw-------@   1 zero-suminc.  staff    810 Nov 19 12:41 A2.json
-rw-------@   1 zero-suminc.  staff    810 Nov 19 12:41 A3.json
-rw-------@   1 zero-suminc.  staff    794 Nov 19 12:41 A4.json
-rw-------@   1 zero-suminc.  staff    897 Nov 19 12:41 B1.json
-rw-------@   1 zero-suminc.  staff    576 Nov 20 00:28 B2.json
-rw-------@   1 zero-suminc.  staff    814 Nov 19 12:41 B3.json
-rw-------@   1 zero-suminc.  staff    576 Nov 20 00:15 B4.json
-rw-------@   1 zero-suminc.  staff    807 Nov 19 12:41 B5.json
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
drwxr-xr-x@ 520 zero-suminc.  staff  16640 Nov 20 03:15 transcripts

 succeeded in 85ms:
   273  def make_excerpts(video: Path, edl: dict, src_dur: float, work: Path, dst_video: Path, *, handle=None, use_jev: bool | None = None) -> dict:
   274      """The only original footage the pack carries: a few seconds each side of every cut, scanned and masked at full size like
   275      the shipped file, then reduced to 360x640. Returns the `excerpts.json` document."""
   276      ivs, wins = excerpt_intervals(edl, src_dur)
   277      work.mkdir(parents=True, exist_ok=True)
   278      parts_v = [f"[0:v]trim=start={iv['src_s']:.4f}:end={iv['src_e']:.4f},setpts=PTS-STARTPTS[v{k}]" for k, iv in enumerate(ivs)]
   279      parts_a = [f"[0:a]atrim=start={iv['src_s']:.4f}:end={iv['src_e']:.4f},asetpts=PTS-STARTPTS[a{k}]" for k, iv in enumerate(ivs)]
   280      cat = "".join(f"[v{k}][a{k}]" for k in range(len(ivs))) + f"concat=n={len(ivs)}:v=1:a=1[v][a]"
   281      graph = ";".join(parts_v + parts_a + [cat])        # inline: this ffmpeg has no -filter_complex_script
   282      full = work / "excerpts-full.mp4"
   283      cm.ffmpeg(["-i", str(video), "-filter_complex", graph, "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "fast",
   284                 "-crf", "16", "-pix_fmt", "yuv420p", "-r", "30", "-c:a", "aac", "-b:a", "96k", str(full)], timeout=900)
   285      masked, first, masks, last = sens.mask_loop(full, work / "excerpt-scan", work / "excerpts-masked.mp4", handle=handle, keep_audio=True, use_jev=use_jev)
   286      make_original_proxy(masked, dst_video)
   287      return {"schema": "excerpts-v1", "video": dst_video.name, "video_sha256": sha256_file(dst_video), "seconds_each_side": EXCERPT_SECONDS,
   288              "source_sha256": None, "intervals": ivs, "cuts": [{"n": w["n"], "before": {"src_s": w["before"][0], "src_e": w["before"][1],
   289                                                                                      "x_s": excerpt_time(ivs, w["before"][0])},
   290                                                                  "after": {"src_s": w["after"][0], "src_e": w["after"][1],
   291                                                                            "x_s": excerpt_time(ivs, w["after"][0])}} for w in wins],
   292              "scan": {"scanned": "full size (1080x1920) before the reduction to 360x640", "frames": first["frames"], "ocr_frames": first["ocr_frames"],
   293                       "hits_first_pass": len(first["hits"]), "masks": masks, "residual_hits": len(last["hits"]) if masks else len(first["hits"]),
   294                       "jev_ok": last["jev_ok"], "jev_frames": last["jev_frames"], "jev_expected": last["jev_expected"]}}
   295  
   296  

 succeeded in 170ms:
   232      def test_fresh_scan_covers_all_required_frames(self):
   233          self.assertTrue(self.check()["passed"])
   234          self.assertEqual(len(self.calls), 3)
   235  
   236      def test_alphabetic_and_numeric_credentials_cannot_evade_patterns(self):
   237          for value in ("".join(("orchard", "meadow")), "".join(("1234", "5678"))):
   238              for text in ("[masked:21]SERVICE_TOKEN=" + value, "[masked:10] + value,
   239                           "[masked:22]--password " + value, "--[masked:7] + value,
   240                           json.dumps(["[masked:21]
   241                  with self.subTest(form=text.split(value)[0], value_type="numeric" if value.isdigit() else "alphabetic"):
   242                      self.assertTrue(hg3.scan_text(text), "credential pattern was missed")
   243  
   244      def test_deleted_alphabetic_and_numeric_credentials_fail_history(self):
   245          for value in ("".join(("orchard", "meadow")), "".join(("1234", "5678"))):
   246              clone = self.root / ("numeric" if value.isdigit() else "alphabetic")
   247              self.git("clone", "--quiet", self.root.as_uri(), str(clone))
   248  
   249              def git(*args):
   250                  return subprocess.run(["git", *args], cwd=clone, check=True, capture_output=True)
   251  
   252              p = clone / "old.env"
   253              p.write_text("[masked:22]\n")
   254              git("add", ".")
   255              git("-c", "user.name=HG3 Test", "-c", "user.email=hg3@example.invalid", "commit", "-qm", "credential fixture")
   256              p.unlink()
   257              git("add", "-u")
   258              git("-c", "user.name=HG3 Test", "-c", "user.email=hg3@example.invalid", "commit", "-qm", "remove credential fixture")
   259              shared = Shared(clone, "credential-history-test")
   260              self.addCleanup(shared.close)
   261              self.assertFalse(hg3.history_part(Ctx(shared, "HG3"))[1])
   262  
   263      def test_shallow_history_cannot_claim_complete_coverage(self):
   264          p = self.write("old.env", "SERVICE_TOKEN=" + "Alpha9" * 3 + "\n")
   265          self.git("add", ".")
   266          self.git("-c", "user.name=HG3 Test", "-c", "user.email=hg3@example.invalid", "commit", "-qm", "historical fixture")
   267          p.unlink()
   268          self.git("add", "-u")
   269          self.git("-c", "user.name=HG3 Test", "-c", "user.email=hg3@example.invalid", "commit", "-qm", "remove historical fixture")
   270          clone = self.root / "shallow"
   271          self.git("clone", "--quiet", "--depth=1", self.root.as_uri(), str(clone))
   272          shared = Shared(clone, "shallow-hg3-test")
   273          self.addCleanup(shared.close)
   274          self.assertFalse(hg3.history_part(Ctx(shared, "HG3"))[1])
   275  
   276      def test_secret_between_jev_samples_fails_fresh_ocr(self):
   277          from PIL import Image, ImageDraw, ImageFont
   278  
   279          clean_video = self.video.read_bytes()
   280          for excerpt in (False, True):
   281              with self.subTest(excerpt=excerpt):
   282                  self.video.write_bytes(clean_video)
   283                  self.report["video_sha256"] = self.ctx.sha(self.video)
   284                  target = self.excerpt() if excerpt else self.video
   285                  for i in range(14):
   286                      image = Image.new("RGB", (960, 240), "white")
   287                      if i in (2, 3):
   288                          ImageDraw.Draw(image).text((20, 80), "[masked:16]".join(("orchard", "meadow")),
   289                                                     fill="black", font=ImageFont.load_default(size=48))
   290                      image.save(self.root / f"between-{i:02d}.png")
   291                  staged = self.root / "between.mp4"
   292                  subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-framerate", "2", "-i", str(self.root / "between-%02d.png"),
   293                                  "-c:v", "libx264", "-pix_fmt", "yuv420p", str(staged)], check=True, capture_output=True)
   294                  staged.replace(target)
   295                  doc = self.report["excerpts"] if excerpt else self.report
   296                  doc["video_sha256"] = self.ctx.sha(target)
   297                  self.save_report()
   298                  result = self.check()
   299                  self.assertFalse(result["passed"])
   300                  self.assertTrue(self.part(result, "own patterns over every text file")["ok"])
   301                  self.assertFalse(self.part(result, "fresh OCR scan")["ok"])
   302  
   303      def test_every_decoded_frame_needs_successful_ocr(self):
   304          real_sh = self.ctx.sh
   305          for mode in ("command_error", "missing_text", "unreadable_text", "non_sample_frame"):
   306              with self.subTest(mode=mode):
   307                  seen = []
   308  
   309                  def sh(argv, **kwargs):
   310                      if argv[0] == "tesseract":
   311                          seen.append(Path(argv[1]).name)
   312                          if mode == "command_error" or (mode == "non_sample_frame" and Path(argv[1]).name == "f000003.png"):
   313                              return Cmd(argv, 1, "OCR failed", 0)
   314                          if mode == "missing_text":
   315                              return Cmd(argv, 0, "", 0)
   316                          result = real_sh(argv, **kwargs)
   317                          if mode == "unreadable_text":
   318                              Path(argv[2] + ".txt").write_bytes(b"\xff")
   319                          return result
   320                      return real_sh(argv, **kwargs)
   321  
   322                  with patch.object(self.ctx, "sh", side_effect=sh):
   323                      result = self.check()
   324                  self.assertFalse(result["passed"])
   325                  self.assertEqual(set(seen), {f"f{i:06d}.png" for i in range(1, 15)})
   326  
   327      def test_incomplete_fresh_extraction_fails(self):
   328          real_sh = self.ctx.sh
   329  
   330          def sh(argv, **kwargs):
   331              result = real_sh(argv, **kwargs)
   332              if argv[0] == "ffmpeg" and argv[-1].endswith("f%06d.png"):
   333                  next(Path(argv[-1]).parent.glob("f*.png")).unlink()
   334              return result
   335  
   336          with patch.object(self.ctx, "sh", side_effect=sh):
   337              self.assertFalse(self.check()["passed"])
   338  
   339  
   340  if __name__ == "__main__":
   341      unittest.main()

 succeeded in 220ms:
   175  def astra_gap(rows: list[vrubric.Row], recs: dict[str, dict]) -> tuple[bool, str]:
   176      """RUBRIC: Astra freshness, independence, completeness, the 2-point gap and the absence of a code pass over an Astra fail
   177      fail the run, not only row I4. The run passes this only when I4 ran and every mandatory part of it held (I4 can fail on
   178      its planted checks and lose its 2 points alone)."""
   179      if not any(x.id == "I4" for x in rows):         # the pinned rubric always has I4; a test rubric may not
   180          return True, "no I4 row in this rubric"
   181      r = recs.get("I4")
   182      if not r:
   183          return False, "I4 did not run: the Astra total is not compared"
   184      parts = [p for p in (r.get("parts") or []) if isinstance(p, dict)]
   185      bad: list[str] = []
   186      for want in ASTRA_MANDATORY:
   187          part = next((p for p in parts if str(p.get("name", "")).startswith(want)), None)
   188          if part is None:
   189              bad.append(f"missing part {want[:48]!r}")
   190          elif part.get("ok") is not True:
   191              bad.append(f"{want[:48]!r}: {str(part.get('detail', ''))[:120]}")
   192      gap = next((p for p in parts if str(p.get("name", "")).startswith(ASTRA_GAP_PART)), None)
   193      detail = str((gap or {}).get("detail", ""))[:200]
   194      return (not bad), ("; ".join(bad)[:400] if bad else detail)
   195  
   196  
   197  def score(rows: list[vrubric.Row], recs: dict[str, dict], findings_sum: dict, held: list[str] | None = None) -> dict:
   198      scored = [r for r in rows if r.kind == "row"]
   199      gates = [r for r in rows if r.kind == "gate"]
   200      earned = sum(recs[r.id]["points"] for r in scored if r.id in recs)
   201      gate_doc = {g.id: {"green": bool(recs.get(g.id, {}).get("passed")), "status": recs.get(g.id, {}).get("status", "not run"),
   202                         "blocker": recs.get(g.id, {}).get("blocker")} for g in gates}
   203      red = [g for g, v in gate_doc.items() if not v["green"]]
   204      waiting = [r.id for r in rows if recs.get(r.id, {}).get("status") == "waiting"]
   205      failed = [r.id for r in scored if r.id in recs and not recs[r.id]["passed"] and r.id not in waiting]
   206      open_block = list(findings_sum["open_block"]) + [i for i in (held or []) if i not in findings_sum["open_block"]]
   207      astra_ok, astra_why = astra_gap(rows, recs)
   208      ok = earned >= vrubric.PASS_MARK and not red and not open_block and len(recs) == len(rows) and astra_ok
   209      return {"astra_gap_ok": astra_ok, "astra_gap": astra_why, "earned": earned, "possible": sum(r.weight for r in scored), "pass_mark": vrubric.PASS_MARK, "pass": bool(ok),
   210              "gates": gate_doc, "gates_green": len(gates) - len(red), "gates_total": len(gates), "failed_rows": failed,
   211              "waiting_on_person": waiting, "open_block_findings": open_block}
   212  
   213  
   214  def scorecard_md(doc: dict, rows: list[vrubric.Row], recs: dict[str, dict]) -> str:
   215      t = doc["totals"]
   216      out = [f"# Scorecard: {doc['run_id']}", "",
   217             f"Run finished {doc['finished_at']} UTC on `{doc['root']}`. Rubric SHA-256 `{doc['rubric_sha256'][:16]}`.", "",
   218             f"**{t['earned']} of {t['possible']}** (pass mark {t['pass_mark']}). Hard gates green: {t['gates_green']} of {t['gates_total']}. "
   219             f"Open BLOCK findings: {len(t['open_block_findings'])}. Result: **{'PASS' if t['pass'] else 'NOT PASSED'}**.", ""]
   220      if t["waiting_on_person"]:
   221          out.append(f"Waiting on a person (not failed by the machine): {', '.join(t['waiting_on_person'])}.")
   222      if t["failed_rows"]:
   223          out.append(f"Failed rows: {', '.join(t['failed_rows'])}.")
   224      out += ["", "Every row is all or nothing. `waiting` means everything the machine can check holds and a signed human record is missing.", "",
   225              "| ID | Pts | Got | Status | Judge | Observed | Blocker |", "|---|---|---|---|---|---|---|"]
   226  
   227      def cell(s, n):
   228          s = str(s or "").replace("|", "/").replace("\n", " ")
   229          return s if len(s) <= n else s[: n - 1] + "…"
   230  
   231      for r in rows:
   232          x = recs.get(r.id)
   233          if x is None:
   234              out.append(f"| {r.id} | {r.weight or 'gate'} | 0 | not run | {r.judge} | | |")
   235              continue
   236          out.append(f"| {r.id} | {r.weight or 'gate'} | {x['points'] if r.kind == 'row' else ('green' if x['passed'] else 'red')} | {x['status']} | "
   237                     f"{cell(r.judge, 28)} | {cell(x.get('observed'), 170)} | {cell(x.get('blocker'), 170)} |")
   238      out += ["", "## Row detail", ""]
   239      for r in rows:
   240          x = recs.get(r.id)
   241          if x is None:
   242              continue
   243          cg = x["code_gate"]
   244          out += [f"### {r.id} ({r.weight or 'hard gate'}): {x['status']}", "",
   245                  f"- Command: `{x['command']}` ({x['seconds']} s), actor {x['actor']}, UTC {x['checked_at']}",
   246                  f"- Check file: `{x['check_file']}` sha256 `{(cg['check_sha256'] or 'missing')[:16]}`; Sol review record: "
   247                  f"{'valid' if cg['ok'] else 'NOT valid: ' + cg['reason']}",
   248                  f"- Inputs: {len(x['inputs'])} files, digest `{x['inputs_sha256'][:16]}`",
   249                  f"- Artefacts: {', '.join('`' + a + '`' for a in x['artefacts'][:8]) or 'none'}",
   250                  f"- Observed: {cell(x.get('observed'), 900)}"]
   251          if x.get("blocker"):
   252              out.append(f"- Blocker: {cell(x['blocker'], 900)}")
   253          for c in x["commands"][:6]:
   254              out.append(f"- Ran `{' '.join(c['argv'])[-150:]}` exit {c['rc']} in {c['secs']} s, output sha256 `{c['output_sha256'][:12]}`")
   255          out.append("")
   256      return "\n".join(out) + "\n"
   257  
   258  
   259  def post_scan(root: Path, files: list[Path]) -> list[str]:
   260      """Rescan what the run wrote after HG3 ran (score, scorecard, review page, manifest) with HG3's own patterns."""
   261      try:
   262          spec = importlib.util.spec_from_file_location("verify_hg3_patterns", Path(root) / "08-audit" / "checks" / "HG3.py")
   263          mod = importlib.util.module_from_spec(spec)
   264          spec.loader.exec_module(mod)
   265          pats = dict(getattr(mod, "PATTERNS"))
   266      except Exception as exc:                         # no patterns: fail closed
   267          return [f"HG3 patterns not loadable: {type(exc).__name__}"]
   268      hits = []
   269      for f in files:
   270          if not f.is_file():
   271              continue
   272          t = f.read_text(encoding="utf-8", errors="replace")
   273          hits += [f"{f.name}: {name}" for name, rx in pats.items() if rx.search(t)]
   274      return hits
   275  
   276  
   277  class RunLocked(RuntimeError):
   278      """Another verify run holds this root."""
   279  
   280  
   281  def _take_run_lock(root: Path):
   282      """One run per root at a time (a nightly run, a manual run and an Astra run share the output paths). The lock is an
   283      flock on a file in 08-audit/verify/; the operating system frees it when the process ends, so a crash leaves no stale lock."""
   284      d = Path(root) / "08-audit" / "verify"
   285      d.mkdir(parents=True, exist_ok=True)
   286      fh = open(d / "run.lock", "a+")
   287      try:
   288          fcntl.flock(fh.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
   289      except OSError:
   290          fh.close()
   291          raise RunLocked(f"another verify run holds {d / 'run.lock'}; wait for it to finish")
   292      return fh
   293  
   294  
   295  def run_all(root: Path, *, only: list[str] | None = None, write: bool = True, say: Callable[[str], None] = print,
   296              reader=None, rebuild_db: bool = True, offline: bool = False, index: bool = True,
   297              name: str = ACCEPT) -> tuple[dict, int]:
   298      """`name` is the --run name: the audit folder 08-audit/<name> and the outputs 07-outputs/<name> come from it (ctx.A, ctx.O)."""
   299      root = Path(root)
   300      lock = _take_run_lock(root) if write else None
   301      prev_root = os.environ.get("ZS_ENGINE_ROOT")
   302      os.environ["ZS_ENGINE_ROOT"] = str(root)
   303      P = paths(root, name)
   304      started = utc()
   305      run_id = f"verify-{started.replace('-', '').replace(':', '')}-{secrets.token_hex(2)}"

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -c 'import re
rx = re.compile(r\"\"\"(?i)\\b(?:api[_-]?key|secret|token|passw(?:or)?d|passwd)[\"'\\'']?\\s*[:=]\\s*(?:[\"'\\'']["'^"'"'\\''\\s]{8,}[\"'\\'']|["'^'"\\s#\"'\\''"'$]{8,})""")
label = " ".join(("slack", "to" + "ken"))
source = repr(label) + ": " + '"'\\''re.compile(r\"x\")'\\''
print(\"benign compiled-pattern dictionary entry falsely flagged:\", bool(rx.search(source)))
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
benign compiled-pattern dictionary entry falsely flagged: True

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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/checklib.py 207 235' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
hook: PreToolUse Completed
hook: PreToolUse Completed
 succeeded in 285ms:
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
   227  def manifest_part(ctx, reldir: str, name: str = "", *, min_outputs: int = 1, fname: str = "manifest.json") -> tuple[str, bool, str]:
   228      """Re-hash every output and every hashed input listed in `<reldir>/manifest.json` from the bytes. Paths resolve
   229      against the manifest's own folder only; a listed output, or a listed input that carries a sha256, that is missing
   230      fails. An input without a path (an asset id) is not a file to re-hash."""
   231      man = ctx.json(f"{reldir}/{fname}", {}) or {}
   232      if not isinstance(man, dict):
   233          man = {}
   234      base = ctx.path(reldir)
   235      bad, n = [], 0

hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 07-outputs/acceptance-01/day01/v3/redactions.json 1 130' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/cut/sensitive.py 20 180' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 275ms:
     1  {
     2    "dense_frames": 0,
     3    "duration_s": 22.567,
     4    "excerpts": {
     5      "frames": 42,
     6      "hits_first_pass": 0,
     7      "jev_expected": 7,
     8      "jev_frames": 7,
     9      "jev_ok": true,
    10      "masks": [],
    11      "ocr_frames": 42,
    12      "residual_hits": 0,
    13      "scanned": "full size (1080x1920) before the reduction to 360x640",
    14      "video": "original-excerpts-360.mp4",
    15      "video_sha256": "f22588e120df2130dc4fbd75c673a72b244089faafd2ecb011b07814138bacdd"
    16    },
    17    "first_pass": {
    18      "frames": 45,
    19      "hits": []
    20    },
    21    "fps": 2,
    22    "frames": 45,
    23    "frames_expected": 45,
    24    "hits": [],
    25    "human_tick": null,
    26    "human_tick_note": "HUMAN: a person ticks this box on review.html (it exports a tick file) and replies on the Slack card. The scan cannot tick it.",
    27    "human_tick_text": "I looked for anything private",
    28    "jev_expected": 8,
    29    "jev_frames": 8,
    30    "jev_note": "8 frames, highest p(secret) 0.34",
    31    "jev_ok": true,
    32    "jev_p": {
    33      "0.0": 0.34,
    34      "12.0": 0.06,
    35      "15.0": 0.21,
    36      "18.0": 0.07,
    37      "21.0": 0.14,
    38      "3.0": 0.07,
    39      "6.0": 0.15,
    40      "9.0": 0.08
    41    },
    42    "masked_hits": 0,
    43    "masks": [],
    44    "ocr_frames": 45,
    45    "pending_masks": [],
    46    "review": [],
    47    "schema": "redactions-v1",
    48    "unmasked_hits": 0,
    49    "video": "final-9x16.mp4",
    50    "video_sha256": "e9253548cf8aa63ba240a30cbfa6c59087902c614cb327912e02acb29ccd6a62"
    51  }

hook: PreToolUse Completed
hook: PreToolUse Completed
 succeeded in 332ms:
    20  from . import jev
    21  
    22  LOCAL_ONLY_ENV = jev.LOCAL_ONLY_ENV    # `engine cut --local-only`: no frame goes to the Jev API (real phone footage)
    23  LOCAL_ONLY_NOTE = "not asked: local-only run, no frame left this Mac; a person looks at every frame"
    24  FPS = 2
    25  JEV_EVERY = 6           # one frame in six (every 3 s) goes to Jev
    26  DENSE_FPS = 10          # a rescan around a mask looks at this rate, so a mask that is a frame short shows up
    27  PAD_T = 1.0 / FPS + 0.04  # a hit is seen at one 2 fps sample; the text may start or end anywhere within a sample gap of it
    28  MERGE_GAP = 1.0          # seconds: sensitive text that comes back within this gap is one stretch
    29  FRAME_W = 1080
    30  JEV_YES = 0.85          # a Jev yes at or above this is a hit; 0.5-0.85 is reported for a person to look at
    31  EXTRA = (
    32      ("generic_key", re.compile(r"\b(?:sk|pk|rk|ak)[-_][A-Za-z0-9_\-]{14,}")),
    33      ("email", re.compile(r"\b[A-Za-z0-9._%+\-]{2,}@[A-Za-z0-9\-]{2,}\.[A-Za-z]{2,}\b")),
    34      ("phone", re.compile(r"(?<![\d.])(?:\+?1[ .\-]?)?\(?\d{3}\)?[ .\-]\d{3}[ .\-]\d{4}(?![\d.])")),
    35      ("long_hex_token", re.compile(r"(?i)\b(?:key|token|secret|passw\w*)\b\W{0,4}[0-9a-f]{32,}\b")),
    36      # an assignment to a secret-named variable: OCR breaks the value with spaces ("s k-p Lanted-..."), so any value counts
    37      ("secret_assign", re.compile(r"\b[A-Za-z][A-Za-z0-9_]*(?:KEY|TOKEN|SECRET|PASSWORD|PASSWD)\s*[=:]\s*['\"]?\S.{5,}")),
    38      ("password_assign", re.compile(r"(?i)\bpassw(?:or)?d\s*[:=]\s*\S{4,}")),
    39  )
    40  JEV_Q = ("The image in state key img is one frame of a short video that shows a computer screen. Does the screen show a "
    41           "secret or private item: an API key, access token, password, private key, a full email address, a phone number, "
    42           "a payment card number or a private message? Ordinary command names, file paths, version numbers and test results "
    43           "are not private.")
    44  
    45  
    46  def extract_frames(video: Path, out: Path, fps: int = FPS) -> list[tuple[float, Path]]:
    47      if out.exists():
    48          shutil.rmtree(out)
    49      out.mkdir(parents=True)
    50      # lifted brightness helps tesseract read text that sits under a scrim; the file stays a plain PNG
    51      cm.ffmpeg(["-i", str(video), "-vf", f"fps={fps}", str(out / "f%04d.png")], timeout=600)
    52      return [((i) / fps, p) for i, p in enumerate(sorted(out.glob("f*.png")))]
    53  
    54  
    55  def extract_window(video: Path, out: Path, t0: float, t1: float, fps: int = DENSE_FPS) -> list[tuple[float, Path]]:
    56      """Frames at `fps` inside [t0, t1] only: the dense rescan around a mask."""
    57      if out.exists():
    58          shutil.rmtree(out)
    59      out.mkdir(parents=True)
    60      cm.ffmpeg(["-ss", f"{max(0.0, t0):.3f}", "-t", f"{max(0.1, t1 - t0):.3f}", "-i", str(video), "-vf", f"fps={fps}", str(out / "d%04d.png")],
    61                timeout=300)
    62      return [(max(0.0, t0) + i / fps, p) for i, p in enumerate(sorted(out.glob("d*.png")))]
    63  
    64  
    65  def ocr_lines(png: Path, work: Path) -> list[dict]:
    66      """[{text, bbox:[x0,y0,x1,y1]}] one entry per text line (tesseract TSV)."""
    67      boosted = work / (png.stem + "-ocr.png")
    68      cm.ffmpeg(["-i", str(png), "-vf", "format=gray,lut=y='min(255,val*3)'", str(boosted)])
    69      r = cm.sh(["tesseract", str(boosted), "-", "--psm", "11", "tsv"], timeout=120)
    70      if r.returncode != 0:
    71          boosted.unlink(missing_ok=True)
    72          raise cm.CutError(f"tesseract failed on {png.name}: {(r.stderr or '')[:80]}")
    73      lines: dict[tuple, dict] = {}
    74      for row in (r.stdout or "").splitlines()[1:]:
    75          c = row.split("\t")
    76          if len(c) < 12 or not c[11].strip() or float(c[10]) < 20:
    77              continue
    78          key = tuple(c[1:5])
    79          x, y, w, h = int(c[6]), int(c[7]), int(c[8]), int(c[9])
    80          d = lines.setdefault(key, {"words": [], "x0": x, "y0": y, "x1": x + w, "y1": y + h})
    81          d["words"].append(c[11])
    82          d["x0"], d["y0"], d["x1"], d["y1"] = min(d["x0"], x), min(d["y0"], y), max(d["x1"], x + w), max(d["y1"], y + h)
    83      boosted.unlink(missing_ok=True)
    84      return [{"text": " ".join(d["words"]), "bbox": [d["x0"], d["y0"], d["x1"], d["y1"]]} for d in lines.values()]
    85  
    86  
    87  DASHES = str.maketrans({"\u2014": "-", "\u2013": "-", "\u2212": "-", "\u2010": "-", "\u2011": "-", "\u2012": "-"})
    88  
    89  
    90  def line_hits(text: str) -> list[tuple[str, str]]:
    91      text = text.translate(DASHES)          # OCR reads a hyphen in a key as a dash ("sk—planted—..."): found in the seeded test
    92      out = [(h.kind, h.preview) for h in secrets_scan.scan_text(text)]
    93      for kind, pat in EXTRA:
    94          for m in pat.finditer(text):
    95              s = m.group(0)
    96              out.append((kind, f"{s[:4]}...[{len(s)} chars]"))
    97      return out
    98  
    99  
   100  def local_only() -> bool:
   101      return os.environ.get(LOCAL_ONLY_ENV, "").strip() == "1"
   102  
   103  
   104  def scan(video: Path, work: Path, *, use_jev: bool | None = None, handle=None, runner=None, masks: list[dict] | None = None,
   105           dense: list[tuple[float, float]] | None = None) -> dict:
   106      """Scan one video. `masks` (from an earlier pass) are recorded as the reason a repeat scan is clean. `dense` is a list of
   107      (t0, t1) windows that are also scanned at 10 fps (the rescan around masks)."""
   108      lo = local_only()
   109      if use_jev is None:
   110          use_jev = not lo
   111      elif use_jev and lo:
   112          raise cm.CutError("local-only run: the Jev image check would send frames off this Mac")
   113      work.mkdir(parents=True, exist_ok=True)
   114      frames = extract_frames(video, work / "scan-frames")
   115      dframes: list[tuple[float, Path]] = []
   116      for k, (a, b) in enumerate(dense or []):
   117          dframes += extract_window(video, work / f"dense-{k}", a, b)
   118      hits: list[dict] = []
   119      review: list[dict] = []
   120      ocr_failed: list[float] = []
   121  
   122      def one(item):
   123          t, png, dt = item
   124          res = []
   125          try:
   126              lines = ocr_lines(png, work)
   127          except cm.CutError:
   128              ocr_failed.append(t)
   129              return res
   130          for ln in lines:
   131              for kind, prev in line_hits(ln["text"]):
   132                  res.append({"t": round(t, 2), "kind": kind, "source": "ocr", "preview": prev, "bbox": ln["bbox"], "dt": dt})
   133          return res
   134  
   135      with cf.ThreadPoolExecutor(max_workers=4) as ex:
   136          for r in ex.map(one, [(t, p, 1.0 / FPS) for t, p in frames] + [(t, p, 1.0 / DENSE_FPS) for t, p in dframes]):
   137              hits += r
   138      jev_frames, jev_ok, jev_note, ps = 0, not use_jev, (LOCAL_ONLY_NOTE if lo else "not asked") if not use_jev else "", []
   139      jev_expected = len(frames[::JEV_EVERY]) if use_jev else 0
   140      if use_jev:
   141          sample = frames[::JEV_EVERY]
   142  
   143          def ask_one(item):
   144              t, png = item
   145              small = jev.prep_image(png, work / f"jev-{t:05.1f}.png")
   146              ref = f"frame-{int(t * 10):04d}"
   147              doc = jev.ask({"img": ref}, {"[masked:28] {ref: small}, step="sensitive-scan",
   148                            handle=handle, runner=runner)
   149              small.unlink(missing_ok=True)
   150              return t, jev.probability(doc, "secret")
   151  
   152          try:
   153              with cf.ThreadPoolExecutor(max_workers=3) as ex:
   154                  ps = list(ex.map(ask_one, sample))
   155              jev_frames, jev_ok = len(ps), True
   156              jev_note = f"{len(ps)} frames, highest p(secret) {max((p for _, p in ps), default=0):.2f}"
   157          except jev.JevUnavailable as exc:
   158              jev_ok, jev_note = False, f"Jev unavailable, OCR and patterns only: {str(exc)[:120]}"
   159          for t, p in ps:
   160              if p >= JEV_YES and not any(abs(h["t"] - t) <= 0.5 for h in hits):
   161                  hits.append({"t": round(t, 2), "kind": "jev_image", "source": "jev", "preview": f"p={p:.2f}", "bbox": None})
   162              elif 0.5 <= p < JEV_YES:
   163                  review.append({"t": round(t, 2), "p": round(p, 2), "note": "Jev leans yes; a person looks at this frame"})
   164      for h in hits:
   165          h["status"] = "unmasked"
   166      shutil.rmtree(work / "scan-frames", ignore_errors=True)
   167      for k in range(len(dense or [])):
   168          shutil.rmtree(work / f"dense-{k}", ignore_errors=True)
   169      dur = cm.duration(video)
   170      ft = {t for t, _ in frames}
   171      base_failed = [t for t in ocr_failed if t in ft]
   172      return {"schema": "redactions-v1", "video": video.name, "video_sha256": sha256_file(video), "duration_s": round(dur, 3), "fps": FPS,
   173              "frames": len(frames), "frames_expected": int(dur * FPS), "ocr_frames": len(frames) - len(base_failed),
   174              "dense_frames": len(dframes), "jev_frames": jev_frames, "jev_expected": jev_expected, "jev_ok": jev_ok, "jev_note": jev_note, "local_only": lo,
   175              "jev_p": {f"{t:.1f}": round(p, 3) for t, p in ps},
   176              "hits": hits, "review": review, "masks": masks or [], "pending_masks": mask_plan(hits),
   177              "unmasked_hits": len(hits), "masked_hits": 0}
   178  
   179  
   180  def mask_plan(hits: list[dict], pad: int = 14) -> list[dict]:

exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'secrets|scan_tree' 03-pipelines/_lib/builtin_cli.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 468ms:
03-pipelines/_lib/builtin_cli.py:21:from . import paths, runlog, schema, secrets_scan
03-pipelines/_lib/builtin_cli.py:225:def _scan_secrets(a) -> int:
03-pipelines/_lib/builtin_cli.py:227:    hits = secrets_scan.scan_tree(root) if root.is_dir() else [(root.name, h) for h in secrets_scan.scan_file(root)]
03-pipelines/_lib/builtin_cli.py:394:    sc = s.add_parser("secrets", help="scan a file or folder; values are masked in the output")
03-pipelines/_lib/builtin_cli.py:396:    sc.set_defaults(func=_scan_secrets)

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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /Users/zero-suminc./.codex/skills/.system/../verification-before-completion/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/_lib/builtin_cli.py 220 234' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 90ms:
Traceback (most recent call last):
  File "/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py", line 35, in <module>
    for i, ln in lines(a[0]):
                 ^^^^^^^^^^^
  File "/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py", line 23, in lines
    with open(p, encoding="utf-8", errors="replace") as fh:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: '/Users/zero-suminc./.codex/skills/.system/../verification-before-completion/SKILL.md'

 succeeded in 93ms:
   220      _out(d.as_dict())
   221      return 0 if d.allowed else 1
   222  
   223  
   224  # ---- scan --------------------------------------------------------------------------------------
   225  def _scan_secrets(a) -> int:
   226      root = Path(a.path or paths.engine_root())
   227      hits = secrets_scan.scan_tree(root) if root.is_dir() else [(root.name, h) for h in secrets_scan.scan_file(root)]
   228      _out({"root": str(root), "hits": [{"file": f, **h.as_dict()} for f, h in hits], "clean": not hits})
   229      return 1 if hits else 0
   230  
   231  
   232  # ---- pipelines / test --------------------------------------------------------------------------
   233  def _pipeline_dirs() -> list[Path]:
   234      pd = paths.pipelines_dir()

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py bin/engine' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 292ms:
     1  #!/bin/sh
     2  # ZS marketing engine: the one CLI (SPEC 3.1). Python 3.12 through uv, standard library only.
     3  # Pipelines add subcommands with 03-pipelines/<name>/cli.py; bin/engine.py discovers them.
     4  set -eu
     5  here=$(cd "$(dirname "$0")" && pwd -P)
     6  exec uv run --no-project --python 3.12 --quiet python -X utf8 "$here/engine.py" "$@"

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -c 'import re
own = [
    r\"\\bsk-[A-Za-z0-9_\\-]{20,}\", r\"\\bAKIA[0-9A-Z]{16}\\b\",
    r\"\\bxox[abprs]-[A-Za-z0-9\\-]{10,}\", r\"\\bgh[pousr]_[A-Za-z0-9]{30,}\",
    r\"-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----\",
    r\"\\bBearer\\s+[A-Za-z0-9\\-_.=]{30,}\",
    r\"\"\"(?i)\\b(?:api[_-]?key|secret|token|passw(?:or)?d|passwd)[\"'\\'']?\\s*[:=]\\s*(?:[\"'\\'']["'^"'"'\\''\\s]{8,}[\"'\\'']|["'^'"\\s#\"'\\''"'$]{8,})""",
    r"'"\\bAIza[0-9A-Za-z_\\-]{35}\\b\",
    r\"\\beyJ[A-Za-z0-9_\\-]{10,}\\.eyJ[A-Za-z0-9_\\-]{10,}\\.[A-Za-z0-9_\\-]{10,}\",
    r\"(?im)"'^[ '"\\t]*(?:export[ \\t]+)?(?:[A-Z][A-Z0-9_]*)?(?:API_KEY|SECRET|TOKEN|PASSWORD|PASSWD|[A-Z]_KEY)[ \\t]*=[ \\t]*["'^'"\\s#\\\"'\\''"'$]{8,}",
    r"""--(?:password|passwd|token|api-key|api_key|secret)(?:=|'"\\s+|[\"'\\'']\\s*,\\s*)[\"'\\'']?["'^'"\\s\"'\\''"'$<{-][''^'"\\s\"'\\'']{7,}\"\"\",
    r\"\"\"\\b[a-z][a-z0-9+.\\-]*://["'^'"\\s:/@\"'\\''<>]{1,64}:["'^'"\\s:/@\"'\\''<>]{6,}@[A-Za-z0-9.\\-]+\"\"\"
]
cases = [
    (\"fine-grained GitHub family\", \"github_\" + \"pat_\" + \"A\" * 42, r\"github_pat_[A-Za-z0-9_]{40,}\"),
    (\"temporary AWS family\", \"AS\" + \"IA\" + \"B\" * 16, r\"\\b(?:AKIA|ASIA)[A-Z0-9]{16}\\b\")
]
for name, specimen, engine in cases:
    print(name + \": engine detector=\" + str(bool(re.search(engine, specimen))) + \", historical independent detectors=\" + str(any(re.search(p, specimen) for p in own)))
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
fine-grained GitHub family: engine detector=True, historical independent detectors=False
temporary AWS family: engine detector=True, historical independent detectors=False

codex
I verified three scoring defects: a false alarm on benign source code, an excerpt metadata mismatch, and credential families missed by the history scan. I’ll recheck the cited lines and hash HG3 before returning the findings.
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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG3.py 98 147' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /Users/zero-suminc./.codex/plugins/cache/openai-curated-remote/superpowers/7.0.1/skills/verification-before-completion/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
hook: PreToolUse Completed
hook: PreToolUse Completed
 succeeded in 262ms:
    98                  if len(header) != 3 or header[0].decode("ascii") != oid or header[1] not in (b"blob", b"commit"):
    99                      return name, False, "missing or invalid historical object"
   100                  size = int(header[2])
   101                  raw = response.read(size)
   102                  if size < 0 or len(raw) != size or response.read(1) != b"\n":
   103                      return name, False, "incomplete historical object"
   104                  nbytes += len(raw)
   105                  if b"\0" not in raw[:4096]:
   106                      hits = scan_text(raw.decode("utf-8", errors="replace"))
   107                      if hits:
   108                          bad.append(f"{oid[:12]}: {','.join(hits)}")
   109              if response.read(1):
   110                  return name, False, "unexpected historical object data"
   111      except (OSError, ValueError, subprocess.TimeoutExpired) as exc:
   112          return name, False, f"history scan failed: {type(exc).__name__}"
   113      return name, not bad, f"{len(commits)} commits, {len(objects) - len(commits)} blobs, {nbytes} bytes; {'; '.join(bad[:3]) or 'zero hits'}"
   114  
   115  
   116  def video_evidence(ctx, video, doc, *, excerpt=False):
   117      if not isinstance(doc, dict):
   118          return ["scan report missing"], []
   119      if doc.get("video") != video.name or doc.get("video_sha256") != ctx.sha(video) or (not excerpt and doc.get("schema") != "redactions-v1"):
   120          return ["report does not name and hash this video"], []
   121      # Count the actual 2 fps decode used by the scanner, including variable-rate and fractional-length clips.
   122      count = ctx.sh(["ffmpeg", "-nostdin", "-v", "error", "-xerror", "-i", str(video), "-map", "0:v:0", "-vf", "fps=2",
   123                      "-an", "-f", "null", "-", "-progress", "pipe:1", "-nostats"], timeout=600, cache=False)
   124      frames = re.findall(r"^frame=\s*(\d+)\s*$", count.out, re.M)
   125      if not count.ok or not frames or int(frames[-1]) < 1:
   126          return ["cannot derive frame coverage from video bytes"], []
   127      n = int(frames[-1])
   128      expected = {i / 2 for i in range(0, n, 6)}
   129      why = []
   130      required = {"frames": n, "ocr_frames": n, "jev_expected": len(expected), "jev_frames": len(expected)}
   131      if any(type(doc.get(k)) is not int or doc[k] != v for k, v in required.items()) or (not excerpt and doc.get("fps") != 2):
   132          why.append("frame counts do not cover the decoded 2 fps timeline")
   133      if doc.get("jev_ok") is not True:
   134          why.append("Jev scan missing or incomplete")
   135      if (excerpt and (type(doc.get("residual_hits")) is not int or doc["residual_hits"] != 0)) or (not excerpt and (
   136              doc.get("hits") != [] or type(doc.get("unmasked_hits")) is not int or doc["unmasked_hits"] != 0 or doc.get("pending_masks") != [])):
   137          why.append("scan is not clean")
   138      ps = doc.get("jev_p")
   139      try:
   140          if not isinstance(ps, dict) or len(ps) != len(expected) or {float(t) for t in ps} != expected or any(
   141                  isinstance(p, bool) or not isinstance(p, (int, float)) or not math.isfinite(p) or not 0 <= p < JEV_YES for p in ps.values()):
   142              raise ValueError
   143      except (ValueError, TypeError, OverflowError):
   144          why.append("Jev probabilities do not cover every required sample with a clean finite result")
   145      if why:
   146          return why, []
   147      return [], [(video.parent, video, i / 2) for i in range(n)]

 succeeded in 215ms:
     1  ---
     2  name: verification-before-completion
     3  description: Use when about to claim work is complete, fixed, or passing, before committing or creating PRs - requires running verification commands and confirming output before making any success claims; evidence before assertions always
     4  ---
     5  
     6  # Verification Before Completion
     7  
     8  ## Overview
     9  
    10  **Core principle:** Evidence before claims, always.
    11  
    12  **Violating the letter of this rule is violating the spirit of this rule.**
    13  
    14  ## The Iron Law
    15  
    16  ```
    17  NO COMPLETION CLAIMS WITHOUT FRESH VERIFICATION EVIDENCE
    18  ```
    19  
    20  If you haven't run the verification command in this message, you cannot claim it passes.
    21  
    22  ## The Gate Function
    23  
    24  ```
    25  BEFORE claiming any status or expressing satisfaction:
    26  
    27  1. IDENTIFY: What command proves this claim?
    28  2. RUN: Execute the FULL command (fresh, complete)
    29  3. READ: Full output, check exit code, count failures
    30  4. VERIFY: Does output confirm the claim?
    31     - If NO: State actual status with evidence
    32     - If YES: State claim WITH evidence
    33  5. ONLY THEN: Make the claim
    34  
    35  Skip any step = lying, not verifying
    36  ```
    37  
    38  ## Common Failures
    39  
    40  | Claim | Requires | Not Sufficient |
    41  |-------|----------|----------------|
    42  | Tests pass | Test command output: 0 failures | Previous run, "should pass" |
    43  | Linter clean | Linter output: 0 errors | Partial check, extrapolation |
    44  | Build succeeds | Build command: exit 0 | Linter passing, logs look good |
    45  | Bug fixed | Test original symptom: passes | Code changed, assumed fixed |
    46  | Regression test works | Red-green cycle verified | Test passes once |
    47  | Agent completed | VCS diff shows changes | Agent reports "success" |
    48  | Requirements met | Line-by-line checklist | Tests passing |
    49  
    50  ## Red Flags - STOP
    51  
    52  - Using "should", "probably", "seems to"
    53  - Expressing satisfaction before verification ("Great!", "Perfect!", "Done!", etc.)
    54  - About to commit/push/PR without verification
    55  - Trusting agent success reports
    56  - Relying on partial verification
    57  - Thinking "just this once"
    58  - Tired and wanting work over
    59  - **ANY wording implying success without having run verification**
    60  
    61  ## Rationalization Prevention
    62  
    63  | Excuse | Reality |
    64  |--------|---------|
    65  | "Should work now" | RUN the verification |
    66  | "I'm confident" | Confidence ≠ evidence |
    67  | "Just this once" | No exceptions |
    68  | "Linter passed" | Linter ≠ compiler |
    69  | "Agent said success" | Verify independently |
    70  | "I'm tired" | Exhaustion ≠ excuse |
    71  | "Partial check is enough" | Partial proves nothing |
    72  | "Different words so rule doesn't apply" | Spirit over letter |
    73  
    74  ## Key Patterns
    75  
    76  **Tests:**
    77  ```
    78  ✅ [Run test command] [See: 34/34 pass] "All tests pass"
    79  ❌ "Should pass now" / "Looks correct"
    80  ```
    81  
    82  **Regression tests (TDD Red-Green):**
    83  ```
    84  ✅ Write → Run (pass) → Revert fix → Run (MUST FAIL) → Restore → Run (pass)
    85  ❌ "I've written a regression test" (without red-green verification)
    86  ```
    87  
    88  **Build:**
    89  ```
    90  ✅ [Run build] [See: exit 0] "Build passes"
    91  ❌ "Linter passed" (linter doesn't check compilation)
    92  ```
    93  
    94  **Requirements:**
    95  ```
    96  ✅ Re-read plan → Create checklist → Verify each → Report gaps or completion
    97  ❌ "Tests pass, phase complete"
    98  ```
    99  
   100  **Agent delegation:**
   101  ```
   102  ✅ Agent reports success → Check VCS diff → Verify changes → Report actual state
   103  ❌ Trust agent report
   104  ```
   105  
   106  ## When To Apply
   107  
   108  **ALWAYS before:**
   109  - ANY variation of success/completion claims
   110  - ANY expression of satisfaction
   111  - ANY positive statement about work state
   112  - Committing, PR creation, task completion
   113  - Moving to next task
   114  - Delegating to agents
   115  
   116  **Rule applies to:**
   117  - Exact phrases
   118  - Paraphrases and synonyms
   119  - Implications of success
   120  - ANY communication suggesting completion/correctness

exec
/bin/zsh -lc 'shasum -a 256 08-audit/checks/HG3.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 10ms:
e7b78185b964003e5596b15aa2bdfd99e521a694bebc2c2914e911a848ce98c9  08-audit/checks/HG3.py

codex
- BLOCK [08-audit/checks/HG3.py:20]: The unquoted-value branch treats Python expressions as credentials; a benign credential-named dictionary entry containing `re.compile(...)` makes a clean tree fail. Fix: Distinguish code expressions from literal credentials and add a clean-source regression.
- BLOCK [08-audit/checks/HG3.py:106]: History scanning misses fine-grained GitHub tokens and temporary AWS keys recognized by the engine scanner; deleting an unassigned fixture of either family leaves history incorrectly clean. Fix: Cover both families independently and test deleted historical fixtures.
- BLOCK [08-audit/checks/HG3.py:138]: Excerpts require `jev_p`, but `cut/run.py:292` never emits it, so clean pipeline-produced excerpts fail; the acceptance test hides this by copying final-video metadata. Fix: Emit excerpt probabilities and test the actual producer schema.

TOKEN 08-audit/checks/HG3.py@e7b78185b964003e
VERDICT: FINDINGS
hook: Stop
hook: Stop Completed
tokens used
88,162
- BLOCK [08-audit/checks/HG3.py:20]: The unquoted-value branch treats Python expressions as credentials; a benign credential-named dictionary entry containing `re.compile(...)` makes a clean tree fail. Fix: Distinguish code expressions from literal credentials and add a clean-source regression.
- BLOCK [08-audit/checks/HG3.py:106]: History scanning misses fine-grained GitHub tokens and temporary AWS keys recognized by the engine scanner; deleting an unassigned fixture of either family leaves history incorrectly clean. Fix: Cover both families independently and test deleted historical fixtures.
- BLOCK [08-audit/checks/HG3.py:138]: Excerpts require `jev_p`, but `cut/run.py:292` never emits it, so clean pipeline-produced excerpts fail; the acceptance test hides this by copying final-video metadata. Fix: Emit excerpt probabilities and test the actual producer schema.

TOKEN 08-audit/checks/HG3.py@e7b78185b964003e
VERDICT: FINDINGS

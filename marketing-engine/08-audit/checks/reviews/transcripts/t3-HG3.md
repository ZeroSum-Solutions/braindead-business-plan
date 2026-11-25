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
session id: 01a1f870-2b91-7081-ab6e-1dc276624929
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
I’ll read HG3, its rubric and supporting code through the masking reader, then verify any candidate findings against the code and tracked limitations.
hook: PreToolUse
hook: PreToolUse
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

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /Users/zero-suminc./.codex/plugins/cache/openai-curated-remote/superpowers/7.0.1/skills/using-superpowers/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 817ms:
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
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'ls .. ../.. 03-pipelines/verify 08-audit' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG3.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /Users/zero-suminc./.codex/skills/karpathy-guidelines/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 26ms:
..:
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

../..:
zab68-marketing-engine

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

 succeeded in 443ms:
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

hook: PreToolUse Completed
hook: PreToolUse Completed
 succeeded in 1018ms:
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
    16      "slack [masked:55]
    17      "github [masked:52]
    18      "private key": re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----"),
    19      "bearer [masked:56]
    20      "key assignment": re.compile(r"""(?i)\b(?:api[_-]?key|secret|token|passw(?:or)?d|passwd)["']?\s*[:=]\s*["'][^"'\s]{8,}["']"""),
    21      "google api key": re.compile(r"\bAIza[0-9A-Za-z_\-]{35}\b"),
    22      "jwt": re.compile(r"\beyJ[A-Za-z0-9_\-]{10,}\.eyJ[A-Za-z0-9_\-]{10,}\.[A-Za-z0-9_\-]{10,}"),
    23      "env assignment": re.compile(r"(?m)^[ \t]*(?:export[ \t]+)?(?:[A-Z][A-Z0-9_]*)?(?:API_KEY|SECRET|TOKEN|PASSWORD|PASSWD|[A-Z]_KEY)[ \t]*=[ \t]*"
    24                                   r"(?=[^\s#\"'$]*[A-Za-z])(?=[^\s#\"'$]*\d)[^\s#\"'$]{8,}"),
    25      "secret flag": re.compile(r"""--(?:password|passwd|token|api-key|api_key|secret)(?:=|\s+|["']\s*,\s*)["']?(?=[^\s"'$]*\d)(?=[^\s"'$]*[A-Za-z])[^\s"'$<{-][^\s"']{7,}"""),
    26      "url credentials": re.compile(r"\b[a-z][a-z0-9+.\-]*://[^\s:/@\"'<>]{1,64}:[^\s:/@\"'<>]{6,}@[A-Za-z0-9.\-]+"),
    27  }
    28  SKIP_DIRS = {".git", "node_modules", ".venv", "__pycache__", ".hyperframes"}
    29  SKIP_SUFFIXES = {".mp4", ".mov", ".png", ".jpg", ".jpeg", ".gif", ".webp", ".wav", ".mp3", ".sqlite", ".bin", ".pdf", ".woff",
    30                   ".woff2", ".zip", ".gz"}
    31  JEV_Q = ("The image in state key frame is one frame of a short video that shows a computer screen. Does the screen show a "
    32           "secret or private item: an API key, access token, password, private key, a full email address, a phone number, "
    33           "a payment card number or a private message? Ordinary command names, file paths, version numbers and test results "
    34           "are not private.")
    35  JEV_YES = 0.85             # the cut pipeline's own hit line (03-pipelines/cut/sensitive.py)
    36  
    37  
    38  def luhn(digits: str) -> bool:
    39      s, alt = 0, False
    40      for ch in reversed(digits):
    41          d = int(ch)
    42          if alt:
    43              d = d * 2 - 9 if d * 2 > 9 else d * 2
    44          s += d
    45          alt = not alt
    46      return s % 10 == 0
    47  
    48  
    49  CARD = re.compile(r"(?<![\w./#%-])(?:\d[ -]?){13,19}(?![\w./])")
    50  
    51  
    52  def scan_text(t: str) -> list[str]:
    53      hits = [n for n, rx in PATTERNS.items() if rx.search(t)]
    54      for m in CARD.finditer(t):
    55          d = re.sub(r"\D", "", m.group(0))
    56          if 13 <= len(d) <= 19 and luhn(d) and len(set(d)) > 1 and d[0] in "23456":
    57              hits.append("card number")
    58              break
    59      return hits
    60  
    61  
    62  def history_part(ctx):
    63      name = "own patterns over the full git history of the engine tree (every ref, every commit)"
    64      rev = ctx.sh(["git", "rev-list", "--all", "--full-history", "--", "."], timeout=120, cache=False)
    65      commits = rev.out.splitlines()
    66      if not rev.ok or not commits or any(not re.fullmatch(r"[0-9a-f]{40,64}", c) for c in commits):
    67          return name, False, "cannot enumerate the complete engine history"
    68      objects = set(commits)
    69      for commit in commits:
    70          tree = ctx.sh(["git", "ls-tree", "-rz", commit, "--", "."], timeout=120, cache=False)
    71          if not tree.ok:
    72              return name, False, "cannot enumerate a historical engine tree"
    73          for entry in tree.out.split("\0"):
    74              if not entry:
    75                  continue
    76              meta, sep, path = entry.partition("\t")
    77              fields = meta.split()
    78              if not sep or len(fields) != 3:
    79                  return name, False, "invalid historical tree entry"
    80              if fields[1] == "blob":
    81                  objects.add(fields[2])
    82      bad, nbytes = [], 0
    83      try:
    84          # Batch raw objects through temporary files: no patch prefixes, output truncation or pipe deadlocks.
    85          with tempfile.TemporaryFile() as request, tempfile.TemporaryFile() as response:
    86              ordered = sorted(objects)
    87              request.write(("\n".join(ordered) + "\n").encode("ascii"))
    88              request.seek(0)
    89              proc = subprocess.run(["git", "cat-file", "--batch"], stdin=request, stdout=response, stderr=subprocess.PIPE,
    90                                    cwd=ctx.root, env=ctx._env(), timeout=300)
    91              if proc.returncode:
    92                  return name, False, "cannot read historical file bytes"
    93              response.seek(0)
    94              for oid in ordered:
    95                  header = response.readline().split()
    96                  if len(header) != 3 or header[0].decode("ascii") != oid or header[1] not in (b"blob", b"commit"):
    97                      return name, False, "missing or invalid historical object"
    98                  size = int(header[2])
    99                  raw = response.read(size)
   100                  if size < 0 or len(raw) != size or response.read(1) != b"\n":
   101                      return name, False, "incomplete historical object"
   102                  nbytes += len(raw)
   103                  if b"\0" not in raw[:4096]:
   104                      hits = scan_text(raw.decode("utf-8", errors="replace"))
   105                      if hits:
   106                          bad.append(f"{oid[:12]}: {','.join(hits)}")
   107              if response.read(1):
   108                  return name, False, "unexpected historical object data"
   109      except (OSError, ValueError, subprocess.TimeoutExpired) as exc:
   110          return name, False, f"history scan failed: {type(exc).__name__}"
   111      return name, not bad, f"{len(commits)} commits, {len(objects) - len(commits)} blobs, {nbytes} bytes; {'; '.join(bad[:3]) or 'zero hits'}"
   112  
   113  
   114  def video_evidence(ctx, video, doc, *, excerpt=False):
   115      if not isinstance(doc, dict):
   116          return ["scan report missing"], []
   117      if doc.get("video") != video.name or doc.get("video_sha256") != ctx.sha(video) or (not excerpt and doc.get("schema") != "redactions-v1"):
   118          return ["report does not name and hash this video"], []
   119      # Count the actual 2 fps decode used by the scanner, including variable-rate and fractional-length clips.
   120      count = ctx.sh(["ffmpeg", "-nostdin", "-v", "error", "-xerror", "-i", str(video), "-map", "0:v:0", "-vf", "fps=2",
   121                      "-an", "-f", "null", "-", "-progress", "pipe:1", "-nostats"], timeout=600, cache=False)
   122      frames = re.findall(r"^frame=\s*(\d+)\s*$", count.out, re.M)
   123      if not count.ok or not frames or int(frames[-1]) < 1:
   124          return ["cannot derive frame coverage from video bytes"], []
   125      n = int(frames[-1])
   126      expected = {i / 2 for i in range(0, n, 6)}
   127      why = []
   128      required = {"frames": n, "ocr_frames": n, "jev_expected": len(expected), "jev_frames": len(expected)}
   129      if any(type(doc.get(k)) is not int or doc[k] != v for k, v in required.items()) or (not excerpt and doc.get("fps") != 2):
   130          why.append("frame counts do not cover the decoded 2 fps timeline")
   131      if doc.get("jev_ok") is not True:
   132          why.append("Jev scan missing or incomplete")
   133      if (excerpt and (type(doc.get("residual_hits")) is not int or doc["residual_hits"] != 0)) or (not excerpt and (
   134              doc.get("hits") != [] or type(doc.get("unmasked_hits")) is not int or doc["unmasked_hits"] != 0 or doc.get("pending_masks") != [])):
   135          why.append("scan is not clean")
   136      ps = doc.get("jev_p")
   137      try:
   138          if not isinstance(ps, dict) or len(ps) != len(expected) or {float(t) for t in ps} != expected or any(
   139                  isinstance(p, bool) or not isinstance(p, (int, float)) or not math.isfinite(p) or not 0 <= p < JEV_YES for p in ps.values()):
   140              raise ValueError
   141      except (ValueError, TypeError, OverflowError):
   142          why.append("Jev probabilities do not cover every required sample with a clean finite result")
   143      if why:
   144          return why, []
   145      return [], [(video.parent, video, t) for t in sorted(expected)]
   146  
   147  
   148  def run(ctx):
   149      parts = []
   150      c = ctx.engine("scan", "secrets", ".", cache=False)
   151      j = checklib.cmd_json(c)
   152      hits = j.get("hits")
   153      parts.append(("engine scan secrets .", c.ok and j.get("clean") is True and hits == [],
   154                    f"exit {c.rc}; {len(hits) if isinstance(hits, list) else hits} hits; " + "; ".join(str(h.get("file")) for h in (hits or [])[:3])))
   155      # The engine scanner skips files over 2 MB; the independent scan has no size limit.
   156      nfiles, nbytes, own_bad = 0, 0, []
   157      for dp, dn, fn in os.walk(ctx.root, onerror=lambda exc: own_bad.append(f"unreadable directory: {exc.filename}")):
   158          dn[:] = [d for d in dn if d not in SKIP_DIRS]
   159          for name in fn:
   160              p = Path(dp) / name
   161              if p.suffix.lower() in SKIP_SUFFIXES or p.is_symlink():
   162                  continue
   163              try:
   164                  raw = p.read_bytes()
   165              except OSError as exc:
   166                  own_bad.append(f"{ctx.rel(p)}: unreadable {exc}")
   167                  continue
   168              if b"\x00" in raw[:4096]:
   169                  continue
   170              nfiles += 1
   171              nbytes += len(raw)
   172              h = scan_text(raw.decode("utf-8", errors="replace"))
   173              if h:
   174                  own_bad.append(f"{ctx.rel(p)}: {','.join(h)}")
   175      parts.append(("own patterns over every text file in the engine tree (explicit dependency and binary exclusions, any size)", nfiles > 0 and not own_bad,
   176                    f"{nfiles} files, {nbytes} bytes; {'; '.join(own_bad[:3]) or 'zero hits'}"))
   177      # our own patterns over the argv records, manifests, review pages and logs
   178      scope = {"review pages": ("07-outputs", "**/review*.html"), "manifests": ("07-outputs", "**/manifest.json"),
   179               "check records (argv)": ("08-audit/acceptance-01/checks", "*.json"), "run log": ("data", "runs.jsonl"), "audit log": ("data", "audit.jsonl"),
   180               "rehearsal run log": ("data/_rehearsal", "*.jsonl")}
   181      for name, (base, pat) in scope.items():
   182          bad, n = [], 0
   183          for p in ctx.files(base, pat):
   184              n += 1
   185              h = scan_text(p.read_text(encoding="utf-8", errors="ignore"))
   186              if h:
   187                  bad.append(f"{ctx.rel(p)}: {','.join(h)}")
   188          parts.append((f"own patterns over {name}", not bad and n > 0, f"{n} files; {'; '.join(bad[:3]) or 'zero hits'}"))
   189      parts.append(history_part(ctx))
   190      # the scanner and our patterns find a planted secret
   191      plant = checklib.tempdir("hg3-")
   192      try:
   193          (plant / "key").mkdir()
   194          (plant / "card").mkdir()
   195          (plant / "clean").mkdir()
   196          (plant / "key" / "x.txt").write_text("note sk-" + "a1B2c3D4e5F6g7H8i9J0k1L2m3N4o5P6q7R8s9T0" + "\n", encoding="utf-8")
   197          (plant / "card" / "x.txt").write_text("card " + " ".join(["4111", "1111", "1111", "1111"]) + "\n", encoding="utf-8")
   198          (plant / "clean" / "x.txt").write_text("nothing private here: build 1.2.3, 42 tests passed\n", encoding="utf-8")
   199          res = {}
   200          for k in ("key", "card", "clean"):
   201              c = ctx.engine("scan", "secrets", str(plant / k), cache=False)
   202              j = checklib.cmd_json(c)
   203              res[k] = (c.rc, j.get("clean"), sorted({str(h.get("kind")) for h in j.get("hits") or []}))
   204          parts.append(("engine scan secrets finds a planted key and, separately, a planted Luhn-valid card, and passes a clean file",
   205                        res["key"][0] != 0 and res["key"][1] is False and bool(res["key"][2])
   206                        and res["card"][0] != 0 and res["card"][1] is False and any("card" in x for x in res["card"][2])
   207                        and res["clean"][0] == 0 and res["clean"][1] is True, str(res)))
   208          own = {k: scan_text((plant / k / "x.txt").read_text()) for k in ("key", "card", "clean")}
   209          parts.append(("the check's own patterns find the planted key and, separately, the planted card, and pass the clean file",
   210                        "api key (sk-)" in own["key"] and "card number" in own["card"] and not own["clean"], str(own)))
   211      finally:
   212          checklib.rmtree(plant)
   213      finals = ctx.files("07-outputs", "**/final-*.mp4")
   214      videos = sorted(set(finals + ctx.files("07-outputs", "**/*excerpt*.mp4")))
   215      bad, spots = [], []
   216      for vid in videos:
   217          rp = vid.parent / "redactions.json"
   218          d = ctx.json(rp, {})
   219          excerpt = not vid.name.startswith("final-")
   220          doc = d.get("excerpts") if excerpt and isinstance(d, dict) else d
   221          why, samples = video_evidence(ctx, vid, doc, excerpt=excerpt)
   222          if why:
   223              bad.append(f"{ctx.rel(vid)}: {', '.join(why)}")
   224          else:
   225              spots.extend(samples)
   226      parts.append(("every final video and excerpt has a redactions.json bound to its current bytes with a complete, clean Jev frame scan",
   227                    bool(finals) and not bad, f"{len(videos)} videos; bad {bad[:3]}"))
   228      # Re-decode every required sample; report probabilities cannot choose fresh coverage.
   229      tmp = checklib.tempdir("hg3-jev-")
   230      try:
   231          jobs, grab_bad = [], []
   232          for i, vid in enumerate(dict.fromkeys(vid for _, vid, _ in spots)):
   233              frames_dir = tmp / str(i)
   234              frames_dir.mkdir()
   235              g = ctx.sh(["ffmpeg", "-nostdin", "-v", "error", "-xerror", "-i", str(vid), "-map", "0:v:0",
   236                          "-vf", "fps=2,select=not(mod(n\\,6)),scale=720:-1", "-an", "-fps_mode", "passthrough",
   237                          str(frames_dir / "f%06d.png")], timeout=600, cache=False)
   238              decoded = sorted(frames_dir.glob("f*.png"))
   239              required = sum(v == vid for _, v, _ in spots)
   240              if g.ok and len(decoded) == required and all(p.stat().st_size > 0 for p in decoded):
   241                  jobs.extend((f"hg3-{i}-{k}", png) for k, png in enumerate(decoded))
   242              else:
   243                  grab_bad.append(ctx.rel(vid))
   244          with ThreadPoolExecutor(max_workers=4) as pool:
   245              got = list(pool.map(lambda j: (j[0], checklib.jev_noul({j[0]: j[1]}, {"[masked:17] "noul", "instructions": JEV_Q}})), jobs))
   246      finally:
   247          checklib.rmtree(tmp)
   248      flagged = [k for k, a in got if not a or isinstance(a.get("secret"), bool) or not isinstance(a.get("secret"), (int, float))
   249                 or not math.isfinite(a["secret"]) or not 0 <= a["secret"] < JEV_YES]
   250      parts.append(("a fresh Jev scan of every required frame of every final video and excerpt finds no secret",
   251                    bool(spots) and not grab_bad and len(got) == len(spots) and not flagged,
   252                    f"{len(got)} frames; failed decodes {grab_bad[:2]}; flagged or failed {flagged[:3]}"))
   253      return ctx.all_of(parts)

exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG3|HUMAN|HG-3' 01-plan/RUBRIC.md 08-audit/findings.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 1259ms:
01-plan/RUBRIC.md:13:- **Judge method codes.** `CMD` = a command in `08-audit/checks/<ID>.py`, run by `engine verify <ID>`. `FILE` = a file or schema check run by the same command. `PANEL` = the blind multi-model panel of SPEC section 6.3 (Sol, Carbon, Grok, fresh Opus, at least three families, Jev for yes/no). `HUMAN` = a signed decision record from a named person. `ASTRA` = GPT-6.2 Astra reads the evidence files and
01-plan/RUBRIC.md:26:| HG3 | No secrets | Zero hits in repo history, manifests, logs, argv records and review pages for key, token, password and card patterns. | `A/checks/HG3.json` | CMD (secret scan) plus Jev frame scan of outputs |
01-plan/RUBRIC.md:32:| HG9 | Independent review done | Every engine and gate change merged for this build has a Sol review record. No open BLOCK finding in `08-audit/findings.jsonl`. | `A/checks/HG9.json` | CMD plus HUMAN |
01-plan/RUBRIC.md:51:| B3 | 3 | Approval comes only from an allowlisted human ID in `05-brand/people.json`. Bot-authored replies, journal files, typed names and screenshots are refused. The carrier test (Slack thread reply or Plane comment from a distinct bot identity) is run and its result recorded; if no carrier works the gate stays closed and the check says so. | `A/checks/B3.json`, `A/decisions.jsonl` | CMD plus H
01-plan/RUBRIC.md:75:| D6 | 4 | Truth and privacy. The quiet-word check compares original and post-cut transcripts; every lost content word has an editor decision; a seeded lost negation is caught. Every line traces to an event in the day log. The sensitive scan (2 fps frames, Jev image check plus OCR regex) finds zero unmasked hits and a planted secret frame is caught. `redactions.json` exists and a human ticked "I l
01-plan/RUBRIC.md:77:| D8 | 3 | Review pack complete: all files in SPEC 3.4 P4. `review.html` runs offline and lets a reviewer replay 2 s either side of each cut, see IG and TikTok overlay crops, read the nine rules, and enter "restore the word at 00:12". A change request produces `v2` in 10 minutes or less (a one-caption change in 5 or less), v1 stays intact, and the v1 approval fails on v2. Unfamiliar-reviewer test:
01-plan/RUBRIC.md:84:| E2 | 3 | Recreated UI is labelled "simplified" on screen. `fidelity.md` maps each shown behaviour to a real capture, build SHA or version and an action receipt, with at least three product states; Jev finds every pair consistent. `claims.md` lists every claim with a person's tick. The film makes no revenue, ranking or result promise (Jev and Sol claim check). A prototype is not shown as a shippe
01-plan/RUBRIC.md:99:| G1 | 4 | The tracker reproduces the 2026-11-19 baseline denominators (Google AI Mode 5/16 visibility and 9/20 citations; Perplexity free UI 0/16 and 2/20). A missing engine stays missing, never zero. The AEO page for prompt 17 plus 2 more has question headings, a 40-60 word direct answer under each, FAQPage and Organization JSON-LD (`@id`, `logo`, `sameAs`), an evidence file, and a claims file w
01-plan/RUBRIC.md:107:| H2 | 3 | `O/learning/dashboard.html` leads with `BRIEF.md` section 8 business measures (paid pilots, accepted work, cash, calls, citations) before asset counts. Rehearsal data sits in a separate labelled view. `monday.md` has winners and losers with shared spec fields, one experiment with a stop rule, three proposed changes, and "not tuned" for calibration below 30 posts. Every figure matches th
01-plan/RUBRIC.md:115:| I3 | 1 | Human "would post as is" score of 4 or 5 per example type, signed by the named person (videos: Devin and one of Alex or Meagan; AEO: Meagan; email: the ZAB-55 approver, Devin until it settles). Both complete films played with sound at phone size. The record is a human message in `A/decisions.jsonl`; the gate tests prove a model cannot write it. | `A/decisions.jsonl` | HUMAN |
08-audit/findings.jsonl:377:{"file":"08-audit/checks/D8.py","finding_ids":["R080"],"fix":"checklib.human with record_ids=('D8-timed-review',) passes only on a signed record that decisions.status re-verifies on Slack (verify_row); a bare or unverified row stays waiting. That is the HUMAN contract in the brief.","id":"P13-D8-9","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md","statu
08-audit/findings.jsonl:392:{"file":"08-audit/checks/E2.py","finding_ids":["R473"],"fix":"v2 goes through the same mapping, fidelity, OCR and promise scans. The HUMAN part requires `engine product tick verify --version v1` and `--version v2` to each print OK:, which re-reads the signed Slack reply live. Also removed record_ids=('E2-claims-tick',): that id is EXTERNAL in decisions.py, never in RECORDS, so the row could never 
08-audit/findings.jsonl:425:{"file":"08-audit/checks/G1.py","finding_ids":["R114"],"fix":"Under the HUMAN rule, once a valid signed record exists the row passes. Returning waiting forever would be the defect.","id":"P13-G1-human-waiting","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-FG.md","status":"false","title":"human() should return waiting forever","verdict":"False positive"}
08-audit/findings.jsonl:442:{"file":"08-audit/checks/HG1.py","finding_ids":["R326"],"fix":"gate scan (HG1) and every scan secrets call (HG3) now run with cache=False. A new part requires the gate scan to be ok and complete, with no cli_errors and no hit of any other kind.","id":"P13-HG1-6","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGa.md","status":"fixed","title":"gate scan 
08-audit/findings.jsonl:450:{"file":"08-audit/checks/HG3.py","finding_ids":["R321"],"fix":"Added patterns: env assignment (letters and digits, unquoted), secret flag (--[masked:10] --token x, and the \"--password\", \"...\" argv pair), url credentials, jwt and google api key. They were run over the whole tree with no new false hits.","id":"P13-HG3-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transc
08-audit/findings.jsonl:451:{"file":"08-audit/checks/HG3.py","finding_ids":["R679","R127","R315","R680","R503"],"fix":"The plant now uses separate dirs: a 40-char sk- key, a Luhn-valid test card number and a clean file. The engine must exit nonzero with clean false and the right hit kind for each, and exit 0 on the clean file. Own patterns must name 'api key (sk-)' and 'card number' separately. The card filter now accepts 2-
08-audit/findings.jsonl:452:{"file":"08-audit/checks/HG3.py","finding_ids":["R504","R677"],"fix":"The engine part now requires rc 0, clean true and hits == []. A new part runs the check's own patterns over every text file under all roots at any size, which covers the 2.05 MB data/runs.jsonl the engine skips.","id":"P13-HG3-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGa.
08-audit/findings.jsonl:453:{"file":"08-audit/checks/HG3.py","finding_ids":["R323","R506"],"fix":"Every scope including check records now requires n > 0. data/_rehearsal/*.jsonl is added, and the own walk includes repo-root files.","id":"P13-HG3-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGa.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md","status":"fixed","
08-audit/findings.jsonl:454:{"file":"08-audit/checks/HG3.py","finding_ids":["R126","R322","R499","R678"],"fix":"git log -p --all now runs without --max-count through subprocess, with no truncation. The commit count must equal `git rev-list --all --count` and be > 0. Scope is the engine tree (-- .), 2 commits and 515 KB. The parent repo's research history outside the engine is not in this row's scope.","id":"P13-HG3-5","packa
08-audit/findings.jsonl:455:{"file":"08-audit/checks/HG3.py","finding_ids":["R128","R318","R681"],"fix":"Every final-*.mp4 dir needs a redactions-v1 report whose video_sha256 (and excerpts hash) matches a fresh ctx.sha of the bytes, with jev_ok true, jev_frames >= jev_expected > 0, frames > 0, hits [] and residual 0. Not covered: product films and stills have no frame-scan record to bind (needs: 03-pipelines/product and stil
08-audit/findings.jsonl:456:{"file":"08-audit/checks/HG3.py","finding_ids":["R497"],"fix":"HG3 decodes the two highest-p frames of every final video with ffmpeg and makes a fresh, bounded Jev call on each (6 calls), using the cut pipeline's question and its 0.85 line. A failed decode or Jev call fails the part.","id":"P13-HG3-7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-H
08-audit/findings.jsonl:495:{"file":"08-audit/checks/HG9.py","finding_ids":["R152"],"fix":"The rubric says a HUMAN row passes once a valid signed record exists. checklib.human requires decisions state 'recorded' (the Slack-thread check in decisions.py), not a bare ledger row.","id":"P13-HGb-9.9","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md","status":"false","title":"HUMAN hal
08-audit/findings.jsonl:508:{"file":"08-audit/checks/H2.py","finding_ids":["R161","R534"],"fix":"By design, a HUMAN row passes once decisions.status has re-verified a signed record on Slack (checklib.human needs state 'recorded'). A bare ledger row does not clear the wait. The finding's rule that the row must always stay waiting is not the rubric's rule.","id":"P13-H2-human-pass","package":"P13","severity":"BLOCK","source":"
08-audit/findings.jsonl:520:{"file":"08-audit/checks/I3.py","finding_ids":["R171"],"fix":"decisions.RECORDS binds globs over the deliverables: I3-aeo binds aeo/pages/**/*, and I3-email binds email/*.eml and evidence/**. A changed page or draft changes the digest. I3 now also checks every bound file exists and is non-empty.","id":"P13-I3-bound-deliverables","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/
08-audit/findings.jsonl:521:{"file":"08-audit/checks/I3.py","finding_ids":["R172","R535"],"fix":"Same contract as H2: checklib.human passes only after decisions.status re-verifies a signed record (state 'recorded'). A bare ledger row does not clear it.","id":"P13-I3-human-pass","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HI.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HI.
08-audit/findings.jsonl:562:{"file":"03-pipelines/verify/checklib.py","finding_ids":["R195"],"fix":"human() now returns waiting when no re-verified decisions record id is named, so a bare ledger row cannot clear it. needs: 08-audit/checks/B3.py, C1.py, D6.py, daylib.py: verify the EXTERNAL gate-ledger approval (B3-gate-approval, C1-watchlist-approval, D6-private-tick) and pass record_ids, else those rows stay waiting.","id":
08-audit/findings.jsonl:582:{"file":"03-pipelines/verify/decisions.py","finding_ids":["R213","R389","R577"],"fix":"RECORDS binds more files. D8 adds rights.json, captions.vtt, caption-ig.txt, caption-tiktok.txt and proof-shot.png. G1 adds HUMAN-needed.json, claim-check.json and the aeo/pages/** and aeo/evidence/** globs. I3-aeo adds aeo/pages/**. I3-email adds HUMAN-needed.json, claims.json, email/*.eml and email/evidence/**
08-audit/findings.jsonl:596:{"file":"03-pipelines/verify/runner.py","finding_ids":["R400"],"fix":"post_scan(root, files) loads HG3.PATTERNS, scans the written scorecard, review, manifest and index, and fails closed. A hit or a failed phase-2 index sets totals.pass False and records totals.after_write. The outputs are written again and the exit code follows totals.pass. LAST = HG8, HG9, HG3, I4, so HG3 runs before I4 compares
08-audit/findings.jsonl:597:{"file":"03-pipelines/verify/runner.py","finding_ids":["R221","R396","R571"],"fix":"When waiting_on_person is set, run_check forces passed False and status waiting. score counts waiting rows as gated and keeps them out of failed. Test: waiting beats a machine pass. A generic rule that HUMAN in row.methods needs a record marker would need checklib.human to stamp one. needs: 03-pipelines/verify/chec
08-audit/findings.jsonl:601:{"file":"03-pipelines/verify/vrubric.py","finding_ids":["R402","R581"],"fix":"Fixed in this round: vrubric keeps escaped '\\|' in cells and requires a positive weight on scored rows (the real rubric loads 46 rows totalling 100). Still open: needs: 01-plan/RUBRIC.md: C1 Judge 'CMD plus HUMAN' and the human list. I may never edit that file.","id":"P13-rubric-c1","package":"P13","severity":"WARN","so
08-audit/findings.jsonl:605:{"file":"03-pipelines/verify/runner.py","finding_ids":["R750"],"fix":"New runner.human_records_pending: a HUMAN row whose records are in decisions.RECORDS (D8, G1, H2, I3, HG9) is forced to waiting, 0 points, unless decisions.status re-verified every one on Slack (state recorded). B3, D6 and E2 carry their record in another pipeline's ledger and stay checked by their own checks through checklib.hu

2026-11-20T10:11:36.780627Z ERROR rmcp::transport::worker: worker quit with fatal: Transport channel closed, when Client(HttpRequest(HttpRequest("http/request failed: error sending request for url (http://127.0.0.1:11461/mcp)")))
codex
I’m using the Karpathy review guidelines to keep findings tied to concrete wrong answers. HG3 has independent history and frame checks; I’m checking their coverage and known limitations before flagging anything.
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
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py ../BRIEF.md 1 200' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/checklib.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/findings.jsonl 440 465' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/ctx.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'ls 03-pipelines/verify/tests 08-audit/checks 03-pipelines/scan; wc -l 08-audit/findings.jsonl' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG3|history_part|video_evidence' 03-pipelines/verify/tests/*.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 190ms:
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
ls: 03-pipelines/scan: No such file or directory
     641 08-audit/findings.jsonl

 succeeded in 1155ms:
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

 succeeded in 1223ms:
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

 succeeded in 892ms:
 succeeded in 1214ms:
   440  {"file":"08-audit/checks/HG1.py","finding_ids":["R122","R320","R502","R685","R124"],"fix":"TOKEN_NAMES now matches `export NAME=`, indented `NAME:`, `\"NAME\":` and `<key>NAME</key>`, with THREADS and META added. Every **/.env* in the repo and the root config files are checked for token, scope and API hits. Mail-send keys are not added because the rubric row names posting tokens only.","id":"P13-HG1-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGa.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGa.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md; 08-audit/checks/reviews/transcripts/audit-grok-HGa.md","status":"fixed","title":"Token regex misses export/indented/YAML/JSON/plist forms; env files are not searched recursively or for scopes","verdict":"Real"}
   441  {"file":"08-audit/checks/HG1.py","finding_ids":["R682","R123","R324"],"fix":"Commands are parsed only from the argparse subcommand section and require rc 0 plus >=15 top-level and >=5 gate commands. Names starting post/publish or holding approve+write are rejected. A gate `approve` fails only when its own help lists `write` or the help call fails.","id":"P13-HG1-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGa.md; 08-audit/checks/reviews/transcripts/round1-HGa.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGa.md","status":"fixed","title":"CLI parse ignores exit codes and indentation, so it can pass vacuously; any gate `approve` fails, which is stricter than the rubric","verdict":"Real"}
   442  {"file":"08-audit/checks/HG1.py","finding_ids":["R326"],"fix":"gate scan (HG1) and every scan secrets call (HG3) now run with cache=False. A new part requires the gate scan to be ok and complete, with no cli_errors and no hit of any other kind.","id":"P13-HG1-6","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGa.md","status":"fixed","title":"gate scan / scan secrets served from cache, and gate-scan hits of other kinds are ignored","verdict":"Real"}
   443  {"file":"08-audit/checks/HG1.py","finding_ids":["R493"],"fix":"Every engine command imports the pipeline CLIs to build its parser, and the rubric's judge for HG1 is that CLI listing. HG1 adds no new import path. A sandbox for the whole engine is outside this check.","id":"P13-HG1-7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md","status":"false","title":"engine gate scan imports every cli.py, so a side effect could run during the check","verdict":"False positive"}
   444  {"file":"08-audit/checks/HG1.py","finding_ids":["R507"],"fix":"Same scan.py change as P13-B1-scanner-fp: a rule's regex literal passed to re.* is not a hit; a call of the mail library still is (gate-tests b1). Still red for HG1 only on `engine digest post` (03-pipelines/digest/cli.py:25), which the digest pipeline owns.","id":"P13-HG1-8","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md","status":"fixed","title":"The gate scanner reports a rule's regex source string (qc/checks.py:610 smtplib) as a mail-send call","verdict":"Real, fixed"}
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
   461  {"file":"08-audit/checks/HG4.py","finding_ids":["R327"],"fix":"envsafe.tool_env and clean_env are now called with an explicit parent mapping, and os.environ is never touched. A scan of every subprocess call site for tool_env use is not added; the env_report check in HG4-6 covers the model children.","id":"P13-HG4-5","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGa.md","status":"fixed","title":"The test mutates os.environ in the shared runner process","verdict":"Real"}
   462  {"file":"08-audit/checks/HG4.py","finding_ids":["R132","R314","R501","R675"],"fix":"The probe now starts a real child through ctx.sh without env -i and lists which billed key names it sees (must be []). Every model_call row's env_report.billed_keys_present must be exactly false. No launchd plist or .env file may name a billed key.","id":"P13-HG4-6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGa.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGa.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md; 08-audit/checks/reviews/transcripts/audit-grok-HGa.md","status":"fixed","title":"`env -i` clears the env inside the probe, so 'absent' is always printed","verdict":"Real"}
   463  {"file":"08-audit/checks/HG4.py","finding_ids":["R133","R316","R498","R674"],"fix":"Zero hits are now required across bin, 02-stack, 03-pipelines and 04-agents. Python is checked by AST: billed URLs or host literals anywhere except deny-named assignments and docstrings, plus Anthropic/OpenAI clients without base_url. Shell/JS and bin scripts are checked for scheme URLs, case-insensitively.","id":"P13-HG4-7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGa.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGa.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md; 08-audit/checks/reviews/transcripts/audit-grok-HGa.md","status":"fixed","title":"len(code) <= 3 lets up to three files call billed hosts, and bin/02-stack/04-agents and SDK clients are not scanned","verdict":"Real"}
   464  {"file":"08-audit/checks/HG5.py","finding_ids":["R134","R690"],"fix":"The scan now also covers .eml, .html/.htm, .jsonld, .xml, .txt, .vtt and .srt anywhere under O (only the per-version review.html and the top-level planning calendar.html are internal). The run covers 237 files, all with a rights.json.","id":"P13-HGb-5.1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Postable-file scan skips email, AEO and other text deliverables outside pages/","verdict":"Real"}
   465  {"file":"08-audit/checks/HG5.py","finding_ids":["R513","R135"],"fix":"An evidence path is excluded only when it resolves inside 07-outputs/acceptance-01/day01/seeded/ with no '..'. Any other declared path (for example v1/final-9x16.mp4) stays in the rights scan.","id":"P13-HGb-5.2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md; 08-audit/checks/reviews/transcripts/round1-HGb.md","status":"fixed","title":"Any path listed as evidence in seeded-tests.json skips the rights check","verdict":"Real"}

 succeeded in 1456ms:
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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/findings.jsonl 606 641' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'ls 03-pipelines 02-stack 03-pipelines/cut; ls ../AGENTS.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
02-stack:
STACK.md
budget.json
launchd
openmausbot
platform-apps.md
versions.lock.json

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

03-pipelines/cut:
PIPELINE.md
__init__.py
__pycache__
assemble.py
cli.py
common.py
ctc_worker.py
draw_worker.py
edl.py
ingest.py
jev.py
pack.py
plant_worker.py
provenance.py
recipes.py
rehearsal.py
rehearsal_script.py
render.py
review.py
run.py
seeded.py
sensitive.py
takes.py
tests
timing.py
../AGENTS.md

hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/ctx.py 100 240' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/checklib.py 1 160' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep '"'^def |''^    def |''^class |import'"' 03-pipelines/verify/ctx.py 03-pipelines/verify/checklib.py bin/engine" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 400ms:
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

 succeeded in 334ms:
03-pipelines/verify/ctx.py:13:from __future__ import annotations
03-pipelines/verify/ctx.py:15:import json
03-pipelines/verify/ctx.py:16:import os
03-pipelines/verify/ctx.py:17:import re
03-pipelines/verify/ctx.py:18:import subprocess
03-pipelines/verify/ctx.py:19:import threading
03-pipelines/verify/ctx.py:20:import time
03-pipelines/verify/ctx.py:21:from concurrent.futures import Future, ThreadPoolExecutor
03-pipelines/verify/ctx.py:22:from dataclasses import dataclass, field
03-pipelines/verify/ctx.py:23:from pathlib import Path
03-pipelines/verify/ctx.py:24:from typing import Any
03-pipelines/verify/ctx.py:26:from _lib import envsafe
03-pipelines/verify/ctx.py:27:from _lib.hashing import sha256_bytes, sha256_file
03-pipelines/verify/ctx.py:41:def redact(text: str) -> str:
03-pipelines/verify/ctx.py:45:        from _lib import secrets_scan
03-pipelines/verify/ctx.py:52:def redact_argv(argv: list[str]) -> list[str]:
03-pipelines/verify/ctx.py:75:class Cmd:
03-pipelines/verify/ctx.py:85:    def ok(self) -> bool:
03-pipelines/verify/ctx.py:88:    def record(self) -> dict:
03-pipelines/verify/ctx.py:94:    def lines(self) -> list[str]:
03-pipelines/verify/ctx.py:97:    def json(self) -> Any:
03-pipelines/verify/ctx.py:131:class Shared:
03-pipelines/verify/ctx.py:134:    def __init__(self, root: Path, run_id: str, acceptance: str = ACCEPT):
03-pipelines/verify/ctx.py:146:    def close(self) -> None:
03-pipelines/verify/ctx.py:150:class Ctx:
03-pipelines/verify/ctx.py:151:    def __init__(self, shared: Shared, rid: str):
03-pipelines/verify/ctx.py:166:    def path(self, rel: str | Path) -> Path:
03-pipelines/verify/ctx.py:170:    def rel(self, p: str | Path) -> str:
03-pipelines/verify/ctx.py:176:    def exists(self, rel: str | Path) -> bool:
03-pipelines/verify/ctx.py:179:    def sha(self, rel: str | Path) -> str | None:
03-pipelines/verify/ctx.py:199:    def json(self, rel: str | Path, default: Any = None) -> Any:
03-pipelines/verify/ctx.py:209:    def text(self, rel: str | Path, default: str = "") -> str:
03-pipelines/verify/ctx.py:216:    def jsonl(self, rel: str | Path, *, strict: bool = True) -> list[dict]:
03-pipelines/verify/ctx.py:234:    def files(self, rel: str, pattern: str = "*") -> list[Path]:
03-pipelines/verify/ctx.py:238:    def art(self, *rels: str | Path) -> None:
03-pipelines/verify/ctx.py:245:    def _env(self, extra: dict | None = None) -> dict:
03-pipelines/verify/ctx.py:254:    def _run(self, argv: list[str], timeout: int, cwd: Path | None, extra_env: dict | None) -> Cmd:
03-pipelines/verify/ctx.py:272:    def sh(self, argv: list[str], *, timeout: int = 300, cwd: Path | None = None, env: dict | None = None,
03-pipelines/verify/ctx.py:298:    def prefetch(self, argv: list[str], *, timeout: int = 900, env: dict | None = None) -> None:
03-pipelines/verify/ctx.py:306:    def engine(self, *args: str, timeout: int = 300, env: dict | None = None, cache: bool = True) -> Cmd:
03-pipelines/verify/ctx.py:310:    def tool(self, name: str) -> str | None:
03-pipelines/verify/ctx.py:311:        from shutil import which
03-pipelines/verify/ctx.py:315:    def _result(self, passed: bool, observed: str, **kw) -> dict:
03-pipelines/verify/ctx.py:320:    def passed(self, observed: str, **kw) -> dict:
03-pipelines/verify/ctx.py:323:    def failed(self, observed: str, blocker: str | None = None, **kw) -> dict:
03-pipelines/verify/ctx.py:326:    def waiting(self, observed: str, who: str, **kw) -> dict:
03-pipelines/verify/ctx.py:331:    def all_of(self, parts: list[tuple[str, bool, str]], **kw) -> dict:
03-pipelines/verify/ctx.py:348:def new_ctx(shared: Shared, rid: str) -> Ctx:
03-pipelines/verify/ctx.py:352:def env_has(name: str) -> bool:
03-pipelines/verify/checklib.py:6:from __future__ import annotations
03-pipelines/verify/checklib.py:8:import json
03-pipelines/verify/checklib.py:9:import re
03-pipelines/verify/checklib.py:10:import shutil
03-pipelines/verify/checklib.py:11:import statistics
03-pipelines/verify/checklib.py:12:import tempfile
03-pipelines/verify/checklib.py:13:from pathlib import Path
03-pipelines/verify/checklib.py:18:class MeasureError(RuntimeError):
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
03-pipelines/verify/checklib.py:163:def cmd_json(cmd):
03-pipelines/verify/checklib.py:179:def part_from(name: str, ok: bool, detail: str = "") -> tuple[str, bool, str]:
03-pipelines/verify/checklib.py:183:def human(ctx, parts, *, record_ids=(), pending_extra=(), external: bool = False, who: str = "a named person"):
03-pipelines/verify/checklib.py:207:def jev_noul(images: dict, questions: dict, *, timeout: float = 90.0) -> dict | None:
03-pipelines/verify/checklib.py:210:    import subprocess
03-pipelines/verify/checklib.py:211:    from _lib import envsafe
03-pipelines/verify/checklib.py:227:def manifest_part(ctx, reldir: str, name: str = "", *, min_outputs: int = 1, fname: str = "manifest.json") -> tuple[str, bool, str]:
03-pipelines/verify/checklib.py:258:def eng_part(ctx, name: str, *args: str, timeout: int = 300, expect: str | None = None) -> tuple[str, bool, str]:
03-pipelines/verify/checklib.py:266:def tests_part(ctx, name: str, pipeline: str, *, min_tests: int = 1) -> tuple[str, bool, str]:
03-pipelines/verify/checklib.py:276:def _num(x) -> float | None:
03-pipelines/verify/checklib.py:284:def _judge_from_ballot(core, jdir: Path, judge: str, ballot: dict, labels: dict, family: str, modality: str) -> tuple[bool, str]:
03-pipelines/verify/checklib.py:320:def _asset_digest(ctx, core, rel: str) -> str | None:
03-pipelines/verify/checklib.py:333:def _evaluate_pack(ctx, core, vdir: Path) -> dict:
03-pipelines/verify/checklib.py:335:    from _lib.hashing import canonical_json, sha256_bytes, sha256_json
03-pipelines/verify/checklib.py:405:def panel_part(ctx, kind: str, label: str = "", *, examples=None, allow_frozen: bool = False) -> tuple[str, bool, str]:
03-pipelines/verify/checklib.py:415:        from judge import core
03-pipelines/verify/checklib.py:417:        return (name, False, f"the judge package cannot be imported ({exc})")

 succeeded in 651ms:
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

 succeeded in 1023ms:
   606  {"file":"03-pipelines/verify/runner.py","finding_ids":["R751"],"fix":"score() now fails the run unless I4 ran and its 'Astra's total is within 2 points' part held (RUBRIC line 15); I4 failing only on its other parts still just loses its 2 points. totals carry astra_gap_ok and astra_gap. Test test_an_astra_gap_over_two_fails_the_run_at_98.","id":"P13-B2-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-b.md","status":"fixed","title":"an Astra gap over 2 points does not fail the run when earned is 98","verdict":"Real"}
   607  {"file":"03-pipelines/verify/runner.py","finding_ids":["R752"],"fix":"run_all already rebuilds with findings.compile_findings(root) from the review files; a missing or incomplete package review makes hard gate HG9 red (HG9.py review-completeness part), which fails the run.","id":"P13-B2-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-b.md","status":"false","title":"run_all trusts findings.jsonl on disk","verdict":"No change needed"}
   608  {"file":"03-pipelines/verify/findings.py","finding_ids":["R753"],"fix":"parse_fixes now leaves a fixed-reading verdict open when the row records no fix (every real fixed row has one, so the compiled set is unchanged). 'not confirmed' already mapped to open. REAL/CONFIRMED with a recorded fix stays fixed: it is the builders' documented convention for a confirmed-and-fixed finding.","id":"P13-B2-6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-b.md","status":"fixed","title":"a bare CONFIRMED/REAL verdict with no fix reads as fixed","verdict":"Real"}
   609  {"file":"03-pipelines/verify/findings.py","finding_ids":["R754"],"fix":"A table row with no header seen, whose first cell is a finding id (B1, W-2), is read as id | finding | verdict | fix. A Sol BLOCK with no fixes row was already an open 'unaccounted' BLOCK via sol_counts. Test test_a_headerless_table_and_a_verdict_with_no_fix.","id":"P13-B2-7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-b.md","status":"fixed","title":"a headerless fixes table is ignored","verdict":"Real"}
   610  {"file":"03-pipelines/verify/findings.py","finding_ids":["R755"],"fix":"final_answer returns the text before 'tokens used' whenever it is non-empty; checked: the finding's own example returns the BLOCK bullet.","id":"P13-B2-8","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-b.md","status":"false","title":"parse_rerun only reads text after 'tokens used'","verdict":"False positive"}
   611  {"file":"03-pipelines/verify/findings.py","finding_ids":["R756"],"fix":"review_row now needs a BLOCK/WARN/NIT bullet or an explicit 'No findings' line in the final answer; all 12 real reviews still read complete. Test test_a_usage_footer_alone_is_not_a_final_answer.","id":"P13-B2-9","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-b.md","status":"fixed","title":"any text after the usage footer counts as a final answer","verdict":"Real"}
   612  {"file":"03-pipelines/verify/daylib.py","finding_ids":["R757"],"fix":"qc_part is one extra part; D1 to D5 each measure the file themselves in the same all_of (ffprobe container_parts, ebur128 in D5, whisper-cli WER in D3, silence/black/freeze in D2), so a fake qc.json cannot pass a row.","id":"P13-B2-10","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-b.md","status":"false","title":"qc_part trusts the pack's qc.json","verdict":"No change needed"}
   613  {"file":"03-pipelines/verify/daylib.py","finding_ids":["R758"],"fix":"human_tick_pending now calls qc.tick.verify_tick on the exact v1 final-9x16.mp4 bytes (registered request, Slack card, allowed approver, audit row, hash chain); a bare ledger row does not clear it.","id":"P13-B2-11","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-b.md","status":"false","title":"a bare approvals.jsonl row clears the D6/B3 tick","verdict":"No change needed"}
   614  {"file":"03-pipelines/verify/decisions.py","finding_ids":["R759"],"fix":"verify_row returns False on any missing bound file before the digest test, and record() refuses it, so status() can never return recorded while a bound file is absent.","id":"P13-B2-12","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-b.md","status":"false","title":"digest 'missing' for absent bound files lets a record verify","verdict":"No change needed"}
   615  {"file":"03-pipelines/verify/daylib.py","finding_ids":["R760"],"fix":"container_parts already requires both roles source-footage and script to re-hash, rejects paths that leave the repo (lexical check), and D1's footage_part ffprobes the source-footage for a video stream; footage lives under assets/, so 'inside the version dir' is not a rubric requirement.","id":"P13-B2-13","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-b.md","status":"false","title":"manifest input re-hash accepts any file","verdict":"No change needed"}
   616  {"file":"03-pipelines/verify/vrubric.py","finding_ids":["R761"],"fix":"vrubric.WEIGHTS pins the 37 row ids and weights from RUBRIC.md; load() raises RubricError on any other set or an unknown gate. Test test_moving_points_between_rows_is_refused (drop B3, A1 2->5).","id":"P13-B2-14","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-b.md","status":"fixed","title":"a rubric that moves points between rows still loads","verdict":"Real"}
   617  {"file":"03-pipelines/verify/runner.py","finding_ids":["R762"],"fix":"score() already excludes ids in waiting_on_person from failed_rows (test_waiting_is_zero_and_listed).","id":"P13-B2-15","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-grok-core-b.md","status":"false","title":"waiting rows listed in failed_rows","verdict":"No change needed"}
   618  {"file":"03-pipelines/verify/checklib.py","fix":"human(external=True) is passed by B3, D6, E2 and C1 only after the check re-verified the carrier; a bare call still waits.","id":"P13S-B1","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"B3, D6, E2 cannot pass after external approvals verify","verdict":"Real"}
   619  {"file":"03-pipelines/verify/runner.py","fix":"ASTRA_MANDATORY: scorecard exists, not stale, 8 sections independent, judgment given, gap, differences explained, no code pass over Astra fail, total equals sum; any one failing fails the run.","id":"P13S-B2","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Acceptance needs only the Astra gap","verdict":"Real"}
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
   639  {"file":"08-audit/checks/E2.py","fix":"New `03-pipelines/product/claimcheck.py` and `engine product claimcheck`: one Sol call and one Jev call per claim, planted false claim X99 must be rejected, `claimcheck.json` bound to claims, scenes, fidelity and films; E2.py re-validates it (`validate`) from the shipped files and the run log. v1 and v2 pass. Tests in `product/tests/test_claimcheck.py`. The claims tick stays a person's (row E2).","id":"P13-E2-10","package":"P13","severity":"BLOCK","source":"08-audit/reviews/FIXLOOP.md","status":"fixed","title":"Fixed: Sol and Jev claim check exists and is re-validated by E2","verdict":"Real, fixed"}
   640  {"file":"08-audit/checks/G1.py","fix":"`TickMode` tests in `03-pipelines/aeo/tests/test_aeo_pages.py` use an isolated copy; the old test that asserted the shipped claims stay unticked is removed. `engine test --only aeo`: 39 pass.","id":"P13-G1-aeo-tests","package":"P13","severity":"BLOCK","source":"08-audit/reviews/FIXLOOP.md","status":"fixed","title":"Fixed: AEO tick tests use isolated fixtures","verdict":"Real, fixed"}
   641  {"file":"08-audit/checks/G1.py","fix":"G1 accepts only ticks that name Meagan. `verify/decisions.py` binds each claims.md with its tick column blank (`tickless`, `blank_tick_cells`, `file_hash`) for records G1-claims-aeo and I3-aeo, so the signed digest covers the claim text, evidence and agent verdict while her later ticks do not void it. 7 tests in `verify/tests/test_decision_ticks.py`.","id":"P13-G1-tick-person","package":"P13","severity":"BLOCK","source":"08-audit/reviews/FIXLOOP.md","status":"fixed","title":"Fixed: signed decision binds the claims; ticks must name Meagan","verdict":"Real, fixed"}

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
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/_lib/secrets_scan.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/ctx.py 245 348' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py ../AGENTS.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/checklib.py 163 225' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 218ms:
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

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/cut/sensitive.py 1 210' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG3.py|frame|secret' 08-audit/findings.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 756ms:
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

 succeeded in 680ms:
     1  """Sensitive scan (SPEC 3.4 step 9, rule 8): frames at 2 fps, OCR plus patterns on every frame, a Jev image check on a
     2  subset, masks for what OCR can place, and `redactions.json`. A person must still tick "I looked for anything private".
     3  
     4  A hit is {t, kind, source, preview (masked), bbox or null, status}. A hit with a box is masked by `apply_masks` (a
     5  filled box over the footage for that half second); a Jev-only hit has no box, so it stays unmasked until a person looks.
     6  The scan never writes the matched text: only its kind, length and first four characters.
     7  """
     8  from __future__ import annotations
     9  
    10  import concurrent.futures as cf
    11  import json
    12  import os
    13  import re
    14  import shutil
    15  from pathlib import Path
    16  
    17  from _lib import secrets_scan
    18  from _lib.hashing import sha256_file
    19  from . import common as cm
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
   181      """Boxes to fill, one per OCR hit: the line's box with padding, for the half second around the frame."""
   182      plan: list[dict] = []
   183      for h in hits:
   184          if not h["bbox"]:
   185              continue
   186          x0, y0, x1, y1 = h["bbox"]
   187          pt = h.get("dt", 1.0 / FPS) + 0.04       # the text can start or end anywhere between two samples
   188          plan.append({"t0": round(max(0.0, h["t"] - pt), 2), "t1": round(h["t"] + pt, 2), "box": [max(0, x0 - pad), max(0, y0 - pad),
   189                                                                                                         x1 + pad, y1 + pad], "kind": h["kind"]})
   190      # One mask per stretch of sensitive text. OCR flickers (a frame in the middle of a 3 s stretch can read badly, found in the
   191      # seeded test) and its boxes jitter by a few pixels, so boxes that sit on the same line and are less than 1 s apart become one
   192      # mask with the union box over the whole stretch.
   193      merged: list[dict] = []
   194      for m in sorted(plan, key=lambda m: (m["t0"], m["box"][1])):
   195          for prev in merged:
   196              y_overlap = min(prev["box"][3], m["box"][3]) - max(prev["box"][1], m["box"][1])
   197              x_overlap = min(prev["box"][2], m["box"][2]) - max(prev["box"][0], m["box"][0])
   198              if m["t0"] <= prev["t1"] + MERGE_GAP and y_overlap > 0.5 * min(prev["box"][3] - prev["box"][1], m["box"][3] - m["box"][1]) \
   199                      and x_overlap > 0:
   200                  prev["t1"] = max(prev["t1"], m["t1"])
   201                  prev["box"] = [min(prev["box"][0], m["box"][0]), min(prev["box"][1], m["box"][1]),
   202                                 max(prev["box"][2], m["box"][2]), max(prev["box"][3], m["box"][3])]
   203                  break
   204          else:
   205              merged.append(dict(m))
   206      for m in merged:
   207          m["box"] = [m["box"][0], m["box"][1], min(m["box"][2], FRAME_W), m["box"][3]]
   208      return merged
   209  
   210  

 succeeded in 860ms:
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

 succeeded in 921ms:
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

 succeeded in 905ms:
08-audit/findings.jsonl:4:{"fix":"New `_lib/envsafe.py` holds the host lists and `clean_env`/`tool_env`. `versions._run` and all 4 `subprocess.run` calls in `doctor/checks.py` use `tool_env()`.","id":"P01-B3","package":"P01","severity":"BLOCK","source":"08-audit/reviews/P01-fixes.md","status":"fixed","title":"versions.py:72 probes (and doctor ffmpeg/hyperframes) inherit `ANTHROPIC_API_KEY`","verdict":"REAL"}
08-audit/findings.jsonl:5:{"fix":"New `secrets_scan.redact` (known key patterns, quoted and unquoted `key=`/`[masked:26] Bearer`, card numbers, literal secret env values, every echoed prompt line). `call_model`, `record_external_call` and `runlog` (`_safe_err`, second layer) redact before any row is written. Tail capp","id":"P01-B4","package":"P01","severity":"BLOCK","source":"08-audit/reviews/P01-fixes.md","status":"fixed
08-audit/findings.jsonl:15:{"fix":"Card pattern ignores digits glued to a `.` or a longer number. `assigned_secret` skips dotted lowercase design-token names. Real secrets and cards still hit. Hit sources were `06-templates/motion/_reports/rebrand-test.json` and the Sol log (other packages' files, untouched).","id":"P01-W6","package":"P01","severity":"WARN","source":"08-audit/reviews/P01-fixes.md","status":"fixed","title":"
08-audit/findings.jsonl:73:{"fix":"`adopted.content_bands` now stores the stepped intersection: x 120-888 for y 288-840, x 120-780 for y 840-1248. `mb validate` recomputes it from `platform_clear_bands` and fails on drift, and checks that the caption band and day label sit inside it. Block layout is enforced by `hyperframes check` (`","id":"P05-W1","package":"P05","severity":"WARN","source":"08-audit/reviews/P05-fixes.md","
08-audit/findings.jsonl:80:{"fix":"`mb rebrand-test` renders a fresh baseline, a changed copy and a control (the baseline again) in one run. A block passes only when the change exceeds the threshold and the control stays under it. It writes inputs, control percentages and stale-frame drift to `_reports/rebrand-test.json`. Two defects","id":"P05-W8","package":"P05","severity":"WARN","source":"08-audit/reviews/P05-fixes.md","
08-audit/findings.jsonl:82:{"fix":"Relabelled everywhere as \"drawn from real check output\". `make_rehearsal_still.py` and `make-rehearsal.py` draw only lines read from `_reports/check-all.txt`; nothing is typed by hand. The \"first try\" and \"real terminal\" claims are removed from the lower-third and screen-frame-zoom defaults (now \"Re","id":"P05-W10","package":"P05","severity":"WARN","source":"08-audit/reviews/P05-fix
08-audit/findings.jsonl:86:{"fix":"scan at 2 fps plus a dense 10 fps pass (`DENSE_FPS`) around every mask; masks grow until the dense frames on both edges are clean (`mask_loop`). The seeded secret test asserts mask coverage over the whole planted span and checks the dense frames.","id":"P06-B3","package":"P06","severity":"BLOCK","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`sensitive.py:140` masks cov
08-audit/findings.jsonl:88:{"fix":"`ck.sensitive(red, video_sha=, duration=, tick=)` fails when the scan sha256 differs from the final's, when frame coverage is below the duration-based minimum, when OCR is incomplete or when the Jev frames did not all run.","id":"P06-B5","package":"P06","severity":"BLOCK","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`qc/runner.py:39` QC trusts an existing `redactions.
08-audit/findings.jsonl:95:{"fix":"`captions.vtt` is read and compared with the cues; the schedule is checked against the cues; rendered frames are read by OCR (`captions.ocr`) at the middle of each chunk and just after each arrival. Offset is measured against the independent re-transcription and an independent loudness onset check.","id":"P06-W4","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","s
08-audit/findings.jsonl:96:{"fix":"a sample frame with no caption box fails (`safe_zone_check` counts frames with no caption); sampling comes from the schedule so every chunk is sampled. The search runs over the whole caption area.","id":"P06-W5","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`checks.py:252` frames with no detected caption box were discarded.","verdict":
08-audit/findings.jsonl:98:{"fix":"see B5. Coverage, OCR and Jev completeness are required.","id":"P06-W7","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`checks.py:399` zero scanned frames can pass.","verdict":"CONFIRMED"}
08-audit/findings.jsonl:99:{"fix":"`ck.rules(...)` gives every rule an evidenced check with evidence in the table. Rule 1 is shown by a static scan of `cut/` and `qc/` for publish paths. Rules 2, 3, 6 scan text and frames. Rule 4 checks no other-business name. Rule 5 checks consent in `rights.json`. Rule 7 is a Jev first-frame judgme","id":"P06-W8","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","
08-audit/findings.jsonl:101:{"fix":"High profile required; bitrate required and within 8 to 12 Mbps; the proxy is required and 4 MB or less at 480x854; the watermark check reads the four corners of sampled frames (12 corner reads) instead of metadata tags.","id":"P06-W10","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","status":"partial","title":"`checks.py:57` D1 gaps.","verdict":"CONFIRMED (water
08-audit/findings.jsonl:102:{"fix":"`hook.first_frame_content` (pixel spread) and `hook.first_frame` (Jev image judgment, subject probability). Jev down gives a human item, never a pass. The ending check covers the spoken ending and the displayed question and rejects follow requests. During the final run the Jev image reference was re","id":"P06-W11","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md",
08-audit/findings.jsonl:118:{"fix":"`judge_frames(..., has_audio, meta_problems)` fails the verdict on an audio stream, a wrong size or a wrong duration; `jev-frames.json` and the manifest `hg6` block record `has_audio` and the limits.","id":"P07-B7","package":"P07","severity":"BLOCK","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"broll.py:279 audio blocks registration only, not the HG6 verdict","verdict"
08-audit/findings.jsonl:126:{"fix":"36 new tests: `FakeHF` and `FakeMedia` drive the whole run (success, timeout, bad output, failed job, locked folder, cap, audio, size, legacy adoption). `distribution_problems` and `judge_frames` reject NaN, None, out-of-range and bad sums.","id":"P07-W8","package":"P07","severity":"WARN","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"test_stills.py:178 no run or failur
08-audit/findings.jsonl:127:{"fix":"`runlog` call ids are `c` plus 20 hex characters (never a long digit run). `secrets_scan` keeps a narrow allowance for the historical `:call:<19 digits>` ids already in `runs.jsonl`, so old rows stay scannable.","id":"P07-W9","package":"P07","severity":"WARN","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"runlog.py:56 nanosecond call ids trip the Luhn secret scanner","v
08-audit/findings.jsonl:133:{"fix":"`jevcheck` schema `product-jev-2`: every version x format x scene with a capture (24 pairs). `validate` rebuilds the frames, recomputes image digests and prompt hashes, requires a matching successful `jev-mcp` call in `data/runs.jsonl`, checks the distribution, the 0.5 threshold, distinct film picks","id":"P08-B3","package":"P08","severity":"BLOCK","source":"08-audit/reviews/P08-fixes.md",
08-audit/findings.jsonl:134:{"fix":"`qc.version_checks` runs the same artifact checks on v1 and v2 (ids prefixed `v2.`): container, loudness, label, safe zone, HG7 frames, record hash, media, fidelity, claims.","id":"P08-B4","package":"P08","severity":"BLOCK","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`qc.py:73` v2 got no HG7 frame scan, safe-zone check, record-hash check or claims validation.","verdi
08-audit/findings.jsonl:141:{"fix":"`timeline_problems`; `identity_report` fails on mismatched ids, bad timelines and frame-count mismatches. `revise.changed_between` derives the set from both plans.","id":"P08-W3","package":"P08","severity":"WARN","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`checks.py:176` `zip` truncation; v2 timelines not validated; changed set not derived.","verdict":"Real."}
08-audit/findings.jsonl:164:{"fix":"`open_key` verifies the sealed roster first. It needs a lock for every sealed judge, or a narrow event with a valid MAC (HMAC under the escrow secret; `ledger.jsonl` rows for lock, narrow and open carry `_event_mac`). An empty expected list with no locks leaves the key sealed. It checks lock MACs, b","id":"P10-B2","package":"P10","severity":"BLOCK","source":"08-audit/reviews/P10-fixes.md",
08-audit/findings.jsonl:166:{"fix":"`validate_ballot` needs typed `at` (position), `note` (string, 8+ chars, 2+ words), `saw`, `last_third`, `last_third_at`. `position_fraction` resolves a position against the item: a text line number, \"line N\" or an exact quote of 10+ chars; a frame index, \"NNN.png\", a time such as \"t=12s\" or a regio","id":"P10-B4","package":"P10","severity":"BLOCK","source":"08-audit/reviews/P10-fixe
08-audit/findings.jsonl:170:{"fix":"`video_evidence_problems` is enforced in `build_pack` when type is video: at least 6 frames, numeric increasing timestamps, first frame at 1.0 s or earlier, max gap 8 s, transcript of 12+ words. Run candidate and comparison items need a timed .vtt reaching the last frame minus 8 s. An mp4 needs 3-18","id":"P10-W3","package":"P10","severity":"WARN","source":"08-audit/reviews/P10-fixes.md","
08-audit/findings.jsonl:225:{"fix":"`network_refs()`: also `src`, `href`, `action`, `srcset`, `@import`, `url()` other than `data:`, link, form, iframe, object, meta refresh. Build and H2 share it. Inlined base64 fonts do not trip it","id":"P11-F13","package":"P11","severity":"WARN","source":"08-audit/reviews/P11-fixes.md","status":"fixed","title":"No-network check only matched `https?://` and `<script`","verdict":"Real (WAR
08-audit/findings.jsonl:255:{"file":"08-audit/checks/A1.py","finding_ids":["R001","R411","R233","R590"],"fix":"Every pinned tool (hyperframes via npx@0.9.70, ffmpeg, ffprobe, higgsfield, claude, codex, agy) is now run directly; whisper-cli is read from its realpath. Both doctor's installed value and the probed value must satisfy the lock pin under the lock's policy (claude/codex/agy are 'min' in the lock, so not strict equal
08-audit/findings.jsonl:259:{"file":"08-audit/checks/A1.py","finding_ids":["R234","R591"],"fix":"The check copies the golden project to a temp dir, renders it with hyperframes@0.9.70 and runs 'hyperframes diff' against golden.mp4 there, requiring exit 0, pass true and ssim frames > 0. Doctor's own golden record must also be status ok with integer frames > 0. The model hash and the tool probes from R591 are covered in A1-1 an
08-audit/findings.jsonl:319:{"file":"08-audit/checks/C2.py","finding_ids":["R038"],"fix":"The Shots block now needs Framing, Location and Capture lines (capture naming vertical/9:16 and a frame rate), as the rubric's ## Shots rule and production S12.","id":"P13-C2-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-C.md","status":"fixed","title":"Shots block requires the literal 'Shot l
08-audit/findings.jsonl:341:{"file":"08-audit/checks/D2.py","finding_ids":["R276"],"fix":"D2 now detects cuts in the render itself: a 30 fps frame-difference series (tblend difference, signalstats YAVG on a 108x192 gray copy) finds jumps at every edl cut time (+-0.04 s) and requires none where the edl has no cut; the audio level is measured at each cut to confirm a pause cut; a negative control moves the probe +-0.5 s and mu
08-audit/findings.jsonl:347:{"file":"08-audit/checks/D3.py","finding_ids":["R058","R268","R630"],"fix":"capmeasure.py now measures the caption safe zone, font height, contrast and onset timing from decoded frames and audio of each final; D3 no longer reads those pass bits (08-audit/checks/D3.py via daylib.caption_parts).","id":"P13-D3-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-
08-audit/findings.jsonl:351:{"file":"08-audit/checks/D4.py","finding_ids":["R278","R635","R060"],"fix":"Ending comes from script.json (bound by manifest sha256): type stakes, or question ending in '?', no follow request; OCR of closing frames and the last caption cues must carry that line; cut sheet must carry its first words.","id":"P13-D4-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/a
08-audit/findings.jsonl:352:{"file":"08-audit/checks/D4.py","finding_ids":["R634","R061"],"fix":"A fresh Jev call (jev_noul, frame 0.1 s scaled to 640 px) must give p>=0.5 for a face or the real object; no answer fails. The qc hook.first_frame trust part is removed. At run time Jev returned no answer, so the part fails closed.","id":"P13-D4-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/a
08-audit/findings.jsonl:356:{"file":"08-audit/checks/D6.py","finding_ids":["R065"],"fix":"ocr_png returns None for a missing PNG or failed ffmpeg/tesseract; None fails the scan and planted-frame parts.","id":"P13-D6-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md","status":"fixed","title":"OCR failure read as clean","verdict":"Real"}
08-audit/findings.jsonl:358:{"file":"08-audit/checks/D6.py","finding_ids":["R274","R632"],"fix":"Requires video_sha256 == final sha, fps 2, unmasked_hits 0, frames_expected >= count recomputed from ffprobe, ocr_frames >= frames_expected, pending_masks an empty list. jev_ok is still the recorded Jev scan (bound to the bytes); the check's own 2 fps OCR (D6-4) is the independent half.","id":"P13-D6-3","package":"P13","severity"
08-audit/findings.jsonl:359:{"file":"08-audit/checks/D6.py","finding_ids":["R067","R454","R631"],"fix":"Own OCR now runs at 2 fps over every version's whole final (8 threads); frame count must cover the duration, and any failed read fails.","id":"P13-D6-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md; 08-audit/checks/reviews/transcripts/audit-deepseek-D.md; 08-audit/checks/revi
08-audit/findings.jsonl:363:{"file":"08-audit/checks/D7.py","finding_ids":["R070"],"fix":"D7 no longer calls mb check: it copies the motion folder to a temp dir, runs mb stage into a temp stage, and runs npx hyperframes@0.9.70 check per block itself (cache off). Nothing is written in the tree. Current data: 12 of 12 pass.","id":"P13-D7-2","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/round1-
08-audit/findings.jsonl:364:{"file":"08-audit/checks/D7.py","finding_ids":["R273","R638"],"fix":"D7 now produces the lint, validate, copy-lint, token-sync and rebrand results itself: it parses each block's variables and params.schema.json, reads the copy rules from 05-brand/claims.md, compares every block's brand regions with brand.json without running sync, and renders a scratch copy with the accent changed through `npx hyp
08-audit/findings.jsonl:365:{"file":"08-audit/checks/D7.py","finding_ids":["R071"],"fix":"A 'saved frame PNGs differ from a fresh render' note for a block now fails the rebrand part.","id":"P13-D7-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md","status":"fixed","title":"stale saved PNGs accepted in rebrand test","verdict":"Real"}
08-audit/findings.jsonl:375:{"file":"08-audit/checks/D8.py","finding_ids":["R078","R458","R640"],"fix":"D8 measures the timing claims itself: it builds a scratch engine root (real code, brand, templates, raw footage linked; v1 pack, data and transcript cache copied), runs the real `engine cut revise` for 'use L3-t3' (v2, limit 600 s) and 'restore the word at 00:08' (v3, limit 300 s) with its own clock (v2 89.4 s, v3 88.0 s),
08-audit/findings.jsonl:378:{"file":"08-audit/checks/E1.py","finding_ids":["R081","R470","R297"],"fix":"Now requires r_frame_rate and avg_frame_rate both 30/1, plus an ffprobe frame-timestamp pass: more than 30 steps, every step within 0.002 of 1/30 s, and ffprobe must exit 0. A missing LUFS value now fails instead of raising. The manifest part requires all three films listed and every output re-hashed for v1 and v2. Verify 
08-audit/findings.jsonl:379:{"file":"08-audit/checks/E1.py","finding_ids":["R082"],"fix":"Two new parts per film, v1 and v2: container and stream metadata tags are scanned for watermark or stock-tool names, and the OCR words from the five sampled frames get the same scan. A visual logo watermark with no text or tag is still not detected; that would need an image model.","id":"P13-E1-02","package":"P13","severity":"WARN","sou
08-audit/findings.jsonl:381:{"file":"08-audit/checks/E1.py","finding_ids":["R084","R291","R657"],"fix":"OCR now covers all three formats of v1 and v2 at five frames placed in proportion to each probed duration. An ffmpeg or tesseract failure fails the part, and at least 15 confident words must be read. Moving -ss to after -i is for accuracy only; its old place was not itself a defect.","id":"P13-E1-04","package":"P13","sever
08-audit/findings.jsonl:382:{"file":"08-audit/checks/E1.py","finding_ids":["R085","R471"],"fix":"Per format (16x9, 9x16, 1x1): framemd5 of v1 and v2, the set of differing scenes must equal the scenes whose source changed, frame counts equal the timeline, identity.formats[fmt].changed must match, and both film hashes must equal identity.json. Verify: differing s05-approve (16x9) and c03-approve (9x16, 1x1), matching the sourc
08-audit/findings.jsonl:386:{"file":"08-audit/checks/E2.py","finding_ids":["R296"],"fix":"Text is stripped of * _ ` before the scan. Headline, support and kicker of all three formats of v1 and v2 are scanned, plus the C## and scene rows of both claims.md files and the OCR of every scene frame. Kicker is a section label and is not required in claims.md, but it is scanned.","id":"P13-E2-09","package":"P13","severity":"WARN","s
08-audit/findings.jsonl:388:{"file":"08-audit/checks/E2.py","finding_ids":["R649"],"fix":"Each scene's mid frame in every format of v1 and v2 is OCR'd at 2x. The text goes into the promise and shipped scans, and any decode or OCR failure fails the part.","id":"P13-E2-11","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-E.md","status":"fixed","title":"On-screen promises not read from
08-audit/findings.jsonl:389:{"file":"08-audit/checks/E2.py","finding_ids":["R088","R288"],"fix":"Every recreated-UI (capture) scene in every format of v1 and v2 must read 'simplified' by OCR at mid-scene. If the first read misses it, a second read of the same frame, gray and inverted, is tried; light letter-spaced pill text needs this. The 1x1 c04-agents frame at 19.0 s was verified by hand to read SIMPLIFIED RECREATION on t
08-audit/findings.jsonl:390:{"file":"08-audit/checks/E2.py","finding_ids":["R089","R284","R463","R644"],"fix":"jevcheck.validate(jev.json, root, work=temp dir) now runs and must return no problems. It re-cuts every frame of v1 and v2 in all formats, re-hashes them, checks every probability and requires the logged jev-mcp calls in data/runs.jsonl. An exception counts as a problem. The temp work dir keeps writes out of assets/
08-audit/findings.jsonl:397:{"file":"08-audit/checks/E3.py","finding_ids":["R094","R476","R656"],"fix":"Each film must give at least int(duration*rate)-1 OCR frames at its sample rate (0.5 fps for v1 16x9, 0.25 fps for the rest). Verify: 85 images, no errors.","id":"P13-E3-20","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-E.md; 08-audit/checks/reviews/transcripts/audit-deepseek-E.md;
08-audit/findings.jsonl:399:{"file":"08-audit/checks/E3.py","finding_ids":["R096","R286","R474","R653"],"fix":"Re-run in a temp dir: a temp brand.json with name_candidates=['Fieldwork Studio'] goes through hg7.load_policy with the real claims.md. A planted caption and price must hit and a clean control must not. A planted PNG frame (PIL, size 80) and a control are encoded as 2 s mp4s and run through hg7.ocr_gate, the QC rule
08-audit/findings.jsonl:402:{"file":"08-audit/checks/E4.py","finding_ids":["R098","R475"],"fix":"Per used aspect, three frames across the hook scene are correlated (32x18 gray) with the clip under the same scale and crop. Each must be 0.5 or more and at least 0.2 above a later scene of the same film, and a flat clip (stddev under 5) fails. Measured: 0.61-0.79 against the clip and -0.16 to 0.10 for a later scene; a flipped cl
08-audit/findings.jsonl:403:{"file":"08-audit/checks/E4.py","finding_ids":["R099"],"fix":"Three Jev calls per run, bounded by the loop, through checklib.jev_noul. Jev calls are allowed and are not spend. The frames now sit at 15/50/85% of the probed clip duration, and a frame that is not extracted fails the part instead of being sent.","id":"P13-E4-26","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/tran
08-audit/findings.jsonl:442:{"file":"08-audit/checks/HG1.py","finding_ids":["R326"],"fix":"gate scan (HG1) and every scan secrets call (HG3) now run with cache=False. A new part requires the gate scan to be ok and complete, with no cli_errors and no hit of any other kind.","id":"P13-HG1-6","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGa.md","status":"fixed","title":"gate scan 
08-audit/findings.jsonl:450:{"file":"08-audit/checks/HG3.py","finding_ids":["R321"],"fix":"Added patterns: env assignment (letters and digits, unquoted), secret flag (--[masked:10] --token x, and the \"--password\", \"...\" argv pair), url credentials, jwt and google api key. They were run over the whole tree with no new false hits.","id":"P13-HG3-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transc
08-audit/findings.jsonl:451:{"file":"08-audit/checks/HG3.py","finding_ids":["R679","R127","R315","R680","R503"],"fix":"The plant now uses separate dirs: a 40-char sk- key, a Luhn-valid test card number and a clean file. The engine must exit nonzero with clean false and the right hit kind for each, and exit 0 on the clean file. Own patterns must name 'api key (sk-)' and 'card number' separately. The card filter now accepts 2-
08-audit/findings.jsonl:452:{"file":"08-audit/checks/HG3.py","finding_ids":["R504","R677"],"fix":"The engine part now requires rc 0, clean true and hits == []. A new part runs the check's own patterns over every text file under all roots at any size, which covers the 2.05 MB data/runs.jsonl the engine skips.","id":"P13-HG3-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGa.
08-audit/findings.jsonl:453:{"file":"08-audit/checks/HG3.py","finding_ids":["R323","R506"],"fix":"Every scope including check records now requires n > 0. data/_rehearsal/*.jsonl is added, and the own walk includes repo-root files.","id":"P13-HG3-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGa.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md","status":"fixed","
08-audit/findings.jsonl:454:{"file":"08-audit/checks/HG3.py","finding_ids":["R126","R322","R499","R678"],"fix":"git log -p --all now runs without --max-count through subprocess, with no truncation. The commit count must equal `git rev-list --all --count` and be > 0. Scope is the engine tree (-- .), 2 commits and 515 KB. The parent repo's research history outside the engine is not in this row's scope.","id":"P13-HG3-5","packa
08-audit/findings.jsonl:455:{"file":"08-audit/checks/HG3.py","finding_ids":["R128","R318","R681"],"fix":"Every final-*.mp4 dir needs a redactions-v1 report whose video_sha256 (and excerpts hash) matches a fresh ctx.sha of the bytes, with jev_ok true, jev_frames >= jev_expected > 0, frames > 0, hits [] and residual 0. Not covered: product films and stills have no frame-scan record to bind (needs: 03-pipelines/product and stil
08-audit/findings.jsonl:456:{"file":"08-audit/checks/HG3.py","finding_ids":["R497"],"fix":"HG3 decodes the two highest-p frames of every final video with ffmpeg and makes a fresh, bounded Jev call on each (6 calls), using the cut pipeline's question and its 0.85 line. A failed decode or Jev call fails the part.","id":"P13-HG3-7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-H
08-audit/findings.jsonl:469:{"file":"08-audit/checks/HG6.py","finding_ids":["R512","R139","R688"],"fix":"When a pack's rights declare a filmed or recorded person, the Day 1 frames are asked whether a person looks AI-generated. When the rights say no person was recorded (as today), any person still fails. The Day 1 UI question was not added: the footage is a real terminal screen replay, and HG6 bans generated screens, not cap
08-audit/findings.jsonl:471:{"file":"08-audit/checks/HG6.py","finding_ids":["R137","R328","R510"],"fix":"Five frames spread over each generated clip are now decoded from clip.mp4 into a temp folder with ffmpeg. A failed decode fails the part, and each frame gets a fresh person-and-UI Jev call. The recorded-frame part also fails a missing png_sha256.","id":"P13-HGb-6.3","package":"P13","severity":"BLOCK","source":"08-audit/ch
08-audit/findings.jsonl:472:{"file":"08-audit/checks/HG6.py","finding_ids":["R689","R138","R329"],"fix":"The check now scans every generated clip under assets/generated (a folder with job.json) on 5 decoded frames, and every Day 1 version on 4 frames. Every Higgsfield job named in any manifest under O must be one of the scanned clips. Product films and stills are code-rendered with real dashboard captures; their only generat
08-audit/findings.jsonl:479:{"file":"08-audit/checks/HG7.py","finding_ids":["R145","R332","R518","R691"],"fix":"Any nonzero ffmpeg decode, a video that yields no frames, or a nonzero tesseract exit (on production frames and on the planted frames) now fails the part and is named in the detail.","id":"P13-HGb-7.4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/re
08-audit/findings.jsonl:482:{"file":"08-audit/checks/HG7.py","finding_ids":["R153","R341","R522"],"fix":"The planted frames are now drawn with the verifier's own interpreter (sys.executable -I, which has Pillow), with no uv, download or cache write. A failed draw fails the part. Still open outside this file: the uv calls in checklib.pytest_part and in bin/engine itself (needs: 03-pipelines/verify/checklib.py and bin/engine).
08-audit/findings.jsonl:483:{"file":"08-audit/checks/HG7.py","finding_ids":["R146","R516","R331","R693"],"fix":"The check now builds its own test in the temp folder: a brand.json withholding a made-up name, and a 3 s cut of v1 with the name burned in plus a clean control. Both go through the production QC OCR gate (hg7.ocr_gate, psm 11) and QC rule 6 (qc.checks.rules). The planted cut and a planted caption must fail rule 6, 
08-audit/findings.jsonl:596:{"file":"03-pipelines/verify/runner.py","finding_ids":["R400"],"fix":"post_scan(root, files) loads HG3.PATTERNS, scans the written scorecard, review, manifest and index, and fails closed. A hit or a failed phase-2 index sets totals.pass False and records totals.after_write. The outputs are written again and the exit code follows totals.pass. LAST = HG8, HG9, HG3, I4, so HG3 runs before I4 compares
08-audit/findings.jsonl:630:{"file":"03-pipelines/verify/astra.py","fix":"scrub_transcript uses secrets_scan.redact; ctx.redact_argv hides the value after a credential flag.","id":"P13S-B13","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Transcript scrubbing omits assigned secrets; Cmd.record keeps --password value","verdict":"Real"}

codex
HG3 rechecks Jev samples every three seconds, but reads the claimed OCR coverage from the report. I’m checking whether this leaves a false-pass path for secrets visible between those samples, and whether the history scan has a similar gap.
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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/tests/test_verify.py 1 145' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/findings.jsonl 632 636' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 339ms:
     1  """engine verify: rubric parse, score arithmetic, the CODE gate (a changed check scores 0), the review index, human records
     2  (forged replies are refused), the findings parse and the Astra comparison and staleness."""
     3  from __future__ import annotations
     4  
     5  import json
     6  import os
     7  import shutil
     8  import tempfile
     9  import importlib.util
    10  import unittest
    11  import uuid
    12  from pathlib import Path
    13  from unittest import mock
    14  
    15  from _lib.hashing import sha256_file, sha256_json
    16  from _lib.tests.helpers import REAL_ROOT
    17  from verify import astra, capmeasure, checklib, codegate, daylib, decisions, findings, index, runner, vrubric
    18  from verify import ctx as ctxmod
    19  
    20  HEAD = "OpenAI Codex v0\n--------\nmodel: gpt-6.1-sol\nsandbox: read-only\n--------\nuser\nthe prompt\n"
    21  
    22  
    23  def mkrow(i, w=1, kind="row"):
    24      return vrubric.Row(i, w, kind, i[0], "CMD", "A/x", "t")
    25  
    26  
    27  def rec(passed=True, points=0, **kw):
    28      d = {"passed": passed, "points": points, "status": "pass" if passed else "fail", "blocker": None}
    29      d.update(kw)
    30      return d
    31  
    32  
    33  class Tmp(unittest.TestCase):
    34      def setUp(self):
    35          self._t = tempfile.TemporaryDirectory(prefix="verify-test-")
    36          self.addCleanup(self._t.cleanup)
    37          self.root = Path(self._t.name).resolve()
    38          self.store = self.root.parent / (self.root.name + "-codex-sessions")
    39          self.addCleanup(shutil.rmtree, self.store, True)
    40          patch = mock.patch.dict(os.environ, {"ZS_CODEX_SESSIONS": str(self.store)})
    41          patch.start()
    42          self.addCleanup(patch.stop)
    43  
    44      def session(self, out, model="gpt-6.1-sol", sandbox="read-only", complete=True, sid=None):
    45          """A fake Codex session store entry for a Sol review whose final message is `out` (the text after the `codex` marker).
    46          Returns the transcript text a `codex exec` run would have printed."""
    47          sid = sid or str(uuid.uuid4())
    48          d = self.store / "2026" / "11" / "19"
    49          d.mkdir(parents=True, exist_ok=True)
    50          rows = [{"type": "session_meta", "payload": {"id": sid}},
    51                  {"type": "turn_context", "payload": {"model": model, "sandbox_policy": {"type": sandbox}}}]
    52          if complete:
    53              rows.append({"type": "event_msg", "payload": {"type": "task_complete", "last_agent_message": out}})
    54          (d / f"rollout-2026-11-19T00-00-00-{sid}.jsonl").write_text("\n".join(json.dumps(r) for r in rows) + "\n", encoding="utf-8")
    55          head = HEAD.replace("sandbox: read-only\n", f"sandbox: {sandbox}\n").replace("gpt-6.1-sol", model) + f"session id: {sid}\n"
    56          return head + "codex\n" + out
    57  
    58      def put(self, rel, text):
    59          p = self.root / rel
    60          p.parent.mkdir(parents=True, exist_ok=True)
    61          p.write_text(text, encoding="utf-8")
    62          return p
    63  
    64  
    65  class RubricTests(unittest.TestCase):
    66      def test_real_rubric_is_100_points_and_nine_gates(self):
    67          rows = vrubric.load(REAL_ROOT)
    68          self.assertEqual(sum(r.weight for r in rows if r.kind == "row"), 100)
    69          self.assertEqual([r.id for r in rows if r.kind == "gate"], [f"HG{n}" for n in range(1, 10)])
    70          self.assertEqual(vrubric.by_id(rows)["I4"].weight, 2)
    71  
    72      def test_a_dropped_row_is_refused(self):
    73          t = (REAL_ROOT / "01-plan" / "RUBRIC.md").read_text(encoding="utf-8")
    74          lines = [ln for ln in t.splitlines() if not ln.startswith("| H1 |")]
    75          d = Path(tempfile.mkdtemp(prefix="rub-"))
    76          self.addCleanup(shutil.rmtree, d, True)
    77          (d / "01-plan").mkdir()
    78          (d / "01-plan" / "RUBRIC.md").write_text("\n".join(lines), encoding="utf-8")
    79          with self.assertRaises(vrubric.RubricError):
    80              vrubric.load(d)
    81  
    82      def test_a_missing_gate_is_refused(self):
    83          t = (REAL_ROOT / "01-plan" / "RUBRIC.md").read_text(encoding="utf-8")
    84          lines = [ln for ln in t.splitlines() if not ln.startswith("| HG9 |")]
    85          d = Path(tempfile.mkdtemp(prefix="rub-"))
    86          self.addCleanup(shutil.rmtree, d, True)
    87          (d / "01-plan").mkdir()
    88          (d / "01-plan" / "RUBRIC.md").write_text("\n".join(lines), encoding="utf-8")
    89          with self.assertRaises(vrubric.RubricError):
    90              vrubric.load(d)
    91  
    92      def test_moving_points_between_rows_is_refused(self):
    93          t = (REAL_ROOT / "01-plan" / "RUBRIC.md").read_text(encoding="utf-8")
    94          lines = [ln for ln in t.splitlines() if not ln.startswith("| B3 |")]                  # drop B3 (3 points)
    95          lines = [ln.replace("| A1 | 2 |", "| A1 | 5 |", 1) if ln.startswith("| A1 |") else ln for ln in lines]   # A1 2 -> 5
    96          d = Path(tempfile.mkdtemp(prefix="rub-"))
    97          self.addCleanup(shutil.rmtree, d, True)
    98          (d / "01-plan").mkdir()
    99          (d / "01-plan" / "RUBRIC.md").write_text("\n".join(lines), encoding="utf-8")
   100          with self.assertRaises(vrubric.RubricError):
   101              vrubric.load(d)
   102  
   103  
   104  class ScoreTests(unittest.TestCase):
   105      def setUp(self):
   106          self.rows = [mkrow(f"A{n}", 49) for n in (1, 2)] + [mkrow("B1", 2)] + [mkrow(f"HG{n}", 0, "gate") for n in (1, 2)]
   107          self.ok = {r.id: rec(True, r.weight) for r in self.rows}
   108          self.nofind = {"open_block": []}
   109  
   110      def test_all_green_passes(self):
   111          s = runner.score(self.rows, self.ok, self.nofind)
   112          self.assertEqual((s["earned"], s["pass"], s["gates_green"]), (100, True, 2))
   113  
   114      def test_97_fails_even_with_gates_green(self):
   115          recs = dict(self.ok, B1=rec(False, 0), A1=rec(True, 48))
   116          s = runner.score(self.rows, recs, self.nofind)
   117          self.assertEqual(s["earned"], 97)
   118          self.assertFalse(s["pass"])
   119  
   120      def test_98_passes_at_the_mark(self):
   121          recs = dict(self.ok, B1=rec(False, 0))
   122          self.assertTrue(runner.score(self.rows, recs, self.nofind)["pass"])      # 98
   123  
   124      def test_a_red_gate_fails_a_perfect_score(self):
   125          recs = dict(self.ok, HG2=rec(False, 0))
   126          s = runner.score(self.rows, recs, self.nofind)
   127          self.assertEqual(s["earned"], 100)
   128          self.assertFalse(s["pass"])
   129          self.assertEqual(s["gates_green"], 1)
   130  
   131      def test_an_open_block_fails_a_perfect_score(self):
   132          self.assertFalse(runner.score(self.rows, self.ok, {"open_block": ["P11R-B1"]})["pass"])
   133  
   134      def test_a_row_that_did_not_run_is_not_a_pass(self):
   135          recs = {k: v for k, v in self.ok.items() if k != "B1"}
   136          self.assertFalse(runner.score(self.rows, recs, self.nofind)["pass"])
   137  
   138      def test_waiting_is_zero_and_listed(self):
   139          recs = dict(self.ok, B1=rec(False, 0, status="waiting"))
   140          s = runner.score(self.rows, recs, self.nofind)
   141          self.assertEqual(s["waiting_on_person"], ["B1"])
   142          self.assertEqual(s["earned"], 98)
   143  
   144      def test_an_astra_gap_over_two_fails_the_run_at_98(self):
   145          rows = self.rows[:2] + [mkrow("I4", 2)] + self.rows[3:]

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/cut/sensitive.py 70 210' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /Users/zero-suminc./.codex/plugins/cache/openai-curated-remote/superpowers/7.0.1/skills/verification-before-completion/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py bin/engine 1 100' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 01-plan/RUBRIC.md 1 32' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 454ms:
   632  {"file":"08-audit/checks/HG4.py","fix":"HG4 parses the pilot receipts and fails on a connection to an address a denied host resolved to; it is red now.","id":"P13S-B15","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"HG4 ignores pilot network evidence","verdict":"Real"}
   633  {"file":"03-pipelines/verify/runner.py","fix":"flock on 08-audit/verify/run.lock; the CLI exits 2.","id":"P13S-W1","package":"P13S","severity":"WARN","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"No run-wide lock","verdict":"Real"}
   634  {"file":"03-pipelines/verify/decisions.py","fix":"post_card passes envsafe.tool_env().","id":"P13S-W2","package":"P13S","severity":"WARN","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"post_card inherits the environment","verdict":"Real"}
   635  {"file":"08-audit/checks/I4.py","fix":"ctx.sha on scorecard, transcripts, receipts; ctx.art on the comparison; index lists A/checks/*.md.","id":"P13S-W3","package":"P13S","severity":"WARN","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"I4 reads evidence outside tracking","verdict":"Real"}
   636  {"file":"03-pipelines/verify/tests/test_verify.py","fix":"89 tests: run_all on an isolated root, run lock, CLI exit codes, external approvals.","id":"P13S-W4","package":"P13S","severity":"WARN","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"No run_all or CLI tests","verdict":"Real"}

 succeeded in 395ms:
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

 succeeded in 569ms:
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
   181      """Boxes to fill, one per OCR hit: the line's box with padding, for the half second around the frame."""
   182      plan: list[dict] = []
   183      for h in hits:
   184          if not h["bbox"]:
   185              continue
   186          x0, y0, x1, y1 = h["bbox"]
   187          pt = h.get("dt", 1.0 / FPS) + 0.04       # the text can start or end anywhere between two samples
   188          plan.append({"t0": round(max(0.0, h["t"] - pt), 2), "t1": round(h["t"] + pt, 2), "box": [max(0, x0 - pad), max(0, y0 - pad),
   189                                                                                                         x1 + pad, y1 + pad], "kind": h["kind"]})
   190      # One mask per stretch of sensitive text. OCR flickers (a frame in the middle of a 3 s stretch can read badly, found in the
   191      # seeded test) and its boxes jitter by a few pixels, so boxes that sit on the same line and are less than 1 s apart become one
   192      # mask with the union box over the whole stretch.
   193      merged: list[dict] = []
   194      for m in sorted(plan, key=lambda m: (m["t0"], m["box"][1])):
   195          for prev in merged:
   196              y_overlap = min(prev["box"][3], m["box"][3]) - max(prev["box"][1], m["box"][1])
   197              x_overlap = min(prev["box"][2], m["box"][2]) - max(prev["box"][0], m["box"][0])
   198              if m["t0"] <= prev["t1"] + MERGE_GAP and y_overlap > 0.5 * min(prev["box"][3] - prev["box"][1], m["box"][3] - m["box"][1]) \
   199                      and x_overlap > 0:
   200                  prev["t1"] = max(prev["t1"], m["t1"])
   201                  prev["box"] = [min(prev["box"][0], m["box"][0]), min(prev["box"][1], m["box"][1]),
   202                                 max(prev["box"][2], m["box"][2]), max(prev["box"][3], m["box"][3])]
   203                  break
   204          else:
   205              merged.append(dict(m))
   206      for m in merged:
   207          m["box"] = [m["box"][0], m["box"][1], min(m["box"][2], FRAME_W), m["box"][3]]
   208      return merged
   209  
   210  

 succeeded in 684ms:
     1  #!/bin/sh
     2  # ZS marketing engine: the one CLI (SPEC 3.1). Python 3.12 through uv, standard library only.
     3  # Pipelines add subcommands with 03-pipelines/<name>/cli.py; bin/engine.py discovers them.
     4  set -eu
     5  here=$(cd "$(dirname "$0")" && pwd -P)
     6  exec uv run --no-project --python 3.12 --quiet python -X utf8 "$here/engine.py" "$@"

 succeeded in 562ms:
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

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Failed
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
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'def |secret|scan_tree' 03-pipelines/audit/cli.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/_lib/scan.py 1 120' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG3|unquoted|shallow|OCR|history' 08-audit/reviews/FIXLOOP.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 439ms:
03-pipelines/audit/cli.py:9:def _verify(args) -> int:
03-pipelines/audit/cli.py:33:def register(parser) -> None:

 succeeded in 440ms:
08-audit/reviews/FIXLOOP.md:7:- No rubric text, hard gate or existing assertion was loosened. `OCR_STRAY=10` in capmeasure is documented in the code: the OCR crop is the caption ink box, since a crop with the hook headline produced false stray reads.
08-audit/reviews/FIXLOOP.md:11:## Fix loop cluster 1: gate, scanner and verifier core (B1 B2 B3 B4 B5 HG1 HG2 HG3 HG7 HG8 HG9 A1 A2)
08-audit/reviews/FIXLOOP.md:17:- HG3 is red only on Sol transcripts: `08-audit/checks/reviews/transcripts/confirm-HGa.md:19526` (a quoted password-shaped test fixture) and `confirm-JK.md` (quoted `sk-` fixtures). Transcripts are byte-bound to the Sol review records, so I did not edit them and did not change the secret scanner. Cluster 6 owns the final transcripts: the confirmation reviews must not quote credential-shaped fixtur
08-audit/reviews/FIXLOOP.md:45:- D7: direct validate, copy lint, token and rebrand parts (P13-D7-3); `final_blocks_parts` binds blocks.json to the render with an inside/outside OCR control (P13-D7-6). First control (3 checklist words outside the block range, because the terminal footage prints them) failed, so it now uses several samples inside and outside and a 0.3 score threshold.
08-audit/reviews/FIXLOOP.md:118:- J1, P13-J1-7. New read-only Slack read-back: `03-pipelines/ops/slack_read.py` and `bin/engine ops readback [--json]` call `conversations.history` on #agent-alerts (GET; the bot token from ZS Vault is read in a subprocess and goes only into the Authorization header), compare each sent receipt's ts and line with Slack's text, and return not verified on a missing token, a Slack error, a missing ts 
08-audit/reviews/FIXLOOP.md:158:- Panel history, cold then warm (judge means, 4.4 and every dimension 4 needed, 3 families): r1 1.7-3.5; r5 4.0-4.33 and 3.83-4.17; r6 4.0-4.33 and 4.17-4.33; r8 (final) carbon 4.0, grok 4.5 (pass), opus 4.17 and carbon 4.33, grok 4.5 (pass), opus 4.0. One family passes; three are needed. Every lint, evidence, internal-quote and Jev/Sol claim check passes on the final bytes.
08-audit/reviews/FIXLOOP.md:164:## Fix loop cluster 6 (round 2): judge panels, Sol re-review records, secrets in transcripts, Astra (I1 I2 I3-code I4 HG3 and the panel parts of C2 C4 D7 F1 G1 G2)
08-audit/reviews/FIXLOOP.md:173:- Secrets in transcripts (HG3). The engine scanner found fixture-shaped strings in four old Sol transcripts (r2-core, confirm-HGa, r2-JK, confirm-JK). Transcripts are byte-bound, so I did not edit them: they moved, with their `.exit` files, to `~/Backups/zab-marketing-engine/superseded-transcripts/`. New reviews run with a hygiene prompt and a masking reader (`safe-read`), so no transcript prints 
08-audit/reviews/FIXLOOP.md:176:- CODE gate. I ran the Sol review once per rubric check file (46) and once for the verifier core (14 files plus RUBRIC.md), read-only, with a masking reader. Result: 199 BLOCK or WARN lines in total, no CLEAN. HG3 4, HG5 5, HG6 4, HG7 6, HG8 3, HG9 2, I1 5, I2 3, I3 2, I4 4, core 8; the others 1 to 10 each. Every round finds new deep design points (the forgery class), as the earlier confirm rounds
08-audit/reviews/FIXLOOP.md:189:- D1 check change (reason shown): D1 read watermarks in the corners only, so a vendor mark mid-frame passed. Added a whole-frame OCR at up to 7 times to `08-audit/checks/D1.py` and the same in `qc/checks.py` (P06-W10). The check is stricter, not weaker; `ctx.all_of` is unchanged.
08-audit/reviews/FIXLOOP.md:198:## Fix loop cluster 6 (round 3): motion type, video comparison cuts, judge turn budget, sandbox (I1 I2 I3-code I4 HG3 HG9 D7-panel P10-W2)
08-audit/reviews/FIXLOOP.md:199:Round 3 (2026-11-19). Nothing committed. No check, rubric line, hard gate or test was weakened. I1.py, I2.py, I3.py, I4.py, HG3.py and HG9.py are NOT edited this round (their code-gate Sol records stay stale on purpose; see the last bullet).
08-audit/reviews/FIXLOOP.md:205:- Checks run now (`bin/engine verify I1 I2 I3 I4 HG3 HG9`): every machine part of I1, I3 and HG3 passes; each fails only the CODE gate (check file or verifier core changed since its Sol review, no confirmation transcript on the final bytes). I2 fails on real panel scores (carbon under 4.4 in every type, script pack `day1-who-we-are-r4` has ballots 2 and no opened key, the AEO page changed after ju

hook: PreToolUse Completed
hook: PreToolUse Completed
 exited 1 in 739ms:
Traceback (most recent call last):
  File "/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py", line 35, in <module>
    for i, ln in lines(a[0]):
                 ^^^^^^^^^^^
  File "/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py", line 23, in lines
    with open(p, encoding="utf-8", errors="replace") as fh:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: '03-pipelines/_lib/scan.py'

exec
/bin/zsh -lc 'git rev-parse --is-shallow-repository' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 3ms:
false

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -c 'import subprocess, re, math
from types import SimpleNamespace
reader = '\\''/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py'\\''
def source(path, first, last):
    r = subprocess.run(['\\''python3'\\'', reader, path, str(first), str(last)], capture_output=True, text=True, check=True)
    rows = [re.sub(r'\\''"'^'"\\\\s*\\\\d+  '\\'', '\\'''\\'', x) for x in r.stdout.splitlines()]
    if any('\\''[masked:'\\'' in x for x in rows):
        raise RuntimeError('\\''opaque source cannot be executed'\\'')
    return '\\''\\\\n'\\''.join(rows).replace('\\''\\\\n'\\'', chr(10)) + chr(10)
ns = {'\\''re'\\'':re, '\\''math'\\'':math}
exec(source('\\''08-audit/checks/HG3.py'\\'', 114, 145), ns)
from pathlib import Path
class VideoCtx:
    def sha(self, p): return '\\''current-digest'\\''
    def sh(self, argv, **kwargs):
        return SimpleNamespace(ok=True, out='\\''frame=12'\\''+chr(10))
video = Path('\\''/tmp/final-probe.mp4'\\'')
doc = dict(video=video.name, video_sha256='\\''current-digest'\\'', schema='\\''redactions-v1'\\'', frames=12,
           ocr_frames=12, jev_expected=2, jev_frames=2, fps=2, jev_ok=True, hits=[],
           unmasked_hits=0, pending_masks=[], jev_p={'\\''0.0'\\'':0.1, '\\''3.0'\\'':0.1})
why, samples = ns['\\''video_evidence'\\''](VideoCtx(), video, doc)
print('\\''claimed clean OCR accepted:'\\'', not why)
print('\\''only independent sample times:'\\'', [t for _, _, t in samples])
assert not why and [t for _, _, t in samples] == [0.0, 3.0]
env_src = source('\\''08-audit/checks/HG3.py'\\'', 23, 24)
env_expr = env_src.split('\\'': '\\'', 1)[1].strip().rstrip('\\'','\\'')
env_rx = eval(env_expr, {'\\''re'\\'':re})
flag_src = source('\\''08-audit/checks/HG3.py'\\'', 25, 25)
flag_rx = eval(flag_src.split('\\'': '\\'', 1)[1].strip().rstrip('\\'','\\''), {'\\''re'\\'':re})
value = '\\'''\\''.join(chr(c) for c in [97,98,99,100,101,102,103,104,105,106,107,108])
assignment = '\\''SERVICE_'\\'' + '\\''PASS'\\'' + '\\''WORD='\\'' + value
flag = '\\''--'\\'' + '\\''pass'\\'' + '\\''word '\\'' + value
print('\\''alphabetic unquoted environment value detected:'\\'', bool(env_rx.search(assignment)))
print('\\''alphabetic command flag value detected:'\\'', bool(flag_rx.search(flag)))
assert not env_rx.search(assignment) and not flag_rx.search(flag)
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 352ms:
Traceback (most recent call last):
  File "<string>", line 11, in <module>
  File "<string>", line 1
    114  def video_evidence(ctx, video, doc, *, excerpt=False):
IndentationError: unexpected indent

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -c 'import subprocess, re, math
from types import SimpleNamespace
from pathlib import Path
reader = '\\''/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py'\\''
def source(path, first, last):
    r = subprocess.run(['\\''python3'\\'', reader, path, str(first), str(last)], capture_output=True, text=True, check=True)
    rows = [re.sub(r'\\''"'^'"\\s*\\d+  '\\'', '\\'''\\'', x) for x in r.stdout.splitlines()]
    if any('\\''[masked:'\\'' in x for x in rows):
        raise RuntimeError('\\''opaque source cannot be executed'\\'')
    return '\\''\\n'\\''.join(rows) + '\\''\\n'\\''
ns = {'\\''re'\\'':re, '\\''math'\\'':math}
exec(source('\\''08-audit/checks/HG3.py'\\'', 114, 145), ns)
class VideoCtx:
    def sha(self, p): return '\\''current-digest'\\''
    def sh(self, argv, **kwargs):
        return SimpleNamespace(ok=True, out='\\''frame=12\\n'\\'')
video = Path('\\''/tmp/final-probe.mp4'\\'')
doc = dict(video=video.name, video_sha256='\\''current-digest'\\'', schema='\\''redactions-v1'\\'', frames=12,
           ocr_frames=12, jev_expected=2, jev_frames=2, fps=2, jev_ok=True, hits=[],
           unmasked_hits=0, pending_masks=[], jev_p={'\\''0.0'\\'':0.1, '\\''3.0'\\'':0.1})
why, samples = ns['\\''video_evidence'\\''](VideoCtx(), video, doc)
print('\\''claimed clean OCR accepted:'\\'', not why)
print('\\''only independent sample times:'\\'', [t for _, _, t in samples])
assert not why and [t for _, _, t in samples] == [0.0, 3.0]
env_src = source('\\''08-audit/checks/HG3.py'\\'', 23, 24)
env_rx = eval(env_src.split('\\'': '\\'', 1)[1].strip().rstrip('\\'','\\''), {'\\''re'\\'':re})
flag_src = source('\\''08-audit/checks/HG3.py'\\'', 25, 25)
flag_rx = eval(flag_src.split('\\'': '\\'', 1)[1].strip().rstrip('\\'','\\''), {'\\''re'\\'':re})
value = '\\'''\\''.join(chr(c) for c in range(97,109))
assignment = '\\''SERVICE_'\\'' + '\\''PASS'\\'' + '\\''WORD='\\'' + value
flag = '\\''--'\\'' + '\\''pass'\\'' + '\\''word '\\'' + value
print('\\''alphabetic unquoted environment value detected:'\\'', bool(env_rx.search(assignment)))
print('\\''alphabetic command flag value detected:'\\'', bool(flag_rx.search(flag)))
assert not env_rx.search(assignment) and not flag_rx.search(flag)
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 498ms:
Traceback (most recent call last):
  File "<string>", line 21, in <module>
  File "<string>", line 25, in video_evidence
  File "<string>", line 26, in <genexpr>
NameError: name 'JEV_YES' is not defined

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -c 'import subprocess, re, math
from types import SimpleNamespace
from pathlib import Path
reader = '\\''/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py'\\''
def source(path, first, last):
    r = subprocess.run(['\\''python3'\\'', reader, path, str(first), str(last)], capture_output=True, text=True, check=True)
    rows = [re.sub(r'\\''"'^'"\\s*\\d+  '\\'', '\\'''\\'', x) for x in r.stdout.splitlines()]
    if any('\\''[masked:'\\'' in x for x in rows): raise RuntimeError('\\''opaque source cannot be executed'\\'')
    return '\\''\\n'\\''.join(rows) + '\\''\\n'\\''
ns = {'\\''re'\\'':re, '\\''math'\\'':math, '\\''JEV_YES'\\'':0.85}
exec(source('\\''08-audit/checks/HG3.py'\\'', 114, 145), ns)
class VideoCtx:
    def sha(self, p): return '\\''current-digest'\\''
    def sh(self, argv, **kwargs): return SimpleNamespace(ok=True, out='\\''frame=12\\n'\\'')
video = Path('\\''/tmp/final-probe.mp4'\\'')
doc = dict(video=video.name, video_sha256='\\''current-digest'\\'', schema='\\''redactions-v1'\\'', frames=12, ocr_frames=12, jev_expected=2,
           jev_frames=2, fps=2, jev_ok=True, hits=[], unmasked_hits=0, pending_masks=[], jev_p={'\\''0.0'\\'':0.1, '\\''3.0'\\'':0.1})
why, samples = ns['\\''video_evidence'\\''](VideoCtx(), video, doc)
print('\\''claimed clean OCR accepted:'\\'', not why)
print('\\''only independent sample times:'\\'', [t for _, _, t in samples])
assert not why and [t for _, _, t in samples] == [0.0, 3.0]
env_rx = eval(source('\\''08-audit/checks/HG3.py'\\'', 23, 24).split('\\'': '\\'', 1)[1].strip().rstrip('\\'','\\''), {'\\''re'\\'':re})
flag_rx = eval(source('\\''08-audit/checks/HG3.py'\\'', 25, 25).split('\\'': '\\'', 1)[1].strip().rstrip('\\'','\\''), {'\\''re'\\'':re})
value = '\\'''\\''.join(chr(c) for c in range(97,109))
assignment = '\\''SERVICE_'\\'' + '\\''PASS'\\'' + '\\''WORD='\\'' + value
flag = '\\''--'\\'' + '\\''pass'\\'' + '\\''word '\\'' + value
print('\\''alphabetic unquoted environment value detected:'\\'', bool(env_rx.search(assignment)))
print('\\''alphabetic command flag value detected:'\\'', bool(flag_rx.search(flag)))
assert not env_rx.search(assignment) and not flag_rx.search(flag)
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 766ms:
claimed clean OCR accepted: True
only independent sample times: [0.0, 3.0]
alphabetic unquoted environment value detected: False
alphabetic command flag value detected: False

codex
The probes confirm that alphabetic unquoted credentials evade the new regexes, and that HG3 accepts claimed OCR coverage while sampling only at 0 and 3 seconds in a six-second clip. Temporary-file tests were blocked by the read-only sandbox, so I’m using in-memory probes for the remaining checks.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -c 'import subprocess, os
def git(args, **kwargs):
    return subprocess.run(['\\''git'\\'', *args], capture_output=True, text=True, **kwargs)
full = git(['\\''rev-list'\\'', '\\''--all'\\'', '\\''--full-history'\\'', '\\''--'\\'', '\\''.'\\''])
heads = git(['\\''for-each-ref'\\'', '\\''--format=%(objectname)'\\''])
head = git(['\\''rev-parse'\\'', '\\''HEAD'\\''])
boundary = '\\''\\n'\\''.join(sorted(set(heads.stdout.splitlines() + head.stdout.splitlines()))) + '\\''\\n'\\''
env = dict(os.environ, GIT_SHALLOW_FILE='\\''/dev/stdin'\\'')
limited = git(['\\''rev-list'\\'', '\\''--all'\\'', '\\''--full-history'\\'', '\\''--'\\'', '\\''.'\\''], input=boundary, env=env)
print('\\''normal enumeration exit:'\\'', full.returncode)
print('\\''artificial shallow-boundary enumeration exit:'\\'', limited.returncode)
print('\\''normal scoped commit count:'\\'', len(full.stdout.splitlines()))
print('\\''shallow scoped commit count:'\\'', len(limited.stdout.splitlines()))
assert full.returncode == 0 and limited.returncode == 0
assert len(limited.stdout.splitlines()) < len(full.stdout.splitlines())
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 1209ms:
normal enumeration exit: 0
artificial shallow-boundary enumeration exit: 0
normal scoped commit count: 8
shallow scoped commit count: 5

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'shasum -a 256 08-audit/checks/HG3.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 1ms:
2767326d21054a4af6bddb236f3d96562aeb76fe0eecedbfaeeb987ffc33bfa7  08-audit/checks/HG3.py

codex
- BLOCK [08-audit/checks/HG3.py:23]: Unquoted credential assignments and credential flags require both letters and digits, so alphabetic passwords evade both scans; P13-HG3-1 is incorrectly marked fixed. Fix: Detect alphabetic and numeric-only credential values and add separate positive controls.
- BLOCK [08-audit/checks/HG3.py:236]: Fresh validation samples every three seconds while trusting the report’s OCR counts and clean result; an excerpt showing a secret only between samples can pass. Fix: Independently OCR and scan every required 2 fps frame, failing on extraction or OCR errors.
- BLOCK [08-audit/checks/HG3.py:64]: Git enumeration succeeds on shallow history without indicating omitted ancestors, so a deleted historical secret beyond the shallow boundary can pass. Fix: Reject shallow repositories before claiming complete history coverage.

TOKEN 08-audit/checks/HG3.py@2767326d21054a4a
VERDICT: FINDINGS
hook: Stop
hook: Stop Completed
tokens used
82,520
- BLOCK [08-audit/checks/HG3.py:23]: Unquoted credential assignments and credential flags require both letters and digits, so alphabetic passwords evade both scans; P13-HG3-1 is incorrectly marked fixed. Fix: Detect alphabetic and numeric-only credential values and add separate positive controls.
- BLOCK [08-audit/checks/HG3.py:236]: Fresh validation samples every three seconds while trusting the report’s OCR counts and clean result; an excerpt showing a secret only between samples can pass. Fix: Independently OCR and scan every required 2 fps frame, failing on extraction or OCR errors.
- BLOCK [08-audit/checks/HG3.py:64]: Git enumeration succeeds on shallow history without indicating omitted ancestors, so a deleted historical secret beyond the shallow boundary can pass. Fix: Reject shallow repositories before claiming complete history coverage.

TOKEN 08-audit/checks/HG3.py@2767326d21054a4a
VERDICT: FINDINGS

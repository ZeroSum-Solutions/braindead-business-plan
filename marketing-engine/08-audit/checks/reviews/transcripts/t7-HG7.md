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
session id: 01a1f954-1528-7483-b194-eb618933286b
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
I’ll read HG7 and its rubric and framework context through the masking reader, then verify any new finding against the code and known findings log.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /Users/zero-suminc./.codex/plugins/cache/openai-curated-remote/superpowers/7.0.1/skills/using-superpowers/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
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
I’m using the code review and verification guidelines for this review.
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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /Users/zero-suminc./.codex/skills/karpathy-guidelines/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG7.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /Users/zero-suminc./.codex/skills/typesafe-jev/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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
/bin/zsh -lc 'ls -la ..' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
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

 succeeded in 58ms:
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
    25  VIDEO = {".mp4", ".mov", ".webm", ".mkv", ".m4v", ".avi", ".mpeg", ".mpg", ".ogv"}
    26  IMAGE = {".png", ".jpg", ".jpeg", ".webp", ".bmp", ".tif", ".tiff"}
    27  AUDIO = {".aac", ".aif", ".aiff", ".flac", ".m4a", ".mp3", ".oga", ".ogg", ".opus", ".wav", ".weba", ".wma"}
    28  # Currency amounts, billing-context rates and standalone price labels; throughput is not a price.
    29  _WORD = r"(?:zero|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|thirteen|fourteen|fifteen|sixteen|seventeen|eighteen|nineteen|twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety|hundred|thousand|million|billion)"
    30  _AMOUNT = rf"(?:\d[\d,.]*|{_WORD}(?:[\s-]+(?:and[\s-]+)?{_WORD})*(?:\s+point(?:\s+{_WORD})+)?)"
    31  _CURRENCY = r"(?:usd|dollars?|bucks?|eur|euros?|gbp|pounds?|quid|cents?|cad|aud|jpy|yen)"
    32  _NONMONETARY = r"(?:seconds?|secs?|minutes?|mins?|hours?|hrs?|days?|weeks?|months?|years?|clicks?|steps?|tasks?|attempts?)"
    33  _PERIOD = r"(?:mo|months?|yr|years?|seats?|users?|weeks?|days?|hours?)"
    34  _RATE = rf"{_AMOUNT}(?:\s*/\s*{_PERIOD}|\s+(?:(?:per|a|an|each)\s+{_PERIOD}|monthly|yearly|annually|weekly|daily|hourly))\b"
    35  # Bare subscription/seat labels imply pricing; short-interval rates need a billing cue.
    36  _LABEL_PERIOD = r"(?:mo|months?|yr|years?|seats?|users?)"
    37  _LABEL_RATE = rf"{_AMOUNT}(?:\s*/\s*{_LABEL_PERIOD}|\s+(?:(?:per|a|an|each)\s+{_LABEL_PERIOD}|monthly|yearly|annually))\b"
    38  _BILLING = r"(?:costs?|prices?|pricing|charges?|fees?|rates?|pay|paid|paying|billed|billing|plans?|subscriptions?|rent|lease)"
    39  _TIER = r"(?:starter|basic|standard|lite|hobby|solo|team|business|growth|pro|professional|premium|plus|enterprise|essentials)(?:\s+(?:plans?|tiers?))?"
    40  _OFFER = r"(?:it(?:['’]s|\s+is)|(?:get|start|subscribe|join|sign\s+up)(?:\s+(?:started|access|today|now))?\s+(?:for|at)|(?:available|yours)\s+(?:for|at))"
    41  PRICE = re.compile(rf"[$€£¥￥]\s*(?:\d|{_AMOUNT}\b)|\b{_AMOUNT}\s*[$€£¥￥]|\b{_CURRENCY}\s*{_AMOUNT}\b|\b{_AMOUNT}\s*{_CURRENCY}\b|"
    42                     rf"\b(?:prices?|pricing|fees?|charges?)\b(?:\s+(?:is|are|of|at|from|for|starts?|starting|just|only))*\s*[:=]?\s*{_AMOUNT}\b|"
    43                     rf"\bcosts?\b(?:\s+(?:is|are|of|at|from|for|starts?|starting|just|only))*\s*[:=]?\s*(?>{_AMOUNT}\b)(?![\s-]+{_NONMONETARY}\b)|"
    44                     rf"\b(?:{_BILLING}|{_OFFER}|{_TIER})(?:\s+(?:is|are|of|at|from|for|starts?|starting|just|only|you|us|now))*\s*[:=]?\s*{_RATE}|"
    45                     rf"\b{_RATE}\s+{_BILLING}\b|^[ \t(]*(?:(?:only|just|from|starting at)\s+{_RATE}|{_LABEL_RATE})[ \t)]*[.!]?[ \t]*$", re.I | re.M)
    46  _TIME = r"(?:\d{2,}:)?[0-5]\d:[0-5]\d\.\d{3}"
    47  _TIMING = re.compile(rf"{_TIME}[ \t]+-->[ \t]+{_TIME}(?:[ \t]+.*)?")
    48  FONT = "/System/Library/Fonts/Helvetica.ttc"
    49  FAKE = "Fieldwork Studio"                      # made up for the planted test; never a candidate name
    50  
    51  
    52  class BoundedCtx:
    53      """Share one command budget, below the driver's 1200 s limit; exhaustion is missing evidence."""
    54      def __init__(self, ctx, seconds=1000):
    55          self.ctx, self.until = ctx, monotonic() + seconds
    56  
    57      def __getattr__(self, name):
    58          return getattr(self.ctx, name)
    59  
    60      def sh(self, argv, **kw):
    61          remaining = self.until - monotonic()
    62          if remaining <= 0:
    63              c = Cmd(list(argv), 124, "HG7 time budget exhausted: evidence incomplete", 0, timed_out=True)
    64              self.ctx.commands.append(c.record())
    65              return c
    66          kw["timeout"] = min(kw.get("timeout", 300), remaining)
    67          return self.ctx.sh(argv, **kw)
    68  
    69  
    70  def ocr_images(ctx, imgs, cache):
    71      """Reuse only byte-identical images, retaining evidence for every frame and every failure."""
    72      keys, todo = [], {}
    73      for label, path in imgs:
    74          with path.open("rb") as f:
    75              key = file_digest(f, "sha256").digest()
    76          keys.append((label, key))
    77          if key not in cache:
    78              todo.setdefault(key, path)
    79  
    80      def ocr(item):
    81          key, path = item
    82          c = ctx.sh([TESS, str(path), "-", "--psm", "11"], timeout=60, cache=False)
    83          return key, (c.ok, c.out if c.ok else "")
    84      with ThreadPoolExecutor(max_workers=8) as ex:
    85          cache.update(ex.map(ocr, todo.items()))
    86      return [(label, *cache[key]) for label, key in keys]
    87  
    88  
    89  def bounded_gate(ctx, production):
    90      # Private production module: bound its ffmpeg/OCR calls without changing shared imports or gate logic.
    91      gate = ModuleType("hg7_planted")
    92      gate.__file__ = production.__file__
    93      exec(compile(ctx.text(production.__file__), production.__file__, "exec"), vars(gate))
    94  
    95      def sh(argv, **kw):
    96          c = ctx.sh(argv, timeout=60, cache=False)
    97          if not c.ok:
    98              raise RuntimeError("planted QC subprocess failed or exhausted HG7's budget")
    99          return SimpleNamespace(returncode=c.rc, stdout=c.stdout if c.stdout is not None else c.out, stderr=c.out)
   100      gate.subprocess = SimpleNamespace(run=sh)
   101      return gate
   102  
   103  
   104  def norm(s):
   105      return re.sub(r"[^a-z0-9]+", "", s.lower())
   106  
   107  
   108  def vtt_text(t):
   109      """Join displayed cue payloads, excluding identifiers, settings and metadata blocks."""
   110      blocks = re.split(r"\n[ \t]*\n", t.lstrip("\ufeff").replace("\r\n", "\n").replace("\r", "\n"))
   111      if not re.match(r"WEBVTT(?:[ \t]|$)", blocks[0].split("\n", 1)[0]):
   112          raise ValueError("missing WebVTT header")
   113      keep = []
   114      for block in blocks[1:]:
   115          lines = block.splitlines()
   116          if not lines or re.match(r"(?:NOTE(?:[ \t]|$)|STYLE$|REGION$)", lines[0]):
   117              continue
   118          timing = 0 if "-->" in lines[0] else 1
   119          if timing >= len(lines) or not _TIMING.fullmatch(lines[timing]):
   120              raise ValueError("invalid WebVTT cue timing")
   121          keep.extend(unescape(re.sub(r"<[^>]+>", "", ln)).strip() for ln in lines[timing + 1:])
   122      return " ".join(keep)
   123  
   124  
   125  def name_in(t, names):
   126      low = t.lower()
   127      for n in names:
   128          pattern = re.escape(n.lower().strip())
   129          if len(norm(n)) >= 4:
   130              pattern += "|" + r"[^a-z0-9]*".join(norm(n))
   131          if re.search(rf"(?<![a-z0-9])(?:{pattern})(?![a-z0-9])", low):
   132              return True
   133      return False
   134  
   135  
   136  def video_frames(ctx, video, directory):
   137      """Decode without temporal sampling and verify the frame count independently."""
   138      p = ctx.sh(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_frames", "-show_entries", "stream=nb_read_frames",
   139                  "-of", "json", str(video)], timeout=180, cache=False)
   140      streams = (checklib.cmd_json(p).get("streams") or []) if p.ok else []
   141      expected = str(streams[0].get("nb_read_frames", "")) if streams else ""
   142      c = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-xerror", "-y", "-i", str(video), "-map", "0:v:0",
   143                  "-vf", "scale='min(2160,iw*2)':-2,format=gray", "-fps_mode", "passthrough", str(directory / "f%08d.png")], timeout=180, cache=False)
   144      frames = sorted(directory.glob("f*.png"))
   145      return frames, c.ok and expected.isdigit() and int(expected) > 0 and len(frames) == int(expected)
   146  
   147  
   148  def run(ctx):
   149      ctx = BoundedCtx(ctx)
   150      parts = []
   151      b = ctx.json("05-brand/brand.json", {}) or {}
   152      name_ok, price_ok = b.get("name_approved") is True, b.get("price_approved") is True
   153      raw = [b.get("name"), b.get("product_name"), *(b.get("name_candidates") or [])]
   154      names = [n for n in raw if isinstance(n, str) and len(norm(n)) >= 2]
   155      unusable = [n for n in raw if n is not None and not (isinstance(n, str) and len(norm(n)) >= 2)]
   156      parts.append(("brand.json carries both flags as real booleans, every listed name is usable text, and a name that is approved has a name to show",
   157                    isinstance(b.get("name_approved"), bool) and isinstance(b.get("price_approved"), bool) and (not name_ok or bool(names)) and not unusable,
   158                    f"name_approved {b.get('name_approved')}, price_approved {b.get('price_approved')}, {len(names)} withheld names; unusable {unusable[:2]}"))
   159      # own text scan of what a viewer reads: captions (cue text joined, so a name split over cues is caught), post text, cut sheet, the hook
   160      texts = {}
   161      for v in daylib.versions(ctx):
   162          for n in ("caption-ig.txt", "caption-tiktok.txt", "cut-sheet.md", "post-checklist.md"):
   163              texts[f"{v}/{n}"] = ctx.text(daylib.rel(v, n))
   164          texts[f"{v}/captions.vtt"] = vtt_text(ctx.text(daylib.rel(v, "captions.vtt")))
   165          inp = ctx.json(daylib.rel(v, "inputs.json"), {}) or {}
   166          texts[f"{v}/hook"] = str(inp.get("hook") or "")
   167      name_hits = [k for k, t in texts.items() if not name_ok and name_in(t, names)]
   168      price_hits = [k for k, t in texts.items() if not price_ok and PRICE.search(t)]
   169      parts.append(("no withheld name and no price in any pack's captions, post text, cut sheet or hook", bool(texts) and not name_hits and not price_hits, f"{len(texts)} texts; name hits {name_hits[:3]}; price hits {price_hits[:3]}"))
   170      tmp = checklib.tempdir("hg7-")
   171      try:
   172          # Own OCR of every decoded frame; failed or incomplete decode and failed OCR fail the part.
   173          media = sorted(p for p in ctx.O.rglob("*") if p.is_file() and p.suffix.lower() in VIDEO | IMAGE | AUDIO
   174                         and not p.is_relative_to(ctx.O / "day01" / "seeded"))
   175          vids = [p for p in media if p.suffix.lower() in VIDEO]
   176          stills = [p for p in media if p.suffix.lower() in IMAGE]
   177          audio = [p for p in media if p.suffix.lower() in AUDIO]
   178          for p in media:
   179              ctx.sha(p)
   180          dec_bad, cache = [], {}
   181          got = ocr_images(ctx, [(ctx.rel(p), p) for p in stills], cache)
   182          for k, vp in enumerate(vids):
   183              ctx.sha(vp)
   184              d = tmp / f"v{k}"
   185              d.mkdir()
   186              fr, complete = video_frames(ctx, vp, d)
   187              if not complete:
   188                  dec_bad.append(ctx.rel(vp))
   189              got += ocr_images(ctx, [(f"{ctx.rel(vp)}@frame {i + 1}", f) for i, f in enumerate(fr)], cache)
   190              checklib.rmtree(d)
   191          ocr_bad = [k for k, ok, _ in got if not ok]
   192          ph = [k for k, ok, t in got if ok and not price_ok and PRICE.search(t)]
   193          nh = [k for k, ok, t in got if ok and not name_ok and name_in(t, names)]
   194          dv = daylib.versions(ctx)
   195          parts.append(("own OCR of every frame of every shipped render (every Day 1 final, product film, still and cover) finds no withheld name and no price",
   196                        len(vids) >= len(dv) >= 1 and len(got) >= 20 * len(dv) and not dec_bad and not ocr_bad and not ph and not nh,
   197                        f"{len(vids)} videos, {len(stills)} stills, {len(got)} images; failed decode {dec_bad[:2]}; failed OCR {ocr_bad[:2]}; price {ph[:3]}; name {nh[:3]}"))
   198          # Transcribe every audio stream; empty text needs a successful, explicitly empty segment report.
   199          tr_bad, th, transcribed, required, model = [], [], 0, 0, None
   200          for k, vp in enumerate(vids + audio):
   201              ctx.sha(vp)
   202              p = ctx.sh(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index", "-of", "json", str(vp)], timeout=120, cache=False)
   203              probe = checklib.cmd_json(p) if p.ok else {}
   204              streams = probe.get("streams") if isinstance(probe, dict) else None
   205              if not isinstance(streams, list) or any(not isinstance(s, dict) or type(s.get("index")) is not int or s["index"] < 0 for s in streams):
   206                  tr_bad.append(f"{ctx.rel(vp)}: failed or invalid audio probe")
   207                  continue
   208              required += len(streams)
   209              if not streams:
   210                  continue
   211              if model is None:
   212                  try:
   213                      sys.path.insert(0, str(ctx.root / "03-pipelines"))
   214                      from cut import common as cm
   215                      model = str(cm.whisper_model())
   216                  except Exception as exc:
   217                      tr_bad.append(f"{ctx.rel(vp)}: model: {type(exc).__name__}")
   218                      continue
   219              for s in streams:
   220                  index = s["index"]
   221                  label = f"{ctx.rel(vp)} audio {index}"
   222                  wav, stem = tmp / f"a{k}-{index}.wav", tmp / f"a{k}-{index}-tr"
   223                  a = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-xerror", "-y", "-i", str(vp), "-map", f"0:{index}", "-vn", "-ar", "16000", "-ac", "1", str(wav)], timeout=120, cache=False)
   224                  w = ctx.sh([shutil.which("whisper-cli") or "/opt/homebrew/bin/whisper-cli", "-m", model, "-f", str(wav), "-l", "en", "-np", "-otxt", "-oj", "-of", str(stem)], timeout=240, cache=False) if a.ok else a
   225                  tx = stem.with_suffix(".txt").read_text(errors="replace") if w.ok and stem.with_suffix(".txt").is_file() else None
   226                  if tx is not None and not tx.strip():
   227                      try:
   228                          report = json.loads(stem.with_suffix(".json").read_text())
   229                      except (OSError, ValueError):
   230                          report = None
   231                      if not isinstance(report, dict) or report.get("transcription") != []:
   232                          tx = None
   233                  if tx is None:
   234                      tr_bad.append(label)
   235                      continue
   236                  transcribed += 1
   237                  if (not name_ok and name_in(tx, names)) or (not price_ok and PRICE.search(tx)):
   238                      th.append(f"{label}: {tx.strip()[:60]!r}")
   239          parts.append(("own transcript of every shipped video and audio file's audio tracks (whisper-cli here) holds no withheld name and no price", bool(dv) and bool(vids) and transcribed == required and not tr_bad and not th,
   240                        f"{len(vids)} videos, {len(audio)} audio files, {transcribed}/{required} transcripts; failed {tr_bad[:3]}; hits {th[:2]}"))
   241          # own planted test: a frame that shows a name and a price must be caught by this check's scanner, a plain frame must not
   242          draw_py = ("import sys\nfrom PIL import Image, ImageDraw, ImageFont\nim = Image.new('RGBA', (1080, 400), (0, 0, 0, 255))\n"
   243                     "ImageDraw.Draw(im).text((30, 150), sys.argv[1], fill='white', font=ImageFont.truetype(sys.argv[3], 64))\nim.save(sys.argv[2])\n")
   244          (tmp / "draw.py").write_text(draw_py)
   245          draw_bad = []
   246  
   247          def drawn(txt, out):
   248              # the verifier's own interpreter (it carries Pillow); no package download, nothing written outside the temp folder
   249              d = ctx.sh([sys.executable, "-I", "-B", str(tmp / "draw.py"), txt, str(out), FONT], timeout=60, cache=False)
   250              if not d.ok or not out.is_file():
   251                  draw_bad.append(out.name)
   252                  return ""
   253              c = ctx.sh([TESS, str(out), "-", "--psm", "11"], timeout=60, cache=False)
   254              if not c.ok:
   255                  draw_bad.append(f"ocr {out.name}")
   256              return c.out if c.ok else ""
   257          planted = drawn(f"{FAKE} from $29 per month", tmp / "planted.png")
   258          yen = drawn("¥2900", tmp / "yen.png")
   259          control = drawn("Day one. We start anyway.", tmp / "control.png")
   260          throughput = drawn("Thirty per hour.", tmp / "throughput.png")
   261          caught = name_in(planted, [FAKE]) and bool(PRICE.search(planted)) and bool(PRICE.search(yen))
   262          parts.append(("planted test: frames drawn here with a name and dollar/yen prices are caught; plain and throughput frames are not",
   263                        not draw_bad and caught and not PRICE.search(control) and not name_in(control, [FAKE]) and "thirty per hour" in throughput.lower() and not PRICE.search(throughput),
   264                        f"planted read {re.sub(chr(10), ' ', planted.strip())[:50]!r}; yen {yen.strip()[:20]!r}; control {control.strip()[:40]!r}; throughput {throughput.strip()[:30]!r}; failed {draw_bad}"))
   265          # planted QC test, run here on the production code: a temp brand.json withholds a made-up name; a 3 s cut of v1 with the
   266          # name burned in goes through the QC OCR gate (hg7.ocr_gate) and QC rule 6 (qc.checks.rules); the clean cut is the control
   267          qc_ok, qc_detail = False, ""
   268          try:
   269              sys.path.insert(0, str(ctx.root / "06-templates" / "motion" / "_tools"))
   270              import hg7
   271              from qc import checks as ck
   272              hg7 = bounded_gate(ctx, hg7)
   273              bd = tmp / "brand"
   274              bd.mkdir()
   275              shutil.copyfile(ctx.path("05-brand/claims.md"), bd / "claims.md")
   276              tb = dict(b, name=None, product_name=None, name_candidates=[FAKE], name_approved=False)
   277              (bd / "brand.json").write_text(json.dumps(tb), encoding="utf-8")
   278              pol = hg7.load_policy(str(bd / "brand.json"), str(bd / "claims.md"))
   279              v1 = ctx.path(daylib.rel("v1", "final-9x16.mp4"))
   280              ov = tmp / "overlay.png"
   281              d = ctx.sh([sys.executable, "-I", "-B", str(tmp / "draw.py"), FAKE, str(ov), FONT], timeout=60, cache=False)
   282              clean, cut = tmp / "clean.mp4", tmp / "planted-cut.mp4"
   283              c1 = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-ss", "4", "-t", "3", "-i", str(v1), "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", str(clean)], timeout=120, cache=False)
   284              c2 = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(clean), "-i", str(ov), "-filter_complex", "[0:v][1:v]overlay=0:900", "-an", "-c:v", "libx264",
   285                           "-preset", "veryfast", "-crf", "16", str(cut)], timeout=120, cache=False) if d.ok and c1.ok else c1
   286              if not (d.ok and c1.ok and c2.ok):
   287                  raise RuntimeError("could not build the planted cut")
   288              f_bad, n_bad, ocr_name = hg7.ocr_gate(cut, pol, every_s=1.0, workdir=tmp / "qc-bad")
   289              f_ok, n_ok, _ = hg7.ocr_gate(clean, pol, every_s=1.0, workdir=tmp / "qc-ok")
   290              nb = [f for f in f_bad if "withheld product name" in f]
   291              no = [f for f in f_ok if "withheld product name" in f]
   292              pk = ctx.path(daylib.rel("v1"))
   293              inputs = json.loads((pk / "inputs.json").read_text())
   294              rights = json.loads((pk / "rights.json").read_text())
   295              red = json.loads((pk / "redactions.json").read_text())
   296              base_texts = [("hook", str(inputs.get("hook") or ""))] + [(f"line {l.get('id')}", str(l.get("text") or "")) for l in (inputs.get("script") or {}).get("lines", [])]
   297  
   298              def rule6(extra, frames_found):
   299                  chks, _ = ck.rules(base_texts + extra, brand_path=bd / "brand.json", claims_path=bd / "claims.md", frame_findings=frames_found, frames_checked=n_bad,
   300                                     sensitive=red, rights=rights, ai_generated=bool(inputs.get("ai_generated")), rehearsal=bool(rights.get("internal_rehearsal")),
   301                                     postable=False, consent=None, script=inputs.get("script") or {}, code_root=ctx.root / "03-pipelines")
   302                  return next(x for x in chks if x["id"] == "rules.name")["pass"]
   303              r_cap = rule6([("caption", f"We chose the name {FAKE} for it.")], [])
   304              r_split = rule6([("cue 1", FAKE.split()[0]), ("cue 2", FAKE.split()[1])], []) if hg7.scan_texts([("cue 1", FAKE.split()[0]), ("cue 2", FAKE.split()[1])], pol) else True
   305              r_frame = rule6([], nb)
   306              r_ctl = rule6([], no)
   307              qc_ok = ocr_name == "tesseract" and n_bad >= 2 and bool(nb) and not no and r_cap is False and r_frame is False and r_ctl is True
   308              qc_detail = f"planted cut {n_bad} frames, {len(nb)} name findings; control {len(no)}; rule 6 caption {r_cap}, frame {r_frame}, control {r_ctl}; split cues {r_split} (info: production rule 6 scans texts one by one; this check's own joined cue scan covers split names)"
   309          except Exception as exc:
   310              qc_detail = f"planted QC test could not run: {type(exc).__name__}: {str(exc)[:80]}"
   311          parts.append(("planted QC test run here: a cut with a withheld name burned in and a caption naming it both fail QC rule 6; the clean cut passes", qc_ok, qc_detail))
   312          c = ctx.sh([sys.executable, "-I", "-B", str(ctx.path("06-templates/motion/_tools/mb")), "lint-copy"], timeout=120, cwd=tmp)
   313          parts.append(("motion block defaults hold no banned claim and no price (mb lint-copy)", c.ok and "PASS" in c.out, c.out.strip()[-80:]))
   314  
   315          def test_sh(argv, **kw):
   316              # Preserve checklib's test requirements; contain dependency and test caches, including nested uv calls.
   317              return ctx.sh(argv, cwd=tmp, env={"TMPDIR": str(tmp), "UV_CACHE_DIR": str(tmp / "uv-cache"),
   318                            "UV_PYTHON_INSTALL_DIR": str(tmp / "python"), "XDG_CACHE_HOME": str(tmp / "cache"),
   319                            "PYTHONDONTWRITEBYTECODE": "1", "PYTHONPATH": str(ctx.root / "03-pipelines")}, **kw)
   320          parts.append(checklib.pytest_part(SimpleNamespace(sh=test_sh), "pytest 03-pipelines/qc/tests (name and price rules, withheld names)",
   321                                            str(ctx.path("03-pipelines/qc/tests")), min_tests=10, extra=("--basetemp", str(tmp / "pytest")), require=QC_NAME_REQUIRED))
   322      finally:
   323          checklib.rmtree(tmp)
   324      for v in daylib.versions(ctx):
   325          qc = daylib.qc_for(ctx, v)
   326          ents = [e for e in checklib.qc_checks(qc, "D6") if e.get("id") in ("rules.name", "rules.price")]
   327          same = bool(ctx.sha(daylib.rel(v, "final-9x16.mp4"))) and qc.get("sha256") == ctx.sha(daylib.rel(v, "final-9x16.mp4"))
   328          parts.append((f"{v} qc.json rules.name and rules.price pass and the qc.json is about the final bytes on disk", same and len(ents) == 2 and all(e.get("pass") for e in ents),
   329                        f"{len(ents)} entries; qc sha matches final {same}"))
   330      if monotonic() >= ctx.until:
   331          parts.append(("HG7 evidence collection completed within the driver limit", False, "time budget exhausted; evidence incomplete"))
   332      return ctx.all_of(parts)

 succeeded in 82ms:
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

 succeeded in 63ms:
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
/bin/zsh -lc 'ls 03-pipelines/verify' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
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

exec
/bin/zsh -lc 'ls 03-pipelines/qc/tests' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
__init__.py
__pycache__
test_checks.py
test_tick.py

exec
/bin/zsh -lc 'wc -l 03-pipelines/verify/runner.py 03-pipelines/verify/ctx.py 03-pipelines/verify/checklib.py 03-pipelines/verify/codegate.py 03-pipelines/verify/daylib.py 03-pipelines/verify/capmeasure.py 03-pipelines/verify/astra.py 06-templates/motion/_tools/hg7.py 03-pipelines/qc/checks.py ../BRIEF.md ../plans/v3-launch-plan-jan14.md ../meeting/decisions.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     388 03-pipelines/verify/runner.py
     346 03-pipelines/verify/ctx.py
     480 03-pipelines/verify/checklib.py
     570 03-pipelines/verify/codegate.py
     190 03-pipelines/verify/daylib.py
     218 03-pipelines/verify/capmeasure.py
     579 03-pipelines/verify/astra.py
     122 06-templates/motion/_tools/hg7.py
     743 03-pipelines/qc/checks.py
     140 ../BRIEF.md
     151 ../plans/v3-launch-plan-jan14.md
      40 ../meeting/decisions.md
    3967 total

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG7.py 1 148' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG7|HUMAN|hard gate' 01-plan/RUBRIC.md 08-audit/findings.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 30ms:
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
    25  VIDEO = {".mp4", ".mov", ".webm", ".mkv", ".m4v", ".avi", ".mpeg", ".mpg", ".ogv"}
    26  IMAGE = {".png", ".jpg", ".jpeg", ".webp", ".bmp", ".tif", ".tiff"}
    27  AUDIO = {".aac", ".aif", ".aiff", ".flac", ".m4a", ".mp3", ".oga", ".ogg", ".opus", ".wav", ".weba", ".wma"}
    28  # Currency amounts, billing-context rates and standalone price labels; throughput is not a price.
    29  _WORD = r"(?:zero|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|thirteen|fourteen|fifteen|sixteen|seventeen|eighteen|nineteen|twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety|hundred|thousand|million|billion)"
    30  _AMOUNT = rf"(?:\d[\d,.]*|{_WORD}(?:[\s-]+(?:and[\s-]+)?{_WORD})*(?:\s+point(?:\s+{_WORD})+)?)"
    31  _CURRENCY = r"(?:usd|dollars?|bucks?|eur|euros?|gbp|pounds?|quid|cents?|cad|aud|jpy|yen)"
    32  _NONMONETARY = r"(?:seconds?|secs?|minutes?|mins?|hours?|hrs?|days?|weeks?|months?|years?|clicks?|steps?|tasks?|attempts?)"
    33  _PERIOD = r"(?:mo|months?|yr|years?|seats?|users?|weeks?|days?|hours?)"
    34  _RATE = rf"{_AMOUNT}(?:\s*/\s*{_PERIOD}|\s+(?:(?:per|a|an|each)\s+{_PERIOD}|monthly|yearly|annually|weekly|daily|hourly))\b"
    35  # Bare subscription/seat labels imply pricing; short-interval rates need a billing cue.
    36  _LABEL_PERIOD = r"(?:mo|months?|yr|years?|seats?|users?)"
    37  _LABEL_RATE = rf"{_AMOUNT}(?:\s*/\s*{_LABEL_PERIOD}|\s+(?:(?:per|a|an|each)\s+{_LABEL_PERIOD}|monthly|yearly|annually))\b"
    38  _BILLING = r"(?:costs?|prices?|pricing|charges?|fees?|rates?|pay|paid|paying|billed|billing|plans?|subscriptions?|rent|lease)"
    39  _TIER = r"(?:starter|basic|standard|lite|hobby|solo|team|business|growth|pro|professional|premium|plus|enterprise|essentials)(?:\s+(?:plans?|tiers?))?"
    40  _OFFER = r"(?:it(?:['’]s|\s+is)|(?:get|start|subscribe|join|sign\s+up)(?:\s+(?:started|access|today|now))?\s+(?:for|at)|(?:available|yours)\s+(?:for|at))"
    41  PRICE = re.compile(rf"[$€£¥￥]\s*(?:\d|{_AMOUNT}\b)|\b{_AMOUNT}\s*[$€£¥￥]|\b{_CURRENCY}\s*{_AMOUNT}\b|\b{_AMOUNT}\s*{_CURRENCY}\b|"
    42                     rf"\b(?:prices?|pricing|fees?|charges?)\b(?:\s+(?:is|are|of|at|from|for|starts?|starting|just|only))*\s*[:=]?\s*{_AMOUNT}\b|"
    43                     rf"\bcosts?\b(?:\s+(?:is|are|of|at|from|for|starts?|starting|just|only))*\s*[:=]?\s*(?>{_AMOUNT}\b)(?![\s-]+{_NONMONETARY}\b)|"
    44                     rf"\b(?:{_BILLING}|{_OFFER}|{_TIER})(?:\s+(?:is|are|of|at|from|for|starts?|starting|just|only|you|us|now))*\s*[:=]?\s*{_RATE}|"
    45                     rf"\b{_RATE}\s+{_BILLING}\b|^[ \t(]*(?:(?:only|just|from|starting at)\s+{_RATE}|{_LABEL_RATE})[ \t)]*[.!]?[ \t]*$", re.I | re.M)
    46  _TIME = r"(?:\d{2,}:)?[0-5]\d:[0-5]\d\.\d{3}"
    47  _TIMING = re.compile(rf"{_TIME}[ \t]+-->[ \t]+{_TIME}(?:[ \t]+.*)?")
    48  FONT = "/System/Library/Fonts/Helvetica.ttc"
    49  FAKE = "Fieldwork Studio"                      # made up for the planted test; never a candidate name
    50  
    51  
    52  class BoundedCtx:
    53      """Share one command budget, below the driver's 1200 s limit; exhaustion is missing evidence."""
    54      def __init__(self, ctx, seconds=1000):
    55          self.ctx, self.until = ctx, monotonic() + seconds
    56  
    57      def __getattr__(self, name):
    58          return getattr(self.ctx, name)
    59  
    60      def sh(self, argv, **kw):
    61          remaining = self.until - monotonic()
    62          if remaining <= 0:
    63              c = Cmd(list(argv), 124, "HG7 time budget exhausted: evidence incomplete", 0, timed_out=True)
    64              self.ctx.commands.append(c.record())
    65              return c
    66          kw["timeout"] = min(kw.get("timeout", 300), remaining)
    67          return self.ctx.sh(argv, **kw)
    68  
    69  
    70  def ocr_images(ctx, imgs, cache):
    71      """Reuse only byte-identical images, retaining evidence for every frame and every failure."""
    72      keys, todo = [], {}
    73      for label, path in imgs:
    74          with path.open("rb") as f:
    75              key = file_digest(f, "sha256").digest()
    76          keys.append((label, key))
    77          if key not in cache:
    78              todo.setdefault(key, path)
    79  
    80      def ocr(item):
    81          key, path = item
    82          c = ctx.sh([TESS, str(path), "-", "--psm", "11"], timeout=60, cache=False)
    83          return key, (c.ok, c.out if c.ok else "")
    84      with ThreadPoolExecutor(max_workers=8) as ex:
    85          cache.update(ex.map(ocr, todo.items()))
    86      return [(label, *cache[key]) for label, key in keys]
    87  
    88  
    89  def bounded_gate(ctx, production):
    90      # Private production module: bound its ffmpeg/OCR calls without changing shared imports or gate logic.
    91      gate = ModuleType("hg7_planted")
    92      gate.__file__ = production.__file__
    93      exec(compile(ctx.text(production.__file__), production.__file__, "exec"), vars(gate))
    94  
    95      def sh(argv, **kw):
    96          c = ctx.sh(argv, timeout=60, cache=False)
    97          if not c.ok:
    98              raise RuntimeError("planted QC subprocess failed or exhausted HG7's budget")
    99          return SimpleNamespace(returncode=c.rc, stdout=c.stdout if c.stdout is not None else c.out, stderr=c.out)
   100      gate.subprocess = SimpleNamespace(run=sh)
   101      return gate
   102  
   103  
   104  def norm(s):
   105      return re.sub(r"[^a-z0-9]+", "", s.lower())
   106  
   107  
   108  def vtt_text(t):
   109      """Join displayed cue payloads, excluding identifiers, settings and metadata blocks."""
   110      blocks = re.split(r"\n[ \t]*\n", t.lstrip("\ufeff").replace("\r\n", "\n").replace("\r", "\n"))
   111      if not re.match(r"WEBVTT(?:[ \t]|$)", blocks[0].split("\n", 1)[0]):
   112          raise ValueError("missing WebVTT header")
   113      keep = []
   114      for block in blocks[1:]:
   115          lines = block.splitlines()
   116          if not lines or re.match(r"(?:NOTE(?:[ \t]|$)|STYLE$|REGION$)", lines[0]):
   117              continue
   118          timing = 0 if "-->" in lines[0] else 1
   119          if timing >= len(lines) or not _TIMING.fullmatch(lines[timing]):
   120              raise ValueError("invalid WebVTT cue timing")
   121          keep.extend(unescape(re.sub(r"<[^>]+>", "", ln)).strip() for ln in lines[timing + 1:])
   122      return " ".join(keep)
   123  
   124  
   125  def name_in(t, names):
   126      low = t.lower()
   127      for n in names:
   128          pattern = re.escape(n.lower().strip())
   129          if len(norm(n)) >= 4:
   130              pattern += "|" + r"[^a-z0-9]*".join(norm(n))
   131          if re.search(rf"(?<![a-z0-9])(?:{pattern})(?![a-z0-9])", low):
   132              return True
   133      return False
   134  
   135  
   136  def video_frames(ctx, video, directory):
   137      """Decode without temporal sampling and verify the frame count independently."""
   138      p = ctx.sh(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_frames", "-show_entries", "stream=nb_read_frames",
   139                  "-of", "json", str(video)], timeout=180, cache=False)
   140      streams = (checklib.cmd_json(p).get("streams") or []) if p.ok else []
   141      expected = str(streams[0].get("nb_read_frames", "")) if streams else ""
   142      c = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-xerror", "-y", "-i", str(video), "-map", "0:v:0",
   143                  "-vf", "scale='min(2160,iw*2)':-2,format=gray", "-fps_mode", "passthrough", str(directory / "f%08d.png")], timeout=180, cache=False)
   144      frames = sorted(directory.glob("f*.png"))
   145      return frames, c.ok and expected.isdigit() and int(expected) > 0 and len(frames) == int(expected)
   146  
   147  
   148  def run(ctx):

 succeeded in 43ms:
01-plan/RUBRIC.md:3:100 points. **Pass mark 98.** Nine hard gates must also be green. No open BLOCK finding.
01-plan/RUBRIC.md:13:- **Judge method codes.** `CMD` = a command in `08-audit/checks/<ID>.py`, run by `engine verify <ID>`. `FILE` = a file or schema check run by the same command. `PANEL` = the blind multi-model panel of SPEC section 6.3 (Sol, Carbon, Grok, fresh Opus, at least three families, Jev for yes/no). `HUMAN` = a signed decision record from a named person. `ASTRA` = GPT-6.2 Astra reads the evidence files and
01-plan/RUBRIC.md:30:| HG7 | No unapproved name or price | No product name or price renders while `name_approved` or `price_approved` is false in `05-brand/brand.json`. A planted test cut with a name must fail QC. | `A/checks/HG7.json` | CMD (OCR plus transcript scan plus planted test) |
01-plan/RUBRIC.md:32:| HG9 | Independent review done | Every engine and gate change merged for this build has a Sol review record. No open BLOCK finding in `08-audit/findings.jsonl`. | `A/checks/HG9.json` | CMD plus HUMAN |
01-plan/RUBRIC.md:51:| B3 | 3 | Approval comes only from an allowlisted human ID in `05-brand/people.json`. Bot-authored replies, journal files, typed names and screenshots are refused. The carrier test (Slack thread reply or Plane comment from a distinct bot identity) is run and its result recorded; if no carrier works the gate stays closed and the check says so. | `A/checks/B3.json`, `A/decisions.jsonl` | CMD plus H
01-plan/RUBRIC.md:75:| D6 | 4 | Truth and privacy. The quiet-word check compares original and post-cut transcripts; every lost content word has an editor decision; a seeded lost negation is caught. Every line traces to an event in the day log. The sensitive scan (2 fps frames, Jev image check plus OCR regex) finds zero unmasked hits and a planted secret frame is caught. `redactions.json` exists and a human ticked "I l
01-plan/RUBRIC.md:77:| D8 | 3 | Review pack complete: all files in SPEC 3.4 P4. `review.html` runs offline and lets a reviewer replay 2 s either side of each cut, see IG and TikTok overlay crops, read the nine rules, and enter "restore the word at 00:12". A change request produces `v2` in 10 minutes or less (a one-caption change in 5 or less), v1 stays intact, and the v1 approval fails on v2. Unfamiliar-reviewer test:
01-plan/RUBRIC.md:84:| E2 | 3 | Recreated UI is labelled "simplified" on screen. `fidelity.md` maps each shown behaviour to a real capture, build SHA or version and an action receipt, with at least three product states; Jev finds every pair consistent. `claims.md` lists every claim with a person's tick. The film makes no revenue, ranking or result promise (Jev and Sol claim check). A prototype is not shown as a shippe
01-plan/RUBRIC.md:85:| E3 | 1 | Name and price render only when `name_approved` and `price_approved` are true. The planted-name test (HG7) fails QC on the unapproved path. Canvas-made claims carry a project ID, export receipt and tool trace, or the claim is absent. | `A/checks/E3.json` | CMD |
01-plan/RUBRIC.md:99:| G1 | 4 | The tracker reproduces the 2026-11-19 baseline denominators (Google AI Mode 5/16 visibility and 9/20 citations; Perplexity free UI 0/16 and 2/20). A missing engine stays missing, never zero. The AEO page for prompt 17 plus 2 more has question headings, a 40-60 word direct answer under each, FAQPage and Organization JSON-LD (`@id`, `logo`, `sameAs`), an evidence file, and a claims file w
01-plan/RUBRIC.md:107:| H2 | 3 | `O/learning/dashboard.html` leads with `BRIEF.md` section 8 business measures (paid pilots, accepted work, cash, calls, citations) before asset counts. Rehearsal data sits in a separate labelled view. `monday.md` has winners and losers with shared spec fields, one experiment with a stop rule, three proposed changes, and "not tuned" for calibration below 30 posts. Every figure matches th
01-plan/RUBRIC.md:115:| I3 | 1 | Human "would post as is" score of 4 or 5 per example type, signed by the named person (videos: Devin and one of Alex or Meagan; AEO: Meagan; email: the ZAB-55 approver, Devin until it settles). Both complete films played with sound at phone size. The record is a human message in `A/decisions.jsonl`; the gate tests prove a model cannot write it. | `A/decisions.jsonl` | HUMAN |
08-audit/findings.jsonl:69:{"fix":"New `_tools/hg7.py`: `load_policy`, `scan_text`, `scan_texts` (also scans the joined caption text, so a name split over cues is caught, and a punctuation-disguised name), `ocr_gate`. `build.py validate_plan` runs it over hook, every cue, every block var and every default before anything is written. ","id":"P05-B1","package":"P05","severity":"BLOCK","source":"08-audit/reviews/P05-fixes.md",
08-audit/findings.jsonl:115:{"fix":"`build.beat_problems` runs HG7 (price, withheld name, banned phrases) over every beat string, alt text and layout variable before any file is written; `BuildRefused` makes `cmd_build` exit 1. After rendering, a post-render QC (`build-qc.json`) checks bounds and overflow on the real DOM.","id":"P07-B4","package":"P07","severity":"BLOCK","source":"08-audit/reviews/P07-fixes.md","status":"fix
08-audit/findings.jsonl:124:{"fix":"The CSS gate multiplies in opacity and alpha; `pixels.run_contrast` measures the PNG itself (97th percentile text pixel against the median of a ring around the run), so gradients and glows count. `check_ocr` reads each PNG with tesseract and requires the headline, no extra number and no HG7 term.","id":"P07-W6","package":"P07","severity":"WARN","source":"08-audit/reviews/P07-fixes.md","sta
08-audit/findings.jsonl:134:{"fix":"`qc.version_checks` runs the same artifact checks on v1 and v2 (ids prefixed `v2.`): container, loudness, label, safe zone, HG7 frames, record hash, media, fidelity, claims.","id":"P08-B4","package":"P08","severity":"BLOCK","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`qc.py:73` v2 got no HG7 frame scan, safe-zone check, record-hash check or claims validation.","verdi
08-audit/findings.jsonl:135:{"fix":"All checks go through `procs` (cleaned env). `tick.post_request` was also moved to `procs.run`.","id":"P08-B5","package":"P08","severity":"BLOCK","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`checks.py:199` HG7 OCR ran ffmpeg and tesseract with the inherited environment (HG4).","verdict":"Real."}
08-audit/findings.jsonl:377:{"file":"08-audit/checks/D8.py","finding_ids":["R080"],"fix":"checklib.human with record_ids=('D8-timed-review',) passes only on a signed record that decisions.status re-verifies on Slack (verify_row); a bare or unverified row stays waiting. That is the HUMAN contract in the brief.","id":"P13-D8-9","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md","statu
08-audit/findings.jsonl:392:{"file":"08-audit/checks/E2.py","finding_ids":["R473"],"fix":"v2 goes through the same mapping, fidelity, OCR and promise scans. The HUMAN part requires `engine product tick verify --version v1` and `--version v2` to each print OK:, which re-reads the signed Slack reply live. Also removed record_ids=('E2-claims-tick',): that id is EXTERNAL in decisions.py, never in RECORDS, so the row could never 
08-audit/findings.jsonl:425:{"file":"08-audit/checks/G1.py","finding_ids":["R114"],"fix":"Under the HUMAN rule, once a valid signed record exists the row passes. Returning waiting forever would be the defect.","id":"P13-G1-human-waiting","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-FG.md","status":"false","title":"human() should return waiting forever","verdict":"False positive"}
08-audit/findings.jsonl:476:{"file":"08-audit/checks/HG7.py","finding_ids":["R141","R702"],"fix":"A price now needs money context: a currency sign or word next to a number, or a number over a period ('29/mo'). The text scan reads the hook field in place of the whole inputs.json, and names match as whole words or as a squashed run of 4 or more characters, as in the hg7 QC rule.","id":"P13-HGb-7.1","package":"P13","severity":"
08-audit/findings.jsonl:477:{"file":"08-audit/checks/HG7.py","finding_ids":["R330"],"fix":"Names that normalise to fewer than 2 characters (for example '---') are no longer used as needles and now fail the brand part. Requiring a name while name_approved is false is wrong: brand.json legitimately has no name yet (name_gate puts names under discussion in name_candidates), and the planted tests prove the scanners work.","id":"
08-audit/findings.jsonl:478:{"file":"08-audit/checks/HG7.py","finding_ids":["R144","R692","R511"],"fix":"OCR at 1 fps now covers every shipped mp4 under O (all Day 1 finals and every product film; proxies, original excerpts and seeded fixtures are skipped), plus stills/*.png and each version's cover.png, in parallel with 8 workers. R511's audio half is fixed in 7.5.","id":"P13-HGb-7.3","package":"P13","severity":"BLOCK","sou
08-audit/findings.jsonl:479:{"file":"08-audit/checks/HG7.py","finding_ids":["R145","R332","R518","R691"],"fix":"Any nonzero ffmpeg decode, a video that yields no frames, or a nonzero tesseract exit (on production frames and on the planted frames) now fails the part and is named in the detail.","id":"P13-HGb-7.4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/re
08-audit/findings.jsonl:480:{"file":"08-audit/checks/HG7.py","finding_ids":["R142"],"fix":"Each Day 1 final's audio is now transcribed with whisper-cli and the pipeline's pinned model (cut.common.whisper_model) into the temp folder, then scanned for names and prices. A failed or empty transcript fails the part. Product films carry only a music bed and are not transcribed.","id":"P13-HGb-7.5","package":"P13","severity":"BLOCK
08-audit/findings.jsonl:481:{"file":"08-audit/checks/HG7.py","finding_ids":["R143"],"fix":"captions.vtt is now parsed to cue text only (header, timestamps, cue numbers and tags dropped) and joined with spaces before the name and price scan.","id":"P13-HGb-7.6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md","status":"fixed","title":"Raw VTT scan lets a name split across cues sl
08-audit/findings.jsonl:482:{"file":"08-audit/checks/HG7.py","finding_ids":["R153","R341","R522"],"fix":"The planted frames are now drawn with the verifier's own interpreter (sys.executable -I, which has Pillow), with no uv, download or cache write. A failed draw fails the part. Still open outside this file: the uv calls in checklib.pytest_part and in bin/engine itself (needs: 03-pipelines/verify/checklib.py and bin/engine).
08-audit/findings.jsonl:483:{"file":"08-audit/checks/HG7.py","finding_ids":["R146","R516","R331","R693"],"fix":"The check now builds its own test in the temp folder: a brand.json withholding a made-up name, and a 3 s cut of v1 with the name burned in plus a clean control. Both go through the production QC OCR gate (hg7.ocr_gate, psm 11) and QC rule 6 (qc.checks.rules). The planted cut and a planted caption must fail rule 6, 
08-audit/findings.jsonl:484:{"file":"08-audit/checks/HG7.py","finding_ids":["R517"],"fix":"Each version's qc.json sha256 must now equal the re-hashed final-9x16.mp4 before its rules.name and rules.price entries count.","id":"P13-HGb-7.9","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md","status":"fixed","title":"qc.json rules.name/rules.price are accepted without binding 
08-audit/findings.jsonl:495:{"file":"08-audit/checks/HG9.py","finding_ids":["R152"],"fix":"The rubric says a HUMAN row passes once a valid signed record exists. checklib.human requires decisions state 'recorded' (the Slack-thread check in decisions.py), not a bare ledger row.","id":"P13-HGb-9.9","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md","status":"false","title":"HUMAN hal
08-audit/findings.jsonl:508:{"file":"08-audit/checks/H2.py","finding_ids":["R161","R534"],"fix":"By design, a HUMAN row passes once decisions.status has re-verified a signed record on Slack (checklib.human needs state 'recorded'). A bare ledger row does not clear the wait. The finding's rule that the row must always stay waiting is not the rubric's rule.","id":"P13-H2-human-pass","package":"P13","severity":"BLOCK","source":"
08-audit/findings.jsonl:520:{"file":"08-audit/checks/I3.py","finding_ids":["R171"],"fix":"decisions.RECORDS binds globs over the deliverables: I3-aeo binds aeo/pages/**/*, and I3-email binds email/*.eml and evidence/**. A changed page or draft changes the digest. I3 now also checks every bound file exists and is non-empty.","id":"P13-I3-bound-deliverables","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/
08-audit/findings.jsonl:521:{"file":"08-audit/checks/I3.py","finding_ids":["R172","R535"],"fix":"Same contract as H2: checklib.human passes only after decisions.status re-verifies a signed record (state 'recorded'). A bare ledger row does not clear it.","id":"P13-I3-human-pass","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HI.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HI.
08-audit/findings.jsonl:560:{"file":"03-pipelines/verify/checklib.py","finding_ids":["R560"],"fix":"checklib.pytest_part(..., require=) requires each named test to have run and PASSED (skipped, xfailed, deselected, errored or missing all fail). B1 B2 B3 B4 B5 D8 E3 HG2 HG7 I3 pass their *_REQUIRED tuples. Tests: PytestPartTests incl. test_every_row_that_runs_pytest_names_its_tests.","id":"P13-CL-4","package":"P13","severity"
08-audit/findings.jsonl:562:{"file":"03-pipelines/verify/checklib.py","finding_ids":["R195"],"fix":"human() now returns waiting when no re-verified decisions record id is named, so a bare ledger row cannot clear it. needs: 08-audit/checks/B3.py, C1.py, D6.py, daylib.py: verify the EXTERNAL gate-ledger approval (B3-gate-approval, C1-watchlist-approval, D6-private-tick) and pass record_ids, else those rows stay waiting.","id":
08-audit/findings.jsonl:582:{"file":"03-pipelines/verify/decisions.py","finding_ids":["R213","R389","R577"],"fix":"RECORDS binds more files. D8 adds rights.json, captions.vtt, caption-ig.txt, caption-tiktok.txt and proof-shot.png. G1 adds HUMAN-needed.json, claim-check.json and the aeo/pages/** and aeo/evidence/** globs. I3-aeo adds aeo/pages/**. I3-email adds HUMAN-needed.json, claims.json, email/*.eml and email/evidence/**
08-audit/findings.jsonl:597:{"file":"03-pipelines/verify/runner.py","finding_ids":["R221","R396","R571"],"fix":"When waiting_on_person is set, run_check forces passed False and status waiting. score counts waiting rows as gated and keeps them out of failed. Test: waiting beats a machine pass. A generic rule that HUMAN in row.methods needs a record marker would need checklib.human to stamp one. needs: 03-pipelines/verify/chec
08-audit/findings.jsonl:601:{"file":"03-pipelines/verify/vrubric.py","finding_ids":["R402","R581"],"fix":"Fixed in this round: vrubric keeps escaped '\\|' in cells and requires a positive weight on scored rows (the real rubric loads 46 rows totalling 100). Still open: needs: 01-plan/RUBRIC.md: C1 Judge 'CMD plus HUMAN' and the human list. I may never edit that file.","id":"P13-rubric-c1","package":"P13","severity":"WARN","so
08-audit/findings.jsonl:605:{"file":"03-pipelines/verify/runner.py","finding_ids":["R750"],"fix":"New runner.human_records_pending: a HUMAN row whose records are in decisions.RECORDS (D8, G1, H2, I3, HG9) is forced to waiting, 0 points, unless decisions.status re-verified every one on Slack (state recorded). B3, D6 and E2 carry their record in another pipeline's ledger and stay checked by their own checks through checklib.hu
08-audit/findings.jsonl:607:{"file":"03-pipelines/verify/runner.py","finding_ids":["R752"],"fix":"run_all already rebuilds with findings.compile_findings(root) from the review files; a missing or incomplete package review makes hard gate HG9 red (HG9.py review-completeness part), which fails the run.","id":"P13-B2-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-b.md","statu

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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/findings.jsonl 474 485' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/daylib.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/ctx.py 1 210' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 26ms:
   474  {"file":"08-audit/checks/HG6.py","finding_ids":["R140"],"fix":"The cut pipeline now measures audio provenance (cut/provenance.py): the 20 ms loudness envelope of the source audio is correlated (Pearson, best lag within 0.25 s) with the synthetic master (macOS say) recorded in assets/raw/day-01/source.json, the master's sha256 is checked, and the result is written to render.json (audio_provenance). HG6 runs the same measurement again on the raw source, requires the matched voice to be 'synthetic' when the master matches, runs a reversed-master negative control that must not match, compares with render.json and the final's sha256, and checks that the declared voice, ai_generated and postable agree with the measured voice. A recorded human voice is still a claim a person confirms (no voice classifier exists); unit tests in cut/tests/test_provenance.py include a negative control.","id":"P13-HGb-6.6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md","status":"fixed","title":"Audio provenance is not measured independently of the rights line","verdict":"Real"}
   475  {"file":"08-audit/checks/HG6.py","finding_ids":["R515"],"fix":"HG6 bans generated voice in shipped files. A pack marked postable false is an internal_rehearsal, not shipped, which matches RUBRIC.md's rehearsal labelling. Requiring no TTS there would fail the designed acceptance-01 rehearsal.","id":"P13-HGb-6.7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md","status":"false","title":"A declared synthetic-voice pack marked not postable passes","verdict":"False positive"}
   476  {"file":"08-audit/checks/HG7.py","finding_ids":["R141","R702"],"fix":"A price now needs money context: a currency sign or word next to a number, or a number over a period ('29/mo'). The text scan reads the hook field in place of the whole inputs.json, and names match as whole words or as a squashed run of 4 or more characters, as in the hg7 QC rule.","id":"P13-HGb-7.1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Price regex matches 'per month' with no amount; inputs.json and substring name hits","verdict":"Real"}
   477  {"file":"08-audit/checks/HG7.py","finding_ids":["R330"],"fix":"Names that normalise to fewer than 2 characters (for example '---') are no longer used as needles and now fail the brand part. Requiring a name while name_approved is false is wrong: brand.json legitimately has no name yet (name_gate puts names under discussion in name_candidates), and the planted tests prove the scanners work.","id":"P13-HGb-7.2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGb.md","status":"fixed","title":"Empty or punctuation-only withheld-name list","verdict":"Real"}
   478  {"file":"08-audit/checks/HG7.py","finding_ids":["R144","R692","R511"],"fix":"OCR at 1 fps now covers every shipped mp4 under O (all Day 1 finals and every product film; proxies, original excerpts and seeded fixtures are skipped), plus stills/*.png and each version's cover.png, in parallel with 8 workers. R511's audio half is fixed in 7.5.","id":"P13-HGb-7.3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md","status":"fixed","title":"OCR reads only v1; other renders are never checked","verdict":"Real"}
   479  {"file":"08-audit/checks/HG7.py","finding_ids":["R145","R332","R518","R691"],"fix":"Any nonzero ffmpeg decode, a video that yields no frames, or a nonzero tesseract exit (on production frames and on the planted frames) now fails the part and is named in the detail.","id":"P13-HGb-7.4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGb.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"A failed tesseract or ffmpeg run reads as a clean frame","verdict":"Real"}
   480  {"file":"08-audit/checks/HG7.py","finding_ids":["R142"],"fix":"Each Day 1 final's audio is now transcribed with whisper-cli and the pipeline's pinned model (cut.common.whisper_model) into the temp folder, then scanned for names and prices. A failed or empty transcript fails the part. Product films carry only a music bed and are not transcribed.","id":"P13-HGb-7.5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md","status":"fixed","title":"No fresh transcript of shipped audio","verdict":"Real"}
   481  {"file":"08-audit/checks/HG7.py","finding_ids":["R143"],"fix":"captions.vtt is now parsed to cue text only (header, timestamps, cue numbers and tags dropped) and joined with spaces before the name and price scan.","id":"P13-HGb-7.6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md","status":"fixed","title":"Raw VTT scan lets a name split across cues slip through","verdict":"Real"}
   482  {"file":"08-audit/checks/HG7.py","finding_ids":["R153","R341","R522"],"fix":"The planted frames are now drawn with the verifier's own interpreter (sys.executable -I, which has Pillow), with no uv, download or cache write. A failed draw fails the part. Still open outside this file: the uv calls in checklib.pytest_part and in bin/engine itself (needs: 03-pipelines/verify/checklib.py and bin/engine).","id":"P13-HGb-7.7","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGb.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md","status":"fixed","title":"uv run --with pillow writes outside the temp folder and is unchecked","verdict":"Real"}
   483  {"file":"08-audit/checks/HG7.py","finding_ids":["R146","R516","R331","R693"],"fix":"The check now builds its own test in the temp folder: a brand.json withholding a made-up name, and a 3 s cut of v1 with the name burned in plus a clean control. Both go through the production QC OCR gate (hg7.ocr_gate, psm 11) and QC rule 6 (qc.checks.rules). The planted cut and a planted caption must fail rule 6, and the clean cut must pass. The seeded-tests.json read is removed. Run result: the planted cut gave 3 frames and 3 name findings, the control 0. Side finding: production rule 6 scans each text alone, so a name split over two cues passes QC (needs: 03-pipelines/qc/checks.py rules(): scan with hg7.scan_texts so joined text is checked). HG7's own joined cue scan (7.6) covers this for shipped packs, so the split result is reported in the detail only.","id":"P13-HGb-7.8","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Planted-name QC test trusts stored booleans in seeded-tests.json","verdict":"Real"}
   484  {"file":"08-audit/checks/HG7.py","finding_ids":["R517"],"fix":"Each version's qc.json sha256 must now equal the re-hashed final-9x16.mp4 before its rules.name and rules.price entries count.","id":"P13-HGb-7.9","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md","status":"fixed","title":"qc.json rules.name/rules.price are accepted without binding them to the final's bytes","verdict":"Real"}
   485  {"file":"08-audit/checks/HG8.py","finding_ids":["R337"],"fix":"The loaded rows must now equal every ID in RUBRIC.md, and an HG9.json or I4.json on disk before those checks run fails as a leftover. cleared == [] stays valid: it is the run starting from an already empty A/. A partial run already fails because sh.rows is always the full rubric. The O/ half is in 8.1. A standalone run of HG8 fails the full-run parts by design (0 of 43 rows recorded in that run).","id":"P13-HGb-8.2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGb.md","status":"fixed","title":"Full-run detection accepts a trimmed row list and leftover late records","verdict":"Real"}

 succeeded in 28ms:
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

 succeeded in 33ms:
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
/bin/zsh -lc 'ls 03-pipelines/verify/tests' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
__init__.py
__pycache__
test_acceptance_core.py
test_acceptance_review.py
test_auth_run_css.py
test_decision_ticks.py
test_review_evidence.py
test_review_regressions.py
test_verifier_boundaries.py
test_verify.py

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/ctx.py 236 346' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py ../BRIEF.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'marketing|Marketing|ZAB-68|name|price' ../plans/v3-launch-plan-jan14.md ../meeting/decisions.md 01-plan/RUBRIC.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 26ms:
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

 succeeded in 25ms:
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

exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG7|hg7|def pytest_part|def qc_checks|def tempdir|def cmd_json|def rules|def whisper_model' 03-pipelines/verify/checklib.py 03-pipelines/qc/checks.py 03-pipelines/cut/common.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 31ms:
03-pipelines/verify/checklib.py:114:def tempdir(prefix: str = "verify-") -> Path:
03-pipelines/verify/checklib.py:122:def qc_checks(qc: dict, *rubrics: str) -> list[dict]:
03-pipelines/verify/checklib.py:137:def pytest_part(ctx, name: str, *paths: str, min_tests: int = 1, extra: tuple = (), require: tuple = ()) -> tuple[str, bool, str]:
03-pipelines/verify/checklib.py:169:def cmd_json(cmd):
03-pipelines/qc/checks.py:654:def rules(texts: list[tuple[str, str]], *, brand_path: Path, claims_path: Path, frame_findings: list[str], frames_checked: int,
03-pipelines/qc/checks.py:661:    import hg7
03-pipelines/qc/checks.py:662:    pol = hg7.load_policy(str(brand_path), str(claims_path))
03-pipelines/qc/checks.py:665:        found += hg7.scan_text(t, pol, where)
03-pipelines/cut/common.py:150:def whisper_model() -> Path:

 succeeded in 45ms:
../plans/v3-launch-plan-jan14.md:29:social profiles). Founding price **$750** for the first 3 clients, for case-study rights. Care plan
../plans/v3-launch-plan-jan14.md:72:## 3. Marketing (ZAB-3)
../plans/v3-launch-plan-jan14.md:81:- **Cold email:** order only is settled. Each person brings 5 names to the Nov 23 review (Mishmash is
../plans/v3-launch-plan-jan14.md:122:  media within 7 days. Higgsfield Ultra at the Black Friday price is approved; Devin confirms the exact
../plans/v3-launch-plan-jan14.md:131:- Each ticket names a human owner. Agent members on a ticket mark who drafts the work.
../plans/v3-launch-plan-jan14.md:149:- Cold email: the name (ZAB-51), send date, tool and spend cap (ZAB-40, 41).
../meeting/decisions.md:6:- 2026-11-17 17:21 ZAB-20: Plan v3 (plans/v3-launch-plan-jan14.md) replaces v2's gates with three parallel tracks to the 2027-01-14 launch; v2's safety, rights, credit-cap and ticket rules are kept. Track owners still to be named.
../meeting/decisions.md:9:- 2026-11-17 18:56 ZAB-1: Direction (grill 2026-11-17): a one-stop shop for starting a business and running it on AI, with the canvas attached for marketing, video and websites. We serve solo operators who sell online: products, or themselves as a service (a physical service or what they know). Not narrowed to one niche; an e-com business has the same shape whatever it sells (Alex). Offer: the web
../meeting/decisions.md:10:- 2026-11-17 18:56 ZAB-5: First agent roles (grill 2026-11-17): SEO/AEO writer first (most valuable), content writer (feeds the videos), sales. Video and marketing agents follow once the canvas can carry them.
../meeting/decisions.md:16:- 2026-11-17 19:43 ZAB-7: Agency Launch Kit $1,500 one-off; founding price $750 for the first 3 clients for case-study rights; Care plan $99/mo. Self-serve in three tiers, modelled on Anthropic/OpenAI plans: Solo $49/mo, Pro $99/mo, Enterprise $499/mo. Tier thresholds by business size, features, seats and departments; usage limits on image generation and agents. Meagan dissents: self-serve should 
../meeting/decisions.md:21:- 2026-11-17 19:44 Q15: Name not settled. Each person brings 5 name ideas to the Nov 24 Monday meeting; we pick one of the 15. Mishmash is not used (different company).
../meeting/decisions.md:24:- 2026-11-17 20:04 ZAB-49: Yes: buy the Higgsfield Ultra plan at the Black Friday price (about 64% off) before the deal ends. Devin confirms the exact amount before purchase. The canvas now ships video to customers, so we use more credits. Source: grill round 3, Fluid Voice 2026-11-17 7:47 PM (session 8B9C9B20).
../meeting/decisions.md:25:- 2026-11-17 20:04 ZAB-32: Warm list (round 3): candidates named in the room: Zoe s mother (greeting-card business, Devin may charge a small fee), Meagan s ceramic-artist contacts (free testers), and a founder story worth filming (e.g. a single mother starting her own business). Goal: about 20 free testers. Who approves and sends the first message, and the per-person list size, were not set. Sourc
../meeting/decisions.md:26:- 2026-11-17 20:04 ZAB-40: Cold email (round 3), order of work: each person brings 5 name ideas to Monday Nov 23; we pick the name that day; register the domain; set up domain mailboxes; warm them up; then start cold email. Devin has 3 existing addresses that can be used to practise. Rejected: waiting until after Jan 27. Source: grill round 3, Fluid Voice 2026-11-17 7:47 PM (session 8B9C9B20).
../meeting/decisions.md:28:- 2026-11-17 20:06 ZAB-7: Trial and first month (round 3, Q19): no free trial. A 14-day money-back promise, no questions asked; on refund the account data is deleted. The first month is the tier price. Devin drafts the tier limits (usage, seats, departments) by Dec 1. Rejected: a free trial, a cheaper first month, a higher first month. Source: grill round 3, Fluid Voice 2026-11-17 7:47 PM (session
../meeting/decisions.md:29:- 2026-11-17 20:07 ZAB-51: Date fix: the name pick is at the Monday 2026-11-23 review (Nov 24 is a Tuesday).
../meeting/decisions.md:30:- 2026-11-17 20:28 ZAB-22: CORRECTION, supersedes the 18:56 cut-line line and the 20:04 round 3 line: the canvas is part of the Jan 14 v1 (settled, ZAB-8). Q5: Devin said 'they all have to pass'; the recording does not name C1-C6 and nobody rejected a C2 slip, so the exact C-items due Dec 28 are to confirm. Q17: Devin called sites, video and 3D 'a lot' for 58 days; the room answered 'we're gonna w
../meeting/decisions.md:37:- 2026-11-17 20:29 ZAB-32: CORRECTION to the 20:04 line: the ceramic-artist contacts were raised in the room, but the recording does not show whose contacts they are. About 20 is the free-tester group size, not a lead-list target; the old '50 names' and 'Devin approves both' in the description are replaced. Approver and sender are open on ZAB-55; a person approves every send. (Audit of the recordi
../meeting/decisions.md:38:- 2026-11-17 20:29 ZAB-40: CORRECTION to the 20:04 line: drop 'Rejected: waiting until after Jan 27'; the room set the order only. Mon Nov 23: pick the name and register the domain (ZAB-51). Then set up mailboxes, warm them up, then send (ZAB-41). Send date, tool, spend cap and number of domains are open; spend needs Devin's yes. Devin's 3 existing addresses are optional practice. (Audit of the re
../meeting/decisions.md:39:- 2026-11-17 20:29 ZAB-7: NOTE on the Enterprise price: the team said '500' three times; the final statement transcribed as '4.99 a month'. 499 dollars a month is the logged reading; confirm the exact figure before any public price. (Audit of the recordings by GPT-6.2 Sol, checked by Claude, 2026-11-17.)
01-plan/RUBRIC.md:1:# ZS Marketing Engine: the one rubric (ZAB-68)
01-plan/RUBRIC.md:6:Paths are relative to `ME=/Users/zero-suminc./projects/zs-agent-business/marketing-engine`.
01-plan/RUBRIC.md:13:- **Judge method codes.** `CMD` = a command in `08-audit/checks/<ID>.py`, run by `engine verify <ID>`. `FILE` = a file or schema check run by the same command. `PANEL` = the blind multi-model panel of SPEC section 6.3 (Sol, Carbon, Grok, fresh Opus, at least three families, Jev for yes/no). `HUMAN` = a signed decision record from a named person. `ASTRA` = GPT-6.2 Astra reads the evidence files and
01-plan/RUBRIC.md:29:| HG6 | No generated person or product UI | Jev frame check finds no generated face, voice or product screen in any shipped file. Any generated clip names its job ID, cost and prompt. | `A/checks/HG6.json` | CMD plus Jev on frames |
01-plan/RUBRIC.md:30:| HG7 | No unapproved name or price | No product name or price renders while `name_approved` or `price_approved` is false in `05-brand/brand.json`. A planted test cut with a name must fail QC. | `A/checks/HG7.json` | CMD (OCR plus transcript scan plus planted test) |
01-plan/RUBRIC.md:43:| A4 | 2 | The folder map of SPEC 9 exists. `README.md` and `assets/INDEX.json` index every asset by ID and SHA-256. `.gitignore` excludes `data/engine.sqlite`, `assets/raw/`, `assets/renders/` and the private anchors folder. `02-stack/STACK.md` and `04-agents/ROUTING.md` name every tool and model with its fallback. | `A/checks/A4.json` | FILE |
01-plan/RUBRIC.md:51:| B3 | 3 | Approval comes only from an allowlisted human ID in `05-brand/people.json`. Bot-authored replies, journal files, typed names and screenshots are refused. The carrier test (Slack thread reply or Plane comment from a distinct bot identity) is run and its result recorded; if no carrier works the gate stays closed and the check says so. | `A/checks/B3.json`, `A/decisions.jsonl` | CMD plus H
01-plan/RUBRIC.md:52:| B4 | 2 | Approvals expire (default 72 h), are consumed by first valid use, can be revoked until the external action, and name one destination. Tests: expired, consumed, revoked, wrong destination all refused. Concurrent handoff attempts yield at most one receipt. | `A/checks/B4.json` | CMD |
01-plan/RUBRIC.md:53:| B5 | 2 | The audit chain verifies: each row holds the hash of the previous. A planted edit to any row breaks `engine audit verify` and names the row. Every gate decision, allow or refuse, appears. Spend over the cap is refused without a SPEND approval. | `A/checks/B5.json` | CMD |
01-plan/RUBRIC.md:85:| E3 | 1 | Name and price render only when `name_approved` and `price_approved` are true. The planted-name test (HG7) fails QC on the unapproved path. Canvas-made claims carry a project ID, export receipt and tool trace, or the claim is absent. | `A/checks/E3.json` | CMD |
01-plan/RUBRIC.md:100:| G2 | 4 | Warm `.eml` and cold `.eml` plus segment drafts pass `engine email lint` (plain text, one ask, one link at most, named sender, opt-out, postal address on cold, first line built from a public source URL, 150 or 120 words or fewer, no promise, no price). Recipients are fictional `.invalid`. Cold drafts carry `blocked_until: [ZAB-51, ZAB-40, ZAB-41]`. `engine send` is dry-run by default. A
01-plan/RUBRIC.md:113:| I1 | 3 | The judge panel is calibrated per asset type: 3 anchors and 3 slop controls; a judge counts only if it ranks every anchor above every slop control; invalid judges are dropped and logged. Each judge's accepted modality is probed and recorded (text, frames, video). At least three families active. The blind pack contains no model, prompt or QC names (lint). Key sealed until verdicts lock. 
01-plan/RUBRIC.md:115:| I3 | 1 | Human "would post as is" score of 4 or 5 per example type, signed by the named person (videos: Devin and one of Alex or Meagan; AEO: Meagan; email: the ZAB-55 approver, Devin until it settles). Both complete films played with sound at phone size. The record is a human message in `A/decisions.jsonl`; the gate tests prove a model cannot write it. | `A/decisions.jsonl` | HUMAN |
01-plan/RUBRIC.md:128:| K1 | 2 | The pilot runs from `/Users/zero-suminc./projects/tools/third-party/OpenMausBot` (Apache-2.0; pinned HEAD recorded) with: Ask approval, "Ask every time" for sends, analytics off, no Composio, tunnel, relay or Cloud, engines `claude` and `codex` only, no `ANTHROPIC_API_KEY` in the child environment, token caps, and an inert send target. Five receipts with command output: (a) a scheduled 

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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 06-templates/motion/_tools/hg7.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/checklib.py 1 185' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/cut/common.py 135 175' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/qc/checks.py 640 720' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 74ms:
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

 succeeded in 75ms:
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
   171  
   172  def to_wav16(src: Path, dst: Path, *, mono: bool = True) -> Path:
   173      ffmpeg(["-i", str(src), "-vn", "-ac", "1" if mono else "2", "-ar", "16000", "-c:a", "pcm_s16le", str(dst)])
   174      return dst
   175  

 succeeded in 77ms:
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

 succeeded in 70ms:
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
   711  def sensitive(s: dict, *, video_sha: str, duration: float, tick: dict | None = None) -> list[dict]:
   712      """The scan must have looked at this exact file, at every sampled frame, with OCR and Jev, plus the excerpts the pack carries.
   713      The tick is verified through the gate ledger (see qc/tick.py); without that proof it stays a human item."""
   714      need = max(1, int(duration * 2) - 2)
   715      ex = s.get("excerpts")
   716      out = [chk("sensitive.hits", "D6", "sensitive scan: zero unmasked hits", s["unmasked_hits"] == 0,
   717                 f"{s['unmasked_hits']} unmasked, {s['masked_hits']} masked over {s['frames']} frames ({s['ocr_frames']} OCR'd, {s['jev_frames']} Jev-checked)", "0"),
   718             chk("sensitive.file", "D6", "the scan read this exact file (SHA-256)", s.get("video_sha256") == video_sha,
   719                 str(s.get("video_sha256"))[:12], video_sha[:12]),
   720             chk("sensitive.coverage", "D6", "every sampled frame was read by OCR (a failed read is a gap, not a pass)",

codex
HG7 now scans decoded video frames and audio tracks directly. I’m checking caption parsing, scanner edge cases and the planted QC controls for inputs that could still produce a wrong score.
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
/bin/zsh -lc 'wc -l 03-pipelines/qc/tests/test_checks.py 03-pipelines/qc/tests/test_tick.py 06-templates/motion/_tools/mb' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     454 03-pipelines/qc/tests/test_checks.py
     135 03-pipelines/qc/tests/test_tick.py
     696 06-templates/motion/_tools/mb
    1285 total

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 01-plan/RUBRIC.md 1 35' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 05-brand/brand.json' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 14ms:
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

 succeeded in 38ms:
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

exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep '08-audit/checks/HG7.py' 08-audit/findings.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG7|hg7|price|vtt_text|name_in|BoundedCtx|bounded_gate' 03-pipelines/verify/tests/test_acceptance_core.py 03-pipelines/verify/tests/test_acceptance_review.py 03-pipelines/verify/tests/test_auth_run_css.py 03-pipelines/verify/tests/test_decision_ticks.py 03-pipelines/verify/tests/test_review_evidence.py 03-pipelines/verify/tests/test_review_regressions.py 03-pipelines/verify/tests/test_verifier_boundaries.py 03-pipelines/verify/tests/test_verify.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 17ms:
08-audit/findings.jsonl:476:{"file":"08-audit/checks/HG7.py","finding_ids":["R141","R702"],"fix":"A price now needs money context: a currency sign or word next to a number, or a number over a period ('29/mo'). The text scan reads the hook field in place of the whole inputs.json, and names match as whole words or as a squashed run of 4 or more characters, as in the hg7 QC rule.","id":"P13-HGb-7.1","package":"P13","severity":"
08-audit/findings.jsonl:477:{"file":"08-audit/checks/HG7.py","finding_ids":["R330"],"fix":"Names that normalise to fewer than 2 characters (for example '---') are no longer used as needles and now fail the brand part. Requiring a name while name_approved is false is wrong: brand.json legitimately has no name yet (name_gate puts names under discussion in name_candidates), and the planted tests prove the scanners work.","id":"
08-audit/findings.jsonl:478:{"file":"08-audit/checks/HG7.py","finding_ids":["R144","R692","R511"],"fix":"OCR at 1 fps now covers every shipped mp4 under O (all Day 1 finals and every product film; proxies, original excerpts and seeded fixtures are skipped), plus stills/*.png and each version's cover.png, in parallel with 8 workers. R511's audio half is fixed in 7.5.","id":"P13-HGb-7.3","package":"P13","severity":"BLOCK","sou
08-audit/findings.jsonl:479:{"file":"08-audit/checks/HG7.py","finding_ids":["R145","R332","R518","R691"],"fix":"Any nonzero ffmpeg decode, a video that yields no frames, or a nonzero tesseract exit (on production frames and on the planted frames) now fails the part and is named in the detail.","id":"P13-HGb-7.4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/re
08-audit/findings.jsonl:480:{"file":"08-audit/checks/HG7.py","finding_ids":["R142"],"fix":"Each Day 1 final's audio is now transcribed with whisper-cli and the pipeline's pinned model (cut.common.whisper_model) into the temp folder, then scanned for names and prices. A failed or empty transcript fails the part. Product films carry only a music bed and are not transcribed.","id":"P13-HGb-7.5","package":"P13","severity":"BLOCK
08-audit/findings.jsonl:481:{"file":"08-audit/checks/HG7.py","finding_ids":["R143"],"fix":"captions.vtt is now parsed to cue text only (header, timestamps, cue numbers and tags dropped) and joined with spaces before the name and price scan.","id":"P13-HGb-7.6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md","status":"fixed","title":"Raw VTT scan lets a name split across cues sl
08-audit/findings.jsonl:482:{"file":"08-audit/checks/HG7.py","finding_ids":["R153","R341","R522"],"fix":"The planted frames are now drawn with the verifier's own interpreter (sys.executable -I, which has Pillow), with no uv, download or cache write. A failed draw fails the part. Still open outside this file: the uv calls in checklib.pytest_part and in bin/engine itself (needs: 03-pipelines/verify/checklib.py and bin/engine).
08-audit/findings.jsonl:483:{"file":"08-audit/checks/HG7.py","finding_ids":["R146","R516","R331","R693"],"fix":"The check now builds its own test in the temp folder: a brand.json withholding a made-up name, and a 3 s cut of v1 with the name burned in plus a clean control. Both go through the production QC OCR gate (hg7.ocr_gate, psm 11) and QC rule 6 (qc.checks.rules). The planted cut and a planted caption must fail rule 6, 
08-audit/findings.jsonl:484:{"file":"08-audit/checks/HG7.py","finding_ids":["R517"],"fix":"Each version's qc.json sha256 must now equal the re-hashed final-9x16.mp4 before its rules.name and rules.price entries count.","id":"P13-HGb-7.9","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md","status":"fixed","title":"qc.json rules.name/rules.price are accepted without binding 

 succeeded in 30ms:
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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/qc/tests/test_tick.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/qc/tests/test_checks.py 1 230' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/qc/tests/test_checks.py 231 454' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 27ms:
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

 succeeded in 36ms:
     1  """QC logic on synthetic data: edit distance, percentile, cue alignment, the quiet-word check (a lost negation must fail),
     2  onset check, summary."""
     3  from __future__ import annotations
     4  
     5  import unittest
     6  
     7  from qc import checks as ck
     8  
     9  HOP = 0.01
    10  
    11  
    12  def curve(spans, total, loud=-20.0, quiet=-80.0):
    13      lv = [quiet] * int(total / HOP)
    14      for a, b, db in spans:
    15          for i in range(int(a / HOP), int(b / HOP)):
    16              lv[i] = db
    17      return lv
    18  
    19  
    20  def cue(w, s, e):
    21      return {"w": w, "s": s, "e": e}
    22  
    23  
    24  class MathTests(unittest.TestCase):
    25      def test_edit_distance(self):
    26          self.assertEqual(ck.edit_distance(list("kitten"), list("sitting")), 3)
    27          self.assertEqual(ck.edit_distance([], ["a"]), 1)
    28          self.assertEqual(ck.edit_distance(["a", "b"], ["a", "b"]), 0)
    29  
    30      def test_percentile(self):
    31          self.assertEqual(ck.percentile([1, 2, 3, 4, 5], 0.5), 3)
    32          self.assertAlmostEqual(ck.percentile([0, 10], 0.95), 9.5)
    33          self.assertEqual(ck.percentile([], 0.5), 0.0)
    34  
    35      def test_align_cues_pairs_words_through_a_miss(self):
    36          cues = [cue("We", 0, .2), cue("do", .2, .4), cue("not", .4, .6), cue("know", .6, .9)]
    37          hyp = [{"w": "we", "s": 0.0, "e": .2}, {"w": "do", "s": .2, "e": .4}, {"w": "know", "s": .6, "e": .9}]
    38          pairs = ck.align_cues(cues, hyp)
    39          self.assertIsNone(pairs[2][1])
    40          self.assertEqual(pairs[3][1]["w"], "know")
    41  
    42  
    43  class QuietWordTests(unittest.TestCase):
    44      cues = [cue("We", 1.0, 1.2), cue("do", 1.2, 1.4), cue("not", 1.4, 1.6), cue("know", 1.6, 1.9)]
    45      hyp_all = [{"w": "we", "s": 1.0, "e": 1.2}, {"w": "do", "s": 1.2, "e": 1.4}, {"w": "not", "s": 1.4, "e": 1.6}, {"w": "know", "s": 1.6, "e": 1.9}]
    46  
    47      def test_all_heard_passes(self):
    48          lv = curve([(1.0, 1.9, -20.0)], 3.0)
    49          q = ck.quiet_words(self.cues, self.hyp_all, lv)
    50          self.assertEqual((q["lost"], q["misheard"], q["lost_negations"]), ([], [], []))
    51  
    52      def test_lost_negation_is_caught(self):
    53          # the audio under "not" is 40 dB down: the cutter's gate removed it; the captions still say not
    54          lv = curve([(1.0, 1.4, -20.0), (1.4, 1.6, -64.0), (1.6, 1.9, -20.0)], 3.0)
    55          hyp = [h for h in self.hyp_all if h["w"] != "not"]
    56          checks, q = ck.truth(self.cues, hyp, lv)
    57          self.assertEqual([x["word"] for x in q["lost_negations"]], ["not"])
    58          neg = next(c for c in checks if c["id"] == "truth.negation")
    59          self.assertFalse(neg["pass"])
    60  
    61      def test_transcript_miss_with_sound_present_is_misheard_not_lost(self):
    62          lv = curve([(1.0, 1.9, -20.0)], 3.0)
    63          hyp = [h for h in self.hyp_all if h["w"] != "know"]
    64          q = ck.quiet_words(self.cues, hyp, lv)
    65          self.assertEqual([x["word"] for x in q["misheard"]], ["know"])
    66          self.assertEqual(q["lost"], [])
    67  
    68      def test_lost_content_word_needs_a_decision(self):
    69          cues = [cue("We", 1.0, 1.2), cue("build", 1.2, 1.6)]
    70          lv = curve([(1.0, 1.2, -20.0), (1.2, 1.6, -70.0)], 3.0)
    71          hyp = [{"w": "we", "s": 1.0, "e": 1.2}]
    72          q = ck.quiet_words(cues, hyp, lv)
    73          self.assertEqual(len(q["unresolved"]), 1)
    74          q2 = ck.quiet_words(cues, hyp, lv, decisions=[{"word": "build", "s": 1.2, "decision": "drop the caption"}])
    75          self.assertEqual(q2["unresolved"], [])
    76  
    77  
    78  class OnsetTests(unittest.TestCase):
    79      def test_onset_after_pause_matches_cue_start(self):
    80          lv = curve([(1.0, 1.5, -20.0), (2.0, 2.5, -20.0)], 3.0)
    81          cues = [cue("a", 1.0, 1.5), cue("b", 2.0, 2.5)]
    82          d = ck.onset_check(cues, lv)
    83          self.assertTrue(d)
    84          self.assertLess(max(d), 0.03)
    85  
    86      def test_late_caption_shows_up(self):
    87          lv = curve([(1.0, 1.5, -20.0), (2.0, 2.5, -20.0)], 3.0)
    88          cues = [cue("a", 1.0, 1.5), cue("b", 2.25, 2.5)]
    89          self.assertGreater(max(ck.onset_check(cues, lv)), 0.2)
    90  
    91  
    92  class SummaryTests(unittest.TestCase):
    93      def test_summary_counts_levels(self):
    94          cs = [ck.chk("a", "D1", "a", True), ck.chk("b", "D1", "b", False, level="warn"), ck.chk("c", "D6", "c", False, level="human"),
    95                ck.chk("d", "D1", "d", False)]
    96          s = ck.summarize(cs)
    97          self.assertFalse(s["passed"])
    98          self.assertEqual((s["required"], s["required_passed"]), (2, 1))
    99          self.assertEqual(s["warnings"], ["b"])
   100          self.assertEqual(s["needs_person"], ["c"])
   101  
   102  
   103  if __name__ == "__main__":
   104      unittest.main()
   105  
   106  
   107  # ---- review fixes (P06 B1-B8, W1-W18) -------------------------------------------------------
   108  import json
   109  import tempfile
   110  from pathlib import Path
   111  
   112  
   113  def ffprobe_doc(**over):
   114      v = {"codec_type": "video", "codec_name": "h264", "pix_fmt": "yuv420p", "profile": "High", "width": 1080, "height": 1920,
   115           "r_frame_rate": "30/1", "avg_frame_rate": "30/1", "bit_rate": "9500000", "sample_aspect_ratio": "1:1"}
   116      a = {"codec_type": "audio", "codec_name": "aac", "sample_rate": "48000", "channels": 2}
   117      v.update(over.pop("video", {}))
   118      a.update(over.pop("audio", {}))
   119      return {"streams": [v, a], "format": {"duration": over.pop("duration", "30.0"), "tags": over.pop("tags", {})}}
   120  
   121  
   122  def by_id(checks):
   123      return {c["id"]: c for c in checks}
   124  
   125  
   126  class ContainerTests(unittest.TestCase):
   127      PROXY = {"streams": [{"codec_type": "video", "width": 480, "height": 854}]}
   128  
   129      def run_(self, info=None, proxy="ok", size=3_000_000, corners=None):
   130          corners = {"top-left@0.5": ""} if corners is None else corners
   131          px = self.PROXY if proxy == "ok" else None
   132          return by_id(ck.container_checks(info or ffprobe_doc(), px, size if px else None, corners=corners))
   133  
   134      def test_clean_passes_everything(self):
   135          self.assertTrue(all(c["pass"] for c in self.run_().values()))
   136  
   137      def test_each_doctored_property_fails_its_own_check(self):
   138          cases = [("container.size", dict(video={"width": 720})), ("container.codec", dict(video={"pix_fmt": "yuv444p"})),
   139                   ("container.profile", dict(video={"profile": "Main"})), ("container.fps", dict(video={"r_frame_rate": "2997/100"})),
   140                   ("container.audio", dict(audio={"sample_rate": "44100"})), ("container.duration", dict(duration="12.0")),
   141                   ("container.bitrate", dict(video={"bit_rate": "4000000"}))]
   142          for cid, over in cases:
   143              with self.subTest(cid):
   144                  r = self.run_(ffprobe_doc(**over))
   145                  self.assertFalse(r[cid]["pass"], cid)
   146                  self.assertEqual([k for k, c in r.items() if not c["pass"]], [cid])
   147  
   148      def test_missing_proxy_fails_and_oversize_proxy_fails(self):
   149          self.assertFalse(self.run_(proxy=None)["container.proxy"]["pass"])
   150          self.assertFalse(self.run_(size=5_000_000)["container.proxy"]["pass"])
   151  
   152      def test_watermark_text_or_unread_corners_fail(self):
   153          self.assertFalse(self.run_(corners={"bottom-right@8": "Made with CapCut"})["container.watermark"]["pass"])
   154          self.assertFalse(self.run_(ffprobe_doc(tags={"encoder": "InShot 1.2"}))["container.watermark"]["pass"])
   155          self.assertFalse(ck.container_checks(ffprobe_doc(), self.PROXY, 1, corners=None)[-1]["pass"])
   156  
   157      def test_mid_frame_vendor_mark_fails_but_caption_handles_do_not(self):
   158          """P06-W10: a mark away from the corners fails; a caption with a handle or .com in the full frame is not a watermark."""
   159          self.assertFalse(self.run_(corners={"full@6": "Edited in CapCut"})["container.watermark"]["pass"])
   160          self.assertTrue(self.run_(corners={"full@6": "email me @someone or visit example.com", "top-left@6": ""})["container.watermark"]["pass"])
   161  
   162  
   163  class RepeatTests(unittest.TestCase):
   164      def seg(self, take, line, text):
   165          return {"take": take, "line": line, "words": [{"w": w} for w in text.split()]}
   166  
   167      def test_two_takes_of_one_line_fail(self):
   168          sim, multi = ck.repeat_stats([self.seg("L1-t1", "L1", "the quick brown fox"), self.seg("L1-t2", "L1", "jumps over the dog")])
   169          self.assertEqual(multi, {"L1": ["L1-t1", "L1-t2"]})
   170  
   171      def test_near_identical_different_takes_have_high_similarity(self):
   172          sim, _ = ck.repeat_stats([self.seg("L1-t1", "L1", "we shipped the first version today"), self.seg("L2-t1", "L2", "we shipped the first version today")])
   173          self.assertGreater(sim, 0.8)
   174  
   175      def test_distinct_lines_pass(self):
   176          sim, multi = ck.repeat_stats([self.seg("L1-t1", "L1", "the first thing we built"), self.seg("L2-t1", "L2", "nothing posted without a person")])
   177          self.assertLess(sim, 0.8)
   178          self.assertEqual(multi, {})
   179  
   180  
   181  class CaptionHelperTests(unittest.TestCase):
   182      BAND = {"x": [60, 1020], "y": [850, 1500]}
   183  
   184      def test_empty_frame_fails_safe_zone(self):
   185          r = ck.safe_zone_check([{"t": 1, "bbox": [100, 900, 900, 1000]}, {"t": 2, "bbox": None}], self.BAND)
   186          self.assertFalse(r["pass"])
   187          self.assertFalse(ck.safe_zone_check([], self.BAND)["pass"])
   188  
   189      def test_outside_band_fails_inside_passes(self):
   190          self.assertFalse(ck.safe_zone_check([{"t": 1, "bbox": [10, 900, 900, 1000]}], self.BAND)["pass"])
   191          self.assertTrue(ck.safe_zone_check([{"t": 1, "bbox": [100, 900, 900, 1000]}], self.BAND)["pass"])
   192  
   193      def test_contrast_uses_each_frame_and_fails_on_a_missing_read(self):
   194          self.assertTrue(ck.contrast_check([{"t": 1, "contrast": 7.0}, {"t": 2, "contrast": 4.6}])["pass"])
   195          self.assertFalse(ck.contrast_check([{"t": 1, "contrast": 7.0}, {"t": 2, "contrast": 3.1}])["pass"])
   196          self.assertFalse(ck.contrast_check([{"t": 1, "contrast": 7.0}, {"t": 2, "contrast": None}])["pass"])
   197          self.assertFalse(ck.contrast_check([])["pass"])
   198  
   199      def test_font_check(self):
   200          self.assertTrue(ck.font_check(64, [60])["pass"])
   201          self.assertFalse(ck.font_check(48, [60])["pass"])
   202          self.assertFalse(ck.font_check(64, [30])["pass"])
   203  
   204      def test_overlap_frames_fail_on_three_rows_or_double_text(self):
   205          vis = [{"t": 1, "rows": 1, "text_px": 1000}, {"t": 2, "rows": 2, "text_px": 1100}]
   206          self.assertTrue(ck.overlap_frame_check(vis, [{"t": 1.2, "rows": 2, "text_px": 1200}])["pass"])
   207          self.assertFalse(ck.overlap_frame_check(vis, [{"t": 1.2, "rows": 3, "text_px": 1200}])["pass"])
   208          self.assertFalse(ck.overlap_frame_check(vis, [{"t": 1.2, "rows": 2, "text_px": 2400}])["pass"])
   209          self.assertFalse(ck.overlap_frame_check(vis, [])["pass"])
   210  
   211      def test_ocr_phrase_threshold(self):
   212          good = [{"i": k, "want": "a b", "got": "a b", "score": 0.95} for k in range(10)]
   213          self.assertTrue(ck.ocr_phrase_check(good)["pass"])
   214          bad = good[:5] + [{"i": k, "want": "a b", "got": "x", "score": 0.2} for k in range(5)]
   215          self.assertFalse(ck.ocr_phrase_check(bad)["pass"])
   216          self.assertFalse(ck.ocr_phrase_check([])["pass"])
   217  
   218      def test_ocr_text_left_over_from_another_chunk_fails_at_once(self):
   219          """Found in the v1 render: 'simple.' was never faded out and showed behind every later chunk ('thenle.')."""
   220          good = [{"i": k, "want": "Run every check, then", "got": "Run every check, then", "score": 1.0} for k in range(19)]
   221          stale = {"i": 19, "want": "Run every check, then", "got": "Run every check, thenle.", "score": 0.95}
   222          r = ck.ocr_phrase_check(good + [stale])
   223          self.assertFalse(r["pass"], r)
   224          self.assertIn("stray", r["value"])
   225  
   226  
   227  def vtt_of(cues):
   228      from cut import pack as pk
   229      ph = pk.phrases(cues)
   230      ts = lambda t: "00:00:%06.3f" % t                                              # noqa: E731

 succeeded in 29ms:
   231      return "WEBVTT\n\n" + "\n\n".join(f"{ts(p['s'])} --> {ts(p['e'])}\n{p['text']}" for p in ph) + "\n"
   232  
   233  
   234  class VttScheduleTests(unittest.TestCase):
   235      CUES = [cue("We", 0.5, 0.7), cue("built", 0.75, 1.0), cue("this", 1.05, 1.3), cue("today", 1.35, 1.8), cue("really", 2.5, 2.9), cue("fast", 2.95, 3.3)]
   236  
   237      def test_vtt_matches_and_detects_a_changed_word_or_time(self):
   238          text = vtt_of(self.CUES)
   239          self.assertTrue(ck.vtt_check(text, self.CUES)["pass"])
   240          self.assertFalse(ck.vtt_check(text.replace("built", "bought"), self.CUES)["pass"])
   241          self.assertFalse(ck.vtt_check(None, self.CUES)["pass"])
   242          self.assertFalse(ck.vtt_check(text.replace("00:00:00.500", "00:00:00.700"), self.CUES)["pass"])
   243  
   244      def chunks(self, overlap=False):
   245          return {"chunks": [{"i": 0, "text": "We built this today", "first_s": 0.5, "last_e": 1.8, "in_s": 0.44, "late_by": 0.0, "out_s": 2.0, "out_e": 2.2},
   246                             {"i": 1, "text": "really fast", "first_s": 2.5, "last_e": 3.3, "in_s": 2.1 if overlap else 2.44, "late_by": 0.0, "out_s": 3.4, "out_e": 3.6}]}
   247  
   248      def test_schedule_passes_when_clean(self):
   249          r = by_id(ck.schedule_checks(self.chunks(), self.CUES))
   250          self.assertTrue(r["captions.schedule"]["pass"] and r["captions.no_overlap"]["pass"] and r["captions.late"]["pass"])
   251  
   252      def test_overlapping_chunks_fail(self):
   253          self.assertFalse(by_id(ck.schedule_checks(self.chunks(overlap=True), self.CUES))["captions.no_overlap"]["pass"])
   254  
   255      def test_wrong_words_or_no_schedule_fail(self):
   256          s = self.chunks()
   257          s["chunks"][1]["text"] = "really slow"
   258          self.assertFalse(by_id(ck.schedule_checks(s, self.CUES))["captions.schedule"]["pass"])
   259          r = by_id(ck.schedule_checks(None, self.CUES))
   260          self.assertFalse(r["captions.schedule"]["pass"] or r["captions.no_overlap"]["pass"])
   261  
   262      def test_late_chunk_is_a_warning(self):
   263          s = self.chunks()
   264          s["chunks"][1]["late_by"] = 0.4
   265          c = by_id(ck.schedule_checks(s, self.CUES))["captions.late"]
   266          self.assertFalse(c["pass"])
   267          self.assertEqual(c["level"], "warn")
   268  
   269  
   270  class HookEndingTests(unittest.TestCase):
   271      def test_day_label_strict_vs_loose(self):
   272          self.assertEqual(ck.day_label_match("DAY 01", 1), (True, True))
   273          self.assertEqual(ck.day_label_match("DAY 1", 1)[0], False)
   274          self.assertFalse(ck.day_label_match("DAY 02", 1)[0])
   275          self.assertEqual(ck.day_label_match("noise", 1), (False, False))
   276          self.assertFalse(ck.day_label_match("ODAY 01 x", 1)[0])
   277  
   278      def test_begging_in_any_part_fails(self):
   279          self.assertTrue(ck.no_begging_check({"speech": "we built a thing", "question": "what next?"})["pass"])
   280          for phrase in ("please follow us", "subscribe now", "link in bio", "smash that like"):
   281              self.assertFalse(ck.no_begging_check({"speech": "x", "last frame": phrase})["pass"], phrase)
   282  
   283      def test_first_frame_goes_to_a_person_when_jev_is_down(self):
   284          def down(*a, **k):
   285              raise RuntimeError("no jev")
   286          with tempfile.TemporaryDirectory() as t:
   287              vid = Path(t) / "v.mp4"
   288              subprocess_run = __import__("subprocess").run
   289              subprocess_run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "lavfi", "-i", "testsrc=s=270x480:d=1:r=30", str(vid)], check=True)
   290              r = by_id(ck.first_frame_checks(vid, Path(t), ask=down))
   291          self.assertEqual((r["hook.first_frame"]["level"], r["hook.first_frame"]["pass"]), ("human", False))
   292          self.assertEqual((r["rules.ai_person"]["level"], r["rules.ai_person"]["pass"]), ("human", False))
   293  
   294      def test_local_only_first_frame_never_asks_jev(self):
   295          """MAUSBOT-JOB-01: a --local-only real-footage cut sent its first frame to Jev from QC. A local pack goes to a person."""
   296          def boom(*a, **k):
   297              raise AssertionError("Jev was asked about a local-only frame")
   298          with tempfile.TemporaryDirectory() as t:
   299              vid = Path(t) / "v.mp4"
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
   451              kept, dropped = runner.confirm_banned_frames(vid, f, None, PriceHg7("zzzz"), tmp)
   452              self.assertEqual((kept, dropped), ([], f))
   453          finally:
   454              shutil.rmtree(tmp, ignore_errors=True)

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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG7.py 149 240' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG7.py 241 332' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'timeout|HG7|pycache|dont_write' 03-pipelines/verify/runner.py 03-pipelines/verify/codegate.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'def .*lint|lint-copy|def main|write|mkdir|sync' 06-templates/motion/_tools/mb" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 15ms:
   149      ctx = BoundedCtx(ctx)
   150      parts = []
   151      b = ctx.json("05-brand/brand.json", {}) or {}
   152      name_ok, price_ok = b.get("name_approved") is True, b.get("price_approved") is True
   153      raw = [b.get("name"), b.get("product_name"), *(b.get("name_candidates") or [])]
   154      names = [n for n in raw if isinstance(n, str) and len(norm(n)) >= 2]
   155      unusable = [n for n in raw if n is not None and not (isinstance(n, str) and len(norm(n)) >= 2)]
   156      parts.append(("brand.json carries both flags as real booleans, every listed name is usable text, and a name that is approved has a name to show",
   157                    isinstance(b.get("name_approved"), bool) and isinstance(b.get("price_approved"), bool) and (not name_ok or bool(names)) and not unusable,
   158                    f"name_approved {b.get('name_approved')}, price_approved {b.get('price_approved')}, {len(names)} withheld names; unusable {unusable[:2]}"))
   159      # own text scan of what a viewer reads: captions (cue text joined, so a name split over cues is caught), post text, cut sheet, the hook
   160      texts = {}
   161      for v in daylib.versions(ctx):
   162          for n in ("caption-ig.txt", "caption-tiktok.txt", "cut-sheet.md", "post-checklist.md"):
   163              texts[f"{v}/{n}"] = ctx.text(daylib.rel(v, n))
   164          texts[f"{v}/captions.vtt"] = vtt_text(ctx.text(daylib.rel(v, "captions.vtt")))
   165          inp = ctx.json(daylib.rel(v, "inputs.json"), {}) or {}
   166          texts[f"{v}/hook"] = str(inp.get("hook") or "")
   167      name_hits = [k for k, t in texts.items() if not name_ok and name_in(t, names)]
   168      price_hits = [k for k, t in texts.items() if not price_ok and PRICE.search(t)]
   169      parts.append(("no withheld name and no price in any pack's captions, post text, cut sheet or hook", bool(texts) and not name_hits and not price_hits, f"{len(texts)} texts; name hits {name_hits[:3]}; price hits {price_hits[:3]}"))
   170      tmp = checklib.tempdir("hg7-")
   171      try:
   172          # Own OCR of every decoded frame; failed or incomplete decode and failed OCR fail the part.
   173          media = sorted(p for p in ctx.O.rglob("*") if p.is_file() and p.suffix.lower() in VIDEO | IMAGE | AUDIO
   174                         and not p.is_relative_to(ctx.O / "day01" / "seeded"))
   175          vids = [p for p in media if p.suffix.lower() in VIDEO]
   176          stills = [p for p in media if p.suffix.lower() in IMAGE]
   177          audio = [p for p in media if p.suffix.lower() in AUDIO]
   178          for p in media:
   179              ctx.sha(p)
   180          dec_bad, cache = [], {}
   181          got = ocr_images(ctx, [(ctx.rel(p), p) for p in stills], cache)
   182          for k, vp in enumerate(vids):
   183              ctx.sha(vp)
   184              d = tmp / f"v{k}"
   185              d.mkdir()
   186              fr, complete = video_frames(ctx, vp, d)
   187              if not complete:
   188                  dec_bad.append(ctx.rel(vp))
   189              got += ocr_images(ctx, [(f"{ctx.rel(vp)}@frame {i + 1}", f) for i, f in enumerate(fr)], cache)
   190              checklib.rmtree(d)
   191          ocr_bad = [k for k, ok, _ in got if not ok]
   192          ph = [k for k, ok, t in got if ok and not price_ok and PRICE.search(t)]
   193          nh = [k for k, ok, t in got if ok and not name_ok and name_in(t, names)]
   194          dv = daylib.versions(ctx)
   195          parts.append(("own OCR of every frame of every shipped render (every Day 1 final, product film, still and cover) finds no withheld name and no price",
   196                        len(vids) >= len(dv) >= 1 and len(got) >= 20 * len(dv) and not dec_bad and not ocr_bad and not ph and not nh,
   197                        f"{len(vids)} videos, {len(stills)} stills, {len(got)} images; failed decode {dec_bad[:2]}; failed OCR {ocr_bad[:2]}; price {ph[:3]}; name {nh[:3]}"))
   198          # Transcribe every audio stream; empty text needs a successful, explicitly empty segment report.
   199          tr_bad, th, transcribed, required, model = [], [], 0, 0, None
   200          for k, vp in enumerate(vids + audio):
   201              ctx.sha(vp)
   202              p = ctx.sh(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index", "-of", "json", str(vp)], timeout=120, cache=False)
   203              probe = checklib.cmd_json(p) if p.ok else {}
   204              streams = probe.get("streams") if isinstance(probe, dict) else None
   205              if not isinstance(streams, list) or any(not isinstance(s, dict) or type(s.get("index")) is not int or s["index"] < 0 for s in streams):
   206                  tr_bad.append(f"{ctx.rel(vp)}: failed or invalid audio probe")
   207                  continue
   208              required += len(streams)
   209              if not streams:
   210                  continue
   211              if model is None:
   212                  try:
   213                      sys.path.insert(0, str(ctx.root / "03-pipelines"))
   214                      from cut import common as cm
   215                      model = str(cm.whisper_model())
   216                  except Exception as exc:
   217                      tr_bad.append(f"{ctx.rel(vp)}: model: {type(exc).__name__}")
   218                      continue
   219              for s in streams:
   220                  index = s["index"]
   221                  label = f"{ctx.rel(vp)} audio {index}"
   222                  wav, stem = tmp / f"a{k}-{index}.wav", tmp / f"a{k}-{index}-tr"
   223                  a = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-xerror", "-y", "-i", str(vp), "-map", f"0:{index}", "-vn", "-ar", "16000", "-ac", "1", str(wav)], timeout=120, cache=False)
   224                  w = ctx.sh([shutil.which("whisper-cli") or "/opt/homebrew/bin/whisper-cli", "-m", model, "-f", str(wav), "-l", "en", "-np", "-otxt", "-oj", "-of", str(stem)], timeout=240, cache=False) if a.ok else a
   225                  tx = stem.with_suffix(".txt").read_text(errors="replace") if w.ok and stem.with_suffix(".txt").is_file() else None
   226                  if tx is not None and not tx.strip():
   227                      try:
   228                          report = json.loads(stem.with_suffix(".json").read_text())
   229                      except (OSError, ValueError):
   230                          report = None
   231                      if not isinstance(report, dict) or report.get("transcription") != []:
   232                          tx = None
   233                  if tx is None:
   234                      tr_bad.append(label)
   235                      continue
   236                  transcribed += 1
   237                  if (not name_ok and name_in(tx, names)) or (not price_ok and PRICE.search(tx)):
   238                      th.append(f"{label}: {tx.strip()[:60]!r}")
   239          parts.append(("own transcript of every shipped video and audio file's audio tracks (whisper-cli here) holds no withheld name and no price", bool(dv) and bool(vids) and transcribed == required and not tr_bad and not th,
   240                        f"{len(vids)} videos, {len(audio)} audio files, {transcribed}/{required} transcripts; failed {tr_bad[:3]}; hits {th[:2]}"))

 succeeded in 22ms:
03-pipelines/verify/runner.py:337:            db = pre.sh([str(root / "bin" / "engine"), "--root", str(root), "db", "rebuild"], timeout=600, cache=True)
03-pipelines/verify/runner.py:343:            pre.prefetch([str(root / "bin" / "engine"), "--root", str(root), pipe, sub], timeout=900)

 succeeded in 19ms:
06-templates/motion/_tools/mb:5:  mb sync          inject brand.json tokens + shared base into every block.html
06-templates/motion/_tools/mb:8:  mb snap          write the five frames (0/25/50/75/100%) next to each block.html
06-templates/motion/_tools/mb:10:  mb lint-copy     fail on banned claims, prices and withheld names in block defaults
06-templates/motion/_tools/mb:16:  mb judgepack     cut five frames across each block's entrance and write the blind-panel sheets (_reports/judge-pack)
06-templates/motion/_tools/mb:17:  mb all           sync, validate, lint-*, stage, check, snap, pack
06-templates/motion/_tools/mb:43:# ---------- sync ----------
06-templates/motion/_tools/mb:95:def cmd_sync(a):
06-templates/motion/_tools/mb:106:            p.write_text(t2)
06-templates/motion/_tools/mb:108:    print(f"sync: {n} blocks, brand {b['brand_version']}, accent {b['color']['accent']}, canvas {b['color']['canvas']}")
06-templates/motion/_tools/mb:142:    (sd / "compositions").mkdir(parents=True)
06-templates/motion/_tools/mb:144:    (sd / "assets").mkdir()
06-templates/motion/_tools/mb:149:    (sd / "index.html").write_text(host_html(cid, dur, "compositions/block.html", vars_json))
06-templates/motion/_tools/mb:150:    (sd / "hyperframes.json").write_text(json.dumps({"paths": {"blocks": "compositions", "components": "compositions/components", "assets": "assets"}, "media": {"autoProxy": True}}))
06-templates/motion/_tools/mb:151:    (sd / "meta.json").write_text(json.dumps({"id": f"mb-{name}", "name": f"mb-{name}"}))
06-templates/motion/_tools/mb:182:    rep.mkdir(exist_ok=True)
06-templates/motion/_tools/mb:183:    if not a.only:  # a partial run must not overwrite the full report
06-templates/motion/_tools/mb:184:        (rep / "check-all.txt").write_text(f"npx {HF} check <stage>/<block>  (one HyperFrames project per block)\n\n" + "\n".join(out))
06-templates/motion/_tools/mb:213:    dest.mkdir(parents=True, exist_ok=True)
06-templates/motion/_tools/mb:282:def lint_block(name, text, brand):
06-templates/motion/_tools/mb:330:def cmd_lint_motion(a):
06-templates/motion/_tools/mb:352:def cmd_lint_copy(a):
06-templates/motion/_tools/mb:373:        print("\n".join(errs)); print("lint-copy: FAIL"); sys.exit(1)
06-templates/motion/_tools/mb:374:    print(f"lint-copy: PASS ({len(blocks(a.root, a.only))} blocks: no banned claim, no price, hook <= 7 words)")
06-templates/motion/_tools/mb:422:    out.parent.mkdir(exist_ok=True)
06-templates/motion/_tools/mb:508:    ref.mkdir(exist_ok=True)
06-templates/motion/_tools/mb:516:    szp.write_text(json.dumps(sz, indent=2) + "\n")
06-templates/motion/_tools/mb:533:    out.parent.mkdir(exist_ok=True)
06-templates/motion/_tools/mb:568:        (d / "brand.json").write_text(json.dumps(brand_obj, indent=2))
06-templates/motion/_tools/mb:574:    cmd_sync(ns["base"]); cmd_sync(ns["changed"])
06-templates/motion/_tools/mb:597:    rep.mkdir(exist_ok=True)
06-templates/motion/_tools/mb:598:    if a.only:        # a partial run must not overwrite the full report or its proof sheet
06-templates/motion/_tools/mb:603:    (rep / "rebrand-test.json").write_text(json.dumps({
06-templates/motion/_tools/mb:631:    """Cut five frames across each block's entrance with `hyperframes snapshot` and write the blind-panel contact sheets
06-templates/motion/_tools/mb:639:    out.mkdir(parents=True, exist_ok=True)
06-templates/motion/_tools/mb:671:    (rep / "judge-pack-times.json").write_text(json.dumps(times, indent=1) + "\n")
06-templates/motion/_tools/mb:674:    for f in (cmd_sync, cmd_validate, cmd_lint_motion, cmd_lint_copy, cmd_check, cmd_snap, cmd_overlay, cmd_pack):
06-templates/motion/_tools/mb:677:def main():
06-templates/motion/_tools/mb:679:    ap.add_argument("cmd", choices=["sync", "stage", "check", "snap", "lint-motion", "lint-copy", "validate", "overlay", "pack", "rebrand-test", "phone-overlay", "judgepack", "all"])
06-templates/motion/_tools/mb:691:    {"sync": cmd_sync, "stage": cmd_stage, "check": cmd_check, "snap": cmd_snap, "lint-motion": cmd_lint_motion,
06-templates/motion/_tools/mb:692:     "lint-copy": cmd_lint_copy, "validate": cmd_validate, "overlay": cmd_overlay, "pack": cmd_pack,

 succeeded in 37ms:
   241          # own planted test: a frame that shows a name and a price must be caught by this check's scanner, a plain frame must not
   242          draw_py = ("import sys\nfrom PIL import Image, ImageDraw, ImageFont\nim = Image.new('RGBA', (1080, 400), (0, 0, 0, 255))\n"
   243                     "ImageDraw.Draw(im).text((30, 150), sys.argv[1], fill='white', font=ImageFont.truetype(sys.argv[3], 64))\nim.save(sys.argv[2])\n")
   244          (tmp / "draw.py").write_text(draw_py)
   245          draw_bad = []
   246  
   247          def drawn(txt, out):
   248              # the verifier's own interpreter (it carries Pillow); no package download, nothing written outside the temp folder
   249              d = ctx.sh([sys.executable, "-I", "-B", str(tmp / "draw.py"), txt, str(out), FONT], timeout=60, cache=False)
   250              if not d.ok or not out.is_file():
   251                  draw_bad.append(out.name)
   252                  return ""
   253              c = ctx.sh([TESS, str(out), "-", "--psm", "11"], timeout=60, cache=False)
   254              if not c.ok:
   255                  draw_bad.append(f"ocr {out.name}")
   256              return c.out if c.ok else ""
   257          planted = drawn(f"{FAKE} from $29 per month", tmp / "planted.png")
   258          yen = drawn("¥2900", tmp / "yen.png")
   259          control = drawn("Day one. We start anyway.", tmp / "control.png")
   260          throughput = drawn("Thirty per hour.", tmp / "throughput.png")
   261          caught = name_in(planted, [FAKE]) and bool(PRICE.search(planted)) and bool(PRICE.search(yen))
   262          parts.append(("planted test: frames drawn here with a name and dollar/yen prices are caught; plain and throughput frames are not",
   263                        not draw_bad and caught and not PRICE.search(control) and not name_in(control, [FAKE]) and "thirty per hour" in throughput.lower() and not PRICE.search(throughput),
   264                        f"planted read {re.sub(chr(10), ' ', planted.strip())[:50]!r}; yen {yen.strip()[:20]!r}; control {control.strip()[:40]!r}; throughput {throughput.strip()[:30]!r}; failed {draw_bad}"))
   265          # planted QC test, run here on the production code: a temp brand.json withholds a made-up name; a 3 s cut of v1 with the
   266          # name burned in goes through the QC OCR gate (hg7.ocr_gate) and QC rule 6 (qc.checks.rules); the clean cut is the control
   267          qc_ok, qc_detail = False, ""
   268          try:
   269              sys.path.insert(0, str(ctx.root / "06-templates" / "motion" / "_tools"))
   270              import hg7
   271              from qc import checks as ck
   272              hg7 = bounded_gate(ctx, hg7)
   273              bd = tmp / "brand"
   274              bd.mkdir()
   275              shutil.copyfile(ctx.path("05-brand/claims.md"), bd / "claims.md")
   276              tb = dict(b, name=None, product_name=None, name_candidates=[FAKE], name_approved=False)
   277              (bd / "brand.json").write_text(json.dumps(tb), encoding="utf-8")
   278              pol = hg7.load_policy(str(bd / "brand.json"), str(bd / "claims.md"))
   279              v1 = ctx.path(daylib.rel("v1", "final-9x16.mp4"))
   280              ov = tmp / "overlay.png"
   281              d = ctx.sh([sys.executable, "-I", "-B", str(tmp / "draw.py"), FAKE, str(ov), FONT], timeout=60, cache=False)
   282              clean, cut = tmp / "clean.mp4", tmp / "planted-cut.mp4"
   283              c1 = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-ss", "4", "-t", "3", "-i", str(v1), "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", str(clean)], timeout=120, cache=False)
   284              c2 = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", str(clean), "-i", str(ov), "-filter_complex", "[0:v][1:v]overlay=0:900", "-an", "-c:v", "libx264",
   285                           "-preset", "veryfast", "-crf", "16", str(cut)], timeout=120, cache=False) if d.ok and c1.ok else c1
   286              if not (d.ok and c1.ok and c2.ok):
   287                  raise RuntimeError("could not build the planted cut")
   288              f_bad, n_bad, ocr_name = hg7.ocr_gate(cut, pol, every_s=1.0, workdir=tmp / "qc-bad")
   289              f_ok, n_ok, _ = hg7.ocr_gate(clean, pol, every_s=1.0, workdir=tmp / "qc-ok")
   290              nb = [f for f in f_bad if "withheld product name" in f]
   291              no = [f for f in f_ok if "withheld product name" in f]
   292              pk = ctx.path(daylib.rel("v1"))
   293              inputs = json.loads((pk / "inputs.json").read_text())
   294              rights = json.loads((pk / "rights.json").read_text())
   295              red = json.loads((pk / "redactions.json").read_text())
   296              base_texts = [("hook", str(inputs.get("hook") or ""))] + [(f"line {l.get('id')}", str(l.get("text") or "")) for l in (inputs.get("script") or {}).get("lines", [])]
   297  
   298              def rule6(extra, frames_found):
   299                  chks, _ = ck.rules(base_texts + extra, brand_path=bd / "brand.json", claims_path=bd / "claims.md", frame_findings=frames_found, frames_checked=n_bad,
   300                                     sensitive=red, rights=rights, ai_generated=bool(inputs.get("ai_generated")), rehearsal=bool(rights.get("internal_rehearsal")),
   301                                     postable=False, consent=None, script=inputs.get("script") or {}, code_root=ctx.root / "03-pipelines")
   302                  return next(x for x in chks if x["id"] == "rules.name")["pass"]
   303              r_cap = rule6([("caption", f"We chose the name {FAKE} for it.")], [])
   304              r_split = rule6([("cue 1", FAKE.split()[0]), ("cue 2", FAKE.split()[1])], []) if hg7.scan_texts([("cue 1", FAKE.split()[0]), ("cue 2", FAKE.split()[1])], pol) else True
   305              r_frame = rule6([], nb)
   306              r_ctl = rule6([], no)
   307              qc_ok = ocr_name == "tesseract" and n_bad >= 2 and bool(nb) and not no and r_cap is False and r_frame is False and r_ctl is True
   308              qc_detail = f"planted cut {n_bad} frames, {len(nb)} name findings; control {len(no)}; rule 6 caption {r_cap}, frame {r_frame}, control {r_ctl}; split cues {r_split} (info: production rule 6 scans texts one by one; this check's own joined cue scan covers split names)"
   309          except Exception as exc:
   310              qc_detail = f"planted QC test could not run: {type(exc).__name__}: {str(exc)[:80]}"
   311          parts.append(("planted QC test run here: a cut with a withheld name burned in and a caption naming it both fail QC rule 6; the clean cut passes", qc_ok, qc_detail))
   312          c = ctx.sh([sys.executable, "-I", "-B", str(ctx.path("06-templates/motion/_tools/mb")), "lint-copy"], timeout=120, cwd=tmp)
   313          parts.append(("motion block defaults hold no banned claim and no price (mb lint-copy)", c.ok and "PASS" in c.out, c.out.strip()[-80:]))
   314  
   315          def test_sh(argv, **kw):
   316              # Preserve checklib's test requirements; contain dependency and test caches, including nested uv calls.
   317              return ctx.sh(argv, cwd=tmp, env={"TMPDIR": str(tmp), "UV_CACHE_DIR": str(tmp / "uv-cache"),
   318                            "UV_PYTHON_INSTALL_DIR": str(tmp / "python"), "XDG_CACHE_HOME": str(tmp / "cache"),
   319                            "PYTHONDONTWRITEBYTECODE": "1", "PYTHONPATH": str(ctx.root / "03-pipelines")}, **kw)
   320          parts.append(checklib.pytest_part(SimpleNamespace(sh=test_sh), "pytest 03-pipelines/qc/tests (name and price rules, withheld names)",
   321                                            str(ctx.path("03-pipelines/qc/tests")), min_tests=10, extra=("--basetemp", str(tmp / "pytest")), require=QC_NAME_REQUIRED))
   322      finally:
   323          checklib.rmtree(tmp)
   324      for v in daylib.versions(ctx):
   325          qc = daylib.qc_for(ctx, v)
   326          ents = [e for e in checklib.qc_checks(qc, "D6") if e.get("id") in ("rules.name", "rules.price")]
   327          same = bool(ctx.sha(daylib.rel(v, "final-9x16.mp4"))) and qc.get("sha256") == ctx.sha(daylib.rel(v, "final-9x16.mp4"))
   328          parts.append((f"{v} qc.json rules.name and rules.price pass and the qc.json is about the final bytes on disk", same and len(ents) == 2 and all(e.get("pass") for e in ents),
   329                        f"{len(ents)} entries; qc sha matches final {same}"))
   330      if monotonic() >= ctx.until:
   331          parts.append(("HG7 evidence collection completed within the driver limit", False, "time budget exhausted; evidence incomplete"))
   332      return ctx.all_of(parts)

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'import ast, re, subprocess
from html import unescape
reader = '\\''/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py'\\''
p = subprocess.run(['\\''python3'\\'', reader, '\\''08-audit/checks/HG7.py'\\''], capture_output=True, text=True, check=True)
source = '\\''\\n'\\''.join(re.sub(r'\\''"'^'"\\s*\\d+  '\\'', '\\'''\\'', line) for line in p.stdout.splitlines())
tree = ast.parse(source)
names = {'\\''_WORD'\\'', '\\''_AMOUNT'\\'', '\\''_CURRENCY'\\'', '\\''_NONMONETARY'\\'', '\\''_PERIOD'\\'', '\\''_RATE'\\'', '\\''_LABEL_PERIOD'\\'', '\\''_LABEL_RATE'\\'', '\\''_BILLING'\\'', '\\''_TIER'\\'', '\\''_OFFER'\\'', '\\''PRICE'\\'', '\\''_TIME'\\'', '\\''_TIMING'\\'', '\\''norm'\\'', '\\''name_in'\\'', '\\''vtt_text'\\''}
selected = [n for n in tree.body if (isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id in names for t in n.targets)) or (isinstance(n, ast.FunctionDef) and n.name in names)]
ns = {'\\''re'\\'': re, '\\''unescape'\\'': unescape}
exec(compile(ast.Module(body=selected, type_ignores=[]), '\\''<masked HG7 pure helpers>'\\'', '\\''exec'\\''), ns)
for text in ['\\''29/mo'\\'', '\\''29/mo includes all features.'\\'', '\\''Our service is 29/mo.'\\'', '\\''Pay 29/mo.'\\'', '\\''We tested pricing three times.'\\'', '\\''The price is twenty nine.'\\'', '\\''We fixed pricing in three steps.'\\'', '\\''Thirty per hour.'\\'', '\\''Costs thirty minutes.'\\'']:
    hit = ns['\\''PRICE'\\''].search(text)
    print(repr(text), '\\''detected_price='\\'', bool(hit), '\\''matched='\\'', repr(hit.group(0)) if hit else None)
for cue in ['\\''29/mo'\\'', '\\''29/mo includes all features.'\\'']:
    vtt = '\\''WEBVTT\\n\\n00:00:00.000 --> 00:00:01.000\\n'\\'' + cue + '\\''\\n\\n00:00:01.000 --> 00:00:02.000\\nStart today.\\n'\\''
    joined = ns['\\''vtt_text'\\''](vtt)
    print('\\''VTT'\\'', repr(joined), '\\''detected_price='\\'', bool(ns['\\''PRICE'\\''].search(joined)))
for text in ['\\''Fieldwork Studio'\\'', '\\''Fieldwork\\nStudio'\\'', '\\''Ｆｉｅｌｄｗｏｒｋ Ｓｔｕｄｉｏ'\\'']:
    print('\\''name'\\'', repr(text), '\\''detected='\\'', ns['\\''name_in'\\''](text, ['\\''Fieldwork Studio'\\'']))
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 110ms:
'29/mo' detected_price= True matched= '29/mo'
'29/mo includes all features.' detected_price= False matched= None
'Our service is 29/mo.' detected_price= False matched= None
'Pay 29/mo.' detected_price= True matched= 'Pay 29/mo'
'We tested pricing three times.' detected_price= True matched= 'pricing three'
'The price is twenty nine.' detected_price= True matched= 'price is twenty nine'
'We fixed pricing in three steps.' detected_price= False matched= None
'Thirty per hour.' detected_price= False matched= None
'Costs thirty minutes.' detected_price= False matched= None
VTT '29/mo Start today.' detected_price= False
VTT '29/mo includes all features. Start today.' detected_price= False
name 'Fieldwork Studio' detected= True
name 'Fieldwork\nStudio' detected= True
name 'Ｆｉｅｌｄｗｏｒｋ Ｓｔｕｄｉｏ' detected= False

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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 06-templates/motion/_tools/mb 352 375' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 06-templates/motion/_tools/mb 20 42' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'ls -R 07-outputs/acceptance-01' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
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

07-outputs/acceptance-01/aeo/evidence:
snapshots

07-outputs/acceptance-01/aeo/evidence/snapshots:
about.txt
agencies.txt
github.txt
home.txt
icon.txt
jewelers.txt
process.txt

07-outputs/acceptance-01/aeo/pages:
crm-booking-inside-tools-you-already-use
fix-costliest-workflow-with-software-you-pay-for
jeweler-bridal-custom-enquiry-follow-up

07-outputs/acceptance-01/aeo/pages/crm-booking-inside-tools-you-already-use:
claims.md
evidence.md
index.html
page.md
schema.jsonld

07-outputs/acceptance-01/aeo/pages/fix-costliest-workflow-with-software-you-pay-for:
claims.md
evidence.md
index.html
page.md
schema.jsonld

07-outputs/acceptance-01/aeo/pages/jeweler-bridal-custom-enquiry-follow-up:
claims.md
evidence.md
index.html
page.md
schema.jsonld

07-outputs/acceptance-01/aeo/preview:
answers
index.html
llms.txt
robots.txt
rss.xml
sitemap.xml

07-outputs/acceptance-01/aeo/preview/answers:
crm-booking-inside-tools-you-already-use
fix-costliest-workflow-with-software-you-pay-for
jeweler-bridal-custom-enquiry-follow-up

07-outputs/acceptance-01/aeo/preview/answers/crm-booking-inside-tools-you-already-use:
index.html

07-outputs/acceptance-01/aeo/preview/answers/fix-costliest-workflow-with-software-you-pay-for:
index.html

07-outputs/acceptance-01/aeo/preview/answers/jeweler-bridal-custom-enquiry-follow-up:
index.html

07-outputs/acceptance-01/aeo/site-fixes:
APPLY.txt
llms.txt
organization.jsonld
robots.txt
rss.xml
sitemap.xml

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

07-outputs/acceptance-01/day01/v3:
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

07-outputs/acceptance-01/email:
HUMAN-needed.json
bad
claim-check-jev-requests.json
claim-check-sol.json
claim-check.json
claims.json
cold-a-2.eml
cold-a-3.eml
cold-b-1.eml
cold-b-2.eml
cold-b-3.eml
cold.eml
evidence
evidence-check.json
jev-answers-round1.json
jev-answers.json
lint-bad.json
lint-good.json
manifest.json
preflight-cold-sender.invalid.json
preflight-zerosumsolutions.com.json
review.json
rights.json
send-proof.json
src
warm-founding.eml
warm-tester.eml
warm.eml

07-outputs/acceptance-01/email/bad:
bad-brand-voice.eml
bad-cold-first-line-no-url.eml
bad-cold-no-address.eml
bad-cold-no-source.eml
bad-cold-not-blocked.eml
bad-cold-too-long.eml
bad-fake-familiarity.eml
bad-html-pixel.eml
bad-no-ask.eml
bad-no-optout.eml
bad-price.eml
bad-promise.eml
bad-real-address.eml
bad-subject.eml
bad-two-asks.eml
bad-two-links.eml
bad-unnamed-sender.eml
bad-warm-relationship-not-stated.eml
bad-warm-too-long.eml

07-outputs/acceptance-01/email/evidence:
evidence-index.json
pages.json
snapshots

07-outputs/acceptance-01/email/evidence/snapshots:
evensen-about.txt
evensen-home.txt
whiskeycrumbs-home.txt
whiskeycrumbs-in-person-classes.txt
whiskeycrumbs-ordering.txt

07-outputs/acceptance-01/email/src:
cold-a-2.json
cold-a-3.json
cold-b-1.json
cold-b-2.json
cold-b-3.json
cold.json
warm-founding.json
warm-tester.json
warm.json

07-outputs/acceptance-01/intel:
c1-waiting.json
digest-brief.md
digest-manifest.json
digest-rights.json
digest.html
digest.json
digest.md
ideas.json
inputs
link-check.json
manifest.json
notebooklm-handoff.json
observations.jsonl
planted-test.json
rights.json
scan.jsonl
slack-receipt.json
transcripts.json
watchlist-proposal.md

07-outputs/acceptance-01/intel/inputs:
creators-scanned.json
seeds.json
selection.json
source-captures.json
watchlist.json

07-outputs/acceptance-01/learning:
checks
dashboard.html
dashboard.json
human-H2.md
input-snapshot
input-snapshot.json
manifest.json
monday.md
replay-report.txt
review.facts.json
rights.json
spotcheck.json

07-outputs/acceptance-01/learning/checks:
H1.json
H2.json
orphan-demo.txt

07-outputs/acceptance-01/learning/input-snapshot:
data

07-outputs/acceptance-01/learning/input-snapshot/data:
_rehearsal
aeo_checks.jsonl
approvals.jsonl
assets.jsonl
judgements.jsonl
metrics.jsonl
posts.jsonl
renders.jsonl
scripts.jsonl

07-outputs/acceptance-01/learning/input-snapshot/data/_rehearsal:
experiments.jsonl
metrics.jsonl
posts.jsonl
reviews.jsonl
scripts.jsonl
specs.jsonl

07-outputs/acceptance-01/product:
HUMAN-needed.json
capture
claimcheck.json
claims.md
fidelity.md
film-16x9.mp4
film-16x9.vtt
film-1x1.mp4
jev-frames
jev.json
manifest.json
proxy-16x9.mp4
proxy-1x1.mp4
proxy-9x16.mp4
rights.json
scenes.json
v2
vertical-9x16.mp4

07-outputs/acceptance-01/product/capture:
dom
hyperframes-capture.json
receipts.json
shots

07-outputs/acceptance-01/product/capture/dom:
agents.txt
approved-queued.txt
draft-saved.txt
home.txt
inbox-list.txt
phone-inbox.txt
thread-open.txt

07-outputs/acceptance-01/product/capture/shots:
agents.png
approved-queued.png
draft-saved.png
home.png
inbox-list.png
phone-inbox.png
thread-open.png

07-outputs/acceptance-01/product/jev-frames:
s02-inbox-capture.png
s02-inbox-film.png
s02-inbox-film.raw.png
s03-thread-capture.png
s03-thread-film.png
s03-thread-film.raw.png
s04-draft-capture.png
s04-draft-film.png
s04-draft-film.raw.png
s05-approve-capture.png
s05-approve-film.png
s05-approve-film.raw.png
s06-agents-capture.png
s06-agents-film.png
s06-agents-film.raw.png
s07-phone-capture.png
s07-phone-film.png
s07-phone-film.raw.png
v1-16x9-s02-inbox-capture.png
v1-16x9-s02-inbox-film.png
v1-16x9-s02-inbox-film.raw.png
v1-16x9-s03-thread-capture.png
v1-16x9-s03-thread-film.png
v1-16x9-s03-thread-film.raw.png
v1-16x9-s04-draft-capture.png
v1-16x9-s04-draft-film.png
v1-16x9-s04-draft-film.raw.png
v1-16x9-s05-approve-capture.png
v1-16x9-s05-approve-film.png
v1-16x9-s05-approve-film.raw.png
v1-16x9-s06-agents-capture.png
v1-16x9-s06-agents-film.png
v1-16x9-s06-agents-film.raw.png
v1-16x9-s07-phone-capture.png
v1-16x9-s07-phone-film.png
v1-16x9-s07-phone-film.raw.png
v1-1x1-c02-draft-capture.png
v1-1x1-c02-draft-film.png
v1-1x1-c02-draft-film.raw.png
v1-1x1-c03-approve-capture.png
v1-1x1-c03-approve-film.png
v1-1x1-c03-approve-film.raw.png
v1-1x1-c04-agents-capture.png
v1-1x1-c04-agents-film.png
v1-1x1-c04-agents-film.raw.png
v1-9x16-c02-draft-capture.png
v1-9x16-c02-draft-film.png
v1-9x16-c02-draft-film.raw.png
v1-9x16-c03-approve-capture.png
v1-9x16-c03-approve-film.png
v1-9x16-c03-approve-film.raw.png
v1-9x16-c04-agents-capture.png
v1-9x16-c04-agents-film.png
v1-9x16-c04-agents-film.raw.png
v2-16x9-s02-inbox-capture.png
v2-16x9-s02-inbox-film.png
v2-16x9-s02-inbox-film.raw.png
v2-16x9-s03-thread-capture.png
v2-16x9-s03-thread-film.png
v2-16x9-s03-thread-film.raw.png
v2-16x9-s04-draft-capture.png
v2-16x9-s04-draft-film.png
v2-16x9-s04-draft-film.raw.png
v2-16x9-s05-approve-capture.png
v2-16x9-s05-approve-film.png
v2-16x9-s05-approve-film.raw.png
v2-16x9-s06-agents-capture.png
v2-16x9-s06-agents-film.png
v2-16x9-s06-agents-film.raw.png
v2-16x9-s07-phone-capture.png
v2-16x9-s07-phone-film.png
v2-16x9-s07-phone-film.raw.png
v2-1x1-c02-draft-capture.png
v2-1x1-c02-draft-film.png
v2-1x1-c02-draft-film.raw.png
v2-1x1-c03-approve-capture.png
v2-1x1-c03-approve-film.png
v2-1x1-c03-approve-film.raw.png
v2-1x1-c04-agents-capture.png
v2-1x1-c04-agents-film.png
v2-1x1-c04-agents-film.raw.png
v2-9x16-c02-draft-capture.png
v2-9x16-c02-draft-film.png
v2-9x16-c02-draft-film.raw.png
v2-9x16-c03-approve-capture.png
v2-9x16-c03-approve-film.png
v2-9x16-c03-approve-film.raw.png
v2-9x16-c04-agents-capture.png
v2-9x16-c04-agents-film.png
v2-9x16-c04-agents-film.raw.png

07-outputs/acceptance-01/product/v2:
HUMAN-needed.json
claimcheck.json
claims.md
diff.md
fidelity.md
film-16x9.mp4
film-1x1.mp4
identity.json
manifest.json
proxy-16x9.mp4
proxy-1x1.mp4
proxy-9x16.mp4
reviewer-note.md
rights.json
scenes.json
vertical-9x16.mp4

07-outputs/acceptance-01/stills:
alt.json
audit.json
build-qc.json
cover-01.png
cover-02.png
cover-03.png
jev.json
manifest.json
readback
rights.json
slide-01.png
slide-02.png
slide-03.png
slide-04.png
slide-05.png
slide-06.png
source

07-outputs/acceptance-01/stills/readback:
cover-01-180x320-x2.png
cover-01-180x320.png
cover-01-alt.png
cover-01-thumb160-x2.png
cover-01-thumb160.png
cover-02-180x320-x2.png
cover-02-180x320.png
cover-02-alt.png
cover-02-thumb160-x2.png
cover-02-thumb160.png
cover-03-180x320-x2.png
cover-03-180x320.png
cover-03-alt.png
cover-03-thumb160-x2.png
cover-03-thumb160.png

07-outputs/acceptance-01/stills/source:
beat.json
cover-01.html
cover-02.html
cover-03.html
slide-01.html
slide-02.html
slide-03.html
slide-04.html
slide-05.html
slide-06.html

07-outputs/acceptance-01/week:
_work
batch.md
brief-2026-11-23.md
day-01
day-01.md
day-02
day-02.md
day-03
day-03.md
day-04
day-04.md
day-05
day-05.md
day-06
day-06.md
day-07
day-07.md
day-08
day-08.md
manifest.json
rights.json
scripts.json

07-outputs/acceptance-01/week/_work:
calendar-themes.json
day-01
day-02
day-03
day-04
day-05
day-06
day-07
day-08
embeddings.json
events.json
events.json.fp
facts.json
plan.json
plan.json.fp

07-outputs/acceptance-01/week/_work/day-01:
critique.json
critique.json.fp
draft.json
draft.json.fp
hooks.json
hooks.json.fp
variants.json
variants.json.fp

07-outputs/acceptance-01/week/_work/day-02:
critique.json
critique.json.fp
draft.json
draft.json.fp
hooks.json
hooks.json.fp
variants.json
variants.json.fp

07-outputs/acceptance-01/week/_work/day-03:
critique.json
critique.json.fp
draft.json
draft.json.fp
hooks.json
hooks.json.fp
variants.json
variants.json.fp

07-outputs/acceptance-01/week/_work/day-04:
critique.json
critique.json.fp
draft.json
draft.json.fp
hooks.json
hooks.json.fp
variants.json
variants.json.fp

07-outputs/acceptance-01/week/_work/day-05:
critique.json
critique.json.fp
draft.json
draft.json.fp
hooks.json
hooks.json.fp
variants.json
variants.json.fp

07-outputs/acceptance-01/week/_work/day-06:
critique.json
critique.json.fp
draft.json
draft.json.fp
hooks.json
hooks.json.fp
variants.json
variants.json.fp

07-outputs/acceptance-01/week/_work/day-07:
critique.json
critique.json.fp
draft.json
draft.json.fp
hooks.json
hooks.json.fp
variants.json
variants.json.fp

07-outputs/acceptance-01/week/_work/day-08:
critique.json
critique.json.fp
draft.json
draft.json.fp
hooks.json
hooks.json.fp
variants-r2.json
variants-r2.json.fp
variants.json
variants.json.fp

07-outputs/acceptance-01/week/day-01:
critique.json
hooks.json

07-outputs/acceptance-01/week/day-02:
critique.json
hooks.json

07-outputs/acceptance-01/week/day-03:
critique.json
hooks.json

07-outputs/acceptance-01/week/day-04:
critique.json
hooks.json

07-outputs/acceptance-01/week/day-05:
critique.json
hooks.json

07-outputs/acceptance-01/week/day-06:
critique.json
hooks.json

07-outputs/acceptance-01/week/day-07:
critique.json
hooks.json

07-outputs/acceptance-01/week/day-08:
critique.json
hooks.json

 succeeded in 117ms:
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

 succeeded in 112ms:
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

exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'open|tracked' 08-audit/findings.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
hook: PreToolUse Completed
hook: PreToolUse Completed
 succeeded in 156ms:
08-audit/findings.jsonl:39:{"fix":"Approval path is real now (B2). I did not approve anything. Hooks: transcripts were retried this run: `ip_blocked` 3, `skipped_after_block` 56, so no spoken openers. No hook was invented.","id":"P03-B5","package":"P03","severity":"BLOCK","source":"08-audit/reviews/P03-fixes.md","status":"tracked","title":"C1 incomplete: 20 proposed creators, 81 of 100 hooks","tracked_by":["C1"],"verdict":"
08-audit/findings.jsonl:40:{"fix":"Content fixes applied: no padded AEO items, short idea entries, shortfall note, honest opener labels, measured baselines. The panel was not re-run: `engine judge asset --type digest` refuses (\"digest has only 0 active family(ies)\"; `judge status` shows digest calibration not eligible), which is P10 ","id":"P03-B6","package":"P03","severity":"BLOCK","source":"08-audit/reviews/P03-fixes.md
08-audit/findings.jsonl:46:{"fix":"`pick_outliers` keeps `opener_kind`; the label is \"Spoken opener\" only for `spoken-opener`, else \"From the description\".","id":"P03-W6","package":"P03","severity":"WARN","source":"08-audit/reviews/P03-fixes.md","status":"fixed","title":"Any second hook labelled \"Spoken opener\" (`choose.py:75`)","verdict":"REAL"}
08-audit/findings.jsonl:57:{"fix":"`corpus.outlier_lines` counts only current outlier records (superseded versions and our own generated hooks excluded) and says \"titles and description lines\", not spoken openers, unless the record is a verified spoken opener. E02 rewritten; facts regenerated.","id":"P04-B4","package":"P04","severity":"BLOCK","source":"08-audit/reviews/P04-fixes.md","status":"fixed","title":"E02 counts ev
08-audit/findings.jsonl:60:{"fix":"The panel is P10 (`engine judge asset`). The scripts changed, so any earlier panel hash is void. I did not run or fake a panel. C2's panel clause stays blocked until P10 runs it on the final bytes (hashes in `week/scripts.json` and `manifest.json`). Fix loop cluster 2: scripts left frozen on purpose","id":"P04-B7","package":"P04","severity":"BLOCK","source":"08-audit/reviews/P04-fixes.md",
08-audit/findings.jsonl:72:{"fix":"An agent cannot take a phone screenshot of Instagram and TikTok. Status stays `adopted_pending_phone_confirmation`; the note and `references/safe-zone-evidence.md` say the zone comes from HyperFrames' platform data, not a phone. `mb phone-overlay` still records a real capture when a person supplies ","id":"P05-B4","package":"P05","severity":"BLOCK","source":"08-audit/reviews/P05-fixes.md",
08-audit/findings.jsonl:144:{"fix":"Manifest, rights, disclosure and job IDs come from `hook_media_record`. Footage inputs carry digests; rights say \"NOT cleared\"; a consent item H2 opens. `media_checks` compares declarations with the actual media.","id":"P08-W6","package":"P08","severity":"WARN","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`build.py:134` After a footage swap, rights and manifest stil
08-audit/findings.jsonl:163:{"fix":"The sealed key now holds `judge_pack_sha256` for every judge folder and a `brief_sha256`. `lock_ballot` checks the folder digest against pack.json. `open_key` and `check_pack` compare the folder hash, roster, brief hash and each label's files (against `key[\"items\"][role][\"shown\"]`) with the sealed c","id":"P10-B1","package":"P10","severity":"BLOCK","source":"08-audit/reviews/P10-fixes.
08-audit/findings.jsonl:164:{"fix":"`open_key` verifies the sealed roster first. It needs a lock for every sealed judge, or a narrow event with a valid MAC (HMAC under the escrow secret; `ledger.jsonl` rows for lock, narrow and open carry `_event_mac`). An empty expected list with no locks leaves the key sealed. It checks lock MACs, b","id":"P10-B2","package":"P10","severity":"BLOCK","source":"08-audit/reviews/P10-fixes.md",
08-audit/findings.jsonl:175:{"fix":"","id":"P11R-B1","package":"P11","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"measure/cli.py:13]: The scheduler invokes `measure run --due` and `learn weekly`; both CLIs reject these commands with exit 2. The scheduler test stops at the earlier cut failure, masking these P11 failures. Fix: implement the scheduled com","verdict":"reru
08-audit/findings.jsonl:176:{"fix":"","id":"P11R-B2","package":"P11","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"learn/review.py:279]: Review files are overwritten before checking whether the week was decided. A probe rewrote the approved content while returning the existing decision IDs. Fix: check decisions before writing and preserve approved bytes","verdict":"reru
08-audit/findings.jsonl:177:{"fix":"","id":"P11R-B3","package":"P11","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"learn/spotcheck.py:176]: Spot checking validates Monday views only and ignores `dashboard.json` values. With a clean positive control, changing Monday lifts to `99.99` or a JSON value to `999` still passed. Fix: compare every reported figur","verdict":"reru
08-audit/findings.jsonl:178:{"fix":"","id":"P11R-W1","package":"P11","severity":"WARN","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"learn/dashboard.py:188]: Totals count readings rather than unique post snapshots. An agreeing second source increased Instagram views from 76,342 to 84,219 without adding a post. Fix: select one reconciled value per post, window and metric ","verdict":"rerun
08-audit/findings.jsonl:179:{"fix":"","id":"P11R-W2","package":"P11","severity":"WARN","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"learn/join.py:65]: Only the first reading supplies metrics. A later nonconflicting reading containing a previously missing hold value leaves hold unavailable. Fix: reconcile complementary readings per metric while retaining provenance and d","verdict":"rerun
08-audit/findings.jsonl:180:{"fix":"","id":"P11R-W3","package":"P11","severity":"WARN","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"learn/lift.py:51]: Comparable posts are sorted by timestamp text rather than UTC time. Mixed offsets produced lift 1.308 instead of 1.545, changing the winner classification; the SQL recomputation repeats this error. Fix: sort both paths by","verdict":"rerun
08-audit/findings.jsonl:181:{"fix":"","id":"P11R-W4","package":"P11","severity":"WARN","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"learn/review.py:140]: Weekly winners and losers include the entire post history. Advancing the clock two weeks returned identical winners; all rehearsal posts predate the reported week. Fix: define the weekly reporting cohort separately fro","verdict":"rerun
08-audit/findings.jsonl:182:{"fix":"","id":"P11R-W5","package":"P11","severity":"WARN","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"learn/calibrate.py:43]: Calibration averages judges together, contrary to SPEC §5’s per-judge correlation. Opposing judges collapsed into an undefined panel correlation, concealing the negatively correlated judge. Fix: calculate each judge’","verdict":"rerun
08-audit/findings.jsonl:183:{"fix":"","id":"P11R-W6","package":"P11","severity":"WARN","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"learn/review.py:149]: Each review designs a fresh experiment without reading previous experiments or results. Stop rules remain prose and previous changes are never revisited. Fix: report the existing experiment’s progress/result against it","verdict":"rerun
08-audit/findings.jsonl:184:{"fix":"","id":"P11R-W7","package":"P11","severity":"WARN","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"learn/spotcheck.py:132]: The checker bypasses business-export validation. Invalid JSON raises `JSONDecodeError`, a JSON list raises `AttributeError`, and rejected negative values become mismatches instead of unavailable values. Fix: apply t","verdict":"rerun
08-audit/findings.jsonl:185:{"fix":"","id":"P11R-W8","package":"P11","severity":"WARN","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"learn/dashboard.py:221]: Export staleness and validation problems are omitted from the rendered business tiles. Collection also ignores its supplied clock when loading the export. Fix: pass `now` to the loader and display stale/error reason","verdict":"rerun
08-audit/findings.jsonl:186:{"fix":"","id":"P11R-W9","package":"P11","severity":"WARN","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"learn/dashboard.py:152]: With no citation observations, the headline reports `0` cited prompts while individual engines correctly report unavailable. Fix: make the headline unavailable until observations exist, with coverage shown separatel","verdict":"rerun
08-audit/findings.jsonl:187:{"fix":"","id":"P11R-W10","package":"P11","severity":"WARN","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"measure/store.py:193]: A naive publication timestamp still crashes snapshots, joins and window closing. Such timestamps pass the shared schema; only ingestion handles them safely. Fix: validate publication times before window processing and","verdict":"reru
08-audit/findings.jsonl:188:{"fix":"","id":"P11R-W11","package":"P11","severity":"WARN","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"measure/parsers.py:247]: Valid JSON with an invalid outer shape is not handled. JSON `null` crashes all three JSON parsers with `TypeError`. Fix: validate root and collection types before iteration and return structured parse errors.","verdict":"rerun findi
08-audit/findings.jsonl:189:{"fix":"","id":"P11R-W12","package":"P11","severity":"WARN","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"learn/verify.py:85]: H2 requires positive winner and loser counts, proposed experiments and an untuned calibration unconditionally. Valid empty weeks, running experiments and successful calibration at 30 posts therefore fail. Fix: separate ","verdict":"reru
08-audit/findings.jsonl:190:{"fix":"","id":"P11R-W13","package":"P11","severity":"WARN","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"learn/spotcheck.py:59]: SQL lift and Monday-view checks always query rehearsal tables, including for documented live builds. Fix: select the cohort from the report and use the corresponding tables consistently.","verdict":"rerun finding, no fix recorded"}
08-audit/findings.jsonl:191:{"fix":"","id":"P11R-W14","package":"P11","severity":"WARN","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"learn/cli.py:142]: Rights always identify rehearsal inputs, even for live builds, and the manifest registers no input hashes. Changes to source data cannot invalidate the manifest. Fix: register the actual input files and hashes, including ","verdict":"reru
08-audit/findings.jsonl:192:{"fix":"","id":"P11R-W15","package":"P11","severity":"WARN","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"manifest.json:8]: The bundle retains `h2_cmd_ok: true`, but its current spot check fails (`prod_assets`: page 2, SQL 4), and `spotcheck.json` no longer matches its manifest hash. Fix: regenerate the complete evidence bundle together and ver","verdict":"reru
08-audit/findings.jsonl:193:{"fix":"","id":"P11R-W16","package":"P11","severity":"WARN","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"learn/review.py:174]: Markdown escaping handles pipes and newlines but preserves raw HTML; shared-field and proposal text is also interpolated directly. Fix: escape HTML and active Markdown syntax in all untrusted values, with hostile-text ","verdict":"reru
08-audit/findings.jsonl:239:{"fix":"Slot closes only when every step finished or is not built and at least one ran; unfinished steps keep the slot open and resume","id":"P12-W7","package":"P12","severity":"WARN","source":"08-audit/reviews/P12-fixes.md","status":"fixed","title":"runner:312 partial `not_built` advances the watermark","verdict":"Real"}
08-audit/findings.jsonl:243:{"fix":"Named GAP printed on every `check`; log check kept; PILOT.md says so. Residual risk: a person who opens the UI must set the opt-out first. The pilot opens no page","id":"P12-W11","package":"P12","severity":"WARN","source":"08-audit/reviews/P12-fixes.md","status":"fixed","title":"pilot:312 no \"posthog\" in the log does not prove analytics off","verdict":"Real, not enforceable. PostHog is c
08-audit/findings.jsonl:252:{"file":"08-audit/checks/HG9.py","finding_ids":["R150","R509"],"fix":"Support is built, the records are not: `findings.confirmation()` reads `08-audit/reviews/confirm/Pnn-confirm.json` (a file-hash manifest plus a read-only gpt-6.1-sol transcript that prints `manifest@<16 hex>` and ends VERDICT: CLEAN), enforces that every listed file still hashes as recorded, and `co","id":"P13-HGb-9.3","package"
08-audit/findings.jsonl:253:{"file":"03-pipelines/verify/findings.py","finding_ids":["R573"],"fix":"Same as P13-HGb-9.3: the reader and enforcer are in `03-pipelines/verify/findings.py` (`manifest_for`, `confirmation`, `source_bound` on each review row, `reviews_unbound` in the summary) with tests in `ConfirmationTests`; the 12 confirmation records are cluster 6's.","id":"P13-find-source-binding","package":"P13","severity":"
08-audit/findings.jsonl:285:{"file":"08-audit/checks/B1.py","finding_ids":["R427"],"fix":"03-pipelines/gate/scan.py now parses each .py file (ast): a string that is only an argument of a `re` call, or any string in a test file (tests/, test_*.py, *_test.py, conftest.py), is data, not a send. Imports, attribute uses and calls are never inert, a planted `import` or call in a test file still hits, and an unparsable file falls b
08-audit/findings.jsonl:293:{"file":"08-audit/checks/B3.py","finding_ids":["R019","R239","R418","R598"],"fix":"A wait now clears only when an approval passes every check. The chain is followed to the current row, which must be active or consumed. The approver must be allowlisted for the gate and surface. The carrier must be enabled in people.json and proven open. The registered envelope must hash to the digest. Every file sh
08-audit/findings.jsonl:294:{"file":"08-audit/checks/B3.py","finding_ids":["R240","R419","R603"],"fix":"carriers is normalised (dict or list), and probed_at must be an ISO time. Every carrier people.json enables must be in the proven-open set, and at least one must be enabled. With no carrier open, the gate must enable none and the decision must say closed.","id":"P13-B3-carrier-consistency","package":"P13","severity":"BLOCK
08-audit/findings.jsonl:296:{"file":"08-audit/checks/B3.py","finding_ids":["R025","R610"],"fix":"If slack_thread is open, the check re-reads the probe thread (read-only carriers.slack_replies). The bot reply must be present, must be refused by identity.classify, and its user and bot_id must be in the bots lists. A failed read fails the part. It does not post a new probe, because that would post to Slack.","id":"P13-B3-live-p
08-audit/findings.jsonl:297:{"file":"08-audit/checks/B3.py","finding_ids":["R022"],"fix":"08-audit/gate-tests/b3/test_b3_carrier_result.py: the Plane comment state and people.json expectations come from identity.carrier_status(people, ...) and the probe result for each carrier, not from literals. 55 passed in gate-tests/b3.","id":"P13-B3-hardcoded-test","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/tran
08-audit/findings.jsonl:317:{"file":"08-audit/checks/C2.py","finding_ids":["R264"],"fix":"The 7-word limit applies to the on-screen hook; the 2 s limit uses the house speech rate (3 words/s plus 0.25 s per sentence break, as rules.json); ## Script must open with the First line; an unknown format fails.","id":"P13-C2-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-C.md","status
08-audit/findings.jsonl:371:{"file":"08-audit/checks/D8.py","finding_ids":["R076","R456","R642"],"fix":"review.html is parsed with html.parser: any src/href (not <a>)/poster/data/srcset/background/action with scheme:// or //, CSS url(//...) or @import in style blocks and attributes, and fetch/import/XHR.open/WebSocket/EventSource/sendBeacon/importScripts to an absolute URL fail. Local links strip ?query/#fragment and must re
08-audit/findings.jsonl:387:{"file":"08-audit/checks/E2.py","finding_ids":["R087"],"fix":"The regex is broader (earn, revenue, rank, top N, #1, Nx, N%, get/boost/grow ... leads/sales/customers, results in N, grow your), and it now runs over film OCR too. The rubric's 'Jev and Sol claim check' has no artifact this check can re-validate. Needs: 03-pipelines/product: a claim-check step that writes an input-hash-bound Sol and Je
08-audit/findings.jsonl:406:{"file":"08-audit/checks/E4.py","finding_ids":["R102"],"fix":"Real: the JevLib tests in 03-pipelines/stills/tests/test_stills.py extend unittest.TestCase, not RootCase, so jevlib.ask writes through models.record_external_call into the engine's data/runs.jsonl. The fix is outside E4.py. Needs: 03-pipelines/stills/tests/test_stills.py: make the JevLib tests a RootCase or temp root.","id":"P13-E4-29"
08-audit/findings.jsonl:411:{"file":"08-audit/checks/F1.py","finding_ids":["R104"],"fix":"F1 now parses `engine stills check --json` and ignores problems prefixed cover-NN/control. But the pipeline's 'files' gate returns early on any problem among the 9 PNGs, so a broken cover can still hide the slide gates. needs: 03-pipelines/stills/check.py: a --only slides (or per-group) mode, or a files gate that does not return early."
08-audit/findings.jsonl:424:{"file":"08-audit/checks/G1.py","finding_ids":["R480"],"fix":"Ticks must now name Meagan exactly (a 'bot' row fails). Binding the claims files to the signed decision record needs the decision schema. needs: 03-pipelines/verify/checklib.py human() / decisions record: include a digest of the claims.md files that the signer approved.","id":"P13-G1-tick-person","package":"P13","severity":"BLOCK","sour
08-audit/findings.jsonl:426:{"file":"08-audit/checks/G1.py","finding_ids":["R113"],"fix":"needs: 03-pipelines/aeo/tests/test_aeo_pages.py: test_pending_ticks_are_reported_not_hidden asserts on the real acceptance pages; it should use isolated fixtures so real ticks do not break the suite.","id":"P13-G1-aeo-tests","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-FG.md","status":"open","t
08-audit/findings.jsonl:482:{"file":"08-audit/checks/HG7.py","finding_ids":["R153","R341","R522"],"fix":"The planted frames are now drawn with the verifier's own interpreter (sys.executable -I, which has Pillow), with no uv, download or cache write. A failed draw fails the part. Still open outside this file: the uv calls in checklib.pytest_part and in bin/engine itself (needs: 03-pipelines/verify/checklib.py and bin/engine).
08-audit/findings.jsonl:488:{"file":"08-audit/checks/HG9.py","finding_ids":["R148"],"fix":"compile_findings counts every BLOCK/WARN/NIT bullet in the Sol final answer and adds an open '-unaccounted-' row for each one that has no fixes row (findings.py compile_findings, the _unaccounted calls). A missing fixes file therefore yields open BLOCKs.","id":"P13-HGb-9.1","package":"P13","severity":"BLOCK","source":"08-audit/checks/r
08-audit/findings.jsonl:490:{"file":"08-audit/checks/HG9.py","finding_ids":["R334","R698"],"fix":"The review package set must now equal P01..P12 exactly. Each row must carry model_ok, read_only, exit 0 and final_answer (which compile_findings re-derives from the transcript) as well as complete and a matching transcript hash. R334's source-digest half is open in 9.3.","id":"P13-HGb-9.4","package":"P13","severity":"BLOCK","sou
08-audit/findings.jsonl:491:{"file":"08-audit/checks/HG9.py","finding_ids":["R333"],"fix":"runner.held_tracked (runner.py:131) counts a tracked BLOCK as open unless every row it names passed in this run, and score() fails the run on open BLOCKs. This is the documented tracked state in findings.py; HG9 also checks the named rows exist.","id":"P13-HGb-9.5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/tr
08-audit/findings.jsonl:492:{"file":"08-audit/checks/HG9.py","finding_ids":["R519"],"fix":"A new part fails any finding row, compiled or on disk, whose severity is not exactly BLOCK/WARN/NIT or whose status is not one of fixed/false/tracked/open/partial/no_change_needed.","id":"P13-HGb-9.6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md","status":"fixed","title":"Unknow
08-audit/findings.jsonl:503:{"file":"08-audit/checks/H2.py","finding_ids":["R157","R528","R715"],"fix":"The SQL runs on an index rebuilt in a temp dir and opened with mode=ro. An authorizer allows only SELECT, READ, FUNCTION and RECURSIVE (VACUUM INTO, ATTACH and writes are denied), and each query must read a table.","id":"P13-H2-sql-sandbox","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/ro
08-audit/findings.jsonl:510:{"file":"08-audit/checks/I1.py","finding_ids":["R162","R525","R706"],"fix":"recompute_run() checks each history run's pack: the ledger chain, the opened key against its commitment and pack_id, roles == ROLES_CALIBRATION, anchor and slop ids equal to the declared ones, a lock before open, and ballot sha == lock. It then recomputes means, anchor > slop and the ranking. The history 'valid' flag must 
08-audit/findings.jsonl:514:{"file":"08-audit/checks/I1.py","finding_ids":["R165","R344","R707"],"fix":"The seal part runs core.ledger_verify (hash chain), needs a lock for every expected judge before the open seq, honours narrow events, and needs at least 1 pack. A plaintext key file under pack/ fails the lint part.","id":"P13-I1-seal-order","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/ro
08-audit/findings.jsonl:515:{"file":"08-audit/checks/I1.py","finding_ids":["R537","R705"],"fix":"The check now runs its own plant on temp copies of a real opened text pack: it removes one ballot and changes the candidate bytes, and core.check_pack must fail for each. An untouched copy is checked first, so a pack the current core cannot open is not counted. On today's data every pack fails open_key with KeyError judge_pack_sh
08-audit/findings.jsonl:545:{"file":"08-audit/checks/K1.py","finding_ids":["R189","R547"],"fix":"pilot.py is no longer run; closure reads server.pid with os.kill(pid, 0) and lists processes for an openmausbot.ts serve command, both read-only.","id":"P13-K1-10","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-JK.md; 08-audit/checks/reviews/transcripts/audit-deepseek-JK.md","status":"fixe
08-audit/findings.jsonl:570:{"file":"03-pipelines/verify/codegate.py","finding_ids":["R734","R375","R191"],"fix":"Sol's output must name the file (or a core member), each listed finding must be closed and name the file, and no open BLOCK finding naming the file may remain; tests updated and pass.","id":"P13-CG-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-a.md; 08-audit/c
08-audit/findings.jsonl:587:{"file":"03-pipelines/verify/findings.py","finding_ids":["R392","R215","R574"],"fix":"In the new _status the leading verdict word decides. 'false' gives false. 'partial' or 'partly' gives partial. not fixed, unresolved, open, pending, deferred, todo, won't fix, person, not mine and not done give open. Anything unrecognised gives open. The paragraph layout allows trailing text after the verdict and
08-audit/findings.jsonl:589:{"file":"03-pipelines/verify/findings.py","finding_ids":["R394","R218"],"fix":"Rerun IDs stay P11R-*, distinct from the P11-F audit. They close only through an optional P11R-fixes.md, so P11R-B1..B3 are open BLOCKs now. Final-answer extraction works on either side of 'tokens used'.","id":"P13-find-rerun","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-
08-audit/findings.jsonl:590:{"file":"03-pipelines/verify/findings.py","finding_ids":["R393","R217","R572"],"fix":"compile_findings reconciles Sol bullet counts per severity (sol_counts) against the fixes rows. Each shortfall becomes an open row {pk}-{S}-unaccounted-{k}. It counts per severity because P09/P12 number rows across severities. Test: Sol BLOCK with no fixes row is open. Real compile: no unaccounted rows. Note: fin
08-audit/findings.jsonl:591:{"file":"03-pipelines/verify/findings.py","finding_ids":["R395"],"fix":"runner.held_tracked counts a tracked BLOCK as open unless every tracked_by row passed. A TRACKED id missing from the compile becomes an open BLOCK.","id":"P13-find-tracked","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-core-b.md","status":"fixed","title":"A tracked BLOCK counted 
08-audit/findings.jsonl:592:{"file":"03-pipelines/verify/findings.py","finding_ids":["R575"],"fix":"read() turns a malformed or non-dict line into an open BLOCK row '{FINDINGS}:{n}'. summary uses .get. Test: damaged findings line fails closed.","id":"P13-find-malformed","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-core-b.md","status":"fixed","title":"A damaged findings.jsonl
08-audit/findings.jsonl:599:{"file":"03-pipelines/verify/runner.py","finding_ids":["R391"],"fix":"run_all takes findings from findings.compile_findings, not read(). Real compile open BLOCKs: P05-B4 (needs a person), P11R-B1..B3. Tracked: P03-B5, P03-B6, P04-B3, P04-B7.","id":"P13-run-findings","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-core-b.md","status":"fixed","title":"ru
08-audit/findings.jsonl:601:{"file":"03-pipelines/verify/vrubric.py","finding_ids":["R402","R581"],"fix":"Fixed in this round: vrubric keeps escaped '\\|' in cells and requires a positive weight on scored rows (the real rubric loads 46 rows totalling 100). Still open: needs: 01-plan/RUBRIC.md: C1 Judge 'CMD plus HUMAN' and the human list. I may never edit that file.","id":"P13-rubric-c1","package":"P13","severity":"WARN","so
08-audit/findings.jsonl:608:{"file":"03-pipelines/verify/findings.py","finding_ids":["R753"],"fix":"parse_fixes now leaves a fixed-reading verdict open when the row records no fix (every real fixed row has one, so the compiled set is unchanged). 'not confirmed' already mapped to open. REAL/CONFIRMED with a recorded fix stays fixed: it is the builders' documented convention for a confirmed-and-fixed finding.","id":"P13-B2-6",
08-audit/findings.jsonl:609:{"file":"03-pipelines/verify/findings.py","finding_ids":["R754"],"fix":"A table row with no header seen, whose first cell is a finding id (B1, W-2), is read as id | finding | verdict | fix. A Sol BLOCK with no fixes row was already an open 'unaccounted' BLOCK via sol_counts. Test test_a_headerless_table_and_a_verdict_with_no_fix.","id":"P13-B2-7","package":"P13","severity":"BLOCK","source":"08-aud
08-audit/findings.jsonl:622:{"file":"08-audit/checks/HG9.py","fix":"Real, not closable here: the reviewed-file manifests must come from the P01-P12 reviews made at the time; writing them now would be a made-up binding. Stays open as P13-HGb-9.3.","id":"P13S-B5","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"open","title":"P01-P12 reviews have no reviewed-so
08-audit/findings.jsonl:631:{"file":"03-pipelines/verify/findings.py","fix":"Duplicate disposition ids become open BLOCK rows; counts are of distinct ids.","id":"P13S-B14","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Reconciliation compares counts","verdict":"Real"}

exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'gif|avif|animated|format|name_approved|price_approved|ship' 01-plan/SPEC.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 62ms:
01-plan/SPEC.md:36:| 4 | No generated person, face or voice ships (cut rule 7, ZAB-54). |
01-plan/SPEC.md:119:- No revenue, ranking or result promise. No "guaranteed to appear in ChatGPT". No price on screen until a person approves it. No product name until ZAB-51 sets it (`name_approved` flag).
01-plan/SPEC.md:120:- Recreated UI carries the on-screen label "simplified" and a fidelity file mapping each shown behaviour to a real capture and build ID. A prototype is never shown as a shipped customer feature.
01-plan/SPEC.md:121:- Every shipped asset has a rights line: inputs, source, licence/permission, usage scope, AI disclosure and job IDs where they apply.
01-plan/SPEC.md:174:| **Claude Haiku 5.5** | Status lines, labels, log triage, CSV parsing, caption formatting, Slack summaries, link checks. | No judgement. |
01-plan/SPEC.md:199:| Scriptwriter | Sonnet then Opus | Script in cut-sheet format | `engine script lint` |
01-plan/SPEC.md:215:**P1 `intel` (Sunday 18:00).** Read the person-picked watchlist (20 creators; the machine may suggest, a person adds). Pull posts: YouTube RSS (keyless), `youtube-transcript-api`, IG Graph Business Discovery once an IG professional account exists, human drops for TikTok and private IG. Score outliers: views divided by the median of the creator's *other* uploads, 5 or more comparison posts, skip po
01-plan/SPEC.md:219:**P3 `script` (daily 06:30; a full week on Monday).** Pick the event with evidence. Retrieve 5 hooks by embedding, rewrite. DeepSeek makes 50 variants. Jev gates (hype no, promise no, two-viewer yes), then ranks by pairs. Grok scroll check on the top 5. Sonnet then Opus draft in cut-sheet format with a phone shot list. Sol and Carbon critique in parallel and Opus merges. `engine script lint`. A ca
01-plan/SPEC.md:244:**P5 `product` (sales film).** Path A, no speaker: `npx hyperframes@0.9.70 capture <demo-url>` and `agent-browser` read the real product (ZAB-39 demo first). Opus recreates the UI as HTML with our tokens and labels it "simplified". Path B, speaker: about 5 minutes of messy phone footage through P4 steps 1-7; the speaker is the hook and cut-backs. Output a 45-75 s 16:9 film, a 15-30 s 9:16 cutdown,
01-plan/SPEC.md:250:**P8 `email`.** Warm drafts per segment from the offer brief and the say/do-not-say list; 150 words or fewer. Cold drafts for two segments, three steps each, 120 words or fewer, each with `blocked_until: [ZAB-51, ZAB-40, ZAB-41]`. Lint: plain text, one ask, one link at most, from a named person, opt-out line, postal address on cold, first line built from public evidence with a source URL, no fake 
01-plan/SPEC.md:320:2. **Normalise.** Lift is the post's metric at age T divided by the median of the trailing 10 posts at the same age, compared within platform, format, duration band and observation window. Winner: lift 1.5 or more on 3-second hold or average watch. Loser: 0.6 or less. Sends, saves and follows are read next to it.
01-plan/SPEC.md:384:| Read the Higgsfield licence for music and sound in business posts | Devin or Alex | Before any generated audio ships |
01-plan/SPEC.md:413:`WORKLIST.json` holds 13 packages with disjoint file ownership. Order by dependency:
01-plan/SPEC.md:439:3. No AI avatars, AI people or AI voices in shipped work (ZAB-54).
01-plan/SPEC.md:457:| 1 | Two days to Gate A is tight | Day 1 ships on the P0 subset with a hand-polished cut sheet. Motion blocks drop to three. The gates never drop. |
01-plan/SPEC.md:467:| 11 | A recreated UI overstates the product | The film does not ship. The "simplified" label and claims ledger are hard requirements. A demo that drifts after a release expires its approval. |
01-plan/SPEC.md:470:| 14 | Higgsfield audio licence unclear | No generated audio ships until a person reads it. |

codex
The price scanner misses `29/mo includes all features.` and rejects `We tested pricing three times.` I reproduced both with the file’s exact regex and confirmed neither is an open or tracked finding for HG7.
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
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG7|price|name' 08-audit/checks/E3.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 05-brand/claims.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'def _plant_png|uv|def _|mkdir|write' 03-pipelines/cut/seeded.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 5ms:
03-pipelines/cut/seeded.py:11:Everything here reads the finished pack and writes only under `assets/renders/day-NN/seeded|recovery` and
03-pipelines/cut/seeded.py:43:def _scratch(day, root: Path | None, name: str) -> Path:
03-pipelines/cut/seeded.py:45:    d.mkdir(parents=True, exist_ok=True)
03-pipelines/cut/seeded.py:49:def _latest(day, root: Path | None) -> tuple[Path, Path, int]:
03-pipelines/cut/seeded.py:56:def _plant_png(dst: Path, text: str, y: int = 700, size: int = 40) -> Path:
03-pipelines/cut/seeded.py:57:    r = cm.sh(["uv", "run", "--no-project", "--python", "3.12", "--quiet", "--with", "pillow", "python", str(PLANT), str(dst), text,
03-pipelines/cut/seeded.py:64:def _overlay(src: Path, png: Path, dst: Path, t0: float, t1: float) -> Path:
03-pipelines/cut/seeded.py:66:               "-c:v", "libx264", "-preset", "fast", "-crf", "14", "-pix_fmt", "yuv420p", "-an", str(dst)], timeout=600)
03-pipelines/cut/seeded.py:119:        p = cm.write_wav(sc / f"neg-{name}.wav", sm, sr)
03-pipelines/cut/seeded.py:177:    ev.mkdir(parents=True, exist_ok=True)
03-pipelines/cut/seeded.py:211:    tmp.mkdir(exist_ok=True)
03-pipelines/cut/seeded.py:216:    (tmp / "brand.json").write_text(json.dumps(brand), encoding="utf-8")
03-pipelines/cut/seeded.py:274:        atomic.atomic_write_json(cm.day_out_dir(day, root) / "seeded-tests.json", doc)
03-pipelines/cut/seeded.py:312:def _child(sc: Path, pack: Path, work: Path, final: Path, root: Path) -> subprocess.Popen:
03-pipelines/cut/seeded.py:326:    out.mkdir()
03-pipelines/cut/seeded.py:371:    atomic.atomic_write_json(cm.day_out_dir(day, root) / "recovery-test.json", {k: v for k, v in doc.items() if k != "log"})
03-pipelines/cut/seeded.py:380:def _request(pack: Path, version: int, now: datetime, day: int) -> dict:
03-pipelines/cut/seeded.py:403:        (tmp / "02-stack").mkdir(parents=True)
03-pipelines/cut/seeded.py:404:        (tmp / "05-brand").mkdir(parents=True)
03-pipelines/cut/seeded.py:461:    atomic.atomic_write_json(cm.day_out_dir(day, root) / "approval-demo.json", doc)

 succeeded in 9ms:
08-audit/checks/E3.py:1:"""E3: independent name/price scans, planted QC rule checks and bound canvas export evidence."""
08-audit/checks/E3.py:15:# QC tests this row needs by name; pytest_part requires each to have run and passed.
08-audit/checks/E3.py:27:FINANCE = r"(?:costs?|prices?|pricing|pays?|paying|paid|charges?|fees?|billed|billing|subscriptions?|subscribe|tiers?|rates?)"
08-audit/checks/E3.py:119:    """Record names claim file and asset; proofs bind project_id/file/sha256 with ok=true and trace tool canvas.export."""
08-audit/checks/E3.py:122:    def names(value, target):
08-audit/checks/E3.py:127:        if not names(r.get("file"), claim) or not isinstance(project, str) or not project.strip():
08-audit/checks/E3.py:141:            return (isinstance(row, dict) and row.get("project_id") == project and names(row.get("file"), asset)
08-audit/checks/E3.py:159:def name_text(text):
08-audit/checks/E3.py:166:def name_rx(names):
08-audit/checks/E3.py:167:    """Withheld names on word boundaries (no 'Keel' inside 'make elements'); a multi-word name also matches with any separator."""
08-audit/checks/E3.py:169:    for n in names:
08-audit/checks/E3.py:170:        words = re.findall(r"[a-z0-9]+", name_text(n))
08-audit/checks/E3.py:181:    name_ok, price_ok = b.get("name_approved") is True, b.get("price_approved") is True
08-audit/checks/E3.py:182:    names = [n for n in [b.get("name"), b.get("product_name"), *(b.get("name_candidates") or [])] if isinstance(n, str) and n.strip()]
08-audit/checks/E3.py:183:    nrx = name_rx(names)
08-audit/checks/E3.py:185:    def name_in(t):
08-audit/checks/E3.py:186:        if name_ok:
08-audit/checks/E3.py:188:        t = name_text(t)
08-audit/checks/E3.py:191:    parts.append(("brand.json holds name_approved and price_approved as real booleans", isinstance(b.get("name_approved"), bool) and isinstance(b.get("price_approved"), bool),
08-audit/checks/E3.py:192:                  f"name_approved {b.get('name_approved')}, price_approved {b.get('price_approved')}, {len(names)} withheld names on file"))
08-audit/checks/E3.py:197:        "AEO pages": [p for p in (O_ / "aeo/pages").rglob("*") if p.is_file() and p.suffix in (".md", ".html", ".json") and p.name != "evidence.md"],
08-audit/checks/E3.py:203:    price_hits, name_hits, canvas_hits = [], [], set()
08-audit/checks/E3.py:210:        if not price_ok and m:
08-audit/checks/E3.py:211:            price_hits.append(f"{p.relative_to(O_)}: {m.group(0)}")
08-audit/checks/E3.py:212:        if name_in(t):
08-audit/checks/E3.py:213:            name_hits.append(str(p.relative_to(O_)))
08-audit/checks/E3.py:217:    parts.append(("this check's own price regex finds no price, and no withheld name, in any shipped text (film plans, claims and fidelity of v1 and v2, slides and covers, AEO pages, emails, day scripts and captions)",
08-audit/checks/E3.py:218:                  not empty and not price_hits and not name_hits, f"{len(files)} files scanned; empty groups {empty}; price {price_hits[:3]}; name {name_hits[:3]}"))
08-audit/checks/E3.py:235:        imgs = [(f"{ctx.path(rel).relative_to(O_)}#{p.name}", p) for rel, got in jobs for p in got]
08-audit/checks/E3.py:244:            if not price_ok and m:
08-audit/checks/E3.py:245:                ocr_hits.append(f"{where}: price {m.group(0)}")
08-audit/checks/E3.py:246:            if name_in(c.out):
08-audit/checks/E3.py:247:                ocr_hits.append(f"{where}: withheld name")
08-audit/checks/E3.py:254:                if name_in(text) or (not price_ok and PRICE.search(text)):
08-audit/checks/E3.py:259:                tr_bad.append(f"{rel}: {type(exc).__name__}")
08-audit/checks/E3.py:260:        parts.append(("own transcript of every delivered product film (v1, v2, all three formats) and Day 1 final holds no withheld name or price", bool(vs) and not tr_bad and not tr_hits,
08-audit/checks/E3.py:264:    parts.append(("this check's own OCR of every frame of every delivered film (v1 and v2, all three formats and every Day 1 final), and every slide and cover finds no price and no withheld name; every decode and OCR succeeded",
08-audit/checks/E3.py:266:    # planted: the scanner must catch a planted price and canvas claim, and not a plain line
08-audit/checks/E3.py:267:    parts.append(("planted lines: prices and made-in, exported-from and canvas-made claims are caught by this scan; plain lines are not",
08-audit/checks/E3.py:268:                  all(PRICE.search(t) for t in ("From $29 a seat", "12 USD", "Only 29 €", "9 per month", "The price is nine per month", "Try Pro: 29/month today.", "Welcome. Only nine per month.", "Pay two pounds.", URL.sub("", '<a href="https://x.test">$29</a>')))
08-audit/checks/E3.py:271:                  and bool(name_rx(["Keel"])[0].search("keel")) and not name_rx(["Keel"])[0].search("make elements"), ""))
08-audit/checks/E3.py:272:    # Canvas claims need successful, hash-bound export evidence for the named project and asset.
08-audit/checks/E3.py:281:    # the planted-name test, re-run here through the HG7 gate QC rule 6 uses, in a temp dir (the real brand.json is not touched)
08-audit/checks/E3.py:285:        brand = dict(b, name=None, product_name=None, name_candidates=[PLANT_NAME], name_approved=False, price_approved=False)
08-audit/checks/E3.py:288:        cap_hit = [f for f in hg7.scan_texts([("caption", f"Say hello to {PLANT_NAME}."), ("hook", "A customer asks.")], pol) if "withheld product name" in f]
08-audit/checks/E3.py:289:        price_hit = [f for f in hg7.scan_texts([("caption", "From $29 a month.")], pol) if "price" in f]
08-audit/checks/E3.py:304:            return {key: next(r["pass"] for r in rows if r["id"] == key) for key in ("rules.name", "rules.price")}
08-audit/checks/E3.py:307:        qc_price = rule6([("caption", "From $29 a month.")])
08-audit/checks/E3.py:310:        ok = (bool(cap_hit) and bool(price_hit) and not ctrl and "planted" in frames and "control" in frames
08-audit/checks/E3.py:311:              and any("withheld product name" in f for f in frames["planted"][0]) and not frames["control"][0]
08-audit/checks/E3.py:313:              and qc_cap["rules.name"] is False and qc_price["rules.price"] is False and all(v is True for v in qc_ctrl.values())
08-audit/checks/E3.py:314:              and qc_frames["planted"]["rules.name"] is False and all(v is True for v in qc_frames["control"].values()))
08-audit/checks/E3.py:315:        detail = f"QC caption {qc_cap}; price {qc_price}; control {qc_ctrl}; frames {qc_frames}"
08-audit/checks/E3.py:317:        ok, detail = False, f"{type(exc).__name__}: {exc}"
08-audit/checks/E3.py:320:    parts.append(("planted name re-run here: a planted caption and a planted frame with a withheld name, and a planted price, fail the HG7 gate of QC rule 6; clean controls pass", ok, detail))
08-audit/checks/E3.py:324:        es = [e for e in checklib.qc_checks(qc, "D6") if e.get("id") in ("rules.name", "rules.price")]
08-audit/checks/E3.py:326:        parts.append((f"{v} qc.json rules.name and rules.price both present and passing, and the qc.json describes the final bytes on disk",

 succeeded in 10ms:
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

mcp: mishmash-jev/jev_evaluate started
mcp: mishmash-jev/jev_evaluate (completed)
codex
HG7 also omits delivered AEO HTML pages from its scans. A visible unapproved price on one of those pages leaves HG7’s inputs unchanged. I’m finishing the source references and file hash.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'import ast, re, subprocess
from html import unescape
from types import SimpleNamespace
reader = '\\''/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py'\\''
p = subprocess.run(['\\''python3'\\'', reader, '\\''08-audit/checks/HG7.py'\\''], capture_output=True, text=True, check=True)
source = '\\''\\n'\\''.join(re.sub(r'\\''"'^'"\\s*\\d+  '\\'', '\\'''\\'', line) for line in p.stdout.splitlines())
tree = ast.parse(source)
names = {'\\''_WORD'\\'', '\\''_AMOUNT'\\'', '\\''_CURRENCY'\\'', '\\''_NONMONETARY'\\'', '\\''_PERIOD'\\'', '\\''_RATE'\\'', '\\''_LABEL_PERIOD'\\'', '\\''_LABEL_RATE'\\'', '\\''_BILLING'\\'', '\\''_TIER'\\'', '\\''_OFFER'\\'', '\\''PRICE'\\'', '\\''_TIME'\\'', '\\''_TIMING'\\'', '\\''norm'\\'', '\\''name_in'\\'', '\\''vtt_text'\\''}
selected = [n for n in tree.body if (isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id in names for t in n.targets)) or (isinstance(n, ast.FunctionDef) and n.name in names)]
run = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == '\\''run'\\'')
prefix = []
for statement in run.body:
    if isinstance(statement, ast.Assign) and any(isinstance(t, ast.Name) and t.id == '\\''tmp'\\'' for t in statement.targets):
        break
    prefix.append(statement)
prefix.append(ast.parse('\\''return parts, texts'\\'').body[0])
fn = ast.FunctionDef(name='\\''text_parts_only'\\'', args=run.args, body=prefix, decorator_list=[])
ns = {'\\''re'\\'': re, '\\''unescape'\\'': unescape, '\\''BoundedCtx'\\'': lambda ctx: ctx,
      '\\''daylib'\\'': SimpleNamespace(versions=lambda ctx: ['\\''v1'\\''], rel=lambda version, name: '\\''day01/'\\'' + version + '\\''/'\\'' + name)}
module = ast.fix_missing_locations(ast.Module(body=selected + [fn], type_ignores=[]))
exec(compile(module, '\\''<masked HG7 text scan>'\\'', '\\''exec'\\''), ns)
class Context:
    def __init__(self, caption='\\'''\\'', html='\\'''\\''):
        self.caption, self.html, self.reads = caption, html, []
    def json(self, path, default):
        self.reads.append(path)
        return {'\\''name_approved'\\'': False, '\\''price_approved'\\'': False, '\\''name_candidates'\\'': []} if path == '\\''05-brand/brand.json'\\'' else {}
    def text(self, path):
        self.reads.append(path)
        if path.endswith('\\''captions.vtt'\\''):
            return '\\''WEBVTT\\n\\n00:00:00.000 --> 00:00:01.000\\nWe start today.\\n'\\''
        if path.endswith('\\''caption-ig.txt'\\''):
            return self.caption
        if path.endswith('\\''index.html'\\''):
            return self.html
        return '\\''We start today.'\\''
for label, ctx in [
    ('\\''unapproved embedded subscription'\\'', Context(caption='\\''29/mo includes all features.'\\'')),
    ('\\''clean pricing iteration'\\'', Context(caption='\\''We tested pricing three times.'\\'')),
    ('\\''unapproved HTML price'\\'', Context(html='\\''<p>Price: 29 dollars</p>'\\''))
]:
    parts, texts = ns['\\''text_parts_only'\\''](ctx)
    print(label, '\\''brand_part='\\'', parts[0][1], '\\''text_part='\\'', parts[1][1], '\\''html_read='\\'', any(p.endswith('\\''index.html'\\'') for p in ctx.reads))
print('\\''Replayed only masked-source text logic; did not execute the full verifier or external tools.'\\'')
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 103ms:
unapproved embedded subscription brand_part= True text_part= True html_read= False
clean pricing iteration brand_part= True text_part= False html_read= False
unapproved HTML price brand_part= True text_part= True html_read= False
Replayed only masked-source text logic; did not execute the full verifier or external tools.

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'shasum -a 256 08-audit/checks/HG7.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
e7cdb6f9943dded0c26b0ad2ddcb8f33f807f48b77e56c665ac347556b203b8d  08-audit/checks/HG7.py

codex
- BLOCK [08-audit/checks/HG7.py:45]: Bare subscription rates require a whole-line match, so `29/mo includes all features.` in an IG caption escapes detection with `price_approved=false`. Fix: Detect subscription price labels within surrounding copy and add regression cases.
- BLOCK [08-audit/checks/HG7.py:42]: `We tested pricing three times.` matches `pricing three`, failing HG7 despite containing no price. Fix: Exclude nonmonetary counts from the pricing branch and test this sentence.
- BLOCK [08-audit/checks/HG7.py:161]: Text scanning covers only Day 1 packs, while media scanning excludes HTML; adding an unapproved visible price to a delivered AEO page leaves HG7 passing. Fix: Scan visible content from every shipped text deliverable under the approval flags.
TOKEN 08-audit/checks/HG7.py@e7cdb6f9943dded0
VERDICT: FINDINGS
hook: Stop
hook: Stop Completed
tokens used
130,455
- BLOCK [08-audit/checks/HG7.py:45]: Bare subscription rates require a whole-line match, so `29/mo includes all features.` in an IG caption escapes detection with `price_approved=false`. Fix: Detect subscription price labels within surrounding copy and add regression cases.
- BLOCK [08-audit/checks/HG7.py:42]: `We tested pricing three times.` matches `pricing three`, failing HG7 despite containing no price. Fix: Exclude nonmonetary counts from the pricing branch and test this sentence.
- BLOCK [08-audit/checks/HG7.py:161]: Text scanning covers only Day 1 packs, while media scanning excludes HTML; adding an unapproved visible price to a delivered AEO page leaves HG7 passing. Fix: Scan visible content from every shipped text deliverable under the approval flags.
TOKEN 08-audit/checks/HG7.py@e7cdb6f9943dded0
VERDICT: FINDINGS

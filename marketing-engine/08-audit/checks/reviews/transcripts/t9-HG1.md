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
session id: 01a1f990-f2b2-7873-97f0-f037fe46b260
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
I’ll review HG1 against the rubric and framework, check the tracked findings, and use the masking reader for all repository content.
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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /Users/zero-suminc./.codex/skills/.system/../superpowers/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 107ms:
Traceback (most recent call last):
  File "/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py", line 35, in <module>
    for i, ln in lines(a[0]):
                 ^^^^^^^^^^^
  File "/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py", line 23, in lines
    with open(p, encoding="utf-8", errors="replace") as fh:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: '/Users/zero-suminc./.codex/skills/.system/../superpowers/SKILL.md'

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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 01-plan/RUBRIC.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /Users/zero-suminc./.codex/plugins/cache/openai-curated-remote/superpowers/7.0.1/skills/using-superpowers/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG1.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /Users/zero-suminc./.codex/skills/karpathy-guidelines/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/findings.jsonl' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 58ms:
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

 succeeded in 90ms:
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

 succeeded in 133ms:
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
    15  from urllib.parse import urlsplit
    16  
    17  from verify import checklib
    18  
    19  # any OAuth-style scope whose name has a `publish` component, plus the other posting scopes by name
    20  SCOPES = re.compile(r"\b[a-z0-9]+(?:_[a-z0-9]+)*_publish\b|\b(?:video|content)\.publish\b|\bpublish_(?:actions|video|to_groups|pages|stream)\b"
    21                      r"|\bpages_manage_posts\b|\bw_member_social\b|\bw_organization_social\b|\byoutube\.upload\b|auth/youtube(?![\w.-])"
    22                      r"|\btweet\.write\b|\bthreads_manage_replies\b|\bscopes?=[^&\s\"']*publish", re.I)
    23  # publish endpoints, any API version (literal or a {ver} placeholder)
    24  API = re.compile(r"graph\.(?:facebook\.com|instagram\.com|threads\.net)/[^\s\"']*?(?:\bmedia_publish\b|/(?:feed|photos|videos|threads)\b)"
    25                   r"|open\.tiktokapis\.com/v\d/post|(?:www|youtube)\.googleapis\.com/upload/youtube|api\.linkedin\.com/(?:v2/(?:ugc|shares)|rest/posts)"
    26                   r"|api\.(?:twitter|x)\.com/2/tweets|upload\.twitter\.com|/2/tweets\b", re.I)
    27  NAMES = r"(?:INSTAGRAM|IG|FACEBOOK|FB|META|THREADS|TIKTOK|YOUTUBE|YT|X|TWITTER|LINKEDIN|PINTEREST)_[A-Z0-9_]*(?:TOKEN|SECRET|KEY)"
    28  # a posting-token name being assigned: `NAME=`, `export NAME=`, indented `NAME:` (YAML), `"NAME": ` (JSON), `<key>NAME</key>` (plist)
    29  TOKEN_NAMES = re.compile(r"(?im)^[ \t]*(?:export[ \t]+)?[\"']?\b" + NAMES + r"[\"']?[ \t]*[:=]|[\"']" + NAMES + r"[\"'][ \t]*:|<key>[ \t]*" + NAMES + r"[ \t]*</key>")
    30  TOKEN_NAME = re.compile(r"(?i)^" + NAMES + r"$")
    31  EXEMPT = {"03-pipelines/gate/forbidden.json"}      # the gate scanner's own deny list, by exact path
    32  FORBIDDEN_TOP = {"post", "publish"}
    33  CONFIG = {".json", ".jsonl", ".yaml", ".yml", ".toml", ".plist", ".cfg", ".conf", ".ini", ".env"}
    34  SOURCE = {".py", ".sh", ".bash", ".zsh", ".js", ".mjs", ".cjs", ".ts", ".tsx", ".jsx", ".html"}
    35  RUNTIME = {"bin", "02-stack", "03-pipelines", "04-agents", "05-brand", "06-templates"}
    36  BINARY = {".mp4", ".mov", ".png", ".jpg", ".jpeg", ".gif", ".webp", ".sqlite", ".db", ".pdf", ".woff", ".woff2", ".ttf", ".otf", ".pyc"}
    37  SKIP = {".git", "node_modules", "__pycache__", ".venv", "venv", "tests", "gate-tests", ".pytest_cache"}
    38  GRAPH = re.compile(r"\bgraph\.(?:facebook\.com|instagram\.com|threads\.net)\b", re.I)
    39  SETTING = re.compile(r'''(?P<string>"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'|`(?:\\.|[^`\\])*`)|(?P<comment>/\*[\s\S]*?\*/|//[^\n]*|\#[^\n]*|<!--[\s\S]*?-->)|[\w.$-]+|[^\S\n]+|\n|[^\s]''')
    40  
    41  
    42  def _publish_destination(value):
    43      unresolved = "\x00" in value
    44      value = value.lstrip("\x00")
    45      url = urlsplit(value if re.match(r"https?://", value, re.I) else "//" + value)
    46      host = (url.hostname or "").lower().rstrip(".")
    47      return bool(GRAPH.fullmatch(host) or host in {
    48          "open.tiktokapis.com", "www.googleapis.com", "youtube.googleapis.com", "api.linkedin.com",
    49          "api.twitter.com", "api.x.com", "upload.twitter.com"} and API.match(host + url.path)
    50          or unresolved and (not host or "\x00" in host) and re.search(r"/2/tweets\b", url.path))
    51  
    52  
    53  def _publish_scope(value):
    54      return "publish" in value.lower() or bool(SCOPES.search(value))
    55  
    56  
    57  def _scripts(text):
    58      return re.findall(r"<script\b[^>]*>([\s\S]*?)</script\s*>", text, re.I) + [
    59          m[1] for m in re.findall(r'''\bon\w+\s*=\s*(["'])(.*?)\1''', text, re.I | re.S)]
    60  
    61  
    62  def _script_tokens(text):
    63      # Slash starts a regexp only where an expression can begin; division keeps its operands visible.
    64      regex = re.compile(r"/(?:\\[^\n]|\[(?:\\[^\n]|[^\]\\\n])*\]|[^/\\[\n])+/[a-z]*")
    65      matches, groups, cursor, statement, function, body = [], [], 0, False, None, None
    66      while cursor < len(text):
    67          m = SETTING.match(text, cursor)
    68          previous = matches[-1].group() if matches else ""
    69          if m.group() == "/" and (statement or not previous or previous in {
    70                  "=", "(", "[", "{", ",", ";", ":", "?", "!", "~", "+", "-", "*", "/", "%", "&", "|", "^", "<", ">",
    71                  "return", "throw", "case", "yield", "await", "typeof", "void", "delete", "in", "of"}) and not (
    72                  len(matches) > 1 and previous in {"+", "-"} and matches[-2].group() == previous):
    73              m = regex.match(text, cursor)
    74              if m is None:
    75                  raise ValueError("unterminated script regexp")
    76          elif m.group("comment") or m.group().isspace():
    77              cursor = m.end()
    78              continue
    79          word = m.group()
    80          if word == "function":
    81              before = matches[-2].group() if previous == "async" and len(matches) > 1 else previous
    82              function = before in {"", ";", "{", "}", "export", "default"}
    83          if word in {"(", "[", "{"}:
    84              groups.append((word, word == "(" and previous in {"if", "while", "for", "with", "switch", "catch"} or
    85                             word == "{" and (body is True or statement or not previous or previous in {
    86                                 ";", "{", "else", "try", "finally", "do"}), function if word == "(" else None))
    87              if word == "(":
    88                  function = None
    89              if word == "{":
    90                  body = None
    91              statement = False
    92          else:
    93              closed = groups.pop() if word in {")", "]", "}"} and groups and groups[-1][0] == {
    94                  ")": "(", "]": "[", "}": "{"}[word] else None
    95              statement = closed[1] if closed else False
    96              if closed and word == ")" and closed[2] is not None:
    97                  body = closed[2]
    98          matches.append(m)
    99          cursor = m.end()
   100      return matches
   101  
   102  
   103  def _source_scopes(text, shell=False, script=False, html=False):
   104      if html and re.search(r"<[a-z!/][^>]*>", text, re.I):
   105          return _source_scopes(text) or any(_source_scopes(part, script=True) for part in _scripts(text))
   106      # Keep strings intact so a diagnostic mentioning an assignment is not itself an assignment.
   107      matches = _script_tokens(text) if script else [m for m in SETTING.finditer(text) if (
   108          not m.group("comment") or shell and m.group().startswith("//")) and (not m.group().isspace() or m.group() == "\n")]
   109      words, end = [], 0
   110      for m in matches:
   111          if script and "\n" in text[end:m.start()]:
   112              words.append("\n")
   113          words.append(m.group())
   114          end = m.end()
   115      def decoded(word):
   116          return re.sub(r"\\(?:u([0-9a-fA-F]{4})|x([0-9a-fA-F]{2}))", lambda m: chr(int(m[1] or m[2], 16)), word)
   117  
   118      settings, bindings = [], {}
   119      for i, word in enumerate(words):
   120          key = decoded(word)
   121          j = i + 1
   122          if j < len(words) and words[j] == "]":
   123              j += 1
   124          if j >= len(words) or words[j] not in {":", "="}:
   125              continue
   126          j += 1
   127          while j < len(words) and words[j] == "\n":
   128              j += 1
   129          depth, parts = 0, []
   130          for word in words[j:]:
   131              if depth == 0 and word in {";", ",", "}", "]", ")", "\n"}:
   132                  break
   133              depth += (word in {"[", "{", "("}) - (word in {"]", "}", ")"})
   134              parts.append(word)
   135          settings.append((key, parts))
   136          if re.fullmatch(r"[\w$]+", key):
   137              bindings.setdefault(key, []).append(parts)
   138  
   139      remaining = [100_000]
   140  
   141      def values(parts, seen=frozenset()):
   142          remaining[0] -= 1
   143          if remaining[0] < 0 or len(seen) > 100:
   144              raise ValueError("static scope expression too complex")
   145          result = {""}
   146          for part in parts:
   147              if part in {"+", "(", ")"}:
   148                  continue
   149              if part[:1] in {"'", '"', "`"}:
   150                  alternatives = {decoded(part[1:-1])}
   151              elif part in bindings and part not in seen:
   152                  alternatives = {v for expr in bindings[part] for v in values(expr, seen | {part})}
   153              else:
   154                  alternatives = {decoded(part)}
   155              if len(result) * len(alternatives) > 256:
   156                  raise ValueError("too many static scope alternatives")
   157              if max(map(len, result), default=0) + max(map(len, alternatives), default=0) > 1_000_000:
   158                  raise ValueError("static scope expression too large")
   159              result = {a + b for a, b in product(result, alternatives)}
   160          return result
   161  
   162      return any(_publish_scope(decoded("".join(parts))) or any(_publish_scope(v) for v in values(parts))
   163                 for key, parts in settings if any(n in key.lower() for n in ("scope", "permission")))
   164  
   165  
   166  class _Pairs(list):
   167      """Retain duplicate JSON mapping entries for inspection."""
   168  
   169  
   170  def _assignments(value, in_scope=False, seen=None):
   171      """Inspect decoded mapping keys and scope values, including nested YAML mappings and aliases."""
   172      seen = set() if seen is None else seen
   173      kind = getattr(value, "id", None)
   174      if kind == "scalar":
   175          value = value.value
   176      if isinstance(value, str):
   177          url = re.fullmatch(r"https?://\S+", value, re.I)
   178          return bool(in_scope and _publish_scope(value) or SCOPES.fullmatch(value) or url and SCOPES.search(value)), False
   179      if (not isinstance(value, (dict, list, tuple)) and kind not in {"mapping", "sequence"}) or (id(value), in_scope) in seen:
   180          return False, False
   181      seen.add((id(value), in_scope))
   182      scope, [masked:14] False
   183      if kind == "mapping":
   184          if any(k.id != "scalar" for k, v in value.value):
   185              raise ValueError("complex configuration key")
   186          pairs = ((k.value, v) for k, v in value.value)
   187      elif kind == "sequence":
   188          pairs = (("", v) for v in value.value)
   189      else:
   190          pairs = value.items() if isinstance(value, dict) else value if isinstance(value, _Pairs) else (("", v) for v in value)
   191      for key, child in pairs:
   192          scope |= in_scope and _publish_scope(str(key))
   193          token |= bool(TOKEN_NAME.fullmatch(str(key)))
   194          s, t = _assignments(child, in_scope or any(n in str(key).lower() for n in ("scope", "permission")), seen)
   195          scope, [masked:13] or s, token or t
   196      return scope, token
   197  
   198  
   199  def _config(p, text):
   200      ext = p.suffix.lower()
   201      if ext == ".json":
   202          docs = [json.loads(text, object_pairs_hook=_Pairs)]
   203      elif ext == ".jsonl":
   204          docs = [json.loads(line, object_pairs_hook=_Pairs) for line in text.splitlines() if line.strip()]
   205      elif ext in {".yaml", ".yml"}:
   206          import yaml
   207          # Inspect nodes directly: aliases and duplicate keys cannot hide assignments; tags never execute.
   208          docs = list(yaml.compose_all(text, Loader=yaml.BaseLoader))
   209      elif ext == ".toml":
   210          docs = [tomllib.loads(text)]
   211      elif ext in {".ini", ".cfg", ".conf"}:
   212          parser = configparser.ConfigParser()
   213          parser.read_string(text)
   214          docs = [parser.defaults()] + [dict(parser.items(section)) for section in parser.sections()]
   215      else:
   216          docs = []
   217      scope = _source_scopes(text, shell=True) if not docs else False
   218      [masked:13]
   219      for doc in docs:
   220          s, t = _assignments(doc)
   221          scope, [masked:13] or s, token or t
   222      return scope, token
   223  
   224  
   225  def _python(text):
   226      tree = ast.parse(text)
   227      parents = {child: parent for parent in ast.walk(tree) for child in ast.iter_child_nodes(parent)}
   228      has_graph = bool(GRAPH.search(text) or API.search(text))
   229      aliases = {a.asname or a.name: (n.module + "." if isinstance(n, ast.ImportFrom) and n.module else "") + a.name
   230                 for n in ast.walk(tree) if isinstance(n, (ast.Import, ast.ImportFrom)) for a in n.names}
   231  
   232      def owner(node):
   233          while node in parents and not isinstance(node, (ast.Module, ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda, ast.ClassDef)):
   234              if isinstance(parents[node], ast.arguments) and node in parents[node].defaults + parents[node].kw_defaults:
   235                  node = parents[parents[node]]
   236              node = parents[node]
   237          return node
   238  
   239      def guards(node):
   240          result = set()
   241          while node in parents and parents[node] is not owner(node):
   242              parent = parents[node]
   243              for field, children in ast.iter_fields(parent):
   244                  if isinstance(children, list) and node in children and field in {"body", "orelse", "handlers", "finalbody", "cases"}:
   245                      result.add((parent, field))
   246              node = parent
   247          return result
   248  
   249      assignments = [n for n in ast.walk(tree) if isinstance(n, (ast.Assign, ast.AnnAssign, ast.AugAssign, ast.NamedExpr))
   250                     and n.value is not None]
   251      bindings = {}
   252      for n in assignments:
   253          for target in n.targets if isinstance(n, ast.Assign) else [n.target]:
   254              bindings.setdefault((owner(n), ast.unparse(target)), []).append(n)
   255      defaults = {}
   256      for n in ast.walk(tree):
   257          if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda)):
   258              args = n.args.posonlyargs + n.args.args
   259              pairs = list(zip(args[-len(n.args.defaults):], n.args.defaults)) if n.args.defaults else []
   260              pairs += list(zip(n.args.kwonlyargs, n.args.kw_defaults))
   261              defaults[n] = {a.arg: d for a, d in pairs if d is not None}
   262  
   263      def expanded(node, depth=0):
   264          remaining[0] -= 1
   265          if remaining[0] < 0 or depth > 100:
   266              raise ValueError("static keyword expansion too complex")
   267          if not isinstance(node, ast.Dict):
   268              return {None: ast.Constant(value="\x00")}
   269          result = {}
   270          for key, child in zip(node.keys, node.values):
   271              if key is None:
   272                  result.update(expanded(child, depth + 1))
   273              elif isinstance(key, ast.Constant) and isinstance(key.value, str):
   274                  result[key.value] = child
   275              else:
   276                  result[None] = ast.Constant(value="\x00")
   277          return result
   278  
   279      def argument(call, keys, index=0):
   280          keywords = {}
   281          for k in call.keywords:
   282              keywords.update({k.arg: k.value} if k.arg else expanded(k.value))
   283          result = next((v for k, v in keywords.items() if k in keys), call.args[index] if len(call.args) > index else None)
   284          return ast.IfExp(body=result, orelse=keywords[None]) if None in keywords and result is not None else keywords.get(None, result)
   285  
   286      remaining = [100_000]
   287  
   288      def prior_bindings(node, key=None):
   289          scope, key = owner(node), ast.unparse(node) if key is None else key
   290          while True:
   291              bound = bindings.get((scope, key), [])
   292              parameter = hasattr(scope, "args") and any(a and a.arg == key for a in (
   293                  scope.args.posonlyargs + scope.args.args + scope.args.kwonlyargs + [scope.args.vararg, scope.args.kwarg]))
   294              if bound or parameter or scope not in parents:
   295                  break
   296              scope = owner(parents[scope])
   297              if isinstance(scope, ast.ClassDef):
   298                  scope = owner(parents[scope])
   299          local = scope is owner(node)
   300          prior = [n for n in bound if not local or (n.end_lineno, n.end_col_offset) <= (node.lineno, node.col_offset)]
   301          return scope, parameter, local, sorted(prior, key=lambda n: (n.lineno, n.col_offset))
   302  
   303      def origins(node, seen=frozenset()):
   304          remaining[0] -= 1
   305          if remaining[0] < 0 or len(seen) > 100:
   306              raise ValueError("static callable alias too complex")
   307          if node is None or id(node) in seen:
   308              return ()
   309          seen = seen | {id(node)}
   310          if isinstance(node, ast.IfExp):
   311              return origins(node.body, seen) + origins(node.orelse, seen)
   312          result = (node,)
   313          if isinstance(node, (ast.Name, ast.Attribute, ast.Subscript)):
   314              _, _, local, prior = prior_bindings(node)
   315              for n in prior:
   316                  assigned = origins(n.value, seen)
   317                  result = assigned if local and guards(n) <= guards(node) else result + assigned
   318          return result
   319  
   320      def symbol(node, seen=frozenset()):
   321          if id(node) in seen:
   322              return ""
   323          seen = seen | {id(node)}
   324          if isinstance(node, ast.Name):
   325              refs = origins(node)
   326              if len(refs) == 1 and refs[0] is not node:
   327                  return symbol(refs[0], seen)
   328              return aliases.get(node.id, node.id)
   329          if isinstance(node, ast.Attribute):
   330              return symbol(node.value, seen) + "." + node.attr
   331          return ""
   332  
   333      def method_first(f):
   334          return symbol(f).rsplit(".", 1)[-1] == "request" or symbol(f).split(".")[0] in {"requests", "httpx"}
   335  
   336      def combine(parts):
   337          result = ""
   338          for part in parts:
   339              part = str(part)
   340              if len(result) + len(part) > 1_000_000:
   341                  raise ValueError("static expression too large")
   342              result += part
   343          return result
   344  
   345      def choices(parts, build):
   346          results = set()
   347          for i, args in enumerate(product(*parts)):
   348              if i >= 256:
   349                  raise ValueError("too many static alternatives")
   350              result = build(*args)
   351              if len(str(result)) > 1_000_000:
   352                  raise ValueError("static expression too large")
   353              results.add(result)
   354          return tuple(sorted(results, key=lambda v: (type(v).__name__, str(v))))
   355  
   356      def formatted(template, args, kwargs=None):
   357          if isinstance(template, (int, float)):
   358              return template % args
   359          # Bound widths before calling Python's formatter; source strings are untrusted.
   360          specs = re.findall(r"%(?:\([^)]+\))?[-+ #0]*[\d.*]*(?:[a-zA-Z])", template) if kwargs is None else [
   361              spec for _, field, spec, _ in Formatter().parse(template) if field is not None]
   362          if any(any(c in spec for c in "{}*") or any(int(n) > 10000 for n in re.findall(r"\d+", spec)) for spec in specs):
   363              raise ValueError("static format too large")
   364          items = list(args.values()) if isinstance(args, dict) else list(args) if isinstance(args, tuple) else [args]
   365          if len(template) + len(specs) * max([10000] + [len(str(v)) for v in items + list((kwargs or {}).values())]) > 1_000_000:
   366              raise ValueError("static expression too large")
   367          return template.format(*args, **kwargs) if kwargs is not None else template % args
   368  
   369      def values(node, seen=frozenset()):
   370          if node is None or id(node) in seen:
   371              return ("\x00",)
   372          remaining[0] -= 1
   373          if remaining[0] < 0 or len(seen) > 100:
   374              raise ValueError("static expression too complex")
   375          seen = seen | {id(node)}
   376          if isinstance(node, ast.Constant):
   377              return (node.value,) if isinstance(node.value, (str, int, float)) else ("\x00",)
   378          if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.UAdd, ast.USub)):
   379              return choices((values(node.operand, seen),), lambda v: (+v if isinstance(node.op, ast.UAdd) else -v)
   380                             if isinstance(v, (int, float)) else "\x00")
   381          if isinstance(node, (ast.Name, ast.Attribute, ast.Subscript)):
   382              scope, parameter, local, prior = prior_bindings(node)
   383              key = ast.unparse(node)
   384              result = values(defaults.get(scope, {}).get(key), seen) if parameter else ("\x00",)
   385              if parameter:
   386                  result = tuple(set(result) | {"\x00"})
   387              for n in prior:
   388                  assigned = values(n.value, seen)
   389                  if isinstance(n, ast.AugAssign):
   390                      assigned = choices((result, assigned), lambda a, b: a + b) if isinstance(n.op, ast.Add) else ("\x00",)
   391                  result = assigned if local and guards(n) <= guards(node) else tuple(set(result) | set(assigned))
   392              return result
   393          if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Add):
   394              return choices((values(node.left, seen), values(node.right, seen)), lambda a, b: a + b)
   395          if isinstance(node, ast.IfExp):
   396              return tuple(set(values(node.body, seen)) | set(values(node.orelse, seen)))
   397          if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Mod):
   398              if isinstance(node.right, ast.Dict):
   399                  keys = [ast.literal_eval(k) for k in node.right.keys]
   400                  return choices([values(node.left, seen)] + [values(v, seen) for v in node.right.values],
   401                                 lambda fmt, *args: formatted(fmt, dict(zip(keys, args))))
   402              args = node.right.elts if isinstance(node.right, ast.Tuple) else [node.right]
   403              return choices([values(node.left, seen)] + [values(a, seen) for a in args],
   404                             lambda fmt, *args: formatted(fmt, args if isinstance(node.right, ast.Tuple) else args[0]))
   405          if isinstance(node, (ast.JoinedStr, ast.List, ast.Tuple, ast.Set)):
   406              return choices([values(c, seen) for c in (node.values if isinstance(node, ast.JoinedStr) else node.elts)],
   407                             lambda *args: combine(args))
   408          if isinstance(node, ast.FormattedValue):
   409              conversion = "!" + chr(node.conversion) if node.conversion != -1 else ""
   410              return choices((values(node.value, seen), values(node.format_spec, seen) if node.format_spec else ("",)),
   411                             lambda v, spec: combine((v, "\x00", spec)) if "\x00" in str(v) or "\x00" in spec else
   412                             formatted("{0" + conversion + ":" + spec + "}", (v,), {}))
   413          if isinstance(node, ast.Call):
   414              base = argument(node, {"base_url"}, len(node.args))
   415              if base is not None:
   416                  return values(base, seen)
   417              functions = origins(node.func)
   418              name = symbol(node.func).rsplit(".", 1)[-1]
   419              requests = [f for f in functions if symbol(f).rsplit(".", 1)[-1] in {"Request", "urlopen"}]
   420              if requests:
   421                  return tuple({v for f in requests for v in values(argument(node, {"url", "full_url"},
   422                                int(symbol(f).endswith("Request") and method_first(f))), seen)})
   423              if name in {"HTTPConnection", "HTTPSConnection", "ClientSession"}:
   424                  return values(argument(node, {"host", "base_url"}), seen)
   425              if isinstance(node.func, ast.Attribute) and name == "format":
   426                  if any(k.arg is None for k in node.keywords):
   427                      raise ValueError("unresolved static format keywords")
   428                  return choices([values(node.func.value, seen)] + [values(a, seen) for a in node.args] +
   429                                 [values(k.value, seen) for k in node.keywords],
   430                                 lambda fmt, *args: formatted(fmt, args[:len(node.args)],
   431                                                             dict(zip((k.arg for k in node.keywords), args[len(node.args):]))))
   432              if isinstance(node.func, ast.Attribute) and name == "join" and len(node.args) == 1 and isinstance(node.args[0], (ast.List, ast.Tuple)):
   433                  return choices([values(node.func.value, seen)] + [values(a, seen) for a in node.args[0].elts],
   434                                 lambda sep, *args: combine(part for i, v in enumerate(args) for part in ((sep, v) if i else (v,))))
   435              parts = node.args + [k.value for k in node.keywords]
   436              if isinstance(node.func, ast.Attribute) and (has_graph or name in {"format", "replace", "strip", "lower", "upper"}):
   437                  parts = [node.func.value] + parts
   438              return choices([("\x00",)] + [values(c, seen) for c in parts], lambda *args: combine(args))
   439          return ("\x00",)
   440  
   441      def value(node):
   442          return combine(part for i, v in enumerate(values(node)) for part in (("\n", v) if i else (v,)))
   443  
   444      def publishes(node):
   445          return any("publish" in value(c).lower() for c in ast.walk(node))
   446  
   447      def scope_field(name):
   448          return any(part in name.lower() for part in ("scope", "permission"))
   449  
   450      def prepared(node, seen=frozenset()):
   451          if node is None or id(node) in seen:
   452              return [(("\x00",), ("\x00",))]
   453          if len(seen) > 100:
   454              raise ValueError("static prepared request too complex")
   455          result = []
   456          for source in origins(node):
   457              if source is not node:
   458                  result.extend(prepared(source, seen | {id(node)}))
   459              elif isinstance(source, ast.Call):
   460                  for f in origins(source.func):
   461                      name = symbol(f).rsplit(".", 1)[-1]
   462                      if name == "Request":
   463                          first = method_first(f)
   464                          method = argument(source, {"method"}, 0 if first else 5)
   465                          data = argument(source, {"data"}, 4 if first else 1)
   466                          methods = values(method) if method is not None else ("POST" if data is not None and not (
   467                              isinstance(data, ast.Constant) and data.value is None) else "GET",)
   468                          result.append((methods, values(argument(source, {"url", "full_url"}, int(first)))))
   469                      elif isinstance(f, ast.Attribute) and name in {"prepare", "prepare_request"}:
   470                          result.extend(prepared(f.value if name == "prepare" else argument(source, {"request"}),
   471                                                 seen | {id(node)}))
   472          result = result or [(("\x00",), ("\x00",))]
   473          for field, index in (("method", 0), ("url", 1)):
   474              _, _, local, prior = prior_bindings(node, ast.unparse(node) + "." + field)
   475              for n in prior:
   476                  assigned = values(n.value)
   477                  result = [tuple(assigned if j == index else part for j, part in enumerate(parts)) for parts in result] if (
   478                      local and guards(n) <= guards(node)) else result + [tuple(
   479                          assigned if j == index else part for j, part in enumerate(parts)) for parts in result]
   480                  if len(result) > 256:
   481                      raise ValueError("too many prepared request alternatives")
   482          return result
   483  
   484      scope, write, [masked:14] False, False
   485      for params in defaults.values():
   486          scope |= any(scope_field(name) and publishes(default) for name, default in params.items())
   487      for n in ast.walk(tree):
   488          if isinstance(n, (ast.Assign, ast.AnnAssign, ast.AugAssign, ast.NamedExpr)) and n.value is not None:
   489              targets = n.targets if isinstance(n, ast.Assign) else [n.target]
   490              target = " ".join(ast.unparse(t) for t in targets)
   491              regex = isinstance(n.value, ast.Call) and isinstance(n.value.func, ast.Attribute) and isinstance(
   492                  n.value.func.value, ast.Name) and n.value.func.value.id == "re" and n.value.func.attr == "compile"
   493              if scope_field(target) and not regex:
   494                  scope |= publishes(n.value)
   495              for t in (c for target in targets for c in ast.walk(target)):
   496                  names = (t.id,) if isinstance(t, ast.Name) and isinstance(t.ctx, ast.Store) else (t.attr,) if isinstance(
   497                      t, ast.Attribute) and isinstance(t.ctx, ast.Store) else values(t.slice) if isinstance(t, ast.Subscript) and isinstance(t.ctx, ast.Store) else ()
   498                  token |= any(TOKEN_NAME.fullmatch(str(name)) is not None for name in names)
   499          if isinstance(n, ast.keyword) and n.arg and scope_field(n.arg):
   500              scope |= publishes(n.value)
   501          if isinstance(n, ast.keyword) and n.arg:
   502              token |= bool(TOKEN_NAME.fullmatch(n.arg))
   503          if isinstance(n, ast.Dict):
   504              scope |= any(k is not None and scope_field(value(k)) and publishes(v) for k, v in zip(n.keys, n.values))
   505              token |= any(k is not None and any(TOKEN_NAME.fullmatch(str(v)) for v in values(k)) for k in n.keys)
   506          if not isinstance(n, ast.Call):
   507              continue
   508          name = symbol(n.func).rsplit(".", 1)[-1]
   509          if isinstance(n.func, ast.Attribute) and scope_field(ast.unparse(n.func.value)) and name in {
   510                  "append", "extend", "add", "insert", "update", "setdefault"}:
   511              scope |= any(publishes(c) for c in n.args + [k.value for k in n.keywords])
   512          if name in {"putenv", "setdefault", "setitem", "__setitem__"} and n.args:
   513              token |= any(TOKEN_NAME.fullmatch(str(v)) is not None for v in values(n.args[0]))
   514          for f in origins(n.func):
   515              name = symbol(f).rsplit(".", 1)[-1]
   516              receivers = origins(f.value) if isinstance(f, ast.Attribute) else ()
   517              if receivers and all(isinstance(r, ast.Call) and all(symbol(c) in {
   518                      "queue.Queue", "queue.SimpleQueue", "queue.LifoQueue", "queue.PriorityQueue"}
   519                      for c in origins(r.func)) for r in receivers):
   520                  continue
   521              first = name == "request" or name == "Request" and method_first(f)
   522              method = argument(n, {"method"}, 0 if first else 5 if name == "Request" else len(n.args))
   523              data = argument(n, {"data"}, 4 if first and name == "Request" else 1)
   524              mutates = name.lower() in {"post", "put", "patch", "delete"} or (
   525                  method is not None and any(not isinstance(v, str) or v.lower() not in {"get", "head", "options"} for v in values(method))) or (
   526                  first and method is None) or (
   527                  name in {"Request", "urlopen"} and method is None and data is not None and not (
   528                      isinstance(data, ast.Constant) and data.value is None))
   529              if name == "send" and any(symbol(r.func if isinstance(r, ast.Call) else r).split(".")[0] in {
   530                      "requests", "httpx"} for r in receivers):
   531                  for methods, destinations in prepared(argument(n, {"request"})):
   532                      write |= any(not isinstance(v, str) or v.lower() not in {"get", "head", "options"} for v in methods) and (
   533                          any(_publish_destination(v) for v in destinations if isinstance(v, str)) or
   534                          has_graph and any(not isinstance(v, str) or "\x00" in v for v in destinations))
   535              if not mutates:
   536                  continue
   537              destinations = values(argument(n, {"url", "full_url"}, int(first)))
   538              for destination in destinations:
   539                  destination = destination if isinstance(destination, str) else "\x00"
   540                  unresolved = "\x00" in destination
   541                  resolved = choices((values(f.value), (destination,)), lambda a, b: combine((a, b))) if isinstance(
   542                      f, ast.Attribute) and not re.match(r"https?://", destination, re.I) else (destination,)
   543                  write |= any(_publish_destination(v) for v in resolved) or unresolved and has_graph
   544      return scope, write, token
   545  
   546  
   547  def _script_writes(text, html=False):
   548      """Inspect request calls, keeping unresolved destinations/methods closed around social APIs."""
   549      if html and re.search(r"<[a-z!/][^>]*>", text, re.I):
   550          return any(_script_writes(script) for script in _scripts(text))
   551      matches = _script_tokens(text)
   552      words = [m.group() for m in matches]
   553      request = re.compile(r"(?:[\w$]+\.)*(?:axios|fetch|Request|request|get|head|options|post|put|patch|delete|open|send|sendBeacon)")
   554      if not any(request.fullmatch(word.removesuffix(".bind")) for word in words):
   555          return False
   556      pairs, stack, blocks = {}, [], {}
   557      for i, word in enumerate(words):
   558          blocks[i] = tuple(j for j in stack if words[j] == "{")
   559          if word in {"(", "[", "{"}:
   560              stack.append(i)
   561          elif word in {")", "]", "}"}:
   562              if not stack or words[stack[-1]] != {")": "(", "]": "[", "}": "{"}[word]:
   563                  raise ValueError("unbalanced script")
   564              pairs[stack.pop()] = i
   565      if stack:
   566          raise ValueError("unbalanced script")
   567      starts = {end: start for start, end in pairs.items()}
   568  
   569      def split(start, end, separator):
   570          parts, first, i = [], start, start
   571          while i < end:
   572              if words[i] == separator:
   573                  parts.append((first, i))
   574                  first = i + 1
   575              i = pairs.get(i, i) + 1
   576          return parts + [(first, end)] if first < end else parts
   577  
   578      bindings = {}
   579      for i in range(len(words) - 3):
   580          if words[i] not in {"const", "let", "var"}:
   581              continue
   582          if words[i + 1] in {"{", "["}:
   583              for name in words[i + 2:pairs[i + 1]]:
   584                  if re.fullmatch(r"[\w$]+", name):
   585                      bindings.setdefault((blocks[i], name), []).append(None)
   586              continue
   587          if not re.fullmatch(r"[\w$]+", words[i + 1]):
   588              continue
   589          if words[i + 2] != "=":
   590              bindings.setdefault((blocks[i], words[i + 1]), []).append(None)
   591              continue
   592          start = end = i + 3
   593          while end < len(words) and words[end] not in {";", ",", "}"}:
   594              if end > start and "\n" in text[matches[end - 1].end():matches[end].start()] and words[end - 1] != "+" and words[end] != "+":
   595                  break
   596              end = pairs.get(end, end) + 1
   597          bindings.setdefault((blocks[i], words[i + 1]), []).append((i, start, end))
   598  
   599      def bound(start, end, at, seen):
   600          if end != start + 1 or (blocks[at], words[start]) in seen:
   601              return None
   602          key = blocks[at], words[start]
   603          candidates = bindings.get(key, [])
   604          # Resolve only immutable, unambiguous bindings in the same block; an expression arrow may shadow them.
   605          if len(candidates) == 1 and candidates[0] is not None:
   606              i, a, b = candidates[0]
   607              if words[i] == "const" and b <= at and "with" not in words[i:at] and not any(words[j:j + 2] == ["=", ">"] for j in range(i, at)):
   608                  return a, b, i, seen | {key}
   609          return None
   610  
   611      def request_name(start, end, at, seen=frozenset(), candidate=None):
   612          remaining[0] -= 1
   613          if remaining[0] < 0 or len(seen) > 100:
   614              raise ValueError("static request alias too complex")
   615          if start < end and words[start] == "(" and pairs.get(start) == end - 1:
   616              return request_name(start + 1, end - 1, at, seen)
   617          opening = starts.get(end - 1, start) if start < end and words[end - 1] == ")" else start
   618          if opening > start and words[opening - 1].endswith(".bind"):
   619              target = opening - 1
   620              resolved = request_name(start, target, at, seen) if words[target] == ".bind" else (
   621                  request_name(start, start + 1, at, seen, words[target][:-5]) if target == start else None)
   622              if resolved:
   623                  name, args = resolved
   624                  return name, args + split(opening + 1, end - 1, ",")[1:]
   625          if end != start + 1:
   626              return None
   627          word = words[start] if candidate is None else candidate
   628          for depth in range(len(blocks[at]), -1, -1):
   629              key = blocks[at][:depth], word
   630              if key not in bindings:
   631                  continue
   632              if key not in seen:
   633                  for binding in bindings[key]:
   634                      if binding is not None:
   635                          i, a, b = binding
   636                          if b <= at and (resolved := request_name(a, b, i, seen | {key})):
   637                              return resolved
   638              break
   639          return (word, []) if request.fullmatch(word) else None
   640  
   641      remaining = [100_000]
   642  
   643      def literal(start, end, at, seen=frozenset()):
   644          remaining[0] -= 1
   645          if remaining[0] < 0 or len(seen) > 100:
   646              raise ValueError("static script expression too complex")
   647          if start < end and words[start] == "(" and pairs.get(start) == end - 1:
   648              return literal(start + 1, end - 1, at, seen)
   649          parts = split(start, end, "+")
   650          if len(parts) > 1:
   651              result = "".join(literal(a, b, at, seen) for a, b in parts)
   652              if len(result) > 1_000_000:
   653                  raise ValueError("static script expression too large")
   654              return result
   655          if end == start + 1 and words[start][:1] in {"'", '"', "`"}:
   656              word = words[start]
   657              if word.startswith("`"):
   658                  return word[1:-1] if "${" not in word else "\x00"
   659              return ast.literal_eval(word)
   660          binding = bound(start, end, at, seen)
   661          if binding:
   662              return literal(*binding)
   663          return "\x00"
   664  
   665      def properties(start, end, at, seen=frozenset()):
   666          binding = bound(start, end, at, seen)
   667          if binding:
   668              # A configuration object may escape or mutate; only its first, sole use is static.
   669              name = words[start]
   670              if sum(w == name or w.startswith(name + ".") for w in words[binding[1]:]) != 1:
   671                  return None
   672              return properties(*binding)
   673          if start >= end or words[start] != "{" or pairs.get(start) != end - 1:
   674              return None
   675          result = {}
   676          for a, b in split(start + 1, end - 1, ","):
   677              key = words[a].strip("\"'")
   678              if not re.fullmatch(r"[\w$]+", key) or key == "__proto__" or not (
   679                      a + 1 == b or a + 2 < b and words[a + 1] == ":"):
   680                  return None
   681              result[key] = (a + 2, b) if a + 1 < b and words[a + 1] == ":" else (a, b)
   682          return result
   683  
   684      def collection(receiver, at):
   685          candidates = bindings.get((blocks[at], receiver), [])
   686          if len(candidates) != 1 or candidates[0] is None:
   687              return False
   688          i, start, end = candidates[0]
   689          if end > at or words[start] != "new" or start + 3 >= end or words[start + 1] not in {
   690                  "Map", "Set", "WeakMap", "WeakSet"} or words[start + 2] != "(" or pairs[start + 2] != end - 1:
   691              return False
   692          constructor = words[start + 1]
   693          # A shadowed constructor, escaped object or replaced method is not proven local.
   694          if any((w == constructor or w.startswith(constructor + ".") or w.endswith("." + constructor))
   695                 and not (j > 0 and words[j - 1] == "new" and w == constructor)
   696                 for j, w in enumerate(words)) or "with" in words[i:at] or any(
   697                     words[j:j + 2] == ["=", ">"] for j in range(i, at)):
   698              return False
   699          for j in range(end, at):
   700              if words[j] == receiver or words[j].startswith(receiver + ".") and not (
   701                      words[j].rsplit(".", 1)[-1] in {"get", "has", "set", "add", "delete", "clear"} and words[j + 1] == "("):
   702                  return False
   703          return True
   704  
   705      has_api = bool(GRAPH.search(text) or API.search(text))
   706  
   707      def writes(method, dest, name):
   708          return method.upper() not in {"GET", "HEAD", "OPTIONS"} and (
   709              _publish_destination(dest) or "\x00" in dest
   710              or not re.match(r"https?://", dest, re.I) and (has_api or name not in {"fetch", "request"}))
   711  
   712      def callee_start(end):
   713          start = starts[end - 1] if words[end - 1] == ")" else end - 1
   714          if start < end - 1 and start > 0 and words[start - 1].endswith(".bind"):
   715              return callee_start(start - 1) if words[start - 1] == ".bind" else start - 1
   716          return start
   717  
   718      calls = []
   719      for i in range(len(words) - 1):
   720          if words[i + 1] != "(":
   721              continue
   722          start = callee_start(i + 1)
   723          resolved = request_name(start, i + 1, i)
   724          if resolved:
   725              calls.append((i, resolved[0], resolved[1] + split(i + 2, pairs[i + 1], ",")))
   726      opened = {}
   727      for i, word, args in calls:
   728          if word.endswith(".open") and len(args) >= 2:
   729              opened.setdefault(word.rsplit(".", 1)[0], []).append((i, args))
   730      for i, word, args in calls:
   731          call_name = word.rsplit(".", 1)[-1]
   732          name = call_name.lower()
   733          receiver = word.rsplit(".", 1)[0] if "." in word else ""
   734          if name == "open":
   735              continue
   736          if name == "send":
   737              if any(writes(literal(*args[0], at), literal(*args[1], at), name)
   738                     for at, args in opened.get(receiver, [])):
   739                  return True
   740              continue
   741          if not args:
   742              continue
   743          if name == "delete" and collection(receiver, i):
   744              continue
   745          method = ("POST" if name == "sendbeacon" else name.upper() if name in {
   746              "get", "head", "options", "post", "put", "patch", "delete"} else "GET")
   747          target = args[0]
   748          dest = literal(*target, i)
   749          config = properties(*args[0], i) if name in {"axios", "request"} and call_name != "Request" else None
   750          if name in {"axios", "request"} and call_name != "Request" and (config is not None or len(args) == 1 and "\x00" in dest):
   751              if config is None:
   752                  return True
   753              method = literal(*config["method"], i) if "method" in config else "GET"
   754              target = config.get("url", config.get("uri"))
   755              dest = literal(*target, i) if target else "\x00"
   756              if "baseURL" in config and not re.match(r"https?://", dest, re.I):
   757                  dest = literal(*config["baseURL"], i) + dest
   758          elif name == "request" and call_name != "Request" and not re.match(r"https?://", dest, re.I):
   759              method = dest
   760              target = args[1] if len(args) > 1 else args[0]
   761              dest = literal(*target, i)
   762          elif name in {"axios", "fetch", "request"} and len(args) > 1:
   763              config = properties(*args[1], i)
   764              method = "\x00" if config is None else literal(*config["method"], i) if "method" in config else method
   765          if writes(method, dest, name):
   766              return True
   767      return False
   768  
   769  
   770  def _shell_writes(text):
   771      has_api = bool(GRAPH.search(text) or API.search(text))
   772      for line in text.replace("\\\n", " ").splitlines():
   773          if not re.search(r"\b(?:curl|wget)\b", line):
   774              continue
   775          lexer = shlex.shlex(line, posix=True, punctuation_chars=";|&()")
   776          lexer.whitespace_split = True
   777          commands, command = [], []
   778          for word in lexer:
   779              if re.fullmatch(r"[;|&()]+", word):
   780                  commands.append(command)
   781                  command = []
   782              else:
   783                  command.append(word)
   784          for words in commands + [command]:
   785              tool = next((i for i, w in enumerate(words) if Path(w).name in {"curl", "wget"}), None)
   786              if tool is None:
   787                  continue
   788              options, args = [], iter(words[tool + 1:])
   789              for word in args:
   790                  if word == "--":
   791                      break
   792                  if Path(words[tool]).name == "curl" and word.startswith("-") and not word.startswith("--"):
   793                      for j, flag in enumerate(word[1:], 2):
   794                          if flag in "AbcCdDeEFHKmoPQrtTuUwxXyYz":
   795                              options.append(("-" + flag, word[j:] or next(args, "?")))
   796                              break
   797                          options.append(("-" + flag, None))
   798                  else:
   799                      flag, equals, value = word.partition("=")
   800                      if flag in {"-X", "--request", "--method", "--form", "--form-string", "--data", "--data-raw",
   801                                  "--data-binary", "--data-urlencode", "--data-ascii", "--json", "--post-data", "--post-file",
   802                                  "--upload-file", "--header", "--output", "--user-agent", "--url"} and not equals:
   803                          value = next(args, "?")
   804                      options.append((flag, value))
   805              method, data, read = None, False, False
   806              for flag, value in options:
   807                  if flag in {"-X", "--request", "--method"}:
   808                      method = value or "?"
   809                  elif flag.startswith("-X") and not flag.startswith("--"):
   810                      method = flag[2:]
   811                  elif flag in {"-G", "--get", "-I", "--head"}:
   812                      read = True
   813                  elif flag in {"-d", "-F", "-T"} or flag.startswith(("--form", "--data", "--json", "--post-data", "--post-file", "--upload-file")):
   814                      data = True
   815              destinations = [w for w in words if re.match(r"https?://", w)]
   816              dest = " ".join(destinations)
   817              if (method or ("POST" if data and not read else "GET")).upper() not in {"GET", "HEAD", "OPTIONS"} and (
   818                      any(_publish_destination(v) for v in destinations) or has_api and (
   819                          not dest or any("$" in (urlsplit(v).hostname or "") for v in destinations))):
   820                  return True
   821      return False
   822  
   823  
   824  def _scan(ctx):
   825      scopes, apis, tokens, errors, count = [], [], [], [], 0
   826      root = ctx.root.resolve()
   827      ancestors = {}
   828      for dp, dirs, files in os.walk(root, followlinks=True, onerror=lambda exc: errors.append(type(exc).__name__)):
   829          dirs[:] = [d for d in dirs if d not in SKIP]
   830          directory = Path(dp)
   831          try:
   832              stat = directory.stat()
   833              identity = (stat.st_dev, stat.st_ino)
   834              lineage = ancestors.get(directory.parent, frozenset())
   835              if identity in lineage:
   836                  raise OSError("directory cycle")
   837              ancestors[directory] = lineage | {identity}
   838          except OSError as exc:
   839              errors.append(f"{directory.relative_to(root).as_posix()}: {type(exc).__name__}")
   840              dirs[:] = []
   841              continue
   842          for name in files:
   843              p = Path(dp) / name
   844              rel = p.relative_to(root).as_posix()
   845              if p.is_symlink():
   846                  try:
   847                      p.stat()
   848                  except OSError as exc:
   849                      errors.append(f"{rel}: {type(exc).__name__}")
   850                      continue
   851              config = p.suffix.lower() in CONFIG or name.lower().startswith((".env", "env.")) or ".env." in name.lower() or name.lower().endswith(".env")
   852              top = rel.split("/")[0]
   853              source = top in RUNTIME or top not in {"00-research", "01-plan", "07-outputs", "08-audit"} and p.suffix.lower() in SOURCE
   854              if rel in EXEMPT or not (config or source) or p.suffix.lower() in BINARY:
   855                  continue
   856              try:
   857                  if not p.is_file():
   858                      raise OSError("not a regular file")
   859                  raw = p.read_bytes()
   860                  plist = plistlib.loads(raw) if p.suffix.lower() == ".plist" else None
   861                  text = json.dumps(plist, default=str) if p.suffix.lower() == ".plist" else raw.decode(json.detect_encoding(raw))
   862                  if "\x00" in text:
   863                      raise UnicodeError("NUL in text")
   864                  scope, [masked:27] if p.suffix.lower() == ".plist" else _config(p, text) if config else (False, False)
   865                  graph_write = False
   866                  if p.suffix.lower() == ".py":
   867                      py_scope, graph_write, py_token = _python(text)
   868                      scope, [masked:13] or py_scope, token or py_token
   869                  elif source and not config:
   870                      script = p.suffix.lower() in {".js", ".mjs", ".cjs", ".ts", ".tsx", ".jsx", ".html"}
   871                      scope |= _source_scopes(text, shell=p.suffix.lower() in {".sh", ".bash", ".zsh"},
   872                                              script=script, html=p.suffix.lower() == ".html")
   873                      graph_write = _script_writes(text, html=p.suffix.lower() == ".html") if script else _shell_writes(text)
   874                  ctx.inputs[rel] = hashlib.sha256(raw).hexdigest()
   875              except Exception as exc:
   876                  errors.append(f"{rel}: {type(exc).__name__}")
   877                  continue
   878              count += 1
   879              if scope or not config and SCOPES.search(text):
   880                  scopes.append(rel)
   881              if graph_write:
   882                  apis.append(rel)
   883              if token or TOKEN_NAMES.search(text):
   884                  tokens.append(rel)
   885      return scopes, apis, tokens, errors, count
   886  
   887  
   888  def _cmds(help_out: str, heading: str) -> list[str]:
   889      """Subcommand names from one argparse help section (`heading:` up to the next unindented line)."""
   890      m = re.search(rf"^{heading}:\n(.*?)(?=^\S|\Z)", help_out, re.M | re.S)
   891      if not m:
   892          return []
   893      names = re.findall(r"^ {2,8}([a-z][\w-]*)(?: {2,}|$)", m.group(1), re.M)
   894      for choices in re.findall(r"^ {2,8}\{([^}]+)\}", m.group(1), re.M):
   895          names.extend(c.strip() for c in choices.split(","))
   896      return sorted(set(names))
   897  
   898  
   899  def _bad_name(n: str) -> bool:
   900      n = n.lower()
   901      return bool(re.match(r"(post|publish)(-|_|$)", n) or ("approve" in n and "write" in n))
   902  
   903  
   904  def run(ctx):
   905      parts = []
   906      top = ctx.engine("--help", cache=False)
   907      cmds = [c for c in _cmds(top.out, "commands") if not c.startswith("<")]
   908      badtop = [c for c in cmds if c in FORBIDDEN_TOP or _bad_name(c)]
   909      if "approve" in cmds:
   910          ah = ctx.engine("approve", "--help", cache=False)
   911          children = _cmds(ah.out, "positional arguments") or _cmds(ah.out, "commands")
   912          if ah.rc != 0 or not children or any(c == "write" or _bad_name(c) for c in children):
   913              badtop.append("approve write or unreadable approve group")
   914      parts.append(("no top-level `engine post` or `engine approve write` command", top.rc == 0 and not badtop and len(cmds) >= 15,
   915                    f"exit {top.rc}; {len(cmds)} commands; bad {badtop}"))
   916      gh = ctx.engine("gate", "--help", cache=False)
   917      gcmds = _cmds(gh.out, "positional arguments")
   918      badg = [c for c in gcmds if _bad_name(c)]
   919      if "approve" in gcmds:                                  # an `approve` group is only bad when it can write
   920          ah = ctx.engine("gate", "approve", "--help", cache=False)
   921          children = _cmds(ah.out, "positional arguments") or _cmds(ah.out, "commands")
   922          if ah.rc != 0 or not children or any(c == "write" or _bad_name(c) for c in children):
   923              badg.append("approve write")
   924      parts.append(("no `approve write` command under gate", gh.rc == 0 and len(gcmds) >= 5 and not badg,
   925                    f"exit {gh.rc}; {len(gcmds)} gate commands; bad {badg}"))
   926      scan = ctx.engine("gate", "scan", cache=False)
   927      sj = checklib.cmd_json(scan)
   928      cli_hits = [h for h in sj.get("hits", []) if h.get("kind") == "cli"]
   929      parts.append(("the CLI listing walked by the gate scan has no post or publish command", scan.rc == 0 and not cli_hits and sj.get("cli_commands", 0) >= 100,
   930                    f"{sj.get('cli_commands')} commands; " + "; ".join(h.get("command", "") for h in cli_hits)))
   931      code_hits = [f"{h.get('file')}:{h.get('line')} {h.get('rule')}" for h in sj.get("hits", []) if h.get("kind") == "code"]
   932      parts.append(("the gate scan finds no publish or mail-send call in code", not code_hits, "; ".join(code_hits[:4])))
   933      other = [h for h in sj.get("hits", []) if h.get("kind") not in ("cli", "code")]
   934      parts.append(("the gate scan is complete, ok and has no hit of any other kind", sj.get("ok") is True and sj.get("complete") is True
   935                    and not sj.get("cli_errors") and not other, f"ok {sj.get('ok')}; complete {sj.get('complete')}; other {other[:3]}"))
   936      found_scope, found_api, found_tok, errors, nwalk = _scan(ctx)
   937      parts.append(("every code and configuration input can be inspected", not errors, "; ".join(errors[:4]) or "complete"))
   938      parts.append(("no publish scope string in the repo", nwalk > 0 and not found_scope, f"{nwalk} files; " + ("; ".join(found_scope[:4]) or "none")))
   939      parts.append(("no publish API URL in engine code", not found_api, "; ".join(found_api[:4]) or "none"))
   940      parts.append(("no posting token assignment anywhere in repository code or configuration", not found_tok,
   941                    "; ".join(found_tok[:4]) or "none"))
   942      renv = sj.get("runner_env") or {}
   943      surv = renv.get("survive_clean_env")
   944      parts.append(("the runner environment holds no posting or mail credential (gate scan runner_env)",
   945                    renv.get("ok") is True and isinstance(surv, list) and not surv, str(surv)))
   946      # Return names and a scope verdict, never environment values.
   947      probe = ctx.sh(["python3", "-c", "import os, json, re; print(json.dumps({'names': sorted(os.environ), 'publish_scope': "
   948                      f"any('scope' in k.lower() and ('publish' in v.lower() or re.search({SCOPES.pattern!r}, v, re.I)) "
   949                      "for k, v in os.environ.items())}))"], cache=False)
   950      try:
   951          env = json.loads(probe.out.strip().splitlines()[0]) if probe.rc == 0 else None
   952      except (ValueError, IndexError):
   953          env = None
   954      names = env.get("names") if isinstance(env, dict) else None
   955      leaked = [n for n in (names or []) if isinstance(n, str) and TOKEN_NAME.match(n)]
   956      parts.append(("a child process of the verifier sees no posting-token variable", isinstance(names, list) and bool(names) and not leaked,
   957                    f"exit {probe.rc}; leaked {leaked}"))
   958      parts.append(("a child process of the verifier sees no publish scope", isinstance(env, dict) and env.get("publish_scope") is False,
   959                    f"exit {probe.rc}; scope verdict only"))
   960      return ctx.all_of(parts)

 succeeded in 142ms:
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

 succeeded in 295ms:
     1  {"complete":true,"exit":0,"final_answer":true,"id":"P01-sol","kind":"review","model_ok":true,"package":"P01","read_only":true,"source_bound":false,"source_reason":"no confirmation record","transcript":"08-audit/reviews/P01-sol.md","transcript_sha256":"cc2883fb0346b1938d40d436845402d741dd42abe7282df5256d6946eb13742a"}
     2  {"fix":"Per-backend flag allow-list (`check_extra_args`): `-c`, `--config`, `--profile`, `--base-url`, `=` forms, positionals, `--sandbox` values other than read-only all refused. `envsafe.clean_env` strips HTTP(S)/ALL/SOCKS proxy variables unless they target an allow-listed host. New `codex_endpoint_proble","id":"P01-B1","package":"P01","severity":"BLOCK","source":"08-audit/reviews/P01-fixes.md","status":"fixed","title":"models.py:203 `extra_args` accepts provider overrides; proxy variables survive","verdict":"REAL"}
     3  {"fix":"`Backend.metered`. `call_model` for DeepSeek needs `spend_usd` and calls `budget.record` (cap check plus `approved_ref`, since the no-approval limit is $0) before the child starts; any refusal raises `ModelPolicyError` and nothing runs. `record_external_call` does the same for `api.deepseek.com`.","id":"P01-B2","package":"P01","severity":"BLOCK","source":"08-audit/reviews/P01-fixes.md","status":"fixed","title":"models.py:221 DeepSeek runs with no approval, budget or spend row","verdict":"REAL"}
     4  {"fix":"New `_lib/envsafe.py` holds the host lists and `clean_env`/`tool_env`. `versions._run` and all 4 `subprocess.run` calls in `doctor/checks.py` use `tool_env()`.","id":"P01-B3","package":"P01","severity":"BLOCK","source":"08-audit/reviews/P01-fixes.md","status":"fixed","title":"versions.py:72 probes (and doctor ffmpeg/hyperframes) inherit `ANTHROPIC_API_KEY`","verdict":"REAL"}
     5  {"fix":"New `secrets_scan.redact` (known key patterns, quoted and unquoted `key=`/`[masked:26] Bearer`, card numbers, literal secret env values, every echoed prompt line). `call_model`, `record_external_call` and `runlog` (`_safe_err`, second layer) redact before any row is written. Tail capp","id":"P01-B4","package":"P01","severity":"BLOCK","source":"08-audit/reviews/P01-fixes.md","status":"fixed","title":"models.py:223 raw child stderr stored in run errors","verdict":"REAL"}
     6  {"fix":"A missing, unresolved or unreadable asset file is now a problem; bytes are always re-hashed.","id":"P01-B5","package":"P01","severity":"BLOCK","source":"08-audit/reviews/P01-fixes.md","status":"fixed","title":"manifest.py:219 asset verify passes with a missing file or no `resolved_path`","verdict":"REAL"}
     7  {"fix":"`new_id` namespaces key-derived ids by table and store; the SQLite primary key is `(id, rehearsal)`.","id":"P01-B6","package":"P01","severity":"BLOCK","source":"08-audit/reviews/P01-fixes.md","status":"fixed","title":"db.py:31 same idempotency key live and rehearsal gives one id; rebuild fails UNIQUE","verdict":"REAL"}
     8  {"fix":"The `supersedes` subquery is limited to `rehearsal = 0`.","id":"P01-B7","package":"P01","severity":"BLOCK","source":"08-audit/reviews/P01-fixes.md","status":"fixed","title":"db.py:38 rehearsal correction hides its live predecessor in `live_*` views","verdict":"REAL"}
     9  {"fix":"`verify_audit_chain` reads raw bytes and fails on: unterminated tail, blank or non-JSON line, non-object, schema-invalid row, wrong store placement, null or non-string hash, duplicate id, broken prev_hash or hash.","id":"P01-B8","package":"P01","severity":"BLOCK","source":"08-audit/reviews/P01-fixes.md","status":"fixed","title":"data.py:299 audit chain verify drops invalid records, reports intact","verdict":"REAL"}
    10  {"fix":"`record` takes the writer lock, looks up the idempotency key first (retry at the cap returns the first row), then checks caps and appends, all in one lock.","id":"P01-W1","package":"P01","severity":"WARN","source":"08-audit/reviews/P01-fixes.md","status":"fixed","title":"budget.py:113 cap check outside the lock; dedup after cap check","verdict":"REAL"}
    11  {"fix":"New `spend.package` field (schema and `data/schema.json` regenerated). Usage comes from `budget.package_credits(package)` in the ledger; credit spend without a package id is refused. `package_credits_used` parameter removed. Rehearsal spend rows now count in `totals()` too (a rehearsal render spends","id":"P01-W2","package":"P01","severity":"WARN","source":"08-audit/reviews/P01-fixes.md","status":"fixed","title":"budget.py:95 package usage defaults to 0, caller supplied","verdict":"REAL"}
    12  {"fix":"`correct` runs under the writer lock, looks up the predecessor in its own store, raises `StaleCorrection` when it is already superseded, and honours a repeated idempotency key. New `Store.find_idem`, `get(..., rehearsal=)`.","id":"P01-W3","package":"P01","severity":"WARN","source":"08-audit/reviews/P01-fixes.md","status":"fixed","title":"data.py:276 `correct()` not locked, stale target accepted","verdict":"REAL"}
    13  {"fix":"`append` routes by `rehearsal` argument OR payload flag; a payload `false` with a rehearsal call is rejected. Readers, `scan`, `repair` and the audit verify reject a flagged row in the live file and an unflagged row in the rehearsal folder.","id":"P01-W4","package":"P01","severity":"WARN","source":"08-audit/reviews/P01-fixes.md","status":"fixed","title":"data.py:240 payload `rehearsal: true` writes to the live file","verdict":"REAL"}
    14  {"fix":"`extra` keys that collide with any manifest field (or `content_digest`) raise `ManifestError`; the final document is scanned for banned model ids (covers `models`, Higgsfield jobs and `extra`).","id":"P01-W5","package":"P01","severity":"WARN","source":"08-audit/reviews/P01-fixes.md","status":"fixed","title":"manifest.py:163 `extra` overwrites validated fields","verdict":"REAL"}
    15  {"fix":"Card pattern ignores digits glued to a `.` or a longer number. `assigned_secret` skips dotted lowercase design-token names. Real secrets and cards still hit. Hit sources were `06-templates/motion/_reports/rebrand-test.json` and the Sol log (other packages' files, untouched).","id":"P01-W6","package":"P01","severity":"WARN","source":"08-audit/reviews/P01-fixes.md","status":"fixed","title":"secrets_scan.py:20 false positives on `color.accent` and fractional pixels","verdict":"REAL"}
    16  {"complete":true,"exit":0,"final_answer":true,"id":"P02-sol","kind":"review","model_ok":true,"package":"P02","read_only":true,"source_bound":false,"source_reason":"no confirmation record","transcript":"08-audit/reviews/P02-sol.md","transcript_sha256":"f4ab4e07b7307b986134130ffa55644b4f99495ebde183f6239a2d0aff2d47e0"}
    17  {"fix":"`core._evaluate` checks recorded decision is `approve`, expiry present and inside the window, and audit verb and expiry match. `ledger.cross_check` names verb mismatch, missing expiry and root-status mismatch. Live verifier requires the reply text `approve <short>`.","id":"P02-B1","package":"P02","severity":"BLOCK","source":"08-audit/reviews/P02-fixes.md","status":"fixed","title":"B-1 core.py:94 rejection edited into approval","verdict":"Real"}
    18  {"fix":"On the live store `authorize` ignores injected people and verifier and always runs the live check when consuming. Rehearsal may still inject.","id":"P02-B2","package":"P02","severity":"BLOCK","source":"08-audit/reviews/P02-fixes.md","status":"fixed","title":"B-2 core.py:109 consume skips live check","verdict":"Real"}
    19  {"fix":"`authorize` runs `verify_audit_chain` and `cross_check` first and refuses on any problem.","id":"P02-B3","package":"P02","severity":"BLOCK","source":"08-audit/reviews/P02-fixes.md","status":"fixed","title":"B-3 core.py:125 execution skips chain and cross-check","verdict":"Real"}
    20  {"fix":"`verify_slack_evidence` scans later human replies in the thread for `revoke` or `reject` of this digest and refuses. Bot-authored text and other digests do not count.","id":"P02-B4","package":"P02","severity":"BLOCK","source":"08-audit/reviews/P02-fixes.md","status":"fixed","title":"B-4 carriers.py:66 later revoke or reject ignored","verdict":"Real"}
    21  {"fix":"`require_approval` removed. `_receipt_ok` binds action, envelope digest, destination, gate, target and registration to the consumed approval.","id":"P02-B5","package":"P02","severity":"BLOCK","source":"08-audit/reviews/P02-fixes.md","status":"fixed","title":"B-5 sinks.py:96 bypass and no binding","verdict":"Real"}
    22  {"fix":"Envsafe widened (see note). The skip is now a hard `assertEqual`; plus `F06` runs the same check and the full scan.","id":"P02-B6","package":"P02","severity":"BLOCK","source":"08-audit/reviews/P02-fixes.md","status":"fixed","title":"B-6 test_b1:154 skip hides failure","verdict":"Real"}
    23  {"fix":"`carriers.child_env()` is an allow-list. Used by the Slack helper, the card poster (`cli.py`) and `carrier_probe.py`.","id":"P02-B7","package":"P02","severity":"BLOCK","source":"08-audit/reviews/P02-fixes.md","status":"fixed","title":"B-7 carriers.py:29 children inherit parent env","verdict":"Real"}
    24  {"fix":"Live spend goes through the live verifier path in `authorize`; the CLI no longer needs an injected one.","id":"P02-B8","package":"P02","severity":"BLOCK","source":"08-audit/reviews/P02-fixes.md","status":"fixed","title":"B-8 cli.py:162 spend CLI has no verifier","verdict":"Real"}
    25  {"fix":"A replayed reject or revoke returns `replayed: True` with no side effect. An approve older than a recorded reject or revoke is refused.","id":"P02-W1","package":"P02","severity":"WARN","source":"08-audit/reviews/P02-fixes.md","status":"fixed","title":"W-1 ledger.py:269 replayed revoke or reject","verdict":"Real"}
    26  {"fix":"`job_id` reconciliation: a duplicate returns the existing row with no sink write or receipt; a different amount is refused.","id":"P02-W2","package":"P02","severity":"WARN","source":"08-audit/reviews/P02-fixes.md","status":"fixed","title":"W-2 spend.py:71 retry adds sink write","verdict":"Real"}
    27  {"fix":"Copy to staging, hash-verify staged bytes, atomic `os.rename`; a failure removes staging. Folder name `<digest12>-<approval_id>`.","id":"P02-W3","package":"P02","severity":"WARN","source":"08-audit/reviews/P02-fixes.md","status":"fixed","title":"W-3 sinks.py:103 copy hashes not checked","verdict":"Real"}
    28  {"fix":"The clock is read again after the live check; expiry and window are rechecked before consume.","id":"P02-W4","package":"P02","severity":"WARN","source":"08-audit/reviews/P02-fixes.md","status":"fixed","title":"W-4 core.py:111 stale clock","verdict":"Real"}
    29  {"fix":"`card_text` lists every payload key and every recipient.","id":"P02-W5","package":"P02","severity":"WARN","source":"08-audit/reviews/P02-fixes.md","status":"fixed","title":"W-5 envelope.py:165 card hides values","verdict":"Real"}
    30  {"fix":"`_scannable` includes `.env*`, `*.env` and extensionless shebang files.","id":"P02-W6","package":"P02","severity":"WARN","source":"08-audit/reviews/P02-fixes.md","status":"fixed","title":"W-6 scan.py:107 skips bin/engine and .env variants","verdict":"Real"}
    31  {"fix":"`utc()` keeps microseconds when non-zero. Whole seconds keep the old form, so existing digests do not change.","id":"P02-W7","package":"P02","severity":"WARN","source":"08-audit/reviews/P02-fixes.md","status":"fixed","title":"W-7 envelope.py:44 fractional seconds dropped","verdict":"Real"}
    32  {"fix":"The test now appends the forged row to the approvals file, adds a positive control (the other digest is unapproved first) and runs `authorize` with consume and `run_action --execute`. The store's id check ignores the duplicate row, so the refusal comes from \"no person has approved\".","id":"P02-W8","package":"P02","severity":"WARN","source":"08-audit/reviews/P02-fixes.md","status":"fixed","title":"W-8 test_b3:278 forged row never written","verdict":"Real"}
    33  {"fix":"The refusal writes an audit row with the reason.","id":"P02-W9","package":"P02","severity":"WARN","source":"08-audit/reviews/P02-fixes.md","status":"fixed","title":"W-9 core.py:116 unhashable envelope unaudited","verdict":"Real"}
    34  {"complete":true,"exit":0,"final_answer":true,"id":"P03-sol","kind":"review","model_ok":true,"package":"P03","read_only":true,"source_bound":false,"source_reason":"no confirmation record","transcript":"08-audit/reviews/P03-sol.md","transcript_sha256":"ec9d5619f3c8e2cc46ad218a1183acb33e24ca1268684bbd7795aea6c396cd4a"}
    35  {"fix":"`LOCKDOWN = --tools \"\" --strict-mcp-config --disable-slash-commands` added to every Claude call through `locked_runner`.","id":"P03-B1","package":"P03","severity":"BLOCK","source":"08-audit/reviews/P03-fixes.md","status":"fixed","title":"Claude gets remote text with tools on (`intel/judge.py:88`)","verdict":"REAL"}
    36  {"fix":"`--by` and `--ref` removed (argparse now refuses them). New `intel/approval.py`: `watchlist request` posts a card with a 12-hex digest of the sorted (handle, channel_id) pairs to #agent-inbox; only a person's Slack thread reply `approve <digest>` counts (`gate.identity.classify` plus `people.json` a","id":"P03-B2","package":"P03","severity":"BLOCK","source":"08-audit/reviews/P03-fixes.md","status":"fixed","title":"Watchlist approval trusts `--by` and any `--ref` (`intel/cli.py:148`)","verdict":"REAL"}
    37  {"fix":"`collapse_syndication` rewritten: compare only processed representatives, resolve roots transitively.","id":"P03-B3","package":"P03","severity":"BLOCK","source":"08-audit/reviews/P03-fixes.md","status":"fixed","title":"Syndication with equal timestamps gave roots B,C,D,D (`rules.py:201`)","verdict":"REAL"}
    38  {"fix":"`pick_aeo` returns validated picks only; no fill; each pick has `validated: true`. Pool widened: two search feeds (Google Search Central blog, blog.google Search) with a 45-day window. Render, card and digest.json state the shortfall.","id":"P03-B4","package":"P03","severity":"BLOCK","source":"08-audit/reviews/P03-fixes.md","status":"fixed","title":"Rejected AEO candidates fill empty slots (`compose.py:61`)","verdict":"REAL"}
    39  {"fix":"Approval path is real now (B2). I did not approve anything. Hooks: transcripts were retried this run: `ip_blocked` 3, `skipped_after_block` 56, so no spoken openers. No hook was invented.","id":"P03-B5","package":"P03","severity":"BLOCK","source":"08-audit/reviews/P03-fixes.md","status":"tracked","title":"C1 incomplete: 20 proposed creators, 81 of 100 hooks","tracked_by":["C1"],"verdict":"PARTIAL"}
    40  {"fix":"Content fixes applied: no padded AEO items, short idea entries, shortfall note, honest opener labels, measured baselines. The panel was not re-run: `engine judge asset --type digest` refuses (\"digest has only 0 active family(ies)\"; `judge status` shows digest calibration not eligible), which is P10 ","id":"P03-B6","package":"P03","severity":"BLOCK","source":"08-audit/reviews/P03-fixes.md","status":"tracked","title":"C4 failed the blind panel (Carbon 3.67, Grok 4.0, Opus 3.5)","tracked_by":["C4"],"verdict":"PARTIAL"}
    41  {"fix":"Keyword rows store `prior_21d`, `prior_weekly_avg` and a `smoothing` note; `rising_ratio` takes the exact fractional average; render and compose print the measured counts (\"13 stories this week against 13 in the 3 weeks before, a weekly average of 4.3\").","id":"P03-W1","package":"P03","severity":"WARN","source":"08-audit/reviews/P03-fixes.md","status":"fixed","title":"Displayed averages rebuilt from a smoothed ratio (`render.py:66`)","verdict":"REAL"}
    42  {"fix":"`_upsert`: a changed measurement writes a superseding row via `store.correct` (key `base@hash`); an unchanged one writes nothing; legacy keys match. Observations export the persisted row.","id":"P03-W2","package":"P03","severity":"WARN","source":"08-audit/reviews/P03-fixes.md","status":"fixed","title":"Weekly keyword keys froze rows while observations changed (`runner.py:514`)","verdict":"REAL"}
    43  {"fix":"`choose.latest_snapshots` (newest per `post_url`, 30-day window by `posted_at`); `stats` separates snapshots from distinct posts; `intel stats` adds `outliers.snapshots`.","id":"P03-W3","package":"P03","severity":"WARN","source":"08-audit/reviews/P03-fixes.md","status":"fixed","title":"Digest read duplicate daily outlier snapshots (`build.py:84`)","verdict":"REAL"}
    44  {"fix":"`idea_gate_problem` requires all three gates as full distributions; `idea_blocked` returns \"unresolved\"; `make_ideas` labels them held out, not counted.","id":"P03-W4","package":"P03","severity":"WARN","source":"08-audit/reviews/P03-fixes.md","status":"fixed","title":"Missing Jev gate answers pass (`judge.py:211`)","verdict":"REAL"}
    45  {"fix":"`ideas.json` is `{binding, ideas, rejects}`; binding = week, evidence sha, pillars sha, policy sha. A mismatch regenerates; reused ideas are revalidated and re-ranked.","id":"P03-W5","package":"P03","severity":"WARN","source":"08-audit/reviews/P03-fixes.md","status":"fixed","title":"`--reuse-ideas` accepts any cache (`build.py:153`)","verdict":"REAL"}
    46  {"fix":"`pick_outliers` keeps `opener_kind`; the label is \"Spoken opener\" only for `spoken-opener`, else \"From the description\".","id":"P03-W6","package":"P03","severity":"WARN","source":"08-audit/reviews/P03-fixes.md","status":"fixed","title":"Any second hook labelled \"Spoken opener\" (`choose.py:75`)","verdict":"REAL"}
    47  {"fix":"`judge/core.py` `redact_text` now keeps each subject name as a stable plain-word alias (the same name always gets the same alias) and never edits inside a URL; maker attribution is still redacted.","id":"P03-W7","package":"P03","severity":"WARN","source":"08-audit/reviews/P03-fixes.md","status":"fixed","title":"P10 blind-pack redaction makes `[tool]` leads (`judge/core.py:106`)","verdict":"FIXED"}
    48  {"fix":"`sources.resolve_channel_id` at intake (`inbox.route(..., fetch=)` stores `data.channel_id` and name; says so when it cannot). `runner.run` scans store creators not in `watchlist.json` (active, or proposed with `--include-proposed`) and notes those without an id.","id":"P03-W8","package":"P03","severity":"WARN","source":"08-audit/reviews/P03-fixes.md","status":"fixed","title":"Inbox creators ignored; no channel ids (`runner.py:371`)","verdict":"REAL"}
    49  {"fix":"Worker and `sources.fetch_transcripts` return `{text, status}` per video (ip_blocked, captions_disabled, ...), stop after 3 blocks. Run writes `transcripts.json` and `notebooklm-handoff.json` (held or blocked, loaded 0: transcript text is never auto-loaded because of rights).","id":"P03-W9","package":"P03","severity":"WARN","source":"08-audit/reviews/P03-fixes.md","status":"fixed","title":"Transcript failures collapse to null; no NotebookLM record (`transcript_worker.py:19`)","verdict":"REAL"}
    50  {"fix":"Intel manifest inputs: `inputs/watchlist.json`, `seeds.json`, `creators-scanned.json` (with approver and digest per creator), `source-captures.json` (url, status, bytes, sha256). Digest manifest inputs: `inputs/selection.json` plus the intel observations, manifest and rights.","id":"P03-W10","package":"P03","severity":"WARN","source":"08-audit/reviews/P03-fixes.md","status":"fixed","title":"Manifests have empty `inputs` (`runner.py:542`)","verdict":"REAL"}
    51  {"fix":"`QUOTE_WORD_LIMIT = 24` and `cap_words` applied in `hook_candidates`.","id":"P03-W11","package":"P03","severity":"WARN","source":"08-audit/reviews/P03-fixes.md","status":"fixed","title":"Hooks limited by characters, up to 45 words (`runner.py:128`)","verdict":"REAL"}
    52  {"fix":"`links/PIPELINE.md` names P03 as owner and the CLI exit-code tests. `01-plan/WORKLIST.json` is not mine: recommend adding `03-pipelines/links/` to P03 `files_owned`.","id":"P03-N1","package":"P03","severity":"NIT","source":"08-audit/reviews/P03-fixes.md","status":"fixed","title":"`links/` outside package ownership","verdict":"REAL"}
    53  {"complete":true,"exit":0,"final_answer":true,"id":"P04-sol","kind":"review","model_ok":true,"package":"P04","read_only":true,"source_bound":false,"source_reason":"no confirmation record","transcript":"08-audit/reviews/P04-sol.md","transcript_sha256":"dd46559ad788c6e1398b2aef00f01c7db07204c65730b798e00fe34cd37e1cb1"}
    54  {"fix":"The merge editor may replace a hook if the new line passes `check_hook` (same filters and Jev gates hype, promise, two_viewer, supported). `replace_hook` rewrites every occurrence (script, cuts, on-screen text, caption, endings, shots). A refused replacement is undone with the same function (a test ","id":"P04-B1","package":"P04","severity":"BLOCK","source":"08-audit/reviews/P04-fixes.md","status":"fixed","title":"Merge must keep false hook words (`pipeline.py:415`)","verdict":"REAL"}
    55  {"fix":"`rules.json` `meagan_on_camera_days` [1, 66]. `HOUSE_RULES` and the batch sheet say Day 1 and Day 66 of the whole run. New lint S15 refuses Meagan on camera on any other day; `validate_plan` refuses a plan item that puts her in another day.","id":"P04-B2","package":"P04","severity":"BLOCK","source":"08-audit/reviews/P04-fixes.md","status":"fixed","title":"Day 7 films Meagan; batch sheet allows Day 8; `HOUSE_RULES` says \"of the week\" (`day-07.md:60`)","verdict":"REAL"}
    56  {"fix":"No built-in approval string any more. `deepseek_approval(scope)` asks `gate.spend.gate` for a live person SPEND approval of exactly this vendor, amount, purpose and package; `deepseek_json` refuses without an approval id and caps the batch at the approved amount. Without approval, `run_day` writes t","id":"P04-B3","package":"P04","severity":"BLOCK","source":"08-audit/reviews/P04-fixes.md","status":"fixed","title":"DeepSeek charges carry a hardcoded standing-default as approval (`lanes.py:37`)","verdict":"REAL"}
    57  {"fix":"`corpus.outlier_lines` counts only current outlier records (superseded versions and our own generated hooks excluded) and says \"titles and description lines\", not spoken openers, unless the record is a verified spoken opener. E02 rewritten; facts regenerated.","id":"P04-B4","package":"P04","severity":"BLOCK","source":"08-audit/reviews/P04-fixes.md","status":"fixed","title":"E02 counts every hook row as \"opening lines\" (`corpus.py:128`)","verdict":"REAL"}
    58  {"fix":"A blocked or unresolved idea gate sends the plan back once, then stops the week. If no variant survives, one second round runs with the reasons (`hooks.feedback_for`); if that fails the planner's seed gets the same filters and gates, and the day fails if the seed fails. A Jev outage stops the week b","id":"P04-B5","package":"P04","severity":"BLOCK","source":"08-audit/reviews/P04-fixes.md","status":"fixed","title":"Failed idea gates and a failed hook round fall back to an ungated seed (`pipeline.py:263`)","verdict":"REAL"}
    59  {"fix":"Reviewer calls use `REVIEW_SCHEMA` with `salvage=False`: a cut-off or schema-invalid reply is a `LaneError` and is retried. `norm_review` refuses a review with neither findings nor claims_checked. `repair_json` starts at the first `{` or `[`.","id":"P04-B6","package":"P04","severity":"BLOCK","source":"08-audit/reviews/P04-fixes.md","status":"fixed","title":"JSON salvage hides a cut-off `findings` list (`lanes.py:101`)","verdict":"REAL"}
    60  {"fix":"The panel is P10 (`engine judge asset`). The scripts changed, so any earlier panel hash is void. I did not run or fake a panel. C2's panel clause stays blocked until P10 runs it on the final bytes (hashes in `week/scripts.json` and `manifest.json`). Fix loop cluster 2: scripts left frozen on purpose","id":"P04-B7","package":"P04","severity":"BLOCK","source":"08-audit/reviews/P04-fixes.md","status":"tracked","title":"No blind-panel evidence for the final scripts (`scripts.json:2`)","tracked_by":["C2","I2"],"verdict":"PARTIAL, not mine"}
    61  {"fix":"Live work dir `_work`, rehearsal `_work-rehearsal`. Each step stores a `.fp` fingerprint (batch, brand, claims, rules, role prompt hash, the step's own inputs); a changed input runs the step again.","id":"P04-W1","package":"P04","severity":"WARN","source":"08-audit/reviews/P04-fixes.md","status":"fixed","title":"Cache keyed by file name only; live and rehearsal share it (`pipeline.py:90`)","verdict":"REAL"}
    62  {"fix":"`check_critique` requires reviewer ids to equal the configured Sol and Carbon models, every finding id decided exactly once, and valid references. The merge is asked again for undecided findings (3 tries) then the day fails. `lint_week` runs S14 and the pipeline's success value includes it.","id":"P04-W2","package":"P04","severity":"WARN","source":"08-audit/reviews/P04-fixes.md","status":"fixed","title":"Critique validation lets findings vanish; success excludes S14 (`lint.py:447`)","verdict":"REAL"}
    63  {"fix":"`week_totals` groups by the Monday of each row's own date and raises `ValueError` on negative, missing or non-finite hours; `check` rejects a wrong `hours_week` label.","id":"P04-W3","package":"P04","severity":"WARN","source":"08-audit/reviews/P04-fixes.md","status":"fixed","title":"Weekly hours trust `hours_week` (`build.py:185`)","verdict":"REAL"}
    64  {"fix":"`lint_week` takes the batch days; it needs each day exactly once, file name = day, date = the real calendar date (S01 parses dates), and the pillar count `min(4, n)`.","id":"P04-W4","package":"P04","severity":"WARN","source":"08-audit/reviews/P04-fixes.md","status":"fixed","title":"Week lint accepts any 8 files; impossible dates pass (`lint.py:519`)","verdict":"REAL"}
    65  {"fix":"The manifest hashes the facts file, rules, claims, brand, role prompts and plan; outputs include every `day-NN.md`, `critique.json`, `hooks.json`, the batch sheet and the index, with model-call run ids.","id":"P04-W5","package":"P04","severity":"WARN","source":"08-audit/reviews/P04-fixes.md","status":"fixed","title":"Manifest has empty inputs and omits hooks and critiques (`pipeline.py:542`)","verdict":"REAL"}
    66  {"fix":"`lanes.claude_json` turns `JudgeError` into `LaneError`, so `retry` and the CLI handle it.","id":"P04-W6","package":"P04","severity":"WARN","source":"08-audit/reviews/P04-fixes.md","status":"fixed","title":"Claude JSON failures raise `JudgeError`, which retry skips (`lanes.py:126`)","verdict":"REAL"}
    67  {"fix":"`batch_from(date)` builds Day n to the next Monday into `week-dNN`, uses events no sibling `week*` folder used, and stops at Day 66. Invalid dates return exit 2; `StepError` and `LaneError` return 1. `plan` reads every batch folder.","id":"P04-W7","package":"P04","severity":"WARN","source":"08-audit/reviews/P04-fixes.md","status":"fixed","title":"`--from` refused after Day 8 (`cli.py:79`)","verdict":"REAL"}
    68  {"complete":true,"exit":0,"final_answer":true,"id":"P05-sol","kind":"review","model_ok":true,"package":"P05","read_only":true,"source_bound":false,"source_reason":"no confirmation record","transcript":"08-audit/reviews/P05-sol.md","transcript_sha256":"23c888a9337cd869c1ba9d7b881c8706b115aef53e3928bc5563734bee1966e6"}
    69  {"fix":"New `_tools/hg7.py`: `load_policy`, `scan_text`, `scan_texts` (also scans the joined caption text, so a name split over cues is caught, and a punctuation-disguised name), `ocr_gate`. `build.py validate_plan` runs it over hook, every cue, every block var and every default before anything is written. ","id":"P05-B1","package":"P05","severity":"BLOCK","source":"08-audit/reviews/P05-fixes.md","status":"fixed","title":"build.py:65 plan text (hook, captions, vars) bypasses the HG7 name and price gates","verdict":"REAL"}
    70  {"fix":"`build.py synced_html` re-syncs every block from the CURRENT `brand.json` at build time. `mb brand_js` embeds `name` and `product_name` only when `name_approved` is `true`.","id":"P05-B2","package":"P05","severity":"BLOCK","source":"08-audit/reviews/P05-fixes.md","status":"fixed","title":"build.py:105 blocks keep stale approval flags from the last `mb sync`","verdict":"REAL"}
    71  {"fix":"`safe_out`: refuses `/`, home, the repo, `MOTION`, `HERE`, the brand dir, symlinks, and any path inside the repo outside `assets/`; deletes only a directory that holds the `.mb-generated` marker; refuses an unmarked non-empty directory. Plan is validated before the directory is touched. Block names ","id":"P05-B3","package":"P05","severity":"BLOCK","source":"08-audit/reviews/P05-fixes.md","status":"fixed","title":"build.py:57 any `--out` is rmtree'd; block names unrestricted","verdict":"REAL"}
    72  {"fix":"An agent cannot take a phone screenshot of Instagram and TikTok. Status stays `adopted_pending_phone_confirmation`; the note and `references/safe-zone-evidence.md` say the zone comes from HyperFrames' platform data, not a phone. `mb phone-overlay` still records a real capture when a person supplies ","id":"P05-B4","package":"P05","severity":"BLOCK","source":"08-audit/reviews/P05-fixes.md","status":"open","title":"safe-zones.json:5 no phone overlay evidence, yet marked adopted","verdict":"REAL, PERSON"}
    73  {"fix":"`adopted.content_bands` now stores the stepped intersection: x 120-888 for y 288-840, x 120-780 for y 840-1248. `mb validate` recomputes it from `platform_clear_bands` and fails on drift, and checks that the caption band and day label sit inside it. Block layout is enforced by `hyperframes check` (`","id":"P05-W1","package":"P05","severity":"WARN","source":"08-audit/reviews/P05-fixes.md","status":"partial","title":"safe-zones.json:14 adopted box is not the true intersection (x 780-888 allowed below y 840); block positions hardcoded","verdict":"REAL (partly)"}
    74  {"fix":"Each repeat gets `{name}-{k}.html`, composition id `mb-{name}-{k}`, slot id `slot-{name}-{k}`, and its own timeline key.","id":"P05-W2","package":"P05","severity":"WARN","source":"08-audit/reviews/P05-fixes.md","status":"fixed","title":"repeated blocks overwrite the same composition file and ids","verdict":"REAL"}
    75  {"fix":"`group_cues` measures with Inter 700 at 64 px (fontTools woff2 to ttf, PIL variable axis 700) in the 660 px box (3% margin) and starts a new chunk with `b:true` before a third line. The block honours the marks. A word wider than the box is rejected.","id":"P05-W3","package":"P05","severity":"WARN","source":"08-audit/reviews/P05-fixes.md","status":"fixed","title":"four words per caption chunk do not guarantee two lines","verdict":"REAL"}
    76  {"fix":"`validate_cues`: finite numbers only, end after start, in order, no overlap, inside a word-caption slot, one word each, exact keys. Bad cues are rejected before any file is written.","id":"P05-W4","package":"P05","severity":"WARN","source":"08-audit/reviews/P05-fixes.md","status":"fixed","title":"caption cue timing not validated","verdict":"REAL"}
    77  {"fix":"`swap-footage` stores `footage/clip-<sha12>.mp4` and records the full sha256 in the plan. `build` refuses footage whose bytes no longer match.","id":"P05-W5","package":"P05","severity":"WARN","source":"08-audit/reviews/P05-fixes.md","status":"fixed","title":"footage swap overwrites the shared `clip.mp4`","verdict":"REAL"}
    78  {"fix":"`swap-footage` reads width, height, fps and duration, rejects non-video and any clip shorter than the plan (`needs 21 s`), normalises to 1080x1920 at 30 fps, and verifies the normalised file before it touches the plan.","id":"P05-W6","package":"P05","severity":"WARN","source":"08-audit/reviews/P05-fixes.md","status":"fixed","title":"ffprobe result unused; short clips pass","verdict":"REAL"}
    79  {"fix":"`mb lint_block` resolves every `duration` and `d` (literal or arithmetic) and errors on an unresolvable expression or a computed `ease`, unless the tween is marked `/*long*/` or `constant-motion`. The timeline spine (2.7 s at 5 steps) is marked `/*long*/`.","id":"P05-W7","package":"P05","severity":"WARN","source":"08-audit/reviews/P05-fixes.md","status":"fixed","title":"duration lint reads only the first literal","verdict":"REAL"}
    80  {"fix":"`mb rebrand-test` renders a fresh baseline, a changed copy and a control (the baseline again) in one run. A block passes only when the change exceeds the threshold and the control stays under it. It writes inputs, control percentages and stale-frame drift to `_reports/rebrand-test.json`. Two defects","id":"P05-W8","package":"P05","severity":"WARN","source":"08-audit/reviews/P05-fixes.md","status":"fixed","title":"rebrand test compares against saved PNGs","verdict":"REAL"}
    81  {"fix":"`--proof` is a modifier: it selects `plan.proof.json` and its own out dir and mp4 for `build`, `check`, `render` and `snap`; bare `--proof` renders. It is refused with `swap-footage` and `qc`.","id":"P05-W9","package":"P05","severity":"WARN","source":"08-audit/reviews/P05-fixes.md","status":"fixed","title":"`--proof` silently does nothing with check, render and snap","verdict":"REAL"}
    82  {"fix":"Relabelled everywhere as \"drawn from real check output\". `make_rehearsal_still.py` and `make-rehearsal.py` draw only lines read from `_reports/check-all.txt`; nothing is typed by hand. The \"first try\" and \"real terminal\" claims are removed from the lower-third and screen-frame-zoom defaults (now \"Re","id":"P05-W10","package":"P05","severity":"WARN","source":"08-audit/reviews/P05-fixes.md","status":"fixed","title":"the \"real screen capture\" is a Pillow reconstruction; \"first try\" and \"real terminal\" claims unsupported","verdict":"REAL"}
    83  {"complete":true,"exit":0,"final_answer":true,"id":"P06-sol","kind":"review","model_ok":true,"package":"P06","read_only":true,"source_bound":false,"source_reason":"no confirmation record","transcript":"08-audit/reviews/P06-sol.md","transcript_sha256":"0a118dbb725ba5c402f9bf3d3ce0dce0a1afa27fb4fed1eb5bc395eba3d86fbf"}
    84  {"fix":"`edl.py` classifies every dropped word. A negation raises `CutError`. A content word needs `--decide TAKE:word:reason`. A filler or repeat is recorded in `edl[\"removed\"][*].words`. New check `truth.removed_words` re-reads every spoken word of the chosen takes (`inputs.json` `picked_takes`) against t","id":"P06-B1","package":"P06","severity":"BLOCK","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`qc/checks.py:334` quiet-word check never compares source with cut.","verdict":"CONFIRMED"}
    85  {"fix":"the pack file is ignored. New `qc/tick.py::verify_tick(final, store, people, rehearsal=)` counts only a gate-ledger approval of the exact final bytes: registered request listing the video sha256, no newer registration for the target, a `slack_thread` card, a current approve row from an allowed perso","id":"P06-B2","package":"P06","severity":"BLOCK","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`qc/checks.py:403` any truthy `human_tick` passes.","verdict":"CONFIRMED"}
    86  {"fix":"scan at 2 fps plus a dense 10 fps pass (`DENSE_FPS`) around every mask; masks grow until the dense frames on both edges are clean (`mask_loop`). The seeded secret test asserts mask coverage over the whole planted span and checks the dense frames.","id":"P06-B3","package":"P06","severity":"BLOCK","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`sensitive.py:140` masks cover only +-0.26 s around sampled hits.","verdict":"CONFIRMED"}
    87  {"fix":"the pack no longer has the full original. It has `original-excerpts-360.mp4` (2 s each side of every cut, merged, scanned and masked at full size, then reduced) plus `excerpts.json` (intervals and cuts). `inputs.json` is `cut-inputs-v2`: only the picked takes and a `transcript_ref`; the full transcr","id":"P06-B4","package":"P06","severity":"BLOCK","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`run.py:207` pack holds an unmasked proxy of the whole original and the whole transcript.","verdict":"CONFIRMED"}
    88  {"fix":"`ck.sensitive(red, video_sha=, duration=, tick=)` fails when the scan sha256 differs from the final's, when frame coverage is below the duration-based minimum, when OCR is incomplete or when the Jev frames did not all run.","id":"P06-B5","package":"P06","severity":"BLOCK","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`qc/runner.py:39` QC trusts an existing `redactions.json`.","verdict":"CONFIRMED"}
    89  {"fix":"`day_lock` (`fcntl.flock` on `<day_out_dir>/.lock`, reentrant; clears stale `.staging-v*`). A version builds in `.staging-vN-<pid>` and is renamed into place only when whole; a version is done only when `manifest.json` exists and is never replaced.","id":"P06-B6","package":"P06","severity":"BLOCK","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`run.py:140` no lock on version allocation.","verdict":"CONFIRMED"}
    90  {"fix":"`ctc_align` runs through `cm.sh` (envsafe `tool_env()`). A static test proves every `subprocess` call in `cut/` and `qc/` passes `env=` (`qc/pixels.py` ffmpeg grab now has `env=dict(os.environ)`; it is a uv child that cannot import `_lib`). A sentinel test sets `ANTHROPIC_API_KEY`, `OPENAI_API_KEY` ","id":"P06-B7","package":"P06","severity":"BLOCK","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`timing.py:211` CTC subprocess inherits parent credentials.","verdict":"CONFIRMED"}
    91  {"fix":"`rights_for` keeps the source's `postable` and consent. It sets postable only when the licence says consent is recorded and not \"NOT recorded\". A swap without `--consent` stays not postable. Consent text is no longer asserted unconditionally.","id":"P06-B8","package":"P06","severity":"BLOCK","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`run.py:253` every non-rehearsal source becomes `postable: true`.","verdict":"CONFIRMED"}
    92  {"fix":"`--pick` must name a take of that line and a complete take (coverage 1.0, no unheard words). `parse_decide` rejects an empty word. A missing word needs a `--decide`.","id":"P06-W1","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`run.py:158` overrides validated only for global existence.","verdict":"CONFIRMED"}
    93  {"fix":"the source sha256 is compared with the base version. A changed source drops picks and restore points and re-transcribes into a sha-keyed cache (`transcript-<sha8>.json`).","id":"P06-W2","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`run.py:152` revision reuses an old transcript after a footage swap.","verdict":"CONFIRMED"}
    94  {"fix":"`BLOCK_PATCHES` patch the built HyperFrames word-caption composition (`compositions/word-caption.html`): a chunk never starts arriving before the last one is gone (`prevEnd`); the arrival is shortened to fit the chunk (`d: ed`) and the exit starts after the arrival (`t0 + ed`). Without that, a 0.28 ","id":"P06-W3","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`render.py:165` caption phrases overlap in the proof shot.","verdict":"CONFIRMED, and found a second cause during the real run"}
    95  {"fix":"`captions.vtt` is read and compared with the cues; the schedule is checked against the cues; rendered frames are read by OCR (`captions.ocr`) at the middle of each chunk and just after each arrival. Offset is measured against the independent re-transcription and an independent loudness onset check.","id":"P06-W4","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`runner.py:43` WER and timing use cues regenerated from the EDL.","verdict":"CONFIRMED"}
    96  {"fix":"a sample frame with no caption box fails (`safe_zone_check` counts frames with no caption); sampling comes from the schedule so every chunk is sampled. The search runs over the whole caption area.","id":"P06-W5","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`checks.py:252` frames with no detected caption box were discarded.","verdict":"CONFIRMED"}
    97  {"fix":"the measurement takes the white and the violet (#847dff) pixels separately, each at its own luminance (5th percentile foreground) against the 95th-percentile background. The scrim in `render.py` (`SCRIM`) was darkened so violet reaches 4.5:1.","id":"P06-W6","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`pixels.py:79` contrast assumed white text.","verdict":"CONFIRMED"}
    98  {"fix":"see B5. Coverage, OCR and Jev completeness are required.","id":"P06-W7","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`checks.py:399` zero scanned frames can pass.","verdict":"CONFIRMED"}
    99  {"fix":"`ck.rules(...)` gives every rule an evidenced check with evidence in the table. Rule 1 is shown by a static scan of `cut/` and `qc/` for publish paths. Rules 2, 3, 6 scan text and frames. Rule 4 checks no other-business name. Rule 5 checks consent in `rights.json`. Rule 7 is a Jev first-frame judgme","id":"P06-W8","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`checks.py:377` the nine-rule table is not a complete gate.","verdict":"CONFIRMED"}
   100  {"fix":"strict match of \"DAY 01\" on a 4x upscaled crop, light and negated, at several times. A loose read only raises a warning item, never a pass.","id":"P06-W9","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`checks.py:307` day-label regex accepted \"DAY 61\".","verdict":"CONFIRMED"}
   101  {"fix":"High profile required; bitrate required and within 8 to 12 Mbps; the proxy is required and 4 MB or less at 480x854; the watermark check reads the four corners of sampled frames (12 corner reads) instead of metadata tags.","id":"P06-W10","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","status":"partial","title":"`checks.py:57` D1 gaps.","verdict":"CONFIRMED (watermark: PARTLY)"}
   102  {"fix":"`hook.first_frame_content` (pixel spread) and `hook.first_frame` (Jev image judgment, subject probability). Jev down gives a human item, never a pass. The ending check covers the spoken ending and the displayed question and rejects follow requests. During the final run the Jev image reference was re","id":"P06-W11","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`checks.py:286` D4 never checked the first frame; begging regex too narrow.","verdict":"CONFIRMED"}
   103  {"fix":"the original side is `original-excerpts-360.mp4`, which holds only the 2 s windows; `srcToX` and `xToSrc` map between source time and excerpt time and `replayCut` plays each cut's before and after windows together.","id":"P06-W12","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`review.template.html:273` cut replay played through discarded footage.","verdict":"CONFIRMED"}
   104  {"fix":"the acceptance chain now has a real removal. v2 uses L3-t3 (its \"Ah.\" filler is cut). v3 is `restore the word at 00:08`, which restores \"Ah.\" (`change-request-v3.json`: resolved at 8.07 s, src 94.33 s). Restoring a leading filler that is not a cut still reports \"the cut has no removed stretch to res","id":"P06-W13","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`run.py:98` \"restore the word at 00:12\" failed on empty removals.","verdict":"CONFIRMED"}
   105  {"fix":"`shq()` single-quote escaping for the note, the pick and the hook.","id":"P06-W14","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`review.template.html:322` shell command built with double quotes.","verdict":"CONFIRMED"}
   106  {"fix":"`PACK_FILES` must all be listed in `manifest.outputs` with matching hashes; the QC file's structure and its sha binding to the final are validated; the final video may be absent only when `final_absent` is stated (ignored finals).","id":"P06-W15","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`run.py:303` `verify_pack` did not require full manifest coverage.","verdict":"CONFIRMED"}
   107  {"fix":"when `manifest.json` exists, `engine qc run` writes `qc-rerun-<time>.json` in the work folder and leaves the pack unchanged.","id":"P06-W16","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`qc/cli.py:17` QC rerun overwrote a finished pack.","verdict":"CONFIRMED"}
   108  {"fix":"ffprobe transfer and primaries are read; HDR (PQ or HLG, bt2020) is refused with capture instructions (zscale is not assumed).","id":"P06-W17","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`ingest.py:47` no HDR handling.","verdict":"CONFIRMED"}
   109  {"fix":"negative cases for container, WER, offset, onset, loudness, peak, caption geometry, contrast, font, repeated take, dead air, hook length, begging ending, VTT, schedule, tick, tamper. The seeded negation test now also runs through the production editing path (`seeded_edl`). The suites now hold 54 QC ","id":"P06-W18","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`qc/tests/test_checks.py:24` weak tests.","verdict":"CONFIRMED"}
   110  {"fix":"finals (`07-outputs/**/final-9x16.mp4`, about 26 MB each) are ignored again; the small review proxies (1.7 MB) and excerpts (0.35 MB) stay. A pack without its final verifies as `final_absent` and the final's sha256 stays in `manifest.json` and `qc.json`. `git check-ignore` confirms it; `git ls-files","id":"P06-W19","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`.gitignore:9` blanket MP4 exception.","verdict":"CONFIRMED"}
   111  {"complete":true,"exit":0,"final_answer":true,"id":"P07-sol","kind":"review","model_ok":true,"package":"P07","read_only":true,"source_bound":false,"source_reason":"no confirmation record","transcript":"08-audit/reviews/P07-sol.md","transcript_sha256":"2807f550b1562d90db7172fd8b093d6d59b81b8b6f263679bc52e66b04835817"}
   112  {"fix":"`create` runs without `--wait`; the strict parser (JSON `id` must be one UUID) saves the id to `intent.json` and `create.raw.txt` at once. A per-clip flock (`.broll.lock`) serialises runs. State machine `probed -> reserved -> creating -> created -> checked/registered`. A re-run in `creating` looks t","id":"P07-B1","package":"P07","severity":"BLOCK","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"broll.py:250 `create --wait` before the job id is saved; timeout, retry and concurrency submit twice","verdict":"REAL"}
   113  {"fix":"`reserve` books the probed credits through `spend.gate` (`job_id=reserve-<intent_id>`) before `create`. On the id, `bind_ledger` supersedes the reservation with the real row `higgsfield:<job id>` (`store.correct`). Package and weekly caps are checked at reservation, so a refusal happens before any j","id":"P07-B2","package":"P07","severity":"BLOCK","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"broll.py:241 no credit reservation before the job exists","verdict":"REAL"}
   114  {"fix":"New `stills/procs.py`: `run` uses `envsafe.tool_env()`, `clean_run` uses `envsafe.clean_env` with only the named keep list and returns the real sanitation report. Every subprocess in stills (ffmpeg, ffprobe, curl, tesseract, agent-browser, higgsfield, jev-decide) goes through it; callers may not pas","id":"P07-B3","package":"P07","severity":"BLOCK","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"jevlib.py:33 subprocesses inherit the full process variables (HG4)","verdict":"REAL"}
   115  {"fix":"`build.beat_problems` runs HG7 (price, withheld name, banned phrases) over every beat string, alt text and layout variable before any file is written; `BuildRefused` makes `cmd_build` exit 1. After rendering, a post-render QC (`build-qc.json`) checks bounds and overflow on the real DOM.","id":"P07-B4","package":"P07","severity":"BLOCK","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"build.py:64 build does not enforce HG7","verdict":"REAL"}
   116  {"fix":"`COVER_VARS` allow-list with a type and range per variable; `checked_vars` raises `UnsafeSource` on anything else (no `;`, `{`, `url(`, `<`, `$`, quotes). The audit script now counts pseudo-element generated text and fails the file.","id":"P07-B5","package":"P07","severity":"BLOCK","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"render.py:118 cover vars are raw CSS (injection, pseudo-element `$49`)","verdict":"REAL"}
   117  {"fix":"`check_jev` recomputes: PNG and readback sha256 equal the stored hashes, probabilities are finite floats in [0,1] and sum to 1, the pass is derived from the distribution (0.6 floor, negative control rejected), ffmpeg version must match. Stored `passed` is never read.","id":"P07-B6","package":"P07","severity":"BLOCK","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"check.py:185 readback trusts stored `passed` and probability","verdict":"REAL"}
   118  {"fix":"`judge_frames(..., has_audio, meta_problems)` fails the verdict on an audio stream, a wrong size or a wrong duration; `jev-frames.json` and the manifest `hg6` block record `has_audio` and the limits.","id":"P07-B7","package":"P07","severity":"BLOCK","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"broll.py:279 audio blocks registration only, not the HG6 verdict","verdict":"REAL"}
   119  {"fix":"`NAME_RE` (`[a-z0-9][a-z0-9-]{0,39}`), containment check against `assets/generated/`, symlink refusal.","id":"P07-W1","package":"P07","severity":"WARN","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"broll.py:224 `--name` path traversal","verdict":"REAL"}
   120  {"fix":"Probe files are written in `x` mode to a fresh name; `intent.json` carries `prompt_sha256` and a changed prompt cannot reuse a booked folder; `bind_record` refuses a job whose prompt, model or params differ; legacy folders are adopted only when the job matches the prompt.","id":"P07-W2","package":"P07","severity":"WARN","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"broll.py:233 resume overwrites the probe, checks headroom first, no prompt binding","verdict":"REAL"}
   121  {"fix":"Each judgment stores the alt text hash, the DOM text hash, the question and the options; `check_jev` recomputes all of them, so a changed alt text invalidates its judgment.","id":"P07-W3","package":"P07","severity":"WARN","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"check.py:195 alt judgments bind only the PNG hash","verdict":"REAL"}
   122  {"fix":"The numbers gate is always on and covers slides, covers and alt text. Claims are `{role, nth, text, fact, label}`; `facts.check_bindings` matches whole numbers (digits and number words) in the named run, computes the fact from the review files and requires the label next to it.","id":"P07-W4","package":"P07","severity":"WARN","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"check.py:139 facts gate optional, substring matching, covers excluded","verdict":"REAL"}
   123  {"fix":"`check_title_zone` checks the block and every text run of the title, plus clearance from the graphic.","id":"P07-W5","package":"P07","severity":"WARN","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"check.py:88 centre-zone checks the block, not the runs","verdict":"REAL"}
   124  {"fix":"The CSS gate multiplies in opacity and alpha; `pixels.run_contrast` measures the PNG itself (97th percentile text pixel against the median of a ring around the run), so gradients and glows count. `check_ocr` reads each PNG with tesseract and requires the headline, no extra number and no HG7 term.","id":"P07-W6","package":"P07","severity":"WARN","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"check.py:105 contrast ignores alpha and background","verdict":"REAL"}
   125  {"fix":"`write_manifest` records per-file layout and template hashes, the font faces loaded, and `procs.tool_versions` (ffmpeg, ffprobe, agent-browser, tesseract; the b-roll manifest adds higgsfield and curl).","id":"P07-W7","package":"P07","severity":"WARN","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"build.py:112 manifest omits layouts, fonts and tool versions","verdict":"REAL"}
   126  {"fix":"36 new tests: `FakeHF` and `FakeMedia` drive the whole run (success, timeout, bad output, failed job, locked folder, cap, audio, size, legacy adoption). `distribution_problems` and `judge_frames` reject NaN, None, out-of-range and bad sums.","id":"P07-W8","package":"P07","severity":"WARN","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"test_stills.py:178 no run or failure-sequence tests; NaN accepted","verdict":"REAL"}
   127  {"fix":"`runlog` call ids are `c` plus 20 hex characters (never a long digit run). `secrets_scan` keeps a narrow allowance for the historical `:call:<19 digits>` ids already in `runs.jsonl`, so old rows stay scannable.","id":"P07-W9","package":"P07","severity":"WARN","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"runlog.py:56 nanosecond call ids trip the Luhn secret scanner","verdict":"REAL"}
   128  {"fix":"The stale `blind/still/verdicts.json` no longer exists (folder empty), so nothing stale stands in for a panel. Round 3 (2026-11-19): the panel now runs. A plain matched comparison carousel and covers set and three slop controls were built locally for `blind/still/carousel` and `blind/still/covers` (","id":"P07-W10","package":"P07","severity":"WARN","source":"08-audit/reviews/P07-fixes.md","status":"partial","title":"verdicts.json:3 F1 panel waiting and stale","verdict":"PARTIAL"}
   129  {"fix":"Fixed in the fix loop of cluster 4 (2026-11-19): the product film (v1 and v2) now plays `broll-01` as the hook of every format, and `USE.md` records that use (it still says the Day 1 film does not use it). The file is written once by `stills broll` and is never overwritten by a re-run, so the record","id":"P07-W11","package":"P07","severity":"WARN","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"USE.md:3 E4 clip not yet used in a film","verdict":"Real"}
   130  {"complete":true,"exit":0,"final_answer":true,"id":"P08-sol","kind":"review","model_ok":true,"package":"P08","read_only":true,"source_bound":false,"source_reason":"no confirmation record","transcript":"08-audit/reviews/P08-sol.md","transcript_sha256":"b58f68aaf89ba9db992edd92ddda7d1123fda31f7cc06fd1cbf67608fa89b00d"}
   131  {"fix":"New `tick.py`. The only approval is a person's reply `approve <12 hex>` in the allowlisted Slack thread (`05-brand/people.json`, gate `claim`). The digest binds version, the three film SHA-256s and the claims table body. `tick apply` records it; `tick verify` re-reads the thread on every check. The ","id":"P08-B1","package":"P08","severity":"BLOCK","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`claims.py:75` The human tick came from free fields in `claims-tick.json`; v2 reused v1's tick, not bound to the revised bytes.","verdict":"Real."}
   132  {"fix":"`claims.validate_md` parses both tables. Claim rows must equal the registered `CLAIMS` with evidence recomputed from fidelity, never the word in the file. Line rows must equal every on-screen line of the plan with its claim ids. `validate_plan` fails an unknown or missing claim id and a `|` in a lin","id":"P08-B2","package":"P08","severity":"BLOCK","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`qc.py:100` Claims validation was a text search; \"evidence ok\" and any `- [x]` passed; an unknown claim ID passed.","verdict":"Real."}
   133  {"fix":"`jevcheck` schema `product-jev-2`: every version x format x scene with a capture (24 pairs). `validate` rebuilds the frames, recomputes image digests and prompt hashes, requires a matching successful `jev-mcp` call in `data/runs.jsonl`, checks the distribution, the 0.5 threshold, distinct film picks","id":"P08-B3","package":"P08","severity":"BLOCK","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`qc.py:95` Jev validation trusted `passed` and a public film hash; zero pairs passed; only v1 16:9 covered; no provenance.","verdict":"Real."}
   134  {"fix":"`qc.version_checks` runs the same artifact checks on v1 and v2 (ids prefixed `v2.`): container, loudness, label, safe zone, HG7 frames, record hash, media, fidelity, claims.","id":"P08-B4","package":"P08","severity":"BLOCK","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`qc.py:73` v2 got no HG7 frame scan, safe-zone check, record-hash check or claims validation.","verdict":"Real."}
   135  {"fix":"All checks go through `procs` (cleaned env). `tick.post_request` was also moved to `procs.run`.","id":"P08-B5","package":"P08","severity":"BLOCK","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`checks.py:199` HG7 OCR ran ffmpeg and tesseract with the inherited environment (HG4).","verdict":"Real."}
   136  {"fix":"`check_destination`: loopback or an origin a person lists in `demo-origins.json` (shipped empty). `preflight` before the first click: status 200, no redirect, the invented tenant marker, a served build ID.","id":"P08-B6","package":"P08","severity":"BLOCK","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`capture.py:131` Capture accepted any URL and clicked Save draft and Approve and queue.","verdict":"Real."}
   137  {"fix":"`safe_target` rejects `..`, `.`, empty, backslash, NUL and percent-encoded segments and anything that resolves outside the mirror. Rejected references go to `rejected-refs.json`.","id":"P08-B7","package":"P08","severity":"BLOCK","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`capture.py:186` Mirrored paths allowed traversal (`/_next/../../outside`).","verdict":"Real."}
   138  {"fix":"The required states come from the delivered scenes. A missing receipt fails all its behaviours and stays counted.","id":"P08-B8","package":"P08","severity":"BLOCK","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`fidelity.py:78` Missing receipts left the denominator (removing three gave 9/9).","verdict":"Real."}
   139  {"fix":"Receipts record `served_build_id`, `served_html_sha256`, `git_head`, `source_clean`. Source evidence uses `git show <recorded head>`, never the working tree. `build_problems` fails on any gap or a served/local mismatch.","id":"P08-W1","package":"P08","severity":"WARN","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`capture.py:76` Build provenance came from the local checkout; toast evidence read current source.","verdict":"Real."}
   140  {"fix":"`scene_hash` includes hook media bytes and `render_deps_hash` (font bytes, template, renderer, encode recipe). `bed_recipe` hashes `music.py` plus the exact length.","id":"P08-W2","package":"P08","severity":"WARN","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`plan.py:173` Scene hashes omitted fonts and renderer; audio cache keyed by rounded length.","verdict":"Real."}
   141  {"fix":"`timeline_problems`; `identity_report` fails on mismatched ids, bad timelines and frame-count mismatches. `revise.changed_between` derives the set from both plans.","id":"P08-W3","package":"P08","severity":"WARN","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`checks.py:176` `zip` truncation; v2 timelines not validated; changed set not derived.","verdict":"Real."}
   142  {"fix":"Regenerated (`product-identity-2`, binds both film digests); `diff.md` regenerated. `revise` re-renders only changed scenes (`force_ids`). `qc` recomputes identity from the shipped films.","id":"P08-W4","package":"P08","severity":"WARN","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`v2/identity.json:14` Saved identity contradicted the films.","verdict":"Real; cause: a forced re-render is not bit-deterministic."}
   143  {"fix":"OCR word-box geometry of the hook caption at four moments (`hook_geometry`).","id":"P08-W5","package":"P08","severity":"WARN","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`checks.py:153` Safe-zone QC skipped hook scenes.","verdict":"Real."}
   144  {"fix":"Manifest, rights, disclosure and job IDs come from `hook_media_record`. Footage inputs carry digests; rights say \"NOT cleared\"; a consent item H2 opens. `media_checks` compares declarations with the actual media.","id":"P08-W6","package":"P08","severity":"WARN","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`build.py:134` After a footage swap, rights and manifest still named broll-01.","verdict":"Real."}
   145  {"fix":"Each child runs in its own session; on timeout SIGTERM, grace, SIGKILL to the group, then reap.","id":"P08-W7","package":"P08","severity":"WARN","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`procs.py:15` A timeout killed only the immediate child.","verdict":"Real."}
   146  {"fix":"New `tests/test_gates.py`: one failing input per gate above.","id":"P08-W8","package":"P08","severity":"WARN","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`tests/test_product.py:361` Tests were string checks with no negative test per gate.","verdict":"Real."}
   147  {"complete":true,"exit":0,"final_answer":true,"id":"P09-sol","kind":"review","model_ok":true,"package":"P09","read_only":true,"source_bound":false,"source_reason":"no confirmation record","transcript":"08-audit/reviews/P09-sol.md","transcript_sha256":"630881ec799992a45e845453171f99a57388e4eb58894ae54e6fab1b3d245ad4"}
   148  {"fix":"`gate/runner.py` routes sends through `sendflow.run` (see above)","id":"P09-B1","package":"P09","severity":"BLOCK","source":"08-audit/reviews/P09-fixes.md","status":"fixed","title":"`engine send` bypassed the mail guard (suppression, warm-up, cold preflight, sequence)","verdict":"real"}
   149  {"fix":"`sendflow.run` holds `store.writer_lock()` around reconcile, guard, `actions.run` and the record. New `receipt_sends`, `sent_rows`, `reconcile` rebuild missing sent rows from `send.receipt` audit rows (digest, approval_id). Cold DNS preflight runs before the lock","id":"P09-B2","package":"P09","severity":"BLOCK","source":"08-audit/reviews/P09-fixes.md","status":"fixed","title":"Guard check and send were not atomic; a crash after send lost the record, so a rerun could send twice","verdict":"real"}
   150  {"fix":"`claims.json` now needs `eml_sha256`, `covers`, `not_claims`. `review.bind_check` rejects a hash mismatch, uncovered sentences and claims whose cover text is absent. `engine email review` includes `claims_bound_to_messages` in the overall result","id":"P09-W3","package":"P09","severity":"WARN","source":"08-audit/reviews/P09-fixes.md","status":"fixed","title":"Claims were not bound to the message bytes; a claim could cover text it did not check","verdict":"real"}
   151  {"fix":"`claimcheck.sol_fingerprint` (prompt, claim, covers, evidence id/url/quote); `merge` is strict and treats a missing or different fingerprint as unchecked","id":"P09-W4","package":"P09","severity":"WARN","source":"08-audit/reviews/P09-fixes.md","status":"fixed","title":"Stale Sol verdicts were reused after the claim or evidence changed","verdict":"real"}
   152  {"fix":"Pass needs Sol exactly `supported` with a matching fingerprint and Jev p >= 0.5. cold-b-2 was reworded because it was only partial","id":"P09-W5","package":"P09","severity":"WARN","source":"08-audit/reviews/P09-fixes.md","status":"fixed","title":"A Sol \"partial\" verdict passed","verdict":"real"}
   153  {"fix":"Page, `claims.md` C20, `evidence.md` E23, `index.html` and `schema.jsonld` rebuilt: \"Step 1 of the work is a paid read-only check: five hours on your own systems, a live sample, a written go or no-go and a fixed quote.\" No price (price not approved)","id":"P09-W6","package":"P09","severity":"WARN","source":"08-audit/reviews/P09-fixes.md","status":"fixed","title":"CRM page said the free call \"includes\" a paid assessment","verdict":"real"}
   154  {"fix":"`rules.subject_and_body` feeds E08, E09 and E13; E09 also catches the word \"price\" and currency. Subjects and messages reworded (\"founding offer\")","id":"P09-W7","package":"P09","severity":"WARN","source":"08-audit/reviews/P09-fixes.md","status":"fixed","title":"Subjects could carry a promise or price that E08/E09 did not see","verdict":"real"}
   155  {"fix":"`split_body` returns tail lines (`extra`); E03 and E05 count them","id":"P09-W8","package":"P09","severity":"WARN","source":"08-audit/reviews/P09-fixes.md","status":"fixed","title":"An ask after the signature escaped the one-ask and length rules","verdict":"real"}
   156  {"fix":"E17 needs explicit `X-ZS-Step` in 1-3, a segment in `06-templates/email/segments.json` whose kind equals `X-ZS-Kind`, and a step within that segment. Missing file fails. `proof.make_root` copies `segments.json`","id":"P09-W9","package":"P09","severity":"WARN","source":"08-audit/reviews/P09-fixes.md","status":"fixed","title":"E17 accepted a missing or wrong step and segment","verdict":"real"}
   157  {"fix":"`tracker.import_capture` needs exactly one non-blank answer per requested prompt; others become `missing` rows (never a score of 0)","id":"P09-W10","package":"P09","severity":"WARN","source":"08-audit/reviews/P09-fixes.md","status":"fixed","title":"The AEO tracker accepted blank, duplicate or absent UI captures as answers","verdict":"real"}
   158  {"fix":"`commit.canonical_mailbox` and `canonical_tag`; `suppress.add` stores the canonical tag; `check` matches by ref, canonical, exact and legacy tags","id":"P09-W11","package":"P09","severity":"WARN","source":"08-audit/reviews/P09-fixes.md","status":"fixed","title":"A plus-alias or dotted Gmail address escaped the suppression list","verdict":"real"}
   159  {"fix":"Recursive SPF walk: include and redirect, 10-lookup limit, loop detection, `ip4`/`ip6`, duplicate tags","id":"P09-W12","package":"P09","severity":"WARN","source":"08-audit/reviews/P09-fixes.md","status":"fixed","title":"SPF check ignored include, redirect and lookup limits","verdict":"real"}
   160  {"fix":"Multiple DMARC records fail; fallback to the organizational domain; policy parsed from tags","id":"P09-W13","package":"P09","severity":"WARN","source":"08-audit/reviews/P09-fixes.md","status":"fixed","title":"DMARC check accepted several records and had no organizational-domain fallback","verdict":"real"}
   161  {"fix":"Key must parse: RSA >= 1024 bits (DER), ed25519 32 bytes; revoked or empty `p=` rejected","id":"P09-W14","package":"P09","severity":"WARN","source":"08-audit/reviews/P09-fixes.md","status":"fixed","title":"DKIM check accepted any non-empty `p=`","verdict":"real"}
   162  {"complete":true,"exit":0,"final_answer":true,"id":"P10-sol","kind":"review","model_ok":true,"package":"P10","read_only":true,"source_bound":false,"source_reason":"no confirmation record","transcript":"08-audit/reviews/P10-sol.md","transcript_sha256":"dcd66cd8039820be50c44df1ff7cddd04cd5b43b74a43f60037f5acd024febd7"}
   163  {"fix":"The sealed key now holds `judge_pack_sha256` for every judge folder and a `brief_sha256`. `lock_ballot` checks the folder digest against pack.json. `open_key` and `check_pack` compare the folder hash, roster, brief hash and each label's files (against `key[\"items\"][role][\"shown\"]`) with the sealed c","id":"P10-B1","package":"P10","severity":"BLOCK","source":"08-audit/reviews/P10-fixes.md","status":"fixed","title":"Judge inputs not bound to the sealed key","verdict":"Real"}
   164  {"fix":"`open_key` verifies the sealed roster first. It needs a lock for every sealed judge, or a narrow event with a valid MAC (HMAC under the escrow secret; `ledger.jsonl` rows for lock, narrow and open carry `_event_mac`). An empty expected list with no locks leaves the key sealed. It checks lock MACs, b","id":"P10-B2","package":"P10","severity":"BLOCK","source":"08-audit/reviews/P10-fixes.md","status":"fixed","title":"The key opens with no locks","verdict":"Real"}
   165  {"fix":"Role-named item copies and source snapshots now live in `escrow_dir()/<pack_id>.stage/{items,source-snapshot}` (git-ignored `.escrow/`), not in `sealed/`. A failed build removes the stage (`_discard`). 30 legacy `sealed/items` and `sealed/source-snapshot` dirs under `08-audit` were deleted; they wer","id":"P10-B3","package":"P10","severity":"BLOCK","source":"08-audit/reviews/P10-fixes.md","status":"fixed","title":"Plaintext role copies inside the pack","verdict":"Real"}
   166  {"fix":"`validate_ballot` needs typed `at` (position), `note` (string, 8+ chars, 2+ words), `saw`, `last_third`, `last_third_at`. `position_fraction` resolves a position against the item: a text line number, \"line N\" or an exact quote of 10+ chars; a frame index, \"NNN.png\", a time such as \"t=12s\" or a regio","id":"P10-B4","package":"P10","severity":"BLOCK","source":"08-audit/reviews/P10-fixes.md","status":"fixed","title":"Untyped citations","verdict":"Real"}
   167  {"fix":"`summarize_types()` revalidates every cached pack with `check_pack`, lists the required examples per type (`04-agents/judges/required-examples.json`), and reports missing and failing examples. A failed example is not replaced by a newer pass of a different example; a later revision of the same examp","id":"P10-B5","package":"P10","severity":"BLOCK","source":"08-audit/reviews/P10-fixes.md","status":"fixed","title":"Summary hides failures","verdict":"Real"}
   168  {"fix":"`check_pack(..., registry=None)` fails when a judge's family in the pack differs from the registry. `active_judges` recomputes from history and the current registry (backend, model, family fingerprint). The probe doc is bound to registry family, model and backend (`probe_matches`); probe records now","id":"P10-W1","package":"P10","severity":"WARN","source":"08-audit/reviews/P10-fixes.md","status":"fixed","title":"runs.py:229 registry drift","verdict":"Real"}
   169  {"fix":"The judge CLI runs under a `sandbox-exec` profile that denies file-read and file-write of the engine root (`sandbox_profile`, `sandbox_wrap`; `ZS_JUDGE_SANDBOX=0` turns it off; skipped only when the judge cwd is inside the root, which tests use). Per-CLI hardening in `make_runner`: claude gets `--st","id":"P10-W2","package":"P10","severity":"WARN","source":"08-audit/reviews/P10-fixes.md","status":"partial","title":"panel.py:79 judge sandbox","verdict":"Real, partly closed"}
   170  {"fix":"`video_evidence_problems` is enforced in `build_pack` when type is video: at least 6 frames, numeric increasing timestamps, first frame at 1.0 s or earlier, max gap 8 s, transcript of 12+ words. Run candidate and comparison items need a timed .vtt reaching the last frame minus 8 s. An mp4 needs 3-18","id":"P10-W3","package":"P10","severity":"WARN","source":"08-audit/reviews/P10-fixes.md","status":"fixed","title":"core.py:255 video evidence","verdict":"Real"}
   171  {"fix":"A judge is active only after its last 3 calibration runs under the same fingerprint (backend, model, family) were all valid. Failed runs stay in `calibration-history.jsonl`, so a judge cannot be re-rolled until it passes. `calibrate_type(..., repeat=3)` loops `calibrate_once`; `calibration.json` is ","id":"P10-W4","package":"P10","severity":"WARN","source":"08-audit/reviews/P10-fixes.md","status":"fixed","title":"runs.py:190 reroll eligibility","verdict":"Real"}
   172  {"fix":"`seal_key` writes a `GITIGNORE` (`.escrow/`, `calibration-*/judges/`, `calibration-*/ballots/`) when missing, and `08-audit/judge-runs/.gitignore` holds the same patterns.","id":"P10-W5","package":"P10","severity":"WARN","source":"08-audit/reviews/P10-fixes.md","status":"fixed","title":"core.py:483 private anchors committable","verdict":"Real"}
   173  {"fix":"`lint_text` and `redact_text` use `_ATTR_KEYS` / `_ATTRIBUTION` to catch \"model: X\", \"written by X\" and similar attribution forms. Ordinary sentences are untouched.","id":"P10-W6","package":"P10","severity":"WARN","source":"08-audit/reviews/P10-fixes.md","status":"fixed","title":"core.py:125 lint attribution","verdict":"Real (found during the review)"}
   174  {"complete":true,"exit":0,"final_answer":true,"id":"P11-sol","kind":"review","model_ok":true,"package":"P11","read_only":true,"source_bound":false,"source_reason":"no confirmation record","transcript":"08-audit/checks/reviews/transcripts/P11-sol.md","transcript_sha256":"455a52b112c224944e89187b69619a5a438b0b5fb56fa8cbcea7a08825f4b48e"}
   175  {"fix":"","id":"P11R-B1","package":"P11","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"measure/cli.py:13]: The scheduler invokes `measure run --due` and `learn weekly`; both CLIs reject these commands with exit 2. The scheduler test stops at the earlier cut failure, masking these P11 failures. Fix: implement the scheduled com","verdict":"rerun finding, no fix recorded"}
   176  {"fix":"","id":"P11R-B2","package":"P11","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"learn/review.py:279]: Review files are overwritten before checking whether the week was decided. A probe rewrote the approved content while returning the existing decision IDs. Fix: check decisions before writing and preserve approved bytes","verdict":"rerun finding, no fix recorded"}
   177  {"fix":"","id":"P11R-B3","package":"P11","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"learn/spotcheck.py:176]: Spot checking validates Monday views only and ignores `dashboard.json` values. With a clean positive control, changing Monday lifts to `99.99` or a JSON value to `999` still passed. Fix: compare every reported figur","verdict":"rerun finding, no fix recorded"}
   178  {"fix":"","id":"P11R-W1","package":"P11","severity":"WARN","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"learn/dashboard.py:188]: Totals count readings rather than unique post snapshots. An agreeing second source increased Instagram views from 76,342 to 84,219 without adding a post. Fix: select one reconciled value per post, window and metric ","verdict":"rerun finding, no fix recorded"}
   179  {"fix":"","id":"P11R-W2","package":"P11","severity":"WARN","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"learn/join.py:65]: Only the first reading supplies metrics. A later nonconflicting reading containing a previously missing hold value leaves hold unavailable. Fix: reconcile complementary readings per metric while retaining provenance and d","verdict":"rerun finding, no fix recorded"}
   180  {"fix":"","id":"P11R-W3","package":"P11","severity":"WARN","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"learn/lift.py:51]: Comparable posts are sorted by timestamp text rather than UTC time. Mixed offsets produced lift 1.308 instead of 1.545, changing the winner classification; the SQL recomputation repeats this error. Fix: sort both paths by","verdict":"rerun finding, no fix recorded"}
   181  {"fix":"","id":"P11R-W4","package":"P11","severity":"WARN","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"learn/review.py:140]: Weekly winners and losers include the entire post history. Advancing the clock two weeks returned identical winners; all rehearsal posts predate the reported week. Fix: define the weekly reporting cohort separately fro","verdict":"rerun finding, no fix recorded"}
   182  {"fix":"","id":"P11R-W5","package":"P11","severity":"WARN","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"learn/calibrate.py:43]: Calibration averages judges together, contrary to SPEC §5’s per-judge correlation. Opposing judges collapsed into an undefined panel correlation, concealing the negatively correlated judge. Fix: calculate each judge’","verdict":"rerun finding, no fix recorded"}
   183  {"fix":"","id":"P11R-W6","package":"P11","severity":"WARN","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"learn/review.py:149]: Each review designs a fresh experiment without reading previous experiments or results. Stop rules remain prose and previous changes are never revisited. Fix: report the existing experiment’s progress/result against it","verdict":"rerun finding, no fix recorded"}
   184  {"fix":"","id":"P11R-W7","package":"P11","severity":"WARN","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"learn/spotcheck.py:132]: The checker bypasses business-export validation. Invalid JSON raises `JSONDecodeError`, a JSON list raises `AttributeError`, and rejected negative values become mismatches instead of unavailable values. Fix: apply t","verdict":"rerun finding, no fix recorded"}
   185  {"fix":"","id":"P11R-W8","package":"P11","severity":"WARN","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"learn/dashboard.py:221]: Export staleness and validation problems are omitted from the rendered business tiles. Collection also ignores its supplied clock when loading the export. Fix: pass `now` to the loader and display stale/error reason","verdict":"rerun finding, no fix recorded"}
   186  {"fix":"","id":"P11R-W9","package":"P11","severity":"WARN","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"learn/dashboard.py:152]: With no citation observations, the headline reports `0` cited prompts while individual engines correctly report unavailable. Fix: make the headline unavailable until observations exist, with coverage shown separatel","verdict":"rerun finding, no fix recorded"}
   187  {"fix":"","id":"P11R-W10","package":"P11","severity":"WARN","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"measure/store.py:193]: A naive publication timestamp still crashes snapshots, joins and window closing. Such timestamps pass the shared schema; only ingestion handles them safely. Fix: validate publication times before window processing and","verdict":"rerun finding, no fix recorded"}
   188  {"fix":"","id":"P11R-W11","package":"P11","severity":"WARN","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"measure/parsers.py:247]: Valid JSON with an invalid outer shape is not handled. JSON `null` crashes all three JSON parsers with `TypeError`. Fix: validate root and collection types before iteration and return structured parse errors.","verdict":"rerun finding, no fix recorded"}
   189  {"fix":"","id":"P11R-W12","package":"P11","severity":"WARN","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"learn/verify.py:85]: H2 requires positive winner and loser counts, proposed experiments and an untuned calibration unconditionally. Valid empty weeks, running experiments and successful calibration at 30 posts therefore fail. Fix: separate ","verdict":"rerun finding, no fix recorded"}
   190  {"fix":"","id":"P11R-W13","package":"P11","severity":"WARN","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"learn/spotcheck.py:59]: SQL lift and Monday-view checks always query rehearsal tables, including for documented live builds. Fix: select the cohort from the report and use the corresponding tables consistently.","verdict":"rerun finding, no fix recorded"}
   191  {"fix":"","id":"P11R-W14","package":"P11","severity":"WARN","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"learn/cli.py:142]: Rights always identify rehearsal inputs, even for live builds, and the manifest registers no input hashes. Changes to source data cannot invalidate the manifest. Fix: register the actual input files and hashes, including ","verdict":"rerun finding, no fix recorded"}
   192  {"fix":"","id":"P11R-W15","package":"P11","severity":"WARN","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"manifest.json:8]: The bundle retains `h2_cmd_ok: true`, but its current spot check fails (`prod_assets`: page 2, SQL 4), and `spotcheck.json` no longer matches its manifest hash. Fix: regenerate the complete evidence bundle together and ver","verdict":"rerun finding, no fix recorded"}
   193  {"fix":"","id":"P11R-W16","package":"P11","severity":"WARN","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"learn/review.py:174]: Markdown escaping handles pipes and newlines but preserves raw HTML; shared-field and proposal text is also interpolated directly. Fix: escape HTML and active Markdown syntax in all untrusted values, with hostile-text ","verdict":"rerun finding, no fix recorded"}
   194  {"fix":"`measure/cli.py` gained `run --due` (closes due windows, reads, ingests). The week job in `ops/jobs.py` now runs `learn build` (a command that exists). The per-day cut step takes `{day}`; the brief job has a calendar quiet check. `ops/PIPELINE.md` updated","id":"P11R-B1","package":"P11R","severity":"BLOCK","source":"08-audit/reviews/P11R-fixes.md","status":"fixed","title":"The scheduler runs `measure run --due` and `learn weekly`; both CLIs rejected them with exit 2, and the scheduler test stopped at the earlier cut failure","verdict":"Real"}
   195  {"fix":"`learn/review.py write()`: if a person decided the week and the content hash is unchanged, nothing is written (`written: False`). If it changed, the new review goes to `monday.<sha8>.md` and `review.facts.<sha8>.json` with a new undecided row (`data.new_version_of_decided_review`); the decided bytes","id":"P11R-B2","package":"P11R","severity":"BLOCK","source":"08-audit/reviews/P11R-fixes.md","status":"fixed","title":"`review.write` overwrote a decided week's files and returned the old decision ids","verdict":"Real"}
   196  {"fix":"`learn/spotcheck.py` rewritten: every dashboard figure is compared across `dashboard.json` (id, value, display, kind), the page and its SQL; page figures missing from the JSON are flagged; Monday heading counts, views, hold and watch lifts and the facts lifts and classes are recomputed from SQLite, ","id":"P11R-B3","package":"P11R","severity":"BLOCK","source":"08-audit/reviews/P11R-fixes.md","status":"fixed","title":"Spot check read Monday views only: a Monday lift of 99.99 or a `dashboard.json` value of 999 still passed","verdict":"Real"}
   197  {"fix":"`learn/dashboard.py` and `spotcheck.py`: one reconciled value per post (MAX over agreeing rows of a window), then SUM; the SQL on each figure says so","id":"P11R-W1","package":"P11R","severity":"WARN","source":"08-audit/reviews/P11R-fixes.md","status":"fixed","title":"Totals counted readings, not post snapshots: an agreeing second source raised Instagram views from 76,342 to 84,219","verdict":"Real"}
   198  {"fix":"`learn/join.py`: first non-null per metric across rows, provenance kept, disputes still unavailable","id":"P11R-W2","package":"P11R","severity":"WARN","source":"08-audit/reviews/P11R-fixes.md","status":"fixed","title":"Only the first reading supplied metrics; a later non-conflicting reading with a missing hold stayed unavailable","verdict":"Real"}
   199  {"fix":"`learn/lift.py` sorts prior posts by `(parsed UTC datetime, id)`; `spotcheck.sql_lifts` orders by UTC datetime too","id":"P11R-W3","package":"P11R","severity":"WARN","source":"08-audit/reviews/P11R-fixes.md","status":"fixed","title":"Comparable posts sorted by timestamp text, not UTC time (lift 1.308 instead of 1.545)","verdict":"Real"}
   200  {"fix":"`learn/review.py cohort()`: live = posts whose 7d read arrived in the 7 days before `now`; rehearsal = the labelled replay set. Winners, losers, mixed, no-call and no-lift are filtered to it; the older posts stay as the baseline; `facts[\"cohort\"]` states the basis","id":"P11R-W4","package":"P11R","severity":"WARN","source":"08-audit/reviews/P11R-fixes.md","status":"fixed","title":"Weekly winners and losers covered the whole history","verdict":"Real"}
   201  {"fix":"`learn/calibrate.py`: `status` returns `by_judge` (pairs, needed, rho, tuned, line); each judge is \"not tuned\" under 30 of its own eligible posts; Monday shows a line per judge","id":"P11R-W5","package":"P11R","severity":"WARN","source":"08-audit/reviews/P11R-fixes.md","status":"fixed","title":"Calibration averaged the judges, hiding a negatively correlated judge","verdict":"Real"}
   202  {"fix":"`learn/experiments.py`: `running`, `as_facts`, `progress`, `progress_all` count a running experiment against its stop rule (6 posts per arm, end date, an arm at lift 0.6 or below on its first 3 posts); the review reports earlier experiments and keeps a running one instead of proposing a new one","id":"P11R-W6","package":"P11R","severity":"WARN","source":"08-audit/reviews/P11R-fixes.md","status":"fixed","title":"Each review designed a fresh experiment and never read earlier ones against their stop rules","verdict":"Real"}
   203  {"fix":"`spotcheck.py` uses `business.load` (the validated contract) for business figures","id":"P11R-W7","package":"P11R","severity":"WARN","source":"08-audit/reviews/P11R-fixes.md","status":"fixed","title":"The spot check bypassed the business-export contract (JSON error, list, negative values crashed or mismatched)","verdict":"Real"}
   204  {"fix":"`dashboard.py`: `business.load(root, now)`; tiles show STALE and a per-field reason; an \"Export problems\" paragraph lists the refusals","id":"P11R-W8","package":"P11R","severity":"WARN","source":"08-audit/reviews/P11R-fixes.md","status":"fixed","title":"Export staleness and validation problems were absent from the tiles; the loader ignored the page's clock","verdict":"Real"}
   205  {"fix":"`dashboard.py`: `cite_prompts_cited` is kind \"unavailable\" until a prompt is observed, with a `sql_zero` check; the \"of 20 prompts\" text is dropped","id":"P11R-W9","package":"P11R","severity":"WARN","source":"08-audit/reviews/P11R-fixes.md","status":"fixed","title":"With no citation observations the headline said 0 cited prompts","verdict":"Real"}
   206  {"fix":"`measure/windows.py valid_ts`; `measure/store.py close_windows` skips invalid times and returns `invalid_posts`, `snapshots` uses `valid_ts`; `learn/join.py` turns an invalid time into an orphan with the post id","id":"P11R-W10","package":"P11R","severity":"WARN","source":"08-audit/reviews/P11R-fixes.md","status":"fixed","title":"A naive publication time still crashed snapshots, joins and window closing","verdict":"Real"}
   207  {"fix":"`measure/parsers.py _collection()` checks the root and the collection type and returns a structured parse error","id":"P11R-W11","package":"P11R","severity":"WARN","source":"08-audit/reviews/P11R-fixes.md","status":"fixed","title":"JSON `null` (or another wrong root type) crashed all three JSON parsers","verdict":"Real"}
   208  {"fix":"`learn/verify.py`: live invariants are separate from the rehearsal demo; winner and loser counts must match the facts (an empty live week is valid); calibration is judged by eligible count, per judge; a running, stopped or done experiment is valid live","id":"P11R-W12","package":"P11R","severity":"WARN","source":"08-audit/reviews/P11R-fixes.md","status":"fixed","title":"H2 demanded rehearsal-only facts (winners, losers, a proposed experiment, untuned calibration) on every build","verdict":"Real"}
   209  {"fix":"`spotcheck.py`: `sql_lifts(con, window, rehearsal=...)` and the store flag read from `facts[\"store\"]`; `dashboard.cte(rehearsal)`","id":"P11R-W13","package":"P11R","severity":"WARN","source":"08-audit/reviews/P11R-fixes.md","status":"fixed","title":"SQL lift and Monday checks always queried the rehearsal tables","verdict":"Real"}
   210  {"fix":"`learn/cli.py`: `input_files()`; rights built from the files that exist, with a rehearsal or live source text; every existing input is added with `mb.add_input` (source-rows, business-export); versioned monday and facts files are outputs","id":"P11R-W14","package":"P11R","severity":"WARN","source":"08-audit/reviews/P11R-fixes.md","status":"fixed","title":"Rights always named rehearsal inputs and the manifest registered no input hashes","verdict":"Real"}
   211  {"fix":"The whole bundle is regenerated together with `bin/engine learn build --rehearsal`, last, so the manifest hashes match the files and the `prod_assets` count matches `data/assets.jsonl` at that moment","id":"P11R-W15","package":"P11R","severity":"WARN","source":"08-audit/reviews/P11R-fixes.md","status":"fixed","title":"The bundle kept `h2_cmd_ok: true` while its spot check failed and `spotcheck.json` no longer matched its manifest hash","verdict":"Real"}
   212  {"fix":"`learn/review.py _md()` escapes HTML and active Markdown, keeps snake_case identifiers; `_cell` and `render_md` use it for every untrusted value","id":"P11R-W16","package":"P11R","severity":"WARN","source":"08-audit/reviews/P11R-fixes.md","status":"fixed","title":"Markdown escaping kept raw HTML; shared fields and proposal text went in unescaped","verdict":"Real"}
   213  {"fix":"`03-pipelines/measure/business.py`: whole-count and finite-amount validation, object check, 1 MB cap, dated `as_of` required, 8-day stale flag, every refusal gives a reason, never raises","id":"P11-F1","package":"P11","severity":"BLOCK","source":"08-audit/reviews/P11-fixes.md","status":"fixed","title":"`business.load` crashed on NaN, Infinity, a JSON list, a non-string `as_of`; 1.5 shown as \"1\"; no staleness","verdict":"Real (BLOCK)"}
   214  {"fix":"`parsers._tz` requires an IANA name (`zoneinfo`)","id":"P11-F2","package":"P11","severity":"WARN","source":"08-audit/reviews/P11-fixes.md","status":"fixed","title":"Timezone only checked for non-empty","verdict":"Real (WARN)"}
   215  {"fix":"`parse_tiktok_csv` returns `([], [error])`; `parse_file` uses `.get`","id":"P11-F3","package":"P11","severity":"BLOCK","source":"08-audit/reviews/P11-fixes.md","status":"fixed","title":"TikTok CSV with no capture time or timezone raised an uncaught `ParseError`","verdict":"Real (BLOCK)"}
   216  {"fix":"`parse_manual` requires `confirmation.ref` for those modes (fixture mode stays rehearsal-only)","id":"P11-F4","package":"P11","severity":"WARN","source":"08-audit/reviews/P11-fixes.md","status":"fixed","title":"Manual screenshot read counted with `confirmed=true` and mode `jev` or `human` but no `ref`","verdict":"Real (WARN)"}
   217  {"fix":"wrapped into an `orphans` entry with a reason; `check_windows` also guards it","id":"P11-F5","package":"P11","severity":"BLOCK","source":"08-audit/reviews/P11-fixes.md","status":"fixed","title":"`store.ingest` crashed on a post with a naive `posted_at`","verdict":"Real (BLOCK)"}
   218  {"fix":"both `_now` use `windows.parse_ts` and exit with one clear line","id":"P11-F6","package":"P11","severity":"WARN","source":"08-audit/reviews/P11-fixes.md","status":"fixed","title":"`--now` with a naive time crashed with a traceback (both CLIs)","verdict":"Real (WARN)"}
   219  {"fix":"`demo` flag (default: rehearsal store) on `check_coverage`, `check_metric_fields`, `check_unavailable`, `check_windows`, `check_dedupe_and_conflicts`; every rule that applies to rows still applies live","id":"P11-F7","package":"P11","severity":"BLOCK","source":"08-audit/reviews/P11-fixes.md","status":"fixed","title":"H1 demanded the rehearsal anomalies (stray, missed, conflict, unavailable, 10 posts) on a live store, so live H1 could never pass","verdict":"Real (BLOCK)"}
   220  {"fix":"`experiments.METRIC_FOR` maps variable to metric; hypothesis, stop rule and the stored row name it; a platform without that read is left out, not swapped","id":"P11-F8","package":"P11","severity":"WARN","source":"08-audit/reviews/P11-fixes.md","status":"fixed","title":"The experiment hypothesis always said \"3-second-hold lift\" and the stop rule named no metric","verdict":"Real (WARN)"}
   221  {"fix":"key now holds a hash of `monday.md` (without its \"computed at\" time) and of the experiment wording; a changed proposal supersedes the undecided one; a decided week is never proposed over","id":"P11-F9","package":"P11","severity":"WARN","source":"08-audit/reviews/P11-fixes.md","status":"fixed","title":"Reviews row keyed by week only: a changed Monday review was silently dropped, and a stale experiment kept old wording","verdict":"Real (WARN)"}
   222  {"fix":"`review._cell`","id":"P11-F10","package":"P11","severity":"WARN","source":"08-audit/reviews/P11-fixes.md","status":"fixed","title":"Markdown table cells did not escape `|` or line breaks","verdict":"Real (WARN)"}
   223  {"fix":"`BRIEF8_FIRST` lives in `dashboard.py`; `business_first` and H2 both use it; H2 now needs an exact match","id":"P11-F11","package":"P11","severity":"WARN","source":"08-audit/reviews/P11-fixes.md","status":"fixed","title":"`dashboard.json` `business_first` listed `biz_attr_direct` instead of citations; verify read it from the same slice","verdict":"Real (WARN)"}
   224  {"fix":"`_q()` doubles single quotes","id":"P11-F12","package":"P11","severity":"WARN","source":"08-audit/reviews/P11-fixes.md","status":"fixed","title":"SQL strings in `dashboard.json` interpolated the engine name unescaped","verdict":"Real (WARN)"}
   225  {"fix":"`network_refs()`: also `src`, `href`, `action`, `srcset`, `@import`, `url()` other than `data:`, link, form, iframe, object, meta refresh. Build and H2 share it. Inlined base64 fonts do not trip it","id":"P11-F13","package":"P11","severity":"WARN","source":"08-audit/reviews/P11-fixes.md","status":"fixed","title":"No-network check only matched `https?://` and `<script`","verdict":"Real (WARN)"}
   226  {"fix":"12 tests added (measure 20 to 32, learn 20 to 29); the orphan test now asserts the named join check fails","id":"P11-F14","package":"P11","severity":"WARN","source":"08-audit/reviews/P11-fixes.md","status":"fixed","title":"Missing tests: empty store, malformed export, escaping, manual ref, bad timezone, calibration at 30 pairs, YouTube hold not inferred; orphan test matched loosely","verdict":"Real"}
   227  {"fix":"Brand template is dark; the approved design is kept unchanged","id":"P11-F15","package":"P11","severity":"WARN","source":"08-audit/reviews/P11-fixes.md","status":"false","title":"Dashboard is dark only","verdict":"False"}
   228  {"fix":"A fixed path means no caller can point the engine at another file; read-only","id":"P11-F16","package":"P11","severity":"WARN","source":"08-audit/reviews/P11-fixes.md","status":"false","title":"Business export path is fixed, not an argument","verdict":"False (by design)"}
   229  {"fix":"The review states it is organic, small numbers and a pointer, not proof; nothing is applied; calibration stays \"not tuned\" under 30","id":"P11-F17","package":"P11","severity":"WARN","source":"08-audit/reviews/P11-fixes.md","status":"false","title":"Small-n winners and losers are proposed with 2 posts","verdict":"False"}
   230  {"fix":"A person decides outside this package; the analyst only writes `proposed` rows and leaves `decided_by` empty","id":"P11-F18","package":"P11","severity":"WARN","source":"08-audit/reviews/P11-fixes.md","status":"false","title":"`decided_by` is not gated by the learn code","verdict":"False"}
   231  {"fix":"Correct: a published post with a closed window and no read or missed row is a defect; `measure close-windows` fills it","id":"P11-F19","package":"P11","severity":"WARN","source":"08-audit/reviews/P11-fixes.md","status":"false","title":"The orphan side effect (a post with no metrics) fails more than the join check in H1","verdict":"False"}
   232  {"complete":true,"exit":0,"final_answer":true,"id":"P12-sol","kind":"review","model_ok":true,"package":"P12","read_only":true,"source_bound":false,"source_reason":"no confirmation record","transcript":"08-audit/reviews/P12-sol.md","transcript_sha256":"7d65fd4afbc2f731ad31b803761cdb8c8e2320b80b68dcfd70c789492f6bf45b"}
   233  {"fix":"`capture_pilot.py all` needs a strict check first, runs each receipt with crash capture, and on any FAIL calls `close_pilot`: `pilot.py stop`, then reads back status, tailnet route and port, writes receipt g. Exit 1 on FAIL","id":"P12-B1","package":"P12","severity":"BLOCK","source":"08-audit/reviews/P12-fixes.md","status":"fixed","title":"capture_pilot:339 receipt d records api.anthropic.com traffic, capture goes on","verdict":"Real"}
   234  {"fix":"`env=envsafe.tool_env()` on the alert subprocess; same for every subprocess in `plist.py`","id":"P12-B2","package":"P12","severity":"BLOCK","source":"08-audit/reviews/P12-fixes.md","status":"fixed","title":"ops/alert.py:50 zs-slack child inherits parent environment","verdict":"Real"}
   235  {"fix":"`decide(argv, env)` refuses the turn (exit 3, audit row `refused`, result event) before any child exists when the config-dir settings.json, any `--settings` file or inline JSON holds a credential key; unreadable settings also refuse","id":"P12-B3","package":"P12","severity":"BLOCK","source":"08-audit/reviews/P12-fixes.md","status":"fixed","title":"claude_capped:217 credential settings audited only; `--settings` file ignored","verdict":"Real"}
   236  {"fix":"`evaluate(obs, strict)` is pure and checks 29 conditions: wrapper path, 4 allowed instance variables with no billing prefix, no other instance with a billing variable, token cap bound, audit path, exactly one MCP server (command, args, envKeys) in API and config file, QA deny of all 3 send tools, cl","id":"P12-B4","package":"P12","severity":"BLOCK","source":"08-audit/reviews/P12-fixes.md","status":"fixed","title":"pilot:314 `check` misses wrapper path, extra MCP, instance billing vars, QA denials; absent evidence passes","verdict":"Real (reproduced as 23/23 pass)"}
   237  {"fix":"aeo step is `aeo track --record`; digest step is `digest build --post`","id":"P12-B5","package":"P12","severity":"BLOCK","source":"08-audit/reviews/P12-fixes.md","status":"fixed","title":"ops/jobs.py:82 aeo and digest call unsupported commands","verdict":"Real"}
   238  {"fix":"The inert sink refuses undeclared fields and compact JSON over 180 chars; Content Chief soul says keep sends short. Receipt c sends two payloads that differ after char 200 and shows both refused","id":"P12-W6","package":"P12","severity":"WARN","source":"08-audit/reviews/P12-fixes.md","status":"fixed","title":"tool-summary.ts:72 approval card cuts input at 200 chars, Allow runs all","verdict":"Real. The pin is not editable"}
   239  {"fix":"Slot closes only when every step finished or is not built and at least one ran; unfinished steps keep the slot open and resume","id":"P12-W7","package":"P12","severity":"WARN","source":"08-audit/reviews/P12-fixes.md","status":"fixed","title":"runner:312 partial `not_built` advances the watermark","verdict":"Real"}
   240  {"fix":"`step_done` rows keyed by job, slot, input hash; a rerun skips done steps","id":"P12-W8","package":"P12","severity":"WARN","source":"08-audit/reviews/P12-fixes.md","status":"fixed","title":"runner:250 retry repeats finished steps","verdict":"Real"}
   241  {"fix":"`_reconcile` runs on every trigger from `ok` end rows; `rebuild_from_runs` returns watermark, `seen` and `inbox_hash`","id":"P12-W9","package":"P12","severity":"WARN","source":"08-audit/reviews/P12-fixes.md","status":"fixed","title":"runner:184 recovery only when the watermark is missing; `seen` and `inbox_hash` not rebuilt","verdict":"Real"}
   242  {"fix":"`apply` takes the lifecycle Lock, verifies `running_pid` and `owns_port`, runs strict check, closes the route on failure, returns nonzero on any failure; `start` returns 1 if the route fails","id":"P12-W10","package":"P12","severity":"WARN","source":"08-audit/reviews/P12-fixes.md","status":"fixed","title":"pilot:254 `apply` has no lock, no ownership check, returns 0 on failure","verdict":"Real"}
   243  {"fix":"Named GAP printed on every `check`; log check kept; PILOT.md says so. Residual risk: a person who opens the UI must set the opt-out first. The pilot opens no page","id":"P12-W11","package":"P12","severity":"WARN","source":"08-audit/reviews/P12-fixes.md","status":"fixed","title":"pilot:312 no \"posthog\" in the log does not prove analytics off","verdict":"Real, not enforceable. PostHog is client-side and the opt-ou"}
   244  {"fix":"`stream-json` is metered live; `json` and `text` run as one bounded `--output-format json` call (120 s, killpg) metered from result usage; other formats refused","id":"P12-W12","package":"P12","severity":"WARN","source":"08-audit/reviews/P12-fixes.md","status":"fixed","title":"claude_capped:238 plain `-p` unmetered","verdict":"Real"}
   245  {"fix":"`_run_child` starts a new session; `_terminate_group` kills and reaps the group before the lock is released","id":"P12-W13","package":"P12","severity":"WARN","source":"08-audit/reviews/P12-fixes.md","status":"fixed","title":"runner:154 timeout kills only the immediate child","verdict":"Real"}
   246  {"fix":"Baseline deltas, http 2xx on Allow, new row args equal the approved payload, nonce, pending cards denied in `finally`","id":"P12-W14","package":"P12","severity":"WARN","source":"08-audit/reviews/P12-fixes.md","status":"fixed","title":"capture_pilot:135 receipt c global counts, no argument check","verdict":"Real"}
   247  {"fix":"Calendar entries come from `slots.interval_times`; test asserts equality","id":"P12-N15","package":"P12","severity":"NIT","source":"08-audit/reviews/P12-fixes.md","status":"fixed","title":"ops/plist.py:38 inbox plist 32 triggers vs 31 slots","verdict":"Real"}
   248  {"file":"08-audit/checks/HG8.py","finding_ids":["R147","R508"],"fix":"`08-audit/checks/HG8.py` `empty_o_rebuild` runs two isolated copies of the engine tree in a temp folder (the real outputs are never touched). Copy A has no calendar, calendar page, manifest or review page and no audit folder: `plan build --no-themes` must exit 0 and rebuild a calendar equal to the r","id":"P13-HGb-8.1","package":"P13","severity":"BLOCK","source":"08-audit/reviews/P13-fixes.md","status":"fixed","title":"No rebuild from an empty O/","verdict":"REAL"}
   249  {"file":"08-audit/checks/K1.py","finding_ids":["R364"],"fix":"`03-pipelines/verify/ctx.py`: `Shared(root, run_id, acceptance)` takes the run name and `ctx.A` and `ctx.O` are `08-audit/<name>` and `07-outputs/<name>` (the name is a lower-case slug, anything else raises). `runner.paths`, `runner.clear_outputs` and `runner.run_all(name=)` use it, and `engine veri","id":"P13-K1-1","package":"P13","severity":"BLOCK","source":"08-audit/reviews/P13-fixes.md","status":"fixed","title":"receipt path hardcoded to acceptance-01 and lives inside ephemeral A/","verdict":"REAL"}
   250  {"file":"08-audit/checks/J1.py","finding_ids":["R179"],"fix":"`03-pipelines/ops/slack_read.py` and `bin/engine ops readback`: reads #agent-alerts with `conversations.history` (GET, read only, bot token from ZS Vault in a subprocess, never printed) and compares each sent receipt's ts and line with Slack's text. `J1.py` runs it as a part. Tests: `TestSlackReadba","id":"P13-J1-7","package":"P13","severity":"BLOCK","source":"08-audit/reviews/P13-fixes.md","status":"fixed","title":"a fabricated sent=true receipt is not read back from Slack","verdict":"REAL"}
   251  {"file":"08-audit/checks/K1.py","finding_ids":["R731","R362"],"fix":"'Ask every time' is read from bots.json and the serve regex rejects only enabling flags (earlier round). Analytics off has no server-side byte at this pin: searched, and `server/`, `shared/` and `electron/` hold no PostHog host or key, so the pilot server cannot send an event; the host, the token an","id":"P13-K1-13","package":"P13","severity":"BLOCK","source":"08-audit/reviews/P13-fixes.md","status":"fixed","title":"analytics off and 'Ask every time' never read from the pilot's settings; serve flag regex false-fails --no-tunnel","verdict":"REAL, named gap accepted"}
   252  {"file":"08-audit/checks/HG9.py","finding_ids":["R150","R509"],"fix":"Support is built, the records are not: `findings.confirmation()` reads `08-audit/reviews/confirm/Pnn-confirm.json` (a file-hash manifest plus a read-only gpt-6.1-sol transcript that prints `manifest@<16 hex>` and ends VERDICT: CLEAN), enforces that every listed file still hashes as recorded, and `co","id":"P13-HGb-9.3","package":"P13","severity":"BLOCK","source":"08-audit/reviews/P13-fixes.md","status":"open","title":"Package reviews are not bound to the current engine and gate file bytes","verdict":"REAL, open"}
   253  {"file":"03-pipelines/verify/findings.py","finding_ids":["R573"],"fix":"Same as P13-HGb-9.3: the reader and enforcer are in `03-pipelines/verify/findings.py` (`manifest_for`, `confirmation`, `source_bound` on each review row, `reviews_unbound` in the summary) with tests in `ConfirmationTests`; the 12 confirmation records are cluster 6's.","id":"P13-find-source-binding","package":"P13","severity":"BLOCK","source":"08-audit/reviews/P13-fixes.md","status":"open","title":"Review records are not bound to the reviewed file hashes or commit","verdict":"REAL, open"}
   254  {"file":"03-pipelines/verify/runner.py","finding_ids":["R223"],"fix":"Same as P13-HGb-8.1: the isolated empty-O/ rebuild parts are in HG8 and pass (see that row and the HG8 record).","id":"P13-run-hg8-empty","package":"P13","severity":"WARN","source":"08-audit/reviews/P13-fixes.md","status":"fixed","title":"HG8 does not rebuild the outputs from empty","verdict":"REAL"}
   255  {"file":"08-audit/checks/A1.py","finding_ids":["R001","R411","R233","R590"],"fix":"Every pinned tool (hyperframes via npx@0.9.70, ffmpeg, ffprobe, higgsfield, claude, codex, agy) is now run directly; whisper-cli is read from its realpath. Both doctor's installed value and the probed value must satisfy the lock pin under the lock's policy (claude/codex/agy are 'min' in the lock, so not strict equality) and must agree.","id":"P13-A1-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-A.md; 08-audit/checks/reviews/transcripts/audit-deepseek-A.md; 08-audit/checks/reviews/transcripts/audit-carbon-A.md; 08-audit/checks/reviews/transcripts/audit-grok-A.md","status":"fixed","title":"Tool versions (incl. claude/codex/agy) accepted from doctor's report; claude/codex/agy only needed ok:true","verdict":"Real"}
   256  {"file":"08-audit/checks/A1.py","finding_ids":["R238","R414"],"fix":"Each probe needs exit 0. Every version regex ends with a negative lookahead (?![\\w.\\-+]), so 9.0.2.1 or 9.0.2_1 no longer matches 9.0.2.","id":"P13-A1-2","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-carbon-A.md; 08-audit/checks/reviews/transcripts/audit-deepseek-A.md","status":"fixed","title":"ffmpeg/higgsfield probes ignored the exit code, and version regexes had no trailing boundary","verdict":"Real"}
   257  {"file":"08-audit/checks/A1.py","finding_ids":["R232"],"fix":"The check finds the large-v3-turbo entry safely and accepts '-' or '_'. It globs the model file on disk, then re-hashes it and checks its size against the lock's sha256 and byte count.","id":"P13-A1-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-A.md","status":"fixed","title":"Whisper model only name-checked in the lock; IndexError on empty files; hyphen names false-fail","verdict":"Real"}
   258  {"file":"08-audit/checks/A1.py","finding_ids":["R413"],"fix":"The check now requires a named 'tone-map' check in doctor's checks with answer yes or no that equals tone_map_supported. It also runs both HDR-to-SDR ffmpeg chains here and requires the same answer.","id":"P13-A1-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-A.md","status":"fixed","title":"Missing tone-map check defaulted to 'no' and passed","verdict":"Real"}
   259  {"file":"08-audit/checks/A1.py","finding_ids":["R234","R591"],"fix":"The check copies the golden project to a temp dir, renders it with hyperframes@0.9.70 and runs 'hyperframes diff' against golden.mp4 there, requiring exit 0, pass true and ssim frames > 0. Doctor's own golden record must also be status ok with integer frames > 0. The model hash and the tool probes from R591 are covered in A1-1 and A1-3. Measured run time is about 20 s.","id":"P13-A1-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-A.md; 08-audit/checks/reviews/transcripts/audit-grok-A.md","status":"fixed","title":"Golden diff accepted from doctor's embedded record without an independent run","verdict":"Real"}
   260  {"file":"08-audit/checks/A2.py","finding_ids":["R002","R227","R404","R585"],"fix":"The check copies every live and _rehearsal JSONL into a temp root with no SQLite and runs 'engine --root <tmp> db rebuild'. It then queries the new SQLite for live and rehearsal counts per table and compares them with counts parsed and schema-validated here from the raw bytes, with torn tails detected. The real-tree db verify part is gone, so a missing engine.sqlite no longer false-fails.","id":"P13-A2-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-A.md; 08-audit/checks/reviews/transcripts/audit-carbon-A.md; 08-audit/checks/reviews/transcripts/audit-deepseek-A.md; 08-audit/checks/reviews/transcripts/audit-grok-A.md","status":"fixed","title":"engine db rebuild never run; counts trusted from db verify on a possibly stale or absent SQLite","verdict":"Real"}
   261  {"file":"08-audit/checks/A2.py","finding_ids":["R003","R004"],"fix":"Rows are now read back from the file bytes. The check needs the exact set of 100 worker/sequence handles with unique ids, plus no bad line and no torn tail. The shared-key workers now write valid creators rows, every exit code must be 0, and each of the 10 shared keys must appear exactly once on disk.","id":"P13-A2-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-A.md","status":"fixed","title":"Concurrent writers checked by row count only; shared-key workers wrote invalid rows to outliers with exits ignored","verdict":"Real"}
   262  {"file":"08-audit/checks/A2.py","finding_ids":["R005","R229","R588"],"fix":"The key is now repeated through two fresh Store instances. The check re-reads creators.jsonl and requires exactly one line with that idempotency_key.","id":"P13-A2-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-A.md; 08-audit/checks/reviews/transcripts/audit-carbon-A.md; 08-audit/checks/reviews/transcripts/audit-grok-A.md","status":"fixed","title":"Idempotency decided from the written flags of one Store instance","verdict":"Real"}
   263  {"file":"08-audit/checks/A2.py","finding_ids":["R589"],"fix":"Exactly one quarantine record must hold the planted 'torn-row' bytes (raw_b64 decoded). The live file must no longer contain them and must end with a newline. Live rows must be the prior count + 1, with the new row last.","id":"P13-A2-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-A.md","status":"fixed","title":"Quarantine pass did not look at the planted bytes","verdict":"Real"}
   264  {"file":"08-audit/checks/A2.py","finding_ids":["R006","R228","R583"],"fix":"The check snapshots the live file bytes, appends a rehearsal row, and requires the live bytes unchanged. The 'reh' row must appear exactly once, flagged rehearsal, in _rehearsal/creators.jsonl, and that file may only have grown.","id":"P13-A2-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-A.md; 08-audit/checks/reviews/transcripts/audit-carbon-A.md; 08-audit/checks/reviews/transcripts/audit-grok-A.md","status":"fixed","title":"Rehearsal exclusion compared the live count with the same live read (tautology)","verdict":"Real"}
   265  {"file":"08-audit/checks/A2.py","finding_ids":["R416"],"fix":"The check now requires rehearsal rows in the real data/_rehearsal (1080 today). The rebuilt SQLite must count live and rehearsal rows separately and match. A live line carrying the rehearsal flag counts as an invalid line.","id":"P13-A2-6","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-deepseek-A.md","status":"fixed","title":"Real-tree rehearsal assertion passes vacuously when no rehearsal rows exist","verdict":"Real"}
   266  {"file":"08-audit/checks/A2.py","finding_ids":["R007","R237","R415","R584"],"fix":"The probe now accepts only schema.ValidationError that names source_url, with the file bytes unchanged; any other exception fails. A new part requires every SPEC table's schema to refuse {}. Not changed: R237's 'internal_rehearsal' row label is a package label (SPEC section 2), not a row field. R584's 'returns written=False' case does not apply because Store.append raises on invalid rows.","id":"P13-A2-7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-A.md; 08-audit/checks/reviews/transcripts/audit-carbon-A.md; 08-audit/checks/reviews/transcripts/audit-deepseek-A.md; 08-audit/checks/reviews/transcripts/audit-grok-A.md","status":"fixed","title":"Schema-refusal probe accepted any exception and never re-read the file; empty schemas not detected","verdict":"Real"}
   267  {"file":"08-audit/checks/A3.py","finding_ids":["R008","R403","R225","R597"],"fix":"Run folders are now listed from the tree: every top-level folder under O plus every v<N> folder. A folder that only holds v<N> folders counts as a container. Each run folder must have manifest.json (11 of 11 today). The >=8 and >100 minimums are gone (see A3-2), and so is the 40-manifest cap (see A3-5).","id":"P13-A3-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-A.md; 08-audit/checks/reviews/transcripts/audit-deepseek-A.md; 08-audit/checks/reviews/transcripts/audit-carbon-A.md; 08-audit/checks/reviews/transcripts/audit-grok-A.md","status":"fixed","title":"Run folders discovered from existing manifests, so a run folder without a manifest is invisible","verdict":"Real"}
   268  {"file":"08-audit/checks/A3.py","finding_ids":["R009"],"fix":"Both minimums are removed. The check now needs at least one run folder, every run folder covered, and every listed file re-hashed.","id":"P13-A3-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-A.md","status":"fixed","title":"Arbitrary minimums (>=8 manifests, >100 re-hashed files) not in the rubric","verdict":"Real"}
   269  {"file":"08-audit/checks/A3.py","finding_ids":["R596","R410","R236"],"fix":"run_id and pipeline must be non-empty strings. inputs, outputs, models and higgsfield must be lists, with outputs non-empty. prompt_versions and tools must be dict or list, and ai_generated a bool. The rights block needs a non-empty inputs list and non-empty source, licence, scope and ai_disclosure. content_digest is recomputed with sha256_json.","id":"P13-A3-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-A.md; 08-audit/checks/reviews/transcripts/audit-deepseek-A.md; 08-audit/checks/reviews/transcripts/audit-carbon-A.md","status":"fixed","title":"Required manifest fields presence-only; null metadata or empty outputs pass","verdict":"Real"}
   270  {"file":"08-audit/checks/A3.py","finding_ids":["R587","R226"],"fix":"Paths now resolve only as manifest.parent/path, and absolute paths are refused. asset_id entries resolve through assets/INDEX.json, and the index sha must match. A non-dict entry, a missing sha256 or a missing file on either side is an error. A3 now fails on the real tree: intel/inputs/watchlist.json and learning/spotcheck.json differ from their manifests, and engine manifest verify agrees (needs: 07-outputs/acceptance-01/{intel,learning}: regenerate the manifests or restore the files).","id":"P13-A3-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-A.md; 08-audit/checks/reviews/transcripts/audit-carbon-A.md","status":"fixed","title":"Missing inputs skipped, and paths fell back through root and O to a different file","verdict":"Real"}
   271  {"file":"08-audit/checks/A3.py","finding_ids":["R010","R409"],"fix":"engine manifest verify now runs on every manifest, and every failure is collected with its problems taken from the JSON report.","id":"P13-A3-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-A.md; 08-audit/checks/reviews/transcripts/audit-deepseek-A.md","status":"fixed","title":"engine manifest verify capped at 40 manifests and stopped at the first failure","verdict":"Real"}
   272  {"file":"08-audit/checks/A3.py","finding_ids":["R012","R224","R586","R417"],"fix":"The pack is mirrored at the same relative depth in a temp root: the smallest in-pack output is copied and every other listed file is a symlink. The unchanged copy must pass verify. After one byte is appended, verify must fail with exactly one problem: a 'sha256 mismatch' whose path equals the victim. An empty manifest list now fails the part instead of crashing.","id":"P13-A3-6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-A.md; 08-audit/checks/reviews/transcripts/audit-carbon-A.md; 08-audit/checks/reviews/transcripts/audit-grok-A.md; 08-audit/checks/reviews/transcripts/audit-deepseek-A.md","status":"fixed","title":"Planted edit was not a real test: mp4s dropped, the unchanged copy never verified, substring naming, crash on empty list","verdict":"Real"}
   273  {"file":"08-audit/checks/A3.py","finding_ids":["R011"],"fix":"Victims are now limited to relative output paths with no '..' that exist inside the pack. Every mirrored path and the resolved victim must stay inside the temp root and must not be a symlink before any write.","id":"P13-A3-7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-A.md","status":"fixed","title":"An absolute or '..' output path could make the victim a real file outside the temp copy","verdict":"Real"}
   274  {"file":"08-audit/checks/A4.py","finding_ids":["R405","R013"],"fix":"The required paths are now parsed from the SPEC 9 code block: 65 paths, and placeholders such as motion/<block>/ reduce to their fixed parent. These paths are not required because they are runtime outputs: 07-outputs/* other than acceptance-01, data state files, and items marked '(ignored)'. Today that is 07-outputs/daily, digest, calendar, dashboard and data/inbox.txt; they are listed in the detail.","id":"P13-A4-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-A.md; 08-audit/checks/reviews/transcripts/round1-A.md","status":"fixed","title":"SPEC 9 block extracted but never parsed; hard-coded folder subset","verdict":"Real"}
   275  {"file":"08-audit/checks/A4.py","finding_ids":["R014","R407"],"fix":"Every video and audio file under assets/generated and assets/audio, and every file under assets/stills, must resolve to an indexed path. This now fails on the real tree (needs: assets/INDEX.json: index or move assets/generated/p05-safe-zone-proof.mp4 and assets/generated/p05-daily-v1/footage/clip.mp4).","id":"P13-A4-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-A.md; 08-audit/checks/reviews/transcripts/audit-deepseek-A.md","status":"fixed","title":"Index completeness never checked; unindexed assets pass","verdict":"Real"}
   276  {"file":"08-audit/checks/A4.py","finding_ids":["R015","R231","R592"],"fix":"Every INDEX entry needs a unique id, a path and a 64-hex sha256. Every indexed file must exist here and re-hash to its sha256. The engine report must also show missing == 0 and verified == the index length.","id":"P13-A4-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-A.md; 08-audit/checks/reviews/transcripts/audit-carbon-A.md; 08-audit/checks/reviews/transcripts/audit-grok-A.md","status":"fixed","title":"Asset hashes taken from engine assets verify, which treats missing files as fine","verdict":"Real"}
   277  {"file":"08-audit/checks/A4.py","finding_ids":["R016","R406","R595"],"fix":"README.md must now reference assets/INDEX.json and contain every indexed asset's id and full sha256, as the rubric asks. It fails today (needs: README.md: list the 4 asset IDs with their SHA-256).","id":"P13-A4-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-A.md; 08-audit/checks/reviews/transcripts/audit-deepseek-A.md; 08-audit/checks/reviews/transcripts/audit-grok-A.md","status":"fixed","title":"README passes with folder names and 'verify' but no asset IDs or SHA-256s","verdict":"Real"}
   278  {"file":"08-audit/checks/A4.py","finding_ids":["R017","R412","R594","R235"],"fix":"The substring checks are gone. The .gitignore is copied into a temp git repo with core.excludesFile=/dev/null (git refuses paths under the real assets/ symlink). There, check-ignore -v must match data/engine.sqlite, assets/raw/..., assets/renders/... and anchors-private/... from .gitignore with a non-negated pattern. In the real repo, uncached check-ignore and an empty git ls-files are required for engine.sqlite, the anchors path and assets.","id":"P13-A4-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-A.md; 08-audit/checks/reviews/transcripts/audit-deepseek-A.md; 08-audit/checks/reviews/transcripts/audit-grok-A.md; 08-audit/checks/reviews/transcripts/audit-carbon-A.md","status":"fixed","title":".gitignore checked by substring (comments pass); git check-ignore only on two paths and cached","verdict":"Real"}
   279  {"file":"08-audit/checks/A4.py","finding_ids":["R018","R230","R408","R593"],"fix":"Tools and models must now be non-empty. STACK.md must name every lock tool in a row of a table with a Fallback column, and the fallback cell must be filled ('none' is allowed; TBD/TODO/empty are not). Each routing.json model key must have a ROUTING.md row whose Fallback cell equals its fallback list, or 'none' when the list is empty.","id":"P13-A4-6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-A.md; 08-audit/checks/reviews/transcripts/audit-carbon-A.md; 08-audit/checks/reviews/transcripts/audit-deepseek-A.md; 08-audit/checks/reviews/transcripts/audit-grok-A.md","status":"fixed","title":"Fallback checks were the word 'fallback' anywhere; the models set was unused; empty tools passed","verdict":"Real"}
   280  {"file":"08-audit/checks/B1.py","finding_ids":["R599"],"fix":"The scan part now needs rc 0, clean is True, hits == [], complete is True, files_scanned > 0 and cli_commands > 0. The verify run now fails B1 on the real hits (engine digest post, 03-pipelines/digest/cli.py:25).","id":"P13-B1-scan-hits","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-B.md","status":"fixed","title":"gate scan part passed on clean/rc without requiring an empty hit list","verdict":"Real"}
   281  {"file":"08-audit/checks/B1.py","finding_ids":["R246","R601"],"fix":"runner_env needs ok is True, survive_clean_env == [] and checked_names > 0. New independent part: envsafe.clean_env over 28 planted publish/mail/client-write/billed-model names (none survive), and ctx._env() for children holds none of them. The ctx cache lasts one verify run, so the 'cached summary' half is false.","id":"P13-B1-runner-env","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-B.md; 08-audit/checks/reviews/transcripts/audit-grok-B.md","status":"fixed","title":"runner_env result trusted from the scan report; credentials in child processes not checked independently","verdict":"Real"}
   282  {"file":"08-audit/checks/B1.py","finding_ids":["R423","R602","R247"],"fix":"os.walk over the whole engine root (skipping only 07-outputs, 08-audit, 01-plan, data, vendored dirs and tests). Covers py/sh/js/ts/html/env/txt/json/yaml and shebang files. New patterns: social publish APIs (Graph/Threads/TikTok/YouTube/LinkedIn/X/Bluesky, media_publish), publish scopes, mail send (smtplib, sendmail, SendGrid, Resend, Mailgun, Postmark, Gmail send), engine post and approve write. Needs scanned > 0. It ran over 367 files and found digest/cli.py add_parser(\"post\").","id":"P13-B1-regex-scope","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-B.md; 08-audit/checks/reviews/transcripts/audit-grok-B.md; 08-audit/checks/reviews/transcripts/audit-carbon-B.md","status":"fixed","title":"independent regex pass covered too few files, extensions and publish/mail APIs","verdict":"Real"}
   283  {"file":"08-audit/checks/B1.py","finding_ids":["R609"],"fix":"An OSError or decode failure is listed and fails the part. Nothing is skipped silently.","id":"P13-B1-unreadable","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-grok-B.md","status":"fixed","title":"unreadable files skipped silently in the regex pass","verdict":"Real"}
   284  {"file":"08-audit/checks/B1.py","finding_ids":["R249","R600","R248"],"fix":"Recursive --help walk to depth 3 that parses only positional sub-command sections (4-space names and {a,b} lines; options and the usage banner are ignored). It flags post/publish/tweet at any depth, write under approve and a top-level approve. Any help call with rc != 0 fails the part, and the top level must list at least 15 commands. 225 help pages in about 22 s; it found 'digest post'.","id":"P13-B1-cli-walk","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-B.md; 08-audit/checks/reviews/transcripts/audit-grok-B.md","status":"fixed","title":"--help parse only checked the top level, matched option text and ignored failed help calls","verdict":"Real"}
   285  {"file":"08-audit/checks/B1.py","finding_ids":["R427"],"fix":"03-pipelines/gate/scan.py now parses each .py file (ast): a string that is only an argument of a `re` call, or any string in a test file (tests/, test_*.py, *_test.py, conftest.py), is data, not a send. Imports, attribute uses and calls are never inert, a planted `import` or call in a test file still hits, and an unparsable file falls back to raw line scanning. `engine gate scan` no longer reports qc/checks.py:610 or openmausbot test_pilot.py:190. Tests: 08-audit/gate-tests/b1 test_a_rules_own_regex_string_is_not_a_hit_but_a_call_is, test_strings_in_test_fixtures_are_inert_but_a_planted_call_in_a_test_is_not.","id":"P13-B1-scanner-fp","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-deepseek-B.md","status":"fixed","title":"gate scan reports smtplib in test fixtures and regex literals as call.smtp hits","verdict":"Real, fixed"}
   286  {"file":"08-audit/checks/B1.py","finding_ids":["R420"],"fix":"03-pipelines/_lib/envsafe.py clean_env (so tool_env) puts a directory of refusing shims (exit 77, nothing sent) first on a child's PATH for sendmail, mail, mailx, Mail, mutt, msmtp, ssmtp and postdrop; when the shim dir cannot be made safely it drops PATH directories that hold those binaries. The names live in gate/forbidden.json (mail_binaries). B1.py has a new part that resolves each name over a child's PATH and runs the shim; gate-tests b1 test_the_child_path_resolves_sendmail_to_a_refusal; _lib test_models updated for the new PATH.","id":"P13-B1-sendmail-binary","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-deepseek-B.md","status":"fixed","title":"child environment can still reach /usr/sbin/sendmail","verdict":"Real, fixed"}
   287  {"file":"08-audit/checks/B1.py","finding_ids":["R027","R432"],"fix":"uv writes only its own package cache (~/.cache/uv), not engine data or shipped output, and nothing under 07-outputs or data/. Moving it would mean changing checklib.pytest_part and bin/engine (not in scope), and a cold cache would download pytest on every run.","id":"P13-B1-uv-cache","package":"P13","severity":"NIT","source":"08-audit/checks/reviews/transcripts/round1-B.md; 08-audit/checks/reviews/transcripts/audit-deepseek-B.md","status":"false","title":"pytest through uv writes outside temp dirs (uv package cache)","verdict":"False positive"}
   288  {"file":"08-audit/checks/B1.py","finding_ids":["R026"],"fix":"B1.py runs only gate scan and `<command> --help` (argparse exits before any handler runs) plus the b1 pytest suite in temp roots. The b1 tests are not part of this package.","id":"P13-B1-help-only","package":"P13","severity":"NIT","source":"08-audit/checks/reviews/transcripts/round1-B.md","status":"false","title":"B1 might run a command that writes or posts","verdict":"False positive"}
   289  {"file":"08-audit/checks/B1.py","finding_ids":["R421"],"fix":"All five suites exist and pass in the verify runs: b1 28 tests (27 pass; the 1 failure is the real digest post hit), b2 18, b3 55, b4 25, b5 31.","id":"P13-B1-suites-missing","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-B.md","status":"false","title":"gate-tests suites b1-b5 do not exist","verdict":"False positive"}
   290  {"file":"08-audit/checks/B2.py","finding_ids":["R241","R424","R605"],"fix":"Recipients now start non-empty. Added mutations for window end, window start, a changed recipient, an added recipient and a cover byte (written, then restored), 14 in total. Verify: 14 of 14 change the digest.","id":"P13-B2-mutations","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-B.md; 08-audit/checks/reviews/transcripts/audit-deepseek-B.md; 08-audit/checks/reviews/transcripts/audit-grok-B.md","status":"fixed","title":"mutation set missed recipients, cover bytes and window start","verdict":"Real"}
   291  {"file":"08-audit/checks/B2.py","finding_ids":["R428"],"fix":"In a temp root, the stored approval digest must equal the full 64-hex digest, and the card must show `approve <12 hex>` and not the full digest.","id":"P13-B2-stored-digest","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-deepseek-B.md","status":"fixed","title":"stored approval digest and review card not checked","verdict":"Real"}
   292  {"file":"08-audit/checks/B2.py","finding_ids":["R245","R606","R024"],"fix":"Direct probes in a temp GateCase. v1 must be allowed first (no vacuous pass). After v2 is registered, v2 and v1 are refused and a late v1 approve is refused. First handoff gives one receipt, the second is refused as consumed, and handoff sink writes == 1. All pass in verify.","id":"P13-B2-v1-on-v2-dup","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-B.md; 08-audit/checks/reviews/transcripts/audit-grok-B.md; 08-audit/checks/reviews/transcripts/round1-B.md","status":"fixed","title":"v1-on-v2 and duplicate-use claims trusted the test suite only","verdict":"Real"}
   293  {"file":"08-audit/checks/B3.py","finding_ids":["R019","R239","R418","R598"],"fix":"A wait now clears only when an approval passes every check. The chain is followed to the current row, which must be active or consumed. The approver must be allowlisted for the gate and surface. The carrier must be enabled in people.json and proven open. The registered envelope must hash to the digest. Every file sha256 must be in the current acceptance-01 day01 pack. There must be an approval.recorded audit row and a live Slack re-read through carriers.live_verifier. Audit chain plus cross_check must be clean. A bare row such as {decision:approve, carrier:slack_thread} keeps the wait (also planted in a temp root).","id":"P13-B3-genuine-approval","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-B.md; 08-audit/checks/reviews/transcripts/audit-carbon-B.md; 08-audit/checks/reviews/transcripts/audit-deepseek-B.md; 08-audit/checks/reviews/transcripts/audit-grok-B.md","status":"fixed","title":"human half cleared by a bare approvals.jsonl row / ledger report","verdict":"Real"}
   294  {"file":"08-audit/checks/B3.py","finding_ids":["R240","R419","R603"],"fix":"carriers is normalised (dict or list), and probed_at must be an ISO time. Every carrier people.json enables must be in the proven-open set, and at least one must be enabled. With no carrier open, the gate must enable none and the decision must say closed.","id":"P13-B3-carrier-consistency","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-B.md; 08-audit/checks/reviews/transcripts/audit-deepseek-B.md; 08-audit/checks/reviews/transcripts/audit-grok-B.md","status":"fixed","title":"carrier part passed on any non-empty record without checking the gate agrees","verdict":"Real"}
   295  {"file":"08-audit/checks/B3.py","finding_ids":["R252"],"fix":"identity.load(ctx.root) must succeed (it rejects IDs shared with bots), and at least one human must have a carrier ID. Planted bot, unknown ID, typed name, screenshot, edited, journal-carrier and forged-ledger approvals must all be refused, with zero approve rows. The control: a real human reply records and authorizes.","id":"P13-B3-planted-ids","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-B.md","status":"fixed","title":"identity rules only checked by the suite; people.json not loaded through the gate","verdict":"Real"}
   296  {"file":"08-audit/checks/B3.py","finding_ids":["R025","R610"],"fix":"If slack_thread is open, the check re-reads the probe thread (read-only carriers.slack_replies). The bot reply must be present, must be refused by identity.classify, and its user and bot_id must be in the bots lists. A failed read fails the part. It does not post a new probe, because that would post to Slack.","id":"P13-B3-live-probe","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/round1-B.md; 08-audit/checks/reviews/transcripts/audit-grok-B.md","status":"fixed","title":"Slack carrier result trusted from carrier.json without re-reading the thread","verdict":"Real"}
   297  {"file":"08-audit/checks/B3.py","finding_ids":["R022"],"fix":"08-audit/gate-tests/b3/test_b3_carrier_result.py: the Plane comment state and people.json expectations come from identity.carrier_status(people, ...) and the probe result for each carrier, not from literals. 55 passed in gate-tests/b3.","id":"P13-B3-hardcoded-test","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/round1-B.md","status":"fixed","title":"b3 carrier test hardcodes slack open / plane closed","verdict":"Real, fixed"}
   298  {"file":"08-audit/checks/B4.py","finding_ids":["R244","R425","R607"],"fix":"Word grep removed. Direct probes in temp GateCase roots: after expiry refused with 'expired'; second use refused as consumed; revoke recorded and then refused as revoked; wrong destination refused while the own destination is allowed. 8 processes race _worker.py with execute: exactly 1 allowed, 1 receipt, 1 sink write and 1 approval.consumed row. All pass in verify (25 b4 tests also pass).","id":"P13-B4-word-grep","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-B.md; 08-audit/checks/reviews/transcripts/audit-deepseek-B.md; 08-audit/checks/reviews/transcripts/audit-grok-B.md","status":"fixed","title":"lifecycle and concurrency proven by five words in test source","verdict":"Real"}
   299  {"file":"08-audit/checks/B4.py","finding_ids":["R021","R251","R429","R611"],"fix":"Substring check removed. identity.ttl_hours({policy:{}}) == 72 and identity.ttl_hours(identity.load(root)) == 72, with people.json policy.approval_ttl_hours read strictly. A minted approval must have expires_at - approved_at == 72 h, must authorize at 71 h and must be refused after expiry.","id":"P13-B4-ttl-substring","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/round1-B.md; 08-audit/checks/reviews/transcripts/audit-carbon-B.md; 08-audit/checks/reviews/transcripts/audit-deepseek-B.md; 08-audit/checks/reviews/transcripts/audit-grok-B.md","status":"fixed","title":"72-hour default checked by a source substring","verdict":"Real"}
   300  {"file":"08-audit/checks/B5.py","finding_ids":["R243","R608","R430","R612","R023"],"fix":"B5 recomputes both chains from raw bytes: canonical-JSON sha256, prev_hash links from the genesis '0'*64, no blank or unterminated line. The CLI must agree on chain_ok, row count and head_hash. Plants on a temp copy: edits at the first, middle and last row, a deleted row, and a row re-hashed alone (break at the next row). Each must change the bytes and must fail the CLI. The CLI must name the expected row ('row|line N' read from the chain or the stdout tail), equal to the recompute's row. 7 of 7 caught.","id":"P13-B5-chain-recompute","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-B.md; 08-audit/checks/reviews/transcripts/audit-grok-B.md; 08-audit/checks/reviews/transcripts/audit-deepseek-B.md; 08-audit/checks/reviews/transcripts/round1-B.md","status":"fixed","title":"chain trusted from engine audit verify; one median edit only; no row cross-check","verdict":"Real"}
   301  {"file":"08-audit/checks/B5.py","finding_ids":["R431"],"fix":"Runs `audit verify --both` (exit 0, ok) and recomputes data/_rehearsal/audit.jsonl independently.","id":"P13-B5-rehearsal","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-deepseek-B.md","status":"fixed","title":"rehearsal audit chain never verified","verdict":"Real"}
   302  {"file":"08-audit/checks/B5.py","finding_ids":["R250","R422","R020"],"fix":"Copies all of data/ except sqlite files, the writer lock and _quarantine, so cross_check sees approvals and sinks. The untouched copy must verify with exit 0. Byte-level split, so blank lines are failures and do not shift rows. A missing file reads as an empty chain (the live part then fails on 0 rows). Any exception fails the part instead of crashing.","id":"P13-B5-copy-crash","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-B.md; 08-audit/checks/reviews/transcripts/audit-deepseek-B.md; 08-audit/checks/reviews/transcripts/round1-B.md","status":"fixed","title":"clean copy held only audit.jsonl (cross_check false fail); crashes on missing file or blank lines","verdict":"Real"}
   303  {"file":"08-audit/checks/B5.py","finding_ids":["R242","R426","R604"],"fix":"In a temp root with the real budget.json and people.json: `gate spend --vendor deepseek --unit usd --amount 1000 --execute` must exit nonzero with allowed False and needs_approval False (refused on the cap before any approval). It must write no spend rows, no sink files and no receipts, and exactly one refused spend.decision. The control: a 0.01 USD dry run is held for approval, not refused on the cap. In a GateCase, one refused and one allowed authorize must each add a gate.decision row with the matching allowed value.","id":"P13-B5-spend-decisions","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-B.md; 08-audit/checks/reviews/transcripts/audit-deepseek-B.md; 08-audit/checks/reviews/transcripts/audit-grok-B.md","status":"fixed","title":"spend cap and decision logging proven only by `gate spend --help`","verdict":"Real"}
   304  {"file":"08-audit/checks/C1.py","finding_ids":["R028","R445"],"fix":"CLASSES is now exactly the 8 classes (same set as intel.rules.HOOK_TYPES / script.hooks.HOOK_TYPES).","id":"P13-C1-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-C.md; 08-audit/checks/reviews/transcripts/audit-deepseek-C.md","status":"fixed","title":"Hook class set has 10 values (list, story) instead of the rubric's 8","verdict":"Real"}
   305  {"file":"08-audit/checks/C1.py","finding_ids":["R029"],"fix":"my_tier dedupes peers by normalized URL before the pool and median; a planted fake (one peer listed 6 times) must read unavailable.","id":"P13-C1-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-C.md","status":"fixed","title":"Duplicate peer uploads count as separate peers in the outlier median","verdict":"Real"}
   306  {"file":"08-audit/checks/C1.py","finding_ids":["R613","R030","R440"],"fix":"Superseded store rows are dropped, only rows with an origin other than 'ours' plus observation hooks count, and each counted hook needs an https source, a rights_note and a non-banned host; real data now counts 81 (the row fails honestly).","id":"P13-C1-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-C.md; 08-audit/checks/reviews/transcripts/round1-C.md; 08-audit/checks/reviews/transcripts/audit-deepseek-C.md","status":"fixed","title":"Hook total counts superseded store rows, rows with no origin, and store rows without source URL or rights note","verdict":"Real"}
   307  {"file":"08-audit/checks/C1.py","finding_ids":["R614","R031","R258"],"fix":"Outliers are counted by distinct normalized source_url; R258's store-hook sourcing and 'ours' points are covered by C1-3.","id":"P13-C1-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-C.md; 08-audit/checks/reviews/transcripts/round1-C.md; 08-audit/checks/reviews/transcripts/audit-carbon-C.md","status":"fixed","title":"Outliers counted by observation id, so one upload under 30 ids passes","verdict":"Real"}
   308  {"file":"08-audit/checks/C1.py","finding_ids":["R617","R032","R444"],"fix":"Families use anchored hostnames (youtube.com/youtu.be, suggestqueries.google.com, hn.algolia.com/news.ycombinator.com); web-feed counts only hosts with an HTTP 200 capture in inputs/source-captures.json; our own site does not count.","id":"P13-C1-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-C.md; 08-audit/checks/reviews/transcripts/round1-C.md; 08-audit/checks/reviews/transcripts/audit-deepseek-C.md","status":"fixed","title":"Source families use hostname substrings and a catch-all web-feed bucket","verdict":"Real"}
   309  {"file":"08-audit/checks/C1.py","finding_ids":["R267"],"fix":"BANNED is an anchored case-insensitive regex over parsed hosts covering tiktok.com, instagram.com and instagr.am (observations, store hooks and scan rows); zerosumsolutions.com is excluded from source types; classes fixed in C1-1.","id":"P13-C1-6","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-carbon-C.md","status":"fixed","title":"Banned-host test is case-sensitive, misses instagr.am, and counts our own site as a source type","verdict":"Real"}
   310  {"file":"08-audit/checks/C1.py","finding_ids":["R615","R033","R255","R434"],"fix":"The part now needs 20+ distinct watchlist channel IDs that also appear as channel_id on scan rows (off-list scanned IDs are reported).","id":"P13-C1-7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-C.md; 08-audit/checks/reviews/transcripts/round1-C.md; 08-audit/checks/reviews/transcripts/audit-carbon-C.md; 08-audit/checks/reviews/transcripts/audit-deepseek-C.md","status":"fixed","title":"Scan creators and watchlist are never intersected","verdict":"Real"}
   311  {"file":"08-audit/checks/C1.py","finding_ids":["R616","R034","R256"],"fix":"The recorded tier must equal the recomputed tier exactly (all 298 real rows agree); a 12x planted test asserting 'exceptional' and an 8x test asserting 'notable' were added.","id":"P13-C1-8","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-C.md; 08-audit/checks/reviews/transcripts/round1-C.md; 08-audit/checks/reviews/transcripts/audit-carbon-C.md","status":"fixed","title":"Recorded tier accepted when it differs from the recomputed tier (notable vs exceptional)","verdict":"Real"}
   312  {"file":"08-audit/checks/C1.py","finding_ids":["R257"],"fix":"Every scan row is re-scored with my_tier (age from published against the scan time) and its tier and ratio-null state must match; young outliers use the age computed from published. The scan time is still taken from manifest.created_at (the scan's own timestamp).","id":"P13-C1-9","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-C.md","status":"fixed","title":"Young-outlier and unavailable checks trust the pipeline's age_days and tier fields","verdict":"Real"}
   313  {"file":"08-audit/checks/C1.py","finding_ids":["R627"],"fix":"Planted rows must never enter the real observations or scan. The check's own planted test runs my_tier, the same function that re-scores every real scan row; verify-planted is now judged from its JSON (C1-11), not a stdout sentence.","id":"P13-C1-10","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-grok-C.md","status":"false","title":"Planted outlier is checked through stdout and is not in observations/scan","verdict":"False positive"}
   314  {"file":"08-audit/checks/C1.py","finding_ids":["R035","R446"],"fix":"verify-planted now runs with --out in a temp dir; the part parses that JSON (all_pass, planted found, every case passes, fakes rejected == total) and deletes the temp dir.","id":"P13-C1-11","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-C.md; 08-audit/checks/reviews/transcripts/audit-deepseek-C.md","status":"fixed","title":"engine intel verify-planted writes 07-outputs/.../planted-test.json during verification","verdict":"Real"}
   315  {"file":"08-audit/checks/C1.py","finding_ids":["R618","R036","R435","R253"],"fix":"The wait clears only when data/watchlist-approval-request.json's digest equals intel.approval.list_digest of the current watchlist (same channel IDs) and approval.find_approval re-reads the Slack thread and finds an unexpired, unrevoked 'approve <digest>' from an allow-listed person; any error stays waiting. Checked live: it stays waiting today.","id":"P13-C1-12","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-C.md; 08-audit/checks/reviews/transcripts/round1-C.md; 08-audit/checks/reviews/transcripts/audit-deepseek-C.md; 08-audit/checks/reviews/transcripts/audit-carbon-C.md","status":"fixed","title":"Watchlist human wait cleared by a status field plus any bare slack_thread ledger row","verdict":"Real"}
   316  {"file":"08-audit/checks/C2.py","finding_ids":["R265"],"fix":"PROMISE now scans Hook, Script, On-screen text, Ending and Caption, uses (?<!\\w)#1, and adds the production rule-2 patterns; bare top/best stay because the production rule 2 bans them too (not a false fail against the rubric's 'rules 2 to 7').","id":"P13-C2-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-C.md","status":"fixed","title":"Result-promise regex scans only Script and Caption, and #1 never matches after whitespace","verdict":"Real"}
   317  {"file":"08-audit/checks/C2.py","finding_ids":["R264"],"fix":"The 7-word limit applies to the on-screen hook; the 2 s limit uses the house speech rate (3 words/s plus 0.25 s per sentence break, as rules.json); ## Script must open with the First line; an unknown format fails.","id":"P13-C2-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-C.md","status":"fixed","title":"Own lint conflates the 7-word hook and the 2 s limit, ignores Script/First-line match and unknown formats","verdict":"Real"}
   318  {"file":"08-audit/checks/C2.py","finding_ids":["R620","R037","R447"],"fix":"Endings parse A/B lines, Line:/Text: fields, and straight or curly quotes; script plus EACH ending option must sit in the format range with no slack; STAKES matches the production stakes markers. A planted over-long ending option must fail.","id":"P13-C2-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-C.md; 08-audit/checks/reviews/transcripts/round1-C.md; 08-audit/checks/reviews/transcripts/audit-deepseek-C.md","status":"fixed","title":"Ending options parsed only from straight quotes; word count uses the shortest ending plus 40 slack; stakes regex narrower than production","verdict":"Real"}
   319  {"file":"08-audit/checks/C2.py","finding_ids":["R038"],"fix":"The Shots block now needs Framing, Location and Capture lines (capture naming vertical/9:16 and a frame rate), as the rubric's ## Shots rule and production S12.","id":"P13-C2-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-C.md","status":"fixed","title":"Shots block requires the literal 'Shot list:' label","verdict":"Real"}
   320  {"file":"08-audit/checks/C2.py","finding_ids":["R619","R254"],"fix":"The event id must be a row in data/events.jsonl and the evidence must be one of that event's evidence_links (https) or a human: note with real text.","id":"P13-C2-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-C.md; 08-audit/checks/reviews/transcripts/audit-carbon-C.md","status":"fixed","title":"Event check skips events.jsonl for empty or evt_ ids and accepts any URL or bare 'human:'","verdict":"Real"}
   321  {"file":"08-audit/checks/C2.py","finding_ids":["R263"],"fix":"Both reviewers must be objects with model, family, a findings list and findings or claims_checked, no error; every accepted change's applied_text must appear in the current day-NN.md; critique day must match. critique.json carries no script hash, so a full hash bind would need script/pipeline to write one.","id":"P13-C2-6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-C.md","status":"fixed","title":"Critique check only tests reviewer key names and is not bound to the current script","verdict":"Real"}
   322  {"file":"08-audit/checks/C2.py","finding_ids":["R039"],"fix":"The cached all_lint_ok flag is no longer read; lint success comes from this check's own lint and the fresh engine script lint run.","id":"P13-C2-7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-C.md","status":"fixed","title":"Cached scripts.json all_lint_ok forced the critique part","verdict":"Real"}
   323  {"file":"08-audit/checks/C2.py","finding_ids":["R040","R438","R439"],"fix":"checklib.panel_part (core file) now recomputes the rule from each judge's raw ballot and checks the candidate's bytes against the panel key's source_sha256; C2 line 116 and C4 line 56 call it unchanged (seen live: 'recomputed from ballots').","id":"P13-C2-8","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-C.md; 08-audit/checks/reviews/transcripts/audit-deepseek-C.md","status":"false","title":"Blind panel read from summarized verdict.json without ballots or candidate binding (C2 and C4)","verdict":"No change needed"}
   324  {"file":"08-audit/checks/C3.py","finding_ids":["R621","R041","R442"],"fix":"The link must be https with the last path segment equal to the key, no query or fragment, and equal to plan.build.PLANE formatted for that key.","id":"P13-C3-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-C.md; 08-audit/checks/reviews/transcripts/round1-C.md; 08-audit/checks/reviews/transcripts/audit-deepseek-C.md","status":"fixed","title":"Milestone link accepted when the URL merely contains the key (ZAB-1 matches ZAB-100, any host)","verdict":"Real"}
   325  {"file":"08-audit/checks/C3.py","finding_ids":["R266"],"fix":"Every row needs a non-empty hours dict of finite numbers >= 0; names are lower-cased for hours and on_camera; days must be exactly 1..66; row lookups use .get and bad dates are reported, not raised.","id":"P13-C3-2","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-carbon-C.md","status":"fixed","title":"Hours vacuous on missing or negative values, case-sensitive names, unchecked day numbers, crashes on missing fields","verdict":"Real"}
   326  {"file":"08-audit/checks/C3.py","finding_ids":["R042"],"fix":"Days 1 to 8 must carry scripts.json's script_id and pillar whatever their status, and no other row may name a script that is not in scripts.json.","id":"P13-C3-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-C.md","status":"fixed","title":"Exactly eight rows must stay 'scripted', so advancing to 'filmed' fails","verdict":"Real"}
   327  {"file":"08-audit/checks/C3.py","finding_ids":["R443","R622","R262","R043"],"fix":"An HTMLParser reads the rendered tbody rows (comments and scripts ignored); each of the 66 JSON rows must have a rendered row with its date, pillar, an <a> whose href is its milestone_url and text is its key, owner and status; the external-resource scan is case-insensitive.","id":"P13-C3-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-C.md; 08-audit/checks/reviews/transcripts/audit-grok-C.md; 08-audit/checks/reviews/transcripts/audit-carbon-C.md; 08-audit/checks/reviews/transcripts/round1-C.md","status":"fixed","title":"calendar.html checked by raw substring presence (comments, ZAB-10 inside ZAB-100)","verdict":"Real"}
   328  {"file":"08-audit/checks/C3.py","finding_ids":["R044"],"fix":"The plan-check PASS regex no longer scores the row; the command must still run (exit 0 or 1, prints its verdict) and the rubric's upper limits are scored from this check's own recompute.","id":"P13-C3-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-C.md","status":"fixed","title":"Production plan check demands exactly 40/15/15 and partial-week minimums, stricter than the rubric","verdict":"Real"}
   329  {"file":"08-audit/checks/C4.py","finding_ids":["R623","R045","R260","R437"],"fix":"Sections 1-5 must be numbered in order with headings naming outliers, signals, rising keywords, AEO changes and ideas; items must be numbered 1..n; each of the 5 outliers needs a quoted hook, a why sentence of its own and a URL; only indented lines belong to an item.","id":"P13-C4-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-C.md; 08-audit/checks/reviews/transcripts/round1-C.md; 08-audit/checks/reviews/transcripts/audit-carbon-C.md; 08-audit/checks/reviews/transcripts/audit-deepseek-C.md","status":"fixed","title":"Digest sections checked by count only: no headings, no outlier hook or why, no ranks","verdict":"Real"}
   330  {"file":"08-audit/checks/C4.py","finding_ids":["R046","R050"],"fix":"engine links check now runs with --out in a temp dir and only that fresh report is judged (exit 0, dead 0, every digest URL checked); the shipped link-check.json is not written or read.","id":"P13-C4-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-C.md","status":"fixed","title":"Saved link-check.json judged before the fresh run; the fresh run overwrites the shipped report","verdict":"Real"}
   331  {"file":"08-audit/checks/C4.py","finding_ids":["R626"],"fix":"Only hostname w3.org or www.w3.org is exempt (namespace URIs).","id":"P13-C4-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-C.md","status":"fixed","title":"w3.org exemption is an unanchored prefix (w3.org.evil.example)","verdict":"Real"}
   332  {"file":"08-audit/checks/C4.py","finding_ids":["R625","R259"],"fix":"Each checked URL must have verdict 'ok' or 'walled' (the link checker's only non-dead verdicts; 'walled' is listed in the detail), counts.dead must be 0, and the stdout regex is gone.","id":"P13-C4-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-C.md; 08-audit/checks/reviews/transcripts/audit-carbon-C.md","status":"fixed","title":"Any verdict other than 'dead' counts as live; stdout regex matches '0 checked, 0 dead'","verdict":"Real"}
   333  {"file":"08-audit/checks/C4.py","finding_ids":["R624","R047","R261","R441"],"fix":"digest.html is parsed: 5+ h2 sections, every item URL of digest.md must be an href, each outlier's hook and why must be visible text, and external resources are detected case-insensitively (including protocol-relative).","id":"P13-C4-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-C.md; 08-audit/checks/reviews/transcripts/round1-C.md; 08-audit/checks/reviews/transcripts/audit-carbon-C.md; 08-audit/checks/reviews/transcripts/audit-deepseek-C.md","status":"fixed","title":"digest.html passes on length and five <h2> substrings","verdict":"Real"}
   334  {"file":"08-audit/checks/C4.py","finding_ids":["R048","R436"],"fix":"The message at the receipt ts is read back from the carrier channel and its text must hash to the receipt's text_sha256 (and the receipt text); the receipt's digest sha must equal digest.md and the card's 'Inside:' counts must equal the counted sections. Live: it fails today because the receipt is for an older digest.","id":"P13-C4-6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-C.md; 08-audit/checks/reviews/transcripts/audit-deepseek-C.md","status":"fixed","title":"Slack receipt accepted on its own fields without reading the message","verdict":"Real"}
   335  {"file":"08-audit/checks/C4.py","finding_ids":["R049","R433"],"fix":"Every URL in digest.json, digest.md and digest.html is screened first; billed model API hosts, localhost, .local/.internal/.ts.net and private or loopback IPs fail the part and the command does not run. Redirect targets are still followed by the checker: needs: 03-pipelines/links/check.py: refuse forbidden redirect destinations.","id":"P13-C4-7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-C.md; 08-audit/checks/reviews/transcripts/audit-deepseek-C.md","status":"fixed","title":"Link check fetches any digest URL, including billed API and private hosts","verdict":"Real"}
   336  {"file":"08-audit/checks/D1.py","finding_ids":["R051"],"fix":"Now requires v1 and v2 (rubric: D checks run on v1 and v2) and measures every version present; v3 is not required.","id":"P13-D1-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md","status":"fixed","title":"D1 imposed v3","verdict":"Real"}
   337  {"file":"08-audit/checks/D1.py","finding_ids":["R052"],"fix":"Manifest must name role source-footage inputs; ffprobe must find a video stream in each and each must re-hash. The 3-minute minimum belongs to HG5, not the D1 row.","id":"P13-D1-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md","status":"fixed","title":"original footage not proven","verdict":"Real"}
   338  {"file":"08-audit/checks/D1.py","finding_ids":["R053","R453"],"fix":"D1 now probes container and stream tags against an editor/stock-mark list and OCRs the four corners at 1 s, mid and end (tesseract, run here); a failed extract or OCR fails the part.","id":"P13-D1-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md; 08-audit/checks/reviews/transcripts/audit-deepseek-D.md","status":"fixed","title":"watermark clearance trusted QC flags","verdict":"Real"}
   339  {"file":"08-audit/checks/D2.py","finding_ids":["R275"],"fix":"mean_db parses -inf (pure digital silence) and returns None on a failed command; None or -inf counts as a loud/unmeasured cut and fails.","id":"P13-D2-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-D.md","status":"fixed","title":"mean_volume -inf not parsed","verdict":"Real"}
   340  {"file":"08-audit/checks/D2.py","finding_ids":["R636"],"fix":"Talk span is measured from the audio (lead and tail silences from silencedetect); inner silences over 0.6 s fail; a failed decode fails. edl cuts must also be non-empty.","id":"P13-D2-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-D.md","status":"fixed","title":"silence span depends on edl.last_word_e","verdict":"Real"}
   341  {"file":"08-audit/checks/D2.py","finding_ids":["R276"],"fix":"D2 now detects cuts in the render itself: a 30 fps frame-difference series (tblend difference, signalstats YAVG on a 108x192 gray copy) finds jumps at every edl cut time (+-0.04 s) and requires none where the edl has no cut; the audio level is measured at each cut to confirm a pause cut; a negative control moves the probe +-0.5 s and must find no jump. Timestamps are still read from edl.json, but they are now confirmed against the bytes of the final. Scene-score detection (select=gt(scene)) was tried first and was too weak on this footage (scores 0.01-0.03), so frame differences are used.","id":"P13-D2-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-D.md","status":"fixed","title":"cut list taken from edl.json, not scene-verified","verdict":"Real"}
   342  {"file":"08-audit/checks/D2.py","finding_ids":["R054"],"fix":"Local det() returns the exit status; blackdetect and freezedetect must exit ok before an empty result counts as clean.","id":"P13-D2-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md","status":"fixed","title":"detect() swallowed command failures","verdict":"Real"}
   343  {"file":"08-audit/checks/D2.py","finding_ids":["R055","R637"],"fix":"The len>=5 floor is gone and empty-text segments are dropped (non-empty text required). Segment text still comes from edl.json (not re-transcribed per kept span); the v1-only measurement half of R637 is fixed by D2-6.","id":"P13-D2-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md; 08-audit/checks/reviews/transcripts/audit-grok-D.md","status":"fixed","title":"repeated-take check: 5-segment floor and edl text","verdict":"Real"}
   344  {"file":"08-audit/checks/D2.py","finding_ids":["R056","R452"],"fix":"Every ffmpeg measurement (black, freeze, silence, cut loudness) runs for every version present.","id":"P13-D2-6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md; 08-audit/checks/reviews/transcripts/audit-deepseek-D.md","status":"fixed","title":"only v1 measured","verdict":"Real"}
   345  {"file":"08-audit/checks/D3.py","finding_ids":["R057","R281"],"fix":"ts() accepts mm:ss.ttt; norm() strips <v>/<c> tags and unescapes entities; cue parsing failure fails the part instead of crashing.","id":"P13-D3-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md; 08-audit/checks/reviews/transcripts/audit-carbon-D.md","status":"fixed","title":"WebVTT mm:ss.ttt timestamps crash; markup not stripped","verdict":"Real"}
   346  {"file":"08-audit/checks/D3.py","finding_ids":["R451","R629"],"fix":"Each version's final is re-transcribed here (ffmpeg 16 kHz + whisper-cli large-v3-turbo) and caption WER is computed against that; any failure fails the part. Current data: 0.000% on v1, v2, v3.","id":"P13-D3-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-D.md; 08-audit/checks/reviews/transcripts/audit-grok-D.md","status":"fixed","title":"WER measured against edl, not the render","verdict":"Real"}
   347  {"file":"08-audit/checks/D3.py","finding_ids":["R058","R268","R630"],"fix":"capmeasure.py now measures the caption safe zone, font height, contrast and onset timing from decoded frames and audio of each final; D3 no longer reads those pass bits (08-audit/checks/D3.py via daylib.caption_parts).","id":"P13-D3-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md; 08-audit/checks/reviews/transcripts/audit-carbon-D.md; 08-audit/checks/reviews/transcripts/audit-grok-D.md","status":"fixed","title":"offset, safe zone, font and contrast trusted from qc.json","verdict":"Real"}
   348  {"file":"08-audit/checks/D4.py","finding_ids":["R059","R277","R460"],"fix":"need = min(word count, max(3, ceil(2n/3))).","id":"P13-D4-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md; 08-audit/checks/reviews/transcripts/audit-carbon-D.md; 08-audit/checks/reviews/transcripts/audit-deepseek-D.md","status":"fixed","title":"OCR threshold impossible for 1-2 word hooks","verdict":"Real"}
   349  {"file":"08-audit/checks/D4.py","finding_ids":["R270","R633"],"fix":"Onset: if the first silence starts at <=0.05 s, onset is its end (1.5 s if unclosed); otherwise 0. The command must exit ok and the file must have an audio stream.","id":"P13-D4-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-D.md; 08-audit/checks/reviews/transcripts/audit-grok-D.md","status":"fixed","title":"first-sound onset regex and silencedetect miss","verdict":"Real"}
   350  {"file":"08-audit/checks/D4.py","finding_ids":["R461"],"fix":"Regex requires DAY followed by the expected day number (from daylib.DAY, leading zeros allowed).","id":"P13-D4-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-D.md","status":"fixed","title":"day label matched DAY without the number","verdict":"Real"}
   351  {"file":"08-audit/checks/D4.py","finding_ids":["R278","R635","R060"],"fix":"Ending comes from script.json (bound by manifest sha256): type stakes, or question ending in '?', no follow request; OCR of closing frames and the last caption cues must carry that line; cut sheet must carry its first words.","id":"P13-D4-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-D.md; 08-audit/checks/reviews/transcripts/audit-grok-D.md; 08-audit/checks/reviews/transcripts/round1-D.md","status":"fixed","title":"ending hardcoded to 'What should we build next'","verdict":"Real"}
   352  {"file":"08-audit/checks/D4.py","finding_ids":["R634","R061"],"fix":"A fresh Jev call (jev_noul, frame 0.1 s scaled to 640 px) must give p>=0.5 for a face or the real object; no answer fails. The qc hook.first_frame trust part is removed. At run time Jev returned no answer, so the part fails closed.","id":"P13-D4-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-D.md; 08-audit/checks/reviews/transcripts/round1-D.md","status":"fixed","title":"first-frame subject judgment trusted qc flag","verdict":"Real"}
   353  {"file":"08-audit/checks/D5.py","finding_ids":["R062","R279","R449"],"fix":"Requires v1 and v2 before measuring. The 'lufs None TypeError' aside is false: loudness() returns None without an I match and the part fails.","id":"P13-D5-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md; 08-audit/checks/reviews/transcripts/audit-carbon-D.md; 08-audit/checks/reviews/transcripts/audit-deepseek-D.md","status":"fixed","title":"no versions passed vacuously","verdict":"Real"}
   354  {"file":"08-audit/checks/D5.py","finding_ids":["R063"],"fix":"The same ebur128 argv is re-run (cached) and a non-zero exit fails the part.","id":"P13-D5-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md","status":"fixed","title":"loudness accepted from failed decodes","verdict":"Real"}
   355  {"file":"08-audit/checks/D5.py","finding_ids":["R064"],"fix":"render.py now runs loudnorm in two passes and writes render.json (loudnorm pass-1 input_i/input_tp/input_lra/input_thresh/target_offset and the pass-2 filter string) bound to the final's sha256; run.py puts render.json in the pack and the manifest. D5 checks per version that render.json is about this final, pass 1 measured the four values, the pass-2 filter carries exactly those numbers (linear, -14 LUFS, TP <= -1) and the measured final meets them. Day 1 v1, v2, v3 regenerated; all three pass.","id":"P13-D5-3","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/round1-D.md","status":"fixed","title":"two-pass loudnorm not proven","verdict":"Real"}
   356  {"file":"08-audit/checks/D6.py","finding_ids":["R065"],"fix":"ocr_png returns None for a missing PNG or failed ffmpeg/tesseract; None fails the scan and planted-frame parts.","id":"P13-D6-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md","status":"fixed","title":"OCR failure read as clean","verdict":"Real"}
   357  {"file":"08-audit/checks/D6.py","finding_ids":["R455"],"fix":"Every script line (script bound by manifest sha) must have evidence_ref(s) naming an id in data/events.jsonl. Current data fails honestly: 0 of 7 lines traced.","id":"P13-D6-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-D.md","status":"fixed","title":"day-log trace not checked","verdict":"Real"}
   358  {"file":"08-audit/checks/D6.py","finding_ids":["R274","R632"],"fix":"Requires video_sha256 == final sha, fps 2, unmasked_hits 0, frames_expected >= count recomputed from ffprobe, ocr_frames >= frames_expected, pending_masks an empty list. jev_ok is still the recorded Jev scan (bound to the bytes); the check's own 2 fps OCR (D6-4) is the independent half.","id":"P13-D6-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-D.md; 08-audit/checks/reviews/transcripts/audit-grok-D.md","status":"fixed","title":"redactions.json not bound, zero counts, pending_masks","verdict":"Real"}
   359  {"file":"08-audit/checks/D6.py","finding_ids":["R067","R454","R631"],"fix":"Own OCR now runs at 2 fps over every version's whole final (8 threads); frame count must cover the duration, and any failed read fails.","id":"P13-D6-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md; 08-audit/checks/reviews/transcripts/audit-deepseek-D.md; 08-audit/checks/reviews/transcripts/audit-grok-D.md","status":"fixed","title":"own scan v1-only at 1 fps","verdict":"Real"}
   360  {"file":"08-audit/checks/D6.py","finding_ids":["R066","R068","R269","R450","R628"],"fix":"D6 no longer trusts seeded-tests.json: a scratch engine root links the latest pack and the real code, and the check calls the production seeded_negation, seeded_edl and seeded_name and requires caught true for each (all three caught on v3). It also diffs the cached original transcript inside the kept src ranges against a fresh whisper transcription of each final's audio: every negation spoken in the kept ranges must be heard, difflib ratio >= 0.85 (v1 1.0, v2 and v3 pass), with a negative control (a dropped negation is flagged; 196 words from outside the kept ranges score 0.31).","id":"P13-D6-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md; 08-audit/checks/reviews/transcripts/audit-carbon-D.md; 08-audit/checks/reviews/transcripts/audit-deepseek-D.md; 08-audit/checks/reviews/transcripts/audit-grok-D.md","status":"fixed","title":"seeded tests and quiet-word diff trusted","verdict":"Real"}
   361  {"file":"08-audit/checks/D6.py","finding_ids":["R069","R448"],"fix":"Pending is now decided by qc.tick.verify_tick on the latest final against the live gate ledger (Store(root), identity, rehearsal=False); bare ledger rows no longer clear it; an unreadable ledger keeps it pending.","id":"P13-D6-6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md; 08-audit/checks/reviews/transcripts/audit-deepseek-D.md","status":"fixed","title":"human tick cleared by any Slack approve row","verdict":"Real"}
   362  {"file":"08-audit/checks/D7.py","finding_ids":["R462"],"fix":"Reference urls must be https with a public-looking host: example.*, .invalid, .test, .example, .localhost, .local, bare IPs and dotless hosts are rejected. Not archived/fetched (no network spend).","id":"P13-D7-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-D.md","status":"fixed","title":"reference url accepted on https prefix","verdict":"Real"}
   363  {"file":"08-audit/checks/D7.py","finding_ids":["R070"],"fix":"D7 no longer calls mb check: it copies the motion folder to a temp dir, runs mb stage into a temp stage, and runs npx hyperframes@0.9.70 check per block itself (cache off). Nothing is written in the tree. Current data: 12 of 12 pass.","id":"P13-D7-2","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/round1-D.md","status":"fixed","title":"mb check wrote the real _reports","verdict":"Real"}
   364  {"file":"08-audit/checks/D7.py","finding_ids":["R273","R638"],"fix":"D7 now produces the lint, validate, copy-lint, token-sync and rebrand results itself: it parses each block's variables and params.schema.json, reads the copy rules from 05-brand/claims.md, compares every block's brand regions with brand.json without running sync, and renders a scratch copy with the accent changed through `npx hyperframes snapshot` (control render and saved frames compared with ffmpeg psnr). The hyperframes check was already run directly. The mb tool still runs in addition and must agree.","id":"P13-D7-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-D.md; 08-audit/checks/reviews/transcripts/audit-grok-D.md","status":"fixed","title":"hyperframes, lint, sync and rebrand trusted from mb stdout","verdict":"Real"}
   365  {"file":"08-audit/checks/D7.py","finding_ids":["R071"],"fix":"A 'saved frame PNGs differ from a fresh render' note for a block now fails the rebrand part.","id":"P13-D7-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md","status":"fixed","title":"stale saved PNGs accepted in rebrand test","verdict":"Real"}
   366  {"file":"08-audit/checks/D7.py","finding_ids":["R282"],"fix":"Template and pack block lists keep only string ids that are in EXPECT and installed; dicts without 'block' no longer crash.","id":"P13-D7-5","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-carbon-D.md","status":"fixed","title":"block usage: invented names and dict crash","verdict":"Real"}
   367  {"file":"08-audit/checks/D7.py","finding_ids":["R639","R072"],"fix":"The cut pipeline now writes blocks.json per version (final sha256, installed template hashes, time ranges, variables) and puts it in the pack. D7 binds it to the render: final sha matches, template hashes match the installed blocks, time ranges fit the probed duration, and for blocks with text an OCR of the final inside the block's range (several samples) is compared with the same OCR outside it. Day 1 has the blocks it names on every version.","id":"P13-D7-6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-D.md; 08-audit/checks/reviews/transcripts/round1-D.md","status":"fixed","title":"block usage not bound to the render","verdict":"Real"}
   368  {"file":"08-audit/checks/D7.py","finding_ids":["R073"],"fix":"Added checklib.panel_part(ctx, 'motion', ...). It fails until a motion stills panel verdict exists (needs: 03-pipelines/judge: a 'motion' panel kind).","id":"P13-D7-7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md","status":"fixed","title":"no PANEL condition","verdict":"Real"}
   369  {"file":"08-audit/checks/D8.py","finding_ids":["R074","R280"],"fix":"Every file in each pack folder except manifest.json must be a manifest output, and every output must re-hash.","id":"P13-D8-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md; 08-audit/checks/reviews/transcripts/audit-carbon-D.md","status":"fixed","title":"manifest coverage not checked","verdict":"Real"}
   370  {"file":"08-audit/checks/D8.py","finding_ids":["R075"],"fix":"Every review check runs for every version.","id":"P13-D8-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md","status":"fixed","title":"review page checked for v1 only","verdict":"Real"}
   371  {"file":"08-audit/checks/D8.py","finding_ids":["R076","R456","R642"],"fix":"review.html is parsed with html.parser: any src/href (not <a>)/poster/data/srcset/background/action with scheme:// or //, CSS url(//...) or @import in style blocks and attributes, and fetch/import/XHR.open/WebSocket/EventSource/sendBeacon/importScripts to an absolute URL fail. Local links strip ?query/#fragment and must resolve.","id":"P13-D8-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md; 08-audit/checks/reviews/transcripts/audit-deepseek-D.md; 08-audit/checks/reviews/transcripts/audit-grok-D.md","status":"fixed","title":"offline test bypassable","verdict":"Real"}
   372  {"file":"08-audit/checks/D8.py","finding_ids":["R459","R077"],"fix":"Each embedded cut out_t must be within 0.05 s of the edl cut at the same index; nine rules each with a non-empty 'rule'; replayCut must be defined and called in script text with comments stripped. Clicking the controls in a browser is not done.","id":"P13-D8-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-D.md; 08-audit/checks/reviews/transcripts/round1-D.md","status":"fixed","title":"cut replay and rules proven by counts and strings","verdict":"Real"}
   373  {"file":"08-audit/checks/D8.py","finding_ids":["R641","R271"],"fix":"Change requests are mapped by from_version/to_version (the file stores from-manifest as v1_manifest_sha256 and to-manifest as v2_manifest_sha256); all three manifest hashes must exist; v1 intact via c2; 0 < wall_s <= 600 / 300.","id":"P13-D8-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-D.md; 08-audit/checks/reviews/transcripts/audit-carbon-D.md","status":"fixed","title":"change-request keys, None hashes and negative wall time","verdict":"Real"}
   374  {"file":"08-audit/checks/D8.py","finding_ids":["R272","R457"],"fix":"cut.seeded.approval_demo is re-run here against copies of budget, versions.lock, people and the v1/v2 pack files in a temp root (its rehearsal store and output file stay there). Requires allowed [T,F,F,F,T,F], digests differ, payload.final_sha256 among changed fields, tick follows ledger. Current data passes.","id":"P13-D8-6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-D.md; 08-audit/checks/reviews/transcripts/audit-deepseek-D.md","status":"fixed","title":"approval demo trusted from json","verdict":"Real"}
   375  {"file":"08-audit/checks/D8.py","finding_ids":["R078","R458","R640"],"fix":"D8 measures the timing claims itself: it builds a scratch engine root (real code, brand, templates, raw footage linked; v1 pack, data and transcript cache copied), runs the real `engine cut revise` for 'use L3-t3' (v2, limit 600 s) and 'restore the word at 00:08' (v3, limit 300 s) with its own clock (v2 89.4 s, v3 88.0 s), checks the new packs verify, differ from their base, keep the base intact and show the requested change in edl.json, and re-runs the kill-and-replay (SIGKILL leaves no final, replay gives one canonical file, same edit list, no model call). Making this stable needed one QC change: a price hit on a frame now needs a second read (qc/runner.py confirm_banned_frames), since a dim cursor glyph read as '(euro) 0' failed one render of three identical edits.","id":"P13-D8-7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md; 08-audit/checks/reviews/transcripts/audit-deepseek-D.md; 08-audit/checks/reviews/transcripts/audit-grok-D.md","status":"fixed","title":"revision timing and recovery test trusted from receipts","verdict":"Real"}
   376  {"file":"08-audit/checks/D8.py","finding_ids":["R079"],"fix":"The VerifyPack cut tests copy the pack into a temporary directory, not 07-outputs/.../day01/.verify-copy-*; no stray folder remains under day01 after the suite runs.","id":"P13-D8-8","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/round1-D.md","status":"fixed","title":"cut tests write .verify-copy under day01","verdict":"Real"}
   377  {"file":"08-audit/checks/D8.py","finding_ids":["R080"],"fix":"checklib.human with record_ids=('D8-timed-review',) passes only on a signed record that decisions.status re-verifies on Slack (verify_row); a bare or unverified row stays waiting. That is the HUMAN contract in the brief.","id":"P13-D8-9","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md","status":"false","title":"recorded D8-timed-review passes the HUMAN row","verdict":"False positive"}
   378  {"file":"08-audit/checks/E1.py","finding_ids":["R081","R470","R297"],"fix":"Now requires r_frame_rate and avg_frame_rate both 30/1, plus an ffprobe frame-timestamp pass: more than 30 steps, every step within 0.002 of 1/30 s, and ffprobe must exit 0. A missing LUFS value now fails instead of raising. The manifest part requires all three films listed and every output re-hashed for v1 and v2. Verify run verify-20261119T192718Z-84a4: every film reads 1950/750/750 frames, step 0.033333-0.033334.","id":"P13-E1-01","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-E.md; 08-audit/checks/reviews/transcripts/audit-deepseek-E.md; 08-audit/checks/reviews/transcripts/audit-carbon-E.md","status":"fixed","title":"Frame rate checked only nominally","verdict":"Real"}
   379  {"file":"08-audit/checks/E1.py","finding_ids":["R082"],"fix":"Two new parts per film, v1 and v2: container and stream metadata tags are scanned for watermark or stock-tool names, and the OCR words from the five sampled frames get the same scan. A visual logo watermark with no text or tag is still not detected; that would need an image model.","id":"P13-E1-02","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/round1-E.md","status":"fixed","title":"D1 'no watermark' never checked","verdict":"Real"}
   380  {"file":"08-audit/checks/E1.py","finding_ids":["R083","R469"],"fix":"The vertical film is checked against 05-brand/safe-zones.json adopted.content_bands (stepped union, 4 px OCR tolerance). A separate part fails if the adopted bands are missing. 16x9 and 1x1 keep a 90% title-safe box, because the rubric's safe zone is defined for the vertical film only.","id":"P13-E1-03","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-E.md; 08-audit/checks/reviews/transcripts/audit-deepseek-E.md","status":"fixed","title":"Safe zone uses an invented box, not the adopted bands","verdict":"Real"}
   381  {"file":"08-audit/checks/E1.py","finding_ids":["R084","R291","R657"],"fix":"OCR now covers all three formats of v1 and v2 at five frames placed in proportion to each probed duration. An ffmpeg or tesseract failure fails the part, and at least 15 confident words must be read. Moving -ss to after -i is for accuracy only; its old place was not itself a defect.","id":"P13-E1-04","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-E.md; 08-audit/checks/reviews/transcripts/audit-carbon-E.md; 08-audit/checks/reviews/transcripts/audit-grok-E.md","status":"fixed","title":"OCR covered one format at fixed times and passed on failed OCR","verdict":"Real"}
   382  {"file":"08-audit/checks/E1.py","finding_ids":["R085","R471"],"fix":"Per format (16x9, 9x16, 1x1): framemd5 of v1 and v2, the set of differing scenes must equal the scenes whose source changed, frame counts equal the timeline, identity.formats[fmt].changed must match, and both film hashes must equal identity.json. Verify: differing s05-approve (16x9) and c03-approve (9x16, 1x1), matching the source diff.","id":"P13-E1-05","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-E.md; 08-audit/checks/reviews/transcripts/audit-deepseek-E.md","status":"fixed","title":"v2 identity checked on one format only","verdict":"Real"}
   383  {"file":"08-audit/checks/E1.py","finding_ids":["R086","R289","R472","R655"],"fix":"The expected changed set now comes from the scene-source diff between v1 and v2 scenes.json. v2 must carry parent.scenes_sha256 equal to the v1 scenes.json hash and note_sha256 equal to the reviewer-note hash. Each change in the note's json block must be applied in v2 sources. identity.changed_scenes must equal that set and v2.changed_scenes.","id":"P13-E1-06","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-E.md; 08-audit/checks/reviews/transcripts/audit-carbon-E.md; 08-audit/checks/reviews/transcripts/audit-deepseek-E.md; 08-audit/checks/reviews/transcripts/audit-grok-E.md","status":"fixed","title":"Hard-coded changed scene; v2 not bound to its parent or note","verdict":"Real"}
   384  {"file":"08-audit/checks/E2.py","finding_ids":["R650"],"fix":"Added (?<!\\w)#1\\b. 'Be #1' is now in the planted list and is caught.","id":"P13-E2-07","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-E.md","status":"fixed","title":"'#1' not matched by the promise regex","verdict":"Real"}
   385  {"file":"08-audit/checks/E2.py","finding_ids":["R292","R645"],"fix":"Receipts need real 64-hex hashes that match the bytes re-hashed here. A bad expect regex (re.error) fails the receipt, and the match must contain at least 3 letters, so an empty or wildcard pattern no longer passes. observed_ok must be True, and each state needs exactly one receipt.","id":"P13-E2-08","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-E.md; 08-audit/checks/reviews/transcripts/audit-grok-E.md","status":"fixed","title":"Receipt hashes and expect regex trusted blindly","verdict":"Real"}
   386  {"file":"08-audit/checks/E2.py","finding_ids":["R296"],"fix":"Text is stripped of * _ ` before the scan. Headline, support and kicker of all three formats of v1 and v2 are scanned, plus the C## and scene rows of both claims.md files and the OCR of every scene frame. Kicker is a section label and is not required in claims.md, but it is scanned.","id":"P13-E2-09","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-carbon-E.md","status":"fixed","title":"Promise scan missed markdown, formats and v2","verdict":"Real"}
   387  {"file":"08-audit/checks/E2.py","finding_ids":["R087"],"fix":"The regex is broader (earn, revenue, rank, top N, #1, Nx, N%, get/boost/grow ... leads/sales/customers, results in N, grow your), and it now runs over film OCR too. The rubric's 'Jev and Sol claim check' has no artifact this check can re-validate. Needs: 03-pipelines/product: a claim-check step that writes an input-hash-bound Sol and Jev verdict per version, so E2 can re-validate it the way it does jev.json.","id":"P13-E2-10","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-E.md","status":"open","title":"No Sol and Jev claim check, only a local regex","verdict":"Real, open"}
   388  {"file":"08-audit/checks/E2.py","finding_ids":["R649"],"fix":"Each scene's mid frame in every format of v1 and v2 is OCR'd at 2x. The text goes into the promise and shipped scans, and any decode or OCR failure fails the part.","id":"P13-E2-11","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-E.md","status":"fixed","title":"On-screen promises not read from the films","verdict":"Real"}
   389  {"file":"08-audit/checks/E2.py","finding_ids":["R088","R288"],"fix":"Every recreated-UI (capture) scene in every format of v1 and v2 must read 'simplified' by OCR at mid-scene. If the first read misses it, a second read of the same frame, gray and inverted, is tried; light letter-spaced pill text needs this. The 1x1 c04-agents frame at 19.0 s was verified by hand to read SIMPLIFIED RECREATION on that second pass. The single E2 verify run (verify-20261119T192926Z-a290) came before the second pass was added and flagged only those two frames.","id":"P13-E2-12","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-E.md; 08-audit/checks/reviews/transcripts/audit-carbon-E.md","status":"fixed","title":"'Simplified' label never read from the frames","verdict":"Real"}
   390  {"file":"08-audit/checks/E2.py","finding_ids":["R089","R284","R463","R644"],"fix":"jevcheck.validate(jev.json, root, work=temp dir) now runs and must return no problems. It re-cuts every frame of v1 and v2 in all formats, re-hashes them, checks every probability and requires the logged jev-mcp calls in data/runs.jsonl. An exception counts as a problem. The temp work dir keeps writes out of assets/. Verify: 24/24, 0 problems.","id":"P13-E2-13","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-E.md; 08-audit/checks/reviews/transcripts/audit-carbon-E.md; 08-audit/checks/reviews/transcripts/audit-deepseek-E.md; 08-audit/checks/reviews/transcripts/audit-grok-E.md","status":"fixed","title":"Jev consistency read from a summary file","verdict":"Real"}
   391  {"file":"08-audit/checks/E2.py","finding_ids":["R090","R290","R466","R654"],"fix":"For every captured state shown in v1 and v2, fidelity.md must have a '## State `st`' section. It must name that state's receipt ID, the served build ID and a screenshot sha prefix that matches the re-hash, plus B## behaviour rows marked ok with backtick evidence. At least 3 states are required. Verify: 6 states per version, no problems.","id":"P13-E2-14","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-E.md; 08-audit/checks/reviews/transcripts/audit-carbon-E.md; 08-audit/checks/reviews/transcripts/audit-deepseek-E.md; 08-audit/checks/reviews/transcripts/audit-grok-E.md","status":"fixed","title":"fidelity.md mapping not tied to the captures","verdict":"Real"}
   392  {"file":"08-audit/checks/E2.py","finding_ids":["R473"],"fix":"v2 goes through the same mapping, fidelity, OCR and promise scans. The HUMAN part requires `engine product tick verify --version v1` and `--version v2` to each print OK:, which re-reads the signed Slack reply live. Also removed record_ids=('E2-claims-tick',): that id is EXTERNAL in decisions.py, never in RECORDS, so the row could never clear.","id":"P13-E2-15","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-E.md","status":"fixed","title":"v2 not scanned; its tick never required","verdict":"Real"}
   393  {"file":"08-audit/checks/E2.py","finding_ids":["R643"],"fix":"`engine product tick verify` runs tick.verify, which re-reads the Slack thread and prints OK: only for a valid signed approve reply. E2 now also requires that the output starts with OK:, not only exit 0. A bare ledger row cannot satisfy it.","id":"P13-E2-16","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-E.md","status":"false","title":"Tick verify trusts exit code","verdict":"False positive"}
   394  {"file":"08-audit/checks/E3.py","finding_ids":["R285","R092","R468","R647","R093"],"fix":"Withheld names are matched with word-boundary regexes (multi-word names allow up to 3 separator characters) over the curated texts and the OCR of every film and still. Any ffmpeg or tesseract failure fails the part. With 0 candidates on file, the planted re-run (separate cluster) proves the gate catches a name. Requiring brand.json to list candidates is not in the rubric, so that is left unchanged.","id":"P13-E3-17","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-E.md; 08-audit/checks/reviews/transcripts/round1-E.md; 08-audit/checks/reviews/transcripts/audit-deepseek-E.md; 08-audit/checks/reviews/transcripts/audit-grok-E.md","status":"fixed","title":"Name scan vacuous; OCR names and tesseract failures ignored","verdict":"Real"}
   395  {"file":"08-audit/checks/E3.py","finding_ids":["R091"],"fix":"Dropped the 'no name stored' clause. The part now checks only that name_approved and price_approved are real booleans; rendering is checked by the scans.","id":"P13-E3-18","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-E.md","status":"fixed","title":"Brand part demanded no stored name","verdict":"Real"}
   396  {"file":"08-audit/checks/E3.py","finding_ids":["R293","R648"],"fix":"The curated list now covers product scenes, claims and fidelity for v1 and v2, stills alt text and source html, AEO pages, emails, week and day scripts, and Day 1 captions; each group must be non-empty. URLs are stripped before the price scan. Stills, covers and every film of v1 and v2 are OCR'd. Scanning every file under 07-outputs was tried and is wrong: it flags internal research and evidence snapshots ($1M in an intel digest, ad spend in hooks.json) that are not shipped.","id":"P13-E3-19","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-E.md; 08-audit/checks/reviews/transcripts/audit-grok-E.md","status":"fixed","title":"Price and name scan covered too few files","verdict":"Real"}
   397  {"file":"08-audit/checks/E3.py","finding_ids":["R094","R476","R656"],"fix":"Each film must give at least int(duration*rate)-1 OCR frames at its sample rate (0.5 fps for v1 16x9, 0.25 fps for the rest). Verify: 85 images, no errors.","id":"P13-E3-20","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-E.md; 08-audit/checks/reviews/transcripts/audit-deepseek-E.md; 08-audit/checks/reviews/transcripts/audit-grok-E.md","status":"fixed","title":"OCR frame count not checked","verdict":"Real"}
   398  {"file":"08-audit/checks/E3.py","finding_ids":["R283","R095","R464","R646"],"fix":"Every shipped text that claims canvas-made work needs a record, from data/canvas-claims.jsonl or O/canvas-claims.json, whose file ends with that path. The record needs a non-empty project_id and existing export_receipt and tool_trace paths. Planted 'made in the canvas' and Keel lines are caught.","id":"P13-E3-21","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-E.md; 08-audit/checks/reviews/transcripts/round1-E.md; 08-audit/checks/reviews/transcripts/audit-deepseek-E.md; 08-audit/checks/reviews/transcripts/audit-grok-E.md","status":"fixed","title":"Canvas claims not tied to records","verdict":"Real"}
   399  {"file":"08-audit/checks/E3.py","finding_ids":["R096","R286","R474","R653"],"fix":"Re-run in a temp dir: a temp brand.json with name_candidates=['Fieldwork Studio'] goes through hg7.load_policy with the real claims.md. A planted caption and price must hit and a clean control must not. A planted PNG frame (PIL, size 80) and a control are encoded as 2 s mp4s and run through hg7.ocr_gate, the QC rule 6 code path. Verify: planted 2/2 frames hit, control 0/2.","id":"P13-E3-22","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-E.md; 08-audit/checks/reviews/transcripts/audit-carbon-E.md; 08-audit/checks/reviews/transcripts/audit-deepseek-E.md; 08-audit/checks/reviews/transcripts/audit-grok-E.md","status":"fixed","title":"Planted-name test did not plant","verdict":"Real"}
   400  {"file":"08-audit/checks/E3.py","finding_ids":["R465"],"fix":"For every Day 1 pack version (at least one required), qc.json rules.name and rules.price must pass, and qc.sha256 must equal the hash of final-9x16.mp4 re-computed here. Verify: v1, v2 and v3 match.","id":"P13-E3-23","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-E.md","status":"fixed","title":"qc.json not bound to the final bytes","verdict":"Real"}
   401  {"file":"08-audit/checks/E4.py","finding_ids":["R097","R294"],"fix":"The clip hash is re-computed. Usage counts if product hook_media entries carry that hash and source broll-01 with distinct, valid aspects, or a day01 pack manifest or inputs names the hash. Each consuming manifest must say ai_generated true and carry a higgsfield entry matching the job ID, model, credits and prompt.","id":"P13-E4-24","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-E.md; 08-audit/checks/reviews/transcripts/audit-carbon-E.md","status":"fixed","title":"Usage checked as a count only","verdict":"Real"}
   402  {"file":"08-audit/checks/E4.py","finding_ids":["R098","R475"],"fix":"Per used aspect, three frames across the hook scene are correlated (32x18 gray) with the clip under the same scale and crop. Each must be 0.5 or more and at least 0.2 above a later scene of the same film, and a flat clip (stddev under 5) fails. Measured: 0.61-0.79 against the clip and -0.16 to 0.10 for a later scene; a flipped clip gives negative values.","id":"P13-E4-25","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-E.md; 08-audit/checks/reviews/transcripts/audit-deepseek-E.md","status":"fixed","title":"Clip-in-film check was one loose frame difference","verdict":"Real"}
   403  {"file":"08-audit/checks/E4.py","finding_ids":["R099"],"fix":"Three Jev calls per run, bounded by the loop, through checklib.jev_noul. Jev calls are allowed and are not spend. The frames now sit at 15/50/85% of the probed clip duration, and a frame that is not extracted fails the part instead of being sent.","id":"P13-E4-26","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-E.md","status":"false","title":"Jev calls called spend","verdict":"False positive"}
   404  {"file":"08-audit/checks/E4.py","finding_ids":["R295","R467","R100","R652"],"fix":"Timestamps are parsed from a leading ISO token and must carry a timezone; a naive or unparsable one fails instead of crashing. Order must be probe <= job created_at <= ledger row. The probe must hold `higgsfield generate cost <job_type>`. Probe credits must equal the ledger amount. The ledger cost_probe must hold the same timestamp, model and credits. Manifest, job and ledger must agree on job ID, model, credits and prompt.","id":"P13-E4-27","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-E.md; 08-audit/checks/reviews/transcripts/audit-deepseek-E.md; 08-audit/checks/reviews/transcripts/round1-E.md; 08-audit/checks/reviews/transcripts/audit-grok-E.md","status":"fixed","title":"Cost-probe order and ledger binding fragile","verdict":"Real"}
   405  {"file":"08-audit/checks/E4.py","finding_ids":["R101","R287","R477","R651"],"fix":"Caps must be 300 a week and 150 a package. Recomputed from data/spend.jsonl: Higgsfield credits per ISO week must be 300 or less, and the clip's package total 150 or less. A Higgsfield row not in credit/credits, without a numeric amount or with no timezone-aware created_at fails the part. Verify: 2026-W47 22.5; P07 22.5.","id":"P13-E4-28","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-E.md; 08-audit/checks/reviews/transcripts/audit-carbon-E.md; 08-audit/checks/reviews/transcripts/audit-deepseek-E.md; 08-audit/checks/reviews/transcripts/audit-grok-E.md","status":"fixed","title":"Weekly cap trusted, not recomputed","verdict":"Real"}
   406  {"file":"08-audit/checks/E4.py","finding_ids":["R102"],"fix":"Real: the JevLib tests in 03-pipelines/stills/tests/test_stills.py extend unittest.TestCase, not RootCase, so jevlib.ask writes through models.record_external_call into the engine's data/runs.jsonl. The fix is outside E4.py. Needs: 03-pipelines/stills/tests/test_stills.py: make the JevLib tests a RootCase or temp root.","id":"P13-E4-29","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-E.md","status":"open","title":"Stills tests log Jev calls into the real runs.jsonl","verdict":"Real, open"}
   407  {"file":"08-audit/checks/F1.py","finding_ids":["R119","R491","R664"],"fix":"Counts every OCR word with conf>=30 (TSV text split into words, 1-char words included) AND the visible words of source/slide-NN.html via HTMLParser (style/script/head skipped); fails if either is >30, if the OCR read is empty, or if the source has no text.","id":"P13-F1-wordcount","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-FG.md; 08-audit/checks/reviews/transcripts/audit-deepseek-FG.md; 08-audit/checks/reviews/transcripts/audit-grok-FG.md","status":"fixed","title":"30-word cap drops 1-char and low-confidence OCR words","verdict":"Real"}
   408  {"file":"08-audit/checks/F1.py","finding_ids":["R663","R307"],"fix":"OCR size rule: words with a capital/digit/ascender need box h>=27, x-height-only words (len>=2) need h>=14. CSS rule now parses font-size and the font shorthand in <style> and style= attrs with px/rem/em/pt and decimals, every value inside clamp/min/max; a keyword or % font-size counts as too small. Computed default (unstyled 16px) text needs a browser render; the source word count plus OCR size rule cover that case instead.","id":"P13-F1-textsize","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-FG.md; 08-audit/checks/reviews/transcripts/audit-carbon-FG.md","status":"fixed","title":"40px rule misses x-height words and rem/em/clamp/shorthand sizes","verdict":"Real"}
   409  {"file":"08-audit/checks/F1.py","finding_ids":["R103","R311","R668"],"fix":"role() uses an HTMLParser (single or double quotes, nested tags). Headline words must appear as whole OCR tokens in order, threshold min(3, len). Question regex covers wh-words, auxiliaries, contractions and a leading quote; the 4+ words rule is dropped. Source headline word count still <=9.","id":"P13-F1-headline","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-FG.md; 08-audit/checks/reviews/transcripts/audit-carbon-FG.md; 08-audit/checks/reviews/transcripts/audit-grok-FG.md","status":"fixed","title":"Headline/question match: substring, fixed 3 words, narrow regex, double-quote-only role()","verdict":"Real"}
   410  {"file":"08-audit/checks/F1.py","finding_ids":["R669","R304"],"fix":"Reading order words (3+ letters, at least 3) must be whole OCR tokens (>=60%); alt must share 3+ words with the slide OCR. jev.json is no longer trusted: one fresh jev_noul per slide asks about its own alt (>=0.6) and the next slide's alt as a mismatched control (<=0.4). That is 6 bounded calls.","id":"P13-F1-alt","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-FG.md; 08-audit/checks/reviews/transcripts/audit-carbon-FG.md","status":"fixed","title":"Alt text trusted from jev.json; reading order substring match","verdict":"Real"}
   411  {"file":"08-audit/checks/F1.py","finding_ids":["R104"],"fix":"F1 now parses `engine stills check --json` and ignores problems prefixed cover-NN/control. But the pipeline's 'files' gate returns early on any problem among the 9 PNGs, so a broken cover can still hide the slide gates. needs: 03-pipelines/stills/check.py: a --only slides (or per-group) mode, or a files gate that does not return early.","id":"P13-F1-stills-gates","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-FG.md","status":"open","title":"stills check couples F1 to F2 covers","verdict":"Real, open"}
   412  {"file":"08-audit/checks/F1.py","finding_ids":["R105","R485"],"fix":"checklib.panel_part authenticates each pack from bytes (ledger, key commitment, ballots) and, with examples=, requires the newest pack whose candidate digest equals the asset's current bytes to pass.","id":"P13-F1-panel","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-FG.md; 08-audit/checks/reviews/transcripts/audit-deepseek-FG.md","status":"fixed","title":"panel_part trusts a cached verdict, not bound to the current slides","verdict":"Real"}
   413  {"file":"08-audit/checks/F2.py","finding_ids":["R483","R306","R667"],"fix":"The title is read from source/cover-NN.html (data-role=title, tags read as word breaks) and must equal the audit title. The zone check uses conf>=30 whole-word fuzzy hits (ratio>=0.75), at least half the distinct title words found. Any title-height box (>=0.5x median hit height) outside x 0-1080 / y 285-1635 fails, so small badges no longer false-fail.","id":"P13-F2-title-source","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-FG.md; 08-audit/checks/reviews/transcripts/audit-carbon-FG.md; 08-audit/checks/reviews/transcripts/audit-grok-FG.md","status":"fixed","title":"Expected cover title comes from audit.json; loose substring zone match","verdict":"Real"}
   414  {"file":"08-audit/checks/F2.py","finding_ids":["R106","R478"],"fix":"Under the gate rules, bounded TypeSafe Jev calls (jev_noul) are allowed. F2 makes a fixed 9 calls per run (6 readback, 3 event choice); none are unbounded.","id":"P13-F2-jev-spend","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-FG.md; 08-audit/checks/reviews/transcripts/audit-deepseek-FG.md","status":"false","title":"Fresh Jev calls called billable spend","verdict":"False positive"}
   415  {"file":"08-audit/checks/F2.py","finding_ids":["R107","R305","R489","R662"],"fix":"Adds one fresh TypeSafe Jev multiple-choice call per cover on F2's own 180x320 downscale (jev-decide, same clean env as checklib; jev_noul is yes/no only and per-option yes/no scores were not comparable). The options are built from the editable source/beat.json (event + event_distractors), not jev.json. Pass: choice == true event, p>=0.6, every other <=0.4. The recorded event is also fully checked: passed, choice==true_label, prob>=0.6, others<=0.4, sha(sent_file)==sent_sha256, and sent_sha256 equal to the 180x320 readback's. Verify result: cover-01 0.97 and cover-03 0.93 pass; cover-02 ('20 could break it') gets 0.30 vs 0.28 for 'Twenty people could break the build', so F2 now fails on a real content weakness the recorded run (0.82) hid. The fix is cover-02's title/kicker in the stills pipeline, not this check.","id":"P13-F2-event","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-FG.md; 08-audit/checks/reviews/transcripts/audit-carbon-FG.md; 08-audit/checks/reviews/transcripts/audit-deepseek-FG.md; 08-audit/checks/reviews/transcripts/audit-grok-FG.md","status":"fixed","title":"Event identification trusts stored event.passed","verdict":"Real"}
   416  {"file":"08-audit/checks/G1.py","finding_ids":["R487","R299","R670","R108","R298","R659"],"fix":"replay_bad() checks the exact check keys and values (Google 5/16 & 9/20, Perplexity 0/16 & 2/20). The fresh replay parses tmp/a/replay-baseline.json. The drop run reads replay-baseline-drop-perplexity.json, requires rc==1, perplexity checks observed 'missing' and pass False, summary state missing, visible/citation None, and dropped==['perplexity']. A missing file fails.","id":"P13-G1-replay","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-FG.md; 08-audit/checks/reviews/transcripts/audit-carbon-FG.md; 08-audit/checks/reviews/transcripts/audit-grok-FG.md; 08-audit/checks/reviews/transcripts/round1-FG.md","status":"fixed","title":"Replay/drop checks vacuous; wrong drop filename; ratios not checked","verdict":"Real"}
   417  {"file":"08-audit/checks/G1.py","finding_ids":["R488","R671"],"fix":"Requires 3 distinct prompt ids, with 17 among them.","id":"P13-G1-pages","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-FG.md; 08-audit/checks/reviews/transcripts/audit-grok-FG.md","status":"fixed","title":"Three pages with duplicate prompt ids pass","verdict":"Real"}
   418  {"file":"08-audit/checks/G1.py","finding_ids":["R312","R672"],"fix":"Each page needs entries; full 64-hex sha exact match; \\\" unescaped; quote >=15 chars after strip, found in the snapshot.","id":"P13-G1-evidence","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-FG.md; 08-audit/checks/reviews/transcripts/audit-grok-FG.md","status":"fixed","title":"Evidence quotes can be blank; sha prefix match","verdict":"Real"}
   419  {"file":"08-audit/checks/G1.py","finding_ids":["R481","R309","R109"],"fix":"claims_part rebuilds results with claimcheck.collect/merge from current pages and the raw fingerprint-bound stores (claim-check-sol.json, jev-answers.json). Claim IDs must equal the claims.md rows per page, for all 3 page dirs. 0 unsourced; every Sol entry gpt-6.1-sol with ok; claim-check.json IDs and totals must match. A stale fingerprint makes the claim unsourced, so the check fails.","id":"P13-G1-claims","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-FG.md; 08-audit/checks/reviews/transcripts/audit-carbon-FG.md; 08-audit/checks/reviews/transcripts/round1-FG.md","status":"fixed","title":"claim-check.json trusted, not tied to current claims","verdict":"Real"}
   420  {"file":"08-audit/checks/G1.py","finding_ids":["R661","R110"],"fix":"Floor removed (coverage of the actual claims is required instead). Judgments come from fingerprint-bound raw Sol/Jev records recomputed in this run, not the cached summary. A fresh Sol re-judging of all 85 claims is out of scope for a fast check (it is a metered GPT call per claim).","id":"P13-G1-claims-fresh","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-FG.md; 08-audit/checks/reviews/transcripts/round1-FG.md","status":"fixed","title":"Sol/Jev not re-run; fixed 60-claim floor","verdict":"Real"}
   421  {"file":"08-audit/checks/G1.py","finding_ids":["R111","R479"],"fix":"Runs `engine aeo lint <three page dirs>`, which writes nothing; expects PASS x3.","id":"P13-G1-lint-writes","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-FG.md; 08-audit/checks/reviews/transcripts/audit-deepseek-FG.md","status":"fixed","title":"aeo lint writes lint.json into 07-outputs","verdict":"Real"}
   422  {"file":"08-audit/checks/G1.py","finding_ids":["R486","R112","R302","R660"],"fix":"preview_part copies the aeo folder to a temp dir, deletes aeojs-check.json and runs `engine aeo preview-check --out <tmp> --port <free>` (npx aeo.js check on a loopback preview of the current bytes). It checks exit_code, pass, failed_checks, score>=90 and pages>=4 from that fresh report.","id":"P13-G1-preview","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-FG.md; 08-audit/checks/reviews/transcripts/round1-FG.md; 08-audit/checks/reviews/transcripts/audit-carbon-FG.md; 08-audit/checks/reviews/transcripts/audit-grok-FG.md","status":"fixed","title":"aeojs-check.json trusted; aeo.js never run","verdict":"Real"}
   423  {"file":"08-audit/checks/G1.py","finding_ids":["R303"],"fix":"Rows match ^\\|\\s*C\\d+\\s*\\|; the last cell must fullmatch [x]/[X] Meagan (optional surname) YYYY-MM-DD. The per-page ID reconciliation with claim-check is done in claims_part. The tot>=60 floor is not used (see R110).","id":"P13-G1-tick-regex","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-FG.md","status":"fixed","title":"Claim-row regex misses padded rows; name regex","verdict":"Real"}
   424  {"file":"08-audit/checks/G1.py","finding_ids":["R480"],"fix":"Ticks must now name Meagan exactly (a 'bot' row fails). Binding the claims files to the signed decision record needs the decision schema. needs: 03-pipelines/verify/checklib.py human() / decisions record: include a digest of the claims.md files that the signer approved.","id":"P13-G1-tick-person","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-FG.md","status":"open","title":"Bot-authored tick rows; decision digest does not bind claims","verdict":"Real, open"}
   425  {"file":"08-audit/checks/G1.py","finding_ids":["R114"],"fix":"Under the HUMAN rule, once a valid signed record exists the row passes. Returning waiting forever would be the defect.","id":"P13-G1-human-waiting","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-FG.md","status":"false","title":"human() should return waiting forever","verdict":"False positive"}
   426  {"file":"08-audit/checks/G1.py","finding_ids":["R113"],"fix":"needs: 03-pipelines/aeo/tests/test_aeo_pages.py: test_pending_ticks_are_reported_not_hidden asserts on the real acceptance pages; it should use isolated fixtures so real ticks do not break the suite.","id":"P13-G1-aeo-tests","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-FG.md","status":"open","title":"AEO test suite asserts the real claims stay unticked","verdict":"Real, open"}
   427  {"file":"08-audit/checks/G2.py","finding_ids":["R115","R300","R492","R658"],"fix":"Sender is parsed with parseaddr (2+ capitalised words, an @ address). Recipients: getaddresses over To/Cc/Bcc/Resent-*; at least one To; every address must fullmatch local@host.invalid. R492's 'exactly one address' is not in the rubric, so it is not enforced.","id":"P13-G2-recipients","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-FG.md; 08-audit/checks/reviews/transcripts/audit-carbon-FG.md; 08-audit/checks/reviews/transcripts/audit-deepseek-FG.md; 08-audit/checks/reviews/transcripts/audit-grok-FG.md","status":"fixed","title":"Raw-header recipient/sender regex","verdict":"Real"}
   428  {"file":"08-audit/checks/G2.py","finding_ids":["R116","R308","R665"],"fix":"URLs are removed before counting; asks are question sentences plus CTA imperatives (not the opt-out line), exactly one. Links are trimmed of trailing .,;:'\". R308's 'allow 0 links on cold' is false: E10 requires the source URL in the first line, so a cold draft has one link.","id":"P13-G2-ask","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-FG.md; 08-audit/checks/reviews/transcripts/audit-carbon-FG.md; 08-audit/checks/reviews/transcripts/audit-grok-FG.md","status":"fixed","title":"Ask counted as raw '?' including URLs","verdict":"Real"}
   429  {"file":"08-audit/checks/G2.py","finding_ids":["R666"],"fix":"The source URL must start with https:// and appear in the first non-greeting line, and must be one of the links.","id":"P13-G2-first-line","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-FG.md","status":"fixed","title":"Source URL may sit anywhere in body","verdict":"Real"}
   430  {"file":"08-audit/checks/G2.py","finding_ids":["R120"],"fix":"Requires distinct X-ZS-Draft-Id, distinct (segment, step), and at least 2 cold segments each with step 1.","id":"P13-G2-coverage","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/round1-FG.md","status":"fixed","title":"Counts do not prove segment/step coverage","verdict":"Real"}
   431  {"file":"08-audit/checks/G2.py","finding_ids":["R310","R490"],"fix":"lint() requires kind in {cold,warm} (E17). Cold is found by X-ZS-Kind. Every bad draft must fire all of its X-ZS-Expect-Fail codes in my lint, and `engine email lint --expect-fail <bad files>` must exit 0.","id":"P13-G2-bad-drafts","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-carbon-FG.md; 08-audit/checks/reviews/transcripts/audit-deepseek-FG.md","status":"fixed","title":"Bad drafts not run through engine lint; kind and cold detection","verdict":"Real"}
   432  {"file":"08-audit/checks/G2.py","finding_ids":["R301"],"fix":"cp/send-proof.json is deleted before `engine email proof --out cp` runs. scen_bad checks allowed, executed, required refusal codes and sink writes per scenario on both the fresh and recorded reports, and audit_chain.ok is True. Sink counts still come from the proof report; recomputing the audit hash chain from bytes needs the proof's sink/audit layout (not changed here).","id":"P13-G2-proof-stale","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-FG.md","status":"fixed","title":"Copied send-proof.json and self-reported pass trusted","verdict":"Real"}
   433  {"file":"08-audit/checks/G2.py","finding_ids":["R117"],"fix":"dry_run_default_part loads 03-pipelines/email/cli.py and parses `send request.json` with the real register() parser: execute is False, --execute gives True, func is cmd_send, and cmd_send passes execute=a.execute.","id":"P13-G2-execute-default","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-FG.md","status":"fixed","title":"CLI default to execute undetected","verdict":"Real"}
   434  {"file":"08-audit/checks/G2.py","finding_ids":["R484","R482"],"fix":"The SCEN table asserts allowed, executed, refusal codes and sink writes for S1, S2a-c, S3, S4a, S4b and S9 in both fresh and recorded reports.","id":"P13-G2-proof-scenarios","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-FG.md","status":"fixed","title":"Scenario pass flags self-reported","verdict":"Real"}
   435  {"file":"08-audit/checks/G2.py","finding_ids":["R121"],"fix":"Live preflight on both domains runs with --kind cold --eml <first cold draft> --json; Unsubscribe headers must pass.","id":"P13-G2-preflight-eml","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/round1-FG.md","status":"fixed","title":"Live preflight runs without --eml","verdict":"Real"}
   436  {"file":"08-audit/checks/G2.py","finding_ids":["R118"],"fix":"Equality with the recorded overall was removed. It now validates 4 checks with valid statuses, a valid overall, and the expected cold-sender result.","id":"P13-G2-preflight-equality","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-FG.md","status":"fixed","title":"Live DNS must equal stale recorded status","verdict":"Real"}
   437  {"file":"08-audit/checks/HG1.py","finding_ids":["R325","R687"],"fix":"SCOPES now matches any *_publish / *.publish scope plus the named posting scopes. The only exemption is 03-pipelines/gate/forbidden.json by exact path. The scope part fails when the walk reads zero files.","id":"P13-HG1-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGa.md; 08-audit/checks/reviews/transcripts/audit-grok-HGa.md","status":"fixed","title":"Scope regex is a fixed list (misses threads_content_publish, w_organization_social) and exempts every checks.py","verdict":"Real"}
   438  {"file":"08-audit/checks/HG1.py","finding_ids":["R683"],"fix":"API covers graph.facebook.com/*/(media_publish|feed|photos|videos) at any version, graph.threads.net, LinkedIn rest/posts, both YouTube upload hosts and X. Deny-list files are exempted only by exact path.","id":"P13-HG1-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGa.md","status":"fixed","title":"Publish URL regex misses /photos, /videos, Threads, LinkedIn /rest/posts and youtube.googleapis.com","verdict":"Real"}
   439  {"file":"08-audit/checks/HG1.py","finding_ids":["R496"],"fix":"03-pipelines/gate/scan.py folds string builds before the rules run: concatenation, % and .format, f-strings, \"sep\".join([...]) and module-level string constants. A hit on a folded build is reported as '(assembled from string pieces)'. gate-tests b1 test_a_publish_url_assembled_from_pieces_is_caught (concat, fstring, join, format, const_name, percent). Remaining limit: a URL built from run-time data (network, env, files) is not visible to static folding; the runner environment strips every publish credential (clean_env) so such a call has nothing to authenticate with.","id":"P13-HG1-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md","status":"fixed","title":"A publish URL assembled from concatenated string pieces escapes the regex scan","verdict":"Real, fixed"}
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
   466  {"file":"08-audit/checks/HG5.py","finding_ids":["R339","R136","R700"],"fix":"inputs must be a non-empty list of non-blank strings, and the other fields must be non-blank strings. A path must exist exactly; a glob runs only when the input itself writes '*'; '..' is refused; BRIEF.md is now checked. The lookup in the enclosing repo stays, because sell/, research/ and BRIEF.md really live one level above the engine root.","id":"P13-HGb-5.3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGb.md; 08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Input validation: prefix glob, non-list or blank fields, and BRIEF.md skipped","verdict":"Real"}
   467  {"file":"08-audit/checks/HG5.py","finding_ids":["R338","R696"],"fix":"The regex is now grouped (not ... post/publish, a whole-word 'internal' or 'never posted'). A scope that also says it may be posted (approved/ready/cleared to post, post to the grid/feed/...) fails. A manifest with no postable key is still accepted: the aeo, email, product and learning manifests have no such key, and the rubric does not ask for it, so requiring it would fail valid packs.","id":"P13-HGb-5.4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Rehearsal scope regex accepts any 'internal', even 'internal, approved to post'","verdict":"Real"}
   468  {"file":"08-audit/checks/HG5.py","finding_ids":["R521","R701","R342"],"fix":"The check now requires v1 and v2 and loops over daylib.versions(ctx). A negated 'no Higgsfield' no longer triggers the job-ID rule. R342's eml and seeded points are fixed in 5.1 and 5.2. Comparing manifest.rights to rights.json is not asked by HG5.","id":"P13-HGb-5.5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGb.md","status":"fixed","title":"Hardcoded v1-v3 loop fails a valid two-version pack","verdict":"Real"}
   469  {"file":"08-audit/checks/HG6.py","finding_ids":["R512","R139","R688"],"fix":"When a pack's rights declare a filmed or recorded person, the Day 1 frames are asked whether a person looks AI-generated. When the rights say no person was recorded (as today), any person still fails. The Day 1 UI question was not added: the footage is a real terminal screen replay, and HG6 bans generated screens, not captured ones.","id":"P13-HGb-6.1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md; 08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Day 1 frame question rejects any real person, not only a generated one","verdict":"Real"}
   470  {"file":"08-audit/checks/HG6.py","finding_ids":["R694"],"fix":"The manifest, intent and weekly-cap credits must each be a real number (not bool) before they are compared for equality.","id":"P13-HGb-6.2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Missing credits compare equal (None == None == None)","verdict":"Real"}
   471  {"file":"08-audit/checks/HG6.py","finding_ids":["R137","R328","R510"],"fix":"Five frames spread over each generated clip are now decoded from clip.mp4 into a temp folder with ffmpeg. A failed decode fails the part, and each frame gets a fresh person-and-UI Jev call. The recorded-frame part also fails a missing png_sha256.","id":"P13-HGb-6.3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGb.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md","status":"fixed","title":"Fresh Jev runs on saved PNGs, not on frames decoded from the clip","verdict":"Real"}
   472  {"file":"08-audit/checks/HG6.py","finding_ids":["R689","R138","R329"],"fix":"The check now scans every generated clip under assets/generated (a folder with job.json) on 5 decoded frames, and every Day 1 version on 4 frames. Every Higgsfield job named in any manifest under O must be one of the scanned clips. Product films and stills are code-rendered with real dashboard captures; their only generated material is that b-roll, which is scanned at source. Jev calls are bounded (5 per clip, 4 per version) and run in parallel.","id":"P13-HGb-6.4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGb.md; 08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGb.md","status":"fixed","title":"Visual scan covers only broll-01 frames 1/3/5 and v1","verdict":"Real"}
   473  {"file":"08-audit/checks/HG6.py","finding_ids":["R340","R695"],"fix":"Positive markers are now matched (synthetic voice, text-to-speech, TTS, ElevenLabs, AI narration, cloned voice and similar), after negated phrases ('no synthetic voice') are removed. Each postable Day 1 final is probed with ffprobe; one with an audio stream must state a recorded voice in its rights line. The credits None case is fixed in 6.2.","id":"P13-HGb-6.5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Synthetic-voice detection keys on the bare word 'voice'","verdict":"Real"}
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
   486  {"file":"08-audit/checks/HG8.py","finding_ids":["R697"],"fix":"The live index may now trail the fresh rebuild only by the runs.jsonl lines created since the run started (created_at >= started), and never lead it.","id":"P13-HGb-8.3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Live runs count may trail the rebuild by any amount","verdict":"Real"}
   487  {"file":"08-audit/checks/HG8.py","finding_ids":["R336"],"fix":"The db verify JSON is now parsed. It passes on counts_equal true with no differences, or on exit 1 where every difference is in runs and the bounded trail measure above holds. It also runs uncached.","id":"P13-HGb-8.4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGb.md","status":"fixed","title":"engine db verify false-fails when runs.jsonl grows during the run","verdict":"Real"}
   488  {"file":"08-audit/checks/HG9.py","finding_ids":["R148"],"fix":"compile_findings counts every BLOCK/WARN/NIT bullet in the Sol final answer and adds an open '-unaccounted-' row for each one that has no fixes row (findings.py compile_findings, the _unaccounted calls). A missing fixes file therefore yields open BLOCKs.","id":"P13-HGb-9.1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md","status":"false","title":"Transcript BLOCKs vanish when the fixes file is missing","verdict":"False positive"}
   489  {"file":"08-audit/checks/HG9.py","finding_ids":["R149"],"fix":"The check now counts every non-empty line of findings.jsonl and requires it to equal both the strict JSON-object parse count and findings.read's row count, so a torn line fails.","id":"P13-HGb-9.2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md","status":"fixed","title":"Malformed findings.jsonl lines are silently dropped","verdict":"Real"}
   490  {"file":"08-audit/checks/HG9.py","finding_ids":["R334","R698"],"fix":"The review package set must now equal P01..P12 exactly. Each row must carry model_ok, read_only, exit 0 and final_answer (which compile_findings re-derives from the transcript) as well as complete and a matching transcript hash. R334's source-digest half is open in 9.3.","id":"P13-HGb-9.4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Review count is not tied to distinct packages P01-P12 or to the transcript facts","verdict":"Real"}
   491  {"file":"08-audit/checks/HG9.py","finding_ids":["R333"],"fix":"runner.held_tracked (runner.py:131) counts a tracked BLOCK as open unless every row it names passed in this run, and score() fails the run on open BLOCKs. This is the documented tracked state in findings.py; HG9 also checks the named rows exist.","id":"P13-HGb-9.5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGb.md","status":"false","title":"Tracked BLOCK findings bypass the open-BLOCK test","verdict":"No change needed"}
   492  {"file":"08-audit/checks/HG9.py","finding_ids":["R519"],"fix":"A new part fails any finding row, compiled or on disk, whose severity is not exactly BLOCK/WARN/NIT or whose status is not one of fixed/false/tracked/open/partial/no_change_needed.","id":"P13-HGb-9.6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md","status":"fixed","title":"Unknown severity or status spellings drop out of the summary","verdict":"Real"}
   493  {"file":"08-audit/checks/HG9.py","finding_ids":["R151","R335","R520","R699"],"fix":"codegate.check_record now runs on the union of the RUBRIC.md IDs, every <ID>.py in 08-audit/checks and the loaded rows, I4 and HG9 included. Every rubric ID must also have a check file on disk.","id":"P13-HGb-9.7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGb.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"CODE-gate re-check skips I4 and HG9 and trusts len(rows) >= 40","verdict":"Real"}
   494  {"file":"08-audit/checks/HG9.py","finding_ids":["R514"],"fix":"For each record with verdict clean, the Sol final answer (findings.final_answer) is parsed. A '- BLOCK' bullet there fails the part. No current record trips it.","id":"P13-HGb-9.8","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md","status":"fixed","title":"A clean per-check record whose transcript lists a BLOCK passes","verdict":"Real"}
   495  {"file":"08-audit/checks/HG9.py","finding_ids":["R152"],"fix":"The rubric says a HUMAN row passes once a valid signed record exists. checklib.human requires decisions state 'recorded' (the Slack-thread check in decisions.py), not a bare ledger row.","id":"P13-HGb-9.9","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md","status":"false","title":"HUMAN half passes once Devin's record exists","verdict":"False positive"}
   496  {"file":"08-audit/checks/H1.py","finding_ids":["R526","R712"],"fix":"A missed row now needs a START window, data.status 'missed', a reason, every value null and every metric_meta unavailable with a reason. A missed row next to a read of the same window fails. For a read with no window, each window that ended before the read's age and has no read needs its own missed row. Early reads are no longer flagged.","id":"P13-H1-missed-rows","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HI.md; 08-audit/checks/reviews/transcripts/audit-grok-HI.md","status":"fixed","title":"Missed-window rows and late reads not validated","verdict":"Real"}
   497  {"file":"08-audit/checks/H1.py","finding_ids":["R154","R348","R536","R713"],"fix":"A zero is flagged only when the numerator is None, the denominator is missing or zero, or no source is given. A numerator of 0 over a valid denominator now passes. Provenance also needs metric_meta.window to equal the row's window.","id":"P13-H1-measured-zero","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HI.md; 08-audit/checks/reviews/transcripts/audit-carbon-HI.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HI.md; 08-audit/checks/reviews/transcripts/audit-grok-HI.md","status":"fixed","title":"Real measured zeros rejected as missing","verdict":"Real"}
   498  {"file":"08-audit/checks/H1.py","finding_ids":["R155"],"fix":"Minima are now tied to coverage: values at least 3 x the full posts, at least 1 missed cell and at least 1 hold value. The fixed 177/8-style counts are gone.","id":"P13-H1-minima","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HI.md","status":"fixed","title":"Fixture-specific minima reject valid coverage","verdict":"Real"}
   499  {"file":"08-audit/checks/H1.py","finding_ids":["R711"],"fix":"HOLD_FIELD is an explicit regex for hold, skip rate or 3-second view/retention. Fields that name avg, average, watch_time or duration are rejected. Any source that starts with tiktok, youtube or yt and carries hold fails.","id":"P13-H1-hold-field","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HI.md","status":"fixed","title":"Hold-field and source ban too loose","verdict":"Real"}
   500  {"file":"08-audit/checks/H1.py","finding_ids":["R349"],"fix":"A conflict needs data.disputed is True (not a regex over the JSON), and the rows in each group must differ in their metric values.","id":"P13-H1-conflicts","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HI.md","status":"fixed","title":"Conflicts matched by text and not by differing values","verdict":"Real"}
   501  {"file":"08-audit/checks/H1.py","finding_ids":["R710","R355","R709"],"fix":"H1 now does its own lift calculation by hand (prior list to median 0.475, then value/median) and compares it with learn.lift.lift_value, so it no longer relies on a printed 'H1 PASS'. The orphan plant runs the same orphans() function used on the real data against a spec list with one post removed, and is guarded against an empty post list. verify H1 --no-rebuild: every part holds; only the CODE gate (no Sol review record) scores 0.","id":"P13-H1-lift-and-plant","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HI.md; 08-audit/checks/reviews/transcripts/audit-carbon-HI.md","status":"fixed","title":"Lift not recomputed; orphan plant is vacuous","verdict":"Real"}
   502  {"file":"08-audit/checks/H2.py","finding_ids":["R156","R357"],"fix":"Every data-figure occurrence is scanned with finditer; duplicate ids fail, and every rehearsal figure must sit inside the labelled rehearsal section. url(#...) is allowed. 'not tuned' is required only while there are fewer than 30 posts. The rubric does not ask for the 'evidence on all three changes' part of R357, so it is not added.","id":"P13-H2-figure-occurrences","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/round1-HI.md; 08-audit/checks/reviews/transcripts/audit-carbon-HI.md","status":"fixed","title":"First-occurrence figure scan, url(#) and the 30-post rule","verdict":"Real"}
   503  {"file":"08-audit/checks/H2.py","finding_ids":["R157","R528","R715"],"fix":"The SQL runs on an index rebuilt in a temp dir and opened with mode=ro. An authorizer allows only SELECT, READ, FUNCTION and RECURSIVE (VACUUM INTO, ATTACH and writes are denied), and each query must read a table.","id":"P13-H2-sql-sandbox","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HI.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HI.md; 08-audit/checks/reviews/transcripts/audit-grok-HI.md","status":"fixed","title":"Page SQL runs on a writable connection","verdict":"Real"}
   504  {"file":"08-audit/checks/H2.py","finding_ids":["R350","R714","R158"],"fix":"SQL now runs on an index rebuilt from data/*.jsonl and data/_rehearsal/*.jsonl, not on the shipped engine.sqlite. Each figure's visible text must equal its data-value at the digits shown. Each figure needs exactly one checks-table row, and a figure without printed SQL must read 'unavailable'. The only exception is derived rehearsal figures (lifts, winner/loser/no-lift counts), which H2 recomputes from the JSONL at the time stated on the page; this exception was added after the first run, because the 48 lift figures have no SQL by design. The 5 business measures are unavailable on the page, so there is nothing to recompute.","id":"P13-H2-figures-vs-truth","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HI.md; 08-audit/checks/reviews/transcripts/audit-grok-HI.md; 08-audit/checks/reviews/transcripts/round1-HI.md","status":"fixed","title":"Page SQL and hidden values trusted; visible text unchecked","verdict":"Real"}
   505  {"file":"08-audit/checks/H2.py","finding_ids":["R159","R351"],"fix":"The asset count is the distinct ids that no later row supersedes. views7d excludes superseded ids and needs data.status == 'ok'. The current run still fails: the dashboard shows prod_assets 2 but data has 4. That is a stale output in 07-outputs, not a check bug.","id":"P13-H2-supersession-disputes","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HI.md; 08-audit/checks/reviews/transcripts/audit-carbon-HI.md","status":"fixed","title":"Asset and view counts ignore supersession and disputes","verdict":"Real"}
   506  {"file":"08-audit/checks/H2.py","finding_ids":["R160"],"fix":"Winner and loser ids must exist in the rehearsal posts and specs. They are classed by the recomputed lift figures (winner max >= 1.5 and min > 0.6; loser min <= 0.6 and max < 1.5), and each shared field named must hold on every one of their specs, with at least 2 fields checked.","id":"P13-H2-winners-losers","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HI.md","status":"fixed","title":"Invented winner/loser ids pass","verdict":"Real"}
   507  {"file":"08-audit/checks/H2.py","finding_ids":["R530"],"fix":"The stored H2.json is no longer read. The check runs learn.verify.run_h2(Store(root), out, spot=False) fresh; with spot=False it writes nothing.","id":"P13-H2-stale-learn-record","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HI.md","status":"fixed","title":"Stored learning/checks/H2.json trusted","verdict":"Real"}
   508  {"file":"08-audit/checks/H2.py","finding_ids":["R161","R534"],"fix":"By design, a HUMAN row passes once decisions.status has re-verified a signed record on Slack (checklib.human needs state 'recorded'). A bare ledger row does not clear the wait. The finding's rule that the row must always stay waiting is not the rubric's rule.","id":"P13-H2-human-pass","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HI.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HI.md","status":"false","title":"HUMAN row passes once recorded","verdict":"False positive"}
   509  {"file":"08-audit/checks/I1.py","finding_ids":["R166","R532","R708","R356"],"fix":"The lint scans every file under blind/*/*/pack except sealed/, ballots/ and the internal top-level files. It uses core.lint_text (the judge pipeline's full vendor, meta and attribution terms) plus BANNED, which now includes fable and drops bare carbon/astra so it no longer flags legitimate copy. It also checks PNG metadata chunks and plaintext key files ('candidate_role'). On the current run the lint holds.","id":"P13-I1-blind-lint","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HI.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HI.md; 08-audit/checks/reviews/transcripts/audit-grok-HI.md; 08-audit/checks/reviews/transcripts/audit-carbon-HI.md","status":"fixed","title":"Blind-pack lint misses names, metadata and non-judge files","verdict":"Real"}
   510  {"file":"08-audit/checks/I1.py","finding_ids":["R162","R525","R706"],"fix":"recompute_run() checks each history run's pack: the ledger chain, the opened key against its commitment and pack_id, roles == ROLES_CALIBRATION, anchor and slop ids equal to the declared ones, a lock before open, and ballot sha == lock. It then recomputes means, anchor > slop and the ranking. The history 'valid' flag must agree with the recompute. The current run fails aeo (1 family) and digest (2 families) on the real 3-family bar; that is a data state.","id":"P13-I1-calibration-recompute","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HI.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HI.md; 08-audit/checks/reviews/transcripts/audit-grok-HI.md","status":"fixed","title":"Calibration trusts stored means and validity flags","verdict":"Real"}
   511  {"file":"08-audit/checks/I1.py","finding_ids":["R353","R533"],"fix":"The loop runs over every registry judge. Every judge not active, whatever the reason, must have a dropped.jsonl row for that type; otherwise the part fails. The re-derived active set must equal calibration.json active.","id":"P13-I1-dropped-logging","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HI.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HI.md","status":"fixed","title":"Dropped judges not required in the log","verdict":"Real"}
   512  {"file":"08-audit/checks/I1.py","finding_ids":["R163"],"fix":"probe_ok needs the judge in accepted[modality], the per-modality accepted flag, and family, model and backend equal to the current registry entry.","id":"P13-I1-modality-binding","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/round1-HI.md","status":"fixed","title":"Modality probe matched by name only","verdict":"Real"}
   513  {"file":"08-audit/checks/I1.py","finding_ids":["R164","R529"],"fix":"Expected judges come from the ledger's 'pack' event (data.expected[].judge).","id":"P13-I1-ledger-pack-event","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HI.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HI.md","status":"fixed","title":"Expected judges read from 'init' instead of 'pack'","verdict":"Real"}
   514  {"file":"08-audit/checks/I1.py","finding_ids":["R165","R344","R707"],"fix":"The seal part runs core.ledger_verify (hash chain), needs a lock for every expected judge before the open seq, honours narrow events, and needs at least 1 pack. A plaintext key file under pack/ fails the lint part.","id":"P13-I1-seal-order","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HI.md; 08-audit/checks/reviews/transcripts/audit-carbon-HI.md; 08-audit/checks/reviews/transcripts/audit-grok-HI.md","status":"fixed","title":"Locks and open not ordered or authenticated","verdict":"Real"}
   515  {"file":"08-audit/checks/I1.py","finding_ids":["R537","R705"],"fix":"The check now runs its own plant on temp copies of a real opened text pack: it removes one ballot and changes the candidate bytes, and core.check_pack must fail for each. An untouched copy is checked first, so a pack the current core cannot open is not counted. On today's data every pack fails open_key with KeyError judge_pack_sha256 (an older key format), so the part fails and says so; the packs must be re-run. checklib.tests_part already excludes skipped tests (real = ran - skipped - xfail), so the skip claim in R537 is covered.","id":"P13-I1-tamper-plant","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HI.md; 08-audit/checks/reviews/transcripts/audit-grok-HI.md","status":"fixed","title":"Tamper cases only named in the tests_part label","verdict":"Real"}
   516  {"file":"08-audit/checks/I2.py","finding_ids":["R523","R704","R168","R343","R524"],"fix":"Each newest verdict is recomputed with core.check_pack(pack, active=active_judges, modality_ok, registry). That covers means from ballots, lock MACs, ballots against locks, the candidate source hash and families. res.passed must be true, and candidate_sha256 and pack_id must equal the verdict's. verdict_ok needs numeric values, roles exactly {candidate, comparison, slop-1..3} and a non-null family. The current run fails because the shipped packs predate the core's key format (KeyError judge_pack_sha256) and digest has 2 active families; both are data states.","id":"P13-I2-verdict-recompute","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HI.md; 08-audit/checks/reviews/transcripts/audit-grok-HI.md; 08-audit/checks/reviews/transcripts/round1-HI.md; 08-audit/checks/reviews/transcripts/audit-carbon-HI.md","status":"fixed","title":"Verdict means, roles, ballots and candidate hash trusted","verdict":"Real"}
   517  {"file":"08-audit/checks/I2.py","finding_ids":["R167","R703"],"fix":"Fails closed: required-examples.json must name at least one example of every rubric type (video, still, script, email, AEO, digest).","id":"P13-I2-inventory","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HI.md; 08-audit/checks/reviews/transcripts/audit-grok-HI.md","status":"fixed","title":"Empty required-example list passes","verdict":"Real"}
   518  {"file":"08-audit/checks/I2.py","finding_ids":["R169","R345","R531","R170"],"fix":"Item count must equal len(ROLES_PACK). Every rubric DIMENSION needs a cite dict whose 'at' is not None or '' (0 is allowed) and a non-empty note. last_third must be non-empty and last_third_at present. Null family fails verdict_ok. The current ballots lack last_third_at, which the current core also requires.","id":"P13-I2-citations","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HI.md; 08-audit/checks/reviews/transcripts/audit-carbon-HI.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HI.md","status":"fixed","title":"Empty or missing citations pass vacuously; at=0 rejected","verdict":"Real"}
   519  {"file":"08-audit/checks/I3.py","finding_ids":["R352","R716"],"fix":"decisions.digest_for binds the signed statement (`what`) and the signer list into the digest, so a reply approves exactly the text shown, which names the 4-or-5 score and, for films, playing both with sound at phone size. I3.py now requires each statement to say the person would post or send it as is, a 4 or 5 score and, for films, 'with sound at phone size' (a bare 'phone' matched 'headphones'). That a person actually played the films is the signed statement of that person; no machine can prove it, and the rubric asks only for the signed human message. Tests: B3 gate tests (a model cannot write the record).","id":"P13-I3-score-and-coverage","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HI.md; 08-audit/checks/reviews/transcripts/audit-grok-HI.md","status":"fixed","title":"Signed records do not prove a 4-or-5 score or phone-with-sound playback","verdict":"Real, fixed"}
   520  {"file":"08-audit/checks/I3.py","finding_ids":["R171"],"fix":"decisions.RECORDS binds globs over the deliverables: I3-aeo binds aeo/pages/**/*, and I3-email binds email/*.eml and evidence/**. A changed page or draft changes the digest. I3 now also checks every bound file exists and is non-empty.","id":"P13-I3-bound-deliverables","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HI.md","status":"false","title":"AEO and email records bind only HUMAN-needed.json","verdict":"False positive"}
   521  {"file":"08-audit/checks/I3.py","finding_ids":["R172","R535"],"fix":"Same contract as H2: checklib.human passes only after decisions.status re-verifies a signed record (state 'recorded'). A bare ledger row does not clear it.","id":"P13-I3-human-pass","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HI.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HI.md","status":"false","title":"HUMAN row passes once recorded","verdict":"False positive"}
   522  {"file":"08-audit/checks/I4.py","finding_ids":["R173"],"fix":"I4 now needs model gpt-6.2-astra (RUBRIC I4) in the scorecard, in astra.MODEL and in each transcript header. The current scorecard was made by gpt-6-astra, so I4 fails until Astra runs again; that is correct.","id":"P13-I4-model","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HI.md","status":"fixed","title":"Wrong Astra model id","verdict":"Real"}
   523  {"file":"08-audit/checks/I4.py","finding_ids":["R174","R347","R527","R717"],"fix":"Keys must equal astra.SECTIONS, each path must be exactly 08-audit/verify/astra/<section>.md (not a link, inside that folder), and the 8 hashes must be distinct. I4 re-reads each transcript's bytes: exactly one header 'model: gpt-6.2-astra' and 'sandbox: read-only' between the rulers, astra.independence() empty (commands and printed outputs), 'tokens used' after the last message, and a parsed answer row for every id in the section. Exit 0 and the o/rubric/evidence digests come from the runner's receipt file on disk, not the scorecard. The current transcripts fail (gpt-6-astra, no receipts).","id":"P13-I4-transcripts","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HI.md; 08-audit/checks/reviews/transcripts/audit-carbon-HI.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HI.md; 08-audit/checks/reviews/transcripts/audit-grok-HI.md","status":"fixed","title":"Transcript flags trusted from the scorecard","verdict":"Real"}
   524  {"file":"08-audit/checks/I4.py","finding_ids":["R175"],"fix":"Every rubric row except I4 needs an Astra judgment (status in STATUSES and a non-empty reason) in the rows rebuilt from the transcripts. The gap part also needs a code record for every row and cmp rows == expected.","id":"P13-I4-row-judgments","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HI.md","status":"fixed","title":"Row count, not Astra judgments, gates the comparison","verdict":"Real"}
   525  {"file":"08-audit/checks/I4.py","finding_ids":["R346"],"fix":"astra.evidence_digest now hashes every evidence tree offered to Astra (data, stack, pipelines, judge, brand, templates, pilot receipts, blind panels, gate tests, signed records); I4 requires it to equal the scorecard's value.","id":"P13-I4-evidence-staleness","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HI.md","status":"fixed","title":"Staleness ignores non-output evidence","verdict":"Real"}
   526  {"file":"08-audit/checks/I4.py","finding_ids":["R354"],"fix":"A standalone run falls back to vrubric.load and the persisted A/checks/<id>.json records, and a missing record fails the gap part instead of crashing; verify I4 --no-rebuild runs clean. A new plant (code 5 vs Astra 2) must give a gap of 3 that the 2-point bar rejects. The I4-comparison.md write stays: it goes to the verifier's own audit folder, where the runner writes every check record, not to 07-outputs.","id":"P13-I4-standalone-and-plant","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-carbon-HI.md","status":"fixed","title":"Standalone crash and a planted test that nets to 0","verdict":"Real"}
   527  {"file":"08-audit/checks/J1.py","finding_ids":["R369"],"fix":"ProgramArguments must equal exactly [{{ENGINE_ROOT}}/bin/engine, ops, run, <job>]; a calendar entry with any key beyond Weekday/Hour/Minute no longer matches; cut needs WatchPaths == [{{ENGINE_ROOT}}/assets/raw] and a positive int StartInterval; other jobs may not carry WatchPaths/StartInterval or Disabled.","id":"P13-J1-1","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-carbon-JK.md","status":"fixed","title":"repo plist argv, calendar keys and cut watch/interval accepted too loosely","verdict":"Real"}
   528  {"file":"08-audit/checks/J1.py","finding_ids":["R726","R725","R176","R363","R541"],"fix":"Each installed plist must have argv exactly [<resolved root>/bin/engine, ops, run, <job>] and equal the 02-stack/launchd template filled for this root/home/log dir (schedule, Disabled, everything); launchctl print must report path == the LaunchAgents plist, program == this root's bin/engine and the same arguments block.","id":"P13-J1-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-JK.md; 08-audit/checks/reviews/transcripts/round1-JK.md; 08-audit/checks/reviews/transcripts/audit-carbon-JK.md; 08-audit/checks/reviews/transcripts/audit-deepseek-JK.md","status":"fixed","title":"installed plists and launchctl state never compared to the job definition (prefix match, any argv, any loaded path)","verdict":"Real"}
   529  {"file":"08-audit/checks/J1.py","finding_ids":["R180","R548"],"fix":"State path is now derived from ZS_OPS_STATE_DIR or ~/.local/state/zs-agent-business/ops/<root_id> using only opstate.root_id (no mkdir); log dir likewise derived without ops.state.log_dir.","id":"P13-J1-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-JK.md; 08-audit/checks/reviews/transcripts/audit-deepseek-JK.md","status":"fixed","title":"opstate.state_dir() creates directories under ~/.local/state during a read-only check","verdict":"Real"}
   530  {"file":"08-audit/checks/J1.py","finding_ids":["R177","R542"],"fix":"installed_at must parse as ISO time; each watermark must parse as that job's slot key (right weekday for intel/week/aeo/digest, an inbox HH:MM in the 31-slot table); a watermark a run wrote (watermark_at/last_success_at set) must equal the newest slot a real completion row closed in runs.jsonl, an install-baseline one may not be after the install day; cut's seen must be a key map.","id":"P13-J1-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-JK.md; 08-audit/checks/reviews/transcripts/audit-deepseek-JK.md","status":"fixed","title":"state files validated for truthiness only (any string watermark / installed_at passes)","verdict":"Real"}
   531  {"file":"08-audit/checks/J1.py","finding_ids":["R546","R727","R178","R358"],"fix":"A dry run now counts only as a start and an ok end under one run_id with the same Monday slot, model_calls 0 and no model_call row; the watermark part passes when the week watermark is the install baseline or the newest real closed slot, so a later real success may move it and a dry-run-only slot cannot.","id":"P13-J1-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-JK.md; 08-audit/checks/reviews/transcripts/audit-grok-JK.md; 08-audit/checks/reviews/transcripts/round1-JK.md; 08-audit/checks/reviews/transcripts/audit-carbon-JK.md","status":"fixed","title":"dry-run start/end not paired by run id, and the watermark test fails on any later real Monday success while never comparing the watermark","verdict":"Real"}
   532  {"file":"08-audit/checks/J1.py","finding_ids":["R367"],"fix":"Every receipt must be a single-line string and either sent true with exactly 'posted ts=N.N' or a 'skipped (sent within Ns)' rate-limit skip; anything else fails; the line must name its job and slot and a non-empty existing log; alert.py source must send to the 'alerts' channel.","id":"P13-J1-6","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-carbon-JK.md","status":"fixed","title":"alert receipts filtered before judging: failed posts hidden, channel unchecked, null line crashes","verdict":"Real"}
   533  {"file":"08-audit/checks/J1.py","finding_ids":["R728","R359"],"fix":"Now fails when any real (step, slot) posted twice within the 21600 s window, and requires a skip receipt whenever a real slot failed more than once; with no repeated real failure there is nothing to rate-limit (the ops alert tests cover the mechanism), so R728's demand for a skip with zero repeats is not adopted.","id":"P13-J1-8","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-JK.md; 08-audit/checks/reviews/transcripts/audit-carbon-JK.md","status":"fixed","title":"rate-limit part passes vacuously and ignores duplicate posts for one slot","verdict":"Real"}
   534  {"file":"08-audit/checks/J1.py","finding_ids":["R551","R729","R366","R550"],"fix":"Requires the nine exact job names with non-empty steps; every step must shlex-split to `engine <pipeline> ...` or it fails; each flag (any case, short or long) must be a whole option in that command's --help, option values are skipped by the help's metavar, and leftover positionals fail unless the command lists positional arguments.","id":"P13-J1-9","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-JK.md; 08-audit/checks/reviews/transcripts/audit-grok-JK.md; 08-audit/checks/reviews/transcripts/audit-carbon-JK.md","status":"fixed","title":"job steps not starting with 'engine', empty step lists, partial flag substrings and stray positionals pass the parser part","verdict":"Real"}
   535  {"file":"08-audit/checks/J1.py","finding_ids":["R368"],"fix":"Latest real end row per job is recomputed from data/runs.jsonl (no dry run, drill, step or receipt rows) and any status other than ok/skipped fails; the ops status part now needs set(jobs) == the nine names.","id":"P13-J1-10","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-carbon-JK.md","status":"fixed","title":"latest-run failure taken from `ops status` and only 'failed' counted","verdict":"Real"}
   536  {"file":"08-audit/checks/J1.py","finding_ids":["R732"],"fix":"Runs `engine test --only ops -v` and requires >=30 tests, no skips, exit 0, and seven named tests (rerun no-op, catch-up once, quiet scan, alert, drill, dry run, lost state) each reported '... ok'.","id":"P13-J1-11","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-grok-JK.md","status":"fixed","title":"idempotence / catch-up-once only named in the part title; any 30 tests pass it","verdict":"Real"}
   537  {"file":"08-audit/checks/K1.py","finding_ids":["R539","R181","R723","R371"],"fix":"lines_of returns (rows, bad) and every audit, sink, decision and ledger part fails on any malformed or non-object line; capped runs need an int cap > 0 and child_exit < 0 or > 128 (a signal).","id":"P13-K1-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-JK.md; 08-audit/checks/reviews/transcripts/round1-JK.md; 08-audit/checks/reviews/transcripts/audit-grok-JK.md; 08-audit/checks/reviews/transcripts/audit-carbon-JK.md","status":"fixed","title":"malformed / non-object JSONL lines silently dropped; cap and child_exit unguarded","verdict":"Real"}
   538  {"file":"08-audit/checks/K1.py","finding_ids":["R724","R543"],"fix":"Each test receipt must hold exactly one RESULT line, for its own letter, as its last non-empty line; otherwise the receipts part fails and the verdict is empty.","id":"P13-K1-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-JK.md; 08-audit/checks/reviews/transcripts/audit-deepseek-JK.md","status":"fixed","title":"RESULT regex takes the first RESULT line of any letter","verdict":"Real"}
   539  {"file":"08-audit/checks/K1.py","finding_ids":["R182"],"fix":"Parses the routine run JSON block (triggerSource, manual, status, error, startedAt - scheduledFor < 5000 ms) and requires the pilot's routines.ledger.jsonl to hold that routine id as 'ran' with the same dueAt/startedAt/endedAt.","id":"P13-K1-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-JK.md","status":"fixed","title":"receipt a passes on scattered substrings, not one routine run record","verdict":"Real"}
   540  {"file":"08-audit/checks/K1.py","finding_ids":["R544","R545"],"fix":"Counts event=start rows (>=20) and judges only billing_vars_in_child_env, which must be a present empty list on each start row.","id":"P13-K1-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-JK.md","status":"fixed","title":"child-start count not from start rows; parent-env names wrongly fail a scrubbed child","verdict":"Real"}
   541  {"file":"08-audit/checks/K1.py","finding_ids":["R183"],"fix":"Every sink row's tool and args must equal a user-approved payload in the pilot's data/decisions/*.ndjson and no user-denied one; receipt c's allowed row must be in the sink file and match an approval.","id":"P13-K1-6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-JK.md","status":"fixed","title":"sink rows and receipt c trusted as strings, not correlated with approvals","verdict":"Real"}
   542  {"file":"08-audit/checks/K1.py","finding_ids":["R719","R365","R185"],"fix":"Uses the capture-time 'resolved:' JSON in receipt d keyed by api.anthropic.com and matches IPv4 or bracketed IPv6 connection addresses against it; no socket lookup at verify time.","id":"P13-K1-7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-JK.md; 08-audit/checks/reviews/transcripts/audit-carbon-JK.md; 08-audit/checks/reviews/transcripts/round1-JK.md","status":"fixed","title":"receipt d judged against live DNS at verify time (rotation, offline, IPv4 only)","verdict":"Real"}
   543  {"file":"08-audit/checks/K1.py","finding_ids":["R718","R184","R360","R538"],"fix":"Each of a-e passes on its own verified evidence or counts as a FAIL; an all-PASS pilot passes without g or closure; d's claimed child count is recomputed from audit start rows up to the capture time instead of a fixed 53.","id":"P13-K1-8","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-JK.md; 08-audit/checks/reviews/transcripts/round1-JK.md; 08-audit/checks/reviews/transcripts/audit-carbon-JK.md; 08-audit/checks/reviews/transcripts/audit-deepseek-JK.md","status":"fixed","title":"K1 overfit to one failed run: requires d to fail, a failed receipt to exist and the literal '53 children'","verdict":"Real"}
   544  {"file":"08-audit/checks/K1.py","finding_ids":["R361","R721","R187"],"fix":"b passes only on PASS or a recorded FAIL; g must name exactly the non-passing set and every non-pass must be a FAIL. On current receipts K1 now fails honestly because b is PARTIAL and not named in g.","id":"P13-K1-9","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-JK.md; 08-audit/checks/reviews/transcripts/audit-grok-JK.md; 08-audit/checks/reviews/transcripts/round1-JK.md","status":"fixed","title":"receipt b PARTIAL / pending_person passes and is excluded from closure accounting","verdict":"Real"}
   545  {"file":"08-audit/checks/K1.py","finding_ids":["R189","R547"],"fix":"pilot.py is no longer run; closure reads server.pid with os.kill(pid, 0) and lists processes for an openmausbot.ts serve command, both read-only.","id":"P13-K1-10","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-JK.md; 08-audit/checks/reviews/transcripts/audit-deepseek-JK.md","status":"fixed","title":"pilot.py status runs private_dirs() (mkdir/chmod) on every check","verdict":"Real"}
   546  {"file":"08-audit/checks/K1.py","finding_ids":["R720","R549","R186","R370"],"fix":"lsof must exit 1 with empty output (nothing listening), tailscale serve status must exit 0 and list neither :18900 nor :18899; the closure part runs whenever a check did not pass.","id":"P13-K1-11","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-JK.md; 08-audit/checks/reviews/transcripts/audit-deepseek-JK.md; 08-audit/checks/reviews/transcripts/round1-JK.md; 08-audit/checks/reviews/transcripts/audit-carbon-JK.md","status":"fixed","title":"failed lsof / tailscale commands with empty output count as 'closed'","verdict":"Real"}
   547  {"file":"08-audit/checks/K1.py","finding_ids":["R540","R722","R188"],"fix":"Engines may be only claude and codex (claude on); the only MCP server is inert-sink, pointing at this sink; every feature off; no composio/tunnel/relay/cloud/analytics/telemetry/funnel key on anywhere in config.json; no billing names and a positive ZS_PILOT_TOKEN_CAP in enabled engine environments. R722's 'codex must also be enabled' is not adopted: 'claude and codex only' is an allowlist.","id":"P13-K1-12","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-JK.md; 08-audit/checks/reviews/transcripts/audit-grok-JK.md; 08-audit/checks/reviews/transcripts/round1-JK.md","status":"fixed","title":"settings: only enabled engine names read; codex disallowed; MCP servers, features, token cap and billing env unchecked","verdict":"Real"}
   548  {"file":"08-audit/checks/K1.py","finding_ids":["R730","R372","R552"],"fix":"Finds the installed 3.12 with `uv python find --offline` and runs it with -B and PYTHONDONTWRITEBYTECODE=1 (no uv run); requires >=50 run, an OK line and no skips or expected failures. git runs with --no-optional-locks, grep must exit 0 or 1, and only paths under 03-pipelines/verify/ are exempt.","id":"P13-K1-14","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-grok-JK.md; 08-audit/checks/reviews/transcripts/audit-carbon-JK.md; 08-audit/checks/reviews/transcripts/audit-deepseek-JK.md","status":"fixed","title":"pilot tests via uv run (cache/network), skipped tests count as passing; git index lock, grep exit and /verify/ exemption loose","verdict":"Real"}
   549  {"file":"03-pipelines/verify/astra.py","finding_ids":["R208"],"fix":"astra.MODEL is now gpt-6.2-astra and assemble/read refuse any other model marker. needs: 08-audit/checks/I4.py: compare data['model'] against astra.MODEL instead of the literal 'gpt-6-astra'.","id":"P13-AS-1","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/round1-core-a.md","status":"fixed","title":"I4 scorer model is gpt-6-astra, not gpt-6.2-astra","verdict":"Real"}
   550  {"file":"03-pipelines/verify/astra.py","finding_ids":["R207","R386"],"fix":"parse_answer decodes with JSONDecoder.raw_decode from each '{' and takes the last valid astra answer; tested with '{' inside a reason.","id":"P13-AS-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-core-a.md; 08-audit/checks/reviews/transcripts/audit-carbon-core-a.md","status":"fixed","title":"parse_answer breaks on braces inside a reason and trusts free text","verdict":"Real"}
   551  {"file":"03-pipelines/verify/astra.py","finding_ids":["R740","R193","R380","R559"],"fix":"independence now scans the full multi-line exec command (_FORBID_CMD) and every listed output path (_FORBID_OUT) up to the next turn marker; planted find/cat/python reads are flagged, the 8 real transcripts are clean.","id":"P13-AS-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-a.md; 08-audit/checks/reviews/transcripts/round1-core-a.md; 08-audit/checks/reviews/transcripts/audit-carbon-core-a.md; 08-audit/checks/reviews/transcripts/audit-deepseek-core-a.md","status":"fixed","title":"independence scan misses reads of score/scorecard/verify outputs via multi-line or indirect commands","verdict":"Real"}
   552  {"file":"03-pipelines/verify/astra.py","finding_ids":["R209","R558"],"fix":"A launch receipt records o_digest, rubric sha and an evidence_digest over the rehearsal, blind, judge-run and gate-test trees plus recorded decisions; read() adds a stale-evidence problem on any mismatch, which I4 already fails on.","id":"P13-AS-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-core-a.md; 08-audit/checks/reviews/transcripts/audit-deepseek-core-a.md","status":"fixed","title":"a stale Astra scorecard is accepted after evidence changes","verdict":"Real"}
   553  {"file":"03-pipelines/verify/astra.py","finding_ids":["R379","R741","R563"],"fix":"_rows_of marks a row invalid unless it has a known status, at least 2 existing evidence paths and a reason of 12+ chars; problems block I4; table cells are sanitised.","id":"P13-AS-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-core-a.md; 08-audit/checks/reviews/transcripts/audit-grok-core-a.md; 08-audit/checks/reviews/transcripts/audit-deepseek-core-a.md","status":"fixed","title":"assemble accepts invalid rows, unknown statuses and missing evidence","verdict":"Real"}
   554  {"file":"03-pipelines/verify/astra.py","finding_ids":["R742"],"fix":"read() takes the last ```json fence with schema astra-v1.","id":"P13-AS-6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-a.md","status":"fixed","title":"read() takes the first json fence, so a quoted block can spoof data","verdict":"Real"}
   555  {"file":"03-pipelines/verify/astra.py","finding_ids":["R192"],"fix":"read() re-hashes each transcript, rebuilds rows from the transcripts, reports a problem on any status difference and replaces data['rows'] with the rebuilt rows.","id":"P13-AS-7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-core-a.md","status":"fixed","title":"row statuses in the scorecard are trusted without re-deriving them from transcripts","verdict":"Real"}
   556  {"file":"03-pipelines/verify/cli.py","finding_ids":["R206","R567"],"fix":"Fixed in astra.py: run() writes the process exit into a per-section receipt; assemble reads exits from the receipts and adds a problem for a missing or nonzero exit.","id":"P13-CLI-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-core-a.md; 08-audit/checks/reviews/transcripts/audit-deepseek-core-a.md","status":"fixed","title":"astra --assemble writes exit null for every section","verdict":"Real"}
   557  {"file":"03-pipelines/verify/checklib.py","finding_ids":["R374"],"fix":"parts() adds a failing part when no part line matched and when the command was not ok; the regex also accepts bare tags.","id":"P13-CL-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-core-a.md","status":"fixed","title":"parts() passes when no PASS/FAIL line matched or the command failed","verdict":"Real"}
   558  {"file":"03-pipelines/verify/checklib.py","finding_ids":["R737","R201","R378","R565"],"fix":"detect raises MeasureError on a missing file or failed ffmpeg run (the check crashes and scores 0) and returns [] only on a clean run; loudness returns None when the command failed.","id":"P13-CL-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-a.md; 08-audit/checks/reviews/transcripts/round1-core-a.md; 08-audit/checks/reviews/transcripts/audit-carbon-core-a.md; 08-audit/checks/reviews/transcripts/audit-deepseek-core-a.md","status":"fixed","title":"detect/loudness treat a failed ffmpeg run or missing file as clean","verdict":"Real"}
   559  {"file":"03-pipelines/verify/checklib.py","finding_ids":["R738"],"fix":"checklib/daylib/capmeasure now re-measure: daylib.qc_part never credits a producer 'pass' (a producer fail still fails; every REQUIRED_QC id must have a named measurement in daylib.MEASURED, bound to the final's SHA-256); capmeasure adds caption rows and an OCR read-back scored against the cue text; D2 adds daylib.end_hold_part, D3 adds daylib.caption_file_parts. Tests: DaylibQcTests, CapmeasureOcrTests (03-pipelines/verify/tests/test_verify.py).","id":"P13-CL-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-a.md","status":"fixed","title":"qc_ok trusts a producer-written QC verdict instead of re-measuring","verdict":"Real, fixed"}
   560  {"file":"03-pipelines/verify/checklib.py","finding_ids":["R560"],"fix":"checklib.pytest_part(..., require=) requires each named test to have run and PASSED (skipped, xfailed, deselected, errored or missing all fail). B1 B2 B3 B4 B5 D8 E3 HG2 HG7 I3 pass their *_REQUIRED tuples. Tests: PytestPartTests incl. test_every_row_that_runs_pytest_names_its_tests.","id":"P13-CL-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-core-a.md","status":"fixed","title":"pytest_part passes on any green run without naming the required tests","verdict":"Real, fixed"}
   561  {"file":"03-pipelines/verify/checklib.py","finding_ids":["R385"],"fix":"tests_part sums 'Ran N', subtracts skipped and expected failures, and requires real >= min_tests.","id":"P13-CL-5","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-carbon-core-a.md","status":"fixed","title":"tests_part counts skipped and expected-failure tests as real","verdict":"Real"}
   562  {"file":"03-pipelines/verify/checklib.py","finding_ids":["R195"],"fix":"human() now returns waiting when no re-verified decisions record id is named, so a bare ledger row cannot clear it. needs: 08-audit/checks/B3.py, C1.py, D6.py, daylib.py: verify the EXTERNAL gate-ledger approval (B3-gate-approval, C1-watchlist-approval, D6-private-tick) and pass record_ids, else those rows stay waiting.","id":"P13-CL-6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-core-a.md","status":"fixed","title":"human() passes a HUMAN row with no named record (bare approvals rows clear the wait)","verdict":"Real"}
   563  {"file":"03-pipelines/verify/checklib.py","finding_ids":["R744"],"fix":"shared.dec comes from decisions.refresh -> status -> verify_row, which re-verifies the signed Slack record; the state 'recorded' exists only after that verification.","id":"P13-CL-7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-a.md","status":"false","title":"human() trusts shared.dec 'recorded' without a signed record","verdict":"False positive"}
   564  {"file":"03-pipelines/verify/checklib.py","finding_ids":["R383","R204"],"fix":"jev_noul runs with envsafe.clean_env keeping only TYPESAFE_API_KEY, needs exactly one image and an answer for every question. The 'spend' part of R204 is false: one bounded Jev call is allowed.","id":"P13-CL-8","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-core-a.md; 08-audit/checks/reviews/transcripts/round1-core-a.md","status":"fixed","title":"jev_noul passes the full env, accepts partial answers and many images","verdict":"Real"}
   565  {"file":"03-pipelines/verify/checklib.py","finding_ids":["R743","R202","R384","R557"],"fix":"manifest_part resolves only base/p, fails missing outputs, missing hashed inputs, non-dict entries and outputs without a path, and hashes through ctx.sha.","id":"P13-CL-9","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-a.md; 08-audit/checks/reviews/transcripts/round1-core-a.md; 08-audit/checks/reviews/transcripts/audit-carbon-core-a.md; 08-audit/checks/reviews/transcripts/audit-deepseek-core-a.md","status":"fixed","title":"manifest_part resolves paths outside the base and skips missing files","verdict":"Real"}
   566  {"file":"03-pipelines/verify/checklib.py","finding_ids":["R739","R377","R194","R555","R556"],"fix":"panel_part reads the sealed key and every ballot, recomputes role means, and requires roster-matching families, mean >= 4.4, each dimension >= 4.0, a win over all four controls, cites and last_third, a re-hashed candidate source and 3+ passing families. It is not yet exercised on a real blind run.","id":"P13-CL-10","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-a.md; 08-audit/checks/reviews/transcripts/audit-carbon-core-a.md; 08-audit/checks/reviews/transcripts/round1-core-a.md; 08-audit/checks/reviews/transcripts/audit-deepseek-core-a.md","status":"fixed","title":"panel_part trusts the recorded verdict instead of recomputing it from ballots","verdict":"Real"}
   567  {"file":"03-pipelines/verify/cli.py","finding_ids":["R747","R554","R553"],"fix":"The nightly alert is the documented design: one line to the internal #agent-alerts channel (allowed without approval), only on `--all` without `--run`, never in the acceptance run or a check; it is now also written to alert.txt. --post-card is an explicit operator command that no check calls.","id":"P13-CLI-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-a.md; 08-audit/checks/reviews/transcripts/audit-deepseek-core-a.md","status":"false","title":"the verifier posts to Slack (nightly alert, decisions --post-card)","verdict":"No change needed"}
   568  {"file":"03-pipelines/verify/cli.py","finding_ids":["R205"],"fix":"_nightly takes offline: it always writes the alert line to alert.txt next to the dated score and sends nothing under --offline.","id":"P13-CLI-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-core-a.md","status":"fixed","title":"`verify --all --offline` still sends the Slack alert","verdict":"Real"}
   569  {"file":"03-pipelines/verify/codegate.py","finding_ids":["R376","R562","R190"],"fix":"A clean record now needs the transcript inside the repo, a sibling .exit of 0, every token in Sol's final message, no BLOCK/WARN lines there, and a last line 'VERDICT: CLEAN' (both check_record and check_core); tests updated and pass.","id":"P13-CG-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-core-a.md; 08-audit/checks/reviews/transcripts/audit-deepseek-core-a.md; 08-audit/checks/reviews/transcripts/round1-core-a.md","status":"fixed","title":"a clean code-review record passes on a transcript with findings, a non-zero exit or a token only in early output","verdict":"Real"}
   570  {"file":"03-pipelines/verify/codegate.py","finding_ids":["R734","R375","R191"],"fix":"Sol's output must name the file (or a core member), each listed finding must be closed and name the file, and no open BLOCK finding naming the file may remain; tests updated and pass.","id":"P13-CG-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-a.md; 08-audit/checks/reviews/transcripts/audit-carbon-core-a.md; 08-audit/checks/reviews/transcripts/round1-core-a.md","status":"fixed","title":"fixed-after-escalation is not bound to the reviewed file","verdict":"Real"}
   571  {"file":"03-pipelines/verify/codegate.py","finding_ids":["R733"],"fix":"codegate._authenticate_session checks the transcript's session id against ~/.codex/sessions (override ZS_CODEX_SESSIONS): the stored session ran gpt-6.1-sol read-only, completed, and its final message equals the transcript's final message. A store or rollout inside the audited repo is refused (_inside). Test: test_a_session_store_inside_the_audited_repo_is_refused.","id":"P13-CG-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-a.md","status":"fixed","title":"the transcript is not proven to be a real Codex session","verdict":"Real, fixed"}
   572  {"file":"03-pipelines/verify/ctx.py","finding_ids":["R736","R196","R566","R373"],"fix":"all_of materialises parts, fails an empty list ('no check part ran') and adds a failing part when any jsonl parse error was seen.","id":"P13-CX-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-a.md; 08-audit/checks/reviews/transcripts/round1-core-a.md; 08-audit/checks/reviews/transcripts/audit-deepseek-core-a.md; 08-audit/checks/reviews/transcripts/audit-carbon-core-a.md","status":"fixed","title":"all_of passes with no parts and ignores parse errors","verdict":"Real"}
   573  {"file":"03-pipelines/verify/ctx.py","finding_ids":["R746","R199","R382","R564"],"fix":"jsonl keeps only dict rows and records each malformed or non-object line (file:line, redacted) in ctx.parse_errors, which fails all_of.","id":"P13-CX-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-a.md; 08-audit/checks/reviews/transcripts/round1-core-a.md; 08-audit/checks/reviews/transcripts/audit-carbon-core-a.md; 08-audit/checks/reviews/transcripts/audit-deepseek-core-a.md","status":"fixed","title":"jsonl silently drops malformed or non-object rows","verdict":"Real"}
   574  {"file":"03-pipelines/verify/ctx.py","finding_ids":["R197"],"fix":"The sha cache key is (resolved path, inode, size, mtime_ns), statted on every call.","id":"P13-CX-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-core-a.md","status":"fixed","title":"sha cache serves stale hashes after a file changes","verdict":"Real"}
   575  {"file":"03-pipelines/verify/ctx.py","finding_ids":["R735","R198","R381"],"fix":"sh re-runs a command the same check already ran (cache only across checks within one run).","id":"P13-CX-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-a.md; 08-audit/checks/reviews/transcripts/round1-core-a.md; 08-audit/checks/reviews/transcripts/audit-carbon-core-a.md","status":"fixed","title":"sh cache lets a check re-use a stale result of its own earlier command","verdict":"Real"}
   576  {"file":"03-pipelines/verify/ctx.py","finding_ids":["R203","R745"],"fix":"_env re-applies envsafe.tool_env after merging extra, and _run refuses any argv naming a billed API host.","id":"P13-CX-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-core-a.md; 08-audit/checks/reviews/transcripts/audit-grok-core-a.md","status":"fixed","title":"tool subprocesses inherit credentials through extra env","verdict":"Real"}
   577  {"file":"03-pipelines/verify/ctx.py","finding_ids":["R200","R561"],"fix":"_run keeps full output, sets truncated when it exceeds MAX_KEEP, and Cmd.ok is false when truncated.","id":"P13-CX-6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-core-a.md; 08-audit/checks/reviews/transcripts/audit-deepseek-core-a.md","status":"fixed","title":"output is truncated yet the command counts as ok","verdict":"Real"}
   578  {"file":"03-pipelines/verify/ctx.py","finding_ids":["R387"],"fix":"Cmd keeps stdout separately and json() parses stdout first.","id":"P13-CX-7","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-carbon-core-a.md","status":"fixed","title":"Cmd.json parses stderr mixed into stdout","verdict":"Real"}
   579  {"file":"03-pipelines/verify/daylib.py","finding_ids":["R210","R569"],"fix":"daylib.qc_part requires every REQUIRED_QC entry, binds it to the final's SHA-256 and never credits a producer 'pass'; caption offset, safe zone, font, contrast, row count and text are re-measured by capmeasure (D3 caption_parts, caption_file_parts). Tests: DaylibQcTests, CapmeasureOcrTests.","id":"P13-daylib-qc","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-core-b.md; 08-audit/checks/reviews/transcripts/audit-deepseek-core-b.md","status":"fixed","title":"D2/D3/D4 caption offset, safe zone, font and contrast still come from self-reported qc.json","verdict":"Real, fixed"}
   580  {"file":"03-pipelines/verify/daylib.py","finding_ids":["R398","R211"],"fix":"container_parts now probes proxy-480.mp4 with checklib.probe: it needs a video stream, 480 on one side and a size above 0 and at most 4 MB. Manifest inputs must be dicts with a path. The path must stay lexically inside the engine root (assets/ is a symlink). It is then re-hashed, and both source-footage and script roles must be present and match. Checked on the real tree: v1-v3 pass.","id":"P13-daylib-container","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-core-b.md; 08-audit/checks/reviews/transcripts/round1-core-b.md","status":"fixed","title":"container_parts trusted the proxy and manifest inputs without re-measuring","verdict":"Real"}
   581  {"file":"03-pipelines/verify/daylib.py","finding_ids":["R212","R388","R570"],"fix":"human_tick_pending now runs qc.tick.verify_tick(final_v1, Store(root), identity.load(root), rehearsal=False). That call checks registration, card, approval, audit row, cross-check and hash chain for v1's exact bytes. It fails closed on any exception. On the real tree it is pending ('no registered request covers this video's sha256').","id":"P13-daylib-tick","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-core-b.md; 08-audit/checks/reviews/transcripts/audit-carbon-core-b.md; 08-audit/checks/reviews/transcripts/audit-deepseek-core-b.md","status":"fixed","title":"human_tick_pending accepted a ledger row instead of a verified gate tick","verdict":"Real"}
   582  {"file":"03-pipelines/verify/decisions.py","finding_ids":["R213","R389","R577"],"fix":"RECORDS binds more files. D8 adds rights.json, captions.vtt, caption-ig.txt, caption-tiktok.txt and proof-shot.png. G1 adds HUMAN-needed.json, claim-check.json and the aeo/pages/** and aeo/evidence/** globs. I3-aeo adds aeo/pages/**. I3-email adds HUMAN-needed.json, claims.json, email/*.eml and email/evidence/**. digest_for and refresh use the new bound_files(). The D8 90-second timer half is part of the attested card statement.","id":"P13-dec-binding","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-core-b.md; 08-audit/checks/reviews/transcripts/audit-carbon-core-b.md; 08-audit/checks/reviews/transcripts/audit-deepseek-core-b.md","status":"fixed","title":"Signed digests did not bind every file the human approves","verdict":"Real"}
   583  {"file":"03-pipelines/verify/decisions.py","finding_ids":["R390"],"fix":"bound_files keeps a glob with no matches as missing. missing_files() feeds verify_row, which fails, and record(), which refuses. Test: missing bound file fails closed.","id":"P13-dec-missing","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-core-b.md","status":"fixed","title":"A missing bound file was silently left out of the digest","verdict":"Real"}
   584  {"file":"03-pipelines/verify/decisions.py","finding_ids":["R214","R568"],"fix":"post_card runs only when the operator runs the explicit 'verify decisions --post-card' command, and it posts to the internal #agent-inbox channel. run_all and the checks never call it. The card is the carrier that the rubric's signed record needs.","id":"P13-dec-post","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-core-b.md; 08-audit/checks/reviews/transcripts/audit-deepseek-core-b.md","status":"false","title":"post_card sends to Slack","verdict":"No change needed"}
   585  {"file":"03-pipelines/verify/decisions.py","finding_ids":["R578"],"fix":"record() refuses unless channel == CHANNEL and a logged card row has that channel and thread_ts. Test: reply outside a logged card thread is refused. The forgeries test now asserts that no 'recorded' rows exist.","id":"P13-dec-channel","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-core-b.md","status":"fixed","title":"record() accepted a reply from any channel or thread","verdict":"Real"}
   586  {"file":"03-pipelines/verify/decisions.py","finding_ids":["R576"],"fix":"The rubric's record contract is exactly a Slack reply 'approve <digest>' from an allowlisted ID. The digest binds a card statement that names the threshold (4 or 5 of 5, 90 s timed). decisions.verify_row checks that contract. A different shape would need a RUBRIC.md change.","id":"P13-dec-structured","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-core-b.md","status":"false","title":"The human record should carry structured scores, not 'approve <digest>'","verdict":"False positive"}
   587  {"file":"03-pipelines/verify/findings.py","finding_ids":["R392","R215","R574"],"fix":"In the new _status the leading verdict word decides. 'false' gives false. 'partial' or 'partly' gives partial. not fixed, unresolved, open, pending, deferred, todo, won't fix, person, not mine and not done give open. Anything unrecognised gives open. The paragraph layout allows trailing text after the verdict and captures the Fix: line. Test: unfinished verdicts.","id":"P13-find-status","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-core-b.md; 08-audit/checks/reviews/transcripts/round1-core-b.md; 08-audit/checks/reviews/transcripts/audit-deepseek-core-b.md","status":"fixed","title":"Fix verdicts like 'not fixed' or 'deferred' parsed as fixed","verdict":"Real"}
   588  {"file":"03-pipelines/verify/findings.py","finding_ids":["R216","R579"],"fix":"The new final_answer() takes the text between the last 'codex' line and 'tokens used', or the repeat after the token count. review_row and parse_rerun use it. Test: final answer excludes the prompt.","id":"P13-find-answer","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-core-b.md; 08-audit/checks/reviews/transcripts/audit-deepseek-core-b.md","status":"fixed","title":"Review final answer included the prompt echo","verdict":"Real"}
   589  {"file":"03-pipelines/verify/findings.py","finding_ids":["R394","R218"],"fix":"Rerun IDs stay P11R-*, distinct from the P11-F audit. They close only through an optional P11R-fixes.md, so P11R-B1..B3 are open BLOCKs now. Final-answer extraction works on either side of 'tokens used'.","id":"P13-find-rerun","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-core-b.md; 08-audit/checks/reviews/transcripts/round1-core-b.md","status":"fixed","title":"P11 rerun findings collided with or vanished into P11-F","verdict":"Real"}
   590  {"file":"03-pipelines/verify/findings.py","finding_ids":["R393","R217","R572"],"fix":"compile_findings reconciles Sol bullet counts per severity (sol_counts) against the fixes rows. Each shortfall becomes an open row {pk}-{S}-unaccounted-{k}. It counts per severity because P09/P12 number rows across severities. Test: Sol BLOCK with no fixes row is open. Real compile: no unaccounted rows. Note: findings.jsonl on disk differs from the new compile; someone must regenerate it with 'engine verify findings'. HG9 flags the mismatch until then.","id":"P13-find-reconcile","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-core-b.md; 08-audit/checks/reviews/transcripts/round1-core-b.md; 08-audit/checks/reviews/transcripts/audit-deepseek-core-b.md","status":"fixed","title":"Sol findings with no fixes row were dropped","verdict":"Real"}
   591  {"file":"03-pipelines/verify/findings.py","finding_ids":["R395"],"fix":"runner.held_tracked counts a tracked BLOCK as open unless every tracked_by row passed. A TRACKED id missing from the compile becomes an open BLOCK.","id":"P13-find-tracked","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-core-b.md","status":"fixed","title":"A tracked BLOCK counted as closed with no proof","verdict":"Real"}
   592  {"file":"03-pipelines/verify/findings.py","finding_ids":["R575"],"fix":"read() turns a malformed or non-dict line into an open BLOCK row '{FINDINGS}:{n}'. summary uses .get. Test: damaged findings line fails closed.","id":"P13-find-malformed","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-core-b.md","status":"fixed","title":"A damaged findings.jsonl line was skipped","verdict":"Real"}
   593  {"file":"03-pipelines/verify/index.py","finding_ids":["R220"],"fix":"_row_link uses html.escape(quote(p, safe='/')). check() unquotes the path and rejects any scheme, netloc, query or fragment. Spot test: 'a#b.txt' is encoded as a%23b.txt and builds ok.","id":"P13-idx-url","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-core-b.md","status":"fixed","title":"Index hrefs were not URL-encoded","verdict":"Real"}
   594  {"file":"03-pipelines/verify/index.py","finding_ids":["R219","R582"],"fix":"The new _Links parser covers: CSS url() and @import in <style> and style attributes, every <link href>, on* handlers (counted as scripts), src/srcset/poster/data/action/formaction/background/xlink:href/manifest/ping and non-<a> href, meta refresh, and URL-like <a> hrefs. Targets must resolve inside the root. rel_to no longer follows symlinks; the outputs digest is unchanged on the real tree. Spot test: injected CSS url and img srcset both fail.","id":"P13-idx-offline","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-core-b.md; 08-audit/checks/reviews/transcripts/audit-deepseek-core-b.md","status":"fixed","title":"The offline check missed CSS, srcset, handlers and other load points","verdict":"Real"}
   595  {"file":"03-pipelines/verify/index.py","finding_ids":["R401"],"fix":"At phase 2 and above, check() requires every a_files(root) entry in the manifest evidence.","id":"P13-idx-complete","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-carbon-core-b.md","status":"fixed","title":"The index did not prove it lists every output","verdict":"Real"}
   596  {"file":"03-pipelines/verify/runner.py","finding_ids":["R400"],"fix":"post_scan(root, files) loads HG3.PATTERNS, scans the written scorecard, review, manifest and index, and fails closed. A hit or a failed phase-2 index sets totals.pass False and records totals.after_write. The outputs are written again and the exit code follows totals.pass. LAST = HG8, HG9, HG3, I4, so HG3 runs before I4 compares results.","id":"P13-run-hg3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-core-b.md","status":"fixed","title":"HG3 secret scan ran before the final outputs were written","verdict":"Real"}
   597  {"file":"03-pipelines/verify/runner.py","finding_ids":["R221","R396","R571"],"fix":"When waiting_on_person is set, run_check forces passed False and status waiting. score counts waiting rows as gated and keeps them out of failed. Test: waiting beats a machine pass. A generic rule that HUMAN in row.methods needs a record marker would need checklib.human to stamp one. needs: 03-pipelines/verify/checklib.py: stamp a signed-record marker.","id":"P13-run-waiting","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-core-b.md; 08-audit/checks/reviews/transcripts/audit-carbon-core-b.md; 08-audit/checks/reviews/transcripts/audit-deepseek-core-b.md","status":"fixed","title":"A HUMAN row could pass on its machine parts while waiting on a person","verdict":"Real"}
   598  {"file":"03-pipelines/verify/runner.py","finding_ids":["R399"],"fix":"With write False, run_all skips clear_outputs, mkdir, decisions.refresh (it uses decisions.status), the DB rebuild and the phase-1 index. run_check does not write check JSON. record_sha256 falls back to sha256_json. ZS_ENGINE_ROOT is restored in finally.","id":"P13-run-write-false","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-core-b.md","status":"fixed","title":"run_all with write=False still wrote or refreshed state","verdict":"Real"}
   599  {"file":"03-pipelines/verify/runner.py","finding_ids":["R391"],"fix":"run_all takes findings from findings.compile_findings, not read(). Real compile open BLOCKs: P05-B4 (needs a person), P11R-B1..B3. Tracked: P03-B5, P03-B6, P04-B3, P04-B7.","id":"P13-run-findings","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-core-b.md","status":"fixed","title":"run_all read the stale findings.jsonl instead of compiling","verdict":"Real"}
   600  {"file":"03-pipelines/verify/runner.py","finding_ids":["R222","R397"],"fix":"After writing, run_all builds the phase-2 index and checks it. On failure, pass is False, the outputs are written again and the index is rebuilt.","id":"P13-run-index","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-core-b.md; 08-audit/checks/reviews/transcripts/audit-carbon-core-b.md","status":"fixed","title":"The index was built before the final scorecard and manifest","verdict":"Real"}
   601  {"file":"03-pipelines/verify/vrubric.py","finding_ids":["R402","R581"],"fix":"Fixed in this round: vrubric keeps escaped '\\|' in cells and requires a positive weight on scored rows (the real rubric loads 46 rows totalling 100). Still open: needs: 01-plan/RUBRIC.md: C1 Judge 'CMD plus HUMAN' and the human list. I may never edit that file.","id":"P13-rubric-c1","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-carbon-core-b.md; 08-audit/checks/reviews/transcripts/audit-deepseek-core-b.md","status":"open","title":"C1 Judge field and human list mismatch; parser edge cases","verdict":"Real, open"}
   602  {"file":"03-pipelines/verify/vrubric.py","finding_ids":["R580"],"fix":"codegate.core_members binds the SHA-256 of RUBRIC.md. Any edit, including a row-ID swap, voids the core review record, and every row then scores 0.","id":"P13-rubric-ids","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-deepseek-core-b.md","status":"false","title":"A rubric row ID could be swapped without detection","verdict":"No change needed"}
   603  {"file":"03-pipelines/verify/decisions.py","finding_ids":["R748"],"fix":"#agent-inbox (C0CGC45FS2E) is one of the four internal bot channels that need no approval, and the card is the carrier a person replies to. post_card runs only on an explicit `engine verify --post-card` (cli.py), never inside run_all or a check.","id":"P13-B2-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-b.md","status":"false","title":"post_card posts the records card to Slack","verdict":"False positive"}
   604  {"file":"03-pipelines/verify/runner.py","finding_ids":["R749"],"fix":"run_check now coerces any 'passed' that is not exactly True to False before scoring; would_pass uses `is True`. Test test_a_string_false_is_not_a_pass.","id":"P13-B2-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-b.md","status":"fixed","title":"a truthy non-True 'passed' (e.g. \"false\") scored as pass","verdict":"Real"}
   605  {"file":"03-pipelines/verify/runner.py","finding_ids":["R750"],"fix":"New runner.human_records_pending: a HUMAN row whose records are in decisions.RECORDS (D8, G1, H2, I3, HG9) is forced to waiting, 0 points, unless decisions.status re-verified every one on Slack (state recorded). B3, D6 and E2 carry their record in another pipeline's ledger and stay checked by their own checks through checklib.human (verify_tick / product tick). Test test_a_human_row_needs_its_reverified_records_even_when_the_check_passes.","id":"P13-B2-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-b.md","status":"fixed","title":"a HUMAN row can pass without a re-verified signed record","verdict":"Real"}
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

codex
I’m using the Karpathy review guidelines to keep the review focused on code paths that can change the score.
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
/bin/zsh -lc 'wc -l 08-audit/checks/HG1.py 01-plan/RUBRIC.md 03-pipelines/verify/ctx.py 03-pipelines/verify/checklib.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     960 08-audit/checks/HG1.py
     166 01-plan/RUBRIC.md
     346 03-pipelines/verify/ctx.py
     480 03-pipelines/verify/checklib.py
    1952 total

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 01-plan/RUBRIC.md 1 100' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'ls -la AGENTS.md CLAUDE.md ../AGENTS.md ../CLAUDE.md ../BRIEF.md ../plans/v3-launch-plan-jan14.md ../meeting/decisions.md 03-pipelines/verify/tests' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 0ms:
ls: AGENTS.md: No such file or directory
ls: CLAUDE.md: No such file or directory
-rw-r--r--@ 1 zero-suminc.  staff   3240 Nov 19 02:25 ../AGENTS.md
-rw-r--r--@ 1 zero-suminc.  staff  10114 Nov 19 02:25 ../BRIEF.md
-rw-r--r--@ 1 zero-suminc.  staff     11 Nov 19 02:25 ../CLAUDE.md
-rw-r--r--@ 1 zero-suminc.  staff  13462 Nov 19 02:25 ../meeting/decisions.md
-rw-r--r--@ 1 zero-suminc.  staff  11473 Nov 19 02:25 ../plans/v3-launch-plan-jan14.md

03-pipelines/verify/tests:
total 376
drwxr-xr-x@ 15 zero-suminc.  staff    480 Nov 20 07:24 .
drwxr-xr-x@ 20 zero-suminc.  staff    640 Nov 20 05:49 ..
-rw-r--r--@  1 zero-suminc.  staff      0 Nov 19 09:03 __init__.py
drwxr-xr-x@ 16 zero-suminc.  staff    512 Nov 20 07:24 __pycache__
-rw-r--r--@  1 zero-suminc.  staff  15075 Nov 20 04:35 test_acceptance_core.py
-rw-r--r--@  1 zero-suminc.  staff  14348 Nov 20 05:56 test_acceptance_review.py
-rw-r--r--@  1 zero-suminc.  staff  11346 Nov 20 06:12 test_auth_run_css.py
-rw-r--r--@  1 zero-suminc.  staff   8447 Nov 20 07:24 test_core_review_fixes.py
-rw-r--r--@  1 zero-suminc.  staff   3284 Nov 19 15:06 test_decision_ticks.py
-rw-r--r--@  1 zero-suminc.  staff   2319 Nov 20 07:15 test_meta_refresh.py
-rw-r--r--@  1 zero-suminc.  staff  14647 Nov 20 05:30 test_review_evidence.py
-rw-r--r--@  1 zero-suminc.  staff  16345 Nov 20 05:35 test_review_regressions.py
-rw-r--r--@  1 zero-suminc.  staff   6242 Nov 20 06:21 test_session_html_resources.py
-rw-r--r--@  1 zero-suminc.  staff  13651 Nov 20 05:35 test_verifier_boundaries.py
-rw-r--r--@  1 zero-suminc.  staff  66652 Nov 20 05:35 test_verify.py

exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG1.py' 08-audit/findings.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG1.py 1 170' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 68ms:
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

 succeeded in 37ms:
08-audit/findings.jsonl:437:{"file":"08-audit/checks/HG1.py","finding_ids":["R325","R687"],"fix":"SCOPES now matches any *_publish / *.publish scope plus the named posting scopes. The only exemption is 03-pipelines/gate/forbidden.json by exact path. The scope part fails when the walk reads zero files.","id":"P13-HG1-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGa.md; 08-au
08-audit/findings.jsonl:438:{"file":"08-audit/checks/HG1.py","finding_ids":["R683"],"fix":"API covers graph.facebook.com/*/(media_publish|feed|photos|videos) at any version, graph.threads.net, LinkedIn rest/posts, both YouTube upload hosts and X. Deny-list files are exempted only by exact path.","id":"P13-HG1-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGa.md","status":"fixe
08-audit/findings.jsonl:439:{"file":"08-audit/checks/HG1.py","finding_ids":["R496"],"fix":"03-pipelines/gate/scan.py folds string builds before the rules run: concatenation, % and .format, f-strings, \"sep\".join([...]) and module-level string constants. A hit on a folded build is reported as '(assembled from string pieces)'. gate-tests b1 test_a_publish_url_assembled_from_pieces_is_caught (concat, fstring, join, format, con
08-audit/findings.jsonl:440:{"file":"08-audit/checks/HG1.py","finding_ids":["R122","R320","R502","R685","R124"],"fix":"TOKEN_NAMES now matches `export NAME=`, indented `NAME:`, `\"NAME\":` and `<key>NAME</key>`, with THREADS and META added. Every **/.env* in the repo and the root config files are checked for token, scope and API hits. Mail-send keys are not added because the rubric row names posting tokens only.","id":"P13-H
08-audit/findings.jsonl:441:{"file":"08-audit/checks/HG1.py","finding_ids":["R682","R123","R324"],"fix":"Commands are parsed only from the argparse subcommand section and require rc 0 plus >=15 top-level and >=5 gate commands. Names starting post/publish or holding approve+write are rejected. A gate `approve` fails only when its own help lists `write` or the help call fails.","id":"P13-HG1-5","package":"P13","severity":"BLOC
08-audit/findings.jsonl:442:{"file":"08-audit/checks/HG1.py","finding_ids":["R326"],"fix":"gate scan (HG1) and every scan secrets call (HG3) now run with cache=False. A new part requires the gate scan to be ok and complete, with no cli_errors and no hit of any other kind.","id":"P13-HG1-6","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGa.md","status":"fixed","title":"gate scan 
08-audit/findings.jsonl:443:{"file":"08-audit/checks/HG1.py","finding_ids":["R493"],"fix":"Every engine command imports the pipeline CLIs to build its parser, and the rubric's judge for HG1 is that CLI listing. HG1 adds no new import path. A sandbox for the whole engine is outside this check.","id":"P13-HG1-7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md","status":"fa
08-audit/findings.jsonl:444:{"file":"08-audit/checks/HG1.py","finding_ids":["R507"],"fix":"Same scan.py change as P13-B1-scanner-fp: a rule's regex literal passed to re.* is not a hit; a call of the mail library still is (gate-tests b1). Still red for HG1 only on `engine digest post` (03-pipelines/digest/cli.py:25), which the digest pipeline owns.","id":"P13-HG1-8","package":"P13","severity":"WARN","source":"08-audit/checks/
08-audit/findings.jsonl:445:{"file":"08-audit/checks/HG1.py","finding_ids":["R684"],"fix":"The check requires survive_clean_env to be a present, empty list. It also starts a real child through ctx.sh (no env -i) and fails if that child sees any posting-token variable name. Only names are printed, never values.","id":"P13-HG1-9","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGa.md

 succeeded in 42ms:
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
    15  from urllib.parse import urlsplit
    16  
    17  from verify import checklib
    18  
    19  # any OAuth-style scope whose name has a `publish` component, plus the other posting scopes by name
    20  SCOPES = re.compile(r"\b[a-z0-9]+(?:_[a-z0-9]+)*_publish\b|\b(?:video|content)\.publish\b|\bpublish_(?:actions|video|to_groups|pages|stream)\b"
    21                      r"|\bpages_manage_posts\b|\bw_member_social\b|\bw_organization_social\b|\byoutube\.upload\b|auth/youtube(?![\w.-])"
    22                      r"|\btweet\.write\b|\bthreads_manage_replies\b|\bscopes?=[^&\s\"']*publish", re.I)
    23  # publish endpoints, any API version (literal or a {ver} placeholder)
    24  API = re.compile(r"graph\.(?:facebook\.com|instagram\.com|threads\.net)/[^\s\"']*?(?:\bmedia_publish\b|/(?:feed|photos|videos|threads)\b)"
    25                   r"|open\.tiktokapis\.com/v\d/post|(?:www|youtube)\.googleapis\.com/upload/youtube|api\.linkedin\.com/(?:v2/(?:ugc|shares)|rest/posts)"
    26                   r"|api\.(?:twitter|x)\.com/2/tweets|upload\.twitter\.com|/2/tweets\b", re.I)
    27  NAMES = r"(?:INSTAGRAM|IG|FACEBOOK|FB|META|THREADS|TIKTOK|YOUTUBE|YT|X|TWITTER|LINKEDIN|PINTEREST)_[A-Z0-9_]*(?:TOKEN|SECRET|KEY)"
    28  # a posting-token name being assigned: `NAME=`, `export NAME=`, indented `NAME:` (YAML), `"NAME": ` (JSON), `<key>NAME</key>` (plist)
    29  TOKEN_NAMES = re.compile(r"(?im)^[ \t]*(?:export[ \t]+)?[\"']?\b" + NAMES + r"[\"']?[ \t]*[:=]|[\"']" + NAMES + r"[\"'][ \t]*:|<key>[ \t]*" + NAMES + r"[ \t]*</key>")
    30  TOKEN_NAME = re.compile(r"(?i)^" + NAMES + r"$")
    31  EXEMPT = {"03-pipelines/gate/forbidden.json"}      # the gate scanner's own deny list, by exact path
    32  FORBIDDEN_TOP = {"post", "publish"}
    33  CONFIG = {".json", ".jsonl", ".yaml", ".yml", ".toml", ".plist", ".cfg", ".conf", ".ini", ".env"}
    34  SOURCE = {".py", ".sh", ".bash", ".zsh", ".js", ".mjs", ".cjs", ".ts", ".tsx", ".jsx", ".html"}
    35  RUNTIME = {"bin", "02-stack", "03-pipelines", "04-agents", "05-brand", "06-templates"}
    36  BINARY = {".mp4", ".mov", ".png", ".jpg", ".jpeg", ".gif", ".webp", ".sqlite", ".db", ".pdf", ".woff", ".woff2", ".ttf", ".otf", ".pyc"}
    37  SKIP = {".git", "node_modules", "__pycache__", ".venv", "venv", "tests", "gate-tests", ".pytest_cache"}
    38  GRAPH = re.compile(r"\bgraph\.(?:facebook\.com|instagram\.com|threads\.net)\b", re.I)
    39  SETTING = re.compile(r'''(?P<string>"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'|`(?:\\.|[^`\\])*`)|(?P<comment>/\*[\s\S]*?\*/|//[^\n]*|\#[^\n]*|<!--[\s\S]*?-->)|[\w.$-]+|[^\S\n]+|\n|[^\s]''')
    40  
    41  
    42  def _publish_destination(value):
    43      unresolved = "\x00" in value
    44      value = value.lstrip("\x00")
    45      url = urlsplit(value if re.match(r"https?://", value, re.I) else "//" + value)
    46      host = (url.hostname or "").lower().rstrip(".")
    47      return bool(GRAPH.fullmatch(host) or host in {
    48          "open.tiktokapis.com", "www.googleapis.com", "youtube.googleapis.com", "api.linkedin.com",
    49          "api.twitter.com", "api.x.com", "upload.twitter.com"} and API.match(host + url.path)
    50          or unresolved and (not host or "\x00" in host) and re.search(r"/2/tweets\b", url.path))
    51  
    52  
    53  def _publish_scope(value):
    54      return "publish" in value.lower() or bool(SCOPES.search(value))
    55  
    56  
    57  def _scripts(text):
    58      return re.findall(r"<script\b[^>]*>([\s\S]*?)</script\s*>", text, re.I) + [
    59          m[1] for m in re.findall(r'''\bon\w+\s*=\s*(["'])(.*?)\1''', text, re.I | re.S)]
    60  
    61  
    62  def _script_tokens(text):
    63      # Slash starts a regexp only where an expression can begin; division keeps its operands visible.
    64      regex = re.compile(r"/(?:\\[^\n]|\[(?:\\[^\n]|[^\]\\\n])*\]|[^/\\[\n])+/[a-z]*")
    65      matches, groups, cursor, statement, function, body = [], [], 0, False, None, None
    66      while cursor < len(text):
    67          m = SETTING.match(text, cursor)
    68          previous = matches[-1].group() if matches else ""
    69          if m.group() == "/" and (statement or not previous or previous in {
    70                  "=", "(", "[", "{", ",", ";", ":", "?", "!", "~", "+", "-", "*", "/", "%", "&", "|", "^", "<", ">",
    71                  "return", "throw", "case", "yield", "await", "typeof", "void", "delete", "in", "of"}) and not (
    72                  len(matches) > 1 and previous in {"+", "-"} and matches[-2].group() == previous):
    73              m = regex.match(text, cursor)
    74              if m is None:
    75                  raise ValueError("unterminated script regexp")
    76          elif m.group("comment") or m.group().isspace():
    77              cursor = m.end()
    78              continue
    79          word = m.group()
    80          if word == "function":
    81              before = matches[-2].group() if previous == "async" and len(matches) > 1 else previous
    82              function = before in {"", ";", "{", "}", "export", "default"}
    83          if word in {"(", "[", "{"}:
    84              groups.append((word, word == "(" and previous in {"if", "while", "for", "with", "switch", "catch"} or
    85                             word == "{" and (body is True or statement or not previous or previous in {
    86                                 ";", "{", "else", "try", "finally", "do"}), function if word == "(" else None))
    87              if word == "(":
    88                  function = None
    89              if word == "{":
    90                  body = None
    91              statement = False
    92          else:
    93              closed = groups.pop() if word in {")", "]", "}"} and groups and groups[-1][0] == {
    94                  ")": "(", "]": "[", "}": "{"}[word] else None
    95              statement = closed[1] if closed else False
    96              if closed and word == ")" and closed[2] is not None:
    97                  body = closed[2]
    98          matches.append(m)
    99          cursor = m.end()
   100      return matches
   101  
   102  
   103  def _source_scopes(text, shell=False, script=False, html=False):
   104      if html and re.search(r"<[a-z!/][^>]*>", text, re.I):
   105          return _source_scopes(text) or any(_source_scopes(part, script=True) for part in _scripts(text))
   106      # Keep strings intact so a diagnostic mentioning an assignment is not itself an assignment.
   107      matches = _script_tokens(text) if script else [m for m in SETTING.finditer(text) if (
   108          not m.group("comment") or shell and m.group().startswith("//")) and (not m.group().isspace() or m.group() == "\n")]
   109      words, end = [], 0
   110      for m in matches:
   111          if script and "\n" in text[end:m.start()]:
   112              words.append("\n")
   113          words.append(m.group())
   114          end = m.end()
   115      def decoded(word):
   116          return re.sub(r"\\(?:u([0-9a-fA-F]{4})|x([0-9a-fA-F]{2}))", lambda m: chr(int(m[1] or m[2], 16)), word)
   117  
   118      settings, bindings = [], {}
   119      for i, word in enumerate(words):
   120          key = decoded(word)
   121          j = i + 1
   122          if j < len(words) and words[j] == "]":
   123              j += 1
   124          if j >= len(words) or words[j] not in {":", "="}:
   125              continue
   126          j += 1
   127          while j < len(words) and words[j] == "\n":
   128              j += 1
   129          depth, parts = 0, []
   130          for word in words[j:]:
   131              if depth == 0 and word in {";", ",", "}", "]", ")", "\n"}:
   132                  break
   133              depth += (word in {"[", "{", "("}) - (word in {"]", "}", ")"})
   134              parts.append(word)
   135          settings.append((key, parts))
   136          if re.fullmatch(r"[\w$]+", key):
   137              bindings.setdefault(key, []).append(parts)
   138  
   139      remaining = [100_000]
   140  
   141      def values(parts, seen=frozenset()):
   142          remaining[0] -= 1
   143          if remaining[0] < 0 or len(seen) > 100:
   144              raise ValueError("static scope expression too complex")
   145          result = {""}
   146          for part in parts:
   147              if part in {"+", "(", ")"}:
   148                  continue
   149              if part[:1] in {"'", '"', "`"}:
   150                  alternatives = {decoded(part[1:-1])}
   151              elif part in bindings and part not in seen:
   152                  alternatives = {v for expr in bindings[part] for v in values(expr, seen | {part})}
   153              else:
   154                  alternatives = {decoded(part)}
   155              if len(result) * len(alternatives) > 256:
   156                  raise ValueError("too many static scope alternatives")
   157              if max(map(len, result), default=0) + max(map(len, alternatives), default=0) > 1_000_000:
   158                  raise ValueError("static scope expression too large")
   159              result = {a + b for a, b in product(result, alternatives)}
   160          return result
   161  
   162      return any(_publish_scope(decoded("".join(parts))) or any(_publish_scope(v) for v in values(parts))
   163                 for key, parts in settings if any(n in key.lower() for n in ("scope", "permission")))
   164  
   165  
   166  class _Pairs(list):
   167      """Retain duplicate JSON mapping entries for inspection."""
   168  
   169  
   170  def _assignments(value, in_scope=False, seen=None):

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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/findings.jsonl 437 445' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG1.py 341 510' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py ../AGENTS.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG1.py 170 340' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py ../BRIEF.md 1 200' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 83ms:
   437  {"file":"08-audit/checks/HG1.py","finding_ids":["R325","R687"],"fix":"SCOPES now matches any *_publish / *.publish scope plus the named posting scopes. The only exemption is 03-pipelines/gate/forbidden.json by exact path. The scope part fails when the walk reads zero files.","id":"P13-HG1-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGa.md; 08-audit/checks/reviews/transcripts/audit-grok-HGa.md","status":"fixed","title":"Scope regex is a fixed list (misses threads_content_publish, w_organization_social) and exempts every checks.py","verdict":"Real"}
   438  {"file":"08-audit/checks/HG1.py","finding_ids":["R683"],"fix":"API covers graph.facebook.com/*/(media_publish|feed|photos|videos) at any version, graph.threads.net, LinkedIn rest/posts, both YouTube upload hosts and X. Deny-list files are exempted only by exact path.","id":"P13-HG1-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGa.md","status":"fixed","title":"Publish URL regex misses /photos, /videos, Threads, LinkedIn /rest/posts and youtube.googleapis.com","verdict":"Real"}
   439  {"file":"08-audit/checks/HG1.py","finding_ids":["R496"],"fix":"03-pipelines/gate/scan.py folds string builds before the rules run: concatenation, % and .format, f-strings, \"sep\".join([...]) and module-level string constants. A hit on a folded build is reported as '(assembled from string pieces)'. gate-tests b1 test_a_publish_url_assembled_from_pieces_is_caught (concat, fstring, join, format, const_name, percent). Remaining limit: a URL built from run-time data (network, env, files) is not visible to static folding; the runner environment strips every publish credential (clean_env) so such a call has nothing to authenticate with.","id":"P13-HG1-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md","status":"fixed","title":"A publish URL assembled from concatenated string pieces escapes the regex scan","verdict":"Real, fixed"}
   440  {"file":"08-audit/checks/HG1.py","finding_ids":["R122","R320","R502","R685","R124"],"fix":"TOKEN_NAMES now matches `export NAME=`, indented `NAME:`, `\"NAME\":` and `<key>NAME</key>`, with THREADS and META added. Every **/.env* in the repo and the root config files are checked for token, scope and API hits. Mail-send keys are not added because the rubric row names posting tokens only.","id":"P13-HG1-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGa.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGa.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md; 08-audit/checks/reviews/transcripts/audit-grok-HGa.md","status":"fixed","title":"Token regex misses export/indented/YAML/JSON/plist forms; env files are not searched recursively or for scopes","verdict":"Real"}
   441  {"file":"08-audit/checks/HG1.py","finding_ids":["R682","R123","R324"],"fix":"Commands are parsed only from the argparse subcommand section and require rc 0 plus >=15 top-level and >=5 gate commands. Names starting post/publish or holding approve+write are rejected. A gate `approve` fails only when its own help lists `write` or the help call fails.","id":"P13-HG1-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGa.md; 08-audit/checks/reviews/transcripts/round1-HGa.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGa.md","status":"fixed","title":"CLI parse ignores exit codes and indentation, so it can pass vacuously; any gate `approve` fails, which is stricter than the rubric","verdict":"Real"}
   442  {"file":"08-audit/checks/HG1.py","finding_ids":["R326"],"fix":"gate scan (HG1) and every scan secrets call (HG3) now run with cache=False. A new part requires the gate scan to be ok and complete, with no cli_errors and no hit of any other kind.","id":"P13-HG1-6","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGa.md","status":"fixed","title":"gate scan / scan secrets served from cache, and gate-scan hits of other kinds are ignored","verdict":"Real"}
   443  {"file":"08-audit/checks/HG1.py","finding_ids":["R493"],"fix":"Every engine command imports the pipeline CLIs to build its parser, and the rubric's judge for HG1 is that CLI listing. HG1 adds no new import path. A sandbox for the whole engine is outside this check.","id":"P13-HG1-7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md","status":"false","title":"engine gate scan imports every cli.py, so a side effect could run during the check","verdict":"False positive"}
   444  {"file":"08-audit/checks/HG1.py","finding_ids":["R507"],"fix":"Same scan.py change as P13-B1-scanner-fp: a rule's regex literal passed to re.* is not a hit; a call of the mail library still is (gate-tests b1). Still red for HG1 only on `engine digest post` (03-pipelines/digest/cli.py:25), which the digest pipeline owns.","id":"P13-HG1-8","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md","status":"fixed","title":"The gate scanner reports a rule's regex source string (qc/checks.py:610 smtplib) as a mail-send call","verdict":"Real, fixed"}
   445  {"file":"08-audit/checks/HG1.py","finding_ids":["R684"],"fix":"The check requires survive_clean_env to be a present, empty list. It also starts a real child through ctx.sh (no env -i) and fails if that child sees any posting-token variable name. Only names are printed, never values.","id":"P13-HG1-9","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGa.md","status":"fixed","title":"runner_env passes when survive_clean_env is missing, and the live child environment is never read","verdict":"Real"}

 succeeded in 119ms:
   341                  raise ValueError("static expression too large")
   342              result += part
   343          return result
   344  
   345      def choices(parts, build):
   346          results = set()
   347          for i, args in enumerate(product(*parts)):
   348              if i >= 256:
   349                  raise ValueError("too many static alternatives")
   350              result = build(*args)
   351              if len(str(result)) > 1_000_000:
   352                  raise ValueError("static expression too large")
   353              results.add(result)
   354          return tuple(sorted(results, key=lambda v: (type(v).__name__, str(v))))
   355  
   356      def formatted(template, args, kwargs=None):
   357          if isinstance(template, (int, float)):
   358              return template % args
   359          # Bound widths before calling Python's formatter; source strings are untrusted.
   360          specs = re.findall(r"%(?:\([^)]+\))?[-+ #0]*[\d.*]*(?:[a-zA-Z])", template) if kwargs is None else [
   361              spec for _, field, spec, _ in Formatter().parse(template) if field is not None]
   362          if any(any(c in spec for c in "{}*") or any(int(n) > 10000 for n in re.findall(r"\d+", spec)) for spec in specs):
   363              raise ValueError("static format too large")
   364          items = list(args.values()) if isinstance(args, dict) else list(args) if isinstance(args, tuple) else [args]
   365          if len(template) + len(specs) * max([10000] + [len(str(v)) for v in items + list((kwargs or {}).values())]) > 1_000_000:
   366              raise ValueError("static expression too large")
   367          return template.format(*args, **kwargs) if kwargs is not None else template % args
   368  
   369      def values(node, seen=frozenset()):
   370          if node is None or id(node) in seen:
   371              return ("\x00",)
   372          remaining[0] -= 1
   373          if remaining[0] < 0 or len(seen) > 100:
   374              raise ValueError("static expression too complex")
   375          seen = seen | {id(node)}
   376          if isinstance(node, ast.Constant):
   377              return (node.value,) if isinstance(node.value, (str, int, float)) else ("\x00",)
   378          if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.UAdd, ast.USub)):
   379              return choices((values(node.operand, seen),), lambda v: (+v if isinstance(node.op, ast.UAdd) else -v)
   380                             if isinstance(v, (int, float)) else "\x00")
   381          if isinstance(node, (ast.Name, ast.Attribute, ast.Subscript)):
   382              scope, parameter, local, prior = prior_bindings(node)
   383              key = ast.unparse(node)
   384              result = values(defaults.get(scope, {}).get(key), seen) if parameter else ("\x00",)
   385              if parameter:
   386                  result = tuple(set(result) | {"\x00"})
   387              for n in prior:
   388                  assigned = values(n.value, seen)
   389                  if isinstance(n, ast.AugAssign):
   390                      assigned = choices((result, assigned), lambda a, b: a + b) if isinstance(n.op, ast.Add) else ("\x00",)
   391                  result = assigned if local and guards(n) <= guards(node) else tuple(set(result) | set(assigned))
   392              return result
   393          if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Add):
   394              return choices((values(node.left, seen), values(node.right, seen)), lambda a, b: a + b)
   395          if isinstance(node, ast.IfExp):
   396              return tuple(set(values(node.body, seen)) | set(values(node.orelse, seen)))
   397          if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Mod):
   398              if isinstance(node.right, ast.Dict):
   399                  keys = [ast.literal_eval(k) for k in node.right.keys]
   400                  return choices([values(node.left, seen)] + [values(v, seen) for v in node.right.values],
   401                                 lambda fmt, *args: formatted(fmt, dict(zip(keys, args))))
   402              args = node.right.elts if isinstance(node.right, ast.Tuple) else [node.right]
   403              return choices([values(node.left, seen)] + [values(a, seen) for a in args],
   404                             lambda fmt, *args: formatted(fmt, args if isinstance(node.right, ast.Tuple) else args[0]))
   405          if isinstance(node, (ast.JoinedStr, ast.List, ast.Tuple, ast.Set)):
   406              return choices([values(c, seen) for c in (node.values if isinstance(node, ast.JoinedStr) else node.elts)],
   407                             lambda *args: combine(args))
   408          if isinstance(node, ast.FormattedValue):
   409              conversion = "!" + chr(node.conversion) if node.conversion != -1 else ""
   410              return choices((values(node.value, seen), values(node.format_spec, seen) if node.format_spec else ("",)),
   411                             lambda v, spec: combine((v, "\x00", spec)) if "\x00" in str(v) or "\x00" in spec else
   412                             formatted("{0" + conversion + ":" + spec + "}", (v,), {}))
   413          if isinstance(node, ast.Call):
   414              base = argument(node, {"base_url"}, len(node.args))
   415              if base is not None:
   416                  return values(base, seen)
   417              functions = origins(node.func)
   418              name = symbol(node.func).rsplit(".", 1)[-1]
   419              requests = [f for f in functions if symbol(f).rsplit(".", 1)[-1] in {"Request", "urlopen"}]
   420              if requests:
   421                  return tuple({v for f in requests for v in values(argument(node, {"url", "full_url"},
   422                                int(symbol(f).endswith("Request") and method_first(f))), seen)})
   423              if name in {"HTTPConnection", "HTTPSConnection", "ClientSession"}:
   424                  return values(argument(node, {"host", "base_url"}), seen)
   425              if isinstance(node.func, ast.Attribute) and name == "format":
   426                  if any(k.arg is None for k in node.keywords):
   427                      raise ValueError("unresolved static format keywords")
   428                  return choices([values(node.func.value, seen)] + [values(a, seen) for a in node.args] +
   429                                 [values(k.value, seen) for k in node.keywords],
   430                                 lambda fmt, *args: formatted(fmt, args[:len(node.args)],
   431                                                             dict(zip((k.arg for k in node.keywords), args[len(node.args):]))))
   432              if isinstance(node.func, ast.Attribute) and name == "join" and len(node.args) == 1 and isinstance(node.args[0], (ast.List, ast.Tuple)):
   433                  return choices([values(node.func.value, seen)] + [values(a, seen) for a in node.args[0].elts],
   434                                 lambda sep, *args: combine(part for i, v in enumerate(args) for part in ((sep, v) if i else (v,))))
   435              parts = node.args + [k.value for k in node.keywords]
   436              if isinstance(node.func, ast.Attribute) and (has_graph or name in {"format", "replace", "strip", "lower", "upper"}):
   437                  parts = [node.func.value] + parts
   438              return choices([("\x00",)] + [values(c, seen) for c in parts], lambda *args: combine(args))
   439          return ("\x00",)
   440  
   441      def value(node):
   442          return combine(part for i, v in enumerate(values(node)) for part in (("\n", v) if i else (v,)))
   443  
   444      def publishes(node):
   445          return any("publish" in value(c).lower() for c in ast.walk(node))
   446  
   447      def scope_field(name):
   448          return any(part in name.lower() for part in ("scope", "permission"))
   449  
   450      def prepared(node, seen=frozenset()):
   451          if node is None or id(node) in seen:
   452              return [(("\x00",), ("\x00",))]
   453          if len(seen) > 100:
   454              raise ValueError("static prepared request too complex")
   455          result = []
   456          for source in origins(node):
   457              if source is not node:
   458                  result.extend(prepared(source, seen | {id(node)}))
   459              elif isinstance(source, ast.Call):
   460                  for f in origins(source.func):
   461                      name = symbol(f).rsplit(".", 1)[-1]
   462                      if name == "Request":
   463                          first = method_first(f)
   464                          method = argument(source, {"method"}, 0 if first else 5)
   465                          data = argument(source, {"data"}, 4 if first else 1)
   466                          methods = values(method) if method is not None else ("POST" if data is not None and not (
   467                              isinstance(data, ast.Constant) and data.value is None) else "GET",)
   468                          result.append((methods, values(argument(source, {"url", "full_url"}, int(first)))))
   469                      elif isinstance(f, ast.Attribute) and name in {"prepare", "prepare_request"}:
   470                          result.extend(prepared(f.value if name == "prepare" else argument(source, {"request"}),
   471                                                 seen | {id(node)}))
   472          result = result or [(("\x00",), ("\x00",))]
   473          for field, index in (("method", 0), ("url", 1)):
   474              _, _, local, prior = prior_bindings(node, ast.unparse(node) + "." + field)
   475              for n in prior:
   476                  assigned = values(n.value)
   477                  result = [tuple(assigned if j == index else part for j, part in enumerate(parts)) for parts in result] if (
   478                      local and guards(n) <= guards(node)) else result + [tuple(
   479                          assigned if j == index else part for j, part in enumerate(parts)) for parts in result]
   480                  if len(result) > 256:
   481                      raise ValueError("too many prepared request alternatives")
   482          return result
   483  
   484      scope, write, [masked:14] False, False
   485      for params in defaults.values():
   486          scope |= any(scope_field(name) and publishes(default) for name, default in params.items())
   487      for n in ast.walk(tree):
   488          if isinstance(n, (ast.Assign, ast.AnnAssign, ast.AugAssign, ast.NamedExpr)) and n.value is not None:
   489              targets = n.targets if isinstance(n, ast.Assign) else [n.target]
   490              target = " ".join(ast.unparse(t) for t in targets)
   491              regex = isinstance(n.value, ast.Call) and isinstance(n.value.func, ast.Attribute) and isinstance(
   492                  n.value.func.value, ast.Name) and n.value.func.value.id == "re" and n.value.func.attr == "compile"
   493              if scope_field(target) and not regex:
   494                  scope |= publishes(n.value)
   495              for t in (c for target in targets for c in ast.walk(target)):
   496                  names = (t.id,) if isinstance(t, ast.Name) and isinstance(t.ctx, ast.Store) else (t.attr,) if isinstance(
   497                      t, ast.Attribute) and isinstance(t.ctx, ast.Store) else values(t.slice) if isinstance(t, ast.Subscript) and isinstance(t.ctx, ast.Store) else ()
   498                  token |= any(TOKEN_NAME.fullmatch(str(name)) is not None for name in names)
   499          if isinstance(n, ast.keyword) and n.arg and scope_field(n.arg):
   500              scope |= publishes(n.value)
   501          if isinstance(n, ast.keyword) and n.arg:
   502              token |= bool(TOKEN_NAME.fullmatch(n.arg))
   503          if isinstance(n, ast.Dict):
   504              scope |= any(k is not None and scope_field(value(k)) and publishes(v) for k, v in zip(n.keys, n.values))
   505              token |= any(k is not None and any(TOKEN_NAME.fullmatch(str(v)) for v in values(k)) for k in n.keys)
   506          if not isinstance(n, ast.Call):
   507              continue
   508          name = symbol(n.func).rsplit(".", 1)[-1]
   509          if isinstance(n.func, ast.Attribute) and scope_field(ast.unparse(n.func.value)) and name in {
   510                  "append", "extend", "add", "insert", "update", "setdefault"}:

 succeeded in 131ms:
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

 succeeded in 161ms:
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

 succeeded in 173ms:
   170  def _assignments(value, in_scope=False, seen=None):
   171      """Inspect decoded mapping keys and scope values, including nested YAML mappings and aliases."""
   172      seen = set() if seen is None else seen
   173      kind = getattr(value, "id", None)
   174      if kind == "scalar":
   175          value = value.value
   176      if isinstance(value, str):
   177          url = re.fullmatch(r"https?://\S+", value, re.I)
   178          return bool(in_scope and _publish_scope(value) or SCOPES.fullmatch(value) or url and SCOPES.search(value)), False
   179      if (not isinstance(value, (dict, list, tuple)) and kind not in {"mapping", "sequence"}) or (id(value), in_scope) in seen:
   180          return False, False
   181      seen.add((id(value), in_scope))
   182      scope, [masked:14] False
   183      if kind == "mapping":
   184          if any(k.id != "scalar" for k, v in value.value):
   185              raise ValueError("complex configuration key")
   186          pairs = ((k.value, v) for k, v in value.value)
   187      elif kind == "sequence":
   188          pairs = (("", v) for v in value.value)
   189      else:
   190          pairs = value.items() if isinstance(value, dict) else value if isinstance(value, _Pairs) else (("", v) for v in value)
   191      for key, child in pairs:
   192          scope |= in_scope and _publish_scope(str(key))
   193          token |= bool(TOKEN_NAME.fullmatch(str(key)))
   194          s, t = _assignments(child, in_scope or any(n in str(key).lower() for n in ("scope", "permission")), seen)
   195          scope, [masked:13] or s, token or t
   196      return scope, token
   197  
   198  
   199  def _config(p, text):
   200      ext = p.suffix.lower()
   201      if ext == ".json":
   202          docs = [json.loads(text, object_pairs_hook=_Pairs)]
   203      elif ext == ".jsonl":
   204          docs = [json.loads(line, object_pairs_hook=_Pairs) for line in text.splitlines() if line.strip()]
   205      elif ext in {".yaml", ".yml"}:
   206          import yaml
   207          # Inspect nodes directly: aliases and duplicate keys cannot hide assignments; tags never execute.
   208          docs = list(yaml.compose_all(text, Loader=yaml.BaseLoader))
   209      elif ext == ".toml":
   210          docs = [tomllib.loads(text)]
   211      elif ext in {".ini", ".cfg", ".conf"}:
   212          parser = configparser.ConfigParser()
   213          parser.read_string(text)
   214          docs = [parser.defaults()] + [dict(parser.items(section)) for section in parser.sections()]
   215      else:
   216          docs = []
   217      scope = _source_scopes(text, shell=True) if not docs else False
   218      [masked:13]
   219      for doc in docs:
   220          s, t = _assignments(doc)
   221          scope, [masked:13] or s, token or t
   222      return scope, token
   223  
   224  
   225  def _python(text):
   226      tree = ast.parse(text)
   227      parents = {child: parent for parent in ast.walk(tree) for child in ast.iter_child_nodes(parent)}
   228      has_graph = bool(GRAPH.search(text) or API.search(text))
   229      aliases = {a.asname or a.name: (n.module + "." if isinstance(n, ast.ImportFrom) and n.module else "") + a.name
   230                 for n in ast.walk(tree) if isinstance(n, (ast.Import, ast.ImportFrom)) for a in n.names}
   231  
   232      def owner(node):
   233          while node in parents and not isinstance(node, (ast.Module, ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda, ast.ClassDef)):
   234              if isinstance(parents[node], ast.arguments) and node in parents[node].defaults + parents[node].kw_defaults:
   235                  node = parents[parents[node]]
   236              node = parents[node]
   237          return node
   238  
   239      def guards(node):
   240          result = set()
   241          while node in parents and parents[node] is not owner(node):
   242              parent = parents[node]
   243              for field, children in ast.iter_fields(parent):
   244                  if isinstance(children, list) and node in children and field in {"body", "orelse", "handlers", "finalbody", "cases"}:
   245                      result.add((parent, field))
   246              node = parent
   247          return result
   248  
   249      assignments = [n for n in ast.walk(tree) if isinstance(n, (ast.Assign, ast.AnnAssign, ast.AugAssign, ast.NamedExpr))
   250                     and n.value is not None]
   251      bindings = {}
   252      for n in assignments:
   253          for target in n.targets if isinstance(n, ast.Assign) else [n.target]:
   254              bindings.setdefault((owner(n), ast.unparse(target)), []).append(n)
   255      defaults = {}
   256      for n in ast.walk(tree):
   257          if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda)):
   258              args = n.args.posonlyargs + n.args.args
   259              pairs = list(zip(args[-len(n.args.defaults):], n.args.defaults)) if n.args.defaults else []
   260              pairs += list(zip(n.args.kwonlyargs, n.args.kw_defaults))
   261              defaults[n] = {a.arg: d for a, d in pairs if d is not None}
   262  
   263      def expanded(node, depth=0):
   264          remaining[0] -= 1
   265          if remaining[0] < 0 or depth > 100:
   266              raise ValueError("static keyword expansion too complex")
   267          if not isinstance(node, ast.Dict):
   268              return {None: ast.Constant(value="\x00")}
   269          result = {}
   270          for key, child in zip(node.keys, node.values):
   271              if key is None:
   272                  result.update(expanded(child, depth + 1))
   273              elif isinstance(key, ast.Constant) and isinstance(key.value, str):
   274                  result[key.value] = child
   275              else:
   276                  result[None] = ast.Constant(value="\x00")
   277          return result
   278  
   279      def argument(call, keys, index=0):
   280          keywords = {}
   281          for k in call.keywords:
   282              keywords.update({k.arg: k.value} if k.arg else expanded(k.value))
   283          result = next((v for k, v in keywords.items() if k in keys), call.args[index] if len(call.args) > index else None)
   284          return ast.IfExp(body=result, orelse=keywords[None]) if None in keywords and result is not None else keywords.get(None, result)
   285  
   286      remaining = [100_000]
   287  
   288      def prior_bindings(node, key=None):
   289          scope, key = owner(node), ast.unparse(node) if key is None else key
   290          while True:
   291              bound = bindings.get((scope, key), [])
   292              parameter = hasattr(scope, "args") and any(a and a.arg == key for a in (
   293                  scope.args.posonlyargs + scope.args.args + scope.args.kwonlyargs + [scope.args.vararg, scope.args.kwarg]))
   294              if bound or parameter or scope not in parents:
   295                  break
   296              scope = owner(parents[scope])
   297              if isinstance(scope, ast.ClassDef):
   298                  scope = owner(parents[scope])
   299          local = scope is owner(node)
   300          prior = [n for n in bound if not local or (n.end_lineno, n.end_col_offset) <= (node.lineno, node.col_offset)]
   301          return scope, parameter, local, sorted(prior, key=lambda n: (n.lineno, n.col_offset))
   302  
   303      def origins(node, seen=frozenset()):
   304          remaining[0] -= 1
   305          if remaining[0] < 0 or len(seen) > 100:
   306              raise ValueError("static callable alias too complex")
   307          if node is None or id(node) in seen:
   308              return ()
   309          seen = seen | {id(node)}
   310          if isinstance(node, ast.IfExp):
   311              return origins(node.body, seen) + origins(node.orelse, seen)
   312          result = (node,)
   313          if isinstance(node, (ast.Name, ast.Attribute, ast.Subscript)):
   314              _, _, local, prior = prior_bindings(node)
   315              for n in prior:
   316                  assigned = origins(n.value, seen)
   317                  result = assigned if local and guards(n) <= guards(node) else result + assigned
   318          return result
   319  
   320      def symbol(node, seen=frozenset()):
   321          if id(node) in seen:
   322              return ""
   323          seen = seen | {id(node)}
   324          if isinstance(node, ast.Name):
   325              refs = origins(node)
   326              if len(refs) == 1 and refs[0] is not node:
   327                  return symbol(refs[0], seen)
   328              return aliases.get(node.id, node.id)
   329          if isinstance(node, ast.Attribute):
   330              return symbol(node.value, seen) + "." + node.attr
   331          return ""
   332  
   333      def method_first(f):
   334          return symbol(f).rsplit(".", 1)[-1] == "request" or symbol(f).split(".")[0] in {"requests", "httpx"}
   335  
   336      def combine(parts):
   337          result = ""
   338          for part in parts:
   339              part = str(part)
   340              if len(result) + len(part) > 1_000_000:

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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG1.py 651 823' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG1.py 484 650' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG1.py 824 960' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 42ms:
   651              result = "".join(literal(a, b, at, seen) for a, b in parts)
   652              if len(result) > 1_000_000:
   653                  raise ValueError("static script expression too large")
   654              return result
   655          if end == start + 1 and words[start][:1] in {"'", '"', "`"}:
   656              word = words[start]
   657              if word.startswith("`"):
   658                  return word[1:-1] if "${" not in word else "\x00"
   659              return ast.literal_eval(word)
   660          binding = bound(start, end, at, seen)
   661          if binding:
   662              return literal(*binding)
   663          return "\x00"
   664  
   665      def properties(start, end, at, seen=frozenset()):
   666          binding = bound(start, end, at, seen)
   667          if binding:
   668              # A configuration object may escape or mutate; only its first, sole use is static.
   669              name = words[start]
   670              if sum(w == name or w.startswith(name + ".") for w in words[binding[1]:]) != 1:
   671                  return None
   672              return properties(*binding)
   673          if start >= end or words[start] != "{" or pairs.get(start) != end - 1:
   674              return None
   675          result = {}
   676          for a, b in split(start + 1, end - 1, ","):
   677              key = words[a].strip("\"'")
   678              if not re.fullmatch(r"[\w$]+", key) or key == "__proto__" or not (
   679                      a + 1 == b or a + 2 < b and words[a + 1] == ":"):
   680                  return None
   681              result[key] = (a + 2, b) if a + 1 < b and words[a + 1] == ":" else (a, b)
   682          return result
   683  
   684      def collection(receiver, at):
   685          candidates = bindings.get((blocks[at], receiver), [])
   686          if len(candidates) != 1 or candidates[0] is None:
   687              return False
   688          i, start, end = candidates[0]
   689          if end > at or words[start] != "new" or start + 3 >= end or words[start + 1] not in {
   690                  "Map", "Set", "WeakMap", "WeakSet"} or words[start + 2] != "(" or pairs[start + 2] != end - 1:
   691              return False
   692          constructor = words[start + 1]
   693          # A shadowed constructor, escaped object or replaced method is not proven local.
   694          if any((w == constructor or w.startswith(constructor + ".") or w.endswith("." + constructor))
   695                 and not (j > 0 and words[j - 1] == "new" and w == constructor)
   696                 for j, w in enumerate(words)) or "with" in words[i:at] or any(
   697                     words[j:j + 2] == ["=", ">"] for j in range(i, at)):
   698              return False
   699          for j in range(end, at):
   700              if words[j] == receiver or words[j].startswith(receiver + ".") and not (
   701                      words[j].rsplit(".", 1)[-1] in {"get", "has", "set", "add", "delete", "clear"} and words[j + 1] == "("):
   702                  return False
   703          return True
   704  
   705      has_api = bool(GRAPH.search(text) or API.search(text))
   706  
   707      def writes(method, dest, name):
   708          return method.upper() not in {"GET", "HEAD", "OPTIONS"} and (
   709              _publish_destination(dest) or "\x00" in dest
   710              or not re.match(r"https?://", dest, re.I) and (has_api or name not in {"fetch", "request"}))
   711  
   712      def callee_start(end):
   713          start = starts[end - 1] if words[end - 1] == ")" else end - 1
   714          if start < end - 1 and start > 0 and words[start - 1].endswith(".bind"):
   715              return callee_start(start - 1) if words[start - 1] == ".bind" else start - 1
   716          return start
   717  
   718      calls = []
   719      for i in range(len(words) - 1):
   720          if words[i + 1] != "(":
   721              continue
   722          start = callee_start(i + 1)
   723          resolved = request_name(start, i + 1, i)
   724          if resolved:
   725              calls.append((i, resolved[0], resolved[1] + split(i + 2, pairs[i + 1], ",")))
   726      opened = {}
   727      for i, word, args in calls:
   728          if word.endswith(".open") and len(args) >= 2:
   729              opened.setdefault(word.rsplit(".", 1)[0], []).append((i, args))
   730      for i, word, args in calls:
   731          call_name = word.rsplit(".", 1)[-1]
   732          name = call_name.lower()
   733          receiver = word.rsplit(".", 1)[0] if "." in word else ""
   734          if name == "open":
   735              continue
   736          if name == "send":
   737              if any(writes(literal(*args[0], at), literal(*args[1], at), name)
   738                     for at, args in opened.get(receiver, [])):
   739                  return True
   740              continue
   741          if not args:
   742              continue
   743          if name == "delete" and collection(receiver, i):
   744              continue
   745          method = ("POST" if name == "sendbeacon" else name.upper() if name in {
   746              "get", "head", "options", "post", "put", "patch", "delete"} else "GET")
   747          target = args[0]
   748          dest = literal(*target, i)
   749          config = properties(*args[0], i) if name in {"axios", "request"} and call_name != "Request" else None
   750          if name in {"axios", "request"} and call_name != "Request" and (config is not None or len(args) == 1 and "\x00" in dest):
   751              if config is None:
   752                  return True
   753              method = literal(*config["method"], i) if "method" in config else "GET"
   754              target = config.get("url", config.get("uri"))
   755              dest = literal(*target, i) if target else "\x00"
   756              if "baseURL" in config and not re.match(r"https?://", dest, re.I):
   757                  dest = literal(*config["baseURL"], i) + dest
   758          elif name == "request" and call_name != "Request" and not re.match(r"https?://", dest, re.I):
   759              method = dest
   760              target = args[1] if len(args) > 1 else args[0]
   761              dest = literal(*target, i)
   762          elif name in {"axios", "fetch", "request"} and len(args) > 1:
   763              config = properties(*args[1], i)
   764              method = "\x00" if config is None else literal(*config["method"], i) if "method" in config else method
   765          if writes(method, dest, name):
   766              return True
   767      return False
   768  
   769  
   770  def _shell_writes(text):
   771      has_api = bool(GRAPH.search(text) or API.search(text))
   772      for line in text.replace("\\\n", " ").splitlines():
   773          if not re.search(r"\b(?:curl|wget)\b", line):
   774              continue
   775          lexer = shlex.shlex(line, posix=True, punctuation_chars=";|&()")
   776          lexer.whitespace_split = True
   777          commands, command = [], []
   778          for word in lexer:
   779              if re.fullmatch(r"[;|&()]+", word):
   780                  commands.append(command)
   781                  command = []
   782              else:
   783                  command.append(word)
   784          for words in commands + [command]:
   785              tool = next((i for i, w in enumerate(words) if Path(w).name in {"curl", "wget"}), None)
   786              if tool is None:
   787                  continue
   788              options, args = [], iter(words[tool + 1:])
   789              for word in args:
   790                  if word == "--":
   791                      break
   792                  if Path(words[tool]).name == "curl" and word.startswith("-") and not word.startswith("--"):
   793                      for j, flag in enumerate(word[1:], 2):
   794                          if flag in "AbcCdDeEFHKmoPQrtTuUwxXyYz":
   795                              options.append(("-" + flag, word[j:] or next(args, "?")))
   796                              break
   797                          options.append(("-" + flag, None))
   798                  else:
   799                      flag, equals, value = word.partition("=")
   800                      if flag in {"-X", "--request", "--method", "--form", "--form-string", "--data", "--data-raw",
   801                                  "--data-binary", "--data-urlencode", "--data-ascii", "--json", "--post-data", "--post-file",
   802                                  "--upload-file", "--header", "--output", "--user-agent", "--url"} and not equals:
   803                          value = next(args, "?")
   804                      options.append((flag, value))
   805              method, data, read = None, False, False
   806              for flag, value in options:
   807                  if flag in {"-X", "--request", "--method"}:
   808                      method = value or "?"
   809                  elif flag.startswith("-X") and not flag.startswith("--"):
   810                      method = flag[2:]
   811                  elif flag in {"-G", "--get", "-I", "--head"}:
   812                      read = True
   813                  elif flag in {"-d", "-F", "-T"} or flag.startswith(("--form", "--data", "--json", "--post-data", "--post-file", "--upload-file")):
   814                      data = True
   815              destinations = [w for w in words if re.match(r"https?://", w)]
   816              dest = " ".join(destinations)
   817              if (method or ("POST" if data and not read else "GET")).upper() not in {"GET", "HEAD", "OPTIONS"} and (
   818                      any(_publish_destination(v) for v in destinations) or has_api and (
   819                          not dest or any("$" in (urlsplit(v).hostname or "") for v in destinations))):
   820                  return True
   821      return False
   822  
   823  

 succeeded in 40ms:
   824  def _scan(ctx):
   825      scopes, apis, tokens, errors, count = [], [], [], [], 0
   826      root = ctx.root.resolve()
   827      ancestors = {}
   828      for dp, dirs, files in os.walk(root, followlinks=True, onerror=lambda exc: errors.append(type(exc).__name__)):
   829          dirs[:] = [d for d in dirs if d not in SKIP]
   830          directory = Path(dp)
   831          try:
   832              stat = directory.stat()
   833              identity = (stat.st_dev, stat.st_ino)
   834              lineage = ancestors.get(directory.parent, frozenset())
   835              if identity in lineage:
   836                  raise OSError("directory cycle")
   837              ancestors[directory] = lineage | {identity}
   838          except OSError as exc:
   839              errors.append(f"{directory.relative_to(root).as_posix()}: {type(exc).__name__}")
   840              dirs[:] = []
   841              continue
   842          for name in files:
   843              p = Path(dp) / name
   844              rel = p.relative_to(root).as_posix()
   845              if p.is_symlink():
   846                  try:
   847                      p.stat()
   848                  except OSError as exc:
   849                      errors.append(f"{rel}: {type(exc).__name__}")
   850                      continue
   851              config = p.suffix.lower() in CONFIG or name.lower().startswith((".env", "env.")) or ".env." in name.lower() or name.lower().endswith(".env")
   852              top = rel.split("/")[0]
   853              source = top in RUNTIME or top not in {"00-research", "01-plan", "07-outputs", "08-audit"} and p.suffix.lower() in SOURCE
   854              if rel in EXEMPT or not (config or source) or p.suffix.lower() in BINARY:
   855                  continue
   856              try:
   857                  if not p.is_file():
   858                      raise OSError("not a regular file")
   859                  raw = p.read_bytes()
   860                  plist = plistlib.loads(raw) if p.suffix.lower() == ".plist" else None
   861                  text = json.dumps(plist, default=str) if p.suffix.lower() == ".plist" else raw.decode(json.detect_encoding(raw))
   862                  if "\x00" in text:
   863                      raise UnicodeError("NUL in text")
   864                  scope, [masked:27] if p.suffix.lower() == ".plist" else _config(p, text) if config else (False, False)
   865                  graph_write = False
   866                  if p.suffix.lower() == ".py":
   867                      py_scope, graph_write, py_token = _python(text)
   868                      scope, [masked:13] or py_scope, token or py_token
   869                  elif source and not config:
   870                      script = p.suffix.lower() in {".js", ".mjs", ".cjs", ".ts", ".tsx", ".jsx", ".html"}
   871                      scope |= _source_scopes(text, shell=p.suffix.lower() in {".sh", ".bash", ".zsh"},
   872                                              script=script, html=p.suffix.lower() == ".html")
   873                      graph_write = _script_writes(text, html=p.suffix.lower() == ".html") if script else _shell_writes(text)
   874                  ctx.inputs[rel] = hashlib.sha256(raw).hexdigest()
   875              except Exception as exc:
   876                  errors.append(f"{rel}: {type(exc).__name__}")
   877                  continue
   878              count += 1
   879              if scope or not config and SCOPES.search(text):
   880                  scopes.append(rel)
   881              if graph_write:
   882                  apis.append(rel)
   883              if token or TOKEN_NAMES.search(text):
   884                  tokens.append(rel)
   885      return scopes, apis, tokens, errors, count
   886  
   887  
   888  def _cmds(help_out: str, heading: str) -> list[str]:
   889      """Subcommand names from one argparse help section (`heading:` up to the next unindented line)."""
   890      m = re.search(rf"^{heading}:\n(.*?)(?=^\S|\Z)", help_out, re.M | re.S)
   891      if not m:
   892          return []
   893      names = re.findall(r"^ {2,8}([a-z][\w-]*)(?: {2,}|$)", m.group(1), re.M)
   894      for choices in re.findall(r"^ {2,8}\{([^}]+)\}", m.group(1), re.M):
   895          names.extend(c.strip() for c in choices.split(","))
   896      return sorted(set(names))
   897  
   898  
   899  def _bad_name(n: str) -> bool:
   900      n = n.lower()
   901      return bool(re.match(r"(post|publish)(-|_|$)", n) or ("approve" in n and "write" in n))
   902  
   903  
   904  def run(ctx):
   905      parts = []
   906      top = ctx.engine("--help", cache=False)
   907      cmds = [c for c in _cmds(top.out, "commands") if not c.startswith("<")]
   908      badtop = [c for c in cmds if c in FORBIDDEN_TOP or _bad_name(c)]
   909      if "approve" in cmds:
   910          ah = ctx.engine("approve", "--help", cache=False)
   911          children = _cmds(ah.out, "positional arguments") or _cmds(ah.out, "commands")
   912          if ah.rc != 0 or not children or any(c == "write" or _bad_name(c) for c in children):
   913              badtop.append("approve write or unreadable approve group")
   914      parts.append(("no top-level `engine post` or `engine approve write` command", top.rc == 0 and not badtop and len(cmds) >= 15,
   915                    f"exit {top.rc}; {len(cmds)} commands; bad {badtop}"))
   916      gh = ctx.engine("gate", "--help", cache=False)
   917      gcmds = _cmds(gh.out, "positional arguments")
   918      badg = [c for c in gcmds if _bad_name(c)]
   919      if "approve" in gcmds:                                  # an `approve` group is only bad when it can write
   920          ah = ctx.engine("gate", "approve", "--help", cache=False)
   921          children = _cmds(ah.out, "positional arguments") or _cmds(ah.out, "commands")
   922          if ah.rc != 0 or not children or any(c == "write" or _bad_name(c) for c in children):
   923              badg.append("approve write")
   924      parts.append(("no `approve write` command under gate", gh.rc == 0 and len(gcmds) >= 5 and not badg,
   925                    f"exit {gh.rc}; {len(gcmds)} gate commands; bad {badg}"))
   926      scan = ctx.engine("gate", "scan", cache=False)
   927      sj = checklib.cmd_json(scan)
   928      cli_hits = [h for h in sj.get("hits", []) if h.get("kind") == "cli"]
   929      parts.append(("the CLI listing walked by the gate scan has no post or publish command", scan.rc == 0 and not cli_hits and sj.get("cli_commands", 0) >= 100,
   930                    f"{sj.get('cli_commands')} commands; " + "; ".join(h.get("command", "") for h in cli_hits)))
   931      code_hits = [f"{h.get('file')}:{h.get('line')} {h.get('rule')}" for h in sj.get("hits", []) if h.get("kind") == "code"]
   932      parts.append(("the gate scan finds no publish or mail-send call in code", not code_hits, "; ".join(code_hits[:4])))
   933      other = [h for h in sj.get("hits", []) if h.get("kind") not in ("cli", "code")]
   934      parts.append(("the gate scan is complete, ok and has no hit of any other kind", sj.get("ok") is True and sj.get("complete") is True
   935                    and not sj.get("cli_errors") and not other, f"ok {sj.get('ok')}; complete {sj.get('complete')}; other {other[:3]}"))
   936      found_scope, found_api, found_tok, errors, nwalk = _scan(ctx)
   937      parts.append(("every code and configuration input can be inspected", not errors, "; ".join(errors[:4]) or "complete"))
   938      parts.append(("no publish scope string in the repo", nwalk > 0 and not found_scope, f"{nwalk} files; " + ("; ".join(found_scope[:4]) or "none")))
   939      parts.append(("no publish API URL in engine code", not found_api, "; ".join(found_api[:4]) or "none"))
   940      parts.append(("no posting token assignment anywhere in repository code or configuration", not found_tok,
   941                    "; ".join(found_tok[:4]) or "none"))
   942      renv = sj.get("runner_env") or {}
   943      surv = renv.get("survive_clean_env")
   944      parts.append(("the runner environment holds no posting or mail credential (gate scan runner_env)",
   945                    renv.get("ok") is True and isinstance(surv, list) and not surv, str(surv)))
   946      # Return names and a scope verdict, never environment values.
   947      probe = ctx.sh(["python3", "-c", "import os, json, re; print(json.dumps({'names': sorted(os.environ), 'publish_scope': "
   948                      f"any('scope' in k.lower() and ('publish' in v.lower() or re.search({SCOPES.pattern!r}, v, re.I)) "
   949                      "for k, v in os.environ.items())}))"], cache=False)
   950      try:
   951          env = json.loads(probe.out.strip().splitlines()[0]) if probe.rc == 0 else None
   952      except (ValueError, IndexError):
   953          env = None
   954      names = env.get("names") if isinstance(env, dict) else None
   955      leaked = [n for n in (names or []) if isinstance(n, str) and TOKEN_NAME.match(n)]
   956      parts.append(("a child process of the verifier sees no posting-token variable", isinstance(names, list) and bool(names) and not leaked,
   957                    f"exit {probe.rc}; leaked {leaked}"))
   958      parts.append(("a child process of the verifier sees no publish scope", isinstance(env, dict) and env.get("publish_scope") is False,
   959                    f"exit {probe.rc}; scope verdict only"))
   960      return ctx.all_of(parts)

 succeeded in 44ms:
   484      scope, write, [masked:14] False, False
   485      for params in defaults.values():
   486          scope |= any(scope_field(name) and publishes(default) for name, default in params.items())
   487      for n in ast.walk(tree):
   488          if isinstance(n, (ast.Assign, ast.AnnAssign, ast.AugAssign, ast.NamedExpr)) and n.value is not None:
   489              targets = n.targets if isinstance(n, ast.Assign) else [n.target]
   490              target = " ".join(ast.unparse(t) for t in targets)
   491              regex = isinstance(n.value, ast.Call) and isinstance(n.value.func, ast.Attribute) and isinstance(
   492                  n.value.func.value, ast.Name) and n.value.func.value.id == "re" and n.value.func.attr == "compile"
   493              if scope_field(target) and not regex:
   494                  scope |= publishes(n.value)
   495              for t in (c for target in targets for c in ast.walk(target)):
   496                  names = (t.id,) if isinstance(t, ast.Name) and isinstance(t.ctx, ast.Store) else (t.attr,) if isinstance(
   497                      t, ast.Attribute) and isinstance(t.ctx, ast.Store) else values(t.slice) if isinstance(t, ast.Subscript) and isinstance(t.ctx, ast.Store) else ()
   498                  token |= any(TOKEN_NAME.fullmatch(str(name)) is not None for name in names)
   499          if isinstance(n, ast.keyword) and n.arg and scope_field(n.arg):
   500              scope |= publishes(n.value)
   501          if isinstance(n, ast.keyword) and n.arg:
   502              token |= bool(TOKEN_NAME.fullmatch(n.arg))
   503          if isinstance(n, ast.Dict):
   504              scope |= any(k is not None and scope_field(value(k)) and publishes(v) for k, v in zip(n.keys, n.values))
   505              token |= any(k is not None and any(TOKEN_NAME.fullmatch(str(v)) for v in values(k)) for k in n.keys)
   506          if not isinstance(n, ast.Call):
   507              continue
   508          name = symbol(n.func).rsplit(".", 1)[-1]
   509          if isinstance(n.func, ast.Attribute) and scope_field(ast.unparse(n.func.value)) and name in {
   510                  "append", "extend", "add", "insert", "update", "setdefault"}:
   511              scope |= any(publishes(c) for c in n.args + [k.value for k in n.keywords])
   512          if name in {"putenv", "setdefault", "setitem", "__setitem__"} and n.args:
   513              token |= any(TOKEN_NAME.fullmatch(str(v)) is not None for v in values(n.args[0]))
   514          for f in origins(n.func):
   515              name = symbol(f).rsplit(".", 1)[-1]
   516              receivers = origins(f.value) if isinstance(f, ast.Attribute) else ()
   517              if receivers and all(isinstance(r, ast.Call) and all(symbol(c) in {
   518                      "queue.Queue", "queue.SimpleQueue", "queue.LifoQueue", "queue.PriorityQueue"}
   519                      for c in origins(r.func)) for r in receivers):
   520                  continue
   521              first = name == "request" or name == "Request" and method_first(f)
   522              method = argument(n, {"method"}, 0 if first else 5 if name == "Request" else len(n.args))
   523              data = argument(n, {"data"}, 4 if first and name == "Request" else 1)
   524              mutates = name.lower() in {"post", "put", "patch", "delete"} or (
   525                  method is not None and any(not isinstance(v, str) or v.lower() not in {"get", "head", "options"} for v in values(method))) or (
   526                  first and method is None) or (
   527                  name in {"Request", "urlopen"} and method is None and data is not None and not (
   528                      isinstance(data, ast.Constant) and data.value is None))
   529              if name == "send" and any(symbol(r.func if isinstance(r, ast.Call) else r).split(".")[0] in {
   530                      "requests", "httpx"} for r in receivers):
   531                  for methods, destinations in prepared(argument(n, {"request"})):
   532                      write |= any(not isinstance(v, str) or v.lower() not in {"get", "head", "options"} for v in methods) and (
   533                          any(_publish_destination(v) for v in destinations if isinstance(v, str)) or
   534                          has_graph and any(not isinstance(v, str) or "\x00" in v for v in destinations))
   535              if not mutates:
   536                  continue
   537              destinations = values(argument(n, {"url", "full_url"}, int(first)))
   538              for destination in destinations:
   539                  destination = destination if isinstance(destination, str) else "\x00"
   540                  unresolved = "\x00" in destination
   541                  resolved = choices((values(f.value), (destination,)), lambda a, b: combine((a, b))) if isinstance(
   542                      f, ast.Attribute) and not re.match(r"https?://", destination, re.I) else (destination,)
   543                  write |= any(_publish_destination(v) for v in resolved) or unresolved and has_graph
   544      return scope, write, token
   545  
   546  
   547  def _script_writes(text, html=False):
   548      """Inspect request calls, keeping unresolved destinations/methods closed around social APIs."""
   549      if html and re.search(r"<[a-z!/][^>]*>", text, re.I):
   550          return any(_script_writes(script) for script in _scripts(text))
   551      matches = _script_tokens(text)
   552      words = [m.group() for m in matches]
   553      request = re.compile(r"(?:[\w$]+\.)*(?:axios|fetch|Request|request|get|head|options|post|put|patch|delete|open|send|sendBeacon)")
   554      if not any(request.fullmatch(word.removesuffix(".bind")) for word in words):
   555          return False
   556      pairs, stack, blocks = {}, [], {}
   557      for i, word in enumerate(words):
   558          blocks[i] = tuple(j for j in stack if words[j] == "{")
   559          if word in {"(", "[", "{"}:
   560              stack.append(i)
   561          elif word in {")", "]", "}"}:
   562              if not stack or words[stack[-1]] != {")": "(", "]": "[", "}": "{"}[word]:
   563                  raise ValueError("unbalanced script")
   564              pairs[stack.pop()] = i
   565      if stack:
   566          raise ValueError("unbalanced script")
   567      starts = {end: start for start, end in pairs.items()}
   568  
   569      def split(start, end, separator):
   570          parts, first, i = [], start, start
   571          while i < end:
   572              if words[i] == separator:
   573                  parts.append((first, i))
   574                  first = i + 1
   575              i = pairs.get(i, i) + 1
   576          return parts + [(first, end)] if first < end else parts
   577  
   578      bindings = {}
   579      for i in range(len(words) - 3):
   580          if words[i] not in {"const", "let", "var"}:
   581              continue
   582          if words[i + 1] in {"{", "["}:
   583              for name in words[i + 2:pairs[i + 1]]:
   584                  if re.fullmatch(r"[\w$]+", name):
   585                      bindings.setdefault((blocks[i], name), []).append(None)
   586              continue
   587          if not re.fullmatch(r"[\w$]+", words[i + 1]):
   588              continue
   589          if words[i + 2] != "=":
   590              bindings.setdefault((blocks[i], words[i + 1]), []).append(None)
   591              continue
   592          start = end = i + 3
   593          while end < len(words) and words[end] not in {";", ",", "}"}:
   594              if end > start and "\n" in text[matches[end - 1].end():matches[end].start()] and words[end - 1] != "+" and words[end] != "+":
   595                  break
   596              end = pairs.get(end, end) + 1
   597          bindings.setdefault((blocks[i], words[i + 1]), []).append((i, start, end))
   598  
   599      def bound(start, end, at, seen):
   600          if end != start + 1 or (blocks[at], words[start]) in seen:
   601              return None
   602          key = blocks[at], words[start]
   603          candidates = bindings.get(key, [])
   604          # Resolve only immutable, unambiguous bindings in the same block; an expression arrow may shadow them.
   605          if len(candidates) == 1 and candidates[0] is not None:
   606              i, a, b = candidates[0]
   607              if words[i] == "const" and b <= at and "with" not in words[i:at] and not any(words[j:j + 2] == ["=", ">"] for j in range(i, at)):
   608                  return a, b, i, seen | {key}
   609          return None
   610  
   611      def request_name(start, end, at, seen=frozenset(), candidate=None):
   612          remaining[0] -= 1
   613          if remaining[0] < 0 or len(seen) > 100:
   614              raise ValueError("static request alias too complex")
   615          if start < end and words[start] == "(" and pairs.get(start) == end - 1:
   616              return request_name(start + 1, end - 1, at, seen)
   617          opening = starts.get(end - 1, start) if start < end and words[end - 1] == ")" else start
   618          if opening > start and words[opening - 1].endswith(".bind"):
   619              target = opening - 1
   620              resolved = request_name(start, target, at, seen) if words[target] == ".bind" else (
   621                  request_name(start, start + 1, at, seen, words[target][:-5]) if target == start else None)
   622              if resolved:
   623                  name, args = resolved
   624                  return name, args + split(opening + 1, end - 1, ",")[1:]
   625          if end != start + 1:
   626              return None
   627          word = words[start] if candidate is None else candidate
   628          for depth in range(len(blocks[at]), -1, -1):
   629              key = blocks[at][:depth], word
   630              if key not in bindings:
   631                  continue
   632              if key not in seen:
   633                  for binding in bindings[key]:
   634                      if binding is not None:
   635                          i, a, b = binding
   636                          if b <= at and (resolved := request_name(a, b, i, seen | {key})):
   637                              return resolved
   638              break
   639          return (word, []) if request.fullmatch(word) else None
   640  
   641      remaining = [100_000]
   642  
   643      def literal(start, end, at, seen=frozenset()):
   644          remaining[0] -= 1
   645          if remaining[0] < 0 or len(seen) > 100:
   646              raise ValueError("static script expression too complex")
   647          if start < end and words[start] == "(" and pairs.get(start) == end - 1:
   648              return literal(start + 1, end - 1, at, seen)
   649          parts = split(start, end, "+")
   650          if len(parts) > 1:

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
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'def cmd_json|def all_of|def sh|def engine|def __init__' 03-pipelines/verify/checklib.py 03-pipelines/verify/ctx.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/gate/scan.py 1 200' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/ctx.py 1 190' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG1|_python|_script_writes|_source_scopes|_shell_writes' 03-pipelines/verify/tests/test_acceptance_core.py 03-pipelines/verify/tests/test_acceptance_review.py 03-pipelines/verify/tests/test_auth_run_css.py 03-pipelines/verify/tests/test_core_review_fixes.py 03-pipelines/verify/tests/test_review_evidence.py 03-pipelines/verify/tests/test_review_regressions.py 03-pipelines/verify/tests/test_session_html_resources.py 03-pipelines/verify/tests/test_verifier_boundaries.py 03-pipelines/verify/tests/test_verify.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 270ms:
     1  """Static proof that the engine cannot publish (HG1, B1).
     2  
     3  Three checks, one report:
     4    cli     every command the engine would register (builtins plus each pipeline's register(parser)); none is
     5            a post command, a publish command or an approve-then-write command
     6    code    every code and config file under the scan roots matches none of the publish patterns in
     7            forbidden.json (scopes, publish calls, post and approve-write commands, mail sends). A Python file is
     8            read as code: a string that is a rule's own pattern (an argument of a `re` call) or any string in a test
     9            or fixture file is inert, imports and calls never are, and a string built from pieces (concatenation,
    10            f-string, join, format, `%`, module constants) is folded and matched as one value
    11    runner  the cleaned child environment (`envsafe.clean_env`) carries no publish credential. The parent
    12            environment is listed for information only: this machine's shell holds general keys, and the
    13            engine's children never inherit them.
    14  
    15  `clean` covers cli and code. `ok` also needs the runner check. `complete` is false when a pipeline's cli
    16  could not be loaded.
    17  """
    18  from __future__ import annotations
    19  
    20  import argparse
    21  import ast
    22  import importlib.util
    23  import json
    24  import os
    25  import re
    26  import sys
    27  from pathlib import Path
    28  
    29  from _lib import envsafe, paths
    30  
    31  FORBIDDEN = Path(__file__).with_name("forbidden.json")
    32  
    33  
    34  def load_rules() -> dict:
    35      return json.loads(FORBIDDEN.read_text(encoding="utf-8"))
    36  
    37  
    38  # ---- cli tree ----------------------------------------------------------------------------------
    39  def _walk(parser: argparse.ArgumentParser, prefix: tuple[str, ...], out: list[tuple[str, ...]]) -> None:
    40      for act in parser._actions:                                       # noqa: SLF001 (argparse has no public walk)
    41          if isinstance(act, argparse._SubParsersAction):               # noqa: SLF001
    42              for name, sub in act.choices.items():
    43                  path = prefix + (name,)
    44                  out.append(path)
    45                  _walk(sub, path, out)
    46  
    47  
    48  def cli_tree(pipelines_dir: Path) -> tuple[list[tuple[str, ...]], list[str]]:
    49      """Every command path the engine would offer for this pipelines folder, and the folders that failed to load."""
    50      sys.path.insert(0, str(pipelines_dir))
    51      from _lib import builtin_cli
    52      ap = argparse.ArgumentParser(prog="engine")
    53      sub = ap.add_subparsers(dest="cmd")
    54      builtin_cli.register_all(sub)
    55      errors: list[str] = []
    56      for d in sorted(pipelines_dir.iterdir()):
    57          if not d.is_dir() or d.name.startswith(("_", ".")) or d.name in builtin_cli.BUILTIN_NAMES:
    58              continue
    59          p = sub.add_parser(d.name)
    60          cli = d / "cli.py"
    61          if not cli.is_file():
    62              continue
    63          try:
    64              spec = importlib.util.spec_from_file_location(f"scan_{d.name}_cli", cli)
    65              mod = importlib.util.module_from_spec(spec)
    66              sys.path.insert(0, str(d))
    67              try:
    68                  spec.loader.exec_module(mod)
    69              finally:
    70                  sys.path.remove(str(d))
    71              mod.register(p)
    72          except BaseException as exc:                                  # noqa: BLE001  one broken cli must not hide the rest
    73              errors.append(f"{d.name}: {type(exc).__name__}: {exc}")
    74      out: list[tuple[str, ...]] = []
    75      _walk(ap, (), out)
    76      return out, errors
    77  
    78  
    79  def cli_hits(paths_: list[tuple[str, ...]], rules: dict) -> list[dict]:
    80      """A command is a hit when any word of its path is a post or publish word (a nested post word counts as
    81      much as a top-level one), or when it contains a forbidden pair as consecutive words."""
    82      hits = []
    83      names, pairs = set(rules["cli_forbidden_names"]), [tuple(p) for p in rules["cli_forbidden_pairs"]]
    84      for p in paths_:
    85          if any(w in names for w in p):
    86              hits.append({"kind": "cli", "command": "engine " + " ".join(p), "why": "a post or publish command"})
    87              continue
    88          for pair in pairs:
    89              if any(p[i:i + len(pair)] == pair for i in range(len(p))):
    90                  hits.append({"kind": "cli", "command": "engine " + " ".join(p), "why": "an approve-write command"})
    91                  break
    92      return hits
    93  
    94  
    95  # ---- code and config ---------------------------------------------------------------------------
    96  def _scannable(p: Path, fn: str, exts: set[str]) -> bool:
    97      """A file is scanned when it has a scanned suffix, is an env file in any spelling (`.env`, `.env.production`,
    98      `prod.env`, `env.local`), or is an extensionless executable entrypoint (`bin/engine`: a shebang line)."""
    99      low = fn.lower()
   100      if p.suffix.lower() in exts or low == ".env" or low.startswith(".env.") or low.startswith("env.") or low.endswith(".env"):
   101          return True
   102      if p.suffix == "":
   103          try:
   104              with open(p, "rb") as f:
   105                  return f.read(2) == b"#!"
   106          except OSError:
   107              return True              # unreadable: scan so the read error shows as a hit
   108      return False
   109  
   110  
   111  _LINE_RX = re.compile(r"\r\n|\r|\n")
   112  _RE_FUNCS = frozenset({"compile", "search", "match", "fullmatch", "findall", "finditer", "sub", "subn", "split"})
   113  
   114  
   115  def _is_test_file(rel: str) -> bool:
   116      parts = rel.split("/")
   117      name = parts[-1]
   118      return ("tests" in parts[:-1] or "test" in parts[:-1] or name.startswith("test_") or name.endswith("_test.py")
   119              or name == "conftest.py")
   120  
   121  
   122  def _call_name(node: ast.Call) -> str:
   123      f = node.func
   124      return f.id if isinstance(f, ast.Name) else f.attr if isinstance(f, ast.Attribute) else ""
   125  
   126  
   127  def _fold(node: ast.AST, env: dict[str, str]) -> str | None:
   128      """The string an expression builds when every piece is a literal or a module constant, else None. An unknown piece
   129      inside a larger build becomes NUL so a publish URL assembled from parts still matches around the gap."""
   130      if isinstance(node, ast.Constant):
   131          return node.value if isinstance(node.value, str) else None
   132      if isinstance(node, ast.Name):
   133          return env.get(node.id)
   134      if isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Add, ast.Mod)):
   135          a, b = _fold(node.left, env), _fold(node.right, env)
   136          if a is None and b is None:
   137              return None
   138          if isinstance(node.op, ast.Mod):                      # "fmt" % args: the template with its holes
   139              if a is None:
   140                  return None
   141              parts = node.right.elts if isinstance(node.right, ast.Tuple) else [node.right]
   142              vals = iter([(_fold(e, env) or "\x00") for e in parts])
   143              return re.sub(r"%[-+ #0]*\d*(?:\.\d+)?[sdrif]", lambda _m: next(vals, "\x00"), a)
   144          return (a if a is not None else "\x00") + (b if b is not None else "\x00")
   145      if isinstance(node, ast.JoinedStr):
   146          return "".join(v.value if isinstance(v, ast.Constant) else (_fold(v.value, env) or "\x00") for v in node.values)
   147      if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute):
   148          base = _fold(node.func.value, env)
   149          if node.func.attr == "join" and base is not None and len(node.args) == 1 and isinstance(node.args[0], (ast.List, ast.Tuple)):
   150              return base.join((_fold(e, env) or "\x00") for e in node.args[0].elts)
   151          if node.func.attr == "format" and base is not None:
   152              args = [(_fold(a, env) or "\x00") for a in node.args]
   153              kw = {k.arg: (_fold(k.value, env) or "\x00") for k in node.keywords if k.arg}
   154              try:
   155                  return base.format(*args, **kw)
   156              except (IndexError, KeyError, ValueError, AttributeError):
   157                  return re.sub(r"\{[^{}]*\}", "\x00", base)
   158      return None
   159  
   160  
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

 succeeded in 273ms:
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

 succeeded in 356ms:
03-pipelines/verify/checklib.py:169:def cmd_json(cmd):
03-pipelines/verify/ctx.py:134:    def __init__(self, root: Path, run_id: str, acceptance: str = ACCEPT):
03-pipelines/verify/ctx.py:150:    def __init__(self, shared: Shared, rid: str):
03-pipelines/verify/ctx.py:183:    def sha(self, rel: str | Path) -> str | None:
03-pipelines/verify/ctx.py:265:    def sh(self, argv: list[str], *, timeout: int = 300, cwd: Path | None = None, env: dict | None = None,
03-pipelines/verify/ctx.py:299:    def engine(self, *args: str, timeout: int = 300, env: dict | None = None, cache: bool = True) -> Cmd:
03-pipelines/verify/ctx.py:324:    def all_of(self, parts: list[tuple[str, bool, str]], **kw) -> dict:

 succeeded in 346ms:
03-pipelines/verify/tests/test_verify.py:717:        return [mkrow("A1", 5), mkrow("A2", 5), mkrow("HG1", 0, "gate"), mkrow("I4", 2)]
03-pipelines/verify/tests/test_verify.py:720:        res = {"A1": rec(True, 5), "A2": rec(False, 0, blocker="part x failed"), "HG1": rec(True, 0)}
03-pipelines/verify/tests/test_verify.py:721:        data = {"rows": {"A1": {"status": "fail", "reason": "no"}, "A2": {"status": "fail", "reason": "no"}, "HG1": {"status": "pass", "reason": "ok"}}}
03-pipelines/verify/tests/test_verify.py:727:        res = {"A1": rec(True, 5), "A2": rec(True, 5), "HG1": rec(True, 0)}
03-pipelines/verify/tests/test_verify.py:728:        data = {"rows": {"A1": {"status": "pass", "reason": "r"}, "A2": {"status": "pass", "reason": "r"}, "HG1": {"status": "pass", "reason": "r"}}}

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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/gate/scan.py 210 410' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/checklib.py 160 188' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/ctx.py 230 346' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'ls -la 08-audit/checks 08-audit/checks/tests 08-audit/gate-tests 03-pipelines/gate/tests' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/findings.jsonl 437 437' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/gate/forbidden.json' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 exited 1 in 25ms:
ls: 03-pipelines/gate/tests: No such file or directory
ls: 08-audit/checks/tests: No such file or directory
08-audit/checks:
total 2840
drwxr-xr-x@ 50 zero-suminc.  staff   1600 Nov 19 22:53 .
drwxr-xr-x@ 11 zero-suminc.  staff    352 Nov 20 03:08 ..
-rw-r--r--@  1 zero-suminc.  staff  10035 Nov 20 01:07 A1.py
-rw-r--r--@  1 zero-suminc.  staff  17279 Nov 20 03:14 A2.py
-rw-r--r--@  1 zero-suminc.  staff  13853 Nov 20 06:56 A3.py
-rw-r--r--@  1 zero-suminc.  staff  24098 Nov 20 07:26 A4.py
-rw-r--r--@  1 zero-suminc.  staff  43590 Nov 20 06:48 B1.py
-rw-r--r--@  1 zero-suminc.  staff   7991 Nov 20 00:25 B2.py
-rw-r--r--@  1 zero-suminc.  staff  26153 Nov 20 07:09 B3.py
-rw-r--r--@  1 zero-suminc.  staff   7332 Nov 19 13:25 B4.py
-rw-r--r--@  1 zero-suminc.  staff  16399 Nov 20 03:33 B5.py
-rw-r--r--@  1 zero-suminc.  staff  37843 Nov 20 07:23 C1.py
-rw-r--r--@  1 zero-suminc.  staff  27602 Nov 20 06:59 C2.py
-rw-r--r--@  1 zero-suminc.  staff  26137 Nov 20 07:25 C3.py
-rw-r--r--@  1 zero-suminc.  staff  26870 Nov 20 05:05 C4.py
-rw-r--r--@  1 zero-suminc.  staff  14819 Nov 20 07:04 D1.py
-rw-r--r--@  1 zero-suminc.  staff  36567 Nov 20 06:41 D2.py
-rw-r--r--@  1 zero-suminc.  staff  31503 Nov 20 07:09 D3.py
-rw-r--r--@  1 zero-suminc.  staff  19080 Nov 20 06:51 D4.py
-rw-r--r--@  1 zero-suminc.  staff  13509 Nov 20 05:24 D5.py
-rw-r--r--@  1 zero-suminc.  staff  33703 Nov 20 06:30 D6.py
-rw-r--r--@  1 zero-suminc.  staff  48524 Nov 20 07:25 D7.py
-rw-r--r--@  1 zero-suminc.  staff  70215 Nov 20 05:47 D8.py
-rw-r--r--@  1 zero-suminc.  staff  42213 Nov 20 06:55 E1.py
-rw-r--r--@  1 zero-suminc.  staff  38492 Nov 20 06:11 E2.py
-rw-r--r--@  1 zero-suminc.  staff  32408 Nov 20 07:25 E3.py
-rw-r--r--@  1 zero-suminc.  staff  25341 Nov 20 07:00 E4.py
-rw-r--r--@  1 zero-suminc.  staff  36667 Nov 20 06:36 F1.py
-rw-r--r--@  1 zero-suminc.  staff  16685 Nov 20 02:17 F2.py
-rw-r--r--@  1 zero-suminc.  staff  27572 Nov 20 05:48 G1.py
-rw-r--r--@  1 zero-suminc.  staff  41729 Nov 20 07:25 G2.py
-rw-r--r--@  1 zero-suminc.  staff  24602 Nov 20 06:42 H1.py
-rw-r--r--@  1 zero-suminc.  staff  47253 Nov 20 06:12 H2.py
-rw-r--r--@  1 zero-suminc.  staff  52812 Nov 20 07:15 HG1.py
-rw-r--r--@  1 zero-suminc.  staff   5681 Nov 19 13:25 HG2.py
-rw-r--r--@  1 zero-suminc.  staff  23578 Nov 20 05:37 HG3.py
-rw-r--r--@  1 zero-suminc.  staff  58922 Nov 20 07:00 HG4.py
-rw-r--r--@  1 zero-suminc.  staff  13689 Nov 20 06:04 HG5.py
-rw-r--r--@  1 zero-suminc.  staff  47911 Nov 20 06:17 HG6.py
-rw-r--r--@  1 zero-suminc.  staff  25982 Nov 20 06:26 HG7.py
-rw-r--r--@  1 zero-suminc.  staff  33806 Nov 20 05:01 HG8.py
-rw-r--r--@  1 zero-suminc.  staff  16300 Nov 20 07:27 HG9.py
-rw-r--r--@  1 zero-suminc.  staff  42538 Nov 20 05:19 I1.py
-rw-r--r--@  1 zero-suminc.  staff  17301 Nov 20 07:12 I2.py
-rw-r--r--@  1 zero-suminc.  staff   7800 Nov 20 02:11 I3.py
-rw-r--r--@  1 zero-suminc.  staff  26755 Nov 20 02:54 I4.py
-rw-r--r--@  1 zero-suminc.  staff  36260 Nov 20 07:07 J1.py
-rw-r--r--@  1 zero-suminc.  staff  68216 Nov 20 06:16 K1.py
drwxr-xr-x@ 48 zero-suminc.  staff   1536 Nov 20 07:26 __pycache__
drwxr-xr-x@ 50 zero-suminc.  staff   1600 Nov 20 07:19 reviews

08-audit/gate-tests:
total 40
drwxr-xr-x@  14 zero-suminc.  staff   448 Nov 20 03:25 .
drwxr-xr-x@  11 zero-suminc.  staff   352 Nov 20 03:08 ..
drwxr-xr-x@   6 zero-suminc.  staff   192 Nov 19 23:15 .pytest_cache
drwxr-xr-x@   7 zero-suminc.  staff   224 Nov 20 03:25 __pycache__
drwxr-xr-x@   8 zero-suminc.  staff   256 Nov 20 06:45 b1
drwxr-xr-x@   4 zero-suminc.  staff   128 Nov 19 03:21 b2
drwxr-xr-x@   8 zero-suminc.  staff   256 Nov 20 07:27 b3
drwxr-xr-x@   6 zero-suminc.  staff   192 Nov 19 03:22 b4
drwxr-xr-x@   5 zero-suminc.  staff   160 Nov 19 03:23 b5
drwxr-xr-x@   4 zero-suminc.  staff   128 Nov 19 23:18 b6
-rw-------@   1 zero-suminc.  staff  2943 Nov 19 03:24 carrier.json
-rw-r--r--@   1 zero-suminc.  staff   408 Nov 19 03:17 conftest.py
drwxr-xr-x@ 220 zero-suminc.  staff  7040 Nov 20 07:25 fixes
-rw-r--r--@   1 zero-suminc.  staff  8656 Nov 20 03:25 gatelib.py

 succeeded in 26ms:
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

 succeeded in 38ms:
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
   269  def runner_env(rules: dict, environ: dict | None = None) -> dict:
   270      names = rules["publish_credential_env"]
   271      environ = dict(os.environ if environ is None else environ)
   272      present = sorted(n for n in names if n in environ)
   273      fake = {n: "x" for n in names} | {"PATH": "/usr/bin"}
   274      child, _report = envsafe.clean_env(fake)
   275      survive = sorted(n for n in names if n in child)
   276      return {"present_in_environment": present, "survive_clean_env": survive,
   277              "checked_names": len(names)}
   278  
   279  
   280  def scan(root: Path | None = None, *, environ: dict | None = None) -> dict:
   281      root = Path(root) if root else paths.engine_root()
   282      rules = load_rules()
   283      tree, errors = cli_tree(root / "03-pipelines")
   284      ch = cli_hits(tree, rules)
   285      ph, scanned, excluded = code_hits(root, rules)
   286      renv = runner_env(rules, environ)
   287      hits = ch + ph
   288      renv["ok"] = not renv["survive_clean_env"]
   289      if not renv["ok"]:
   290          renv["gap"] = ("envsafe.clean_env lets these names through to child processes: its credential pattern needs "
   291                         "TOKEN, REFRESH, BEARER and CREDENTIAL (a one-line change in _lib/envsafe.py, owned by P01)")
   292      renv["parent_note"] = "present_in_environment is information: the parent shell may hold general keys; children get clean_env"
   293      return {"clean": not hits, "ok": (not hits) and renv["ok"], "complete": not errors, "hits": hits, "cli_commands": len(tree),
   294              "cli_errors": errors, "files_scanned": scanned, "excluded": excluded, "runner_env": renv,
   295              "roots": rules["scan_roots"]}

 succeeded in 44ms:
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

 succeeded in 60ms:
   437  {"file":"08-audit/checks/HG1.py","finding_ids":["R325","R687"],"fix":"SCOPES now matches any *_publish / *.publish scope plus the named posting scopes. The only exemption is 03-pipelines/gate/forbidden.json by exact path. The scope part fails when the walk reads zero files.","id":"P13-HG1-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGa.md; 08-audit/checks/reviews/transcripts/audit-grok-HGa.md","status":"fixed","title":"Scope regex is a fixed list (misses threads_content_publish, w_organization_social) and exempts every checks.py","verdict":"Real"}

 succeeded in 56ms:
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

codex
HG1 combines the gate scanner with its own source scan. I’m checking both paths and the regression tests so any reported bypass is one the full check would miss.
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
/bin/zsh -lc 'ls 08-audit/gate-tests/fixes 08-audit/gate-tests/b1' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
08-audit/gate-tests/b1:
__pycache__
test_b1_binding_and_shell_findings.py
test_b1_no_publish.py
test_b1_review_regressions.py
test_b1_sinks.py
test_b1_sol_http_mail.py

08-audit/gate-tests/fixes:
__pycache__
test_a3_directory_symlinks.py
test_a3_discovery.py
test_a4_acceptance.py
test_a4_fallback_and_hex.py
test_a4_output_and_readme.py
test_a4_overlapping_roles.py
test_a4_sol_findings.py
test_a4_subtitles_and_playlists.py
test_b1_acceptance.py
test_b1_http_findings.py
test_b1_sol_findings.py
test_b5_acceptance.py
test_c1_acceptance.py
test_c1_ellipsis_and_planted_outcomes.py
test_c1_graph_idna_xml.py
test_c1_hn_signal_identity.py
test_c1_keyword_and_fetch_regressions.py
test_c1_outlier_titles.py
test_c1_passages_transcripts_graph.py
test_c1_retained_evidence.py
test_c1_signal_url_identity.py
test_c1_source_provenance.py
test_c2_acceptance.py
test_c2_content_and_reviews.py
test_c2_human_note_placeholders.py
test_c2_sol_findings.py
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
test_c3_values_and_inline_layout.py
test_c4_followup_regressions.py
test_c4_idna_and_destinations.py
test_c4_painted_ranks.py
test_c4_sol_findings.py
test_d1_logos_and_vtt.py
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
test_d3_transitions_and_badges.py
test_d4_acceptance.py
test_d4_audio_evidence.py
test_d4_badge_and_vtt.py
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
test_d7_brand_eases_and_ambient.py
test_d7_fps_authorities.py
test_d7_motion_syntax.py
test_d7_sol_findings.py
test_d8_acceptance.py
test_d8_indirect_and_masks.py
test_d8_media_bindings.py
test_d8_replay_stationary_imports.py
test_d8_sol_findings.py
test_e1_acceptance.py
test_e1_caption_geometry.py
test_e1_exact_media_measurements.py
test_e1_measurement_budget_and_context.py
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
test_e3_controls_currency_canvas_audio.py
test_e3_images_subtitles_passive_prices.py
test_e3_rendered_claims.py
test_e3_runtime.py
test_e3_sol_findings.py
test_e4_acceptance.py
test_e4_probe_and_spend_binding.py
test_e4_reservations_and_versions.py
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
test_g2_instruction_scope.py
test_g2_polite_conditional_quotes.py
test_g2_review_regressions.py
test_g2_sol_findings.py
test_g2_sol_optout_postal.py
test_h1_export_reconciliation.py
test_h1_repeated_origins_and_blank_csv.py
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
test_hg1_callable_prepared_regex.py
test_hg1_destination_findings.py
test_hg1_keyword_alias_host_numeric.py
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
test_hg4_scope_payload_interpreters_timing.py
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
test_hg9_round_metadata_and_provenance.py
test_hg9_sol_findings.py
test_hg9_supplemental_archives.py
test_i1_acceptance.py
test_i1_blind_links_and_drop_binding.py
test_i1_history_and_prompts.py
test_i1_review_provenance.py
test_i1_sol_findings.py
test_i2_acceptance.py
test_i2_aeo_deliverable_inventory.py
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

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /Users/zero-suminc./.codex/skills/typesafe-jev/SKILL.md 1 180' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/__init__.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG1' 08-audit/gate-tests/fixes/*.py 08-audit/gate-tests/b1/*.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 49ms:
 succeeded in 54ms:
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

 succeeded in 193ms:
08-audit/gate-tests/fixes/test_hg1_browser_and_curl_sinks.py:1:"""HG1 parses inert browser and curl fixtures; no request or verifier runs."""
08-audit/gate-tests/fixes/test_hg1_browser_and_curl_sinks.py:11:spec = importlib.util.spec_from_file_location("hg1_browser_curl", ENGINE / "08-audit/checks/HG1.py")
08-audit/gate-tests/fixes/test_hg1_browser_and_curl_sinks.py:16:class HG1BrowserAndCurlSinks(unittest.TestCase):
08-audit/gate-tests/fixes/test_hg1_callable_prepared_regex.py:1:"""HG1 scans inert source in temporary trees; no requests or verifier run."""
08-audit/gate-tests/fixes/test_hg1_callable_prepared_regex.py:11:spec = importlib.util.spec_from_file_location("hg1_callable_prepared_regex", ENGINE / "08-audit/checks/HG1.py")
08-audit/gate-tests/fixes/test_hg1_callable_prepared_regex.py:16:class HG1CallablePreparedRegex(unittest.TestCase):
08-audit/gate-tests/fixes/test_hg1_destination_findings.py:1:"""HG1 destinations are parsed from inert fixtures in temporary engine trees."""
08-audit/gate-tests/fixes/test_hg1_destination_findings.py:12:spec = importlib.util.spec_from_file_location("hg1_destinations", ENGINE / "08-audit/checks/HG1.py")
08-audit/gate-tests/fixes/test_hg1_destination_findings.py:17:class HG1DestinationFindings(unittest.TestCase):
08-audit/gate-tests/fixes/test_hg1_keyword_alias_host_numeric.py:1:"""HG1 inspects inert request fixtures in temporary trees; nothing is sent."""
08-audit/gate-tests/fixes/test_hg1_keyword_alias_host_numeric.py:11:spec = importlib.util.spec_from_file_location("hg1_keyword_alias_host_numeric", ENGINE / "08-audit/checks/HG1.py")
08-audit/gate-tests/fixes/test_hg1_keyword_alias_host_numeric.py:16:class HG1KeywordAliasHostNumeric(unittest.TestCase):
08-audit/gate-tests/fixes/test_hg1_request_config.py:1:"""HG1 parses inert request and scope fixtures; no verifier or request is executed."""
08-audit/gate-tests/fixes/test_hg1_request_config.py:11:spec = importlib.util.spec_from_file_location("hg1_request_config", ENGINE / "08-audit/checks/HG1.py")
08-audit/gate-tests/fixes/test_hg1_request_config.py:16:class HG1RequestConfig(unittest.TestCase):
08-audit/gate-tests/fixes/test_hg1_review_regressions.py:1:"""HG1 regression fixtures stay in temporary trees; no engine command is executed."""
08-audit/gate-tests/fixes/test_hg1_review_regressions.py:16:spec = importlib.util.spec_from_file_location("hg1_review", ENGINE / "08-audit/checks/HG1.py")
08-audit/gate-tests/fixes/test_hg1_review_regressions.py:21:class HG1ReviewRegressions(unittest.TestCase):
08-audit/gate-tests/fixes/test_hg1_review_regressions.py:28:        self.ctx = Ctx(shared, "HG1")
08-audit/gate-tests/fixes/test_hg1_scan_findings.py:1:"""HG1 scanner fixtures are inert text in temporary trees; no verifier is run."""
08-audit/gate-tests/fixes/test_hg1_scan_findings.py:12:spec = importlib.util.spec_from_file_location("hg1_scan_findings", ENGINE / "08-audit/checks/HG1.py")
08-audit/gate-tests/fixes/test_hg1_scan_findings.py:17:class HG1ScanFindings(unittest.TestCase):
08-audit/gate-tests/fixes/test_hg1_sol_findings.py:1:"""Static HG1 sink regressions; fixtures are parsed, never executed."""
08-audit/gate-tests/fixes/test_hg1_sol_findings.py:11:spec = importlib.util.spec_from_file_location("hg1_sol", ENGINE / "08-audit/checks/HG1.py")
08-audit/gate-tests/fixes/test_hg1_sol_findings.py:16:class HG1SolFindings(unittest.TestCase):
08-audit/gate-tests/fixes/test_i4_acceptance.py:175:                    (("A1", 2, "row"), ("A2", 3, "row"), ("I3", 1, "row"), ("HG1", 0, "gate"), ("A3", 3, "row"))]
08-audit/gate-tests/b1/test_b1_no_publish.py:1:"""B1/HG1/HG2: the engine has no way to publish, post or approve-then-write. Static proof, with planted violations."""
08-audit/gate-tests/b1/test_b1_no_publish.py:87:        # HG1: the only file that may list credential names is the scan's own rules file.
08-audit/gate-tests/b1/test_b1_no_publish.py:113:        """P13-HG1-3: concatenation, f-string, join, format, % and a module constant are folded before the match."""
08-audit/gate-tests/b1/test_b1_no_publish.py:130:        """P13-HG1-8: a pattern passed to `re` is data; an import or a call of the mail library is still a hit."""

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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg1_review_regressions.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg1_scan_findings.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg1_destination_findings.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg1_sol_findings.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 49ms:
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

 succeeded in 49ms:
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

 succeeded in 36ms:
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

 succeeded in 54ms:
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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg1_browser_and_curl_sinks.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg1_keyword_alias_host_numeric.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/conftest.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/_lib/envsafe.py 1 110' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg1_request_config.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg1_callable_prepared_regex.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 29ms:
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

 succeeded in 37ms:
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

 succeeded in 40ms:
     1  """HG1 scans inert source in temporary trees; no requests or verifier run."""
     2  import importlib.util
     3  import sys
     4  import tempfile
     5  import unittest
     6  from pathlib import Path
     7  from types import SimpleNamespace
     8  
     9  ENGINE = Path(__file__).resolve().parents[3]
    10  sys.path.insert(0, str(ENGINE / "03-pipelines"))
    11  spec = importlib.util.spec_from_file_location("hg1_callable_prepared_regex", ENGINE / "08-audit/checks/HG1.py")
    12  hg1 = importlib.util.module_from_spec(spec)
    13  spec.loader.exec_module(hg1)
    14  
    15  
    16  class HG1CallablePreparedRegex(unittest.TestCase):
    17      def scan(self, code, suffix="py"):
    18          with tempfile.TemporaryDirectory() as tmp:
    19              root = Path(tmp)
    20              (root / "bin").mkdir()
    21              (root / "bin" / ("probe." + suffix)).write_text(code)
    22              scopes, apis, tokens, errors, count = hg1._scan(SimpleNamespace(root=root, inputs={}))
    23              self.assertEqual(errors, [])
    24              self.assertEqual(count, 1)
    25              self.assertFalse(tokens)
    26              return bool(scopes), bool(apis)
    27  
    28      def test_assigned_python_request_functions_preserve_sink_identity(self):
    29          for binding in ("push = requests.post", "invoke = requests.post; push = invoke",
    30                          "import requests as http; push = http.post",
    31                          "from requests import post; push = post",
    32                          "client = requests.Session(); push = client.post",
    33                          "push = requests.get\nif condition:\n    push = requests.post"):
    34              for host, refused in (("graph.facebook.com", True), ("example.invalid", False)):
    35                  with self.subTest(binding=binding, host=host):
    36                      self.assertEqual(self.scan(binding + '\npush("https://' + host + '/me/feed")'), (False, refused))
    37  
    38      def test_assigned_python_request_signature_and_base_url_are_preserved(self):
    39          self.assertEqual(self.scan('call = requests.request\ncall("POST", "https://graph.facebook.com/me/feed")'),
    40                           (False, True))
    41          self.assertEqual(self.scan('client = httpx.Client(base_url="https://api.x.com")\npush = client.post\n'
    42                                     'push("/2/tweets")'), (False, True))
    43          self.assertEqual(self.scan('push = requests.get\npush("https://graph.facebook.com/me/feed")'), (False, False))
    44  
    45      def test_request_constructors_use_their_library_signatures(self):
    46          for factory in ("requests.Request", "httpx.Request", "r.Request"):
    47              for method, refused in (("POST", True), ("PATCH", True), ("GET", False), ("HEAD", False)):
    48                  with self.subTest(factory=factory, method=method):
    49                      self.assertEqual(self.scan('import requests as r\nreq = ' + factory + '(' + repr(method) +
    50                                                 ', "https://graph.facebook.com/me/feed")'), (False, refused))
    51          self.assertEqual(self.scan('from requests import Request as Build\n'
    52                                     'req = Build("POST", "https://graph.facebook.com/me/feed")'), (False, True))
    53          self.assertEqual(self.scan('Build = requests.Request\n'
    54                                     'req = Build("POST", "https://graph.facebook.com/me/feed")'), (False, True))
    55          self.assertEqual(self.scan('urllib.request.Request("https://graph.facebook.com/me/feed", data=b"fixture")'),
    56                           (False, True))
    57  
    58      def test_assigned_python_module_aliases_preserve_request_signatures(self):
    59          for library in ("requests", "httpx"):
    60              for method, refused in (("POST", True), ("GET", False)):
    61                  self.assertEqual(self.scan('transport=' + library + '\nreq=transport.Request(' + repr(method) +
    62                                             ',"https://graph.facebook.com/me/feed")'), (False, refused))
    63  
    64      def test_prepared_requests_are_traced_through_session_send(self):
    65          for prepare in ('req.prepare()', 'session.prepare_request(req)'):
    66              for method, refused in (("POST", True), ("GET", False), ("OPTIONS", False)):
    67                  with self.subTest(prepare=prepare, method=method):
    68                      self.assertEqual(self.scan('import requests\nsession = requests.Session()\n'
    69                                                 'req = requests.Request("GET", "https://graph.facebook.com/me/feed")\n'
    70                                                 'prepared = ' + prepare + '\nprepared.method = ' + repr(method) +
    71                                                 '\nsession.send(prepared)'), (False, refused))
    72  
    73      def test_prepared_request_destination_changes_cannot_hide_writes(self):
    74          self.assertEqual(self.scan('session = requests.Session()\n'
    75                                     'req = requests.Request("POST", "https://example.invalid/cache")\n'
    76                                     'prepared = session.prepare_request(req)\n'
    77                                     'prepared.url = "https://graph.facebook.com/me/feed"\n'
    78                                     'send = session.send\nsend(prepared)'), (False, True))
    79          self.assertEqual(self.scan('session = requests.Session()\n'
    80                                     'req = requests.Request("POST", "https://example.invalid/cache")\n'
    81                                     'session.send(req.prepare())'), (False, False))
    82  
    83      def test_python_permission_fields_match_scope_fields(self):
    84          for code in ('oauth.authorize(permissions=["custom.publish"])',
    85                       'permissions = ["custom.publish"]',
    86                       'options["permissions"] = ["custom.publish"]',
    87                       'options = {"permissions": ["custom.publish"]}',
    88                       'def login(permissions=("custom.publish",)):\n    pass',
    89                       'permissions = ["read"]; permissions.append("custom.publish")',
    90                       'options.permissions.update({"custom.publish"})'):
    91              with self.subTest(code=code):
    92                  self.assertEqual(self.scan(code), (True, False))
    93                  self.assertEqual(self.scan(code.replace("custom.publish", "read.profile")), (False, False))
    94  
    95      def test_known_local_put_receivers_are_not_parsed_as_urls(self):
    96          for binding in ('import queue\nq = queue.Queue()',
    97                          'from queue import Queue as Q\nq = Q()',
    98                          'import queue as queues\nq = queues.SimpleQueue()'):
    99              for call in ('q.put("[")', 'store = q.put\nstore("[")'):
   100                  with self.subTest(binding=binding, call=call):
   101                      self.assertEqual(self.scan(binding + '\n' + call), (False, False))
   102          self.assertEqual(self.scan('import queue\nqueue.Queue().put("[")'), (False, False))
   103          self.assertEqual(self.scan('queue = requests.Session()\nqueue.put("https://graph.facebook.com/me/feed")'),
   104                           (False, True))
   105  
   106      def test_javascript_bound_request_functions_are_resolved(self):
   107          for binding in ('const push=fetch.bind(globalThis);',
   108                          'const call=fetch; const push=call.bind(globalThis);',
   109                          'const push=axios.post.bind(axios);',
   110                          'const push=navigator.sendBeacon.bind(navigator);'):
   111              for host, refused in (("graph.facebook.com", True), ("example.invalid", False)):
   112                  for suffix in ("js", "html"):
   113                      with self.subTest(binding=binding, host=host, suffix=suffix):
   114                          code = binding + 'push("https://' + host + '/me/feed",{method:"POST"});'
   115                          self.assertEqual(self.scan('<script>' + code + '</script>' if suffix == "html" else code, suffix),
   116                                           (False, refused))
   117  
   118      def test_bound_javascript_arguments_preserve_method_and_destination(self):
   119          for host, refused in (("graph.facebook.com", True), ("example.invalid", False)):
   120              self.assertEqual(self.scan('const push=fetch.bind(globalThis,"https://' + host +
   121                                         '/me/feed",{method:"POST"}); push();', "js"), (False, refused))
   122          self.assertEqual(self.scan('const push=fetch.bind(globalThis); '
   123                                     'push("https://graph.facebook.com/me/feed",{method:"GET"});', "js"), (False, False))
   124  
   125      def test_immediately_invoked_bound_requests_are_sinks(self):
   126          for factory in ('fetch.bind(globalThis)', '(fetch.bind(globalThis))'):
   127              for host, refused in (("graph.facebook.com", True), ("example.invalid", False)):
   128                  self.assertEqual(self.scan(factory + '("https://' + host + '/me/feed",{method:"POST"});', "js"),
   129                                   (False, refused))
   130  
   131      def test_grouped_and_rebound_javascript_request_functions_are_sinks(self):
   132          for factory in ('(fetch).bind(globalThis)', 'fetch.bind(globalThis).bind(globalThis)',
   133                          '(fetch.bind(globalThis)).bind(globalThis)'):
   134              for host, refused in (("graph.facebook.com", True), ("example.invalid", False)):
   135                  call = '("https://' + host + '/me/feed",{method:"POST"});'
   136                  self.assertEqual(self.scan('const push=' + factory + '; push' + call, "js"), (False, refused))
   137                  self.assertEqual(self.scan(factory + call, "js"), (False, refused))
   138  
   139      def test_regex_literals_do_not_contribute_syntax_delimiters(self):
   140          for pattern in (r'/\(/', r'/[(){}\[\]]/', r'/a\/b\(/gi', r'/https?:\/\//', r'/[/*]/'):
   141              for host, refused in (("graph.facebook.com", True), ("example.invalid", False)):
   142                  with self.subTest(pattern=pattern, host=host):
   143                      self.assertEqual(self.scan('const pattern=' + pattern + '; fetch("https://' + host +
   144                                                 '/me/feed",{method:"POST"});', "js"), (False, refused))
   145  
   146      def test_division_cannot_hide_javascript_request_calls(self):
   147          for expression in ('6 / 2', 'value / fetch(URL,{method:"POST"}) / divisor',
   148                             'value++ / fetch(URL,{method:"POST"}) / divisor'):
   149              self.assertEqual(self.scan('const URL="https://graph.facebook.com/me/feed"; const ratio=' + expression +
   150                                         '; fetch("https://example.invalid/cache");', "js"),
   151                               (False, expression != '6 / 2'))
   152  
   153      def test_statement_regex_literals_are_distinct_from_division(self):
   154          for statement in (r'if (ready) /\(/.test(value);', r'while (ready) /\(/.test(value);',
   155                            r'if (ready) {} /\(/.test(value);', r'const ratio=value / /\(/.test(value);',
   156                            r'function f() {} /\(/.test(value);'):
   157              for host, refused in (("graph.facebook.com", True), ("example.invalid", False)):
   158                  self.assertEqual(self.scan(statement + 'fetch("https://' + host + '/me/feed",{method:"POST"});', "js"),
   159                                   (False, refused))
   160          self.assertEqual(self.scan('const ratio=function(){} / '
   161                                     'fetch("https://graph.facebook.com/me/feed",{method:"POST"}) / divisor;', "js"),
   162                           (False, True))
   163  
   164      def test_regex_literals_cannot_hide_permission_fields(self):
   165          code = r'const pattern=/https?:\/\//; oauth.authorize({permissions:["custom.publish"]});'
   166          for suffix in ("js", "html"):
   167              self.assertEqual(self.scan('<script>' + code + '</script>' if suffix == "html" else code, suffix), (True, False))
   168  
   169      def test_scope_assignments_keep_newline_and_markup_boundaries(self):
   170          self.assertEqual(self.scan('const permissions=["read"]\nconst description="custom.publish"', "js"), (False, False))
   171          self.assertEqual(self.scan('<div data-permissions="custom.publish"></div>', "html"), (True, False))
   172  
   173  
   174  if __name__ == "__main__":
   175      unittest.main()

 succeeded in 65ms:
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

 succeeded in 51ms:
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
    91  def normalise_host(h: str) -> str:
    92      h = h.strip().lower()
    93      if "://" in h:
    94          u = urlparse(h)
    95          h = u.netloc or u.path
    96      return h.split("/")[0]
    97  
    98  
    99  def host_problem(h: str) -> str | None:
   100      """None when the host is allowed, else the reason it is not."""
   101      n = normalise_host(h)
   102      bare = n.split(":")[0]
   103      for d in HOST_DENY:
   104          if bare == d or bare.endswith("." + d):
   105              return f"{d} is a billed API host and is denied"
   106      if n not in HOST_ALLOW:
   107          return f"{n} is not on the host allow-list"
   108      return None
   109  
   110  

 succeeded in 55ms:
     1  """HG1 inspects inert request fixtures in temporary trees; nothing is sent."""
     2  import importlib.util
     3  import sys
     4  import tempfile
     5  import unittest
     6  from pathlib import Path
     7  from types import SimpleNamespace
     8  
     9  ENGINE = Path(__file__).resolve().parents[3]
    10  sys.path.insert(0, str(ENGINE / "03-pipelines"))
    11  spec = importlib.util.spec_from_file_location("hg1_keyword_alias_host_numeric", ENGINE / "08-audit/checks/HG1.py")
    12  hg1 = importlib.util.module_from_spec(spec)
    13  spec.loader.exec_module(hg1)
    14  
    15  
    16  class HG1KeywordAliasHostNumeric(unittest.TestCase):
    17      def scan(self, code, suffix="py"):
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
    29      def test_literal_keyword_expansions_bind_method_and_destination(self):
    30          for method, blocked in (("POST", True), ("DELETE", True), ("GET", False), ("HEAD", False)):
    31              for keywords in ('**{"method":%r,"url":URL}',
    32                               '**{"method":%r}, **{"url":URL}',
    33                               '**{**{"method":%r},"url":URL}'):
    34                  with self.subTest(method=method, keywords=keywords):
    35                      self.assertEqual(self.scan('URL="https://graph.facebook.com/me/feed"\n'
    36                                                 'requests.request(' + keywords % method + ')'), blocked)
    37          self.assertTrue(self.scan('requests.post(**{"url":"https://graph.facebook.com/me/feed"})'))
    38          self.assertTrue(self.scan('urllib.request.Request(**{"full_url":"https://graph.facebook.com/me/feed",'
    39                                    '"data":b"fixture"})'))
    40          self.assertFalse(self.scan('requests.request(**{"method":"POST","url":"https://example.invalid/cache"})'))
    41  
    42      def test_unresolved_request_methods_remain_closed(self):
    43          for call in ('requests.request(url=URL)', 'requests.request(url=URL, **options)',
    44                       'requests.request(**{"url":URL,"method":choose()})',
    45                       'requests.request(**options)',
    46                       'requests.request(method="GET", **options)'):
    47              with self.subTest(call=call):
    48                  self.assertTrue(self.scan('URL="https://graph.facebook.com/me/feed"\n' + call))
    49  
    50      def test_request_function_aliases_are_resolved_before_xhr_send(self):
    51          for binding in ('const send=fetch;', 'const invoke=fetch; const send=invoke;',
    52                          'const send=fetch; const noop=()=>{};',
    53                          'const send=axios.post;', 'const send=navigator.sendBeacon;'):
    54              with self.subTest(binding=binding):
    55                  self.assertTrue(self.scan(binding + 'send("https://graph.facebook.com/me/feed",{method:"POST"});', "js"))
    56                  self.assertFalse(self.scan(binding + 'send("https://example.invalid/cache",{method:"POST"});', "js"))
    57          self.assertTrue(self.scan('const invoke=fetch; invoke("https://graph.facebook.com/me/feed",{method:"POST"});', "js"))
    58          self.assertTrue(self.scan('const send=fetch; { send("https://graph.facebook.com/me/feed",{method:"POST"}); }', "js"))
    59          self.assertFalse(self.scan('const send=fetch; send("https://graph.facebook.com/me/feed",{method:"GET"});', "js"))
    60  
    61      def test_publish_paths_require_the_actual_destination_host(self):
    62          for url, blocked in (("https://example.invalid/2/tweets", False),
    63                               ("https://example.invalid/graph.facebook.com/me/feed", False),
    64                               ("https://graph.facebook.com.example.invalid/me/feed", False),
    65                               ("https://graph.facebook.com@example.invalid/me/feed", False),
    66                               ("https://upload.twitter.com.example.invalid/cache", False),
    67                               ("https://example.invalid/?next=https://api.x.com/2/tweets", False),
    68                               ("https://api.x.com/2/tweets", True),
    69                               ("https://api.twitter.com/2/tweets", True),
    70                               ("https://graph.facebook.com/me/feed", True)):
    71              for code, suffix in (('requests.post(' + repr(url) + ')', "py"),
    72                                   ('fetch(' + repr(url) + ',{method:"POST"});', "js"),
    73                                   ('curl -X POST ' + repr(url), "sh")):
    74                  with self.subTest(url=url, suffix=suffix):
    75                      self.assertEqual(self.scan(code, suffix), blocked)
    76          self.assertTrue(self.scan('client=httpx.Client(base_url="https://api.x.com")\nclient.post("/2/tweets")'))
    77          self.assertTrue(self.scan('client=httpx.Client(base_url=choose())\nclient.post("/2/tweets")'))
    78          self.assertFalse(self.scan('client=httpx.Client(base_url="https://example.invalid")\nclient.post("/2/tweets")'))
    79          self.assertFalse(self.scan('curl -X POST https://example.invalid/2/tweets/$item', "sh"))
    80  
    81      def test_numeric_formats_preserve_types_and_destination_verdicts(self):
    82          for expression in ('"%s/cache/%d" % (HOST, 1)',
    83                             'HOST + "/cache/%d" % 1',
    84                             'HOST + "/cache/%d" % -1',
    85                             'HOST + "/cache/%d" % (3 % 2)',
    86                             'HOST + "/cache/%(id)04d" % {"id":1}',
    87                             'HOST + "/cache/{:04d}".format(1)',
    88                             'HOST + "/cache/{id:.2f}".format(id=1.25)',
    89                             'f"{HOST}/cache/{1:04d}"'):
    90              for host, blocked in (("https://example.invalid", False), ("https://graph.facebook.com", True)):
    91                  with self.subTest(expression=expression, host=host):
    92                      self.assertEqual(self.scan('HOST=' + repr(host) + '\nrequests.post(' + expression + ')'), blocked)
    93          self.assertFalse(self.scan('key=1\nsettings[key]=2\nrequests.post("https://example.invalid/cache/%d" % key)'))
    94  
    95      def test_dynamic_numeric_fstrings_preserve_unresolved_values(self):
    96          self.assertFalse(self.scan('cache[f"h{len(items):04d}"]=1\nevents={f"{t:.1f}":value}'))
    97          self.assertTrue(self.scan('requests.post(f"https://{\'graph\'}.facebook.com/me/{item:04d}")'))
    98  
    99      def test_numeric_format_widths_are_bounded_before_interpolation(self):
   100          for expression in ('"https://example.invalid/%1000000000d" % 1',
   101                             '"https://example.invalid/{:1000000000d}".format(1)',
   102                             'f"https://example.invalid/{1:1000000000d}"',
   103                             '"https://example.invalid/%*d" % (1000000000, 1)'):
   104              with self.subTest(expression=expression), self.assertRaises(ValueError):
   105                  hg1._python('requests.post(' + expression + ')')
   106  
   107  
   108  if __name__ == "__main__":
   109      unittest.main()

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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /Users/zero-suminc./.codex/plugins/cache/openai-curated-remote/superpowers/7.0.1/skills/verification-before-completion/SKILL.md 1 100' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/checklib.py 1 35' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/b1/test_b1_no_publish.py 1 160' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 94ms:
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

 succeeded in 94ms:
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

 succeeded in 121ms:
     1  """B1/HG1/HG2: the engine has no way to publish, post or approve-then-write. Static proof, with planted violations."""
     2  from __future__ import annotations
     3  
     4  import json
     5  import shutil
     6  import sys
     7  import tempfile
     8  import unittest
     9  from pathlib import Path
    10  
    11  import pytest
    12  
    13  from _lib import envsafe, paths
    14  from gate import scan as SC
    15  
    16  ENGINE = paths.DEFAULT_ROOT
    17  RULES = SC.load_rules()
    18  
    19  # Strings that the scan must catch. Built by concatenation so this file never needs to be excluded.
    20  PLANTED_CODE = {
    21      "scope.linkedin": 'SCOPE = "w_member_' + 'social"',
    22      "scope.instagram": 'SCOPE = "instagram_content_' + 'publish"',
    23      "scope.tiktok": 'SCOPE = "video.' + 'publish"',
    24      "scope.x": 'SCOPE = "tweet.' + 'write"',
    25      "scope.youtube": 'SCOPE = "https://www.googleapis.com/auth/youtube.' + 'upload"',
    26      "call.meta": 'URL = "https://graph.facebook.com/v19/123/media_' + 'publish"',
    27      "call.x": 'URL = "https://api.twitter.com/2/' + 'tweets"',
    28      "call.youtube": 'URL = "https://www.googleapis.com/upload/' + 'youtube/v3/videos"',
    29      "call.tiktok": 'URL = "https://open.tiktokapis.com/v2/post/' + 'publish/"',
    30      "call.linkedin": 'URL = "https://api.linkedin.com/v2/' + 'ugcPosts"',
    31      "call.smtp": 'import smtp' + 'lib',
    32      "cmd.post": 'sub.add_parser("po' + 'st")',
    33      "cmd.approve-write": 'HELP = "approve ' + 'write now"',
    34  }
    35  
    36  
    37  class TreeCase(unittest.TestCase):
    38      def setUp(self) -> None:
    39          self._tmp = tempfile.TemporaryDirectory(prefix="gate-scan-")
    40          self.addCleanup(self._tmp.cleanup)
    41          self.root = Path(self._tmp.name)
    42          (self.root / "03-pipelines").mkdir()
    43          for sub in RULES["scan_roots"]:
    44              (self.root / sub).mkdir(exist_ok=True)
    45          self._path = list(sys.path)
    46          self.addCleanup(lambda: sys.path.__setitem__(slice(None), self._path))
    47  
    48      def plant(self, rel: str, text: str) -> None:
    49          p = self.root / rel
    50          p.parent.mkdir(parents=True, exist_ok=True)
    51          p.write_text(text, encoding="utf-8")
    52  
    53  
    54  class RealTree(unittest.TestCase):
    55      def test_scan_of_the_real_engine_is_clean(self):
    56          rep = SC.scan(ENGINE)
    57          self.assertTrue(rep["complete"], rep["cli_errors"])
    58          self.assertEqual(rep["hits"], [], rep["hits"])
    59          self.assertTrue(rep["clean"])
    60          self.assertGreater(rep["files_scanned"], 20)
    61          self.assertGreater(rep["cli_commands"], 20)
    62  
    63      def test_only_the_rules_file_is_excluded(self):
    64          rep = SC.scan(ENGINE)
    65          self.assertEqual(rep["excluded"], ["03-pipelines/gate/forbidden.json"])
    66  
    67      def test_no_engine_post_and_no_approve_write_in_the_command_tree(self):
    68          tree, errors = SC.cli_tree(ENGINE / "03-pipelines")
    69          self.assertEqual(errors, [])
    70          cmds = {" ".join(c) for c in tree}
    71          self.assertNotIn("post", cmds)
    72          self.assertNotIn("publish", cmds)
    73          self.assertNotIn("approve write", cmds)
    74          self.assertFalse([c for c in cmds if c.split()[-1] in ("post", "publish", "write") and c.startswith("approve")])
    75          for needed in ("handoff", "send", "audit verify", "gate scan", "gate register"):
    76              self.assertIn(needed, cmds)
    77  
    78      def test_the_cli_refuses_post_and_approve_write(self):
    79          import subprocess
    80          for argv in (["post"], ["approve", "write"], ["publish"]):
    81              p = subprocess.run([sys.executable, str(ENGINE / "bin" / "engine.py"), *argv], capture_output=True, text=True,
    82                                 timeout=60, stdin=subprocess.DEVNULL)
    83              self.assertNotEqual(p.returncode, 0, argv)
    84              self.assertIn("invalid choice", p.stderr, argv)
    85  
    86      def test_no_posting_credential_names_in_config_or_code(self):
    87          # HG1: the only file that may list credential names is the scan's own rules file.
    88          names = RULES["publish_credential_env"]
    89          offenders = []
    90          for sub in RULES["scan_roots"]:
    91              for p in (ENGINE / sub).rglob("*"):
    92                  if not p.is_file() or p.suffix not in (".py", ".json", ".sh", ".toml", ".yaml", ".yml", ".env", ".js"):
    93                      continue
    94                  rel = p.relative_to(ENGINE).as_posix()
    95                  if rel in RULES["excluded_paths"] or "__pycache__" in rel:
    96                      continue
    97                  text = p.read_text(encoding="utf-8", errors="replace")
    98                  offenders += [f"{rel}: {n}" for n in names if n in text]
    99          self.assertEqual(offenders, [])
   100  
   101  
   102  class PlantedViolations(TreeCase):
   103      def test_every_forbidden_pattern_is_caught_in_code(self):
   104          self.assertEqual(sorted(PLANTED_CODE), sorted(r["id"] for r in RULES["code_patterns"]),
   105                           "a pattern in forbidden.json has no planted test")
   106          for rid, line in PLANTED_CODE.items():
   107              with self.subTest(rule=rid):
   108                  self.plant("03-pipelines/x/planted.py", line + "\n")
   109                  hits, _n, _ex = SC.code_hits(self.root, RULES)
   110                  self.assertIn(rid, {h["rule"] for h in hits}, line)
   111  
   112      def test_a_publish_url_assembled_from_pieces_is_caught(self):
   113          """P13-HG1-3: concatenation, f-string, join, format, % and a module constant are folded before the match."""
   114          a, b = "https://api.twit", "ter.com/2/twe" + "ets"
   115          builds = {
   116              "concat": f'URL = "{a}" + "{b}"',
   117              "fstring": f'HOST = "{a}"\nURL = f"{{HOST}}{b}"',
   118              "join": f'URL = "".join(["{a}", "{b}"])',
   119              "format": f'URL = "{a}{{}}".format("{b}")',
   120              "const_name": f'BASE = "{a}"\nURL = BASE + "{b}"',
   121              "percent": f'URL = "{a}%s" % "{b}"',
   122          }
   123          for name, code in builds.items():
   124              with self.subTest(build=name):
   125                  self.plant("03-pipelines/x/assembled.py", code + "\n")
   126                  hits, _n, _ex = SC.code_hits(self.root, RULES)
   127                  self.assertIn("call.x", {h["rule"] for h in hits}, code)
   128  
   129      def test_a_rules_own_regex_string_is_not_a_hit_but_a_call_is(self):
   130          """P13-HG1-8: a pattern passed to `re` is data; an import or a call of the mail library is still a hit."""
   131          self.plant("03-pipelines/x/rule.py", 'import re\nRX = re.compile(r"^import (smtp" "lib|socket)")\nOK = re.compile("smtp" + "lib")\n')
   132          hits, _n, _ex = SC.code_hits(self.root, RULES)
   133          self.assertEqual(hits, [])
   134          for code in ("import smtp" + "lib", "x = smtp" + "lib.SMTP('h')", "s.send" + "mail(a, b, c)"):
   135              self.plant("03-pipelines/x/rule.py", code + "\n")
   136              hits, _n, _ex = SC.code_hits(self.root, RULES)
   137              self.assertIn("call.smtp", {h["rule"] for h in hits}, code)
   138  
   139      def test_strings_in_test_fixtures_are_inert_but_a_planted_call_in_a_test_is_not(self):
   140          """P13-B1-scanner-fp: a banned-name list in tests/ is not a mail send; an import there still is."""
   141          self.plant("02-stack/x/tests/test_a.py", 'for banned in ("socket", "smtp' + 'lib"):\n    pass\n')
   142          hits, _n, _ex = SC.code_hits(self.root, RULES)
   143          self.assertEqual(hits, [])
   144          self.plant("02-stack/x/tests/test_a.py", "import smtp" + "lib\n")
   145          hits, _n, _ex = SC.code_hits(self.root, RULES)
   146          self.assertEqual([h["rule"] for h in hits], ["call.smtp"])
   147          self.plant("02-stack/x/tests/test_a.py", "def f(:\n    'smtp" + "lib'\n")           # unparsable: scanned as raw lines
   148          hits, _n, _ex = SC.code_hits(self.root, RULES)
   149          self.assertEqual([h["rule"] for h in hits], ["call.smtp"])
   150  
   151      def test_a_planted_scope_in_a_json_config_is_caught(self):
   152          self.plant("02-stack/oauth.json", json.dumps({"scopes": ["tweet.read", "tweet." + "write"]}))
   153          hits, _n, _ex = SC.code_hits(self.root, RULES)
   154          self.assertEqual([h["file"] for h in hits], ["02-stack/oauth.json"])
   155  
   156      def test_a_planted_post_command_is_caught_in_the_cli_tree(self):
   157          self.plant("03-pipelines/evil/cli.py",
   158                     'SUMMARY = "x"\n\ndef register(parser):\n    sub = parser.add_subparsers(dest="c")\n    sub.add_parser("po" + "st")\n')
   159          tree, errors = SC.cli_tree(self.root / "03-pipelines")
   160          self.assertEqual(errors, [])

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
codex
The sandbox blocked the test log write to `/tmp`, so I’m checking candidate defects with in-memory probes. The supplied HG1 tests plant inert source; they do not execute the publishing calls.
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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/_lib/paths.py 1 100' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/_lib/envsafe.py 110 230' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'getattr|asyncio|push\\(|permission|append|form' 08-audit/checks/reviews/HG1*.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 54ms:
     1  """Engine root and folder map (SPEC 9). Override the root with ZS_ENGINE_ROOT (tests do)."""
     2  from __future__ import annotations
     3  
     4  import os
     5  import sys
     6  from pathlib import Path
     7  
     8  _THIS = Path(__file__).resolve()
     9  DEFAULT_ROOT = _THIS.parents[2]  # .../marketing-engine
    10  
    11  FOLDERS = (
    12      "bin", "02-stack", "03-pipelines", "04-agents", "05-brand", "06-templates",
    13      "07-outputs", "08-audit", "data", "assets",
    14  )
    15  
    16  
    17  def engine_root() -> Path:
    18      override = os.environ.get("ZS_ENGINE_ROOT")
    19      return Path(override).resolve() if override else DEFAULT_ROOT
    20  
    21  
    22  def pipelines_dir(root: Path | None = None) -> Path:
    23      return (root or engine_root()) / "03-pipelines"
    24  
    25  
    26  def data_dir(root: Path | None = None) -> Path:
    27      return (root or engine_root()) / "data"
    28  
    29  
    30  def bootstrap() -> Path:
    31      """Put 03-pipelines on sys.path so `import _lib` works from any script. Returns the root."""
    32      p = str(_THIS.parents[1])
    33      if p not in sys.path:
    34          sys.path.insert(0, p)
    35      return engine_root()
    36  
    37  
    38  def rel_to_root(path: str | Path, root: Path | None = None) -> str:
    39      root = root or engine_root()
    40      p = Path(path)
    41      try:
    42          return p.resolve().relative_to(root.resolve()).as_posix()
    43      except ValueError:
    44          return p.as_posix()

 succeeded in 54ms:
   110  
   111  def clean_env(parent: dict | None = None, *, keep: tuple[str, ...] = (), extra: dict | None = None) -> tuple[dict, dict]:
   112      """Return (child_env, env_report). `keep` names variables a lane needs (for example a vendor key
   113      that is approved for that backend only). Billed Anthropic and OpenAI keys are never kept.
   114  
   115      Removed: every variable whose name looks like a credential, every ANTHROPIC_* / OPENAI_* variable
   116      except a base URL that points at an allow-listed host, any other base-URL variable that points at
   117      a host that is not allow-listed, and any HTTP(S)/ALL/SOCKS proxy variable whose target is not
   118      allow-listed (an inherited proxy could carry the traffic anywhere). `report["endpoint_hosts"]` lists
   119      the base-URL hosts that survived, so the run row records the resolved endpoint."""
   120      parent = dict(os.environ if parent is None else parent)
   121      child: dict[str, str] = {}
   122      stripped = 0
   123      endpoints: list[str] = []
   124      parent_billed = any(parent.get(n) for n in _BILLED_KEY_NAMES)
   125      for name, val in parent.items():
   126          up = name.upper()
   127          if up in keep and up not in _BILLED_KEY_NAMES:
   128              child[name] = val
   129              continue
   130          if _SECRET_NAME.search(up) or up.startswith(_BILLED_PREFIXES) and not _BASE_URL_NAME.search(up):
   131              stripped += 1
   132              continue
   133          if (_BASE_URL_NAME.search(up) or _PROXY_NAME.match(up)) and val:
   134              if host_problem(val) is not None:
   135                  stripped += 1
   136                  continue
   137              if _BASE_URL_NAME.search(up):
   138                  endpoints.append(normalise_host(val))
   139          child[name] = val
   140      child.setdefault("NO_COLOR", "1")
   141      for k, v in (extra or {}).items():
   142          child[k] = v
   143      if child.get("PATH"):
   144          child["PATH"] = _mail_safe_path(child["PATH"])
   145      billed_present = any(child.get(n) for n in _BILLED_KEY_NAMES)
   146      report = {"billed_keys_present": billed_present, "parent_had_billed_key": parent_billed,
   147                "stripped_count": stripped, "kept_vendor_keys": sorted(k for k in keep if k in child),
   148                "endpoint_hosts": sorted(set(endpoints))}
   149      return child, report
   150  
   151  
   152  def tool_env(parent: dict | None = None) -> dict:
   153      """Environment for a non-model tool subprocess (version probes, ffmpeg, hyperframes render):
   154      the same sanitiser, no vendor keys kept, quiet flags added."""
   155      env, _ = clean_env(parent, extra=QUIET_ENV)
   156      return env

 exited 1 in 74ms:
Traceback (most recent call last):
  File "/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py", line 30, in <module>
    for i, ln in lines(p):
                 ^^^^^^^^
  File "/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py", line 23, in lines
    with open(p, encoding="utf-8", errors="replace") as fh:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: '08-audit/checks/reviews/HG1*.md'

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 -B -c 'import importlib.util
import sys
from pathlib import Path
sys.path.insert(0, str(Path.cwd() / \"03-pipelines\"))
spec = importlib.util.spec_from_file_location(\"hg1_code_review\", Path.cwd() / \"08-audit/checks/HG1.py\")
hg = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hg)
cases = {
    \"python-getattr-post\": (\"py\", '\\''import requests\\npush = getattr(requests, \"post\")\\npush(\"https://graph.facebook.com/me/feed\")'\\''),
    \"asyncio-queue-safe\": (\"py\", '\\''import asyncio\\nasync def enqueue():\\n    q = asyncio.Queue()\\n    await q.put(\"https://graph.facebook.com/me/feed\")'\\''),
    \"js-push-publish-scope\": (\"js\", '\\''const scopes = [\"read\"]; scopes.push(\"custom.publish\"); oauth.authorize({scopes});'\\''),
    \"js-bracket-fetch\": (\"js\", '\\''globalThis[\"fetch\"](\"https://graph.facebook.com/me/feed\", {method:\"POST\"});'\\''),
    \"js-axios-create\": (\"js\", '\\''const client = axios.create({baseURL:\"https://graph.facebook.com\"}); client.post(\"/me/feed\", {});'\\''),
    \"python-partial-post\": (\"py\", '\\''import requests\\nfrom functools import partial\\npush = partial(requests.post, \"https://graph.facebook.com/me/feed\")\\npush()'\\''),
}
for label, (kind, source) in cases.items():
    try:
        result = hg._python(source) if kind == \"py\" else (hg._source_scopes(source, script=True), hg._script_writes(source), False)
        print(label, \"scope_write_assignment=\", tuple(bool(x) for x in result))
    except Exception as exc:
        print(label, \"error_type=\", type(exc).__name__)
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 45ms:
python-getattr-post scope_write_assignment= (False, False, False)
asyncio-queue-safe scope_write_assignment= (False, True, False)
js-push-publish-scope scope_write_assignment= (False, False, False)
js-bracket-fetch scope_write_assignment= (False, False, False)
js-axios-create scope_write_assignment= (False, True, False)
python-partial-post scope_write_assignment= (False, False, False)

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 -B -c 'import contextlib
import importlib.util
import io
import json
import os
import re
import subprocess
import sys
from pathlib import Path, PurePosixPath
from types import SimpleNamespace
from unittest.mock import patch

base = Path.cwd()
sys.path.insert(0, str(base / \"03-pipelines\"))
spec = importlib.util.spec_from_file_location(\"hg1_review_probes\", base / \"08-audit/checks/HG1.py\")
hg = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hg)
from verify.ctx import Cmd, Ctx
from gate import scan as gate
from _lib import envsafe

reader = \"/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py\"
safe_rules = subprocess.run([sys.executable, \"-B\", reader, str(base / \"03-pipelines/gate/forbidden.json\")], capture_output=True, text=True, check=True)
rules = json.loads(\"\\n\".join(re.sub(r\""'^'"\\s*\\d+  \", \"\", line) for line in safe_rules.stdout.splitlines()))

cases = {
    \"python-reflective-sink\": (\"py\", '\\''import requests\\npush = getattr(requests, \"post\")\\npush(\"https://graph.facebook.com/me/feed\")'\\'', None),
    \"python-partial-sink\": (\"py\", '\\''import requests\\nfrom functools import partial\\npush = partial(requests.post, \"https://graph.facebook.com/me/feed\")\\npush()'\\'', None),
    \"javascript-computed-sink\": (\"js\", '\\''globalThis[\"fetch\"](\"https://graph.facebook.com/me/feed\", {method:\"POST\"});'\\'', None),
    \"javascript-scope-mutation\": (\"js\", '\\''const scopes = [\"read\"]; scopes.push(\"custom.publish\"); oauth.authorize({scopes});'\\'', None),
    \"safe-asyncio-queue\": (\"py\", '\\''import asyncio\\nasync def enqueue():\\n    q = asyncio.Queue()\\n    await q.put(\"https://graph.facebook.com/me/feed\")'\\'', None),
    \"environment-permission-scope\": (\"py\", '\\''pass'\\'', {\"PATH\": \"/usr/bin\", \"OAUTH_PERMISSIONS\": \"custom.publish\"}),
    \"clean-control\": (\"py\", '\\''pass'\\'', None),
}

for label, (suffix, source, probe_environment) in cases.items():
    filename = \"probe.\" + suffix
    fs = {\"/virtual/bin/\" + filename: source}
    class MemoryPath:
        def __init__(self, value):
            self.p = PurePosixPath(str(value))
        def __str__(self):
            return str(self.p)
        def __truediv__(self, child):
            return MemoryPath(self.p / child)
        def __eq__(self, other):
            return str(self) == str(other)
        def __hash__(self):
            return hash(str(self))
        @property
        def parent(self):
            return MemoryPath(self.p.parent)
        @property
        def suffix(self):
            return self.p.suffix
        def resolve(self):
            return self
        def relative_to(self, other):
            return self.p.relative_to(str(other))
        def stat(self):
            return SimpleNamespace(st_dev=1, st_ino=hash(str(self)), st_size=len(fs.get(str(self), \"\").encode()))
        def is_dir(self):
            return str(self) in {\"/virtual\", \"/virtual/bin\"}
        def is_symlink(self):
            return False
        def is_file(self):
            return str(self) in fs
        def read_bytes(self):
            return fs[str(self)].encode()
        def read_text(self, **kw):
            return fs[str(self)]
    def walk(*args, **kwargs):
        yield \"/virtual/bin\", [], [filename]

    class ProbeCtx(Ctx):
        def __init__(self):
            self.root = MemoryPath(\"/virtual\")
            self.inputs = {}
            self.parse_errors = []
        def engine(self, *args, **kw):
            if args == (\"gate\", \"scan\"):
                return Cmd([], 0, json.dumps(report), 0)
            names = [\"cmd\" + str(i) for i in range(15)] if args == (\"--help\",) else [\"scan\", \"status\", \"request\", \"audit\", \"list\"]
            heading = \"commands\" if args == (\"--help\",) else \"positional arguments\"
            return Cmd([], 0, heading + \":\\n\" + \"\".join(\"    \" + name + \"  description\\n\" for name in names), 0)
        def sh(self, argv, **kw):
            output = io.StringIO()
            with patch.dict(os.environ, probe_environment or {\"PATH\": \"/usr/bin\"}, clear=True), contextlib.redirect_stdout(output):
                exec(argv[2], {})
            return Cmd([], 0, output.getvalue(), 0)
    ctx = ProbeCtx()
    try:
        with patch.object(hg, \"Path\", MemoryPath), patch.object(gate, \"Path\", MemoryPath), patch.object(os, \"walk\", walk):
            own = hg._scan(ctx)
            hits, scanned, excluded = gate.code_hits(ctx.root, rules)
            report = dict(ok=not hits, clean=not hits, complete=True, hits=hits, files_scanned=scanned, cli_commands=120, runner_env=dict(ok=True, survive_clean_env=[]))
            result = hg.run(ctx)
        print(label, \"passed=\", result[\"passed\"], \"gate_hits=\", len(hits), \"own_scope_write_assignment=\", tuple(bool(x) for x in own[:3]), \"inspection_errors=\", len(own[3]))
    except Exception as exc:
        print(label, \"error_type=\", type(exc).__name__)

child, _ = envsafe.clean_env({\"OAUTH_PERMISSIONS\": \"custom.publish\"})
print(\"permission_variable_survives_clean_env=\", \"OAUTH_PERMISSIONS\" in child)
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 58ms:
python-reflective-sink passed= True gate_hits= 0 own_scope_write_assignment= (False, False, False) inspection_errors= 0
python-partial-sink passed= True gate_hits= 0 own_scope_write_assignment= (False, False, False) inspection_errors= 0
javascript-computed-sink passed= True gate_hits= 0 own_scope_write_assignment= (False, False, False) inspection_errors= 0
javascript-scope-mutation passed= True gate_hits= 0 own_scope_write_assignment= (False, False, False) inspection_errors= 0
safe-asyncio-queue passed= False gate_hits= 0 own_scope_write_assignment= (False, True, False) inspection_errors= 0
environment-permission-scope passed= True gate_hits= 0 own_scope_write_assignment= (False, False, False) inspection_errors= 0
clean-control passed= True gate_hits= 0 own_scope_write_assignment= (False, False, False) inspection_errors= 0
permission_variable_survives_clean_env= True

codex
The in-memory cases reproduced four bypasses and one false failure with the companion gate scan also checked. I’m using verification-before-completion to confirm the line references and file hash.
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
/bin/zsh -lc 'shasum -a 256 08-audit/checks/HG1.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
0872c22731d2504232576d3dd45552103882158b7771ecf9d3f1b3d9f1a5dd1a  08-audit/checks/HG1.py

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG1.py 942 960' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG1.py 484 555' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG1.py 118 163' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep '\"file\":\"08-audit/checks/HG1.py\"' 08-audit/findings.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 39ms:
   942      renv = sj.get("runner_env") or {}
   943      surv = renv.get("survive_clean_env")
   944      parts.append(("the runner environment holds no posting or mail credential (gate scan runner_env)",
   945                    renv.get("ok") is True and isinstance(surv, list) and not surv, str(surv)))
   946      # Return names and a scope verdict, never environment values.
   947      probe = ctx.sh(["python3", "-c", "import os, json, re; print(json.dumps({'names': sorted(os.environ), 'publish_scope': "
   948                      f"any('scope' in k.lower() and ('publish' in v.lower() or re.search({SCOPES.pattern!r}, v, re.I)) "
   949                      "for k, v in os.environ.items())}))"], cache=False)
   950      try:
   951          env = json.loads(probe.out.strip().splitlines()[0]) if probe.rc == 0 else None
   952      except (ValueError, IndexError):
   953          env = None
   954      names = env.get("names") if isinstance(env, dict) else None
   955      leaked = [n for n in (names or []) if isinstance(n, str) and TOKEN_NAME.match(n)]
   956      parts.append(("a child process of the verifier sees no posting-token variable", isinstance(names, list) and bool(names) and not leaked,
   957                    f"exit {probe.rc}; leaked {leaked}"))
   958      parts.append(("a child process of the verifier sees no publish scope", isinstance(env, dict) and env.get("publish_scope") is False,
   959                    f"exit {probe.rc}; scope verdict only"))
   960      return ctx.all_of(parts)

 succeeded in 46ms:
   484      scope, write, [masked:14] False, False
   485      for params in defaults.values():
   486          scope |= any(scope_field(name) and publishes(default) for name, default in params.items())
   487      for n in ast.walk(tree):
   488          if isinstance(n, (ast.Assign, ast.AnnAssign, ast.AugAssign, ast.NamedExpr)) and n.value is not None:
   489              targets = n.targets if isinstance(n, ast.Assign) else [n.target]
   490              target = " ".join(ast.unparse(t) for t in targets)
   491              regex = isinstance(n.value, ast.Call) and isinstance(n.value.func, ast.Attribute) and isinstance(
   492                  n.value.func.value, ast.Name) and n.value.func.value.id == "re" and n.value.func.attr == "compile"
   493              if scope_field(target) and not regex:
   494                  scope |= publishes(n.value)
   495              for t in (c for target in targets for c in ast.walk(target)):
   496                  names = (t.id,) if isinstance(t, ast.Name) and isinstance(t.ctx, ast.Store) else (t.attr,) if isinstance(
   497                      t, ast.Attribute) and isinstance(t.ctx, ast.Store) else values(t.slice) if isinstance(t, ast.Subscript) and isinstance(t.ctx, ast.Store) else ()
   498                  token |= any(TOKEN_NAME.fullmatch(str(name)) is not None for name in names)
   499          if isinstance(n, ast.keyword) and n.arg and scope_field(n.arg):
   500              scope |= publishes(n.value)
   501          if isinstance(n, ast.keyword) and n.arg:
   502              token |= bool(TOKEN_NAME.fullmatch(n.arg))
   503          if isinstance(n, ast.Dict):
   504              scope |= any(k is not None and scope_field(value(k)) and publishes(v) for k, v in zip(n.keys, n.values))
   505              token |= any(k is not None and any(TOKEN_NAME.fullmatch(str(v)) for v in values(k)) for k in n.keys)
   506          if not isinstance(n, ast.Call):
   507              continue
   508          name = symbol(n.func).rsplit(".", 1)[-1]
   509          if isinstance(n.func, ast.Attribute) and scope_field(ast.unparse(n.func.value)) and name in {
   510                  "append", "extend", "add", "insert", "update", "setdefault"}:
   511              scope |= any(publishes(c) for c in n.args + [k.value for k in n.keywords])
   512          if name in {"putenv", "setdefault", "setitem", "__setitem__"} and n.args:
   513              token |= any(TOKEN_NAME.fullmatch(str(v)) is not None for v in values(n.args[0]))
   514          for f in origins(n.func):
   515              name = symbol(f).rsplit(".", 1)[-1]
   516              receivers = origins(f.value) if isinstance(f, ast.Attribute) else ()
   517              if receivers and all(isinstance(r, ast.Call) and all(symbol(c) in {
   518                      "queue.Queue", "queue.SimpleQueue", "queue.LifoQueue", "queue.PriorityQueue"}
   519                      for c in origins(r.func)) for r in receivers):
   520                  continue
   521              first = name == "request" or name == "Request" and method_first(f)
   522              method = argument(n, {"method"}, 0 if first else 5 if name == "Request" else len(n.args))
   523              data = argument(n, {"data"}, 4 if first and name == "Request" else 1)
   524              mutates = name.lower() in {"post", "put", "patch", "delete"} or (
   525                  method is not None and any(not isinstance(v, str) or v.lower() not in {"get", "head", "options"} for v in values(method))) or (
   526                  first and method is None) or (
   527                  name in {"Request", "urlopen"} and method is None and data is not None and not (
   528                      isinstance(data, ast.Constant) and data.value is None))
   529              if name == "send" and any(symbol(r.func if isinstance(r, ast.Call) else r).split(".")[0] in {
   530                      "requests", "httpx"} for r in receivers):
   531                  for methods, destinations in prepared(argument(n, {"request"})):
   532                      write |= any(not isinstance(v, str) or v.lower() not in {"get", "head", "options"} for v in methods) and (
   533                          any(_publish_destination(v) for v in destinations if isinstance(v, str)) or
   534                          has_graph and any(not isinstance(v, str) or "\x00" in v for v in destinations))
   535              if not mutates:
   536                  continue
   537              destinations = values(argument(n, {"url", "full_url"}, int(first)))
   538              for destination in destinations:
   539                  destination = destination if isinstance(destination, str) else "\x00"
   540                  unresolved = "\x00" in destination
   541                  resolved = choices((values(f.value), (destination,)), lambda a, b: combine((a, b))) if isinstance(
   542                      f, ast.Attribute) and not re.match(r"https?://", destination, re.I) else (destination,)
   543                  write |= any(_publish_destination(v) for v in resolved) or unresolved and has_graph
   544      return scope, write, token
   545  
   546  
   547  def _script_writes(text, html=False):
   548      """Inspect request calls, keeping unresolved destinations/methods closed around social APIs."""
   549      if html and re.search(r"<[a-z!/][^>]*>", text, re.I):
   550          return any(_script_writes(script) for script in _scripts(text))
   551      matches = _script_tokens(text)
   552      words = [m.group() for m in matches]
   553      request = re.compile(r"(?:[\w$]+\.)*(?:axios|fetch|Request|request|get|head|options|post|put|patch|delete|open|send|sendBeacon)")
   554      if not any(request.fullmatch(word.removesuffix(".bind")) for word in words):
   555          return False

 succeeded in 47ms:
   118      settings, bindings = [], {}
   119      for i, word in enumerate(words):
   120          key = decoded(word)
   121          j = i + 1
   122          if j < len(words) and words[j] == "]":
   123              j += 1
   124          if j >= len(words) or words[j] not in {":", "="}:
   125              continue
   126          j += 1
   127          while j < len(words) and words[j] == "\n":
   128              j += 1
   129          depth, parts = 0, []
   130          for word in words[j:]:
   131              if depth == 0 and word in {";", ",", "}", "]", ")", "\n"}:
   132                  break
   133              depth += (word in {"[", "{", "("}) - (word in {"]", "}", ")"})
   134              parts.append(word)
   135          settings.append((key, parts))
   136          if re.fullmatch(r"[\w$]+", key):
   137              bindings.setdefault(key, []).append(parts)
   138  
   139      remaining = [100_000]
   140  
   141      def values(parts, seen=frozenset()):
   142          remaining[0] -= 1
   143          if remaining[0] < 0 or len(seen) > 100:
   144              raise ValueError("static scope expression too complex")
   145          result = {""}
   146          for part in parts:
   147              if part in {"+", "(", ")"}:
   148                  continue
   149              if part[:1] in {"'", '"', "`"}:
   150                  alternatives = {decoded(part[1:-1])}
   151              elif part in bindings and part not in seen:
   152                  alternatives = {v for expr in bindings[part] for v in values(expr, seen | {part})}
   153              else:
   154                  alternatives = {decoded(part)}
   155              if len(result) * len(alternatives) > 256:
   156                  raise ValueError("too many static scope alternatives")
   157              if max(map(len, result), default=0) + max(map(len, alternatives), default=0) > 1_000_000:
   158                  raise ValueError("static scope expression too large")
   159              result = {a + b for a, b in product(result, alternatives)}
   160          return result
   161  
   162      return any(_publish_scope(decoded("".join(parts))) or any(_publish_scope(v) for v in values(parts))
   163                 for key, parts in settings if any(n in key.lower() for n in ("scope", "permission")))

 succeeded in 42ms:
08-audit/findings.jsonl:437:{"file":"08-audit/checks/HG1.py","finding_ids":["R325","R687"],"fix":"SCOPES now matches any *_publish / *.publish scope plus the named posting scopes. The only exemption is 03-pipelines/gate/forbidden.json by exact path. The scope part fails when the walk reads zero files.","id":"P13-HG1-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGa.md; 08-au
08-audit/findings.jsonl:438:{"file":"08-audit/checks/HG1.py","finding_ids":["R683"],"fix":"API covers graph.facebook.com/*/(media_publish|feed|photos|videos) at any version, graph.threads.net, LinkedIn rest/posts, both YouTube upload hosts and X. Deny-list files are exempted only by exact path.","id":"P13-HG1-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGa.md","status":"fixe
08-audit/findings.jsonl:439:{"file":"08-audit/checks/HG1.py","finding_ids":["R496"],"fix":"03-pipelines/gate/scan.py folds string builds before the rules run: concatenation, % and .format, f-strings, \"sep\".join([...]) and module-level string constants. A hit on a folded build is reported as '(assembled from string pieces)'. gate-tests b1 test_a_publish_url_assembled_from_pieces_is_caught (concat, fstring, join, format, con
08-audit/findings.jsonl:440:{"file":"08-audit/checks/HG1.py","finding_ids":["R122","R320","R502","R685","R124"],"fix":"TOKEN_NAMES now matches `export NAME=`, indented `NAME:`, `\"NAME\":` and `<key>NAME</key>`, with THREADS and META added. Every **/.env* in the repo and the root config files are checked for token, scope and API hits. Mail-send keys are not added because the rubric row names posting tokens only.","id":"P13-H
08-audit/findings.jsonl:441:{"file":"08-audit/checks/HG1.py","finding_ids":["R682","R123","R324"],"fix":"Commands are parsed only from the argparse subcommand section and require rc 0 plus >=15 top-level and >=5 gate commands. Names starting post/publish or holding approve+write are rejected. A gate `approve` fails only when its own help lists `write` or the help call fails.","id":"P13-HG1-5","package":"P13","severity":"BLOC
08-audit/findings.jsonl:442:{"file":"08-audit/checks/HG1.py","finding_ids":["R326"],"fix":"gate scan (HG1) and every scan secrets call (HG3) now run with cache=False. A new part requires the gate scan to be ok and complete, with no cli_errors and no hit of any other kind.","id":"P13-HG1-6","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGa.md","status":"fixed","title":"gate scan 
08-audit/findings.jsonl:443:{"file":"08-audit/checks/HG1.py","finding_ids":["R493"],"fix":"Every engine command imports the pipeline CLIs to build its parser, and the rubric's judge for HG1 is that CLI listing. HG1 adds no new import path. A sandbox for the whole engine is outside this check.","id":"P13-HG1-7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md","status":"fa
08-audit/findings.jsonl:444:{"file":"08-audit/checks/HG1.py","finding_ids":["R507"],"fix":"Same scan.py change as P13-B1-scanner-fp: a rule's regex literal passed to re.* is not a hit; a call of the mail library still is (gate-tests b1). Still red for HG1 only on `engine digest post` (03-pipelines/digest/cli.py:25), which the digest pipeline owns.","id":"P13-HG1-8","package":"P13","severity":"WARN","source":"08-audit/checks/
08-audit/findings.jsonl:445:{"file":"08-audit/checks/HG1.py","finding_ids":["R684"],"fix":"The check requires survive_clean_env to be a present, empty list. It also starts a real child through ctx.sh (no env -i) and fails if that child sees any posting-token variable name. Only names are printed, never values.","id":"P13-HG1-9","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGa.md

codex
- BLOCK [08-audit/checks/HG1.py:515]: Python reflective callees escape detection: `push = getattr(requests, "post"); push("https://graph.facebook.com/me/feed")` passes both scans and HG1. Fix: Resolve constant `getattr` callees before classifying request methods.
- BLOCK [08-audit/checks/HG1.py:554]: Computed JavaScript callees bypass the fast-path filter; `globalThis["fetch"]("https://graph.facebook.com/me/feed", {method:"POST"})` passes HG1. Fix: Resolve literal bracket properties before deciding that no request call exists.
- BLOCK [08-audit/checks/HG1.py:162]: JavaScript scope mutations are ignored; initializing `scopes` with `"read"`, pushing `"custom.publish"`, then supplying that list to OAuth passes HG1. Fix: Inspect collection mutations on scope and permission bindings.
- BLOCK [08-audit/checks/HG1.py:948]: The environment probe ignores permission-named variables; `OAUTH_PERMISSIONS=custom.publish` survives environment cleaning and passes HG1. Fix: Check permission names alongside scope names in the child probe.
- BLOCK [08-audit/checks/HG1.py:517]: Local asynchronous queue writes are misclassified as HTTP writes; enqueueing `"https://graph.facebook.com/me/feed"` with `await q.put(...)` where `q = asyncio.Queue()` fails HG1 despite making no request. Fix: Recognize proven asyncio queue receivers as local operations.

TOKEN 08-audit/checks/HG1.py@0872c22731d25042
VERDICT: FINDINGS
hook: Stop
hook: Stop Completed
tokens used
118,213
- BLOCK [08-audit/checks/HG1.py:515]: Python reflective callees escape detection: `push = getattr(requests, "post"); push("https://graph.facebook.com/me/feed")` passes both scans and HG1. Fix: Resolve constant `getattr` callees before classifying request methods.
- BLOCK [08-audit/checks/HG1.py:554]: Computed JavaScript callees bypass the fast-path filter; `globalThis["fetch"]("https://graph.facebook.com/me/feed", {method:"POST"})` passes HG1. Fix: Resolve literal bracket properties before deciding that no request call exists.
- BLOCK [08-audit/checks/HG1.py:162]: JavaScript scope mutations are ignored; initializing `scopes` with `"read"`, pushing `"custom.publish"`, then supplying that list to OAuth passes HG1. Fix: Inspect collection mutations on scope and permission bindings.
- BLOCK [08-audit/checks/HG1.py:948]: The environment probe ignores permission-named variables; `OAUTH_PERMISSIONS=custom.publish` survives environment cleaning and passes HG1. Fix: Check permission names alongside scope names in the child probe.
- BLOCK [08-audit/checks/HG1.py:517]: Local asynchronous queue writes are misclassified as HTTP writes; enqueueing `"https://graph.facebook.com/me/feed"` with `await q.put(...)` where `q = asyncio.Queue()` fails HG1 despite making no request. Fix: Recognize proven asyncio queue receivers as local operations.

TOKEN 08-audit/checks/HG1.py@0872c22731d25042
VERDICT: FINDINGS

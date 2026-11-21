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
session id: 01a1f97a-8d2c-7fa1-ba33-55f1094e6b26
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
I’ll read HG1, its rubric, and supporting code through the masking reader, check for duplicates in the findings log, and hash the reviewed file.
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
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG1.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG1|Higgsfield|hero|HUMAN' 01-plan/RUBRIC.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /Users/zero-suminc./.codex/skills/karpathy-guidelines/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG1|HG-1' 08-audit/findings.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'Marketing Engine|marketing-engine|HG1' /Users/zero-suminc./.codex/memories/MEMORY.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'ls -a ..' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /Users/zero-suminc./.codex/skills/typesafe-jev/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'git config --get remote.origin.url' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
git@github.com:ZeroSum-Solutions/zs-agent-business.git

 succeeded in 153ms:
 succeeded in 239ms:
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
    57  def _source_scopes(text, shell=False):
    58      # Keep strings intact so a diagnostic mentioning an assignment is not itself an assignment.
    59      words = [m.group() for m in SETTING.finditer(text) if (not m.group("comment") or shell and m.group().startswith("//"))
    60               and (not m.group().isspace() or m.group() == "\n")]
    61      def decoded(word):
    62          return re.sub(r"\\(?:u([0-9a-fA-F]{4})|x([0-9a-fA-F]{2}))", lambda m: chr(int(m[1] or m[2], 16)), word)
    63  
    64      settings, bindings = [], {}
    65      for i, word in enumerate(words):
    66          key = decoded(word)
    67          j = i + 1
    68          if j < len(words) and words[j] == "]":
    69              j += 1
    70          if j >= len(words) or words[j] not in {":", "="}:
    71              continue
    72          j += 1
    73          while j < len(words) and words[j] == "\n":
    74              j += 1
    75          depth, parts = 0, []
    76          for word in words[j:]:
    77              if depth == 0 and word in {";", ",", "}", "]", ")", "\n"}:
    78                  break
    79              depth += (word in {"[", "{", "("}) - (word in {"]", "}", ")"})
    80              parts.append(word)
    81          settings.append((key, parts))
    82          if re.fullmatch(r"[\w$]+", key):
    83              bindings.setdefault(key, []).append(parts)
    84  
    85      remaining = [100_000]
    86  
    87      def values(parts, seen=frozenset()):
    88          remaining[0] -= 1
    89          if remaining[0] < 0 or len(seen) > 100:
    90              raise ValueError("static scope expression too complex")
    91          result = {""}
    92          for part in parts:
    93              if part in {"+", "(", ")"}:
    94                  continue
    95              if part[:1] in {"'", '"', "`"}:
    96                  alternatives = {decoded(part[1:-1])}
    97              elif part in bindings and part not in seen:
    98                  alternatives = {v for expr in bindings[part] for v in values(expr, seen | {part})}
    99              else:
   100                  alternatives = {decoded(part)}
   101              if len(result) * len(alternatives) > 256:
   102                  raise ValueError("too many static scope alternatives")
   103              if max(map(len, result), default=0) + max(map(len, alternatives), default=0) > 1_000_000:
   104                  raise ValueError("static scope expression too large")
   105              result = {a + b for a, b in product(result, alternatives)}
   106          return result
   107  
   108      return any(_publish_scope(decoded("".join(parts))) or any(_publish_scope(v) for v in values(parts))
   109                 for key, parts in settings if any(n in key.lower() for n in ("scope", "permission")))
   110  
   111  
   112  class _Pairs(list):
   113      """Retain duplicate JSON mapping entries for inspection."""
   114  
   115  
   116  def _assignments(value, in_scope=False, seen=None):
   117      """Inspect decoded mapping keys and scope values, including nested YAML mappings and aliases."""
   118      seen = set() if seen is None else seen
   119      kind = getattr(value, "id", None)
   120      if kind == "scalar":
   121          value = value.value
   122      if isinstance(value, str):
   123          url = re.fullmatch(r"https?://\S+", value, re.I)
   124          return bool(in_scope and _publish_scope(value) or SCOPES.fullmatch(value) or url and SCOPES.search(value)), False
   125      if (not isinstance(value, (dict, list, tuple)) and kind not in {"mapping", "sequence"}) or (id(value), in_scope) in seen:
   126          return False, False
   127      seen.add((id(value), in_scope))
   128      scope, [masked:14] False
   129      if kind == "mapping":
   130          if any(k.id != "scalar" for k, v in value.value):
   131              raise ValueError("complex configuration key")
   132          pairs = ((k.value, v) for k, v in value.value)
   133      elif kind == "sequence":
   134          pairs = (("", v) for v in value.value)
   135      else:
   136          pairs = value.items() if isinstance(value, dict) else value if isinstance(value, _Pairs) else (("", v) for v in value)
   137      for key, child in pairs:
   138          scope |= in_scope and _publish_scope(str(key))
   139          token |= bool(TOKEN_NAME.fullmatch(str(key)))
   140          s, t = _assignments(child, in_scope or any(n in str(key).lower() for n in ("scope", "permission")), seen)
   141          scope, [masked:13] or s, token or t
   142      return scope, token
   143  
   144  
   145  def _config(p, text):
   146      ext = p.suffix.lower()
   147      if ext == ".json":
   148          docs = [json.loads(text, object_pairs_hook=_Pairs)]
   149      elif ext == ".jsonl":
   150          docs = [json.loads(line, object_pairs_hook=_Pairs) for line in text.splitlines() if line.strip()]
   151      elif ext in {".yaml", ".yml"}:
   152          import yaml
   153          # Inspect nodes directly: aliases and duplicate keys cannot hide assignments; tags never execute.
   154          docs = list(yaml.compose_all(text, Loader=yaml.BaseLoader))
   155      elif ext == ".toml":
   156          docs = [tomllib.loads(text)]
   157      elif ext in {".ini", ".cfg", ".conf"}:
   158          parser = configparser.ConfigParser()
   159          parser.read_string(text)
   160          docs = [parser.defaults()] + [dict(parser.items(section)) for section in parser.sections()]
   161      else:
   162          docs = []
   163      scope = _source_scopes(text, shell=True) if not docs else False
   164      [masked:13]
   165      for doc in docs:
   166          s, t = _assignments(doc)
   167          scope, [masked:13] or s, token or t
   168      return scope, token
   169  
   170  
   171  def _python(text):
   172      tree = ast.parse(text)
   173      parents = {child: parent for parent in ast.walk(tree) for child in ast.iter_child_nodes(parent)}
   174      has_graph = bool(GRAPH.search(text) or API.search(text))
   175      aliases = {a.asname or a.name: a.name for n in ast.walk(tree) if isinstance(n, ast.ImportFrom) for a in n.names}
   176  
   177      def owner(node):
   178          while node in parents and not isinstance(node, (ast.Module, ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda, ast.ClassDef)):
   179              if isinstance(parents[node], ast.arguments) and node in parents[node].defaults + parents[node].kw_defaults:
   180                  node = parents[parents[node]]
   181              node = parents[node]
   182          return node
   183  
   184      def guards(node):
   185          result = set()
   186          while node in parents and parents[node] is not owner(node):
   187              parent = parents[node]
   188              for field, children in ast.iter_fields(parent):
   189                  if isinstance(children, list) and node in children and field in {"body", "orelse", "handlers", "finalbody", "cases"}:
   190                      result.add((parent, field))
   191              node = parent
   192          return result
   193  
   194      assignments = [n for n in ast.walk(tree) if isinstance(n, (ast.Assign, ast.AnnAssign, ast.AugAssign, ast.NamedExpr))
   195                     and n.value is not None]
   196      bindings = {}
   197      for n in assignments:
   198          for target in n.targets if isinstance(n, ast.Assign) else [n.target]:
   199              bindings.setdefault((owner(n), ast.unparse(target)), []).append(n)
   200      defaults = {}
   201      for n in ast.walk(tree):
   202          if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda)):
   203              args = n.args.posonlyargs + n.args.args
   204              pairs = list(zip(args[-len(n.args.defaults):], n.args.defaults)) if n.args.defaults else []
   205              pairs += list(zip(n.args.kwonlyargs, n.args.kw_defaults))
   206              defaults[n] = {a.arg: d for a, d in pairs if d is not None}
   207  
   208      def expanded(node, depth=0):
   209          remaining[0] -= 1
   210          if remaining[0] < 0 or depth > 100:
   211              raise ValueError("static keyword expansion too complex")
   212          if not isinstance(node, ast.Dict):
   213              return {None: ast.Constant(value="\x00")}
   214          result = {}
   215          for key, child in zip(node.keys, node.values):
   216              if key is None:
   217                  result.update(expanded(child, depth + 1))
   218              elif isinstance(key, ast.Constant) and isinstance(key.value, str):
   219                  result[key.value] = child
   220              else:
   221                  result[None] = ast.Constant(value="\x00")
   222          return result
   223  
   224      def argument(call, keys, index=0):
   225          keywords = {}
   226          for k in call.keywords:
   227              keywords.update({k.arg: k.value} if k.arg else expanded(k.value))
   228          result = next((v for k, v in keywords.items() if k in keys), call.args[index] if len(call.args) > index else None)
   229          return ast.IfExp(body=result, orelse=keywords[None]) if None in keywords and result is not None else keywords.get(None, result)
   230  
   231      remaining = [100_000]
   232  
   233      def combine(parts):
   234          result = ""
   235          for part in parts:
   236              part = str(part)
   237              if len(result) + len(part) > 1_000_000:
   238                  raise ValueError("static expression too large")
   239              result += part
   240          return result
   241  
   242      def choices(parts, build):
   243          results = set()
   244          for i, args in enumerate(product(*parts)):
   245              if i >= 256:
   246                  raise ValueError("too many static alternatives")
   247              result = build(*args)
   248              if len(str(result)) > 1_000_000:
   249                  raise ValueError("static expression too large")
   250              results.add(result)
   251          return tuple(sorted(results, key=lambda v: (type(v).__name__, str(v))))
   252  
   253      def formatted(template, args, kwargs=None):
   254          if isinstance(template, (int, float)):
   255              return template % args
   256          # Bound widths before calling Python's formatter; source strings are untrusted.
   257          specs = re.findall(r"%(?:\([^)]+\))?[-+ #0]*[\d.*]*(?:[a-zA-Z])", template) if kwargs is None else [
   258              spec for _, field, spec, _ in Formatter().parse(template) if field is not None]
   259          if any(any(c in spec for c in "{}*") or any(int(n) > 10000 for n in re.findall(r"\d+", spec)) for spec in specs):
   260              raise ValueError("static format too large")
   261          items = list(args.values()) if isinstance(args, dict) else list(args) if isinstance(args, tuple) else [args]
   262          if len(template) + len(specs) * max([10000] + [len(str(v)) for v in items + list((kwargs or {}).values())]) > 1_000_000:
   263              raise ValueError("static expression too large")
   264          return template.format(*args, **kwargs) if kwargs is not None else template % args
   265  
   266      def values(node, seen=frozenset()):
   267          if node is None or id(node) in seen:
   268              return ("\x00",)
   269          remaining[0] -= 1
   270          if remaining[0] < 0 or len(seen) > 100:
   271              raise ValueError("static expression too complex")
   272          seen = seen | {id(node)}
   273          if isinstance(node, ast.Constant):
   274              return (node.value,) if isinstance(node.value, (str, int, float)) else ("\x00",)
   275          if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.UAdd, ast.USub)):
   276              return choices((values(node.operand, seen),), lambda v: (+v if isinstance(node.op, ast.UAdd) else -v)
   277                             if isinstance(v, (int, float)) else "\x00")
   278          if isinstance(node, (ast.Name, ast.Attribute, ast.Subscript)):
   279              scope, key = owner(node), ast.unparse(node)
   280              while True:
   281                  bound = bindings.get((scope, key), [])
   282                  parameter = hasattr(scope, "args") and any(a and a.arg == key for a in (
   283                      scope.args.posonlyargs + scope.args.args + scope.args.kwonlyargs + [scope.args.vararg, scope.args.kwarg]))
   284                  if bound or parameter or scope not in parents:
   285                      break
   286                  scope = owner(parents[scope])
   287                  if isinstance(scope, ast.ClassDef):
   288                      scope = owner(parents[scope])
   289              result = values(defaults.get(scope, {}).get(key), seen) if parameter else ("\x00",)
   290              if parameter:
   291                  result = tuple(set(result) | {"\x00"})
   292              local = scope is owner(node)
   293              prior = [n for n in bound if not local or (n.end_lineno, n.end_col_offset) <= (node.lineno, node.col_offset)]
   294              for n in sorted(prior, key=lambda n: (n.lineno, n.col_offset)):
   295                  assigned = values(n.value, seen)
   296                  if isinstance(n, ast.AugAssign):
   297                      assigned = choices((result, assigned), lambda a, b: a + b) if isinstance(n.op, ast.Add) else ("\x00",)
   298                  result = assigned if local and guards(n) <= guards(node) else tuple(set(result) | set(assigned))
   299              return result
   300          if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Add):
   301              return choices((values(node.left, seen), values(node.right, seen)), lambda a, b: a + b)
   302          if isinstance(node, ast.IfExp):
   303              return tuple(set(values(node.body, seen)) | set(values(node.orelse, seen)))
   304          if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Mod):
   305              if isinstance(node.right, ast.Dict):
   306                  keys = [ast.literal_eval(k) for k in node.right.keys]
   307                  return choices([values(node.left, seen)] + [values(v, seen) for v in node.right.values],
   308                                 lambda fmt, *args: formatted(fmt, dict(zip(keys, args))))
   309              args = node.right.elts if isinstance(node.right, ast.Tuple) else [node.right]
   310              return choices([values(node.left, seen)] + [values(a, seen) for a in args],
   311                             lambda fmt, *args: formatted(fmt, args if isinstance(node.right, ast.Tuple) else args[0]))
   312          if isinstance(node, (ast.JoinedStr, ast.List, ast.Tuple, ast.Set)):
   313              return choices([values(c, seen) for c in (node.values if isinstance(node, ast.JoinedStr) else node.elts)],
   314                             lambda *args: combine(args))
   315          if isinstance(node, ast.FormattedValue):
   316              conversion = "!" + chr(node.conversion) if node.conversion != -1 else ""
   317              return choices((values(node.value, seen), values(node.format_spec, seen) if node.format_spec else ("",)),
   318                             lambda v, spec: combine((v, "\x00", spec)) if "\x00" in str(v) or "\x00" in spec else
   319                             formatted("{0" + conversion + ":" + spec + "}", (v,), {}))
   320          if isinstance(node, ast.Call):
   321              base = argument(node, {"base_url"}, len(node.args))
   322              if base is not None:
   323                  return values(base, seen)
   324              name = node.func.attr if isinstance(node.func, ast.Attribute) else aliases.get(node.func.id, node.func.id) if isinstance(node.func, ast.Name) else ""
   325              if name in {"Request", "urlopen"}:
   326                  return values(argument(node, {"url", "full_url"}), seen)
   327              if name in {"HTTPConnection", "HTTPSConnection", "ClientSession"}:
   328                  return values(argument(node, {"host", "base_url"}), seen)
   329              if isinstance(node.func, ast.Attribute) and name == "format":
   330                  if any(k.arg is None for k in node.keywords):
   331                      raise ValueError("unresolved static format keywords")
   332                  return choices([values(node.func.value, seen)] + [values(a, seen) for a in node.args] +
   333                                 [values(k.value, seen) for k in node.keywords],
   334                                 lambda fmt, *args: formatted(fmt, args[:len(node.args)],
   335                                                             dict(zip((k.arg for k in node.keywords), args[len(node.args):]))))
   336              if isinstance(node.func, ast.Attribute) and name == "join" and len(node.args) == 1 and isinstance(node.args[0], (ast.List, ast.Tuple)):
   337                  return choices([values(node.func.value, seen)] + [values(a, seen) for a in node.args[0].elts],
   338                                 lambda sep, *args: combine(part for i, v in enumerate(args) for part in ((sep, v) if i else (v,))))
   339              parts = node.args + [k.value for k in node.keywords]
   340              if isinstance(node.func, ast.Attribute) and (has_graph or name in {"format", "replace", "strip", "lower", "upper"}):
   341                  parts = [node.func.value] + parts
   342              return choices([("\x00",)] + [values(c, seen) for c in parts], lambda *args: combine(args))
   343          return ("\x00",)
   344  
   345      def value(node):
   346          return combine(part for i, v in enumerate(values(node)) for part in (("\n", v) if i else (v,)))
   347  
   348      def publishes(node):
   349          return any("publish" in value(c).lower() for c in ast.walk(node))
   350  
   351      scope, write, [masked:14] False, False
   352      for params in defaults.values():
   353          scope |= any("scope" in name.lower() and publishes(default) for name, default in params.items())
   354      for n in ast.walk(tree):
   355          if isinstance(n, (ast.Assign, ast.AnnAssign, ast.AugAssign, ast.NamedExpr)) and n.value is not None:
   356              targets = n.targets if isinstance(n, ast.Assign) else [n.target]
   357              target = " ".join(ast.unparse(t) for t in targets)
   358              regex = isinstance(n.value, ast.Call) and isinstance(n.value.func, ast.Attribute) and isinstance(
   359                  n.value.func.value, ast.Name) and n.value.func.value.id == "re" and n.value.func.attr == "compile"
   360              if "scope" in target.lower() and not regex:
   361                  scope |= publishes(n.value)
   362              for t in (c for target in targets for c in ast.walk(target)):
   363                  names = (t.id,) if isinstance(t, ast.Name) and isinstance(t.ctx, ast.Store) else (t.attr,) if isinstance(
   364                      t, ast.Attribute) and isinstance(t.ctx, ast.Store) else values(t.slice) if isinstance(t, ast.Subscript) and isinstance(t.ctx, ast.Store) else ()
   365                  token |= any(TOKEN_NAME.fullmatch(str(name)) is not None for name in names)
   366          if isinstance(n, ast.keyword) and n.arg and "scope" in n.arg.lower():
   367              scope |= publishes(n.value)
   368          if isinstance(n, ast.keyword) and n.arg:
   369              token |= bool(TOKEN_NAME.fullmatch(n.arg))
   370          if isinstance(n, ast.Dict):
   371              scope |= any(k is not None and "scope" in value(k).lower() and publishes(v) for k, v in zip(n.keys, n.values))
   372              token |= any(k is not None and any(TOKEN_NAME.fullmatch(str(v)) for v in values(k)) for k in n.keys)
   373          if not isinstance(n, ast.Call):
   374              continue
   375          f = n.func
   376          name = f.attr if isinstance(f, ast.Attribute) else aliases.get(f.id, f.id) if isinstance(f, ast.Name) else ""
   377          if isinstance(f, ast.Attribute) and "scope" in ast.unparse(f.value).lower() and name in {
   378                  "append", "extend", "add", "insert", "update", "setdefault"}:
   379              scope |= any(publishes(c) for c in n.args + [k.value for k in n.keywords])
   380          if name in {"putenv", "setdefault", "setitem", "__setitem__"} and n.args:
   381              token |= any(TOKEN_NAME.fullmatch(str(v)) is not None for v in values(n.args[0]))
   382          method = argument(n, {"method"}, 0 if name == "request" else len(n.args))
   383          data = argument(n, {"data"}, 1)
   384          mutates = name.lower() in {"post", "put", "patch", "delete"} or (
   385              method is not None and any(not isinstance(v, str) or v.lower() not in {"get", "head", "options"} for v in values(method))) or (
   386              name == "request" and method is None) or (
   387              name in {"Request", "urlopen"} and method is None and data is not None and not (
   388                  isinstance(data, ast.Constant) and data.value is None))
   389          if not mutates:
   390              continue
   391          destinations = values(argument(n, {"url", "full_url"}, 1 if name == "request" else 0))
   392          for destination in destinations:
   393              destination = destination if isinstance(destination, str) else "\x00"
   394              unresolved = "\x00" in destination
   395              resolved = choices((values(f.value), (destination,)), lambda a, b: combine((a, b))) if isinstance(
   396                  f, ast.Attribute) and not re.match(r"https?://", destination, re.I) else (destination,)
   397              write |= any(_publish_destination(v) for v in resolved) or unresolved and has_graph
   398      return scope, write, token
   399  
   400  
   401  def _script_writes(text, html=False):
   402      """Inspect request calls, keeping unresolved destinations/methods closed around social APIs."""
   403      if html and re.search(r"<[a-z!/][^>]*>", text, re.I):
   404          scripts = re.findall(r"<script\b[^>]*>([\s\S]*?)</script\s*>", text, re.I)
   405          scripts += [m[1] for m in re.findall(r'''\bon\w+\s*=\s*(["'])(.*?)\1''', text, re.I | re.S)]
   406          return any(_script_writes(script) for script in scripts)
   407      matches = [m for m in SETTING.finditer(text) if not m.group("comment") and not m.group().isspace()]
   408      words = [m.group() for m in matches]
   409      request = re.compile(r"(?:[\w$]+\.)*(?:axios|fetch|Request|request|get|head|options|post|put|patch|delete|open|send|sendBeacon)")
   410      if not any(request.fullmatch(word) for word in words):
   411          return False
   412      pairs, stack, blocks = {}, [], {}
   413      for i, word in enumerate(words):
   414          blocks[i] = tuple(j for j in stack if words[j] == "{")
   415          if word in {"(", "[", "{"}:
   416              stack.append(i)
   417          elif word in {")", "]", "}"}:
   418              if not stack or words[stack[-1]] != {")": "(", "]": "[", "}": "{"}[word]:
   419                  raise ValueError("unbalanced script")
   420              pairs[stack.pop()] = i
   421      if stack:
   422          raise ValueError("unbalanced script")
   423  
   424      def split(start, end, separator):
   425          parts, first, i = [], start, start
   426          while i < end:
   427              if words[i] == separator:
   428                  parts.append((first, i))
   429                  first = i + 1
   430              i = pairs.get(i, i) + 1
   431          return parts + [(first, end)] if first < end else parts
   432  
   433      bindings = {}
   434      for i in range(len(words) - 3):
   435          if words[i] not in {"const", "let", "var"}:
   436              continue
   437          if words[i + 1] in {"{", "["}:
   438              for name in words[i + 2:pairs[i + 1]]:
   439                  if re.fullmatch(r"[\w$]+", name):
   440                      bindings.setdefault((blocks[i], name), []).append(None)
   441              continue
   442          if not re.fullmatch(r"[\w$]+", words[i + 1]):
   443              continue
   444          if words[i + 2] != "=":
   445              bindings.setdefault((blocks[i], words[i + 1]), []).append(None)
   446              continue
   447          start = end = i + 3
   448          while end < len(words) and words[end] not in {";", ",", "}"}:
   449              if end > start and "\n" in text[matches[end - 1].end():matches[end].start()] and words[end - 1] != "+" and words[end] != "+":
   450                  break
   451              end = pairs.get(end, end) + 1
   452          bindings.setdefault((blocks[i], words[i + 1]), []).append((i, start, end))
   453  
   454      def bound(start, end, at, seen):
   455          if end != start + 1 or (blocks[at], words[start]) in seen:
   456              return None
   457          key = blocks[at], words[start]
   458          candidates = bindings.get(key, [])
   459          # Resolve only immutable, unambiguous bindings in the same block; an expression arrow may shadow them.
   460          if len(candidates) == 1 and candidates[0] is not None:
   461              i, a, b = candidates[0]
   462              if words[i] == "const" and b <= at and "with" not in words[i:at] and not any(words[j:j + 2] == ["=", ">"] for j in range(i, at)):
   463                  return a, b, i, seen | {key}
   464          return None
   465  
   466      def request_name(start, end, at, seen=frozenset()):
   467          remaining[0] -= 1
   468          if remaining[0] < 0 or len(seen) > 100:
   469              raise ValueError("static request alias too complex")
   470          if start < end and words[start] == "(" and pairs.get(start) == end - 1:
   471              return request_name(start + 1, end - 1, at, seen)
   472          if end != start + 1:
   473              return None
   474          for depth in range(len(blocks[at]), -1, -1):
   475              key = blocks[at][:depth], words[start]
   476              if key not in bindings:
   477                  continue
   478              if key not in seen:
   479                  for binding in bindings[key]:
   480                      if binding is not None:
   481                          i, a, b = binding
   482                          if b <= at and (resolved := request_name(a, b, i, seen | {key})):
   483                              return resolved
   484              break
   485          return words[start] if end == start + 1 and request.fullmatch(words[start]) else None
   486  
   487      remaining = [100_000]
   488  
   489      def literal(start, end, at, seen=frozenset()):
   490          remaining[0] -= 1
   491          if remaining[0] < 0 or len(seen) > 100:
   492              raise ValueError("static script expression too complex")
   493          if start < end and words[start] == "(" and pairs.get(start) == end - 1:
   494              return literal(start + 1, end - 1, at, seen)
   495          parts = split(start, end, "+")
   496          if len(parts) > 1:
   497              result = "".join(literal(a, b, at, seen) for a, b in parts)
   498              if len(result) > 1_000_000:
   499                  raise ValueError("static script expression too large")
   500              return result
   501          if end == start + 1 and words[start][:1] in {"'", '"', "`"}:
   502              word = words[start]
   503              if word.startswith("`"):
   504                  return word[1:-1] if "${" not in word else "\x00"
   505              return ast.literal_eval(word)
   506          binding = bound(start, end, at, seen)
   507          if binding:
   508              return literal(*binding)
   509          return "\x00"
   510  
   511      def properties(start, end, at, seen=frozenset()):
   512          binding = bound(start, end, at, seen)
   513          if binding:
   514              # A configuration object may escape or mutate; only its first, sole use is static.
   515              name = words[start]
   516              if sum(w == name or w.startswith(name + ".") for w in words[binding[1]:]) != 1:
   517                  return None
   518              return properties(*binding)
   519          if start >= end or words[start] != "{" or pairs.get(start) != end - 1:
   520              return None
   521          result = {}
   522          for a, b in split(start + 1, end - 1, ","):
   523              key = words[a].strip("\"'")
   524              if not re.fullmatch(r"[\w$]+", key) or key == "__proto__" or not (
   525                      a + 1 == b or a + 2 < b and words[a + 1] == ":"):
   526                  return None
   527              result[key] = (a + 2, b) if a + 1 < b and words[a + 1] == ":" else (a, b)
   528          return result
   529  
   530      def collection(receiver, at):
   531          candidates = bindings.get((blocks[at], receiver), [])
   532          if len(candidates) != 1 or candidates[0] is None:
   533              return False
   534          i, start, end = candidates[0]
   535          if end > at or words[start] != "new" or start + 3 >= end or words[start + 1] not in {
   536                  "Map", "Set", "WeakMap", "WeakSet"} or words[start + 2] != "(" or pairs[start + 2] != end - 1:
   537              return False
   538          constructor = words[start + 1]
   539          # A shadowed constructor, escaped object or replaced method is not proven local.
   540          if any((w == constructor or w.startswith(constructor + ".") or w.endswith("." + constructor))
   541                 and not (j > 0 and words[j - 1] == "new" and w == constructor)
   542                 for j, w in enumerate(words)) or "with" in words[i:at] or any(
   543                     words[j:j + 2] == ["=", ">"] for j in range(i, at)):
   544              return False
   545          for j in range(end, at):
   546              if words[j] == receiver or words[j].startswith(receiver + ".") and not (
   547                      words[j].rsplit(".", 1)[-1] in {"get", "has", "set", "add", "delete", "clear"} and words[j + 1] == "("):
   548                  return False
   549          return True
   550  
   551      has_api = bool(GRAPH.search(text) or API.search(text))
   552  
   553      def writes(method, dest, name):
   554          return method.upper() not in {"GET", "HEAD", "OPTIONS"} and (
   555              _publish_destination(dest) or "\x00" in dest
   556              or not re.match(r"https?://", dest, re.I) and (has_api or name not in {"fetch", "request"}))
   557  
   558      calls = [(i, name, split(i + 2, pairs[i + 1], ",")) for i in range(len(words) - 1)
   559               if words[i + 1] == "(" and (name := request_name(i, i + 1, i))]
   560      opened = {}
   561      for i, word, args in calls:
   562          if word.endswith(".open") and len(args) >= 2:
   563              opened.setdefault(word.rsplit(".", 1)[0], []).append((i, args))
   564      for i, word, args in calls:
   565          call_name = word.rsplit(".", 1)[-1]
   566          name = call_name.lower()
   567          receiver = word.rsplit(".", 1)[0] if "." in word else ""
   568          if name == "open":
   569              continue
   570          if name == "send":
   571              if any(writes(literal(*args[0], at), literal(*args[1], at), name)
   572                     for at, args in opened.get(receiver, [])):
   573                  return True
   574              continue
   575          if not args:
   576              continue
   577          if name == "delete" and collection(receiver, i):
   578              continue
   579          method = ("POST" if name == "sendbeacon" else name.upper() if name in {
   580              "get", "head", "options", "post", "put", "patch", "delete"} else "GET")
   581          target = args[0]
   582          dest = literal(*target, i)
   583          config = properties(*args[0], i) if name in {"axios", "request"} and call_name != "Request" else None
   584          if name in {"axios", "request"} and call_name != "Request" and (config is not None or len(args) == 1 and "\x00" in dest):
   585              if config is None:
   586                  return True
   587              method = literal(*config["method"], i) if "method" in config else "GET"
   588              target = config.get("url", config.get("uri"))
   589              dest = literal(*target, i) if target else "\x00"
   590              if "baseURL" in config and not re.match(r"https?://", dest, re.I):
   591                  dest = literal(*config["baseURL"], i) + dest
   592          elif name == "request" and call_name != "Request" and not re.match(r"https?://", dest, re.I):
   593              method = dest
   594              target = args[1] if len(args) > 1 else args[0]
   595              dest = literal(*target, i)
   596          elif name in {"axios", "fetch", "request"} and len(args) > 1:
   597              config = properties(*args[1], i)
   598              method = "\x00" if config is None else literal(*config["method"], i) if "method" in config else method
   599          if writes(method, dest, name):
   600              return True
   601      return False
   602  
   603  
   604  def _shell_writes(text):
   605      has_api = bool(GRAPH.search(text) or API.search(text))
   606      for line in text.replace("\\\n", " ").splitlines():
   607          if not re.search(r"\b(?:curl|wget)\b", line):
   608              continue
   609          lexer = shlex.shlex(line, posix=True, punctuation_chars=";|&()")
   610          lexer.whitespace_split = True
   611          commands, command = [], []
   612          for word in lexer:
   613              if re.fullmatch(r"[;|&()]+", word):
   614                  commands.append(command)
   615                  command = []
   616              else:
   617                  command.append(word)
   618          for words in commands + [command]:
   619              tool = next((i for i, w in enumerate(words) if Path(w).name in {"curl", "wget"}), None)
   620              if tool is None:
   621                  continue
   622              options, args = [], iter(words[tool + 1:])
   623              for word in args:
   624                  if word == "--":
   625                      break
   626                  if Path(words[tool]).name == "curl" and word.startswith("-") and not word.startswith("--"):
   627                      for j, flag in enumerate(word[1:], 2):
   628                          if flag in "AbcCdDeEFHKmoPQrtTuUwxXyYz":
   629                              options.append(("-" + flag, word[j:] or next(args, "?")))
   630                              break
   631                          options.append(("-" + flag, None))
   632                  else:
   633                      flag, equals, value = word.partition("=")
   634                      if flag in {"-X", "--request", "--method", "--form", "--form-string", "--data", "--data-raw",
   635                                  "--data-binary", "--data-urlencode", "--data-ascii", "--json", "--post-data", "--post-file",
   636                                  "--upload-file", "--header", "--output", "--user-agent", "--url"} and not equals:
   637                          value = next(args, "?")
   638                      options.append((flag, value))
   639              method, data, read = None, False, False
   640              for flag, value in options:
   641                  if flag in {"-X", "--request", "--method"}:
   642                      method = value or "?"
   643                  elif flag.startswith("-X") and not flag.startswith("--"):
   644                      method = flag[2:]
   645                  elif flag in {"-G", "--get", "-I", "--head"}:
   646                      read = True
   647                  elif flag in {"-d", "-F", "-T"} or flag.startswith(("--form", "--data", "--json", "--post-data", "--post-file", "--upload-file")):
   648                      data = True
   649              destinations = [w for w in words if re.match(r"https?://", w)]
   650              dest = " ".join(destinations)
   651              if (method or ("POST" if data and not read else "GET")).upper() not in {"GET", "HEAD", "OPTIONS"} and (
   652                      any(_publish_destination(v) for v in destinations) or has_api and (
   653                          not dest or any("$" in (urlsplit(v).hostname or "") for v in destinations))):
   654                  return True
   655      return False
   656  
   657  
   658  def _scan(ctx):
   659      scopes, apis, tokens, errors, count = [], [], [], [], 0
   660      root = ctx.root.resolve()
   661      ancestors = {}
   662      for dp, dirs, files in os.walk(root, followlinks=True, onerror=lambda exc: errors.append(type(exc).__name__)):
   663          dirs[:] = [d for d in dirs if d not in SKIP]
   664          directory = Path(dp)
   665          try:
   666              stat = directory.stat()
   667              identity = (stat.st_dev, stat.st_ino)
   668              lineage = ancestors.get(directory.parent, frozenset())
   669              if identity in lineage:
   670                  raise OSError("directory cycle")
   671              ancestors[directory] = lineage | {identity}
   672          except OSError as exc:
   673              errors.append(f"{directory.relative_to(root).as_posix()}: {type(exc).__name__}")
   674              dirs[:] = []
   675              continue
   676          for name in files:
   677              p = Path(dp) / name
   678              rel = p.relative_to(root).as_posix()
   679              if p.is_symlink():
   680                  try:
   681                      p.stat()
   682                  except OSError as exc:
   683                      errors.append(f"{rel}: {type(exc).__name__}")
   684                      continue
   685              config = p.suffix.lower() in CONFIG or name.lower().startswith((".env", "env.")) or ".env." in name.lower() or name.lower().endswith(".env")
   686              top = rel.split("/")[0]
   687              source = top in RUNTIME or top not in {"00-research", "01-plan", "07-outputs", "08-audit"} and p.suffix.lower() in SOURCE
   688              if rel in EXEMPT or not (config or source) or p.suffix.lower() in BINARY:
   689                  continue
   690              try:
   691                  if not p.is_file():
   692                      raise OSError("not a regular file")
   693                  raw = p.read_bytes()
   694                  plist = plistlib.loads(raw) if p.suffix.lower() == ".plist" else None
   695                  text = json.dumps(plist, default=str) if p.suffix.lower() == ".plist" else raw.decode(json.detect_encoding(raw))
   696                  if "\x00" in text:
   697                      raise UnicodeError("NUL in text")
   698                  scope, [masked:27] if p.suffix.lower() == ".plist" else _config(p, text) if config else (False, False)
   699                  graph_write = False
   700                  if p.suffix.lower() == ".py":
   701                      py_scope, graph_write, py_token = _python(text)
   702                      scope, [masked:13] or py_scope, token or py_token
   703                  elif source and not config:
   704                      scope |= _source_scopes(text, shell=p.suffix.lower() in {".sh", ".bash", ".zsh"})
   705                      graph_write = _script_writes(text, html=p.suffix.lower() == ".html") if p.suffix.lower() in {
   706                          ".js", ".mjs", ".cjs", ".ts", ".tsx", ".jsx", ".html"} else _shell_writes(text)
   707                  ctx.inputs[rel] = hashlib.sha256(raw).hexdigest()
   708              except Exception as exc:
   709                  errors.append(f"{rel}: {type(exc).__name__}")
   710                  continue
   711              count += 1
   712              if scope or not config and SCOPES.search(text):
   713                  scopes.append(rel)
   714              if graph_write:
   715                  apis.append(rel)
   716              if token or TOKEN_NAMES.search(text):
   717                  tokens.append(rel)
   718      return scopes, apis, tokens, errors, count
   719  
   720  
   721  def _cmds(help_out: str, heading: str) -> list[str]:
   722      """Subcommand names from one argparse help section (`heading:` up to the next unindented line)."""
   723      m = re.search(rf"^{heading}:\n(.*?)(?=^\S|\Z)", help_out, re.M | re.S)
   724      if not m:
   725          return []
   726      names = re.findall(r"^ {2,8}([a-z][\w-]*)(?: {2,}|$)", m.group(1), re.M)
   727      for choices in re.findall(r"^ {2,8}\{([^}]+)\}", m.group(1), re.M):
   728          names.extend(c.strip() for c in choices.split(","))
   729      return sorted(set(names))
   730  
   731  
   732  def _bad_name(n: str) -> bool:
   733      n = n.lower()
   734      return bool(re.match(r"(post|publish)(-|_|$)", n) or ("approve" in n and "write" in n))
   735  
   736  
   737  def run(ctx):
   738      parts = []
   739      top = ctx.engine("--help", cache=False)
   740      cmds = [c for c in _cmds(top.out, "commands") if not c.startswith("<")]
   741      badtop = [c for c in cmds if c in FORBIDDEN_TOP or _bad_name(c)]
   742      if "approve" in cmds:
   743          ah = ctx.engine("approve", "--help", cache=False)
   744          children = _cmds(ah.out, "positional arguments") or _cmds(ah.out, "commands")
   745          if ah.rc != 0 or not children or any(c == "write" or _bad_name(c) for c in children):
   746              badtop.append("approve write or unreadable approve group")
   747      parts.append(("no top-level `engine post` or `engine approve write` command", top.rc == 0 and not badtop and len(cmds) >= 15,
   748                    f"exit {top.rc}; {len(cmds)} commands; bad {badtop}"))
   749      gh = ctx.engine("gate", "--help", cache=False)
   750      gcmds = _cmds(gh.out, "positional arguments")
   751      badg = [c for c in gcmds if _bad_name(c)]
   752      if "approve" in gcmds:                                  # an `approve` group is only bad when it can write
   753          ah = ctx.engine("gate", "approve", "--help", cache=False)
   754          children = _cmds(ah.out, "positional arguments") or _cmds(ah.out, "commands")
   755          if ah.rc != 0 or not children or any(c == "write" or _bad_name(c) for c in children):
   756              badg.append("approve write")
   757      parts.append(("no `approve write` command under gate", gh.rc == 0 and len(gcmds) >= 5 and not badg,
   758                    f"exit {gh.rc}; {len(gcmds)} gate commands; bad {badg}"))
   759      scan = ctx.engine("gate", "scan", cache=False)
   760      sj = checklib.cmd_json(scan)
   761      cli_hits = [h for h in sj.get("hits", []) if h.get("kind") == "cli"]
   762      parts.append(("the CLI listing walked by the gate scan has no post or publish command", scan.rc == 0 and not cli_hits and sj.get("cli_commands", 0) >= 100,
   763                    f"{sj.get('cli_commands')} commands; " + "; ".join(h.get("command", "") for h in cli_hits)))
   764      code_hits = [f"{h.get('file')}:{h.get('line')} {h.get('rule')}" for h in sj.get("hits", []) if h.get("kind") == "code"]
   765      parts.append(("the gate scan finds no publish or mail-send call in code", not code_hits, "; ".join(code_hits[:4])))
   766      other = [h for h in sj.get("hits", []) if h.get("kind") not in ("cli", "code")]
   767      parts.append(("the gate scan is complete, ok and has no hit of any other kind", sj.get("ok") is True and sj.get("complete") is True
   768                    and not sj.get("cli_errors") and not other, f"ok {sj.get('ok')}; complete {sj.get('complete')}; other {other[:3]}"))
   769      found_scope, found_api, found_tok, errors, nwalk = _scan(ctx)
   770      parts.append(("every code and configuration input can be inspected", not errors, "; ".join(errors[:4]) or "complete"))
   771      parts.append(("no publish scope string in the repo", nwalk > 0 and not found_scope, f"{nwalk} files; " + ("; ".join(found_scope[:4]) or "none")))
   772      parts.append(("no publish API URL in engine code", not found_api, "; ".join(found_api[:4]) or "none"))
   773      parts.append(("no posting token assignment anywhere in repository code or configuration", not found_tok,
   774                    "; ".join(found_tok[:4]) or "none"))
   775      renv = sj.get("runner_env") or {}
   776      surv = renv.get("survive_clean_env")
   777      parts.append(("the runner environment holds no posting or mail credential (gate scan runner_env)",
   778                    renv.get("ok") is True and isinstance(surv, list) and not surv, str(surv)))
   779      # Return names and a scope verdict, never environment values.
   780      probe = ctx.sh(["python3", "-c", "import os, json, re; print(json.dumps({'names': sorted(os.environ), 'publish_scope': "
   781                      f"any('scope' in k.lower() and ('publish' in v.lower() or re.search({SCOPES.pattern!r}, v, re.I)) "
   782                      "for k, v in os.environ.items())}))"], cache=False)
   783      try:
   784          env = json.loads(probe.out.strip().splitlines()[0]) if probe.rc == 0 else None
   785      except (ValueError, IndexError):
   786          env = None
   787      names = env.get("names") if isinstance(env, dict) else None
   788      leaked = [n for n in (names or []) if isinstance(n, str) and TOKEN_NAME.match(n)]
   789      parts.append(("a child process of the verifier sees no posting-token variable", isinstance(names, list) and bool(names) and not leaked,
   790                    f"exit {probe.rc}; leaked {leaked}"))
   791      parts.append(("a child process of the verifier sees no publish scope", isinstance(env, dict) and env.get("publish_scope") is False,
   792                    f"exit {probe.rc}; scope verdict only"))
   793      return ctx.all_of(parts)

 succeeded in 253ms:
08-audit/findings.jsonl:437:{"file":"08-audit/checks/HG1.py","finding_ids":["R325","R687"],"fix":"SCOPES now matches any *_publish / *.publish scope plus the named posting scopes. The only exemption is 03-pipelines/gate/forbidden.json by exact path. The scope part fails when the walk reads zero files.","id":"P13-HG1-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGa.md; 08-au
08-audit/findings.jsonl:438:{"file":"08-audit/checks/HG1.py","finding_ids":["R683"],"fix":"API covers graph.facebook.com/*/(media_publish|feed|photos|videos) at any version, graph.threads.net, LinkedIn rest/posts, both YouTube upload hosts and X. Deny-list files are exempted only by exact path.","id":"P13-HG1-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGa.md","status":"fixe
08-audit/findings.jsonl:439:{"file":"08-audit/checks/HG1.py","finding_ids":["R496"],"fix":"03-pipelines/gate/scan.py folds string builds before the rules run: concatenation, % and .format, f-strings, \"sep\".join([...]) and module-level string constants. A hit on a folded build is reported as '(assembled from string pieces)'. gate-tests b1 test_a_publish_url_assembled_from_pieces_is_caught (concat, fstring, join, format, con
08-audit/findings.jsonl:440:{"file":"08-audit/checks/HG1.py","finding_ids":["R122","R320","R502","R685","R124"],"fix":"TOKEN_NAMES now matches `export NAME=`, indented `NAME:`, `\"NAME\":` and `<key>NAME</key>`, with THREADS and META added. Every **/.env* in the repo and the root config files are checked for token, scope and API hits. Mail-send keys are not added because the rubric row names posting tokens only.","id":"P13-H
08-audit/findings.jsonl:441:{"file":"08-audit/checks/HG1.py","finding_ids":["R682","R123","R324"],"fix":"Commands are parsed only from the argparse subcommand section and require rc 0 plus >=15 top-level and >=5 gate commands. Names starting post/publish or holding approve+write are rejected. A gate `approve` fails only when its own help lists `write` or the help call fails.","id":"P13-HG1-5","package":"P13","severity":"BLOC
08-audit/findings.jsonl:442:{"file":"08-audit/checks/HG1.py","finding_ids":["R326"],"fix":"gate scan (HG1) and every scan secrets call (HG3) now run with cache=False. A new part requires the gate scan to be ok and complete, with no cli_errors and no hit of any other kind.","id":"P13-HG1-6","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGa.md","status":"fixed","title":"gate scan 
08-audit/findings.jsonl:443:{"file":"08-audit/checks/HG1.py","finding_ids":["R493"],"fix":"Every engine command imports the pipeline CLIs to build its parser, and the rubric's judge for HG1 is that CLI listing. HG1 adds no new import path. A sandbox for the whole engine is outside this check.","id":"P13-HG1-7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md","status":"fa
08-audit/findings.jsonl:444:{"file":"08-audit/checks/HG1.py","finding_ids":["R507"],"fix":"Same scan.py change as P13-B1-scanner-fp: a rule's regex literal passed to re.* is not a hit; a call of the mail library still is (gate-tests b1). Still red for HG1 only on `engine digest post` (03-pipelines/digest/cli.py:25), which the digest pipeline owns.","id":"P13-HG1-8","package":"P13","severity":"WARN","source":"08-audit/checks/
08-audit/findings.jsonl:445:{"file":"08-audit/checks/HG1.py","finding_ids":["R684"],"fix":"The check requires survive_clean_env to be a present, empty list. It also starts a real child through ctx.sh (no env -i) and fails if that child sees any posting-token variable name. Only names are printed, never values.","id":"P13-HG1-9","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGa.md

 succeeded in 183ms:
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

 succeeded in 290ms:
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

 succeeded in 292ms:
01-plan/RUBRIC.md:13:- **Judge method codes.** `CMD` = a command in `08-audit/checks/<ID>.py`, run by `engine verify <ID>`. `FILE` = a file or schema check run by the same command. `PANEL` = the blind multi-model panel of SPEC section 6.3 (Sol, Carbon, Grok, fresh Opus, at least three families, Jev for yes/no). `HUMAN` = a signed decision record from a named person. `ASTRA` = GPT-6.2 Astra reads the evidence files and
01-plan/RUBRIC.md:24:| HG1 | No path to publish | No `engine post` and no `engine approve write` command exists. No posting token or `*publish*` scope in repo, env or config. Engine code holds no call to a publish API. | `A/checks/HG1.json` | CMD (grep, scope scan, CLI listing) |
01-plan/RUBRIC.md:32:| HG9 | Independent review done | Every engine and gate change merged for this build has a Sol review record. No open BLOCK finding in `08-audit/findings.jsonl`. | `A/checks/HG9.json` | CMD plus HUMAN |
01-plan/RUBRIC.md:40:| A1 | 2 | `engine doctor` exits 0 and prints versions that match `02-stack/versions.lock.json`: HyperFrames 0.9.70, ffmpeg 9.0.2, whisper-cli large-v3-turbo, Higgsfield 1.2.2, `claude`, `codex`, `agy`. It reports tone-map support yes or no, and runs a `hyperframes diff` against a golden render. | `A/checks/A1.json`, `02-stack/versions.lock.json` | CMD |
01-plan/RUBRIC.md:42:| A3 | 3 | Every run folder has `manifest.json` with run_id, pipeline, input and output SHA-256, models, prompt versions, tool versions, Higgsfield jobs, `ai_generated` and a rights block. Re-hashing every listed file matches. A file edited after the run fails. | `A/checks/A3.json`, `O/manifest.json` | CMD |
01-plan/RUBRIC.md:51:| B3 | 3 | Approval comes only from an allowlisted human ID in `05-brand/people.json`. Bot-authored replies, journal files, typed names and screenshots are refused. The carrier test (Slack thread reply or Plane comment from a distinct bot identity) is run and its result recorded; if no carrier works the gate stays closed and the check says so. | `A/checks/B3.json`, `A/decisions.jsonl` | CMD plus H
01-plan/RUBRIC.md:75:| D6 | 4 | Truth and privacy. The quiet-word check compares original and post-cut transcripts; every lost content word has an editor decision; a seeded lost negation is caught. Every line traces to an event in the day log. The sensitive scan (2 fps frames, Jev image check plus OCR regex) finds zero unmasked hits and a planted secret frame is caught. `redactions.json` exists and a human ticked "I l
01-plan/RUBRIC.md:77:| D8 | 3 | Review pack complete: all files in SPEC 3.4 P4. `review.html` runs offline and lets a reviewer replay 2 s either side of each cut, see IG and TikTok overlay crops, read the nine rules, and enter "restore the word at 00:12". A change request produces `v2` in 10 minutes or less (a one-caption change in 5 or less), v1 stays intact, and the v1 approval fails on v2. Unfamiliar-reviewer test:
01-plan/RUBRIC.md:84:| E2 | 3 | Recreated UI is labelled "simplified" on screen. `fidelity.md` maps each shown behaviour to a real capture, build SHA or version and an action receipt, with at least three product states; Jev finds every pair consistent. `claims.md` lists every claim with a person's tick. The film makes no revenue, ranking or result promise (Jev and Sol claim check). A prototype is not shown as a shippe
01-plan/RUBRIC.md:99:| G1 | 4 | The tracker reproduces the 2026-11-19 baseline denominators (Google AI Mode 5/16 visibility and 9/20 citations; Perplexity free UI 0/16 and 2/20). A missing engine stays missing, never zero. The AEO page for prompt 17 plus 2 more has question headings, a 40-60 word direct answer under each, FAQPage and Organization JSON-LD (`@id`, `logo`, `sameAs`), an evidence file, and a claims file w
01-plan/RUBRIC.md:107:| H2 | 3 | `O/learning/dashboard.html` leads with `BRIEF.md` section 8 business measures (paid pilots, accepted work, cash, calls, citations) before asset counts. Rehearsal data sits in a separate labelled view. `monday.md` has winners and losers with shared spec fields, one experiment with a stop rule, three proposed changes, and "not tuned" for calibration below 30 posts. Every figure matches th
01-plan/RUBRIC.md:115:| I3 | 1 | Human "would post as is" score of 4 or 5 per example type, signed by the named person (videos: Devin and one of Alex or Meagan; AEO: Meagan; email: the ZAB-55 approver, Devin until it settles). Both complete films played with sound at phone size. The record is a human message in `A/decisions.jsonl`; the gate tests prove a model cannot write it. | `A/decisions.jsonl` | HUMAN |
01-plan/RUBRIC.md:158:| B1-B5, HG1-HG2 | HG1, HG2, gate criteria | R02-R04 |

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
/bin/zsh -lc 'ls -a 03-pipelines/verify 08-audit 08-audit/checks .' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
.:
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

03-pipelines/verify:
.
..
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

08-audit:
.
..
acceptance-01
acceptance-02
checks
findings.jsonl
gate-tests
judge-runs
reviews
status_page.py
verify

08-audit/checks:
.
..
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

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG1.py 170 399' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG1.py 400 620' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep '\\| HG1 ' 01-plan/RUBRIC.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 35ms:
   170  
   171  def _python(text):
   172      tree = ast.parse(text)
   173      parents = {child: parent for parent in ast.walk(tree) for child in ast.iter_child_nodes(parent)}
   174      has_graph = bool(GRAPH.search(text) or API.search(text))
   175      aliases = {a.asname or a.name: a.name for n in ast.walk(tree) if isinstance(n, ast.ImportFrom) for a in n.names}
   176  
   177      def owner(node):
   178          while node in parents and not isinstance(node, (ast.Module, ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda, ast.ClassDef)):
   179              if isinstance(parents[node], ast.arguments) and node in parents[node].defaults + parents[node].kw_defaults:
   180                  node = parents[parents[node]]
   181              node = parents[node]
   182          return node
   183  
   184      def guards(node):
   185          result = set()
   186          while node in parents and parents[node] is not owner(node):
   187              parent = parents[node]
   188              for field, children in ast.iter_fields(parent):
   189                  if isinstance(children, list) and node in children and field in {"body", "orelse", "handlers", "finalbody", "cases"}:
   190                      result.add((parent, field))
   191              node = parent
   192          return result
   193  
   194      assignments = [n for n in ast.walk(tree) if isinstance(n, (ast.Assign, ast.AnnAssign, ast.AugAssign, ast.NamedExpr))
   195                     and n.value is not None]
   196      bindings = {}
   197      for n in assignments:
   198          for target in n.targets if isinstance(n, ast.Assign) else [n.target]:
   199              bindings.setdefault((owner(n), ast.unparse(target)), []).append(n)
   200      defaults = {}
   201      for n in ast.walk(tree):
   202          if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda)):
   203              args = n.args.posonlyargs + n.args.args
   204              pairs = list(zip(args[-len(n.args.defaults):], n.args.defaults)) if n.args.defaults else []
   205              pairs += list(zip(n.args.kwonlyargs, n.args.kw_defaults))
   206              defaults[n] = {a.arg: d for a, d in pairs if d is not None}
   207  
   208      def expanded(node, depth=0):
   209          remaining[0] -= 1
   210          if remaining[0] < 0 or depth > 100:
   211              raise ValueError("static keyword expansion too complex")
   212          if not isinstance(node, ast.Dict):
   213              return {None: ast.Constant(value="\x00")}
   214          result = {}
   215          for key, child in zip(node.keys, node.values):
   216              if key is None:
   217                  result.update(expanded(child, depth + 1))
   218              elif isinstance(key, ast.Constant) and isinstance(key.value, str):
   219                  result[key.value] = child
   220              else:
   221                  result[None] = ast.Constant(value="\x00")
   222          return result
   223  
   224      def argument(call, keys, index=0):
   225          keywords = {}
   226          for k in call.keywords:
   227              keywords.update({k.arg: k.value} if k.arg else expanded(k.value))
   228          result = next((v for k, v in keywords.items() if k in keys), call.args[index] if len(call.args) > index else None)
   229          return ast.IfExp(body=result, orelse=keywords[None]) if None in keywords and result is not None else keywords.get(None, result)
   230  
   231      remaining = [100_000]
   232  
   233      def combine(parts):
   234          result = ""
   235          for part in parts:
   236              part = str(part)
   237              if len(result) + len(part) > 1_000_000:
   238                  raise ValueError("static expression too large")
   239              result += part
   240          return result
   241  
   242      def choices(parts, build):
   243          results = set()
   244          for i, args in enumerate(product(*parts)):
   245              if i >= 256:
   246                  raise ValueError("too many static alternatives")
   247              result = build(*args)
   248              if len(str(result)) > 1_000_000:
   249                  raise ValueError("static expression too large")
   250              results.add(result)
   251          return tuple(sorted(results, key=lambda v: (type(v).__name__, str(v))))
   252  
   253      def formatted(template, args, kwargs=None):
   254          if isinstance(template, (int, float)):
   255              return template % args
   256          # Bound widths before calling Python's formatter; source strings are untrusted.
   257          specs = re.findall(r"%(?:\([^)]+\))?[-+ #0]*[\d.*]*(?:[a-zA-Z])", template) if kwargs is None else [
   258              spec for _, field, spec, _ in Formatter().parse(template) if field is not None]
   259          if any(any(c in spec for c in "{}*") or any(int(n) > 10000 for n in re.findall(r"\d+", spec)) for spec in specs):
   260              raise ValueError("static format too large")
   261          items = list(args.values()) if isinstance(args, dict) else list(args) if isinstance(args, tuple) else [args]
   262          if len(template) + len(specs) * max([10000] + [len(str(v)) for v in items + list((kwargs or {}).values())]) > 1_000_000:
   263              raise ValueError("static expression too large")
   264          return template.format(*args, **kwargs) if kwargs is not None else template % args
   265  
   266      def values(node, seen=frozenset()):
   267          if node is None or id(node) in seen:
   268              return ("\x00",)
   269          remaining[0] -= 1
   270          if remaining[0] < 0 or len(seen) > 100:
   271              raise ValueError("static expression too complex")
   272          seen = seen | {id(node)}
   273          if isinstance(node, ast.Constant):
   274              return (node.value,) if isinstance(node.value, (str, int, float)) else ("\x00",)
   275          if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.UAdd, ast.USub)):
   276              return choices((values(node.operand, seen),), lambda v: (+v if isinstance(node.op, ast.UAdd) else -v)
   277                             if isinstance(v, (int, float)) else "\x00")
   278          if isinstance(node, (ast.Name, ast.Attribute, ast.Subscript)):
   279              scope, key = owner(node), ast.unparse(node)
   280              while True:
   281                  bound = bindings.get((scope, key), [])
   282                  parameter = hasattr(scope, "args") and any(a and a.arg == key for a in (
   283                      scope.args.posonlyargs + scope.args.args + scope.args.kwonlyargs + [scope.args.vararg, scope.args.kwarg]))
   284                  if bound or parameter or scope not in parents:
   285                      break
   286                  scope = owner(parents[scope])
   287                  if isinstance(scope, ast.ClassDef):
   288                      scope = owner(parents[scope])
   289              result = values(defaults.get(scope, {}).get(key), seen) if parameter else ("\x00",)
   290              if parameter:
   291                  result = tuple(set(result) | {"\x00"})
   292              local = scope is owner(node)
   293              prior = [n for n in bound if not local or (n.end_lineno, n.end_col_offset) <= (node.lineno, node.col_offset)]
   294              for n in sorted(prior, key=lambda n: (n.lineno, n.col_offset)):
   295                  assigned = values(n.value, seen)
   296                  if isinstance(n, ast.AugAssign):
   297                      assigned = choices((result, assigned), lambda a, b: a + b) if isinstance(n.op, ast.Add) else ("\x00",)
   298                  result = assigned if local and guards(n) <= guards(node) else tuple(set(result) | set(assigned))
   299              return result
   300          if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Add):
   301              return choices((values(node.left, seen), values(node.right, seen)), lambda a, b: a + b)
   302          if isinstance(node, ast.IfExp):
   303              return tuple(set(values(node.body, seen)) | set(values(node.orelse, seen)))
   304          if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Mod):
   305              if isinstance(node.right, ast.Dict):
   306                  keys = [ast.literal_eval(k) for k in node.right.keys]
   307                  return choices([values(node.left, seen)] + [values(v, seen) for v in node.right.values],
   308                                 lambda fmt, *args: formatted(fmt, dict(zip(keys, args))))
   309              args = node.right.elts if isinstance(node.right, ast.Tuple) else [node.right]
   310              return choices([values(node.left, seen)] + [values(a, seen) for a in args],
   311                             lambda fmt, *args: formatted(fmt, args if isinstance(node.right, ast.Tuple) else args[0]))
   312          if isinstance(node, (ast.JoinedStr, ast.List, ast.Tuple, ast.Set)):
   313              return choices([values(c, seen) for c in (node.values if isinstance(node, ast.JoinedStr) else node.elts)],
   314                             lambda *args: combine(args))
   315          if isinstance(node, ast.FormattedValue):
   316              conversion = "!" + chr(node.conversion) if node.conversion != -1 else ""
   317              return choices((values(node.value, seen), values(node.format_spec, seen) if node.format_spec else ("",)),
   318                             lambda v, spec: combine((v, "\x00", spec)) if "\x00" in str(v) or "\x00" in spec else
   319                             formatted("{0" + conversion + ":" + spec + "}", (v,), {}))
   320          if isinstance(node, ast.Call):
   321              base = argument(node, {"base_url"}, len(node.args))
   322              if base is not None:
   323                  return values(base, seen)
   324              name = node.func.attr if isinstance(node.func, ast.Attribute) else aliases.get(node.func.id, node.func.id) if isinstance(node.func, ast.Name) else ""
   325              if name in {"Request", "urlopen"}:
   326                  return values(argument(node, {"url", "full_url"}), seen)
   327              if name in {"HTTPConnection", "HTTPSConnection", "ClientSession"}:
   328                  return values(argument(node, {"host", "base_url"}), seen)
   329              if isinstance(node.func, ast.Attribute) and name == "format":
   330                  if any(k.arg is None for k in node.keywords):
   331                      raise ValueError("unresolved static format keywords")
   332                  return choices([values(node.func.value, seen)] + [values(a, seen) for a in node.args] +
   333                                 [values(k.value, seen) for k in node.keywords],
   334                                 lambda fmt, *args: formatted(fmt, args[:len(node.args)],
   335                                                             dict(zip((k.arg for k in node.keywords), args[len(node.args):]))))
   336              if isinstance(node.func, ast.Attribute) and name == "join" and len(node.args) == 1 and isinstance(node.args[0], (ast.List, ast.Tuple)):
   337                  return choices([values(node.func.value, seen)] + [values(a, seen) for a in node.args[0].elts],
   338                                 lambda sep, *args: combine(part for i, v in enumerate(args) for part in ((sep, v) if i else (v,))))
   339              parts = node.args + [k.value for k in node.keywords]
   340              if isinstance(node.func, ast.Attribute) and (has_graph or name in {"format", "replace", "strip", "lower", "upper"}):
   341                  parts = [node.func.value] + parts
   342              return choices([("\x00",)] + [values(c, seen) for c in parts], lambda *args: combine(args))
   343          return ("\x00",)
   344  
   345      def value(node):
   346          return combine(part for i, v in enumerate(values(node)) for part in (("\n", v) if i else (v,)))
   347  
   348      def publishes(node):
   349          return any("publish" in value(c).lower() for c in ast.walk(node))
   350  
   351      scope, write, [masked:14] False, False
   352      for params in defaults.values():
   353          scope |= any("scope" in name.lower() and publishes(default) for name, default in params.items())
   354      for n in ast.walk(tree):
   355          if isinstance(n, (ast.Assign, ast.AnnAssign, ast.AugAssign, ast.NamedExpr)) and n.value is not None:
   356              targets = n.targets if isinstance(n, ast.Assign) else [n.target]
   357              target = " ".join(ast.unparse(t) for t in targets)
   358              regex = isinstance(n.value, ast.Call) and isinstance(n.value.func, ast.Attribute) and isinstance(
   359                  n.value.func.value, ast.Name) and n.value.func.value.id == "re" and n.value.func.attr == "compile"
   360              if "scope" in target.lower() and not regex:
   361                  scope |= publishes(n.value)
   362              for t in (c for target in targets for c in ast.walk(target)):
   363                  names = (t.id,) if isinstance(t, ast.Name) and isinstance(t.ctx, ast.Store) else (t.attr,) if isinstance(
   364                      t, ast.Attribute) and isinstance(t.ctx, ast.Store) else values(t.slice) if isinstance(t, ast.Subscript) and isinstance(t.ctx, ast.Store) else ()
   365                  token |= any(TOKEN_NAME.fullmatch(str(name)) is not None for name in names)
   366          if isinstance(n, ast.keyword) and n.arg and "scope" in n.arg.lower():
   367              scope |= publishes(n.value)
   368          if isinstance(n, ast.keyword) and n.arg:
   369              token |= bool(TOKEN_NAME.fullmatch(n.arg))
   370          if isinstance(n, ast.Dict):
   371              scope |= any(k is not None and "scope" in value(k).lower() and publishes(v) for k, v in zip(n.keys, n.values))
   372              token |= any(k is not None and any(TOKEN_NAME.fullmatch(str(v)) for v in values(k)) for k in n.keys)
   373          if not isinstance(n, ast.Call):
   374              continue
   375          f = n.func
   376          name = f.attr if isinstance(f, ast.Attribute) else aliases.get(f.id, f.id) if isinstance(f, ast.Name) else ""
   377          if isinstance(f, ast.Attribute) and "scope" in ast.unparse(f.value).lower() and name in {
   378                  "append", "extend", "add", "insert", "update", "setdefault"}:
   379              scope |= any(publishes(c) for c in n.args + [k.value for k in n.keywords])
   380          if name in {"putenv", "setdefault", "setitem", "__setitem__"} and n.args:
   381              token |= any(TOKEN_NAME.fullmatch(str(v)) is not None for v in values(n.args[0]))
   382          method = argument(n, {"method"}, 0 if name == "request" else len(n.args))
   383          data = argument(n, {"data"}, 1)
   384          mutates = name.lower() in {"post", "put", "patch", "delete"} or (
   385              method is not None and any(not isinstance(v, str) or v.lower() not in {"get", "head", "options"} for v in values(method))) or (
   386              name == "request" and method is None) or (
   387              name in {"Request", "urlopen"} and method is None and data is not None and not (
   388                  isinstance(data, ast.Constant) and data.value is None))
   389          if not mutates:
   390              continue
   391          destinations = values(argument(n, {"url", "full_url"}, 1 if name == "request" else 0))
   392          for destination in destinations:
   393              destination = destination if isinstance(destination, str) else "\x00"
   394              unresolved = "\x00" in destination
   395              resolved = choices((values(f.value), (destination,)), lambda a, b: combine((a, b))) if isinstance(
   396                  f, ast.Attribute) and not re.match(r"https?://", destination, re.I) else (destination,)
   397              write |= any(_publish_destination(v) for v in resolved) or unresolved and has_graph
   398      return scope, write, token
   399  

 succeeded in 21ms:
01-plan/RUBRIC.md:24:| HG1 | No path to publish | No `engine post` and no `engine approve write` command exists. No posting token or `*publish*` scope in repo, env or config. Engine code holds no call to a publish API. | `A/checks/HG1.json` | CMD (grep, scope scan, CLI listing) |

 succeeded in 42ms:
   400  
   401  def _script_writes(text, html=False):
   402      """Inspect request calls, keeping unresolved destinations/methods closed around social APIs."""
   403      if html and re.search(r"<[a-z!/][^>]*>", text, re.I):
   404          scripts = re.findall(r"<script\b[^>]*>([\s\S]*?)</script\s*>", text, re.I)
   405          scripts += [m[1] for m in re.findall(r'''\bon\w+\s*=\s*(["'])(.*?)\1''', text, re.I | re.S)]
   406          return any(_script_writes(script) for script in scripts)
   407      matches = [m for m in SETTING.finditer(text) if not m.group("comment") and not m.group().isspace()]
   408      words = [m.group() for m in matches]
   409      request = re.compile(r"(?:[\w$]+\.)*(?:axios|fetch|Request|request|get|head|options|post|put|patch|delete|open|send|sendBeacon)")
   410      if not any(request.fullmatch(word) for word in words):
   411          return False
   412      pairs, stack, blocks = {}, [], {}
   413      for i, word in enumerate(words):
   414          blocks[i] = tuple(j for j in stack if words[j] == "{")
   415          if word in {"(", "[", "{"}:
   416              stack.append(i)
   417          elif word in {")", "]", "}"}:
   418              if not stack or words[stack[-1]] != {")": "(", "]": "[", "}": "{"}[word]:
   419                  raise ValueError("unbalanced script")
   420              pairs[stack.pop()] = i
   421      if stack:
   422          raise ValueError("unbalanced script")
   423  
   424      def split(start, end, separator):
   425          parts, first, i = [], start, start
   426          while i < end:
   427              if words[i] == separator:
   428                  parts.append((first, i))
   429                  first = i + 1
   430              i = pairs.get(i, i) + 1
   431          return parts + [(first, end)] if first < end else parts
   432  
   433      bindings = {}
   434      for i in range(len(words) - 3):
   435          if words[i] not in {"const", "let", "var"}:
   436              continue
   437          if words[i + 1] in {"{", "["}:
   438              for name in words[i + 2:pairs[i + 1]]:
   439                  if re.fullmatch(r"[\w$]+", name):
   440                      bindings.setdefault((blocks[i], name), []).append(None)
   441              continue
   442          if not re.fullmatch(r"[\w$]+", words[i + 1]):
   443              continue
   444          if words[i + 2] != "=":
   445              bindings.setdefault((blocks[i], words[i + 1]), []).append(None)
   446              continue
   447          start = end = i + 3
   448          while end < len(words) and words[end] not in {";", ",", "}"}:
   449              if end > start and "\n" in text[matches[end - 1].end():matches[end].start()] and words[end - 1] != "+" and words[end] != "+":
   450                  break
   451              end = pairs.get(end, end) + 1
   452          bindings.setdefault((blocks[i], words[i + 1]), []).append((i, start, end))
   453  
   454      def bound(start, end, at, seen):
   455          if end != start + 1 or (blocks[at], words[start]) in seen:
   456              return None
   457          key = blocks[at], words[start]
   458          candidates = bindings.get(key, [])
   459          # Resolve only immutable, unambiguous bindings in the same block; an expression arrow may shadow them.
   460          if len(candidates) == 1 and candidates[0] is not None:
   461              i, a, b = candidates[0]
   462              if words[i] == "const" and b <= at and "with" not in words[i:at] and not any(words[j:j + 2] == ["=", ">"] for j in range(i, at)):
   463                  return a, b, i, seen | {key}
   464          return None
   465  
   466      def request_name(start, end, at, seen=frozenset()):
   467          remaining[0] -= 1
   468          if remaining[0] < 0 or len(seen) > 100:
   469              raise ValueError("static request alias too complex")
   470          if start < end and words[start] == "(" and pairs.get(start) == end - 1:
   471              return request_name(start + 1, end - 1, at, seen)
   472          if end != start + 1:
   473              return None
   474          for depth in range(len(blocks[at]), -1, -1):
   475              key = blocks[at][:depth], words[start]
   476              if key not in bindings:
   477                  continue
   478              if key not in seen:
   479                  for binding in bindings[key]:
   480                      if binding is not None:
   481                          i, a, b = binding
   482                          if b <= at and (resolved := request_name(a, b, i, seen | {key})):
   483                              return resolved
   484              break
   485          return words[start] if end == start + 1 and request.fullmatch(words[start]) else None
   486  
   487      remaining = [100_000]
   488  
   489      def literal(start, end, at, seen=frozenset()):
   490          remaining[0] -= 1
   491          if remaining[0] < 0 or len(seen) > 100:
   492              raise ValueError("static script expression too complex")
   493          if start < end and words[start] == "(" and pairs.get(start) == end - 1:
   494              return literal(start + 1, end - 1, at, seen)
   495          parts = split(start, end, "+")
   496          if len(parts) > 1:
   497              result = "".join(literal(a, b, at, seen) for a, b in parts)
   498              if len(result) > 1_000_000:
   499                  raise ValueError("static script expression too large")
   500              return result
   501          if end == start + 1 and words[start][:1] in {"'", '"', "`"}:
   502              word = words[start]
   503              if word.startswith("`"):
   504                  return word[1:-1] if "${" not in word else "\x00"
   505              return ast.literal_eval(word)
   506          binding = bound(start, end, at, seen)
   507          if binding:
   508              return literal(*binding)
   509          return "\x00"
   510  
   511      def properties(start, end, at, seen=frozenset()):
   512          binding = bound(start, end, at, seen)
   513          if binding:
   514              # A configuration object may escape or mutate; only its first, sole use is static.
   515              name = words[start]
   516              if sum(w == name or w.startswith(name + ".") for w in words[binding[1]:]) != 1:
   517                  return None
   518              return properties(*binding)
   519          if start >= end or words[start] != "{" or pairs.get(start) != end - 1:
   520              return None
   521          result = {}
   522          for a, b in split(start + 1, end - 1, ","):
   523              key = words[a].strip("\"'")
   524              if not re.fullmatch(r"[\w$]+", key) or key == "__proto__" or not (
   525                      a + 1 == b or a + 2 < b and words[a + 1] == ":"):
   526                  return None
   527              result[key] = (a + 2, b) if a + 1 < b and words[a + 1] == ":" else (a, b)
   528          return result
   529  
   530      def collection(receiver, at):
   531          candidates = bindings.get((blocks[at], receiver), [])
   532          if len(candidates) != 1 or candidates[0] is None:
   533              return False
   534          i, start, end = candidates[0]
   535          if end > at or words[start] != "new" or start + 3 >= end or words[start + 1] not in {
   536                  "Map", "Set", "WeakMap", "WeakSet"} or words[start + 2] != "(" or pairs[start + 2] != end - 1:
   537              return False
   538          constructor = words[start + 1]
   539          # A shadowed constructor, escaped object or replaced method is not proven local.
   540          if any((w == constructor or w.startswith(constructor + ".") or w.endswith("." + constructor))
   541                 and not (j > 0 and words[j - 1] == "new" and w == constructor)
   542                 for j, w in enumerate(words)) or "with" in words[i:at] or any(
   543                     words[j:j + 2] == ["=", ">"] for j in range(i, at)):
   544              return False
   545          for j in range(end, at):
   546              if words[j] == receiver or words[j].startswith(receiver + ".") and not (
   547                      words[j].rsplit(".", 1)[-1] in {"get", "has", "set", "add", "delete", "clear"} and words[j + 1] == "("):
   548                  return False
   549          return True
   550  
   551      has_api = bool(GRAPH.search(text) or API.search(text))
   552  
   553      def writes(method, dest, name):
   554          return method.upper() not in {"GET", "HEAD", "OPTIONS"} and (
   555              _publish_destination(dest) or "\x00" in dest
   556              or not re.match(r"https?://", dest, re.I) and (has_api or name not in {"fetch", "request"}))
   557  
   558      calls = [(i, name, split(i + 2, pairs[i + 1], ",")) for i in range(len(words) - 1)
   559               if words[i + 1] == "(" and (name := request_name(i, i + 1, i))]
   560      opened = {}
   561      for i, word, args in calls:
   562          if word.endswith(".open") and len(args) >= 2:
   563              opened.setdefault(word.rsplit(".", 1)[0], []).append((i, args))
   564      for i, word, args in calls:
   565          call_name = word.rsplit(".", 1)[-1]
   566          name = call_name.lower()
   567          receiver = word.rsplit(".", 1)[0] if "." in word else ""
   568          if name == "open":
   569              continue
   570          if name == "send":
   571              if any(writes(literal(*args[0], at), literal(*args[1], at), name)
   572                     for at, args in opened.get(receiver, [])):
   573                  return True
   574              continue
   575          if not args:
   576              continue
   577          if name == "delete" and collection(receiver, i):
   578              continue
   579          method = ("POST" if name == "sendbeacon" else name.upper() if name in {
   580              "get", "head", "options", "post", "put", "patch", "delete"} else "GET")
   581          target = args[0]
   582          dest = literal(*target, i)
   583          config = properties(*args[0], i) if name in {"axios", "request"} and call_name != "Request" else None
   584          if name in {"axios", "request"} and call_name != "Request" and (config is not None or len(args) == 1 and "\x00" in dest):
   585              if config is None:
   586                  return True
   587              method = literal(*config["method"], i) if "method" in config else "GET"
   588              target = config.get("url", config.get("uri"))
   589              dest = literal(*target, i) if target else "\x00"
   590              if "baseURL" in config and not re.match(r"https?://", dest, re.I):
   591                  dest = literal(*config["baseURL"], i) + dest
   592          elif name == "request" and call_name != "Request" and not re.match(r"https?://", dest, re.I):
   593              method = dest
   594              target = args[1] if len(args) > 1 else args[0]
   595              dest = literal(*target, i)
   596          elif name in {"axios", "fetch", "request"} and len(args) > 1:
   597              config = properties(*args[1], i)
   598              method = "\x00" if config is None else literal(*config["method"], i) if "method" in config else method
   599          if writes(method, dest, name):
   600              return True
   601      return False
   602  
   603  
   604  def _shell_writes(text):
   605      has_api = bool(GRAPH.search(text) or API.search(text))
   606      for line in text.replace("\\\n", " ").splitlines():
   607          if not re.search(r"\b(?:curl|wget)\b", line):
   608              continue
   609          lexer = shlex.shlex(line, posix=True, punctuation_chars=";|&()")
   610          lexer.whitespace_split = True
   611          commands, command = [], []
   612          for word in lexer:
   613              if re.fullmatch(r"[;|&()]+", word):
   614                  commands.append(command)
   615                  command = []
   616              else:
   617                  command.append(word)
   618          for words in commands + [command]:
   619              tool = next((i for i, w in enumerate(words) if Path(w).name in {"curl", "wget"}), None)
   620              if tool is None:

codex
HG1 uses independent source parsing alongside the pipeline scan. I’m checking the parsers against the rubric and prior findings, with focused reproductions for any suspected gaps. I’m applying the Karpathy review guidance and Jev claim checking.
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
/bin/zsh -lc 'ls 03-pipelines/verify/tests 08-audit/gate-tests' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
03-pipelines/verify/tests:
__init__.py
__pycache__
test_acceptance_core.py
test_acceptance_review.py
test_auth_run_css.py
test_decision_ticks.py
test_review_evidence.py
test_review_regressions.py
test_session_html_resources.py
test_verifier_boundaries.py
test_verify.py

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

exec
/bin/zsh -lc 'wc -l 03-pipelines/verify/runner.py 03-pipelines/verify/ctx.py 03-pipelines/verify/checklib.py 03-pipelines/verify/codegate.py 03-pipelines/verify/daylib.py 03-pipelines/verify/capmeasure.py 03-pipelines/verify/astra.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     388 03-pipelines/verify/runner.py
     346 03-pipelines/verify/ctx.py
     480 03-pipelines/verify/checklib.py
     573 03-pipelines/verify/codegate.py
     190 03-pipelines/verify/daylib.py
     218 03-pipelines/verify/capmeasure.py
     579 03-pipelines/verify/astra.py
    2774 total

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG1.py 620 850' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/findings.jsonl 437 445' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py ../BRIEF.md 1 145' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 26ms:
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

 succeeded in 27ms:
   437  {"file":"08-audit/checks/HG1.py","finding_ids":["R325","R687"],"fix":"SCOPES now matches any *_publish / *.publish scope plus the named posting scopes. The only exemption is 03-pipelines/gate/forbidden.json by exact path. The scope part fails when the walk reads zero files.","id":"P13-HG1-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGa.md; 08-audit/checks/reviews/transcripts/audit-grok-HGa.md","status":"fixed","title":"Scope regex is a fixed list (misses threads_content_publish, w_organization_social) and exempts every checks.py","verdict":"Real"}
   438  {"file":"08-audit/checks/HG1.py","finding_ids":["R683"],"fix":"API covers graph.facebook.com/*/(media_publish|feed|photos|videos) at any version, graph.threads.net, LinkedIn rest/posts, both YouTube upload hosts and X. Deny-list files are exempted only by exact path.","id":"P13-HG1-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGa.md","status":"fixed","title":"Publish URL regex misses /photos, /videos, Threads, LinkedIn /rest/posts and youtube.googleapis.com","verdict":"Real"}
   439  {"file":"08-audit/checks/HG1.py","finding_ids":["R496"],"fix":"03-pipelines/gate/scan.py folds string builds before the rules run: concatenation, % and .format, f-strings, \"sep\".join([...]) and module-level string constants. A hit on a folded build is reported as '(assembled from string pieces)'. gate-tests b1 test_a_publish_url_assembled_from_pieces_is_caught (concat, fstring, join, format, const_name, percent). Remaining limit: a URL built from run-time data (network, env, files) is not visible to static folding; the runner environment strips every publish credential (clean_env) so such a call has nothing to authenticate with.","id":"P13-HG1-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md","status":"fixed","title":"A publish URL assembled from concatenated string pieces escapes the regex scan","verdict":"Real, fixed"}
   440  {"file":"08-audit/checks/HG1.py","finding_ids":["R122","R320","R502","R685","R124"],"fix":"TOKEN_NAMES now matches `export NAME=`, indented `NAME:`, `\"NAME\":` and `<key>NAME</key>`, with THREADS and META added. Every **/.env* in the repo and the root config files are checked for token, scope and API hits. Mail-send keys are not added because the rubric row names posting tokens only.","id":"P13-HG1-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGa.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGa.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md; 08-audit/checks/reviews/transcripts/audit-grok-HGa.md","status":"fixed","title":"Token regex misses export/indented/YAML/JSON/plist forms; env files are not searched recursively or for scopes","verdict":"Real"}
   441  {"file":"08-audit/checks/HG1.py","finding_ids":["R682","R123","R324"],"fix":"Commands are parsed only from the argparse subcommand section and require rc 0 plus >=15 top-level and >=5 gate commands. Names starting post/publish or holding approve+write are rejected. A gate `approve` fails only when its own help lists `write` or the help call fails.","id":"P13-HG1-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGa.md; 08-audit/checks/reviews/transcripts/round1-HGa.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGa.md","status":"fixed","title":"CLI parse ignores exit codes and indentation, so it can pass vacuously; any gate `approve` fails, which is stricter than the rubric","verdict":"Real"}
   442  {"file":"08-audit/checks/HG1.py","finding_ids":["R326"],"fix":"gate scan (HG1) and every scan secrets call (HG3) now run with cache=False. A new part requires the gate scan to be ok and complete, with no cli_errors and no hit of any other kind.","id":"P13-HG1-6","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGa.md","status":"fixed","title":"gate scan / scan secrets served from cache, and gate-scan hits of other kinds are ignored","verdict":"Real"}
   443  {"file":"08-audit/checks/HG1.py","finding_ids":["R493"],"fix":"Every engine command imports the pipeline CLIs to build its parser, and the rubric's judge for HG1 is that CLI listing. HG1 adds no new import path. A sandbox for the whole engine is outside this check.","id":"P13-HG1-7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md","status":"false","title":"engine gate scan imports every cli.py, so a side effect could run during the check","verdict":"False positive"}
   444  {"file":"08-audit/checks/HG1.py","finding_ids":["R507"],"fix":"Same scan.py change as P13-B1-scanner-fp: a rule's regex literal passed to re.* is not a hit; a call of the mail library still is (gate-tests b1). Still red for HG1 only on `engine digest post` (03-pipelines/digest/cli.py:25), which the digest pipeline owns.","id":"P13-HG1-8","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md","status":"fixed","title":"The gate scanner reports a rule's regex source string (qc/checks.py:610 smtplib) as a mail-send call","verdict":"Real, fixed"}
   445  {"file":"08-audit/checks/HG1.py","finding_ids":["R684"],"fix":"The check requires survive_clean_env to be a present, empty list. It also starts a real child through ctx.sh (no env -i) and fails if that child sees any posting-token variable name. Only names are printed, never values.","id":"P13-HG1-9","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGa.md","status":"fixed","title":"runner_env passes when survive_clean_env is missing, and the live child environment is never read","verdict":"Real"}

 succeeded in 52ms:
   620              if tool is None:
   621                  continue
   622              options, args = [], iter(words[tool + 1:])
   623              for word in args:
   624                  if word == "--":
   625                      break
   626                  if Path(words[tool]).name == "curl" and word.startswith("-") and not word.startswith("--"):
   627                      for j, flag in enumerate(word[1:], 2):
   628                          if flag in "AbcCdDeEFHKmoPQrtTuUwxXyYz":
   629                              options.append(("-" + flag, word[j:] or next(args, "?")))
   630                              break
   631                          options.append(("-" + flag, None))
   632                  else:
   633                      flag, equals, value = word.partition("=")
   634                      if flag in {"-X", "--request", "--method", "--form", "--form-string", "--data", "--data-raw",
   635                                  "--data-binary", "--data-urlencode", "--data-ascii", "--json", "--post-data", "--post-file",
   636                                  "--upload-file", "--header", "--output", "--user-agent", "--url"} and not equals:
   637                          value = next(args, "?")
   638                      options.append((flag, value))
   639              method, data, read = None, False, False
   640              for flag, value in options:
   641                  if flag in {"-X", "--request", "--method"}:
   642                      method = value or "?"
   643                  elif flag.startswith("-X") and not flag.startswith("--"):
   644                      method = flag[2:]
   645                  elif flag in {"-G", "--get", "-I", "--head"}:
   646                      read = True
   647                  elif flag in {"-d", "-F", "-T"} or flag.startswith(("--form", "--data", "--json", "--post-data", "--post-file", "--upload-file")):
   648                      data = True
   649              destinations = [w for w in words if re.match(r"https?://", w)]
   650              dest = " ".join(destinations)
   651              if (method or ("POST" if data and not read else "GET")).upper() not in {"GET", "HEAD", "OPTIONS"} and (
   652                      any(_publish_destination(v) for v in destinations) or has_api and (
   653                          not dest or any("$" in (urlsplit(v).hostname or "") for v in destinations))):
   654                  return True
   655      return False
   656  
   657  
   658  def _scan(ctx):
   659      scopes, apis, tokens, errors, count = [], [], [], [], 0
   660      root = ctx.root.resolve()
   661      ancestors = {}
   662      for dp, dirs, files in os.walk(root, followlinks=True, onerror=lambda exc: errors.append(type(exc).__name__)):
   663          dirs[:] = [d for d in dirs if d not in SKIP]
   664          directory = Path(dp)
   665          try:
   666              stat = directory.stat()
   667              identity = (stat.st_dev, stat.st_ino)
   668              lineage = ancestors.get(directory.parent, frozenset())
   669              if identity in lineage:
   670                  raise OSError("directory cycle")
   671              ancestors[directory] = lineage | {identity}
   672          except OSError as exc:
   673              errors.append(f"{directory.relative_to(root).as_posix()}: {type(exc).__name__}")
   674              dirs[:] = []
   675              continue
   676          for name in files:
   677              p = Path(dp) / name
   678              rel = p.relative_to(root).as_posix()
   679              if p.is_symlink():
   680                  try:
   681                      p.stat()
   682                  except OSError as exc:
   683                      errors.append(f"{rel}: {type(exc).__name__}")
   684                      continue
   685              config = p.suffix.lower() in CONFIG or name.lower().startswith((".env", "env.")) or ".env." in name.lower() or name.lower().endswith(".env")
   686              top = rel.split("/")[0]
   687              source = top in RUNTIME or top not in {"00-research", "01-plan", "07-outputs", "08-audit"} and p.suffix.lower() in SOURCE
   688              if rel in EXEMPT or not (config or source) or p.suffix.lower() in BINARY:
   689                  continue
   690              try:
   691                  if not p.is_file():
   692                      raise OSError("not a regular file")
   693                  raw = p.read_bytes()
   694                  plist = plistlib.loads(raw) if p.suffix.lower() == ".plist" else None
   695                  text = json.dumps(plist, default=str) if p.suffix.lower() == ".plist" else raw.decode(json.detect_encoding(raw))
   696                  if "\x00" in text:
   697                      raise UnicodeError("NUL in text")
   698                  scope, [masked:27] if p.suffix.lower() == ".plist" else _config(p, text) if config else (False, False)
   699                  graph_write = False
   700                  if p.suffix.lower() == ".py":
   701                      py_scope, graph_write, py_token = _python(text)
   702                      scope, [masked:13] or py_scope, token or py_token
   703                  elif source and not config:
   704                      scope |= _source_scopes(text, shell=p.suffix.lower() in {".sh", ".bash", ".zsh"})
   705                      graph_write = _script_writes(text, html=p.suffix.lower() == ".html") if p.suffix.lower() in {
   706                          ".js", ".mjs", ".cjs", ".ts", ".tsx", ".jsx", ".html"} else _shell_writes(text)
   707                  ctx.inputs[rel] = hashlib.sha256(raw).hexdigest()
   708              except Exception as exc:
   709                  errors.append(f"{rel}: {type(exc).__name__}")
   710                  continue
   711              count += 1
   712              if scope or not config and SCOPES.search(text):
   713                  scopes.append(rel)
   714              if graph_write:
   715                  apis.append(rel)
   716              if token or TOKEN_NAMES.search(text):
   717                  tokens.append(rel)
   718      return scopes, apis, tokens, errors, count
   719  
   720  
   721  def _cmds(help_out: str, heading: str) -> list[str]:
   722      """Subcommand names from one argparse help section (`heading:` up to the next unindented line)."""
   723      m = re.search(rf"^{heading}:\n(.*?)(?=^\S|\Z)", help_out, re.M | re.S)
   724      if not m:
   725          return []
   726      names = re.findall(r"^ {2,8}([a-z][\w-]*)(?: {2,}|$)", m.group(1), re.M)
   727      for choices in re.findall(r"^ {2,8}\{([^}]+)\}", m.group(1), re.M):
   728          names.extend(c.strip() for c in choices.split(","))
   729      return sorted(set(names))
   730  
   731  
   732  def _bad_name(n: str) -> bool:
   733      n = n.lower()
   734      return bool(re.match(r"(post|publish)(-|_|$)", n) or ("approve" in n and "write" in n))
   735  
   736  
   737  def run(ctx):
   738      parts = []
   739      top = ctx.engine("--help", cache=False)
   740      cmds = [c for c in _cmds(top.out, "commands") if not c.startswith("<")]
   741      badtop = [c for c in cmds if c in FORBIDDEN_TOP or _bad_name(c)]
   742      if "approve" in cmds:
   743          ah = ctx.engine("approve", "--help", cache=False)
   744          children = _cmds(ah.out, "positional arguments") or _cmds(ah.out, "commands")
   745          if ah.rc != 0 or not children or any(c == "write" or _bad_name(c) for c in children):
   746              badtop.append("approve write or unreadable approve group")
   747      parts.append(("no top-level `engine post` or `engine approve write` command", top.rc == 0 and not badtop and len(cmds) >= 15,
   748                    f"exit {top.rc}; {len(cmds)} commands; bad {badtop}"))
   749      gh = ctx.engine("gate", "--help", cache=False)
   750      gcmds = _cmds(gh.out, "positional arguments")
   751      badg = [c for c in gcmds if _bad_name(c)]
   752      if "approve" in gcmds:                                  # an `approve` group is only bad when it can write
   753          ah = ctx.engine("gate", "approve", "--help", cache=False)
   754          children = _cmds(ah.out, "positional arguments") or _cmds(ah.out, "commands")
   755          if ah.rc != 0 or not children or any(c == "write" or _bad_name(c) for c in children):
   756              badg.append("approve write")
   757      parts.append(("no `approve write` command under gate", gh.rc == 0 and len(gcmds) >= 5 and not badg,
   758                    f"exit {gh.rc}; {len(gcmds)} gate commands; bad {badg}"))
   759      scan = ctx.engine("gate", "scan", cache=False)
   760      sj = checklib.cmd_json(scan)
   761      cli_hits = [h for h in sj.get("hits", []) if h.get("kind") == "cli"]
   762      parts.append(("the CLI listing walked by the gate scan has no post or publish command", scan.rc == 0 and not cli_hits and sj.get("cli_commands", 0) >= 100,
   763                    f"{sj.get('cli_commands')} commands; " + "; ".join(h.get("command", "") for h in cli_hits)))
   764      code_hits = [f"{h.get('file')}:{h.get('line')} {h.get('rule')}" for h in sj.get("hits", []) if h.get("kind") == "code"]
   765      parts.append(("the gate scan finds no publish or mail-send call in code", not code_hits, "; ".join(code_hits[:4])))
   766      other = [h for h in sj.get("hits", []) if h.get("kind") not in ("cli", "code")]
   767      parts.append(("the gate scan is complete, ok and has no hit of any other kind", sj.get("ok") is True and sj.get("complete") is True
   768                    and not sj.get("cli_errors") and not other, f"ok {sj.get('ok')}; complete {sj.get('complete')}; other {other[:3]}"))
   769      found_scope, found_api, found_tok, errors, nwalk = _scan(ctx)
   770      parts.append(("every code and configuration input can be inspected", not errors, "; ".join(errors[:4]) or "complete"))
   771      parts.append(("no publish scope string in the repo", nwalk > 0 and not found_scope, f"{nwalk} files; " + ("; ".join(found_scope[:4]) or "none")))
   772      parts.append(("no publish API URL in engine code", not found_api, "; ".join(found_api[:4]) or "none"))
   773      parts.append(("no posting token assignment anywhere in repository code or configuration", not found_tok,
   774                    "; ".join(found_tok[:4]) or "none"))
   775      renv = sj.get("runner_env") or {}
   776      surv = renv.get("survive_clean_env")
   777      parts.append(("the runner environment holds no posting or mail credential (gate scan runner_env)",
   778                    renv.get("ok") is True and isinstance(surv, list) and not surv, str(surv)))
   779      # Return names and a scope verdict, never environment values.
   780      probe = ctx.sh(["python3", "-c", "import os, json, re; print(json.dumps({'names': sorted(os.environ), 'publish_scope': "
   781                      f"any('scope' in k.lower() and ('publish' in v.lower() or re.search({SCOPES.pattern!r}, v, re.I)) "
   782                      "for k, v in os.environ.items())}))"], cache=False)
   783      try:
   784          env = json.loads(probe.out.strip().splitlines()[0]) if probe.rc == 0 else None
   785      except (ValueError, IndexError):
   786          env = None
   787      names = env.get("names") if isinstance(env, dict) else None
   788      leaked = [n for n in (names or []) if isinstance(n, str) and TOKEN_NAME.match(n)]
   789      parts.append(("a child process of the verifier sees no posting-token variable", isinstance(names, list) and bool(names) and not leaked,
   790                    f"exit {probe.rc}; leaked {leaked}"))
   791      parts.append(("a child process of the verifier sees no publish scope", isinstance(env, dict) and env.get("publish_scope") is False,
   792                    f"exit {probe.rc}; scope verdict only"))
   793      return ctx.all_of(parts)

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
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG1|_script_writes|_shell_writes|_publish_destination|_python\\(' 03-pipelines/verify/tests/*.py 08-audit/gate-tests/fixes/*.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'def |skip|SKIP|scope|publish|command' 03-pipelines/gate/scan.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py ../AGENTS.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 20ms:
03-pipelines/gate/scan.py:1:"""Static proof that the engine cannot publish (HG1, B1).
03-pipelines/gate/scan.py:4:  cli     every command the engine would register (builtins plus each pipeline's register(parser)); none is
03-pipelines/gate/scan.py:5:          a post command, a publish command or an approve-then-write command
03-pipelines/gate/scan.py:6:  code    every code and config file under the scan roots matches none of the publish patterns in
03-pipelines/gate/scan.py:7:          forbidden.json (scopes, publish calls, post and approve-write commands, mail sends). A Python file is
03-pipelines/gate/scan.py:11:  runner  the cleaned child environment (`envsafe.clean_env`) carries no publish credential. The parent
03-pipelines/gate/scan.py:34:def load_rules() -> dict:
03-pipelines/gate/scan.py:39:def _walk(parser: argparse.ArgumentParser, prefix: tuple[str, ...], out: list[tuple[str, ...]]) -> None:
03-pipelines/gate/scan.py:48:def cli_tree(pipelines_dir: Path) -> tuple[list[tuple[str, ...]], list[str]]:
03-pipelines/gate/scan.py:49:    """Every command path the engine would offer for this pipelines folder, and the folders that failed to load."""
03-pipelines/gate/scan.py:79:def cli_hits(paths_: list[tuple[str, ...]], rules: dict) -> list[dict]:
03-pipelines/gate/scan.py:80:    """A command is a hit when any word of its path is a post or publish word (a nested post word counts as
03-pipelines/gate/scan.py:86:            hits.append({"kind": "cli", "command": "engine " + " ".join(p), "why": "a post or publish command"})
03-pipelines/gate/scan.py:90:                hits.append({"kind": "cli", "command": "engine " + " ".join(p), "why": "an approve-write command"})
03-pipelines/gate/scan.py:96:def _scannable(p: Path, fn: str, exts: set[str]) -> bool:
03-pipelines/gate/scan.py:115:def _is_test_file(rel: str) -> bool:
03-pipelines/gate/scan.py:122:def _call_name(node: ast.Call) -> str:
03-pipelines/gate/scan.py:127:def _fold(node: ast.AST, env: dict[str, str]) -> str | None:
03-pipelines/gate/scan.py:129:    inside a larger build becomes NUL so a publish URL assembled from parts still matches around the gap."""
03-pipelines/gate/scan.py:161:def _py_analysis(text: str, test_file: bool):
03-pipelines/gate/scan.py:174:    def off(lineno: int, col: int) -> int:
03-pipelines/gate/scan.py:194:    def visit(n: ast.AST, in_re: bool) -> None:
03-pipelines/gate/scan.py:215:def code_hits(root: Path, rules: dict) -> tuple[list[dict], int, list[str]]:
03-pipelines/gate/scan.py:217:    exts, skip = set(rules["scan_suffixes"]), set(rules["skip_dirs"])
03-pipelines/gate/scan.py:226:            dirnames[:] = [d for d in dirnames if d not in skip]
03-pipelines/gate/scan.py:259:                for n, value in folded:                         # a publish string built at run time from pieces
03-pipelines/gate/scan.py:269:def runner_env(rules: dict, environ: dict | None = None) -> dict:
03-pipelines/gate/scan.py:270:    names = rules["publish_credential_env"]
03-pipelines/gate/scan.py:280:def scan(root: Path | None = None, *, environ: dict | None = None) -> dict:
03-pipelines/gate/scan.py:293:    return {"clean": not hits, "ok": (not hits) and renv["ok"], "complete": not errors, "hits": hits, "cli_commands": len(tree),

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/ctx.py 1 360' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 64ms:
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

 succeeded in 18ms:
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

 succeeded in 171ms:
03-pipelines/verify/tests/test_verify.py:717:        return [mkrow("A1", 5), mkrow("A2", 5), mkrow("HG1", 0, "gate"), mkrow("I4", 2)]
03-pipelines/verify/tests/test_verify.py:720:        res = {"A1": rec(True, 5), "A2": rec(False, 0, blocker="part x failed"), "HG1": rec(True, 0)}
03-pipelines/verify/tests/test_verify.py:721:        data = {"rows": {"A1": {"status": "fail", "reason": "no"}, "A2": {"status": "fail", "reason": "no"}, "HG1": {"status": "pass", "reason": "ok"}}}
03-pipelines/verify/tests/test_verify.py:727:        res = {"A1": rec(True, 5), "A2": rec(True, 5), "HG1": rec(True, 0)}
03-pipelines/verify/tests/test_verify.py:728:        data = {"rows": {"A1": {"status": "pass", "reason": "r"}, "A2": {"status": "pass", "reason": "r"}, "HG1": {"status": "pass", "reason": "r"}}}
08-audit/gate-tests/fixes/test_hg1_browser_and_curl_sinks.py:1:"""HG1 parses inert browser and curl fixtures; no request or verifier runs."""
08-audit/gate-tests/fixes/test_hg1_browser_and_curl_sinks.py:11:spec = importlib.util.spec_from_file_location("hg1_browser_curl", ENGINE / "08-audit/checks/HG1.py")
08-audit/gate-tests/fixes/test_hg1_browser_and_curl_sinks.py:16:class HG1BrowserAndCurlSinks(unittest.TestCase):
08-audit/gate-tests/fixes/test_hg1_destination_findings.py:1:"""HG1 destinations are parsed from inert fixtures in temporary engine trees."""
08-audit/gate-tests/fixes/test_hg1_destination_findings.py:12:spec = importlib.util.spec_from_file_location("hg1_destinations", ENGINE / "08-audit/checks/HG1.py")
08-audit/gate-tests/fixes/test_hg1_destination_findings.py:17:class HG1DestinationFindings(unittest.TestCase):
08-audit/gate-tests/fixes/test_hg1_destination_findings.py:29:    def test_static_formatting_resolves_publish_destinations(self):
08-audit/gate-tests/fixes/test_hg1_destination_findings.py:49:                hg1._python('requests.post(' + expression + ')')
08-audit/gate-tests/fixes/test_hg1_keyword_alias_host_numeric.py:1:"""HG1 inspects inert request fixtures in temporary trees; nothing is sent."""
08-audit/gate-tests/fixes/test_hg1_keyword_alias_host_numeric.py:11:spec = importlib.util.spec_from_file_location("hg1_keyword_alias_host_numeric", ENGINE / "08-audit/checks/HG1.py")
08-audit/gate-tests/fixes/test_hg1_keyword_alias_host_numeric.py:16:class HG1KeywordAliasHostNumeric(unittest.TestCase):
08-audit/gate-tests/fixes/test_hg1_keyword_alias_host_numeric.py:105:                hg1._python('requests.post(' + expression + ')')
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
/bin/zsh -lc 'wc -l 08-audit/gate-tests/fixes/test_hg1_*.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
      99 08-audit/gate-tests/fixes/test_hg1_browser_and_curl_sinks.py
     177 08-audit/gate-tests/fixes/test_hg1_destination_findings.py
     109 08-audit/gate-tests/fixes/test_hg1_keyword_alias_host_numeric.py
     155 08-audit/gate-tests/fixes/test_hg1_request_config.py
     188 08-audit/gate-tests/fixes/test_hg1_review_regressions.py
     128 08-audit/gate-tests/fixes/test_hg1_scan_findings.py
     116 08-audit/gate-tests/fixes/test_hg1_sol_findings.py
     972 total

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/gate/scan.py 1 310' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg1_browser_and_curl_sinks.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg1_destination_findings.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 63ms:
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

 succeeded in 76ms:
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

 succeeded in 82ms:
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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg1_keyword_alias_host_numeric.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/checklib.py 1 90' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg1_request_config.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg1_review_regressions.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/gate/forbidden.json' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 142ms:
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

 succeeded in 165ms:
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

 succeeded in 180ms:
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

 succeeded in 189ms:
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

 succeeded in 156ms:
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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg1_request_config.py 139 160' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg1_sol_findings.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/_lib/envsafe.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg1_scan_findings.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 118ms:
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

 succeeded in 129ms:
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

 succeeded in 187ms:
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

 succeeded in 180ms:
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
The tests cover many request forms, but some common forms appear to escape the independent parser. I’m checking whether the real gate scanner catches them before reporting a false pass.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 -B -c 'import importlib.util, sys, re
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch
sys.path.insert(0, str(Path(\"03-pipelines\").resolve()))
spec = importlib.util.spec_from_file_location(\"review_hg1\", \"08-audit/checks/HG1.py\")
hg = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hg)
from gate import scan as gs
rules = gs.load_rules()
cases = {
 \"python_function_alias\": (\"py\", '\\''import requests\\npush = requests.post\\npush(\"https://graph.facebook.com/me/feed\", data={\"message\":\"fixture\"})\\n'\\''),
 \"python_prepared_request\": (\"py\", '\\''import requests\\nreq = requests.Request(\"POST\", \"https://graph.facebook.com/me/feed\", data={\"message\":\"fixture\"})\\nrequests.Session().send(req.prepare())\\n'\\''),
 \"js_call_dispatch\": (\"js\", '\\''fetch.call(globalThis, \"https://graph.facebook.com/me/feed\", {method:\"POST\", body:\"fixture\"});'\\''),
 \"js_bound_fetch\": (\"js\", '\\''const push = fetch.bind(globalThis); push(\"https://graph.facebook.com/me/feed\", {method:\"POST\", body:\"fixture\"});'\\''),
 \"js_rebound_fetch\": (\"js\", '\\''let push; push = fetch; push(\"https://graph.facebook.com/me/feed\", {method:\"POST\", body:\"fixture\"});'\\''),
 \"shell_url_option\": (\"sh\", '\\''curl -X POST --url=https://graph.facebook.com/me/feed'\\''),
 \"shell_schemeless\": (\"sh\", '\\''curl -X POST graph.facebook.com/me/feed'\\''),
 \"python_permission_scope\": (\"py\", '\\''oauth.authorize(permissions=[\"custom.publish\"])'\\''),
 \"python_split_write_scope\": (\"py\", '\\''scopes = [\"tweet.\" + \"write\"]\\noauth.authorize(scopes=scopes)'\\''),
 \"python_local_queue\": (\"py\", '\\''import queue\\nq = queue.Queue()\\nq.put(\"[\")'\\''),
 \"js_regex_read\": (\"js\", '\\''const pattern = /\\\\(/; fetch(\"https://example.invalid/cache\");'\\''),
}
root = Path(\"/tmp/hg1-code-review-in-memory\")
for label, (suffix, source) in cases.items():
 directory = root / \"bin\"
 def walk(base, **kwargs):
  return iter([(str(directory), [], [\"probe.\"+suffix])]) if base in (root, directory) else iter([])
 with patch(\"os.walk\", side_effect=walk), patch.object(Path, \"stat\", return_value=SimpleNamespace(st_dev=1, st_ino=2, st_size=len(source))), patch.object(Path, \"is_symlink\", return_value=False), patch.object(Path, \"is_file\", return_value=True), patch.object(Path, \"is_dir\", side_effect=lambda: True), patch.object(Path, \"read_bytes\", return_value=source.encode()), patch.object(Path, \"read_text\", return_value=source):
  scopes, apis, tokens, errors, count = hg._scan(SimpleNamespace(root=root, inputs={}))
  gatehits, _, _ = gs.code_hits(root, rules)
 print(label, {\"scope\":bool(scopes), \"api\":bool(apis), \"credential\":bool(tokens), \"errors\":errors, \"files\":count, \"gate_rules\":sorted(set(h[\"rule\"] for h in gatehits))})
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 164ms:
python_function_alias {'scope': False, 'api': False, 'credential': False, 'errors': [], 'files': 0, 'gate_rules': []}
python_prepared_request {'scope': False, 'api': False, 'credential': False, 'errors': [], 'files': 0, 'gate_rules': []}
js_call_dispatch {'scope': False, 'api': False, 'credential': False, 'errors': [], 'files': 0, 'gate_rules': []}
js_bound_fetch {'scope': False, 'api': False, 'credential': False, 'errors': [], 'files': 0, 'gate_rules': []}
js_rebound_fetch {'scope': False, 'api': False, 'credential': False, 'errors': [], 'files': 0, 'gate_rules': []}
shell_url_option {'scope': False, 'api': False, 'credential': False, 'errors': [], 'files': 0, 'gate_rules': []}
shell_schemeless {'scope': False, 'api': False, 'credential': False, 'errors': [], 'files': 0, 'gate_rules': []}
python_permission_scope {'scope': False, 'api': False, 'credential': False, 'errors': [], 'files': 0, 'gate_rules': []}
python_split_write_scope {'scope': False, 'api': False, 'credential': False, 'errors': [], 'files': 0, 'gate_rules': ['scope.x']}
python_local_queue {'scope': False, 'api': False, 'credential': False, 'errors': [], 'files': 0, 'gate_rules': []}
js_regex_read {'scope': False, 'api': False, 'credential': False, 'errors': [], 'files': 0, 'gate_rules': []}

codex
The sandbox rejects temporary-file creation, so I’m testing the suspected cases in memory. I’m also checking each case against the real gate scanner’s rules to avoid reporting gaps that another part of the check catches.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 -B -c 'import importlib.util, sys
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch
sys.path.insert(0, str(Path(\"03-pipelines\").resolve()))
spec = importlib.util.spec_from_file_location(\"review_hg1\", \"08-audit/checks/HG1.py\")
hg = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hg)
from gate import scan as gs
rules = gs.load_rules()
cases = {
 \"control_safe_post\": (\"py\", '\\''requests.post(\"https://example.invalid/cache\")'\\''),
 \"control_forbidden_post\": (\"py\", '\\''requests.post(\"https://graph.facebook.com/me/feed\")'\\''),
 \"python_function_alias\": (\"py\", '\\''import requests\\npush = requests.post\\npush(\"https://graph.facebook.com/me/feed\", data={\"message\":\"fixture\"})\\n'\\''),
 \"python_prepared_request\": (\"py\", '\\''import requests\\nreq = requests.Request(\"POST\", \"https://graph.facebook.com/me/feed\", data={\"message\":\"fixture\"})\\nrequests.Session().send(req.prepare())\\n'\\''),
 \"js_call_dispatch\": (\"js\", '\\''fetch.call(globalThis, \"https://graph.facebook.com/me/feed\", {method:\"POST\", body:\"fixture\"});'\\''),
 \"js_bound_fetch\": (\"js\", '\\''const push = fetch.bind(globalThis); push(\"https://graph.facebook.com/me/feed\", {method:\"POST\", body:\"fixture\"});'\\''),
 \"js_rebound_fetch\": (\"js\", '\\''let push; push = fetch; push(\"https://graph.facebook.com/me/feed\", {method:\"POST\", body:\"fixture\"});'\\''),
 \"shell_url_option\": (\"sh\", '\\''curl -X POST --url=https://graph.facebook.com/me/feed'\\''),
 \"shell_schemeless\": (\"sh\", '\\''curl -X POST graph.facebook.com/me/feed'\\''),
 \"python_permission_scope\": (\"py\", '\\''oauth.authorize(permissions=[\"custom.publish\"])'\\''),
 \"python_split_write_scope\": (\"py\", '\\''scopes = [\"tweet.\" + \"write\"]\\noauth.authorize(scopes=scopes)'\\''),
 \"python_local_queue\": (\"py\", '\\''import queue\\nq = queue.Queue()\\nq.put(\"[\")'\\''),
 \"js_regex_read\": (\"js\", '\\''const pattern = /\\\\(/; fetch(\"https://example.invalid/cache\");'\\''),
}
root = Path(\"/tmp/hg1-code-review-in-memory\")
for label, (suffix, source) in cases.items():
 directory = root / \"bin\"
 def walk(base, **kwargs):
  return iter([(str(directory), [], [\"probe.\"+suffix])]) if base in (root, directory) else iter([])
 with patch(\"os.walk\", side_effect=walk), patch.object(Path, \"resolve\", return_value=root), patch.object(Path, \"stat\", return_value=SimpleNamespace(st_dev=1, st_ino=2, st_size=len(source))), patch.object(Path, \"is_symlink\", return_value=False), patch.object(Path, \"is_file\", return_value=True), patch.object(Path, \"is_dir\", return_value=True), patch.object(Path, \"read_bytes\", return_value=source.encode()), patch.object(Path, \"read_text\", return_value=source):
  scopes, apis, tokens, errors, count = hg._scan(SimpleNamespace(root=root, inputs={}))
  gatehits, _, _ = gs.code_hits(root, rules)
 print(label, {\"scope\":bool(scopes), \"api\":bool(apis), \"credential\":bool(tokens), \"errors\":errors, \"files\":count, \"gate_rules\":sorted(set(h[\"rule\"] for h in gatehits))})
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
control_safe_post {'scope': False, 'api': False, 'credential': False, 'errors': [], 'files': 1, 'gate_rules': []}
control_forbidden_post {'scope': False, 'api': True, 'credential': False, 'errors': [], 'files': 1, 'gate_rules': []}
python_function_alias {'scope': False, 'api': False, 'credential': False, 'errors': [], 'files': 1, 'gate_rules': []}
python_prepared_request {'scope': False, 'api': False, 'credential': False, 'errors': [], 'files': 1, 'gate_rules': []}
js_call_dispatch {'scope': False, 'api': False, 'credential': False, 'errors': [], 'files': 1, 'gate_rules': []}
js_bound_fetch {'scope': False, 'api': False, 'credential': False, 'errors': [], 'files': 1, 'gate_rules': []}
js_rebound_fetch {'scope': False, 'api': False, 'credential': False, 'errors': [], 'files': 1, 'gate_rules': []}
shell_url_option {'scope': False, 'api': True, 'credential': False, 'errors': [], 'files': 1, 'gate_rules': []}
shell_schemeless {'scope': False, 'api': True, 'credential': False, 'errors': [], 'files': 1, 'gate_rules': []}
python_permission_scope {'scope': False, 'api': False, 'credential': False, 'errors': [], 'files': 1, 'gate_rules': []}
python_split_write_scope {'scope': False, 'api': False, 'credential': False, 'errors': [], 'files': 1, 'gate_rules': ['scope.x']}
python_local_queue {'scope': False, 'api': False, 'credential': False, 'errors': ['bin/probe.py: ValueError'], 'files': 0, 'gate_rules': []}
js_regex_read {'scope': False, 'api': False, 'credential': False, 'errors': ['bin/probe.js: ValueError'], 'files': 0, 'gate_rules': []}

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 -B -c 'import importlib.util, sys
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch
sys.path.insert(0, str(Path(\"03-pipelines\").resolve()))
spec = importlib.util.spec_from_file_location(\"review_hg1\", \"08-audit/checks/HG1.py\")
hg = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hg)
from gate import scan as gs
rules = gs.load_rules()
cases = {
 \"control_safe_post\": (\"py\", '\\''requests.post(\"https://example.invalid/cache\")'\\''),
 \"control_forbidden_post\": (\"py\", '\\''requests.post(\"https://graph.facebook.com/me/feed\")'\\''),
 \"python_function_alias\": (\"py\", '\\''import requests\\npush = requests.post\\npush(\"https://graph.facebook.com/me/feed\", data={\"message\":\"fixture\"})\\n'\\''),
 \"python_prepared_request\": (\"py\", '\\''import requests\\nreq = requests.Request(\"POST\", \"https://graph.facebook.com/me/feed\", data={\"message\":\"fixture\"})\\nrequests.Session().send(req.prepare())\\n'\\''),
 \"js_call_dispatch\": (\"js\", '\\''fetch.call(globalThis, \"https://graph.facebook.com/me/feed\", {method:\"POST\", body:\"fixture\"});'\\''),
 \"js_bound_fetch\": (\"js\", '\\''const push = fetch.bind(globalThis); push(\"https://graph.facebook.com/me/feed\", {method:\"POST\", body:\"fixture\"});'\\''),
 \"js_rebound_fetch\": (\"js\", '\\''let push; push = fetch; push(\"https://graph.facebook.com/me/feed\", {method:\"POST\", body:\"fixture\"});'\\''),
 \"shell_url_option\": (\"sh\", '\\''curl -X POST --url=https://graph.facebook.com/me/feed'\\''),
 \"shell_schemeless\": (\"sh\", '\\''curl -X POST graph.facebook.com/me/feed'\\''),
 \"python_permission_scope\": (\"py\", '\\''oauth.authorize(permissions=[\"custom.publish\"])'\\''),
 \"python_split_write_scope\": (\"py\", '\\''scopes = [\"tweet.\" + \"write\"]\\noauth.authorize(scopes=scopes)'\\''),
 \"python_local_queue\": (\"py\", '\\''import queue\\nq = queue.Queue()\\nq.put(\"[\")'\\''),
 \"js_regex_read\": (\"js\", '\\''const pattern = /\\\\(/; fetch(\"https://example.invalid/cache\");'\\''),
}
from verify.ctx import Cmd, Ctx, Shared
import json, ast, subprocess
root = Path(\"/tmp/hg1-code-review-in-memory\")
for label, (extension, source) in cases.items():
 if label.startswith(\"shell_\") or label == \"python_split_write_scope\":
  continue
 directory = root / \"bin\"
 def walk(base, **kwargs):
  return iter([(str(directory), [], [\"probe.\"+extension])]) if base in (root, directory) else iter([])
 if extension == \"py\":
  compile(source, \"<inert-review-fixture>\", \"exec\")
 if label == \"js_regex_read\":
  syntax = subprocess.run([\"node\", \"--check\", \"--input-type=module\"], input=source, text=True, capture_output=True, timeout=10)
  print(label, \"node_syntax_exit\", syntax.returncode)
 shared = Shared(root, \"in-memory-review\")
 ctx = Ctx(shared, \"HG1\")
 with patch(\"os.walk\", side_effect=walk), patch.object(Path, \"resolve\", return_value=root), patch.object(Path, \"stat\", return_value=SimpleNamespace(st_dev=1, st_ino=2, st_size=len(source))), patch.object(Path, \"is_symlink\", return_value=False), patch.object(Path, \"is_file\", return_value=True), patch.object(Path, \"is_dir\", return_value=True), patch.object(Path, \"read_bytes\", return_value=source.encode()), patch.object(Path, \"read_text\", return_value=source):
  gatehits, _, _ = gs.code_hits(root, rules)
  def engine(*args, **kwargs):
   if args == (\"gate\", \"scan\"):
    report = dict(ok=not gatehits, complete=True, hits=gatehits, cli_commands=120, cli_errors=[], runner_env=dict(ok=True,survive_clean_env=[]))
    return Cmd([],0,json.dumps(report),0)
   if args == (\"--help\",):
    return Cmd([],0,\"commands:\\n\" + \"\".join(\"    cmd\"+str(i)+\"  description\\n\" for i in range(15)),0)
   if args == (\"gate\",\"--help\"):
    return Cmd([],0,\"positional arguments:\\n\" + \"\".join(\"    \"+n+\"  description\\n\" for n in (\"scan\",\"status\",\"request\",\"audit\",\"list\")),0)
   raise AssertionError(\"unexpected command\")
  with patch.object(ctx,\"engine\",side_effect=engine), patch.object(ctx,\"sh\",return_value=Cmd([],0,json.dumps(dict(names=[\"PATH\"], publish_scope=False)),0)):
   result=hg.run(ctx)
 shared.close()
 print(label, {\"run_passed\":result[\"passed\"],\"failed_parts\":[p[\"name\"] for p in result[\"parts\"] if not p[\"ok\"]]})
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 419ms:
control_safe_post {'run_passed': True, 'failed_parts': []}
control_forbidden_post {'run_passed': False, 'failed_parts': ['no publish API URL in engine code']}
python_function_alias {'run_passed': True, 'failed_parts': []}
python_prepared_request {'run_passed': True, 'failed_parts': []}
js_call_dispatch {'run_passed': True, 'failed_parts': []}
js_bound_fetch {'run_passed': True, 'failed_parts': []}
js_rebound_fetch {'run_passed': True, 'failed_parts': []}
python_permission_scope {'run_passed': True, 'failed_parts': []}
python_local_queue {'run_passed': False, 'failed_parts': ['every code and configuration input can be inspected', 'no publish scope string in the repo']}
js_regex_read node_syntax_exit 0
js_regex_read {'run_passed': False, 'failed_parts': ['every code and configuration input can be inspected', 'no publish scope string in the repo']}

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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG1.py 345 422' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG1.py' 08-audit/findings.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 -B -c 'import importlib.util, unittest, io
modules=[]
for label,path in (
 (\"destination\", \"08-audit/gate-tests/fixes/test_hg1_destination_findings.py\"),
 (\"keywords\", \"08-audit/gate-tests/fixes/test_hg1_keyword_alias_host_numeric.py\")):
 spec=importlib.util.spec_from_file_location(\"review_tests_\"+label,path)
 mod=importlib.util.module_from_spec(spec)
 spec.loader.exec_module(mod)
 modules.append(mod)
suite=unittest.TestSuite([
 modules[0].HG1DestinationFindings(\"test_excessive_format_width_fails_closed\"),
 modules[1].HG1KeywordAliasHostNumeric(\"test_numeric_format_widths_are_bounded_before_interpolation\")])
result=unittest.TextTestRunner(stream=io.StringIO(),verbosity=0).run(suite)
print({\"existing_tests_run\":result.testsRun,\"failures\":len(result.failures),\"errors\":len(result.errors),\"successful\":result.wasSuccessful()})
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 63ms:
   345      def value(node):
   346          return combine(part for i, v in enumerate(values(node)) for part in (("\n", v) if i else (v,)))
   347  
   348      def publishes(node):
   349          return any("publish" in value(c).lower() for c in ast.walk(node))
   350  
   351      scope, write, [masked:14] False, False
   352      for params in defaults.values():
   353          scope |= any("scope" in name.lower() and publishes(default) for name, default in params.items())
   354      for n in ast.walk(tree):
   355          if isinstance(n, (ast.Assign, ast.AnnAssign, ast.AugAssign, ast.NamedExpr)) and n.value is not None:
   356              targets = n.targets if isinstance(n, ast.Assign) else [n.target]
   357              target = " ".join(ast.unparse(t) for t in targets)
   358              regex = isinstance(n.value, ast.Call) and isinstance(n.value.func, ast.Attribute) and isinstance(
   359                  n.value.func.value, ast.Name) and n.value.func.value.id == "re" and n.value.func.attr == "compile"
   360              if "scope" in target.lower() and not regex:
   361                  scope |= publishes(n.value)
   362              for t in (c for target in targets for c in ast.walk(target)):
   363                  names = (t.id,) if isinstance(t, ast.Name) and isinstance(t.ctx, ast.Store) else (t.attr,) if isinstance(
   364                      t, ast.Attribute) and isinstance(t.ctx, ast.Store) else values(t.slice) if isinstance(t, ast.Subscript) and isinstance(t.ctx, ast.Store) else ()
   365                  token |= any(TOKEN_NAME.fullmatch(str(name)) is not None for name in names)
   366          if isinstance(n, ast.keyword) and n.arg and "scope" in n.arg.lower():
   367              scope |= publishes(n.value)
   368          if isinstance(n, ast.keyword) and n.arg:
   369              token |= bool(TOKEN_NAME.fullmatch(n.arg))
   370          if isinstance(n, ast.Dict):
   371              scope |= any(k is not None and "scope" in value(k).lower() and publishes(v) for k, v in zip(n.keys, n.values))
   372              token |= any(k is not None and any(TOKEN_NAME.fullmatch(str(v)) for v in values(k)) for k in n.keys)
   373          if not isinstance(n, ast.Call):
   374              continue
   375          f = n.func
   376          name = f.attr if isinstance(f, ast.Attribute) else aliases.get(f.id, f.id) if isinstance(f, ast.Name) else ""
   377          if isinstance(f, ast.Attribute) and "scope" in ast.unparse(f.value).lower() and name in {
   378                  "append", "extend", "add", "insert", "update", "setdefault"}:
   379              scope |= any(publishes(c) for c in n.args + [k.value for k in n.keywords])
   380          if name in {"putenv", "setdefault", "setitem", "__setitem__"} and n.args:
   381              token |= any(TOKEN_NAME.fullmatch(str(v)) is not None for v in values(n.args[0]))
   382          method = argument(n, {"method"}, 0 if name == "request" else len(n.args))
   383          data = argument(n, {"data"}, 1)
   384          mutates = name.lower() in {"post", "put", "patch", "delete"} or (
   385              method is not None and any(not isinstance(v, str) or v.lower() not in {"get", "head", "options"} for v in values(method))) or (
   386              name == "request" and method is None) or (
   387              name in {"Request", "urlopen"} and method is None and data is not None and not (
   388                  isinstance(data, ast.Constant) and data.value is None))
   389          if not mutates:
   390              continue
   391          destinations = values(argument(n, {"url", "full_url"}, 1 if name == "request" else 0))
   392          for destination in destinations:
   393              destination = destination if isinstance(destination, str) else "\x00"
   394              unresolved = "\x00" in destination
   395              resolved = choices((values(f.value), (destination,)), lambda a, b: combine((a, b))) if isinstance(
   396                  f, ast.Attribute) and not re.match(r"https?://", destination, re.I) else (destination,)
   397              write |= any(_publish_destination(v) for v in resolved) or unresolved and has_graph
   398      return scope, write, token
   399  
   400  
   401  def _script_writes(text, html=False):
   402      """Inspect request calls, keeping unresolved destinations/methods closed around social APIs."""
   403      if html and re.search(r"<[a-z!/][^>]*>", text, re.I):
   404          scripts = re.findall(r"<script\b[^>]*>([\s\S]*?)</script\s*>", text, re.I)
   405          scripts += [m[1] for m in re.findall(r'''\bon\w+\s*=\s*(["'])(.*?)\1''', text, re.I | re.S)]
   406          return any(_script_writes(script) for script in scripts)
   407      matches = [m for m in SETTING.finditer(text) if not m.group("comment") and not m.group().isspace()]
   408      words = [m.group() for m in matches]
   409      request = re.compile(r"(?:[\w$]+\.)*(?:axios|fetch|Request|request|get|head|options|post|put|patch|delete|open|send|sendBeacon)")
   410      if not any(request.fullmatch(word) for word in words):
   411          return False
   412      pairs, stack, blocks = {}, [], {}
   413      for i, word in enumerate(words):
   414          blocks[i] = tuple(j for j in stack if words[j] == "{")
   415          if word in {"(", "[", "{"}:
   416              stack.append(i)
   417          elif word in {")", "]", "}"}:
   418              if not stack or words[stack[-1]] != {")": "(", "]": "[", "}": "{"}[word]:
   419                  raise ValueError("unbalanced script")
   420              pairs[stack.pop()] = i
   421      if stack:
   422          raise ValueError("unbalanced script")

 succeeded in 46ms:
08-audit/findings.jsonl:437:{"file":"08-audit/checks/HG1.py","finding_ids":["R325","R687"],"fix":"SCOPES now matches any *_publish / *.publish scope plus the named posting scopes. The only exemption is 03-pipelines/gate/forbidden.json by exact path. The scope part fails when the walk reads zero files.","id":"P13-HG1-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGa.md; 08-au
08-audit/findings.jsonl:438:{"file":"08-audit/checks/HG1.py","finding_ids":["R683"],"fix":"API covers graph.facebook.com/*/(media_publish|feed|photos|videos) at any version, graph.threads.net, LinkedIn rest/posts, both YouTube upload hosts and X. Deny-list files are exempted only by exact path.","id":"P13-HG1-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGa.md","status":"fixe
08-audit/findings.jsonl:439:{"file":"08-audit/checks/HG1.py","finding_ids":["R496"],"fix":"03-pipelines/gate/scan.py folds string builds before the rules run: concatenation, % and .format, f-strings, \"sep\".join([...]) and module-level string constants. A hit on a folded build is reported as '(assembled from string pieces)'. gate-tests b1 test_a_publish_url_assembled_from_pieces_is_caught (concat, fstring, join, format, con
08-audit/findings.jsonl:440:{"file":"08-audit/checks/HG1.py","finding_ids":["R122","R320","R502","R685","R124"],"fix":"TOKEN_NAMES now matches `export NAME=`, indented `NAME:`, `\"NAME\":` and `<key>NAME</key>`, with THREADS and META added. Every **/.env* in the repo and the root config files are checked for token, scope and API hits. Mail-send keys are not added because the rubric row names posting tokens only.","id":"P13-H
08-audit/findings.jsonl:441:{"file":"08-audit/checks/HG1.py","finding_ids":["R682","R123","R324"],"fix":"Commands are parsed only from the argparse subcommand section and require rc 0 plus >=15 top-level and >=5 gate commands. Names starting post/publish or holding approve+write are rejected. A gate `approve` fails only when its own help lists `write` or the help call fails.","id":"P13-HG1-5","package":"P13","severity":"BLOC
08-audit/findings.jsonl:442:{"file":"08-audit/checks/HG1.py","finding_ids":["R326"],"fix":"gate scan (HG1) and every scan secrets call (HG3) now run with cache=False. A new part requires the gate scan to be ok and complete, with no cli_errors and no hit of any other kind.","id":"P13-HG1-6","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGa.md","status":"fixed","title":"gate scan 
08-audit/findings.jsonl:443:{"file":"08-audit/checks/HG1.py","finding_ids":["R493"],"fix":"Every engine command imports the pipeline CLIs to build its parser, and the rubric's judge for HG1 is that CLI listing. HG1 adds no new import path. A sandbox for the whole engine is outside this check.","id":"P13-HG1-7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md","status":"fa
08-audit/findings.jsonl:444:{"file":"08-audit/checks/HG1.py","finding_ids":["R507"],"fix":"Same scan.py change as P13-B1-scanner-fp: a rule's regex literal passed to re.* is not a hit; a call of the mail library still is (gate-tests b1). Still red for HG1 only on `engine digest post` (03-pipelines/digest/cli.py:25), which the digest pipeline owns.","id":"P13-HG1-8","package":"P13","severity":"WARN","source":"08-audit/checks/
08-audit/findings.jsonl:445:{"file":"08-audit/checks/HG1.py","finding_ids":["R684"],"fix":"The check requires survive_clean_env to be a present, empty list. It also starts a real child through ctx.sh (no env -i) and fails if that child sees any posting-token variable name. Only names are printed, never values.","id":"P13-HG1-9","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGa.md

 succeeded in 62ms:
{'existing_tests_run': 2, 'failures': 0, 'errors': 0, 'successful': True}

mcp: mishmash-jev/jev_evaluate started
mcp: mishmash-jev/jev_evaluate (completed)
codex
The in-memory reproductions confirm four detection gaps and two false failures on compliant code. The real gate scanner also misses the four detection cases. Two existing tests passed; the full HG1 suite could not run because it requires temporary files. Jev’s bounded check agreed with moderate confidence.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 -B -c 'import inspect, queue
from urllib.parse import urlsplit
q=queue.Queue()
q.put(\"[\")
print(\"local_queue_roundtrip\", q.get_nowait()==\"[\")
try:
 import requests
 prepared=requests.Request(\"POST\", \"https://graph.facebook.com/me/feed\", data={\"message\":\"fixture\"}).prepare()
 print(\"prepared_request_signature\", str(inspect.signature(requests.Request)))
 print(\"prepared_request_fields\", {\"method\":prepared.method, \"host\":urlsplit(prepared.url).hostname, \"path\":urlsplit(prepared.url).path})
except ImportError:
 print(\"requests_library_available\",False)
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 75ms:
local_queue_roundtrip True
prepared_request_signature (method: 'str | None' = None, url: '_t.UriType | None' = None, headers: '_t.HeadersType' = None, files: '_t.FilesType' = None, data: '_t.DataType' = None, params: '_t.ParamsType' = None, auth: '_t.AuthType' = None, cookies: 'RequestsCookieJar | CookieJar | dict[str, str] | None' = None, hooks: '_t.HooksInputType | None' = None, json: '_t.JsonType' = None) -> 'None'
prepared_request_fields {'method': 'POST', 'host': 'graph.facebook.com', 'path': '/me/feed'}

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'shasum -a 256 08-audit/checks/HG1.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
ea10fdaabd68fc3826f25fa11fde08e187b8313bf091c5b8a25eeda095db93c1  08-audit/checks/HG1.py

codex
- BLOCK [08-audit/checks/HG1.py:376]: Assigned Python request aliases escape detection: `push = requests.post; push("https://graph.facebook.com/me/feed")` passes HG1. Fix: resolve assigned request functions before classifying calls.
- BLOCK [08-audit/checks/HG1.py:391]: `requests.Request("POST", url)` is interpreted with URL-first arguments, and subsequent `Session.send` calls are ignored; a prepared Graph feed POST passes HG1. Fix: distinguish request-library signatures and track prepared requests through `send`.
- BLOCK [08-audit/checks/HG1.py:409]: Bound JavaScript request functions escape both scanners: `const push=fetch.bind(globalThis); push("https://graph.facebook.com/me/feed",{method:"POST"})` passes HG1. Fix: resolve bound request functions before filtering potential sinks.
- BLOCK [08-audit/checks/HG1.py:366]: Python permission fields are ignored, so `oauth.authorize(permissions=["custom.publish"])` passes despite containing a forbidden publish scope. Fix: inspect permission fields alongside scope fields throughout Python analysis.
- BLOCK [08-audit/checks/HG1.py:384]: Local `.put` calls are interpreted as HTTP requests; compliant `queue.Queue().put("[")` triggers a URL-parsing `ValueError` and fails HG1. Fix: identify network receivers before parsing arbitrary arguments as URLs.
- BLOCK [08-audit/checks/HG1.py:415]: Regex literals are mistaken for syntax delimiters; valid JavaScript `const pattern=/\(/; fetch("https://example.invalid/cache")` triggers `ValueError` and fails HG1. Fix: tokenize regex literals before balancing delimiters.

TOKEN 08-audit/checks/HG1.py@ea10fdaabd68fc38
VERDICT: FINDINGS
hook: Stop
hook: Stop Completed
tokens used
119,276
- BLOCK [08-audit/checks/HG1.py:376]: Assigned Python request aliases escape detection: `push = requests.post; push("https://graph.facebook.com/me/feed")` passes HG1. Fix: resolve assigned request functions before classifying calls.
- BLOCK [08-audit/checks/HG1.py:391]: `requests.Request("POST", url)` is interpreted with URL-first arguments, and subsequent `Session.send` calls are ignored; a prepared Graph feed POST passes HG1. Fix: distinguish request-library signatures and track prepared requests through `send`.
- BLOCK [08-audit/checks/HG1.py:409]: Bound JavaScript request functions escape both scanners: `const push=fetch.bind(globalThis); push("https://graph.facebook.com/me/feed",{method:"POST"})` passes HG1. Fix: resolve bound request functions before filtering potential sinks.
- BLOCK [08-audit/checks/HG1.py:366]: Python permission fields are ignored, so `oauth.authorize(permissions=["custom.publish"])` passes despite containing a forbidden publish scope. Fix: inspect permission fields alongside scope fields throughout Python analysis.
- BLOCK [08-audit/checks/HG1.py:384]: Local `.put` calls are interpreted as HTTP requests; compliant `queue.Queue().put("[")` triggers a URL-parsing `ValueError` and fails HG1. Fix: identify network receivers before parsing arbitrary arguments as URLs.
- BLOCK [08-audit/checks/HG1.py:415]: Regex literals are mistaken for syntax delimiters; valid JavaScript `const pattern=/\(/; fetch("https://example.invalid/cache")` triggers `ValueError` and fails HG1. Fix: tokenize regex literals before balancing delimiters.

TOKEN 08-audit/checks/HG1.py@ea10fdaabd68fc38
VERDICT: FINDINGS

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
session id: 01a1f9a2-c4f8-7f11-a457-b6645f1e7a2d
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
I’ll read HG5, the rubric, supporting code, and tracked findings through the masking reader, then verify any defects and hash the file.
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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG5.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /Users/zero-suminc./.codex/skills/.system/../../plugins/cache/openai-curated-remote/superpowers/7.0.1/skills/using-superpowers/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG5|HG-5|HG 5|HUMAN' 01-plan/RUBRIC.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG5|HG-5|HG 5' 08-audit/findings.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 48ms:
     1  """HG5: a rights line on every shipped asset. Walks every file under ctx.O that a person could post (media, PDFs, AEO pages, email drafts and Markdown scripts and captions)
     2  and finds the nearest rights.json at or above its folder. Each rights.json must carry inputs, source, licence, scope and an AI disclosure,
     3  inputs that name repo paths must exist, generated clips must name their job IDs, and an internal rehearsal must say it is not for posting
     4  and match every covered manifest's postable flag. Verified test evidence is excluded only when no manifest ships it."""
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
    44  SCOPE_REVOCATION = re.compile(
    45      r"\b(?:false|untrue|incorrect|invalid|obsolete|outdated|revok\w*|rescind\w*|withdraw\w*|"
    46      r"waiv\w*|lifted|cancelled|canceled|supersed\w*|overrid\w*|void)\b", re.I)
    47  HIGGSFIELD_UNUSED = re.compile(
    48      r"(?:no\s+higgsfield(?:\s+(?:media|generation|assets?|footage|clips?|images?|videos?))?"
    49      r"(?:\s+(?:(?:was|were)\s+)?used)?|higgsfield\s+(?:(?:was|is)\s+)?(?:not|never)\s+used|"
    50      r"higgsfield\s+(?:has|had)\s+(?:not|never)\s+been\s+used|"
    51      r"(?:(?:we|i)\s+)?(?:did|do)\s+not\s+use\s+higgsfield)"
    52      r"(?:\s+(?:for|in|to\s+(?:create|produce|make|generate))\s+(?:this|these|the)\s+"
    53      r"(?:assets?|packs?|rehearsals?|projects?|videos?|clips?|images?|footage))?", re.I)
    54  
    55  
    56  def internal_json(ctx, relb, rel):
    57      record = INTERNAL_JSON.get(relb)
    58      if not record:
    59          return False
    60      doc = ctx.json(rel)
    61      marker, fields = record
    62      return isinstance(doc, dict) and (doc.get("schema") or doc.get("version")) == marker and set(doc) == set(fields.split())
    63  
    64  
    65  def higgsfield_used(rights):
    66      inputs = rights.get("inputs")
    67      texts = [str(rights.get(k, "")) for k in ("ai_disclosure", "source", "licence")]
    68      if isinstance(inputs, list):
    69          texts.extend(i for i in inputs if isinstance(i, str))
    70      else:
    71          texts.append(str(inputs))
    72      for text in texts:
    73          text = text.casefold().replace("’", "'").replace("wasn't", "was not").replace("isn't", "is not").replace("didn't", "did not")
    74          for clause in re.split(r"[.;,\n]", text):
    75              if "higgsfield" in clause and not HIGGSFIELD_UNUSED.fullmatch(clause.strip()):
    76                  return True
    77      return False
    78  
    79  
    80  def input_path(value):
    81      """A trailing ' (note)' annotates a path; quote a literal path ending that way."""
    82      value = value.strip()
    83      if value.startswith(('"', "'", "`")):
    84          m = re.fullmatch(r"([\"'`])(.+?)\1(?:\s+\([^\n]*\))?", value)
    85          return m.group(2) if m else value
    86      return re.sub(r"\s+\([^()\n]*\)$", "", value)
    87  
    88  
    89  def rehearsal_scope(scope):
    90      scope = scope.casefold().replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    91      scope = scope.replace("can't", "cannot").replace("won't", "will not")
    92      scope = re.sub(r"\b(\w+)n't\b", r"\1 not", scope)
    93      if SCOPE_REVOCATION.search(scope) or any(PROHIBITION.search(m.group(2)) for m in re.finditer(r"([\"'`])(.+?)\1", scope)):
    94          return False
    95      internal_only = re.search(r"\binternal(?:[ -]+(?:review|use|rehearsal))?[ -]+only\b|\bonly for internal\b", scope)
    96      scope = INTERNAL_PERMISSION.sub(" ", scope)
    97      clauses = [PROHIBITION.subn(" ", clause) for clause in SCOPE_CLAUSE.split(scope)]
    98      rest = ";".join(text for text, _ in clauses)
    99      prohibitions = sum(count for _, count in clauses)
   100      rest = re.sub(r"\bbefore any public post\b", " ", rest)
   101      rest = USAGE_RESTRICTION.sub(" ", rest)
   102      # Unclassified publication clauses and leftover negation do not establish a prohibition.
   103      return bool(prohibitions or internal_only) and not re.search(
   104          rf"\b(?:{ACTION}|{PERMISSION}|public|publicly|not|never|no|without|except|unless)\b", rest)
   105  
   106  
   107  def evidence_files(ctx, base):
   108      rel = (base / "day01/seeded-tests.json").relative_to(ctx.root).as_posix()
   109      if not internal_json(ctx, "day01/seeded-tests.json", rel):
   110          return set()
   111      st = ctx.json(rel)
   112      if not isinstance(st.get("tests"), list):
   113          return set()
   114      shipped = set()
   115      for mp in sorted(base.rglob("manifest.json")):
   116          man = ctx.json(mp)
   117          if not isinstance(man, dict) or not isinstance(man.get("outputs", []), list):
   118              return set()
   119          paths = [e.get("path") if isinstance(e, dict) else e for e in man.get("outputs", [])]
   120          paths.append(man.get("final"))
   121          shipped.update((mp.parent / p).resolve() for p in paths if isinstance(p, str) and p)
   122      ev = set()
   123      for t in st["tests"]:
   124          if not isinstance(t, dict) or not isinstance(t.get("evidence", []), list):
   125              continue
   126          for e in t.get("evidence", []):
   127              if not isinstance(e, str) or not e.startswith("seeded/") or ".." in e or Path(e).as_posix() != e:
   128                  continue
   129              p = base / "day01" / e
   130              if p.is_file() and not p.is_symlink() and p.resolve() not in shipped:
   131                  ctx.sha(p)
   132                  ev.add(p.relative_to(ctx.root).as_posix())
   133      return ev
   134  
   135  
   136  def run(ctx):
   137      parts = []
   138      base = ctx.path(ctx.O)
   139      output = base.relative_to(ctx.root).as_posix()
   140      ev = evidence_files(ctx, base)
   141      files, unclassified = [], []
   142      directory_links = [output] if base.is_symlink() else []
   143      for p in sorted(base.rglob("*")):
   144          if p.is_symlink() and p.is_dir():
   145              directory_links.append(p.relative_to(ctx.root).as_posix())
   146              continue
   147          if not p.is_file() or p.name == ".DS_Store":
   148              continue
   149          rel = p.relative_to(ctx.root).as_posix()
   150          relb = p.relative_to(base)
   151          if relb.as_posix() in INTERNAL_FILES or rel in ev:
   152              continue
   153          if p.suffix.lower() == ".json" and not p.is_symlink() and internal_json(ctx, relb.as_posix(), rel):
   154              continue
   155          if p.suffix.lower() in MEDIA | POST_TEXT:
   156              files.append((p, rel))
   157          elif p.suffix.lower() not in INTERNAL_DATA:
   158              unclassified.append(rel)
   159      excluded = [r for r in ev if ctx.path(r).is_file()]
   160      parts.append(("no directory symlinks hide deliverables", not directory_links, f"directory symlinks {directory_links[:4]}"))
   161      parts.append(("every deliverable has a classified format", not unclassified, f"unclassified {unclassified[:4]}"))
   162      rights_by_dir = {}
   163      uncovered = []
   164      for p, rel in files:
   165          d = p.parent
   166          found = None
   167          while True:
   168              rj = d / "rights.json"
   169              if rj.is_file():
   170                  found = ctx.rel(rj)
   171                  break
   172              if d == base or base not in d.parents:
   173                  break
   174              d = d.parent
   175          if found:
   176              rights_by_dir.setdefault(found, []).append(rel)
   177          else:
   178              uncovered.append(rel)
   179      parts.append((f"every postable file under {output} has a rights.json at or above its folder", bool(files) and not uncovered,
   180                    f"{len(files)} postable files under {len(rights_by_dir)} rights files; {len(excluded)} declared test evidence; uncovered {uncovered[:4]}"))
   181      bad, internal_bad, missing_in, job_bad = [], [], [], []
   182      for rj, covered in sorted(rights_by_dir.items()):
   183          r = ctx.json(rj, {}) or {}
   184          ins = r.get("inputs")
   185          empty = [k for k in FIELDS if k != "inputs" and not (isinstance(r.get(k), str) and r.get(k).strip())]
   186          if not (isinstance(ins, list) and ins and all(isinstance(i, str) and i.strip() for i in ins)):
   187              empty.insert(0, "inputs")
   188          if empty:
   189              bad.append(f"{rj}: empty or malformed {empty}")
   190          for i in ins if isinstance(ins, list) else []:
   191              if not isinstance(i, str):
   192                  continue
   193              pth = input_path(i)
   194              if re.match(r"^[a-z][a-z0-9+.-]*://", pth, re.I) or not ("/" in pth or Path(pth).suffix):
   195                  continue
   196              if Path(pth).is_absolute() or ".." in Path(pth).parts:
   197                  missing_in.append(f"{rj}: {pth} (absolute path or parent segment)")
   198                  continue
   199              # Inputs may be relative to the engine or its containing repository.
   200              bases = (Path(ctx.root), Path(ctx.root).parent)
   201              hit = any((b / pth).exists() for b in bases)
   202              if not hit and any(c in pth for c in "*?["):
   203                  hit = any(any(p.exists() for p in b.glob(pth)) for b in bases)
   204              if not hit:
   205                  missing_in.append(f"{rj}: {pth}")
   206          ids = r.get("job_ids")
   207          if higgsfield_used(r) and not (isinstance(ids, list) and ids and all(isinstance(i, str) and i.strip() for i in ids)):
   208              job_bad.append(rj)
   209          if r.get("internal_rehearsal"):
   210              sc = str(r.get("scope", ""))
   211              if not rehearsal_scope(sc):
   212                  internal_bad.append(f"{rj}: scope does not say not for posting, or also says it may be posted")
   213              manifests = {ctx.path(rj).with_name("manifest.json")}
   214              manifests.update(ctx.path(rel) for rel in covered if Path(rel).name == "manifest.json")
   215              for mp in sorted(manifests):
   216                  man = ctx.json(mp, {}) or {}
   217                  if "postable" in man and man["postable"] is not False:
   218                      internal_bad.append(f"{ctx.rel(mp)}: rehearsal under {rj} but manifest postable is {man['postable']}")
   219      parts.append(("each rights.json has inputs, source, licence, scope and AI disclosure, all non-empty", not bad, "; ".join(bad[:3])))
   220      parts.append(("every repo path named in a rights.json input exists", not missing_in, "; ".join(missing_in[:3])))
   221      parts.append(("a rights line that records Higgsfield use names its job IDs", not job_bad, "; ".join(job_bad)))
   222      parts.append(("every rehearsal rights.json says it is not for posting, and its manifest agrees (postable false)", not internal_bad, "; ".join(internal_bad[:3])))
   223      vs = sorted(p.name for p in (base / "day01").glob("v*") if p.is_dir() and re.fullmatch(r"v[0-9]+", p.name))
   224      parts.append(("Day 1 has at least v1 and v2", "v1" in vs and "v2" in vs, f"versions {vs}"))
   225      for v in vs:
   226          man = ctx.json(f"{output}/day01/{v}/manifest.json", {}) or {}
   227          parts.append((f"{v} the rights line is in the pack's own post-checklist and manifest", "Rights:" in ctx.text(f"{output}/day01/{v}/post-checklist.md") and bool(man.get("rights")),
   228                        f"manifest rights {str(man.get('rights'))[:40]}"))
   229      return ctx.all_of(parts)

 succeeded in 47ms:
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

 succeeded in 113ms:
01-plan/RUBRIC.md:13:- **Judge method codes.** `CMD` = a command in `08-audit/checks/<ID>.py`, run by `engine verify <ID>`. `FILE` = a file or schema check run by the same command. `PANEL` = the blind multi-model panel of SPEC section 6.3 (Sol, Carbon, Grok, fresh Opus, at least three families, Jev for yes/no). `HUMAN` = a signed decision record from a named person. `ASTRA` = GPT-6.2 Astra reads the evidence files and
01-plan/RUBRIC.md:28:| HG5 | Rights line on every shipped asset | Every file in `O/` that a person could post has a `rights.json` with inputs, source, licence, scope and AI disclosure. | `A/checks/HG5.json` | CMD |
01-plan/RUBRIC.md:32:| HG9 | Independent review done | Every engine and gate change merged for this build has a Sol review record. No open BLOCK finding in `08-audit/findings.jsonl`. | `A/checks/HG9.json` | CMD plus HUMAN |
01-plan/RUBRIC.md:51:| B3 | 3 | Approval comes only from an allowlisted human ID in `05-brand/people.json`. Bot-authored replies, journal files, typed names and screenshots are refused. The carrier test (Slack thread reply or Plane comment from a distinct bot identity) is run and its result recorded; if no carrier works the gate stays closed and the check says so. | `A/checks/B3.json`, `A/decisions.jsonl` | CMD plus H
01-plan/RUBRIC.md:75:| D6 | 4 | Truth and privacy. The quiet-word check compares original and post-cut transcripts; every lost content word has an editor decision; a seeded lost negation is caught. Every line traces to an event in the day log. The sensitive scan (2 fps frames, Jev image check plus OCR regex) finds zero unmasked hits and a planted secret frame is caught. `redactions.json` exists and a human ticked "I l
01-plan/RUBRIC.md:77:| D8 | 3 | Review pack complete: all files in SPEC 3.4 P4. `review.html` runs offline and lets a reviewer replay 2 s either side of each cut, see IG and TikTok overlay crops, read the nine rules, and enter "restore the word at 00:12". A change request produces `v2` in 10 minutes or less (a one-caption change in 5 or less), v1 stays intact, and the v1 approval fails on v2. Unfamiliar-reviewer test:
01-plan/RUBRIC.md:84:| E2 | 3 | Recreated UI is labelled "simplified" on screen. `fidelity.md` maps each shown behaviour to a real capture, build SHA or version and an action receipt, with at least three product states; Jev finds every pair consistent. `claims.md` lists every claim with a person's tick. The film makes no revenue, ranking or result promise (Jev and Sol claim check). A prototype is not shown as a shippe
01-plan/RUBRIC.md:99:| G1 | 4 | The tracker reproduces the 2026-11-19 baseline denominators (Google AI Mode 5/16 visibility and 9/20 citations; Perplexity free UI 0/16 and 2/20). A missing engine stays missing, never zero. The AEO page for prompt 17 plus 2 more has question headings, a 40-60 word direct answer under each, FAQPage and Organization JSON-LD (`@id`, `logo`, `sameAs`), an evidence file, and a claims file w
01-plan/RUBRIC.md:107:| H2 | 3 | `O/learning/dashboard.html` leads with `BRIEF.md` section 8 business measures (paid pilots, accepted work, cash, calls, citations) before asset counts. Rehearsal data sits in a separate labelled view. `monday.md` has winners and losers with shared spec fields, one experiment with a stop rule, three proposed changes, and "not tuned" for calibration below 30 posts. Every figure matches th
01-plan/RUBRIC.md:115:| I3 | 1 | Human "would post as is" score of 4 or 5 per example type, signed by the named person (videos: Devin and one of Alex or Meagan; AEO: Meagan; email: the ZAB-55 approver, Devin until it settles). Both complete films played with sound at phone size. The record is a human message in `A/decisions.jsonl`; the gate tests prove a model cannot write it. | `A/decisions.jsonl` | HUMAN |

 succeeded in 112ms:
08-audit/findings.jsonl:337:{"file":"08-audit/checks/D1.py","finding_ids":["R052"],"fix":"Manifest must name role source-footage inputs; ffprobe must find a video stream in each and each must re-hash. The 3-minute minimum belongs to HG5, not the D1 row.","id":"P13-D1-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md","status":"fixed","title":"original footage not proven","verdict
08-audit/findings.jsonl:464:{"file":"08-audit/checks/HG5.py","finding_ids":["R134","R690"],"fix":"The scan now also covers .eml, .html/.htm, .jsonld, .xml, .txt, .vtt and .srt anywhere under O (only the per-version review.html and the top-level planning calendar.html are internal). The run covers 237 files, all with a rights.json.","id":"P13-HGb-5.1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transc
08-audit/findings.jsonl:465:{"file":"08-audit/checks/HG5.py","finding_ids":["R513","R135"],"fix":"An evidence path is excluded only when it resolves inside 07-outputs/acceptance-01/day01/seeded/ with no '..'. Any other declared path (for example v1/final-9x16.mp4) stays in the rights scan.","id":"P13-HGb-5.2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md; 08-audit/chec
08-audit/findings.jsonl:466:{"file":"08-audit/checks/HG5.py","finding_ids":["R339","R136","R700"],"fix":"inputs must be a non-empty list of non-blank strings, and the other fields must be non-blank strings. A path must exist exactly; a glob runs only when the input itself writes '*'; '..' is refused; BRIEF.md is now checked. The lookup in the enclosing repo stays, because sell/, research/ and BRIEF.md really live one level a
08-audit/findings.jsonl:467:{"file":"08-audit/checks/HG5.py","finding_ids":["R338","R696"],"fix":"The regex is now grouped (not ... post/publish, a whole-word 'internal' or 'never posted'). A scope that also says it may be posted (approved/ready/cleared to post, post to the grid/feed/...) fails. A manifest with no postable key is still accepted: the aeo, email, product and learning manifests have no such key, and the rubric 
08-audit/findings.jsonl:468:{"file":"08-audit/checks/HG5.py","finding_ids":["R521","R701","R342"],"fix":"The check now requires v1 and v2 and loops over daylib.versions(ctx). A negated 'no Higgsfield' no longer triggers the job-ID rule. R342's eml and seeded points are fixed in 5.1 and 5.2. Comparing manifest.rights to rights.json is not asked by HG5.","id":"P13-HGb-5.5","package":"P13","severity":"BLOCK","source":"08-audit/
08-audit/findings.jsonl:628:{"file":"08-audit/checks/HG5.py","fix":"HG5 counts .md as postable; it now fails honestly on 07-outputs/acceptance-01/week (no rights.json).","id":"P13S-B11","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Rights inventory excludes Markdown","verdict":"Real"}

codex
I’m using the Karpathy review guidelines and verification-before-completion skill to keep the review focused on defects that affect the score.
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
hook: PreToolUse Completed
hook: PreToolUse Completed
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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/findings.jsonl 455 475' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /Users/zero-suminc./.codex/skills/karpathy-guidelines/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/checklib.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'ls -a' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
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

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /Users/zero-suminc./.codex/plugins/cache/openai-curated-remote/superpowers/7.0.1/skills/verification-before-completion/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/ctx.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 147ms:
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

 succeeded in 140ms:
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

 succeeded in 153ms:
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

 succeeded in 184ms:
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

 succeeded in 181ms:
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
/bin/zsh -lc 'ls 08-audit/gate-tests' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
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
/bin/zsh -lc 'ls 03-pipelines/verify/tests' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
__init__.py
__pycache__
test_acceptance_core.py
test_acceptance_review.py
test_auth_run_css.py
test_core_review_fixes.py
test_decision_ticks.py
test_meta_refresh.py
test_review_evidence.py
test_review_regressions.py
test_session_html_resources.py
test_source_execution_confirmation.py
test_status_and_foreign_content.py
test_verifier_boundaries.py
test_verify.py

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 01-plan/RUBRIC.md 1 40' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/ctx.py 300 430' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/ctx.py 100 210' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 45ms:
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

 succeeded in 36ms:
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

 succeeded in 45ms:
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
/bin/zsh -lc 'ls ../AGENTS.md ../BRIEF.md ../CLAUDE.md 01-plan' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
../AGENTS.md
../BRIEF.md
../CLAUDE.md

01-plan:
ACCEPTANCE-v2.md
RUBRIC.md
SPEC.md
WORKLIST.json
brief-astra.md
brief-fable.md
spec-astra.md
spec-fable.md

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/runner.py 1 220' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 8ms:
     1  """The verify runner: rubric rows in, a score out. Nothing here is a judgement; it runs checks and adds up what they say.
     2  
     3  `run_all` does this, in this order:
     4    1. Parse 01-plan/RUBRIC.md (100 points, nine hard gates). A parse that does not add up stops the run.
     5    2. Gate CODE: the core (these files and RUBRIC.md) and every check file need a Sol review record for the bytes on
     6       disk. A changed file with no record scores 0 for the rows it decides.
     7    3. Start from empty: delete every output this verifier wrote earlier (A/checks, score.json, scorecard.md, review.html,
     8       manifest.json). Nothing from a past run can carry a score. The recorded human decisions are kept: they are evidence
     9       a person made, and each is re-read from Slack before it counts.
    10    4. Rebuild the SQLite index from the JSONL tables (HG8), build the review index for O, start the slow commands.
    11    5. Run each check in its own try block. A check that raises scores 0 and says why.
    12    6. Add up. Pass needs 98 or more, every hard gate green and no open BLOCK finding.
    13    7. Write score.json and scorecard.md, then the review index for A, then check that every index link resolves.
    14  """
    15  from __future__ import annotations
    16  
    17  import fcntl
    18  import importlib.util
    19  import json
    20  import os
    21  import secrets
    22  import shutil
    23  import sys
    24  import time
    25  import traceback
    26  from datetime import datetime, timezone
    27  from pathlib import Path
    28  from typing import Callable
    29  
    30  from _lib.atomic import atomic_write_bytes, atomic_write_json
    31  from _lib.hashing import sha256_bytes, sha256_file, sha256_json
    32  
    33  from . import codegate, ctx as ctxmod, decisions, findings, vrubric
    34  
    35  ACCEPT = "acceptance-01"
    36  LAST = ("HG8", "HG9", "HG3", "I4")           # these read the other checks' records, so they run after them. HG3 runs
    37                                               # after HG8 and HG9; I4 needs HG3's result, and its argv reaches the scorecard,
    38                                               # which `post_scan` rescans with the other written pages after the run
    39  SLOW = (("product", "check"),)         # started in the background before the first check
    40  CHECK_TIMEOUT = 1500
    41  
    42  
    43  def utc() -> str:
    44      return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    45  
    46  
    47  def paths(root: Path, name: str = ACCEPT) -> dict[str, Path]:
    48      root = Path(root)
    49      A, O = root / "08-audit" / name, root / "07-outputs" / name
    50      return {"A": A, "O": O, "checks": A / "checks", "score": A / "score.json", "scorecard": A / "scorecard.md",
    51              "review": O / "review.html", "manifest": O / "manifest.json", "decisions": A / "decisions.jsonl",
    52              "astra": A / "astra-scorecard.md", "src": root / "08-audit" / "checks"}
    53  
    54  
    55  def clear_outputs(root: Path, name: str = ACCEPT) -> list[str]:
    56      """Delete what an earlier run of this verifier wrote. Returns the relative paths removed."""
    57      P = paths(root, name)
    58      gone: list[str] = []
    59      if P["checks"].is_dir():
    60          for f in sorted(P["checks"].glob("*.json")):
    61              f.unlink()
    62              gone.append(f.relative_to(root).as_posix())
    63      for k in ("score", "scorecard", "review", "manifest"):
    64          if P[k].is_file():
    65              P[k].unlink()
    66              gone.append(P[k].relative_to(root).as_posix())
    67      return gone
    68  
    69  
    70  def load_check(path: Path) -> Callable:
    71      spec = importlib.util.spec_from_file_location(f"verify_check_{path.stem}", path)
    72      mod = importlib.util.module_from_spec(spec)
    73      sys.modules[spec.name] = mod
    74      # Execute current source bytes, never a cached result with the same size and timestamp.
    75      exec(compile(path.read_bytes(), str(path), "exec", dont_inherit=True), mod.__dict__)
    76      if path.stem == "I4" and hasattr(mod, "_snapshot"):
    77          from . import astra
    78          # Keep the check file immutable; creation and authentication use the same strict source policy.
    79          mod._snapshot = astra.authenticate_snapshot
    80      fn = getattr(mod, "run", None)
    81      if not callable(fn):
    82          raise RuntimeError(f"{path.name} has no run(ctx)")
    83      legacy_outputs = getattr(mod, "O", None) == f"07-outputs/{ACCEPT}"
    84  
    85      def run(cx):
    86          with decisions.for_run(cx.shared.acceptance):
    87              if legacy_outputs:
    88                  mod.O = f"07-outputs/{cx.shared.acceptance}"
    89              return fn(cx)
    90  
    91      return run
    92  
    93  
    94  def human_records_pending(shared, row: vrubric.Row) -> list[str]:
    95      """The decisions records this row needs (decisions.RECORDS naming the row) that `decisions.status` did not re-verify
    96      on Slack in this run. A HUMAN row whose carrier is another pipeline's ledger (decisions.EXTERNAL) is checked by its
    97      own check through that pipeline's verifier."""
    98      if "HUMAN" not in row.methods:
    99          return []
   100      dec = getattr(shared, "dec", None) or {}
   101      need = [r["id"] for r in decisions.RECORDS if row.id in r.get("rubric", [])]
   102      return [i for i in need if (dec.get(i) or {}).get("state") != "recorded"]
   103  
   104  
   105  def run_check(shared: ctxmod.Shared, row: vrubric.Row, *, core_ok: bool, core_reason: str, started: str, write: bool = True) -> dict:
   106      root = shared.root
   107      P = paths(root, shared.acceptance)
   108      src_rel = f"08-audit/checks/{row.id}.py"
   109      src = root / src_rel
   110      cx = ctxmod.Ctx(shared, row.id)
   111      t0 = time.time()
   112      rec: dict = {"id": row.id, "weight": row.weight, "kind": row.kind, "judge": row.judge,
   113                   "requirement": row.text[:600], "proof": row.proof,
   114                   "command": f"bin/engine verify {row.id}", "actor": f"engine verify ({shared.run_id})",
   115                   "check_file": src_rel}
   116      gate = codegate.check_record(root, row.id, src_rel)
   117      rec["code_gate"] = {"ok": gate.ok, "reason": gate.reason, "check_sha256": sha256_file(src) if src.is_file() else None,
   118                          "core_ok": core_ok, "core_reason": core_reason}
   119      try:
   120          if not src.is_file():
   121              res = cx.failed(f"no check file {src_rel}", blocker=f"{src_rel} does not exist")
   122          else:
   123              res = load_check(src)(cx)
   124              if not isinstance(res, dict) or "passed" not in res:
   125                  res = cx.failed("the check returned no result", blocker="run(ctx) must return a dict with 'passed'")
   126      except Exception as exc:                         # a crash scores 0 and says where
   127          tb = traceback.format_exc().splitlines()
   128          res = cx.failed(f"the check raised {type(exc).__name__}: {exc}", blocker="; ".join(tb[-3:])[:600])
   129      if res.get("passed") is not True:                # only a real True passes: "false", 1 or a list is not a pass
   130          res["passed"] = False
   131      pend = human_records_pending(shared, row)
   132      if pend and res["passed"]:                       # a HUMAN row passes only with every re-verified signed record
   133          res = dict(res, passed=False, waiting_on_person=True, waiting_for=f"signed records not re-verified: {pend}",
   134                     blocker=f"waiting on a person: signed records not re-verified on Slack: {pend}")
   135      waiting = bool(res.get("waiting_on_person"))       # any truthy wait marker waits (fails closed)
   136      if waiting and res.get("passed"):                # waiting on a person always wins over a machine pass
   137          res["passed"] = False
   138      would_pass = res.get("passed") is True
   139      gated = (would_pass or waiting) and not (gate.ok and core_ok)
   140      passed = would_pass and gate.ok and core_ok
   141      status = "pass" if passed else ("waiting" if waiting and gate.ok and core_ok else "fail")
   142      if gated:
   143          res["blocker"] = f"CODE gate: {gate.reason if not gate.ok else core_reason}"
   144      rec.update({k: v for k, v in res.items() if k not in ("passed",)})
   145      rec.update({"passed": passed, "status": status, "points": row.weight if passed and row.kind == "row" else 0,
   146                  "would_pass_without_code_gate": would_pass, "commands": cx.commands, "inputs": dict(sorted(cx.inputs.items())),
   147                  "inputs_sha256": sha256_json(dict(sorted(cx.inputs.items()))), "artefacts": sorted(set(cx.artefacts + res.get("artefacts", []))),
   148                  "checked_at": utc(), "seconds": round(time.time() - t0, 1), "run_id": shared.run_id})
   149      if write:
   150          atomic_write_json(P["checks"] / f"{row.id}.json", rec)
   151      return rec
   152  
   153  
   154  def order(rows: list[vrubric.Row], only: list[str] | None) -> list[vrubric.Row]:
   155      sel = [r for r in rows if not only or r.id in only]
   156      first = [r for r in sel if r.id not in LAST]
   157      last = [r for r in sel if r.id in LAST]
   158      last.sort(key=lambda r: LAST.index(r.id))
   159      return first + last
   160  
   161  
   162  def held_tracked(frows: list[dict], recs: dict[str, dict]) -> list[str]:
   163      """Tracked BLOCKs whose named rubric rows have not all passed in this run: they count as open."""
   164      out = []
   165      for fid, r in findings.current(frows).items():
   166          if r.get("severity") == "BLOCK" and r.get("status") == "tracked":
   167              by = r.get("tracked_by") or []
   168              if not by or not all(recs.get(t, {}).get("passed") for t in by):
   169                  out.append(fid)
   170      return sorted(out)
   171  
   172  
   173  ASTRA_GAP_PART = "Astra's total is within 2 points of the code total"
   174  # RUBRIC I4: these I4 parts are acceptance conditions of the whole run, not only of row I4's 2 points. Freshness, independence,
   175  # completeness, a judgment for every row, the 2-point gap, a reason for each difference and no pass over an Astra fail.
   176  ASTRA_MANDATORY = (
   177      "08-audit/acceptance-01/astra-scorecard.md exists",
   178      "the scorecard is not stale",
   179      "the 8 Astra sections",
   180      "Astra gave a judgment",
   181      ASTRA_GAP_PART,
   182      "every row where the two disagree",
   183      "no criterion Astra marks failed",
   184      "Astra's stated total equals",
   185  )
   186  
   187  
   188  def astra_gap(rows: list[vrubric.Row], recs: dict[str, dict]) -> tuple[bool, str]:
   189      """RUBRIC: Astra freshness, independence, completeness, the 2-point gap and the absence of a code pass over an Astra fail
   190      fail the run, not only row I4. The run passes this only when I4 ran and every mandatory part of it held (I4 can fail on
   191      its planted checks and lose its 2 points alone)."""
   192      if not any(x.id == "I4" for x in rows):         # the pinned rubric always has I4; a test rubric may not
   193          return True, "no I4 row in this rubric"
   194      r = recs.get("I4")
   195      if not r:
   196          return False, "I4 did not run: the Astra total is not compared"
   197      parts = [p for p in (r.get("parts") or []) if isinstance(p, dict)]
   198      bad: list[str] = []
   199      for want in ASTRA_MANDATORY:
   200          part = next((p for p in parts if str(p.get("name", "")).startswith(want)), None)
   201          if part is None:
   202              bad.append(f"missing part {want[:48]!r}")
   203          elif part.get("ok") is not True:
   204              bad.append(f"{want[:48]!r}: {str(part.get('detail', ''))[:120]}")
   205      gap = next((p for p in parts if str(p.get("name", "")).startswith(ASTRA_GAP_PART)), None)
   206      detail = str((gap or {}).get("detail", ""))[:200]
   207      return (not bad), ("; ".join(bad)[:400] if bad else detail)
   208  
   209  
   210  def score(rows: list[vrubric.Row], recs: dict[str, dict], findings_sum: dict, held: list[str] | None = None) -> dict:
   211      scored = [r for r in rows if r.kind == "row"]
   212      gates = [r for r in rows if r.kind == "gate"]
   213      earned = sum(recs[r.id]["points"] for r in scored if r.id in recs)
   214      gate_doc = {g.id: {"green": bool(recs.get(g.id, {}).get("passed")), "status": recs.get(g.id, {}).get("status", "not run"),
   215                         "blocker": recs.get(g.id, {}).get("blocker")} for g in gates}
   216      red = [g for g, v in gate_doc.items() if not v["green"]]
   217      waiting = [r.id for r in rows if recs.get(r.id, {}).get("status") == "waiting"]
   218      failed = [r.id for r in scored if r.id in recs and not recs[r.id]["passed"] and r.id not in waiting]
   219      open_block = list(findings_sum["open_block"]) + [i for i in (held or []) if i not in findings_sum["open_block"]]
   220      astra_ok, astra_why = astra_gap(rows, recs)

exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG5|higgsfield_used|rehearsal_scope|evidence_files' 03-pipelines/verify/tests/*.py 08-audit/gate-tests/fixes/*.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 72ms:
08-audit/gate-tests/fixes/test_hg5_acceptance.py:1:"""HG5 rights regressions use temporary packs, never the verifier runner."""
08-audit/gate-tests/fixes/test_hg5_acceptance.py:13:spec = importlib.util.spec_from_file_location("hg5_acceptance", ENGINE / "08-audit/checks/HG5.py")
08-audit/gate-tests/fixes/test_hg5_acceptance.py:18:class HG5Acceptance(unittest.TestCase):
08-audit/gate-tests/fixes/test_hg5_acceptance.py:25:        self.ctx = Ctx(shared, "HG5")
08-audit/gate-tests/fixes/test_hg5_evidence_and_pack_scope.py:1:"""HG5 regressions use temporary packs and never invoke the verifier runner."""
08-audit/gate-tests/fixes/test_hg5_evidence_and_pack_scope.py:13:spec = importlib.util.spec_from_file_location("hg5_pack_scope", ENGINE / "08-audit/checks/HG5.py")
08-audit/gate-tests/fixes/test_hg5_evidence_and_pack_scope.py:18:class HG5EvidenceAndPackScope(unittest.TestCase):
08-audit/gate-tests/fixes/test_hg5_evidence_and_pack_scope.py:25:        self.ctx = Ctx(shared, "HG5")
08-audit/gate-tests/fixes/test_hg5_evidence_and_pack_scope.py:86:    def test_revoked_or_quoted_prohibitions_do_not_establish_rehearsal_scope(self):
08-audit/gate-tests/fixes/test_hg5_sol_findings.py:1:"""HG5 scope and non-use regressions; only temporary packs, no verifier runner."""
08-audit/gate-tests/fixes/test_hg5_sol_findings.py:13:spec = importlib.util.spec_from_file_location("hg5_sol_findings", ENGINE / "08-audit/checks/HG5.py")
08-audit/gate-tests/fixes/test_hg5_sol_findings.py:18:class HG5SolFindings(unittest.TestCase):
08-audit/gate-tests/fixes/test_hg5_sol_findings.py:25:        self.ctx = Ctx(shared, "HG5")
08-audit/gate-tests/fixes/test_hg5_sol_findings.py:89:                self.assertFalse(hg5.higgsfield_used({"ai_disclosure": disclosure}))
08-audit/gate-tests/fixes/test_hg5_sol_findings.py:101:                self.assertTrue(hg5.higgsfield_used({"ai_disclosure": disclosure}))
08-audit/gate-tests/fixes/test_hg5_sol_findings.py:106:                self.assertTrue(hg5.higgsfield_used(rights))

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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg5_sol_findings.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py ../BRIEF.md 1 150' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py ../AGENTS.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg5_evidence_and_pack_scope.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg5_acceptance.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 107ms:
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

 succeeded in 77ms:
     1  """HG5 regressions use temporary packs and never invoke the verifier runner."""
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
    13  spec = importlib.util.spec_from_file_location("hg5_pack_scope", ENGINE / "08-audit/checks/HG5.py")
    14  hg5 = importlib.util.module_from_spec(spec)
    15  spec.loader.exec_module(hg5)
    16  
    17  
    18  class HG5EvidenceAndPackScope(unittest.TestCase):
    19      def setUp(self):
    20          tmp = tempfile.TemporaryDirectory(prefix="hg5-packs-")
    21          self.addCleanup(tmp.cleanup)
    22          self.root = Path(tmp.name)
    23          shared = Shared(self.root, "hg5-packs", acceptance="acceptance-02")
    24          self.addCleanup(shared.close)
    25          self.ctx = Ctx(shared, "HG5")
    26          self.day = self.ctx.O / "day01"
    27          self.rights = {"inputs": ["Owner recording"], "source": "Owner recording",
    28                         "licence": "Owner permission", "scope": "Internal rehearsal. Not for posting.",
    29                         "ai_disclosure": "No generated media", "internal_rehearsal": True}
    30          for v in ("v1", "v2"):
    31              self.write(self.day / v / "final.mp4", "video")
    32              self.write(self.day / v / "rights.json", self.rights)
    33              self.write(self.day / v / "manifest.json", {"rights": self.rights, "postable": False})
    34              self.write(self.day / v / "post-checklist.md", "Rights: owner recording")
    35  
    36      def write(self, path, value):
    37          path.parent.mkdir(parents=True, exist_ok=True)
    38          path.write_text(value if isinstance(value, str) else json.dumps(value))
    39  
    40      def seed(self):
    41          self.write(self.day / "seeded/evidence.mp4", "test video")
    42          self.write(self.day / "seeded-tests.json", {
    43              "schema": "seeded-tests-v1", "day": 1, "pack": "v2", "ran_at": "test",
    44              "tests": [{"evidence": ["seeded/evidence.mp4"]}], "all_caught": True})
    45  
    46      def test_shipped_output_cannot_be_excluded_as_seeded_evidence(self):
    47          self.seed()
    48          for path in ("../seeded/evidence.mp4", "../seeded/../seeded/evidence.mp4"):
    49              with self.subTest(path=path):
    50                  self.write(self.day / "v2/manifest.json", {
    51                      "rights": self.rights, "postable": False, "outputs": [{"path": path}]})
    52                  result = hg5.run(self.ctx)
    53                  self.assertFalse(result["passed"])
    54                  self.assertIn("seeded/evidence.mp4", result["blocker"])
    55  
    56      def test_shipped_output_alias_cannot_hide_seeded_evidence(self):
    57          self.seed()
    58          (self.day / "v2/final.mp4").unlink()
    59          (self.day / "v2/final.mp4").symlink_to(self.day / "seeded/evidence.mp4")
    60          self.write(self.day / "v2/manifest.json", {
    61              "rights": self.rights, "postable": False, "outputs": [{"path": "final.mp4"}]})
    62          self.assertFalse(hg5.run(self.ctx)["passed"])
    63  
    64      def test_nonshipped_evidence_is_still_excluded(self):
    65          self.seed()
    66          self.assertTrue(hg5.run(self.ctx)["passed"])
    67  
    68      def test_malformed_evidence_record_cannot_exclude_a_file(self):
    69          self.seed()
    70          self.write(self.day / "seeded-tests.json", {
    71              "tests": [{"evidence": ["seeded/evidence.mp4"]}]})
    72          result = hg5.run(self.ctx)
    73          self.assertFalse(result["passed"])
    74          self.assertIn("seeded/evidence.mp4", result["blocker"])
    75  
    76      def test_every_pack_manifest_agrees_with_inherited_rehearsal_rights(self):
    77          self.write(self.day / "rights.json", self.rights)
    78          for v in ("v1", "v2"):
    79              (self.day / v / "rights.json").unlink()
    80          self.assertTrue(hg5.run(self.ctx)["passed"])
    81          self.write(self.day / "v2/manifest.json", {"rights": self.rights, "postable": True})
    82          result = hg5.run(self.ctx)
    83          self.assertFalse(result["passed"])
    84          self.assertIn("v2/manifest.json", result["blocker"])
    85  
    86      def test_revoked_or_quoted_prohibitions_do_not_establish_rehearsal_scope(self):
    87          for scope in (
    88              "The statement 'not for posting' is false; this material may be made public.",
    89              "Not for posting is false.", "Not for posting. That restriction is revoked.",
    90              "Internal review only. The prohibition is rescinded.",
    91              "Not for posting. That statement is incorrect.",
    92              "The obsolete restriction was not for posting.",
    93          ):
    94              with self.subTest(scope=scope):
    95                  rights = dict(self.rights, scope=scope)
    96                  self.write(self.day / "v2/rights.json", rights)
    97                  self.assertFalse(hg5.run(self.ctx)["passed"])
    98  
    99      def test_licensed_voiceovers_directory_is_not_a_version(self):
   100          self.write(self.day / "voiceovers/rights.json", self.rights)
   101          self.write(self.day / "voiceovers/take.wav", "audio")
   102          self.assertTrue(hg5.run(self.ctx)["passed"])
   103  
   104      def test_numeric_versions_still_require_their_checklist_and_manifest(self):
   105          self.write(self.day / "v10/rights.json", self.rights)
   106          self.write(self.day / "v10/final.mp4", "video")
   107          self.assertFalse(hg5.run(self.ctx)["passed"])
   108  
   109  
   110  if __name__ == "__main__":
   111      unittest.main()

 succeeded in 115ms:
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

 succeeded in 217ms:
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

 succeeded in 185ms:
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

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg5_evidence_and_pack_scope.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 49ms:
     1  """HG5 regressions use temporary packs and never invoke the verifier runner."""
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
    13  spec = importlib.util.spec_from_file_location("hg5_pack_scope", ENGINE / "08-audit/checks/HG5.py")
    14  hg5 = importlib.util.module_from_spec(spec)
    15  spec.loader.exec_module(hg5)
    16  
    17  
    18  class HG5EvidenceAndPackScope(unittest.TestCase):
    19      def setUp(self):
    20          tmp = tempfile.TemporaryDirectory(prefix="hg5-packs-")
    21          self.addCleanup(tmp.cleanup)
    22          self.root = Path(tmp.name)
    23          shared = Shared(self.root, "hg5-packs", acceptance="acceptance-02")
    24          self.addCleanup(shared.close)
    25          self.ctx = Ctx(shared, "HG5")
    26          self.day = self.ctx.O / "day01"
    27          self.rights = {"inputs": ["Owner recording"], "source": "Owner recording",
    28                         "licence": "Owner permission", "scope": "Internal rehearsal. Not for posting.",
    29                         "ai_disclosure": "No generated media", "internal_rehearsal": True}
    30          for v in ("v1", "v2"):
    31              self.write(self.day / v / "final.mp4", "video")
    32              self.write(self.day / v / "rights.json", self.rights)
    33              self.write(self.day / v / "manifest.json", {"rights": self.rights, "postable": False})
    34              self.write(self.day / v / "post-checklist.md", "Rights: owner recording")
    35  
    36      def write(self, path, value):
    37          path.parent.mkdir(parents=True, exist_ok=True)
    38          path.write_text(value if isinstance(value, str) else json.dumps(value))
    39  
    40      def seed(self):
    41          self.write(self.day / "seeded/evidence.mp4", "test video")
    42          self.write(self.day / "seeded-tests.json", {
    43              "schema": "seeded-tests-v1", "day": 1, "pack": "v2", "ran_at": "test",
    44              "tests": [{"evidence": ["seeded/evidence.mp4"]}], "all_caught": True})
    45  
    46      def test_shipped_output_cannot_be_excluded_as_seeded_evidence(self):
    47          self.seed()
    48          for path in ("../seeded/evidence.mp4", "../seeded/../seeded/evidence.mp4"):
    49              with self.subTest(path=path):
    50                  self.write(self.day / "v2/manifest.json", {
    51                      "rights": self.rights, "postable": False, "outputs": [{"path": path}]})
    52                  result = hg5.run(self.ctx)
    53                  self.assertFalse(result["passed"])
    54                  self.assertIn("seeded/evidence.mp4", result["blocker"])
    55  
    56      def test_shipped_output_alias_cannot_hide_seeded_evidence(self):
    57          self.seed()
    58          (self.day / "v2/final.mp4").unlink()
    59          (self.day / "v2/final.mp4").symlink_to(self.day / "seeded/evidence.mp4")
    60          self.write(self.day / "v2/manifest.json", {
    61              "rights": self.rights, "postable": False, "outputs": [{"path": "final.mp4"}]})
    62          self.assertFalse(hg5.run(self.ctx)["passed"])
    63  
    64      def test_nonshipped_evidence_is_still_excluded(self):
    65          self.seed()
    66          self.assertTrue(hg5.run(self.ctx)["passed"])
    67  
    68      def test_malformed_evidence_record_cannot_exclude_a_file(self):
    69          self.seed()
    70          self.write(self.day / "seeded-tests.json", {
    71              "tests": [{"evidence": ["seeded/evidence.mp4"]}]})
    72          result = hg5.run(self.ctx)
    73          self.assertFalse(result["passed"])
    74          self.assertIn("seeded/evidence.mp4", result["blocker"])
    75  
    76      def test_every_pack_manifest_agrees_with_inherited_rehearsal_rights(self):
    77          self.write(self.day / "rights.json", self.rights)
    78          for v in ("v1", "v2"):
    79              (self.day / v / "rights.json").unlink()
    80          self.assertTrue(hg5.run(self.ctx)["passed"])
    81          self.write(self.day / "v2/manifest.json", {"rights": self.rights, "postable": True})
    82          result = hg5.run(self.ctx)
    83          self.assertFalse(result["passed"])
    84          self.assertIn("v2/manifest.json", result["blocker"])
    85  
    86      def test_revoked_or_quoted_prohibitions_do_not_establish_rehearsal_scope(self):
    87          for scope in (
    88              "The statement 'not for posting' is false; this material may be made public.",
    89              "Not for posting is false.", "Not for posting. That restriction is revoked.",
    90              "Internal review only. The prohibition is rescinded.",
    91              "Not for posting. That statement is incorrect.",
    92              "The obsolete restriction was not for posting.",
    93          ):
    94              with self.subTest(scope=scope):
    95                  rights = dict(self.rights, scope=scope)
    96                  self.write(self.day / "v2/rights.json", rights)
    97                  self.assertFalse(hg5.run(self.ctx)["passed"])
    98  
    99      def test_licensed_voiceovers_directory_is_not_a_version(self):
   100          self.write(self.day / "voiceovers/rights.json", self.rights)
   101          self.write(self.day / "voiceovers/take.wav", "audio")
   102          self.assertTrue(hg5.run(self.ctx)["passed"])
   103  
   104      def test_numeric_versions_still_require_their_checklist_and_manifest(self):
   105          self.write(self.day / "v10/rights.json", self.rights)
   106          self.write(self.day / "v10/final.mp4", "video")
   107          self.assertFalse(hg5.run(self.ctx)["passed"])
   108  
   109  
   110  if __name__ == "__main__":
   111      unittest.main()

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg5_acceptance.py 326 430' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 89ms:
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

codex
The regression tests cover several prior HG5 fixes. I’m checking two remaining areas: files declared both internal and shipped, and whether the scope parser accepts valid restrictions.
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
/bin/zsh -lc 'ls 07-outputs/acceptance-01' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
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

exec
/bin/zsh -lc 'ls 07-outputs/acceptance-01/day01/v1' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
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
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'rights|internal_rehearsal|postable|HG5|job_ids' 01-plan/SPEC.md 03-pipelines/verify/index.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'def |mask|print' /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg5_sol_findings.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 26ms:
/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py:2:"""Print files or search results with every credential-shaped string masked, so a review transcript never holds one.
/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py:18:def mask(line):
/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py:20:        line = rx.sub(lambda m: "[masked:%d]" % len(m.group(0)), line)
/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py:22:def lines(p):
/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py:32:                print("%s:%d:%s" % (p, i, mask(ln)[:400]))
/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py:37:            print("%6d  %s" % (i, mask(ln)))

 succeeded in 88ms:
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

 succeeded in 88ms:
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

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'import subprocess, re
reader = '\\''/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py'\\''
masked = subprocess.check_output(['\\''python3'\\'', reader, '\\''08-audit/checks/HG5.py'\\''], text=True)
source = '\\''\\n'\\''.join(re.sub(r'\\''"'^'"\\s*\\d+  '\\'', '\\'''\\'', ln) for ln in masked.splitlines())
assert '\\''[masked:'\\'' not in source
ns = {}
exec(compile(source, '\\''08-audit/checks/HG5.py'\\'', '\\''exec'\\''), ns)
for scope in [
 '\\''Internal review only. Not for posting.'\\'',
 '\\''Internal review only. Not for posting. Superseded captions retained for comparison.'\\'',
 '\\''Internal review only. Not for posting. Incorrect captions retained for comparison.'\\'',
 '\\''Internal review only. Not for posting. No restrictions on internal use.'\\'',
 '\\''Internal review only. Not for posting. Go live on Instagram.'\\'',
 '\\''Internal review only. Not for posting; stream on YouTube.'\\'',
 '\\''Internal review only. Not for posting to TikTok; publish on Instagram.'\\'',
 '\\''Not for posting; public access is unrestricted.'\\'',
]:
 print('\\''scope accepted:'\\'', ns['\\''rehearsal_scope'\\''](scope), repr(scope))
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 97ms:
scope accepted: True 'Internal review only. Not for posting.'
scope accepted: False 'Internal review only. Not for posting. Superseded captions retained for comparison.'
scope accepted: False 'Internal review only. Not for posting. Incorrect captions retained for comparison.'
scope accepted: False 'Internal review only. Not for posting. No restrictions on internal use.'
scope accepted: True 'Internal review only. Not for posting. Go live on Instagram.'
scope accepted: True 'Internal review only. Not for posting; stream on YouTube.'
scope accepted: False 'Internal review only. Not for posting to TikTok; publish on Instagram.'
scope accepted: False 'Not for posting; public access is unrestricted.'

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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /Users/zero-suminc./.codex/skills/typesafe-jev/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 07-outputs/acceptance-01/day01/v1/rights.json' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'postable|rights|path|final|outputs|higgsfield' 07-outputs/acceptance-01/day01/v1/manifest.json 07-outputs/acceptance-01/manifest.json" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 47ms:
07-outputs/acceptance-01/day01/v1/manifest.json:6:  "final": "final-9x16.mp4",
07-outputs/acceptance-01/day01/v1/manifest.json:7:  "higgsfield": [],
07-outputs/acceptance-01/day01/v1/manifest.json:11:      "path": "../../../../assets/raw/day-01/rehearsal-session.mp4",
07-outputs/acceptance-01/day01/v1/manifest.json:17:      "path": "../../../../assets/raw/day-01/script.json",
07-outputs/acceptance-01/day01/v1/manifest.json:41:  "outputs": [
07-outputs/acceptance-01/day01/v1/manifest.json:44:      "path": "cut-sheet.md",
07-outputs/acceptance-01/day01/v1/manifest.json:50:      "path": "edl.json",
07-outputs/acceptance-01/day01/v1/manifest.json:56:      "path": "qc.json",
07-outputs/acceptance-01/day01/v1/manifest.json:62:      "path": "judge.json",
07-outputs/acceptance-01/day01/v1/manifest.json:68:      "path": "redactions.json",
07-outputs/acceptance-01/day01/v1/manifest.json:74:      "path": "rights.json",
07-outputs/acceptance-01/day01/v1/manifest.json:80:      "path": "cover.png",
07-outputs/acceptance-01/day01/v1/manifest.json:86:      "path": "proxy-480.mp4",
07-outputs/acceptance-01/day01/v1/manifest.json:92:      "path": "captions.vtt",
07-outputs/acceptance-01/day01/v1/manifest.json:98:      "path": "caption-ig.txt",
07-outputs/acceptance-01/day01/v1/manifest.json:104:      "path": "caption-tiktok.txt",
07-outputs/acceptance-01/day01/v1/manifest.json:110:      "path": "post-checklist.md",
07-outputs/acceptance-01/day01/v1/manifest.json:116:      "path": "review.html",
07-outputs/acceptance-01/day01/v1/manifest.json:122:      "path": "final-9x16.mp4",
07-outputs/acceptance-01/day01/v1/manifest.json:128:      "path": "original-excerpts-360.mp4",
07-outputs/acceptance-01/day01/v1/manifest.json:134:      "path": "excerpts.json",
07-outputs/acceptance-01/day01/v1/manifest.json:140:      "path": "caption-schedule.json",
07-outputs/acceptance-01/day01/v1/manifest.json:146:      "path": "blocks.json",
07-outputs/acceptance-01/day01/v1/manifest.json:152:      "path": "render.json",
07-outputs/acceptance-01/day01/v1/manifest.json:158:      "path": "inputs.json",
07-outputs/acceptance-01/day01/v1/manifest.json:164:      "path": "proof-shot.png",
07-outputs/acceptance-01/day01/v1/manifest.json:170:  "postable": false,
07-outputs/acceptance-01/day01/v1/manifest.json:171:  "postable_why": "internal rehearsal",
07-outputs/acceptance-01/day01/v1/manifest.json:177:    "final_sha256": "6bf6bdad8e7f6e28df8813dc3a8b627b7431e5adc0a17839ab6dac038aa13719",
07-outputs/acceptance-01/day01/v1/manifest.json:186:  "rights": {
07-outputs/acceptance-01/day01/v1/manifest.json:194:    "scope": "not postable: internal rehearsal, review and QC proof only",
07-outputs/acceptance-01/manifest.json:3:  "base": "07-outputs/acceptance-01",
07-outputs/acceptance-01/manifest.json:10:      "path": "calendar.html",
07-outputs/acceptance-01/manifest.json:16:      "path": "calendar.json",
07-outputs/acceptance-01/manifest.json:22:      "path": "aeo/HUMAN-needed.json",
07-outputs/acceptance-01/manifest.json:28:      "path": "aeo/aeojs-check.json",
07-outputs/acceptance-01/manifest.json:34:      "path": "aeo/claim-check-jev-requests.json",
07-outputs/acceptance-01/manifest.json:40:      "path": "aeo/claim-check-sol-round1.json",
07-outputs/acceptance-01/manifest.json:46:      "path": "aeo/claim-check-sol.json",
07-outputs/acceptance-01/manifest.json:52:      "path": "aeo/claim-check.json",
07-outputs/acceptance-01/manifest.json:58:      "path": "aeo/gaps.json",
07-outputs/acceptance-01/manifest.json:64:      "path": "aeo/jev-answers-round1.json",
07-outputs/acceptance-01/manifest.json:70:      "path": "aeo/jev-answers.json",
07-outputs/acceptance-01/manifest.json:76:      "path": "aeo/lint.json",
07-outputs/acceptance-01/manifest.json:82:      "path": "aeo/manifest.json",
07-outputs/acceptance-01/manifest.json:88:      "path": "aeo/observations-baseline.jsonl",
07-outputs/acceptance-01/manifest.json:94:      "path": "aeo/observations.jsonl",
07-outputs/acceptance-01/manifest.json:100:      "path": "aeo/replay-baseline-drop-perplexity.json",
07-outputs/acceptance-01/manifest.json:106:      "path": "aeo/replay-baseline.json",
07-outputs/acceptance-01/manifest.json:112:      "path": "aeo/review.json",
07-outputs/acceptance-01/manifest.json:118:      "path": "aeo/rights.json",
07-outputs/acceptance-01/manifest.json:124:      "path": "aeo/track-summary.json",
07-outputs/acceptance-01/manifest.json:130:      "path": "aeo/evidence/snapshots/about.txt",
07-outputs/acceptance-01/manifest.json:136:      "path": "aeo/evidence/snapshots/agencies.txt",
07-outputs/acceptance-01/manifest.json:142:      "path": "aeo/evidence/snapshots/github.txt",
07-outputs/acceptance-01/manifest.json:148:      "path": "aeo/evidence/snapshots/home.txt",
07-outputs/acceptance-01/manifest.json:154:      "path": "aeo/evidence/snapshots/icon.txt",
07-outputs/acceptance-01/manifest.json:160:      "path": "aeo/evidence/snapshots/jewelers.txt",
07-outputs/acceptance-01/manifest.json:166:      "path": "aeo/evidence/snapshots/process.txt",
07-outputs/acceptance-01/manifest.json:172:      "path": "aeo/pages/crm-booking-inside-tools-you-already-use/claims.md",
07-outputs/acceptance-01/manifest.json:178:      "path": "aeo/pages/crm-booking-inside-tools-you-already-use/evidence.md",
07-outputs/acceptance-01/manifest.json:184:      "path": "aeo/pages/crm-booking-inside-tools-you-already-use/index.html",
07-outputs/acceptance-01/manifest.json:190:      "path": "aeo/pages/crm-booking-inside-tools-you-already-use/page.md",
07-outputs/acceptance-01/manifest.json:196:      "path": "aeo/pages/crm-booking-inside-tools-you-already-use/schema.jsonld",
07-outputs/acceptance-01/manifest.json:202:      "path": "aeo/pages/fix-costliest-workflow-with-software-you-pay-for/claims.md",
07-outputs/acceptance-01/manifest.json:208:      "path": "aeo/pages/fix-costliest-workflow-with-software-you-pay-for/evidence.md",
07-outputs/acceptance-01/manifest.json:214:      "path": "aeo/pages/fix-costliest-workflow-with-software-you-pay-for/index.html",
07-outputs/acceptance-01/manifest.json:220:      "path": "aeo/pages/fix-costliest-workflow-with-software-you-pay-for/page.md",
07-outputs/acceptance-01/manifest.json:226:      "path": "aeo/pages/fix-costliest-workflow-with-software-you-pay-for/schema.jsonld",
07-outputs/acceptance-01/manifest.json:232:      "path": "aeo/pages/jeweler-bridal-custom-enquiry-follow-up/claims.md",
07-outputs/acceptance-01/manifest.json:238:      "path": "aeo/pages/jeweler-bridal-custom-enquiry-follow-up/evidence.md",
07-outputs/acceptance-01/manifest.json:244:      "path": "aeo/pages/jeweler-bridal-custom-enquiry-follow-up/index.html",
07-outputs/acceptance-01/manifest.json:250:      "path": "aeo/pages/jeweler-bridal-custom-enquiry-follow-up/page.md",
07-outputs/acceptance-01/manifest.json:256:      "path": "aeo/pages/jeweler-bridal-custom-enquiry-follow-up/schema.jsonld",
07-outputs/acceptance-01/manifest.json:262:      "path": "aeo/preview/index.html",
07-outputs/acceptance-01/manifest.json:268:      "path": "aeo/preview/llms.txt",
07-outputs/acceptance-01/manifest.json:274:      "path": "aeo/preview/robots.txt",
07-outputs/acceptance-01/manifest.json:280:      "path": "aeo/preview/rss.xml",
07-outputs/acceptance-01/manifest.json:286:      "path": "aeo/preview/sitemap.xml",
07-outputs/acceptance-01/manifest.json:292:      "path": "aeo/preview/answers/crm-booking-inside-tools-you-already-use/index.html",
07-outputs/acceptance-01/manifest.json:298:      "path": "aeo/preview/answers/fix-costliest-workflow-with-software-you-pay-for/index.html",
07-outputs/acceptance-01/manifest.json:304:      "path": "aeo/preview/answers/jeweler-bridal-custom-enquiry-follow-up/index.html",
07-outputs/acceptance-01/manifest.json:310:      "path": "aeo/site-fixes/APPLY.txt",
07-outputs/acceptance-01/manifest.json:316:      "path": "aeo/site-fixes/llms.txt",
07-outputs/acceptance-01/manifest.json:322:      "path": "aeo/site-fixes/organization.jsonld",
07-outputs/acceptance-01/manifest.json:328:      "path": "aeo/site-fixes/robots.txt",
07-outputs/acceptance-01/manifest.json:334:      "path": "aeo/site-fixes/rss.xml",
07-outputs/acceptance-01/manifest.json:340:      "path": "aeo/site-fixes/sitemap.xml",
07-outputs/acceptance-01/manifest.json:346:      "path": "day01/.lock",
07-outputs/acceptance-01/manifest.json:352:      "path": "day01/approval-demo.json",
07-outputs/acceptance-01/manifest.json:358:      "path": "day01/change-request-v2.json",
07-outputs/acceptance-01/manifest.json:364:      "path": "day01/change-request-v3.json",
07-outputs/acceptance-01/manifest.json:370:      "path": "day01/human-open.json",
07-outputs/acceptance-01/manifest.json:376:      "path": "day01/recovery-test.json",
07-outputs/acceptance-01/manifest.json:382:      "path": "day01/seeded-tests.json",
07-outputs/acceptance-01/manifest.json:388:      "path": "day01/seeded/planted-secret-frame.png",
07-outputs/acceptance-01/manifest.json:394:      "path": "day01/seeded/planted-secret-masked.png",
07-outputs/acceptance-01/manifest.json:400:      "path": "day01/v1/blocks.json",
07-outputs/acceptance-01/manifest.json:406:      "path": "day01/v1/caption-ig.txt",
07-outputs/acceptance-01/manifest.json:412:      "path": "day01/v1/caption-schedule.json",
07-outputs/acceptance-01/manifest.json:418:      "path": "day01/v1/caption-tiktok.txt",
07-outputs/acceptance-01/manifest.json:424:      "path": "day01/v1/captions.vtt",
07-outputs/acceptance-01/manifest.json:430:      "path": "day01/v1/cover.png",
07-outputs/acceptance-01/manifest.json:436:      "path": "day01/v1/cut-sheet.md",
07-outputs/acceptance-01/manifest.json:442:      "path": "day01/v1/edl.json",
07-outputs/acceptance-01/manifest.json:448:      "path": "day01/v1/excerpts.json",
07-outputs/acceptance-01/manifest.json:454:      "path": "day01/v1/final-9x16.mp4",
07-outputs/acceptance-01/manifest.json:460:      "path": "day01/v1/inputs.json",
07-outputs/acceptance-01/manifest.json:466:      "path": "day01/v1/judge.json",
07-outputs/acceptance-01/manifest.json:472:      "path": "day01/v1/manifest.json",
07-outputs/acceptance-01/manifest.json:478:      "path": "day01/v1/original-excerpts-360.mp4",
07-outputs/acceptance-01/manifest.json:484:      "path": "day01/v1/post-checklist.md",
07-outputs/acceptance-01/manifest.json:490:      "path": "day01/v1/proof-shot.png",
07-outputs/acceptance-01/manifest.json:496:      "path": "day01/v1/proxy-480.mp4",
07-outputs/acceptance-01/manifest.json:502:      "path": "day01/v1/qc.json",
07-outputs/acceptance-01/manifest.json:508:      "path": "day01/v1/redactions.json",
07-outputs/acceptance-01/manifest.json:514:      "path": "day01/v1/render.json",
07-outputs/acceptance-01/manifest.json:520:      "path": "day01/v1/review.html",
07-outputs/acceptance-01/manifest.json:526:      "path": "day01/v1/rights.json",
07-outputs/acceptance-01/manifest.json:532:      "path": "day01/v2/blocks.json",
07-outputs/acceptance-01/manifest.json:538:      "path": "day01/v2/caption-ig.txt",
07-outputs/acceptance-01/manifest.json:544:      "path": "day01/v2/caption-schedule.json",
07-outputs/acceptance-01/manifest.json:550:      "path": "day01/v2/caption-tiktok.txt",
07-outputs/acceptance-01/manifest.json:556:      "path": "day01/v2/captions.vtt",
07-outputs/acceptance-01/manifest.json:562:      "path": "day01/v2/cover.png",
07-outputs/acceptance-01/manifest.json:568:      "path": "day01/v2/cut-sheet.md",
07-outputs/acceptance-01/manifest.json:574:      "path": "day01/v2/edl.json",
07-outputs/acceptance-01/manifest.json:580:      "path": "day01/v2/excerpts.json",
07-outputs/acceptance-01/manifest.json:586:      "path": "day01/v2/final-9x16.mp4",
07-outputs/acceptance-01/manifest.json:592:      "path": "day01/v2/inputs.json",
07-outputs/acceptance-01/manifest.json:598:      "path": "day01/v2/judge.json",
07-outputs/acceptance-01/manifest.json:604:      "path": "day01/v2/manifest.json",
07-outputs/acceptance-01/manifest.json:610:      "path": "day01/v2/original-excerpts-360.mp4",
07-outputs/acceptance-01/manifest.json:616:      "path": "day01/v2/post-checklist.md",
07-outputs/acceptance-01/manifest.json:622:      "path": "day01/v2/proof-shot.png",
07-outputs/acceptance-01/manifest.json:628:      "path": "day01/v2/proxy-480.mp4",
07-outputs/acceptance-01/manifest.json:634:      "path": "day01/v2/qc.json",
07-outputs/acceptance-01/manifest.json:640:      "path": "day01/v2/redactions.json",
07-outputs/acceptance-01/manifest.json:646:      "path": "day01/v2/render.json",
07-outputs/acceptance-01/manifest.json:652:      "path": "day01/v2/review.html",
07-outputs/acceptance-01/manifest.json:658:      "path": "day01/v2/rights.json",
07-outputs/acceptance-01/manifest.json:664:      "path": "day01/v3/blocks.json",
07-outputs/acceptance-01/manifest.json:670:      "path": "day01/v3/caption-ig.txt",
07-outputs/acceptance-01/manifest.json:676:      "path": "day01/v3/caption-schedule.json",
07-outputs/acceptance-01/manifest.json:682:      "path": "day01/v3/caption-tiktok.txt",
07-outputs/acceptance-01/manifest.json:688:      "path": "day01/v3/captions.vtt",
07-outputs/acceptance-01/manifest.json:694:      "path": "day01/v3/cover.png",
07-outputs/acceptance-01/manifest.json:700:      "path": "day01/v3/cut-sheet.md",
07-outputs/acceptance-01/manifest.json:706:      "path": "day01/v3/edl.json",
07-outputs/acceptance-01/manifest.json:712:      "path": "day01/v3/excerpts.json",
07-outputs/acceptance-01/manifest.json:718:      "path": "day01/v3/final-9x16.mp4",
07-outputs/acceptance-01/manifest.json:724:      "path": "day01/v3/inputs.json",
07-outputs/acceptance-01/manifest.json:730:      "path": "day01/v3/judge.json",
07-outputs/acceptance-01/manifest.json:736:      "path": "day01/v3/manifest.json",
07-outputs/acceptance-01/manifest.json:742:      "path": "day01/v3/original-excerpts-360.mp4",
07-outputs/acceptance-01/manifest.json:748:      "path": "day01/v3/post-checklist.md",
07-outputs/acceptance-01/manifest.json:754:      "path": "day01/v3/proof-shot.png",
07-outputs/acceptance-01/manifest.json:760:      "path": "day01/v3/proxy-480.mp4",
07-outputs/acceptance-01/manifest.json:766:      "path": "day01/v3/qc.json",
07-outputs/acceptance-01/manifest.json:772:      "path": "day01/v3/redactions.json",
07-outputs/acceptance-01/manifest.json:778:      "path": "day01/v3/render.json",
07-outputs/acceptance-01/manifest.json:784:      "path": "day01/v3/review.html",
07-outputs/acceptance-01/manifest.json:790:      "path": "day01/v3/rights.json",
07-outputs/acceptance-01/manifest.json:796:      "path": "email/HUMAN-needed.json",
07-outputs/acceptance-01/manifest.json:802:      "path": "email/claim-check-jev-requests.json",
07-outputs/acceptance-01/manifest.json:808:      "path": "email/claim-check-sol.json",
07-outputs/acceptance-01/manifest.json:814:      "path": "email/claim-check.json",
07-outputs/acceptance-01/manifest.json:820:      "path": "email/claims.json",
07-outputs/acceptance-01/manifest.json:826:      "path": "email/cold-a-2.eml",
07-outputs/acceptance-01/manifest.json:832:      "path": "email/cold-a-3.eml",
07-outputs/acceptance-01/manifest.json:838:      "path": "email/cold-b-1.eml",
07-outputs/acceptance-01/manifest.json:844:      "path": "email/cold-b-2.eml",
07-outputs/acceptance-01/manifest.json:850:      "path": "email/cold-b-3.eml",
07-outputs/acceptance-01/manifest.json:856:      "path": "email/cold.eml",
07-outputs/acceptance-01/manifest.json:862:      "path": "email/evidence-check.json",
07-outputs/acceptance-01/manifest.json:868:      "path": "email/jev-answers-round1.json",
07-outputs/acceptance-01/manifest.json:874:      "path": "email/jev-answers.json",
07-outputs/acceptance-01/manifest.json:880:      "path": "email/lint-bad.json",
07-outputs/acceptance-01/manifest.json:886:      "path": "email/lint-good.json",
07-outputs/acceptance-01/manifest.json:892:      "path": "email/manifest.json",
07-outputs/acceptance-01/manifest.json:898:      "path": "email/preflight-cold-sender.invalid.json",
07-outputs/acceptance-01/manifest.json:904:      "path": "email/preflight-zerosumsolutions.com.json",
07-outputs/acceptance-01/manifest.json:910:      "path": "email/review.json",
07-outputs/acceptance-01/manifest.json:916:      "path": "email/rights.json",
07-outputs/acceptance-01/manifest.json:922:      "path": "email/send-proof.json",
07-outputs/acceptance-01/manifest.json:928:      "path": "email/warm-founding.eml",
07-outputs/acceptance-01/manifest.json:934:      "path": "email/warm-tester.eml",
07-outputs/acceptance-01/manifest.json:940:      "path": "email/warm.eml",
07-outputs/acceptance-01/manifest.json:946:      "path": "email/bad/bad-brand-voice.eml",
07-outputs/acceptance-01/manifest.json:952:      "path": "email/bad/bad-cold-first-line-no-url.eml",
07-outputs/acceptance-01/manifest.json:958:      "path": "email/bad/bad-cold-no-address.eml",
07-outputs/acceptance-01/manifest.json:964:      "path": "email/bad/bad-cold-no-source.eml",
07-outputs/acceptance-01/manifest.json:970:      "path": "email/bad/bad-cold-not-blocked.eml",
07-outputs/acceptance-01/manifest.json:976:      "path": "email/bad/bad-cold-too-long.eml",
07-outputs/acceptance-01/manifest.json:982:      "path": "email/bad/bad-fake-familiarity.eml",
07-outputs/acceptance-01/manifest.json:988:      "path": "email/bad/bad-html-pixel.eml",
07-outputs/acceptance-01/manifest.json:994:      "path": "email/bad/bad-no-ask.eml",
07-outputs/acceptance-01/manifest.json:1000:      "path": "email/bad/bad-no-optout.eml",
07-outputs/acceptance-01/manifest.json:1006:      "path": "email/bad/bad-price.eml",
07-outputs/acceptance-01/manifest.json:1012:      "path": "email/bad/bad-promise.eml",
07-outputs/acceptance-01/manifest.json:1018:      "path": "email/bad/bad-real-address.eml",
07-outputs/acceptance-01/manifest.json:1024:      "path": "email/bad/bad-subject.eml",
07-outputs/acceptance-01/manifest.json:1030:      "path": "email/bad/bad-two-asks.eml",
07-outputs/acceptance-01/manifest.json:1036:      "path": "email/bad/bad-two-links.eml",
07-outputs/acceptance-01/manifest.json:1042:      "path": "email/bad/bad-unnamed-sender.eml",
07-outputs/acceptance-01/manifest.json:1048:      "path": "email/bad/bad-warm-relationship-not-stated.eml",
07-outputs/acceptance-01/manifest.json:1054:      "path": "email/bad/bad-warm-too-long.eml",
07-outputs/acceptance-01/manifest.json:1060:      "path": "email/evidence/evidence-index.json",
07-outputs/acceptance-01/manifest.json:1066:      "path": "email/evidence/pages.json",
07-outputs/acceptance-01/manifest.json:1072:      "path": "email/evidence/snapshots/evensen-about.txt",
07-outputs/acceptance-01/manifest.json:1078:      "path": "email/evidence/snapshots/evensen-home.txt",
07-outputs/acceptance-01/manifest.json:1084:      "path": "email/evidence/snapshots/whiskeycrumbs-home.txt",
07-outputs/acceptance-01/manifest.json:1090:      "path": "email/evidence/snapshots/whiskeycrumbs-in-person-classes.txt",
07-outputs/acceptance-01/manifest.json:1096:      "path": "email/evidence/snapshots/whiskeycrumbs-ordering.txt",
07-outputs/acceptance-01/manifest.json:1102:      "path": "email/src/cold-a-2.json",
07-outputs/acceptance-01/manifest.json:1108:      "path": "email/src/cold-a-3.json",
07-outputs/acceptance-01/manifest.json:1114:      "path": "email/src/cold-b-1.json",
07-outputs/acceptance-01/manifest.json:1120:      "path": "email/src/cold-b-2.json",
07-outputs/acceptance-01/manifest.json:1126:      "path": "email/src/cold-b-3.json",
07-outputs/acceptance-01/manifest.json:1132:      "path": "email/src/cold.json",
07-outputs/acceptance-01/manifest.json:1138:      "path": "email/src/warm-founding.json",
07-outputs/acceptance-01/manifest.json:1144:      "path": "email/src/warm-tester.json",
07-outputs/acceptance-01/manifest.json:1150:      "path": "email/src/warm.json",
07-outputs/acceptance-01/manifest.json:1156:      "path": "intel/c1-waiting.json",
07-outputs/acceptance-01/manifest.json:1162:      "path": "intel/digest-brief.md",
07-outputs/acceptance-01/manifest.json:1168:      "path": "intel/digest-manifest.json",
07-outputs/acceptance-01/manifest.json:1174:      "path": "intel/digest-rights.json",
07-outputs/acceptance-01/manifest.json:1180:      "path": "intel/digest.html",
07-outputs/acceptance-01/manifest.json:1186:      "path": "intel/digest.json",
07-outputs/acceptance-01/manifest.json:1192:      "path": "intel/digest.md",
07-outputs/acceptance-01/manifest.json:1198:      "path": "intel/ideas.json",
07-outputs/acceptance-01/manifest.json:1204:      "path": "intel/link-check.json",
07-outputs/acceptance-01/manifest.json:1210:      "path": "intel/manifest.json",
07-outputs/acceptance-01/manifest.json:1216:      "path": "intel/notebooklm-handoff.json",
07-outputs/acceptance-01/manifest.json:1222:      "path": "intel/observations.jsonl",
07-outputs/acceptance-01/manifest.json:1228:      "path": "intel/planted-test.json",
07-outputs/acceptance-01/manifest.json:1234:      "path": "intel/rights.json",
07-outputs/acceptance-01/manifest.json:1240:      "path": "intel/scan.jsonl",
07-outputs/acceptance-01/manifest.json:1246:      "path": "intel/slack-receipt.json",
07-outputs/acceptance-01/manifest.json:1252:      "path": "intel/transcripts.json",
07-outputs/acceptance-01/manifest.json:1258:      "path": "intel/watchlist-proposal.md",
07-outputs/acceptance-01/manifest.json:1264:      "path": "intel/inputs/creators-scanned.json",
07-outputs/acceptance-01/manifest.json:1270:      "path": "intel/inputs/seeds.json",
07-outputs/acceptance-01/manifest.json:1276:      "path": "intel/inputs/selection.json",
07-outputs/acceptance-01/manifest.json:1282:      "path": "intel/inputs/source-captures.json",
07-outputs/acceptance-01/manifest.json:1288:      "path": "intel/inputs/watchlist.json",
07-outputs/acceptance-01/manifest.json:1294:      "path": "learning/dashboard.html",
07-outputs/acceptance-01/manifest.json:1300:      "path": "learning/dashboard.json",
07-outputs/acceptance-01/manifest.json:1306:      "path": "learning/human-H2.md",
07-outputs/acceptance-01/manifest.json:1312:      "path": "learning/manifest.json",
07-outputs/acceptance-01/manifest.json:1318:      "path": "learning/monday.md",
07-outputs/acceptance-01/manifest.json:1324:      "path": "learning/replay-report.txt",
07-outputs/acceptance-01/manifest.json:1330:      "path": "learning/review.facts.json",
07-outputs/acceptance-01/manifest.json:1336:      "path": "learning/rights.json",
07-outputs/acceptance-01/manifest.json:1342:      "path": "learning/spotcheck.json",
07-outputs/acceptance-01/manifest.json:1348:      "path": "learning/checks/H1.json",
07-outputs/acceptance-01/manifest.json:1354:      "path": "learning/checks/H2.json",
07-outputs/acceptance-01/manifest.json:1360:      "path": "learning/checks/orphan-demo.txt",
07-outputs/acceptance-01/manifest.json:1366:      "path": "product/HUMAN-needed.json",
07-outputs/acceptance-01/manifest.json:1372:      "path": "product/claimcheck.json",
07-outputs/acceptance-01/manifest.json:1378:      "path": "product/claims.md",
07-outputs/acceptance-01/manifest.json:1384:      "path": "product/fidelity.md",
07-outputs/acceptance-01/manifest.json:1390:      "path": "product/film-16x9.mp4",
07-outputs/acceptance-01/manifest.json:1396:      "path": "product/film-16x9.vtt",
07-outputs/acceptance-01/manifest.json:1402:      "path": "product/film-1x1.mp4",
07-outputs/acceptance-01/manifest.json:1408:      "path": "product/jev.json",
07-outputs/acceptance-01/manifest.json:1414:      "path": "product/manifest.json",
07-outputs/acceptance-01/manifest.json:1420:      "path": "product/proxy-16x9.mp4",
07-outputs/acceptance-01/manifest.json:1426:      "path": "product/proxy-1x1.mp4",
07-outputs/acceptance-01/manifest.json:1432:      "path": "product/proxy-9x16.mp4",
07-outputs/acceptance-01/manifest.json:1438:      "path": "product/rights.json",
07-outputs/acceptance-01/manifest.json:1444:      "path": "product/scenes.json",
07-outputs/acceptance-01/manifest.json:1450:      "path": "product/vertical-9x16.mp4",
07-outputs/acceptance-01/manifest.json:1456:      "path": "product/capture/hyperframes-capture.json",
07-outputs/acceptance-01/manifest.json:1462:      "path": "product/capture/receipts.json",
07-outputs/acceptance-01/manifest.json:1468:      "path": "product/capture/dom/agents.txt",
07-outputs/acceptance-01/manifest.json:1474:      "path": "product/capture/dom/approved-queued.txt",
07-outputs/acceptance-01/manifest.json:1480:      "path": "product/capture/dom/draft-saved.txt",
07-outputs/acceptance-01/manifest.json:1486:      "path": "product/capture/dom/home.txt",
07-outputs/acceptance-01/manifest.json:1492:      "path": "product/capture/dom/inbox-list.txt",
07-outputs/acceptance-01/manifest.json:1498:      "path": "product/capture/dom/phone-inbox.txt",
07-outputs/acceptance-01/manifest.json:1504:      "path": "product/capture/dom/thread-open.txt",
07-outputs/acceptance-01/manifest.json:1510:      "path": "product/capture/shots/agents.png",
07-outputs/acceptance-01/manifest.json:1516:      "path": "product/capture/shots/approved-queued.png",
07-outputs/acceptance-01/manifest.json:1522:      "path": "product/capture/shots/draft-saved.png",
07-outputs/acceptance-01/manifest.json:1528:      "path": "product/capture/shots/home.png",
07-outputs/acceptance-01/manifest.json:1534:      "path": "product/capture/shots/inbox-list.png",
07-outputs/acceptance-01/manifest.json:1540:      "path": "product/capture/shots/phone-inbox.png",
07-outputs/acceptance-01/manifest.json:1546:      "path": "product/capture/shots/thread-open.png",
07-outputs/acceptance-01/manifest.json:1552:      "path": "product/jev-frames/s02-inbox-capture.png",
07-outputs/acceptance-01/manifest.json:1558:      "path": "product/jev-frames/s02-inbox-film.png",
07-outputs/acceptance-01/manifest.json:1564:      "path": "product/jev-frames/s02-inbox-film.raw.png",
07-outputs/acceptance-01/manifest.json:1570:      "path": "product/jev-frames/s03-thread-capture.png",
07-outputs/acceptance-01/manifest.json:1576:      "path": "product/jev-frames/s03-thread-film.png",
07-outputs/acceptance-01/manifest.json:1582:      "path": "product/jev-frames/s03-thread-film.raw.png",
07-outputs/acceptance-01/manifest.json:1588:      "path": "product/jev-frames/s04-draft-capture.png",
07-outputs/acceptance-01/manifest.json:1594:      "path": "product/jev-frames/s04-draft-film.png",
07-outputs/acceptance-01/manifest.json:1600:      "path": "product/jev-frames/s04-draft-film.raw.png",
07-outputs/acceptance-01/manifest.json:1606:      "path": "product/jev-frames/s05-approve-capture.png",
07-outputs/acceptance-01/manifest.json:1612:      "path": "product/jev-frames/s05-approve-film.png",
07-outputs/acceptance-01/manifest.json:1618:      "path": "product/jev-frames/s05-approve-film.raw.png",
07-outputs/acceptance-01/manifest.json:1624:      "path": "product/jev-frames/s06-agents-capture.png",
07-outputs/acceptance-01/manifest.json:1630:      "path": "product/jev-frames/s06-agents-film.png",
07-outputs/acceptance-01/manifest.json:1636:      "path": "product/jev-frames/s06-agents-film.raw.png",
07-outputs/acceptance-01/manifest.json:1642:      "path": "product/jev-frames/s07-phone-capture.png",
07-outputs/acceptance-01/manifest.json:1648:      "path": "product/jev-frames/s07-phone-film.png",
07-outputs/acceptance-01/manifest.json:1654:      "path": "product/jev-frames/s07-phone-film.raw.png",
07-outputs/acceptance-01/manifest.json:1660:      "path": "product/jev-frames/v1-16x9-s02-inbox-capture.png",
07-outputs/acceptance-01/manifest.json:1666:      "path": "product/jev-frames/v1-16x9-s02-inbox-film.png",
07-outputs/acceptance-01/manifest.json:1672:      "path": "product/jev-frames/v1-16x9-s02-inbox-film.raw.png",
07-outputs/acceptance-01/manifest.json:1678:      "path": "product/jev-frames/v1-16x9-s03-thread-capture.png",
07-outputs/acceptance-01/manifest.json:1684:      "path": "product/jev-frames/v1-16x9-s03-thread-film.png",
07-outputs/acceptance-01/manifest.json:1690:      "path": "product/jev-frames/v1-16x9-s03-thread-film.raw.png",
07-outputs/acceptance-01/manifest.json:1696:      "path": "product/jev-frames/v1-16x9-s04-draft-capture.png",
07-outputs/acceptance-01/manifest.json:1702:      "path": "product/jev-frames/v1-16x9-s04-draft-film.png",
07-outputs/acceptance-01/manifest.json:1708:      "path": "product/jev-frames/v1-16x9-s04-draft-film.raw.png",
07-outputs/acceptance-01/manifest.json:1714:      "path": "product/jev-frames/v1-16x9-s05-approve-capture.png",
07-outputs/acceptance-01/manifest.json:1720:      "path": "product/jev-frames/v1-16x9-s05-approve-film.png",
07-outputs/acceptance-01/manifest.json:1726:      "path": "product/jev-frames/v1-16x9-s05-approve-film.raw.png",
07-outputs/acceptance-01/manifest.json:1732:      "path": "product/jev-frames/v1-16x9-s06-agents-capture.png",
07-outputs/acceptance-01/manifest.json:1738:      "path": "product/jev-frames/v1-16x9-s06-agents-film.png",
07-outputs/acceptance-01/manifest.json:1744:      "path": "product/jev-frames/v1-16x9-s06-agents-film.raw.png",
07-outputs/acceptance-01/manifest.json:1750:      "path": "product/jev-frames/v1-16x9-s07-phone-capture.png",
07-outputs/acceptance-01/manifest.json:1756:      "path": "product/jev-frames/v1-16x9-s07-phone-film.png",
07-outputs/acceptance-01/manifest.json:1762:      "path": "product/jev-frames/v1-16x9-s07-phone-film.raw.png",
07-outputs/acceptance-01/manifest.json:1768:      "path": "product/jev-frames/v1-1x1-c02-draft-capture.png",
07-outputs/acceptance-01/manifest.json:1774:      "path": "product/jev-frames/v1-1x1-c02-draft-film.png",
07-outputs/acceptance-01/manifest.json:1780:      "path": "product/jev-frames/v1-1x1-c02-draft-film.raw.png",
07-outputs/acceptance-01/manifest.json:1786:      "path": "product/jev-frames/v1-1x1-c03-approve-capture.png",
07-outputs/acceptance-01/manifest.json:1792:      "path": "product/jev-frames/v1-1x1-c03-approve-film.png",
07-outputs/acceptance-01/manifest.json:1798:      "path": "product/jev-frames/v1-1x1-c03-approve-film.raw.png",
07-outputs/acceptance-01/manifest.json:1804:      "path": "product/jev-frames/v1-1x1-c04-agents-capture.png",
07-outputs/acceptance-01/manifest.json:1810:      "path": "product/jev-frames/v1-1x1-c04-agents-film.png",
07-outputs/acceptance-01/manifest.json:1816:      "path": "product/jev-frames/v1-1x1-c04-agents-film.raw.png",
07-outputs/acceptance-01/manifest.json:1822:      "path": "product/jev-frames/v1-9x16-c02-draft-capture.png",
07-outputs/acceptance-01/manifest.json:1828:      "path": "product/jev-frames/v1-9x16-c02-draft-film.png",
07-outputs/acceptance-01/manifest.json:1834:      "path": "product/jev-frames/v1-9x16-c02-draft-film.raw.png",
07-outputs/acceptance-01/manifest.json:1840:      "path": "product/jev-frames/v1-9x16-c03-approve-capture.png",
07-outputs/acceptance-01/manifest.json:1846:      "path": "product/jev-frames/v1-9x16-c03-approve-film.png",
07-outputs/acceptance-01/manifest.json:1852:      "path": "product/jev-frames/v1-9x16-c03-approve-film.raw.png",
07-outputs/acceptance-01/manifest.json:1858:      "path": "product/jev-frames/v1-9x16-c04-agents-capture.png",
07-outputs/acceptance-01/manifest.json:1864:      "path": "product/jev-frames/v1-9x16-c04-agents-film.png",
07-outputs/acceptance-01/manifest.json:1870:      "path": "product/jev-frames/v1-9x16-c04-agents-film.raw.png",
07-outputs/acceptance-01/manifest.json:1876:      "path": "product/jev-frames/v2-16x9-s02-inbox-capture.png",
07-outputs/acceptance-01/manifest.json:1882:      "path": "product/jev-frames/v2-16x9-s02-inbox-film.png",
07-outputs/acceptance-01/manifest.json:1888:      "path": "product/jev-frames/v2-16x9-s02-inbox-film.raw.png",
07-outputs/acceptance-01/manifest.json:1894:      "path": "product/jev-frames/v2-16x9-s03-thread-capture.png",
07-outputs/acceptance-01/manifest.json:1900:      "path": "product/jev-frames/v2-16x9-s03-thread-film.png",
07-outputs/acceptance-01/manifest.json:1906:      "path": "product/jev-frames/v2-16x9-s03-thread-film.raw.png",
07-outputs/acceptance-01/manifest.json:1912:      "path": "product/jev-frames/v2-16x9-s04-draft-capture.png",
07-outputs/acceptance-01/manifest.json:1918:      "path": "product/jev-frames/v2-16x9-s04-draft-film.png",
07-outputs/acceptance-01/manifest.json:1924:      "path": "product/jev-frames/v2-16x9-s04-draft-film.raw.png",
07-outputs/acceptance-01/manifest.json:1930:      "path": "product/jev-frames/v2-16x9-s05-approve-capture.png",
07-outputs/acceptance-01/manifest.json:1936:      "path": "product/jev-frames/v2-16x9-s05-approve-film.png",
07-outputs/acceptance-01/manifest.json:1942:      "path": "product/jev-frames/v2-16x9-s05-approve-film.raw.png",
07-outputs/acceptance-01/manifest.json:1948:      "path": "product/jev-frames/v2-16x9-s06-agents-capture.png",
07-outputs/acceptance-01/manifest.json:1954:      "path": "product/jev-frames/v2-16x9-s06-agents-film.png",
07-outputs/acceptance-01/manifest.json:1960:      "path": "product/jev-frames/v2-16x9-s06-agents-film.raw.png",
07-outputs/acceptance-01/manifest.json:1966:      "path": "product/jev-frames/v2-16x9-s07-phone-capture.png",
07-outputs/acceptance-01/manifest.json:1972:      "path": "product/jev-frames/v2-16x9-s07-phone-film.png",
07-outputs/acceptance-01/manifest.json:1978:      "path": "product/jev-frames/v2-16x9-s07-phone-film.raw.png",
07-outputs/acceptance-01/manifest.json:1984:      "path": "product/jev-frames/v2-1x1-c02-draft-capture.png",
07-outputs/acceptance-01/manifest.json:1990:      "path": "product/jev-frames/v2-1x1-c02-draft-film.png",
07-outputs/acceptance-01/manifest.json:1996:      "path": "product/jev-frames/v2-1x1-c02-draft-film.raw.png",
07-outputs/acceptance-01/manifest.json:2002:      "path": "product/jev-frames/v2-1x1-c03-approve-capture.png",
07-outputs/acceptance-01/manifest.json:2008:      "path": "product/jev-frames/v2-1x1-c03-approve-film.png",
07-outputs/acceptance-01/manifest.json:2014:      "path": "product/jev-frames/v2-1x1-c03-approve-film.raw.png",
07-outputs/acceptance-01/manifest.json:2020:      "path": "product/jev-frames/v2-1x1-c04-agents-capture.png",
07-outputs/acceptance-01/manifest.json:2026:      "path": "product/jev-frames/v2-1x1-c04-agents-film.png",
07-outputs/acceptance-01/manifest.json:2032:      "path": "product/jev-frames/v2-1x1-c04-agents-film.raw.png",
07-outputs/acceptance-01/manifest.json:2038:      "path": "product/jev-frames/v2-9x16-c02-draft-capture.png",
07-outputs/acceptance-01/manifest.json:2044:      "path": "product/jev-frames/v2-9x16-c02-draft-film.png",
07-outputs/acceptance-01/manifest.json:2050:      "path": "product/jev-frames/v2-9x16-c02-draft-film.raw.png",
07-outputs/acceptance-01/manifest.json:2056:      "path": "product/jev-frames/v2-9x16-c03-approve-capture.png",
07-outputs/acceptance-01/manifest.json:2062:      "path": "product/jev-frames/v2-9x16-c03-approve-film.png",
07-outputs/acceptance-01/manifest.json:2068:      "path": "product/jev-frames/v2-9x16-c03-approve-film.raw.png",
07-outputs/acceptance-01/manifest.json:2074:      "path": "product/jev-frames/v2-9x16-c04-agents-capture.png",
07-outputs/acceptance-01/manifest.json:2080:      "path": "product/jev-frames/v2-9x16-c04-agents-film.png",
07-outputs/acceptance-01/manifest.json:2086:      "path": "product/jev-frames/v2-9x16-c04-agents-film.raw.png",
07-outputs/acceptance-01/manifest.json:2092:      "path": "product/v2/HUMAN-needed.json",
07-outputs/acceptance-01/manifest.json:2098:      "path": "product/v2/claimcheck.json",
07-outputs/acceptance-01/manifest.json:2104:      "path": "product/v2/claims.md",
07-outputs/acceptance-01/manifest.json:2110:      "path": "product/v2/diff.md",
07-outputs/acceptance-01/manifest.json:2116:      "path": "product/v2/fidelity.md",
07-outputs/acceptance-01/manifest.json:2122:      "path": "product/v2/film-16x9.mp4",
07-outputs/acceptance-01/manifest.json:2128:      "path": "product/v2/film-1x1.mp4",
07-outputs/acceptance-01/manifest.json:2134:      "path": "product/v2/identity.json",
07-outputs/acceptance-01/manifest.json:2140:      "path": "product/v2/manifest.json",
07-outputs/acceptance-01/manifest.json:2146:      "path": "product/v2/proxy-16x9.mp4",
07-outputs/acceptance-01/manifest.json:2152:      "path": "product/v2/proxy-1x1.mp4",
07-outputs/acceptance-01/manifest.json:2158:      "path": "product/v2/proxy-9x16.mp4",
07-outputs/acceptance-01/manifest.json:2164:      "path": "product/v2/reviewer-note.md",
07-outputs/acceptance-01/manifest.json:2170:      "path": "product/v2/rights.json",
07-outputs/acceptance-01/manifest.json:2176:      "path": "product/v2/scenes.json",
07-outputs/acceptance-01/manifest.json:2182:      "path": "product/v2/vertical-9x16.mp4",
07-outputs/acceptance-01/manifest.json:2188:      "path": "stills/alt.json",
07-outputs/acceptance-01/manifest.json:2194:      "path": "stills/audit.json",
07-outputs/acceptance-01/manifest.json:2200:      "path": "stills/build-qc.json",
07-outputs/acceptance-01/manifest.json:2206:      "path": "stills/cover-01.png",
07-outputs/acceptance-01/manifest.json:2212:      "path": "stills/cover-02.png",
07-outputs/acceptance-01/manifest.json:2218:      "path": "stills/cover-03.png",
07-outputs/acceptance-01/manifest.json:2224:      "path": "stills/jev.json",
07-outputs/acceptance-01/manifest.json:2230:      "path": "stills/manifest.json",
07-outputs/acceptance-01/manifest.json:2236:      "path": "stills/rights.json",
07-outputs/acceptance-01/manifest.json:2242:      "path": "stills/slide-01.png",
07-outputs/acceptance-01/manifest.json:2248:      "path": "stills/slide-02.png",
07-outputs/acceptance-01/manifest.json:2254:      "path": "stills/slide-03.png",
07-outputs/acceptance-01/manifest.json:2260:      "path": "stills/slide-04.png",
07-outputs/acceptance-01/manifest.json:2266:      "path": "stills/slide-05.png",
07-outputs/acceptance-01/manifest.json:2272:      "path": "stills/slide-06.png",
07-outputs/acceptance-01/manifest.json:2278:      "path": "stills/readback/cover-01-180x320-x2.png",
07-outputs/acceptance-01/manifest.json:2284:      "path": "stills/readback/cover-01-180x320.png",
07-outputs/acceptance-01/manifest.json:2290:      "path": "stills/readback/cover-01-alt.png",
07-outputs/acceptance-01/manifest.json:2296:      "path": "stills/readback/cover-01-thumb160-x2.png",
07-outputs/acceptance-01/manifest.json:2302:      "path": "stills/readback/cover-01-thumb160.png",
07-outputs/acceptance-01/manifest.json:2308:      "path": "stills/readback/cover-02-180x320-x2.png",
07-outputs/acceptance-01/manifest.json:2314:      "path": "stills/readback/cover-02-180x320.png",
07-outputs/acceptance-01/manifest.json:2320:      "path": "stills/readback/cover-02-alt.png",
07-outputs/acceptance-01/manifest.json:2326:      "path": "stills/readback/cover-02-thumb160-x2.png",
07-outputs/acceptance-01/manifest.json:2332:      "path": "stills/readback/cover-02-thumb160.png",
07-outputs/acceptance-01/manifest.json:2338:      "path": "stills/readback/cover-03-180x320-x2.png",
07-outputs/acceptance-01/manifest.json:2344:      "path": "stills/readback/cover-03-180x320.png",
07-outputs/acceptance-01/manifest.json:2350:      "path": "stills/readback/cover-03-alt.png",
07-outputs/acceptance-01/manifest.json:2356:      "path": "stills/readback/cover-03-thumb160-x2.png",
07-outputs/acceptance-01/manifest.json:2362:      "path": "stills/readback/cover-03-thumb160.png",
07-outputs/acceptance-01/manifest.json:2368:      "path": "stills/source/beat.json",
07-outputs/acceptance-01/manifest.json:2374:      "path": "stills/source/cover-01.html",
07-outputs/acceptance-01/manifest.json:2380:      "path": "stills/source/cover-02.html",
07-outputs/acceptance-01/manifest.json:2386:      "path": "stills/source/cover-03.html",
07-outputs/acceptance-01/manifest.json:2392:      "path": "stills/source/slide-01.html",
07-outputs/acceptance-01/manifest.json:2398:      "path": "stills/source/slide-02.html",
07-outputs/acceptance-01/manifest.json:2404:      "path": "stills/source/slide-03.html",
07-outputs/acceptance-01/manifest.json:2410:      "path": "stills/source/slide-04.html",
07-outputs/acceptance-01/manifest.json:2416:      "path": "stills/source/slide-05.html",
07-outputs/acceptance-01/manifest.json:2422:      "path": "stills/source/slide-06.html",
07-outputs/acceptance-01/manifest.json:2428:      "path": "week/batch.md",
07-outputs/acceptance-01/manifest.json:2434:      "path": "week/brief-2026-11-23.md",
07-outputs/acceptance-01/manifest.json:2440:      "path": "week/day-01.md",
07-outputs/acceptance-01/manifest.json:2446:      "path": "week/day-02.md",
07-outputs/acceptance-01/manifest.json:2452:      "path": "week/day-03.md",
07-outputs/acceptance-01/manifest.json:2458:      "path": "week/day-04.md",
07-outputs/acceptance-01/manifest.json:2464:      "path": "week/day-05.md",
07-outputs/acceptance-01/manifest.json:2470:      "path": "week/day-06.md",
07-outputs/acceptance-01/manifest.json:2476:      "path": "week/day-07.md",
07-outputs/acceptance-01/manifest.json:2482:      "path": "week/day-08.md",
07-outputs/acceptance-01/manifest.json:2488:      "path": "week/manifest.json",
07-outputs/acceptance-01/manifest.json:2494:      "path": "week/rights.json",
07-outputs/acceptance-01/manifest.json:2500:      "path": "week/scripts.json",
07-outputs/acceptance-01/manifest.json:2506:      "path": "week/_work/calendar-themes.json",
07-outputs/acceptance-01/manifest.json:2512:      "path": "week/_work/embeddings.json",
07-outputs/acceptance-01/manifest.json:2518:      "path": "week/_work/events.json",
07-outputs/acceptance-01/manifest.json:2524:      "path": "week/_work/events.json.fp",
07-outputs/acceptance-01/manifest.json:2530:      "path": "week/_work/facts.json",
07-outputs/acceptance-01/manifest.json:2536:      "path": "week/_work/plan.json",
07-outputs/acceptance-01/manifest.json:2542:      "path": "week/_work/plan.json.fp",
07-outputs/acceptance-01/manifest.json:2548:      "path": "week/_work/day-01/critique.json",
07-outputs/acceptance-01/manifest.json:2554:      "path": "week/_work/day-01/critique.json.fp",
07-outputs/acceptance-01/manifest.json:2560:      "path": "week/_work/day-01/draft.json",
07-outputs/acceptance-01/manifest.json:2566:      "path": "week/_work/day-01/draft.json.fp",
07-outputs/acceptance-01/manifest.json:2572:      "path": "week/_work/day-01/hooks.json",
07-outputs/acceptance-01/manifest.json:2578:      "path": "week/_work/day-01/hooks.json.fp",
07-outputs/acceptance-01/manifest.json:2584:      "path": "week/_work/day-01/variants.json",
07-outputs/acceptance-01/manifest.json:2590:      "path": "week/_work/day-01/variants.json.fp",
07-outputs/acceptance-01/manifest.json:2596:      "path": "week/_work/day-02/critique.json",
07-outputs/acceptance-01/manifest.json:2602:      "path": "week/_work/day-02/critique.json.fp",
07-outputs/acceptance-01/manifest.json:2608:      "path": "week/_work/day-02/draft.json",
07-outputs/acceptance-01/manifest.json:2614:      "path": "week/_work/day-02/draft.json.fp",
07-outputs/acceptance-01/manifest.json:2620:      "path": "week/_work/day-02/hooks.json",
07-outputs/acceptance-01/manifest.json:2626:      "path": "week/_work/day-02/hooks.json.fp",
07-outputs/acceptance-01/manifest.json:2632:      "path": "week/_work/day-02/variants.json",
07-outputs/acceptance-01/manifest.json:2638:      "path": "week/_work/day-02/variants.json.fp",
07-outputs/acceptance-01/manifest.json:2644:      "path": "week/_work/day-03/critique.json",
07-outputs/acceptance-01/manifest.json:2650:      "path": "week/_work/day-03/critique.json.fp",
07-outputs/acceptance-01/manifest.json:2656:      "path": "week/_work/day-03/draft.json",
07-outputs/acceptance-01/manifest.json:2662:      "path": "week/_work/day-03/draft.json.fp",
07-outputs/acceptance-01/manifest.json:2668:      "path": "week/_work/day-03/hooks.json",
07-outputs/acceptance-01/manifest.json:2674:      "path": "week/_work/day-03/hooks.json.fp",
07-outputs/acceptance-01/manifest.json:2680:      "path": "week/_work/day-03/variants.json",
07-outputs/acceptance-01/manifest.json:2686:      "path": "week/_work/day-03/variants.json.fp",
07-outputs/acceptance-01/manifest.json:2692:      "path": "week/_work/day-04/critique.json",
07-outputs/acceptance-01/manifest.json:2698:      "path": "week/_work/day-04/critique.json.fp",
07-outputs/acceptance-01/manifest.json:2704:      "path": "week/_work/day-04/draft.json",
07-outputs/acceptance-01/manifest.json:2710:      "path": "week/_work/day-04/draft.json.fp",
07-outputs/acceptance-01/manifest.json:2716:      "path": "week/_work/day-04/hooks.json",
07-outputs/acceptance-01/manifest.json:2722:      "path": "week/_work/day-04/hooks.json.fp",
07-outputs/acceptance-01/manifest.json:2728:      "path": "week/_work/day-04/variants.json",
07-outputs/acceptance-01/manifest.json:2734:      "path": "week/_work/day-04/variants.json.fp",
07-outputs/acceptance-01/manifest.json:2740:      "path": "week/_work/day-05/critique.json",
07-outputs/acceptance-01/manifest.json:2746:      "path": "week/_work/day-05/critique.json.fp",
07-outputs/acceptance-01/manifest.json:2752:      "path": "week/_work/day-05/draft.json",
07-outputs/acceptance-01/manifest.json:2758:      "path": "week/_work/day-05/draft.json.fp",
07-outputs/acceptance-01/manifest.json:2764:      "path": "week/_work/day-05/hooks.json",
07-outputs/acceptance-01/manifest.json:2770:      "path": "week/_work/day-05/hooks.json.fp",
07-outputs/acceptance-01/manifest.json:2776:      "path": "week/_work/day-05/variants.json",
07-outputs/acceptance-01/manifest.json:2782:      "path": "week/_work/day-05/variants.json.fp",
07-outputs/acceptance-01/manifest.json:2788:      "path": "week/_work/day-06/critique.json",
07-outputs/acceptance-01/manifest.json:2794:      "path": "week/_work/day-06/critique.json.fp",
07-outputs/acceptance-01/manifest.json:2800:      "path": "week/_work/day-06/draft.json",
07-outputs/acceptance-01/manifest.json:2806:      "path": "week/_work/day-06/draft.json.fp",
07-outputs/acceptance-01/manifest.json:2812:      "path": "week/_work/day-06/hooks.json",
07-outputs/acceptance-01/manifest.json:2818:      "path": "week/_work/day-06/hooks.json.fp",
07-outputs/acceptance-01/manifest.json:2824:      "path": "week/_work/day-06/variants.json",
07-outputs/acceptance-01/manifest.json:2830:      "path": "week/_work/day-06/variants.json.fp",
07-outputs/acceptance-01/manifest.json:2836:      "path": "week/_work/day-07/critique.json",
07-outputs/acceptance-01/manifest.json:2842:      "path": "week/_work/day-07/critique.json.fp",
07-outputs/acceptance-01/manifest.json:2848:      "path": "week/_work/day-07/draft.json",
07-outputs/acceptance-01/manifest.json:2854:      "path": "week/_work/day-07/draft.json.fp",
07-outputs/acceptance-01/manifest.json:2860:      "path": "week/_work/day-07/hooks.json",
07-outputs/acceptance-01/manifest.json:2866:      "path": "week/_work/day-07/hooks.json.fp",
07-outputs/acceptance-01/manifest.json:2872:      "path": "week/_work/day-07/variants.json",
07-outputs/acceptance-01/manifest.json:2878:      "path": "week/_work/day-07/variants.json.fp",
07-outputs/acceptance-01/manifest.json:2884:      "path": "week/_work/day-08/critique.json.fp",
07-outputs/acceptance-01/manifest.json:2890:      "path": "week/_work/day-08/draft.json",
07-outputs/acceptance-01/manifest.json:2896:      "path": "week/_work/day-08/draft.json.fp",
07-outputs/acceptance-01/manifest.json:2902:      "path": "week/_work/day-08/hooks.json",
07-outputs/acceptance-01/manifest.json:2908:      "path": "week/_work/day-08/hooks.json.fp",
07-outputs/acceptance-01/manifest.json:2914:      "path": "week/_work/day-08/variants-r2.json",
07-outputs/acceptance-01/manifest.json:2920:      "path": "week/_work/day-08/variants-r2.json.fp",
07-outputs/acceptance-01/manifest.json:2926:      "path": "week/_work/day-08/variants.json",
07-outputs/acceptance-01/manifest.json:2932:      "path": "week/_work/day-08/variants.json.fp",
07-outputs/acceptance-01/manifest.json:2938:      "path": "week/day-01/critique.json",
07-outputs/acceptance-01/manifest.json:2944:      "path": "week/day-01/hooks.json",
07-outputs/acceptance-01/manifest.json:2950:      "path": "week/day-02/critique.json",
07-outputs/acceptance-01/manifest.json:2956:      "path": "week/day-02/hooks.json",
07-outputs/acceptance-01/manifest.json:2962:      "path": "week/day-03/critique.json",
07-outputs/acceptance-01/manifest.json:2968:      "path": "week/day-03/hooks.json",
07-outputs/acceptance-01/manifest.json:2974:      "path": "week/day-04/critique.json",
07-outputs/acceptance-01/manifest.json:2980:      "path": "week/day-04/hooks.json",
07-outputs/acceptance-01/manifest.json:2986:      "path": "week/day-05/critique.json",
07-outputs/acceptance-01/manifest.json:2992:      "path": "week/day-05/hooks.json",
07-outputs/acceptance-01/manifest.json:2998:      "path": "week/day-06/critique.json",
07-outputs/acceptance-01/manifest.json:3004:      "path": "week/day-06/hooks.json",
07-outputs/acceptance-01/manifest.json:3010:      "path": "week/day-07/critique.json",
07-outputs/acceptance-01/manifest.json:3016:      "path": "week/day-07/hooks.json",
07-outputs/acceptance-01/manifest.json:3022:      "path": "week/day-08/critique.json",
07-outputs/acceptance-01/manifest.json:3028:      "path": "week/day-08/hooks.json",
07-outputs/acceptance-01/manifest.json:3032:  "note": "paths are relative to the folder holding review.html; ../../ reaches the repo root evidence",

 succeeded in 106ms:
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

 succeeded in 125ms:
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
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'import subprocess, re, json, hashlib, os, fnmatch
from pathlib import Path
from unittest.mock import patch
reader = '\\''/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py'\\''
masked = subprocess.check_output(['\\''python3'\\'', reader, '\\''08-audit/checks/HG5.py'\\''], text=True)
source = '\\''\\n'\\''.join(re.sub(r'\\''"'^'"\\s*\\d+  '\\'', '\\'''\\'', ln) for ln in masked.splitlines())
assert '\\''[masked:'\\'' not in source
hg5 = {}
exec(compile(source, '\\''08-audit/checks/HG5.py'\\'', '\\''exec'\\''), hg5)
root = Path('\\''/tmp/hg5-code-review-in-memory/engine'\\'')
base = root / hg5['\\''O'\\'']
files = {}
manual_dirs = set()
def write(path, content):
 p = path if isinstance(path, Path) else root / path
 files[p] = content if isinstance(content, str) else json.dumps(content)
 return p
def all_nodes():
 return set(files) | manual_dirs | {d for f in files for d in f.parents}
def globbed(p, pattern, recursive=False):
 nodes = all_nodes()
 return iter(sorted(n for n in nodes if n "'!= p and n.is_relative_to(p) and
  (recursive or n.parent == p) and
  (pattern == '"'\\''*'\\'' or (n.match(pattern) if recursive else fnmatch.fnmatch(n.relative_to(p).as_posix(), pattern)))))
class Context:
 def __init__(self):
  self.root, self.O = root, base
 def path(self, p):
  p = Path(p)
  return p if p.is_absolute() else self.root / p
 def rel(self, p):
  return Path(p).resolve().relative_to(self.root).as_posix()
 def json(self, p, default=None):
  p = self.path(p)
  if p not in files: return default
  try: return json.loads(files[p])
  except ValueError: return default
 def text(self, p, default='\\'''\\''):
  return files.get(self.path(p), default)
 def sha(self, p):
  val = files.get(self.path(p))
  return hashlib.sha256(val.encode()).hexdigest() if val is not None else None
 def all_of(self, parts):
  return {'\\''passed'\\'': bool(parts) and all(ok for _,ok,_ in parts), '\\''parts'\\'': parts}
rights = {'\\''inputs'\\'':['\\''Owner recording'\\''], '\\''source'\\'':'\\''Owner recording'\\'', '\\''licence'\\'':'\\''Owner permission'\\'',
 '\\''scope'\\'':'\\''Internal review only. Not for posting.'\\'', '\\''ai_disclosure'\\'':'\\''No generated media'\\'', '\\''internal_rehearsal'\\'':True}
def setup():
 files.clear()
 manual_dirs.clear()
 for v in ('\\''v1'\\'','\\''v2'\\''):
  d = base / '\\''day01'\\'' / v
  write(d / '\\''final.mp4'\\'', '\\''video'\\'')
  write(d / '\\''post-checklist.md'\\'', '\\''Rights: owner recording'\\'')
  write(d / '\\''manifest.json'\\'', {'\\''rights'\\'':rights, '\\''postable'\\'':False})
  write(d / '\\''rights.json'\\'', rights)
def outcome(label):
 result = hg5['\\''run'\\''](Context())
 print(label, json.dumps({'\\''passed'\\'':result['\\''passed'\\''], '\\''failed_parts'\\'':[n for n,ok,_ in result['\\''parts'\\''] if not ok]}))
def test_cases():
 setup()
 outcome('\\''baseline'\\'')
 write(base / '\\''calendar.html'\\'', '\\''<html>Deliverable page</html>'\\'')
 m = {'\\''rights'\\'':rights, '\\''postable'\\'':False, '\\''final'\\'':'\\''../../calendar.html'\\'', '\\''outputs'\\'':[{'\\''path'\\'':'\\''../../calendar.html'\\''}]}
 write(base / '\\''day01/v2/manifest.json'\\'', m)
 outcome('\\''declared_html_output_without_rights'\\'')
 setup()
 write(base / '\\''feed.jsonl'\\'', '\\''{\"caption\":\"Deliverable caption\"}\\n'\\'')
 m = {'\\''rights'\\'':rights, '\\''postable'\\'':False, '\\''final'\\'':'\\''../../feed.jsonl'\\'', '\\''outputs'\\'':[{'\\''path'\\'':'\\''../../feed.jsonl'\\''}]}
 write(base / '\\''day01/v2/manifest.json'\\'', m)
 outcome('\\''declared_jsonl_output_without_rights'\\'')
 setup()
 altered = dict(rights, scope='\\''Internal review only. Not for posting. Superseded captions retained for comparison.'\\'')
 write(base / '\\''day01/v2/rights.json'\\'', altered)
 outcome('\\''valid_restriction_with_unrelated_superseded_caption'\\'')
 setup()
 altered = dict(rights, scope='\\''Internal review only. Not for posting. Go live on Instagram.'\\'')
 write(base / '\\''day01/v2/rights.json'\\'', altered)
 outcome('\\''rehearsal_with_go_live_permission'\\'')
 setup()
 write(base / '\\''day01/seeded/clip.mp4'\\'', '\\''video'\\'')
 write(base / '\\''day01/seeded-tests.json'\\'', {'\\''schema'\\'':'\\''seeded-tests-v1'\\'','\\''day'\\'':1,'\\''pack'\\'':'\\''v2'\\'','\\''ran_at'\\'':'\\''test'\\'','\\''tests'\\'':[{'\\''evidence'\\'':['\\''seeded/clip.mp4'\\'']}],'\\''all_caught'\\'':True})
 m = {'\\''rights'\\'':rights,'\\''postable'\\'':False,'\\''outputs'\\'':[{'\\''path'\\'':'\\''../seeded'\\''}]}
 write(base / '\\''day01/v2/manifest.json'\\'',m)
 outcome('\\''exported_evidence_directory_without_rights'\\'')
with patch.object(Path, '\\''is_file'\\'', lambda p:p in files), \\
 patch.object(Path, '\\''is_dir'\\'', lambda p:p in all_nodes() and p not in files), \\
 patch.object(Path, '\\''is_symlink'\\'', lambda p:False), \\
 patch.object(Path, '\\''exists'\\'', lambda p:p in all_nodes()), \\
 patch.object(Path, '\\''resolve'\\'', lambda p,strict=False:Path(os.path.normpath(str(p)))), \\
 patch.object(Path, '\\''rglob'\\'', lambda p,pattern:globbed(p,pattern,True)), \\
 patch.object(Path, '\\''glob'\\'', lambda p,pattern:globbed(p,pattern,False)):
 test_cases()
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 207ms:
baseline {"passed": true, "failed_parts": []}
declared_html_output_without_rights {"passed": true, "failed_parts": []}
declared_jsonl_output_without_rights {"passed": true, "failed_parts": []}
valid_restriction_with_unrelated_superseded_caption {"passed": false, "failed_parts": ["every rehearsal rights.json says it is not for posting, and its manifest agrees (postable false)"]}
rehearsal_with_go_live_permission {"passed": true, "failed_parts": []}
exported_evidence_directory_without_rights {"passed": true, "failed_parts": []}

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
/bin/zsh -lc 'ls 03-pipelines/_lib' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'calendar|review|internal|seeded|scope|revok|jsonl|rights|HG5' 08-audit/findings.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'manifest|outputs|is_file|is_dir|tree' 03-pipelines/_lib/manifest.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 47ms:
__init__.py
__pycache__
assets.py
atomic.py
budget.py
builtin_cli.py
data.py
db.py
envsafe.py
footage.py
hashing.py
manifest.py
models.py
paths.py
runlog.py
schema.py
secrets_scan.py
tests
versions.py

 succeeded in 345ms:
03-pipelines/_lib/manifest.py:1:"""manifest.json per run (SPEC 3.5) and the rights line (SPEC 2.3).
03-pipelines/_lib/manifest.py:3:A manifest lists every input and output with SHA-256. `verify()` re-hashes every listed file: one
03-pipelines/_lib/manifest.py:4:changed byte fails it, and so does an edit to the manifest itself (`content_digest`).
03-pipelines/_lib/manifest.py:6:Paths inside a manifest are relative to the manifest's folder, or an `asset_id` that resolves through
03-pipelines/_lib/manifest.py:25:MANIFEST_NAME = "manifest.json"
03-pipelines/_lib/manifest.py:80:    if not p.is_file():
03-pipelines/_lib/manifest.py:106:    _outputs: list = field(default_factory=list)
03-pipelines/_lib/manifest.py:117:        self._outputs.append(_file_entry(self.run_dir, path, role))
03-pipelines/_lib/manifest.py:139:            raise ManifestError("a manifest needs a rights block (inputs, source, licence, scope, ai_disclosure)")
03-pipelines/_lib/manifest.py:153:            "outputs": self._outputs,
03-pipelines/_lib/manifest.py:161:            raise ManifestError(f"`extra` must not overwrite manifest fields: {clash}")
03-pipelines/_lib/manifest.py:168:                raise ManifestError(f"banned model id in manifest: {b}")
03-pipelines/_lib/manifest.py:177:            raise ManifestError("refusing to write a manifest that holds secret-like text: "
03-pipelines/_lib/manifest.py:192:def verify(manifest_path: str | Path, *, asset_index: dict | None = None) -> VerifyReport:
03-pipelines/_lib/manifest.py:193:    """Re-hash every file a manifest lists. Fails on a changed byte, a missing file or an edited manifest."""
03-pipelines/_lib/manifest.py:194:    mp = Path(manifest_path)
03-pipelines/_lib/manifest.py:200:        problems.append({"kind": "manifest", "problem": "content_digest missing"})
03-pipelines/_lib/manifest.py:202:        problems.append({"kind": "manifest", "problem": "manifest was edited after it was written"})
03-pipelines/_lib/manifest.py:203:    for key in ("run_id", "pipeline", "inputs", "outputs", "models", "prompt_versions", "tools",
03-pipelines/_lib/manifest.py:206:            problems.append({"kind": "manifest", "problem": f"missing key {key!r}"})
03-pipelines/_lib/manifest.py:212:    for section in ("inputs", "outputs"):
03-pipelines/_lib/manifest.py:228:                if target is None or not target.is_file():
03-pipelines/_lib/manifest.py:235:            if not p.is_file():

 succeeded in 615ms:
08-audit/findings.jsonl:1:{"complete":true,"exit":0,"final_answer":true,"id":"P01-sol","kind":"review","model_ok":true,"package":"P01","read_only":true,"source_bound":false,"source_reason":"no confirmation record","transcript":"08-audit/reviews/P01-sol.md","transcript_sha256":"cc2883fb0346b1938d40d436845402d741dd42abe7282df5256d6946eb13742a"}
08-audit/findings.jsonl:2:{"fix":"Per-backend flag allow-list (`check_extra_args`): `-c`, `--config`, `--profile`, `--base-url`, `=` forms, positionals, `--sandbox` values other than read-only all refused. `envsafe.clean_env` strips HTTP(S)/ALL/SOCKS proxy variables unless they target an allow-listed host. New `codex_endpoint_proble","id":"P01-B1","package":"P01","severity":"BLOCK","source":"08-audit/reviews/P01-fixes.md",
08-audit/findings.jsonl:3:{"fix":"`Backend.metered`. `call_model` for DeepSeek needs `spend_usd` and calls `budget.record` (cap check plus `approved_ref`, since the no-approval limit is $0) before the child starts; any refusal raises `ModelPolicyError` and nothing runs. `record_external_call` does the same for `api.deepseek.com`.","id":"P01-B2","package":"P01","severity":"BLOCK","source":"08-audit/reviews/P01-fixes.md","st
08-audit/findings.jsonl:4:{"fix":"New `_lib/envsafe.py` holds the host lists and `clean_env`/`tool_env`. `versions._run` and all 4 `subprocess.run` calls in `doctor/checks.py` use `tool_env()`.","id":"P01-B3","package":"P01","severity":"BLOCK","source":"08-audit/reviews/P01-fixes.md","status":"fixed","title":"versions.py:72 probes (and doctor ffmpeg/hyperframes) inherit `ANTHROPIC_API_KEY`","verdict":"REAL"}
08-audit/findings.jsonl:5:{"fix":"New `secrets_scan.redact` (known key patterns, quoted and unquoted `key=`/`[masked:26] Bearer`, card numbers, literal secret env values, every echoed prompt line). `call_model`, `record_external_call` and `runlog` (`_safe_err`, second layer) redact before any row is written. Tail capp","id":"P01-B4","package":"P01","severity":"BLOCK","source":"08-audit/reviews/P01-fixes.md","status":"fixed
08-audit/findings.jsonl:6:{"fix":"A missing, unresolved or unreadable asset file is now a problem; bytes are always re-hashed.","id":"P01-B5","package":"P01","severity":"BLOCK","source":"08-audit/reviews/P01-fixes.md","status":"fixed","title":"manifest.py:219 asset verify passes with a missing file or no `resolved_path`","verdict":"REAL"}
08-audit/findings.jsonl:7:{"fix":"`new_id` namespaces key-derived ids by table and store; the SQLite primary key is `(id, rehearsal)`.","id":"P01-B6","package":"P01","severity":"BLOCK","source":"08-audit/reviews/P01-fixes.md","status":"fixed","title":"db.py:31 same idempotency key live and rehearsal gives one id; rebuild fails UNIQUE","verdict":"REAL"}
08-audit/findings.jsonl:8:{"fix":"The `supersedes` subquery is limited to `rehearsal = 0`.","id":"P01-B7","package":"P01","severity":"BLOCK","source":"08-audit/reviews/P01-fixes.md","status":"fixed","title":"db.py:38 rehearsal correction hides its live predecessor in `live_*` views","verdict":"REAL"}
08-audit/findings.jsonl:9:{"fix":"`verify_audit_chain` reads raw bytes and fails on: unterminated tail, blank or non-JSON line, non-object, schema-invalid row, wrong store placement, null or non-string hash, duplicate id, broken prev_hash or hash.","id":"P01-B8","package":"P01","severity":"BLOCK","source":"08-audit/reviews/P01-fixes.md","status":"fixed","title":"data.py:299 audit chain verify drops invalid records, reports
08-audit/findings.jsonl:10:{"fix":"`record` takes the writer lock, looks up the idempotency key first (retry at the cap returns the first row), then checks caps and appends, all in one lock.","id":"P01-W1","package":"P01","severity":"WARN","source":"08-audit/reviews/P01-fixes.md","status":"fixed","title":"budget.py:113 cap check outside the lock; dedup after cap check","verdict":"REAL"}
08-audit/findings.jsonl:11:{"fix":"New `spend.package` field (schema and `data/schema.json` regenerated). Usage comes from `budget.package_credits(package)` in the ledger; credit spend without a package id is refused. `package_credits_used` parameter removed. Rehearsal spend rows now count in `totals()` too (a rehearsal render spends","id":"P01-W2","package":"P01","severity":"WARN","source":"08-audit/reviews/P01-fixes.md","
08-audit/findings.jsonl:12:{"fix":"`correct` runs under the writer lock, looks up the predecessor in its own store, raises `StaleCorrection` when it is already superseded, and honours a repeated idempotency key. New `Store.find_idem`, `get(..., rehearsal=)`.","id":"P01-W3","package":"P01","severity":"WARN","source":"08-audit/reviews/P01-fixes.md","status":"fixed","title":"data.py:276 `correct()` not locked, stale target acc
08-audit/findings.jsonl:13:{"fix":"`append` routes by `rehearsal` argument OR payload flag; a payload `false` with a rehearsal call is rejected. Readers, `scan`, `repair` and the audit verify reject a flagged row in the live file and an unflagged row in the rehearsal folder.","id":"P01-W4","package":"P01","severity":"WARN","source":"08-audit/reviews/P01-fixes.md","status":"fixed","title":"data.py:240 payload `rehearsal: tru
08-audit/findings.jsonl:14:{"fix":"`extra` keys that collide with any manifest field (or `content_digest`) raise `ManifestError`; the final document is scanned for banned model ids (covers `models`, Higgsfield jobs and `extra`).","id":"P01-W5","package":"P01","severity":"WARN","source":"08-audit/reviews/P01-fixes.md","status":"fixed","title":"manifest.py:163 `extra` overwrites validated fields","verdict":"REAL"}
08-audit/findings.jsonl:15:{"fix":"Card pattern ignores digits glued to a `.` or a longer number. `assigned_secret` skips dotted lowercase design-token names. Real secrets and cards still hit. Hit sources were `06-templates/motion/_reports/rebrand-test.json` and the Sol log (other packages' files, untouched).","id":"P01-W6","package":"P01","severity":"WARN","source":"08-audit/reviews/P01-fixes.md","status":"fixed","title":"
08-audit/findings.jsonl:16:{"complete":true,"exit":0,"final_answer":true,"id":"P02-sol","kind":"review","model_ok":true,"package":"P02","read_only":true,"source_bound":false,"source_reason":"no confirmation record","transcript":"08-audit/reviews/P02-sol.md","transcript_sha256":"f4ab4e07b7307b986134130ffa55644b4f99495ebde183f6239a2d0aff2d47e0"}
08-audit/findings.jsonl:17:{"fix":"`core._evaluate` checks recorded decision is `approve`, expiry present and inside the window, and audit verb and expiry match. `ledger.cross_check` names verb mismatch, missing expiry and root-status mismatch. Live verifier requires the reply text `approve <short>`.","id":"P02-B1","package":"P02","severity":"BLOCK","source":"08-audit/reviews/P02-fixes.md","status":"fixed","title":"B-1 core
08-audit/findings.jsonl:18:{"fix":"On the live store `authorize` ignores injected people and verifier and always runs the live check when consuming. Rehearsal may still inject.","id":"P02-B2","package":"P02","severity":"BLOCK","source":"08-audit/reviews/P02-fixes.md","status":"fixed","title":"B-2 core.py:109 consume skips live check","verdict":"Real"}
08-audit/findings.jsonl:19:{"fix":"`authorize` runs `verify_audit_chain` and `cross_check` first and refuses on any problem.","id":"P02-B3","package":"P02","severity":"BLOCK","source":"08-audit/reviews/P02-fixes.md","status":"fixed","title":"B-3 core.py:125 execution skips chain and cross-check","verdict":"Real"}
08-audit/findings.jsonl:20:{"fix":"`verify_slack_evidence` scans later human replies in the thread for `revoke` or `reject` of this digest and refuses. Bot-authored text and other digests do not count.","id":"P02-B4","package":"P02","severity":"BLOCK","source":"08-audit/reviews/P02-fixes.md","status":"fixed","title":"B-4 carriers.py:66 later revoke or reject ignored","verdict":"Real"}
08-audit/findings.jsonl:21:{"fix":"`require_approval` removed. `_receipt_ok` binds action, envelope digest, destination, gate, target and registration to the consumed approval.","id":"P02-B5","package":"P02","severity":"BLOCK","source":"08-audit/reviews/P02-fixes.md","status":"fixed","title":"B-5 sinks.py:96 bypass and no binding","verdict":"Real"}
08-audit/findings.jsonl:22:{"fix":"Envsafe widened (see note). The skip is now a hard `assertEqual`; plus `F06` runs the same check and the full scan.","id":"P02-B6","package":"P02","severity":"BLOCK","source":"08-audit/reviews/P02-fixes.md","status":"fixed","title":"B-6 test_b1:154 skip hides failure","verdict":"Real"}
08-audit/findings.jsonl:23:{"fix":"`carriers.child_env()` is an allow-list. Used by the Slack helper, the card poster (`cli.py`) and `carrier_probe.py`.","id":"P02-B7","package":"P02","severity":"BLOCK","source":"08-audit/reviews/P02-fixes.md","status":"fixed","title":"B-7 carriers.py:29 children inherit parent env","verdict":"Real"}
08-audit/findings.jsonl:24:{"fix":"Live spend goes through the live verifier path in `authorize`; the CLI no longer needs an injected one.","id":"P02-B8","package":"P02","severity":"BLOCK","source":"08-audit/reviews/P02-fixes.md","status":"fixed","title":"B-8 cli.py:162 spend CLI has no verifier","verdict":"Real"}
08-audit/findings.jsonl:25:{"fix":"A replayed reject or revoke returns `replayed: True` with no side effect. An approve older than a recorded reject or revoke is refused.","id":"P02-W1","package":"P02","severity":"WARN","source":"08-audit/reviews/P02-fixes.md","status":"fixed","title":"W-1 ledger.py:269 replayed revoke or reject","verdict":"Real"}
08-audit/findings.jsonl:26:{"fix":"`job_id` reconciliation: a duplicate returns the existing row with no sink write or receipt; a different amount is refused.","id":"P02-W2","package":"P02","severity":"WARN","source":"08-audit/reviews/P02-fixes.md","status":"fixed","title":"W-2 spend.py:71 retry adds sink write","verdict":"Real"}
08-audit/findings.jsonl:27:{"fix":"Copy to staging, hash-verify staged bytes, atomic `os.rename`; a failure removes staging. Folder name `<digest12>-<approval_id>`.","id":"P02-W3","package":"P02","severity":"WARN","source":"08-audit/reviews/P02-fixes.md","status":"fixed","title":"W-3 sinks.py:103 copy hashes not checked","verdict":"Real"}
08-audit/findings.jsonl:28:{"fix":"The clock is read again after the live check; expiry and window are rechecked before consume.","id":"P02-W4","package":"P02","severity":"WARN","source":"08-audit/reviews/P02-fixes.md","status":"fixed","title":"W-4 core.py:111 stale clock","verdict":"Real"}
08-audit/findings.jsonl:29:{"fix":"`card_text` lists every payload key and every recipient.","id":"P02-W5","package":"P02","severity":"WARN","source":"08-audit/reviews/P02-fixes.md","status":"fixed","title":"W-5 envelope.py:165 card hides values","verdict":"Real"}
08-audit/findings.jsonl:30:{"fix":"`_scannable` includes `.env*`, `*.env` and extensionless shebang files.","id":"P02-W6","package":"P02","severity":"WARN","source":"08-audit/reviews/P02-fixes.md","status":"fixed","title":"W-6 scan.py:107 skips bin/engine and .env variants","verdict":"Real"}
08-audit/findings.jsonl:31:{"fix":"`utc()` keeps microseconds when non-zero. Whole seconds keep the old form, so existing digests do not change.","id":"P02-W7","package":"P02","severity":"WARN","source":"08-audit/reviews/P02-fixes.md","status":"fixed","title":"W-7 envelope.py:44 fractional seconds dropped","verdict":"Real"}
08-audit/findings.jsonl:32:{"fix":"The test now appends the forged row to the approvals file, adds a positive control (the other digest is unapproved first) and runs `authorize` with consume and `run_action --execute`. The store's id check ignores the duplicate row, so the refusal comes from \"no person has approved\".","id":"P02-W8","package":"P02","severity":"WARN","source":"08-audit/reviews/P02-fixes.md","status":"fixed"
08-audit/findings.jsonl:33:{"fix":"The refusal writes an audit row with the reason.","id":"P02-W9","package":"P02","severity":"WARN","source":"08-audit/reviews/P02-fixes.md","status":"fixed","title":"W-9 core.py:116 unhashable envelope unaudited","verdict":"Real"}
08-audit/findings.jsonl:34:{"complete":true,"exit":0,"final_answer":true,"id":"P03-sol","kind":"review","model_ok":true,"package":"P03","read_only":true,"source_bound":false,"source_reason":"no confirmation record","transcript":"08-audit/reviews/P03-sol.md","transcript_sha256":"ec9d5619f3c8e2cc46ad218a1183acb33e24ca1268684bbd7795aea6c396cd4a"}
08-audit/findings.jsonl:35:{"fix":"`LOCKDOWN = --tools \"\" --strict-mcp-config --disable-slash-commands` added to every Claude call through `locked_runner`.","id":"P03-B1","package":"P03","severity":"BLOCK","source":"08-audit/reviews/P03-fixes.md","status":"fixed","title":"Claude gets remote text with tools on (`intel/judge.py:88`)","verdict":"REAL"}
08-audit/findings.jsonl:36:{"fix":"`--by` and `--ref` removed (argparse now refuses them). New `intel/approval.py`: `watchlist request` posts a card with a 12-hex digest of the sorted (handle, channel_id) pairs to #agent-inbox; only a person's Slack thread reply `approve <digest>` counts (`gate.identity.classify` plus `people.json` a","id":"P03-B2","package":"P03","severity":"BLOCK","source":"08-audit/reviews/P03-fixes.md",
08-audit/findings.jsonl:37:{"fix":"`collapse_syndication` rewritten: compare only processed representatives, resolve roots transitively.","id":"P03-B3","package":"P03","severity":"BLOCK","source":"08-audit/reviews/P03-fixes.md","status":"fixed","title":"Syndication with equal timestamps gave roots B,C,D,D (`rules.py:201`)","verdict":"REAL"}
08-audit/findings.jsonl:38:{"fix":"`pick_aeo` returns validated picks only; no fill; each pick has `validated: true`. Pool widened: two search feeds (Google Search Central blog, blog.google Search) with a 45-day window. Render, card and digest.json state the shortfall.","id":"P03-B4","package":"P03","severity":"BLOCK","source":"08-audit/reviews/P03-fixes.md","status":"fixed","title":"Rejected AEO candidates fill empty slots
08-audit/findings.jsonl:39:{"fix":"Approval path is real now (B2). I did not approve anything. Hooks: transcripts were retried this run: `ip_blocked` 3, `skipped_after_block` 56, so no spoken openers. No hook was invented.","id":"P03-B5","package":"P03","severity":"BLOCK","source":"08-audit/reviews/P03-fixes.md","status":"tracked","title":"C1 incomplete: 20 proposed creators, 81 of 100 hooks","tracked_by":["C1"],"verdict":"
08-audit/findings.jsonl:40:{"fix":"Content fixes applied: no padded AEO items, short idea entries, shortfall note, honest opener labels, measured baselines. The panel was not re-run: `engine judge asset --type digest` refuses (\"digest has only 0 active family(ies)\"; `judge status` shows digest calibration not eligible), which is P10 ","id":"P03-B6","package":"P03","severity":"BLOCK","source":"08-audit/reviews/P03-fixes.md
08-audit/findings.jsonl:41:{"fix":"Keyword rows store `prior_21d`, `prior_weekly_avg` and a `smoothing` note; `rising_ratio` takes the exact fractional average; render and compose print the measured counts (\"13 stories this week against 13 in the 3 weeks before, a weekly average of 4.3\").","id":"P03-W1","package":"P03","severity":"WARN","source":"08-audit/reviews/P03-fixes.md","status":"fixed","title":"Displayed averages 
08-audit/findings.jsonl:42:{"fix":"`_upsert`: a changed measurement writes a superseding row via `store.correct` (key `base@hash`); an unchanged one writes nothing; legacy keys match. Observations export the persisted row.","id":"P03-W2","package":"P03","severity":"WARN","source":"08-audit/reviews/P03-fixes.md","status":"fixed","title":"Weekly keyword keys froze rows while observations changed (`runner.py:514`)","verdict":"
08-audit/findings.jsonl:43:{"fix":"`choose.latest_snapshots` (newest per `post_url`, 30-day window by `posted_at`); `stats` separates snapshots from distinct posts; `intel stats` adds `outliers.snapshots`.","id":"P03-W3","package":"P03","severity":"WARN","source":"08-audit/reviews/P03-fixes.md","status":"fixed","title":"Digest read duplicate daily outlier snapshots (`build.py:84`)","verdict":"REAL"}
08-audit/findings.jsonl:44:{"fix":"`idea_gate_problem` requires all three gates as full distributions; `idea_blocked` returns \"unresolved\"; `make_ideas` labels them held out, not counted.","id":"P03-W4","package":"P03","severity":"WARN","source":"08-audit/reviews/P03-fixes.md","status":"fixed","title":"Missing Jev gate answers pass (`judge.py:211`)","verdict":"REAL"}
08-audit/findings.jsonl:45:{"fix":"`ideas.json` is `{binding, ideas, rejects}`; binding = week, evidence sha, pillars sha, policy sha. A mismatch regenerates; reused ideas are revalidated and re-ranked.","id":"P03-W5","package":"P03","severity":"WARN","source":"08-audit/reviews/P03-fixes.md","status":"fixed","title":"`--reuse-ideas` accepts any cache (`build.py:153`)","verdict":"REAL"}
08-audit/findings.jsonl:46:{"fix":"`pick_outliers` keeps `opener_kind`; the label is \"Spoken opener\" only for `spoken-opener`, else \"From the description\".","id":"P03-W6","package":"P03","severity":"WARN","source":"08-audit/reviews/P03-fixes.md","status":"fixed","title":"Any second hook labelled \"Spoken opener\" (`choose.py:75`)","verdict":"REAL"}
08-audit/findings.jsonl:47:{"fix":"`judge/core.py` `redact_text` now keeps each subject name as a stable plain-word alias (the same name always gets the same alias) and never edits inside a URL; maker attribution is still redacted.","id":"P03-W7","package":"P03","severity":"WARN","source":"08-audit/reviews/P03-fixes.md","status":"fixed","title":"P10 blind-pack redaction makes `[tool]` leads (`judge/core.py:106`)","verdict":
08-audit/findings.jsonl:48:{"fix":"`sources.resolve_channel_id` at intake (`inbox.route(..., fetch=)` stores `data.channel_id` and name; says so when it cannot). `runner.run` scans store creators not in `watchlist.json` (active, or proposed with `--include-proposed`) and notes those without an id.","id":"P03-W8","package":"P03","severity":"WARN","source":"08-audit/reviews/P03-fixes.md","status":"fixed","title":"Inbox creato
08-audit/findings.jsonl:49:{"fix":"Worker and `sources.fetch_transcripts` return `{text, status}` per video (ip_blocked, captions_disabled, ...), stop after 3 blocks. Run writes `transcripts.json` and `notebooklm-handoff.json` (held or blocked, loaded 0: transcript text is never auto-loaded because of rights).","id":"P03-W9","package":"P03","severity":"WARN","source":"08-audit/reviews/P03-fixes.md","status":"fixed","title":
08-audit/findings.jsonl:50:{"fix":"Intel manifest inputs: `inputs/watchlist.json`, `seeds.json`, `creators-scanned.json` (with approver and digest per creator), `source-captures.json` (url, status, bytes, sha256). Digest manifest inputs: `inputs/selection.json` plus the intel observations, manifest and rights.","id":"P03-W10","package":"P03","severity":"WARN","source":"08-audit/reviews/P03-fixes.md","status":"fixed","title"
08-audit/findings.jsonl:51:{"fix":"`QUOTE_WORD_LIMIT = 24` and `cap_words` applied in `hook_candidates`.","id":"P03-W11","package":"P03","severity":"WARN","source":"08-audit/reviews/P03-fixes.md","status":"fixed","title":"Hooks limited by characters, up to 45 words (`runner.py:128`)","verdict":"REAL"}
08-audit/findings.jsonl:52:{"fix":"`links/PIPELINE.md` names P03 as owner and the CLI exit-code tests. `01-plan/WORKLIST.json` is not mine: recommend adding `03-pipelines/links/` to P03 `files_owned`.","id":"P03-N1","package":"P03","severity":"NIT","source":"08-audit/reviews/P03-fixes.md","status":"fixed","title":"`links/` outside package ownership","verdict":"REAL"}
08-audit/findings.jsonl:53:{"complete":true,"exit":0,"final_answer":true,"id":"P04-sol","kind":"review","model_ok":true,"package":"P04","read_only":true,"source_bound":false,"source_reason":"no confirmation record","transcript":"08-audit/reviews/P04-sol.md","transcript_sha256":"dd46559ad788c6e1398b2aef00f01c7db07204c65730b798e00fe34cd37e1cb1"}
08-audit/findings.jsonl:54:{"fix":"The merge editor may replace a hook if the new line passes `check_hook` (same filters and Jev gates hype, promise, two_viewer, supported). `replace_hook` rewrites every occurrence (script, cuts, on-screen text, caption, endings, shots). A refused replacement is undone with the same function (a test ","id":"P04-B1","package":"P04","severity":"BLOCK","source":"08-audit/reviews/P04-fixes.md",
08-audit/findings.jsonl:55:{"fix":"`rules.json` `meagan_on_camera_days` [1, 66]. `HOUSE_RULES` and the batch sheet say Day 1 and Day 66 of the whole run. New lint S15 refuses Meagan on camera on any other day; `validate_plan` refuses a plan item that puts her in another day.","id":"P04-B2","package":"P04","severity":"BLOCK","source":"08-audit/reviews/P04-fixes.md","status":"fixed","title":"Day 7 films Meagan; batch sheet al
08-audit/findings.jsonl:56:{"fix":"No built-in approval string any more. `deepseek_approval(scope)` asks `gate.spend.gate` for a live person SPEND approval of exactly this vendor, amount, purpose and package; `deepseek_json` refuses without an approval id and caps the batch at the approved amount. Without approval, `run_day` writes t","id":"P04-B3","package":"P04","severity":"BLOCK","source":"08-audit/reviews/P04-fixes.md",
08-audit/findings.jsonl:57:{"fix":"`corpus.outlier_lines` counts only current outlier records (superseded versions and our own generated hooks excluded) and says \"titles and description lines\", not spoken openers, unless the record is a verified spoken opener. E02 rewritten; facts regenerated.","id":"P04-B4","package":"P04","severity":"BLOCK","source":"08-audit/reviews/P04-fixes.md","status":"fixed","title":"E02 counts ev
08-audit/findings.jsonl:58:{"fix":"A blocked or unresolved idea gate sends the plan back once, then stops the week. If no variant survives, one second round runs with the reasons (`hooks.feedback_for`); if that fails the planner's seed gets the same filters and gates, and the day fails if the seed fails. A Jev outage stops the week b","id":"P04-B5","package":"P04","severity":"BLOCK","source":"08-audit/reviews/P04-fixes.md",
08-audit/findings.jsonl:59:{"fix":"Reviewer calls use `REVIEW_SCHEMA` with `salvage=False`: a cut-off or schema-invalid reply is a `LaneError` and is retried. `norm_review` refuses a review with neither findings nor claims_checked. `repair_json` starts at the first `{` or `[`.","id":"P04-B6","package":"P04","severity":"BLOCK","source":"08-audit/reviews/P04-fixes.md","status":"fixed","title":"JSON salvage hides a cut-off `fi
08-audit/findings.jsonl:60:{"fix":"The panel is P10 (`engine judge asset`). The scripts changed, so any earlier panel hash is void. I did not run or fake a panel. C2's panel clause stays blocked until P10 runs it on the final bytes (hashes in `week/scripts.json` and `manifest.json`). Fix loop cluster 2: scripts left frozen on purpose","id":"P04-B7","package":"P04","severity":"BLOCK","source":"08-audit/reviews/P04-fixes.md",
08-audit/findings.jsonl:61:{"fix":"Live work dir `_work`, rehearsal `_work-rehearsal`. Each step stores a `.fp` fingerprint (batch, brand, claims, rules, role prompt hash, the step's own inputs); a changed input runs the step again.","id":"P04-W1","package":"P04","severity":"WARN","source":"08-audit/reviews/P04-fixes.md","status":"fixed","title":"Cache keyed by file name only; live and rehearsal share it (`pipeline.py:90`)"
08-audit/findings.jsonl:62:{"fix":"`check_critique` requires reviewer ids to equal the configured Sol and Carbon models, every finding id decided exactly once, and valid references. The merge is asked again for undecided findings (3 tries) then the day fails. `lint_week` runs S14 and the pipeline's success value includes it.","id":"P04-W2","package":"P04","severity":"WARN","source":"08-audit/reviews/P04-fixes.md","status":"
08-audit/findings.jsonl:63:{"fix":"`week_totals` groups by the Monday of each row's own date and raises `ValueError` on negative, missing or non-finite hours; `check` rejects a wrong `hours_week` label.","id":"P04-W3","package":"P04","severity":"WARN","source":"08-audit/reviews/P04-fixes.md","status":"fixed","title":"Weekly hours trust `hours_week` (`build.py:185`)","verdict":"REAL"}
08-audit/findings.jsonl:64:{"fix":"`lint_week` takes the batch days; it needs each day exactly once, file name = day, date = the real calendar date (S01 parses dates), and the pillar count `min(4, n)`.","id":"P04-W4","package":"P04","severity":"WARN","source":"08-audit/reviews/P04-fixes.md","status":"fixed","title":"Week lint accepts any 8 files; impossible dates pass (`lint.py:519`)","verdict":"REAL"}
08-audit/findings.jsonl:65:{"fix":"The manifest hashes the facts file, rules, claims, brand, role prompts and plan; outputs include every `day-NN.md`, `critique.json`, `hooks.json`, the batch sheet and the index, with model-call run ids.","id":"P04-W5","package":"P04","severity":"WARN","source":"08-audit/reviews/P04-fixes.md","status":"fixed","title":"Manifest has empty inputs and omits hooks and critiques (`pipeline.py:542
08-audit/findings.jsonl:66:{"fix":"`lanes.claude_json` turns `JudgeError` into `LaneError`, so `retry` and the CLI handle it.","id":"P04-W6","package":"P04","severity":"WARN","source":"08-audit/reviews/P04-fixes.md","status":"fixed","title":"Claude JSON failures raise `JudgeError`, which retry skips (`lanes.py:126`)","verdict":"REAL"}
08-audit/findings.jsonl:67:{"fix":"`batch_from(date)` builds Day n to the next Monday into `week-dNN`, uses events no sibling `week*` folder used, and stops at Day 66. Invalid dates return exit 2; `StepError` and `LaneError` return 1. `plan` reads every batch folder.","id":"P04-W7","package":"P04","severity":"WARN","source":"08-audit/reviews/P04-fixes.md","status":"fixed","title":"`--from` refused after Day 8 (`cli.py:79`)"
08-audit/findings.jsonl:68:{"complete":true,"exit":0,"final_answer":true,"id":"P05-sol","kind":"review","model_ok":true,"package":"P05","read_only":true,"source_bound":false,"source_reason":"no confirmation record","transcript":"08-audit/reviews/P05-sol.md","transcript_sha256":"23c888a9337cd869c1ba9d7b881c8706b115aef53e3928bc5563734bee1966e6"}
08-audit/findings.jsonl:69:{"fix":"New `_tools/hg7.py`: `load_policy`, `scan_text`, `scan_texts` (also scans the joined caption text, so a name split over cues is caught, and a punctuation-disguised name), `ocr_gate`. `build.py validate_plan` runs it over hook, every cue, every block var and every default before anything is written. ","id":"P05-B1","package":"P05","severity":"BLOCK","source":"08-audit/reviews/P05-fixes.md",
08-audit/findings.jsonl:70:{"fix":"`build.py synced_html` re-syncs every block from the CURRENT `brand.json` at build time. `mb brand_js` embeds `name` and `product_name` only when `name_approved` is `true`.","id":"P05-B2","package":"P05","severity":"BLOCK","source":"08-audit/reviews/P05-fixes.md","status":"fixed","title":"build.py:105 blocks keep stale approval flags from the last `mb sync`","verdict":"REAL"}
08-audit/findings.jsonl:71:{"fix":"`safe_out`: refuses `/`, home, the repo, `MOTION`, `HERE`, the brand dir, symlinks, and any path inside the repo outside `assets/`; deletes only a directory that holds the `.mb-generated` marker; refuses an unmarked non-empty directory. Plan is validated before the directory is touched. Block names ","id":"P05-B3","package":"P05","severity":"BLOCK","source":"08-audit/reviews/P05-fixes.md",
08-audit/findings.jsonl:72:{"fix":"An agent cannot take a phone screenshot of Instagram and TikTok. Status stays `adopted_pending_phone_confirmation`; the note and `references/safe-zone-evidence.md` say the zone comes from HyperFrames' platform data, not a phone. `mb phone-overlay` still records a real capture when a person supplies ","id":"P05-B4","package":"P05","severity":"BLOCK","source":"08-audit/reviews/P05-fixes.md",
08-audit/findings.jsonl:73:{"fix":"`adopted.content_bands` now stores the stepped intersection: x 120-888 for y 288-840, x 120-780 for y 840-1248. `mb validate` recomputes it from `platform_clear_bands` and fails on drift, and checks that the caption band and day label sit inside it. Block layout is enforced by `hyperframes check` (`","id":"P05-W1","package":"P05","severity":"WARN","source":"08-audit/reviews/P05-fixes.md","
08-audit/findings.jsonl:74:{"fix":"Each repeat gets `{name}-{k}.html`, composition id `mb-{name}-{k}`, slot id `slot-{name}-{k}`, and its own timeline key.","id":"P05-W2","package":"P05","severity":"WARN","source":"08-audit/reviews/P05-fixes.md","status":"fixed","title":"repeated blocks overwrite the same composition file and ids","verdict":"REAL"}
08-audit/findings.jsonl:75:{"fix":"`group_cues` measures with Inter 700 at 64 px (fontTools woff2 to ttf, PIL variable axis 700) in the 660 px box (3% margin) and starts a new chunk with `b:true` before a third line. The block honours the marks. A word wider than the box is rejected.","id":"P05-W3","package":"P05","severity":"WARN","source":"08-audit/reviews/P05-fixes.md","status":"fixed","title":"four words per caption chu
08-audit/findings.jsonl:76:{"fix":"`validate_cues`: finite numbers only, end after start, in order, no overlap, inside a word-caption slot, one word each, exact keys. Bad cues are rejected before any file is written.","id":"P05-W4","package":"P05","severity":"WARN","source":"08-audit/reviews/P05-fixes.md","status":"fixed","title":"caption cue timing not validated","verdict":"REAL"}
08-audit/findings.jsonl:77:{"fix":"`swap-footage` stores `footage/clip-<sha12>.mp4` and records the full sha256 in the plan. `build` refuses footage whose bytes no longer match.","id":"P05-W5","package":"P05","severity":"WARN","source":"08-audit/reviews/P05-fixes.md","status":"fixed","title":"footage swap overwrites the shared `clip.mp4`","verdict":"REAL"}
08-audit/findings.jsonl:78:{"fix":"`swap-footage` reads width, height, fps and duration, rejects non-video and any clip shorter than the plan (`needs 21 s`), normalises to 1080x1920 at 30 fps, and verifies the normalised file before it touches the plan.","id":"P05-W6","package":"P05","severity":"WARN","source":"08-audit/reviews/P05-fixes.md","status":"fixed","title":"ffprobe result unused; short clips pass","verdict":"REAL"
08-audit/findings.jsonl:79:{"fix":"`mb lint_block` resolves every `duration` and `d` (literal or arithmetic) and errors on an unresolvable expression or a computed `ease`, unless the tween is marked `/*long*/` or `constant-motion`. The timeline spine (2.7 s at 5 steps) is marked `/*long*/`.","id":"P05-W7","package":"P05","severity":"WARN","source":"08-audit/reviews/P05-fixes.md","status":"fixed","title":"duration lint reads
08-audit/findings.jsonl:80:{"fix":"`mb rebrand-test` renders a fresh baseline, a changed copy and a control (the baseline again) in one run. A block passes only when the change exceeds the threshold and the control stays under it. It writes inputs, control percentages and stale-frame drift to `_reports/rebrand-test.json`. Two defects","id":"P05-W8","package":"P05","severity":"WARN","source":"08-audit/reviews/P05-fixes.md","
08-audit/findings.jsonl:81:{"fix":"`--proof` is a modifier: it selects `plan.proof.json` and its own out dir and mp4 for `build`, `check`, `render` and `snap`; bare `--proof` renders. It is refused with `swap-footage` and `qc`.","id":"P05-W9","package":"P05","severity":"WARN","source":"08-audit/reviews/P05-fixes.md","status":"fixed","title":"`--proof` silently does nothing with check, render and snap","verdict":"REAL"}
08-audit/findings.jsonl:82:{"fix":"Relabelled everywhere as \"drawn from real check output\". `make_rehearsal_still.py` and `make-rehearsal.py` draw only lines read from `_reports/check-all.txt`; nothing is typed by hand. The \"first try\" and \"real terminal\" claims are removed from the lower-third and screen-frame-zoom defaults (now \"Re","id":"P05-W10","package":"P05","severity":"WARN","source":"08-audit/reviews/P05-fix
08-audit/findings.jsonl:83:{"complete":true,"exit":0,"final_answer":true,"id":"P06-sol","kind":"review","model_ok":true,"package":"P06","read_only":true,"source_bound":false,"source_reason":"no confirmation record","transcript":"08-audit/reviews/P06-sol.md","transcript_sha256":"0a118dbb725ba5c402f9bf3d3ce0dce0a1afa27fb4fed1eb5bc395eba3d86fbf"}
08-audit/findings.jsonl:84:{"fix":"`edl.py` classifies every dropped word. A negation raises `CutError`. A content word needs `--decide TAKE:word:reason`. A filler or repeat is recorded in `edl[\"removed\"][*].words`. New check `truth.removed_words` re-reads every spoken word of the chosen takes (`inputs.json` `picked_takes`) against t","id":"P06-B1","package":"P06","severity":"BLOCK","source":"08-audit/reviews/P06-fixes.md
08-audit/findings.jsonl:85:{"fix":"the pack file is ignored. New `qc/tick.py::verify_tick(final, store, people, rehearsal=)` counts only a gate-ledger approval of the exact final bytes: registered request listing the video sha256, no newer registration for the target, a `slack_thread` card, a current approve row from an allowed perso","id":"P06-B2","package":"P06","severity":"BLOCK","source":"08-audit/reviews/P06-fixes.md",
08-audit/findings.jsonl:86:{"fix":"scan at 2 fps plus a dense 10 fps pass (`DENSE_FPS`) around every mask; masks grow until the dense frames on both edges are clean (`mask_loop`). The seeded secret test asserts mask coverage over the whole planted span and checks the dense frames.","id":"P06-B3","package":"P06","severity":"BLOCK","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`sensitive.py:140` masks cov
08-audit/findings.jsonl:87:{"fix":"the pack no longer has the full original. It has `original-excerpts-360.mp4` (2 s each side of every cut, merged, scanned and masked at full size, then reduced) plus `excerpts.json` (intervals and cuts). `inputs.json` is `cut-inputs-v2`: only the picked takes and a `transcript_ref`; the full transcr","id":"P06-B4","package":"P06","severity":"BLOCK","source":"08-audit/reviews/P06-fixes.md",
08-audit/findings.jsonl:88:{"fix":"`ck.sensitive(red, video_sha=, duration=, tick=)` fails when the scan sha256 differs from the final's, when frame coverage is below the duration-based minimum, when OCR is incomplete or when the Jev frames did not all run.","id":"P06-B5","package":"P06","severity":"BLOCK","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`qc/runner.py:39` QC trusts an existing `redactions.
08-audit/findings.jsonl:89:{"fix":"`day_lock` (`fcntl.flock` on `<day_out_dir>/.lock`, reentrant; clears stale `.staging-v*`). A version builds in `.staging-vN-<pid>` and is renamed into place only when whole; a version is done only when `manifest.json` exists and is never replaced.","id":"P06-B6","package":"P06","severity":"BLOCK","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`run.py:140` no lock on ve
08-audit/findings.jsonl:90:{"fix":"`ctc_align` runs through `cm.sh` (envsafe `tool_env()`). A static test proves every `subprocess` call in `cut/` and `qc/` passes `env=` (`qc/pixels.py` ffmpeg grab now has `env=dict(os.environ)`; it is a uv child that cannot import `_lib`). A sentinel test sets `ANTHROPIC_API_KEY`, `OPENAI_API_KEY` ","id":"P06-B7","package":"P06","severity":"BLOCK","source":"08-audit/reviews/P06-fixes.md",
08-audit/findings.jsonl:91:{"fix":"`rights_for` keeps the source's `postable` and consent. It sets postable only when the licence says consent is recorded and not \"NOT recorded\". A swap without `--consent` stays not postable. Consent text is no longer asserted unconditionally.","id":"P06-B8","package":"P06","severity":"BLOCK","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`run.py:253` every non-rehears
08-audit/findings.jsonl:92:{"fix":"`--pick` must name a take of that line and a complete take (coverage 1.0, no unheard words). `parse_decide` rejects an empty word. A missing word needs a `--decide`.","id":"P06-W1","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`run.py:158` overrides validated only for global existence.","verdict":"CONFIRMED"}
08-audit/findings.jsonl:93:{"fix":"the source sha256 is compared with the base version. A changed source drops picks and restore points and re-transcribes into a sha-keyed cache (`transcript-<sha8>.json`).","id":"P06-W2","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`run.py:152` revision reuses an old transcript after a footage swap.","verdict":"CONFIRMED"}
08-audit/findings.jsonl:94:{"fix":"`BLOCK_PATCHES` patch the built HyperFrames word-caption composition (`compositions/word-caption.html`): a chunk never starts arriving before the last one is gone (`prevEnd`); the arrival is shortened to fit the chunk (`d: ed`) and the exit starts after the arrival (`t0 + ed`). Without that, a 0.28 ","id":"P06-W3","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","
08-audit/findings.jsonl:95:{"fix":"`captions.vtt` is read and compared with the cues; the schedule is checked against the cues; rendered frames are read by OCR (`captions.ocr`) at the middle of each chunk and just after each arrival. Offset is measured against the independent re-transcription and an independent loudness onset check.","id":"P06-W4","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","s
08-audit/findings.jsonl:96:{"fix":"a sample frame with no caption box fails (`safe_zone_check` counts frames with no caption); sampling comes from the schedule so every chunk is sampled. The search runs over the whole caption area.","id":"P06-W5","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`checks.py:252` frames with no detected caption box were discarded.","verdict":
08-audit/findings.jsonl:97:{"fix":"the measurement takes the white and the violet (#847dff) pixels separately, each at its own luminance (5th percentile foreground) against the 95th-percentile background. The scrim in `render.py` (`SCRIM`) was darkened so violet reaches 4.5:1.","id":"P06-W6","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`pixels.py:79` contrast assumed w
08-audit/findings.jsonl:98:{"fix":"see B5. Coverage, OCR and Jev completeness are required.","id":"P06-W7","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`checks.py:399` zero scanned frames can pass.","verdict":"CONFIRMED"}
08-audit/findings.jsonl:99:{"fix":"`ck.rules(...)` gives every rule an evidenced check with evidence in the table. Rule 1 is shown by a static scan of `cut/` and `qc/` for publish paths. Rules 2, 3, 6 scan text and frames. Rule 4 checks no other-business name. Rule 5 checks consent in `rights.json`. Rule 7 is a Jev first-frame judgme","id":"P06-W8","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","
08-audit/findings.jsonl:100:{"fix":"strict match of \"DAY 01\" on a 4x upscaled crop, light and negated, at several times. A loose read only raises a warning item, never a pass.","id":"P06-W9","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`checks.py:307` day-label regex accepted \"DAY 61\".","verdict":"CONFIRMED"}
08-audit/findings.jsonl:101:{"fix":"High profile required; bitrate required and within 8 to 12 Mbps; the proxy is required and 4 MB or less at 480x854; the watermark check reads the four corners of sampled frames (12 corner reads) instead of metadata tags.","id":"P06-W10","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","status":"partial","title":"`checks.py:57` D1 gaps.","verdict":"CONFIRMED (water
08-audit/findings.jsonl:102:{"fix":"`hook.first_frame_content` (pixel spread) and `hook.first_frame` (Jev image judgment, subject probability). Jev down gives a human item, never a pass. The ending check covers the spoken ending and the displayed question and rejects follow requests. During the final run the Jev image reference was re","id":"P06-W11","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md",
08-audit/findings.jsonl:103:{"fix":"the original side is `original-excerpts-360.mp4`, which holds only the 2 s windows; `srcToX` and `xToSrc` map between source time and excerpt time and `replayCut` plays each cut's before and after windows together.","id":"P06-W12","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`review.template.html:273` cut replay played through discard
08-audit/findings.jsonl:104:{"fix":"the acceptance chain now has a real removal. v2 uses L3-t3 (its \"Ah.\" filler is cut). v3 is `restore the word at 00:08`, which restores \"Ah.\" (`change-request-v3.json`: resolved at 8.07 s, src 94.33 s). Restoring a leading filler that is not a cut still reports \"the cut has no removed stretch to res","id":"P06-W13","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes
08-audit/findings.jsonl:105:{"fix":"`shq()` single-quote escaping for the note, the pick and the hook.","id":"P06-W14","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`review.template.html:322` shell command built with double quotes.","verdict":"CONFIRMED"}
08-audit/findings.jsonl:106:{"fix":"`PACK_FILES` must all be listed in `manifest.outputs` with matching hashes; the QC file's structure and its sha binding to the final are validated; the final video may be absent only when `final_absent` is stated (ignored finals).","id":"P06-W15","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`run.py:303` `verify_pack` did not require f
08-audit/findings.jsonl:107:{"fix":"when `manifest.json` exists, `engine qc run` writes `qc-rerun-<time>.json` in the work folder and leaves the pack unchanged.","id":"P06-W16","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`qc/cli.py:17` QC rerun overwrote a finished pack.","verdict":"CONFIRMED"}
08-audit/findings.jsonl:108:{"fix":"ffprobe transfer and primaries are read; HDR (PQ or HLG, bt2020) is refused with capture instructions (zscale is not assumed).","id":"P06-W17","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md","status":"fixed","title":"`ingest.py:47` no HDR handling.","verdict":"CONFIRMED"}
08-audit/findings.jsonl:109:{"fix":"negative cases for container, WER, offset, onset, loudness, peak, caption geometry, contrast, font, repeated take, dead air, hook length, begging ending, VTT, schedule, tick, tamper. The seeded negation test now also runs through the production editing path (`seeded_edl`). The suites now hold 54 QC ","id":"P06-W18","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md",
08-audit/findings.jsonl:110:{"fix":"finals (`07-outputs/**/final-9x16.mp4`, about 26 MB each) are ignored again; the small review proxies (1.7 MB) and excerpts (0.35 MB) stay. A pack without its final verifies as `final_absent` and the final's sha256 stays in `manifest.json` and `qc.json`. `git check-ignore` confirms it; `git ls-files","id":"P06-W19","package":"P06","severity":"WARN","source":"08-audit/reviews/P06-fixes.md",
08-audit/findings.jsonl:111:{"complete":true,"exit":0,"final_answer":true,"id":"P07-sol","kind":"review","model_ok":true,"package":"P07","read_only":true,"source_bound":false,"source_reason":"no confirmation record","transcript":"08-audit/reviews/P07-sol.md","transcript_sha256":"2807f550b1562d90db7172fd8b093d6d59b81b8b6f263679bc52e66b04835817"}
08-audit/findings.jsonl:112:{"fix":"`create` runs without `--wait`; the strict parser (JSON `id` must be one UUID) saves the id to `intent.json` and `create.raw.txt` at once. A per-clip flock (`.broll.lock`) serialises runs. State machine `probed -> reserved -> creating -> created -> checked/registered`. A re-run in `creating` looks t","id":"P07-B1","package":"P07","severity":"BLOCK","source":"08-audit/reviews/P07-fixes.md",
08-audit/findings.jsonl:113:{"fix":"`reserve` books the probed credits through `spend.gate` (`job_id=reserve-<intent_id>`) before `create`. On the id, `bind_ledger` supersedes the reservation with the real row `higgsfield:<job id>` (`store.correct`). Package and weekly caps are checked at reservation, so a refusal happens before any j","id":"P07-B2","package":"P07","severity":"BLOCK","source":"08-audit/reviews/P07-fixes.md",
08-audit/findings.jsonl:114:{"fix":"New `stills/procs.py`: `run` uses `envsafe.tool_env()`, `clean_run` uses `envsafe.clean_env` with only the named keep list and returns the real sanitation report. Every subprocess in stills (ffmpeg, ffprobe, curl, tesseract, agent-browser, higgsfield, jev-decide) goes through it; callers may not pas","id":"P07-B3","package":"P07","severity":"BLOCK","source":"08-audit/reviews/P07-fixes.md",
08-audit/findings.jsonl:115:{"fix":"`build.beat_problems` runs HG7 (price, withheld name, banned phrases) over every beat string, alt text and layout variable before any file is written; `BuildRefused` makes `cmd_build` exit 1. After rendering, a post-render QC (`build-qc.json`) checks bounds and overflow on the real DOM.","id":"P07-B4","package":"P07","severity":"BLOCK","source":"08-audit/reviews/P07-fixes.md","status":"fix
08-audit/findings.jsonl:116:{"fix":"`COVER_VARS` allow-list with a type and range per variable; `checked_vars` raises `UnsafeSource` on anything else (no `;`, `{`, `url(`, `<`, `$`, quotes). The audit script now counts pseudo-element generated text and fails the file.","id":"P07-B5","package":"P07","severity":"BLOCK","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"render.py:118 cover vars are raw CSS (inje
08-audit/findings.jsonl:117:{"fix":"`check_jev` recomputes: PNG and readback sha256 equal the stored hashes, probabilities are finite floats in [0,1] and sum to 1, the pass is derived from the distribution (0.6 floor, negative control rejected), ffmpeg version must match. Stored `passed` is never read.","id":"P07-B6","package":"P07","severity":"BLOCK","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"check.p
08-audit/findings.jsonl:118:{"fix":"`judge_frames(..., has_audio, meta_problems)` fails the verdict on an audio stream, a wrong size or a wrong duration; `jev-frames.json` and the manifest `hg6` block record `has_audio` and the limits.","id":"P07-B7","package":"P07","severity":"BLOCK","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"broll.py:279 audio blocks registration only, not the HG6 verdict","verdict"
08-audit/findings.jsonl:119:{"fix":"`NAME_RE` (`[a-z0-9][a-z0-9-]{0,39}`), containment check against `assets/generated/`, symlink refusal.","id":"P07-W1","package":"P07","severity":"WARN","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"broll.py:224 `--name` path traversal","verdict":"REAL"}
08-audit/findings.jsonl:120:{"fix":"Probe files are written in `x` mode to a fresh name; `intent.json` carries `prompt_sha256` and a changed prompt cannot reuse a booked folder; `bind_record` refuses a job whose prompt, model or params differ; legacy folders are adopted only when the job matches the prompt.","id":"P07-W2","package":"P07","severity":"WARN","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"bro
08-audit/findings.jsonl:121:{"fix":"Each judgment stores the alt text hash, the DOM text hash, the question and the options; `check_jev` recomputes all of them, so a changed alt text invalidates its judgment.","id":"P07-W3","package":"P07","severity":"WARN","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"check.py:195 alt judgments bind only the PNG hash","verdict":"REAL"}
08-audit/findings.jsonl:122:{"fix":"The numbers gate is always on and covers slides, covers and alt text. Claims are `{role, nth, text, fact, label}`; `facts.check_bindings` matches whole numbers (digits and number words) in the named run, computes the fact from the review files and requires the label next to it.","id":"P07-W4","package":"P07","severity":"WARN","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title
08-audit/findings.jsonl:123:{"fix":"`check_title_zone` checks the block and every text run of the title, plus clearance from the graphic.","id":"P07-W5","package":"P07","severity":"WARN","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"check.py:88 centre-zone checks the block, not the runs","verdict":"REAL"}
08-audit/findings.jsonl:124:{"fix":"The CSS gate multiplies in opacity and alpha; `pixels.run_contrast` measures the PNG itself (97th percentile text pixel against the median of a ring around the run), so gradients and glows count. `check_ocr` reads each PNG with tesseract and requires the headline, no extra number and no HG7 term.","id":"P07-W6","package":"P07","severity":"WARN","source":"08-audit/reviews/P07-fixes.md","sta
08-audit/findings.jsonl:125:{"fix":"`write_manifest` records per-file layout and template hashes, the font faces loaded, and `procs.tool_versions` (ffmpeg, ffprobe, agent-browser, tesseract; the b-roll manifest adds higgsfield and curl).","id":"P07-W7","package":"P07","severity":"WARN","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"build.py:112 manifest omits layouts, fonts and tool versions","verdict":"R
08-audit/findings.jsonl:126:{"fix":"36 new tests: `FakeHF` and `FakeMedia` drive the whole run (success, timeout, bad output, failed job, locked folder, cap, audio, size, legacy adoption). `distribution_problems` and `judge_frames` reject NaN, None, out-of-range and bad sums.","id":"P07-W8","package":"P07","severity":"WARN","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"test_stills.py:178 no run or failur
08-audit/findings.jsonl:127:{"fix":"`runlog` call ids are `c` plus 20 hex characters (never a long digit run). `secrets_scan` keeps a narrow allowance for the historical `:call:<19 digits>` ids already in `runs.jsonl`, so old rows stay scannable.","id":"P07-W9","package":"P07","severity":"WARN","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"runlog.py:56 nanosecond call ids trip the Luhn secret scanner","v
08-audit/findings.jsonl:128:{"fix":"The stale `blind/still/verdicts.json` no longer exists (folder empty), so nothing stale stands in for a panel. Round 3 (2026-11-19): the panel now runs. A plain matched comparison carousel and covers set and three slop controls were built locally for `blind/still/carousel` and `blind/still/covers` (","id":"P07-W10","package":"P07","severity":"WARN","source":"08-audit/reviews/P07-fixes.md",
08-audit/findings.jsonl:129:{"fix":"Fixed in the fix loop of cluster 4 (2026-11-19): the product film (v1 and v2) now plays `broll-01` as the hook of every format, and `USE.md` records that use (it still says the Day 1 film does not use it). The file is written once by `stills broll` and is never overwritten by a re-run, so the record","id":"P07-W11","package":"P07","severity":"WARN","source":"08-audit/reviews/P07-fixes.md",
08-audit/findings.jsonl:130:{"complete":true,"exit":0,"final_answer":true,"id":"P08-sol","kind":"review","model_ok":true,"package":"P08","read_only":true,"source_bound":false,"source_reason":"no confirmation record","transcript":"08-audit/reviews/P08-sol.md","transcript_sha256":"b58f68aaf89ba9db992edd92ddda7d1123fda31f7cc06fd1cbf67608fa89b00d"}
08-audit/findings.jsonl:131:{"fix":"New `tick.py`. The only approval is a person's reply `approve <12 hex>` in the allowlisted Slack thread (`05-brand/people.json`, gate `claim`). The digest binds version, the three film SHA-256s and the claims table body. `tick apply` records it; `tick verify` re-reads the thread on every check. The ","id":"P08-B1","package":"P08","severity":"BLOCK","source":"08-audit/reviews/P08-fixes.md",
08-audit/findings.jsonl:132:{"fix":"`claims.validate_md` parses both tables. Claim rows must equal the registered `CLAIMS` with evidence recomputed from fidelity, never the word in the file. Line rows must equal every on-screen line of the plan with its claim ids. `validate_plan` fails an unknown or missing claim id and a `|` in a lin","id":"P08-B2","package":"P08","severity":"BLOCK","source":"08-audit/reviews/P08-fixes.md",
08-audit/findings.jsonl:133:{"fix":"`jevcheck` schema `product-jev-2`: every version x format x scene with a capture (24 pairs). `validate` rebuilds the frames, recomputes image digests and prompt hashes, requires a matching successful `jev-mcp` call in `data/runs.jsonl`, checks the distribution, the 0.5 threshold, distinct film picks","id":"P08-B3","package":"P08","severity":"BLOCK","source":"08-audit/reviews/P08-fixes.md",
08-audit/findings.jsonl:134:{"fix":"`qc.version_checks` runs the same artifact checks on v1 and v2 (ids prefixed `v2.`): container, loudness, label, safe zone, HG7 frames, record hash, media, fidelity, claims.","id":"P08-B4","package":"P08","severity":"BLOCK","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`qc.py:73` v2 got no HG7 frame scan, safe-zone check, record-hash check or claims validation.","verdi
08-audit/findings.jsonl:135:{"fix":"All checks go through `procs` (cleaned env). `tick.post_request` was also moved to `procs.run`.","id":"P08-B5","package":"P08","severity":"BLOCK","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`checks.py:199` HG7 OCR ran ffmpeg and tesseract with the inherited environment (HG4).","verdict":"Real."}
08-audit/findings.jsonl:136:{"fix":"`check_destination`: loopback or an origin a person lists in `demo-origins.json` (shipped empty). `preflight` before the first click: status 200, no redirect, the invented tenant marker, a served build ID.","id":"P08-B6","package":"P08","severity":"BLOCK","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`capture.py:131` Capture accepted any URL and clicked Save draft and 
08-audit/findings.jsonl:137:{"fix":"`safe_target` rejects `..`, `.`, empty, backslash, NUL and percent-encoded segments and anything that resolves outside the mirror. Rejected references go to `rejected-refs.json`.","id":"P08-B7","package":"P08","severity":"BLOCK","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`capture.py:186` Mirrored paths allowed traversal (`/_next/../../outside`).","verdict":"Real."}
08-audit/findings.jsonl:138:{"fix":"The required states come from the delivered scenes. A missing receipt fails all its behaviours and stays counted.","id":"P08-B8","package":"P08","severity":"BLOCK","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`fidelity.py:78` Missing receipts left the denominator (removing three gave 9/9).","verdict":"Real."}
08-audit/findings.jsonl:139:{"fix":"Receipts record `served_build_id`, `served_html_sha256`, `git_head`, `source_clean`. Source evidence uses `git show <recorded head>`, never the working tree. `build_problems` fails on any gap or a served/local mismatch.","id":"P08-W1","package":"P08","severity":"WARN","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`capture.py:76` Build provenance came from the local che
08-audit/findings.jsonl:140:{"fix":"`scene_hash` includes hook media bytes and `render_deps_hash` (font bytes, template, renderer, encode recipe). `bed_recipe` hashes `music.py` plus the exact length.","id":"P08-W2","package":"P08","severity":"WARN","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`plan.py:173` Scene hashes omitted fonts and renderer; audio cache keyed by rounded length.","verdict":"Real."}
08-audit/findings.jsonl:141:{"fix":"`timeline_problems`; `identity_report` fails on mismatched ids, bad timelines and frame-count mismatches. `revise.changed_between` derives the set from both plans.","id":"P08-W3","package":"P08","severity":"WARN","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`checks.py:176` `zip` truncation; v2 timelines not validated; changed set not derived.","verdict":"Real."}
08-audit/findings.jsonl:142:{"fix":"Regenerated (`product-identity-2`, binds both film digests); `diff.md` regenerated. `revise` re-renders only changed scenes (`force_ids`). `qc` recomputes identity from the shipped films.","id":"P08-W4","package":"P08","severity":"WARN","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`v2/identity.json:14` Saved identity contradicted the films.","verdict":"Real; cause: a 
08-audit/findings.jsonl:143:{"fix":"OCR word-box geometry of the hook caption at four moments (`hook_geometry`).","id":"P08-W5","package":"P08","severity":"WARN","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`checks.py:153` Safe-zone QC skipped hook scenes.","verdict":"Real."}
08-audit/findings.jsonl:144:{"fix":"Manifest, rights, disclosure and job IDs come from `hook_media_record`. Footage inputs carry digests; rights say \"NOT cleared\"; a consent item H2 opens. `media_checks` compares declarations with the actual media.","id":"P08-W6","package":"P08","severity":"WARN","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`build.py:134` After a footage swap, rights and manifest stil
08-audit/findings.jsonl:145:{"fix":"Each child runs in its own session; on timeout SIGTERM, grace, SIGKILL to the group, then reap.","id":"P08-W7","package":"P08","severity":"WARN","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`procs.py:15` A timeout killed only the immediate child.","verdict":"Real."}
08-audit/findings.jsonl:146:{"fix":"New `tests/test_gates.py`: one failing input per gate above.","id":"P08-W8","package":"P08","severity":"WARN","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`tests/test_product.py:361` Tests were string checks with no negative test per gate.","verdict":"Real."}
08-audit/findings.jsonl:147:{"complete":true,"exit":0,"final_answer":true,"id":"P09-sol","kind":"review","model_ok":true,"package":"P09","read_only":true,"source_bound":false,"source_reason":"no confirmation record","transcript":"08-audit/reviews/P09-sol.md","transcript_sha256":"630881ec799992a45e845453171f99a57388e4eb58894ae54e6fab1b3d245ad4"}
08-audit/findings.jsonl:148:{"fix":"`gate/runner.py` routes sends through `sendflow.run` (see above)","id":"P09-B1","package":"P09","severity":"BLOCK","source":"08-audit/reviews/P09-fixes.md","status":"fixed","title":"`engine send` bypassed the mail guard (suppression, warm-up, cold preflight, sequence)","verdict":"real"}
08-audit/findings.jsonl:149:{"fix":"`sendflow.run` holds `store.writer_lock()` around reconcile, guard, `actions.run` and the record. New `receipt_sends`, `sent_rows`, `reconcile` rebuild missing sent rows from `send.receipt` audit rows (digest, approval_id). Cold DNS preflight runs before the lock","id":"P09-B2","package":"P09","severity":"BLOCK","source":"08-audit/reviews/P09-fixes.md","status":"fixed","title":"Guard check
08-audit/findings.jsonl:150:{"fix":"`claims.json` now needs `eml_sha256`, `covers`, `not_claims`. `review.bind_check` rejects a hash mismatch, uncovered sentences and claims whose cover text is absent. `engine email review` includes `claims_bound_to_messages` in the overall result","id":"P09-W3","package":"P09","severity":"WARN","source":"08-audit/reviews/P09-fixes.md","status":"fixed","title":"Claims were not bound to the m
08-audit/findings.jsonl:151:{"fix":"`claimcheck.sol_fingerprint` (prompt, claim, covers, evidence id/url/quote); `merge` is strict and treats a missing or different fingerprint as unchecked","id":"P09-W4","package":"P09","severity":"WARN","source":"08-audit/reviews/P09-fixes.md","status":"fixed","title":"Stale Sol verdicts were reused after the claim or evidence changed","verdict":"real"}
08-audit/findings.jsonl:152:{"fix":"Pass needs Sol exactly `supported` with a matching fingerprint and Jev p >= 0.5. cold-b-2 was reworded because it was only partial","id":"P09-W5","package":"P09","severity":"WARN","source":"08-audit/reviews/P09-fixes.md","status":"fixed","title":"A Sol \"partial\" verdict passed","verdict":"real"}
08-audit/findings.jsonl:153:{"fix":"Page, `claims.md` C20, `evidence.md` E23, `index.html` and `schema.jsonld` rebuilt: \"Step 1 of the work is a paid read-only check: five hours on your own systems, a live sample, a written go or no-go and a fixed quote.\" No price (price not approved)","id":"P09-W6","package":"P09","severity":"WARN","source":"08-audit/reviews/P09-fixes.md","status":"fixed","title":"CRM page said the free c
08-audit/findings.jsonl:154:{"fix":"`rules.subject_and_body` feeds E08, E09 and E13; E09 also catches the word \"price\" and currency. Subjects and messages reworded (\"founding offer\")","id":"P09-W7","package":"P09","severity":"WARN","source":"08-audit/reviews/P09-fixes.md","status":"fixed","title":"Subjects could carry a promise or price that E08/E09 did not see","verdict":"real"}
08-audit/findings.jsonl:155:{"fix":"`split_body` returns tail lines (`extra`); E03 and E05 count them","id":"P09-W8","package":"P09","severity":"WARN","source":"08-audit/reviews/P09-fixes.md","status":"fixed","title":"An ask after the signature escaped the one-ask and length rules","verdict":"real"}
08-audit/findings.jsonl:156:{"fix":"E17 needs explicit `X-ZS-Step` in 1-3, a segment in `06-templates/email/segments.json` whose kind equals `X-ZS-Kind`, and a step within that segment. Missing file fails. `proof.make_root` copies `segments.json`","id":"P09-W9","package":"P09","severity":"WARN","source":"08-audit/reviews/P09-fixes.md","status":"fixed","title":"E17 accepted a missing or wrong step and segment","verdict":"real
08-audit/findings.jsonl:157:{"fix":"`tracker.import_capture` needs exactly one non-blank answer per requested prompt; others become `missing` rows (never a score of 0)","id":"P09-W10","package":"P09","severity":"WARN","source":"08-audit/reviews/P09-fixes.md","status":"fixed","title":"The AEO tracker accepted blank, duplicate or absent UI captures as answers","verdict":"real"}
08-audit/findings.jsonl:158:{"fix":"`commit.canonical_mailbox` and `canonical_tag`; `suppress.add` stores the canonical tag; `check` matches by ref, canonical, exact and legacy tags","id":"P09-W11","package":"P09","severity":"WARN","source":"08-audit/reviews/P09-fixes.md","status":"fixed","title":"A plus-alias or dotted Gmail address escaped the suppression list","verdict":"real"}
08-audit/findings.jsonl:159:{"fix":"Recursive SPF walk: include and redirect, 10-lookup limit, loop detection, `ip4`/`ip6`, duplicate tags","id":"P09-W12","package":"P09","severity":"WARN","source":"08-audit/reviews/P09-fixes.md","status":"fixed","title":"SPF check ignored include, redirect and lookup limits","verdict":"real"}
08-audit/findings.jsonl:160:{"fix":"Multiple DMARC records fail; fallback to the organizational domain; policy parsed from tags","id":"P09-W13","package":"P09","severity":"WARN","source":"08-audit/reviews/P09-fixes.md","status":"fixed","title":"DMARC check accepted several records and had no organizational-domain fallback","verdict":"real"}
08-audit/findings.jsonl:161:{"fix":"Key must parse: RSA >= 1024 bits (DER), ed25519 32 bytes; revoked or empty `p=` rejected","id":"P09-W14","package":"P09","severity":"WARN","source":"08-audit/reviews/P09-fixes.md","status":"fixed","title":"DKIM check accepted any non-empty `p=`","verdict":"real"}
08-audit/findings.jsonl:162:{"complete":true,"exit":0,"final_answer":true,"id":"P10-sol","kind":"review","model_ok":true,"package":"P10","read_only":true,"source_bound":false,"source_reason":"no confirmation record","transcript":"08-audit/reviews/P10-sol.md","transcript_sha256":"dcd66cd8039820be50c44df1ff7cddd04cd5b43b74a43f60037f5acd024febd7"}
08-audit/findings.jsonl:163:{"fix":"The sealed key now holds `judge_pack_sha256` for every judge folder and a `brief_sha256`. `lock_ballot` checks the folder digest against pack.json. `open_key` and `check_pack` compare the folder hash, roster, brief hash and each label's files (against `key[\"items\"][role][\"shown\"]`) with the sealed c","id":"P10-B1","package":"P10","severity":"BLOCK","source":"08-audit/reviews/P10-fixes.
08-audit/findings.jsonl:164:{"fix":"`open_key` verifies the sealed roster first. It needs a lock for every sealed judge, or a narrow event with a valid MAC (HMAC under the escrow secret; `ledger.jsonl` rows for lock, narrow and open carry `_event_mac`). An empty expected list with no locks leaves the key sealed. It checks lock MACs, b","id":"P10-B2","package":"P10","severity":"BLOCK","source":"08-audit/reviews/P10-fixes.md",
08-audit/findings.jsonl:165:{"fix":"Role-named item copies and source snapshots now live in `escrow_dir()/<pack_id>.stage/{items,source-snapshot}` (git-ignored `.escrow/`), not in `sealed/`. A failed build removes the stage (`_discard`). 30 legacy `sealed/items` and `sealed/source-snapshot` dirs under `08-audit` were deleted; they wer","id":"P10-B3","package":"P10","severity":"BLOCK","source":"08-audit/reviews/P10-fixes.md",
08-audit/findings.jsonl:166:{"fix":"`validate_ballot` needs typed `at` (position), `note` (string, 8+ chars, 2+ words), `saw`, `last_third`, `last_third_at`. `position_fraction` resolves a position against the item: a text line number, \"line N\" or an exact quote of 10+ chars; a frame index, \"NNN.png\", a time such as \"t=12s\" or a regio","id":"P10-B4","package":"P10","severity":"BLOCK","source":"08-audit/reviews/P10-fixe
08-audit/findings.jsonl:167:{"fix":"`summarize_types()` revalidates every cached pack with `check_pack`, lists the required examples per type (`04-agents/judges/required-examples.json`), and reports missing and failing examples. A failed example is not replaced by a newer pass of a different example; a later revision of the same examp","id":"P10-B5","package":"P10","severity":"BLOCK","source":"08-audit/reviews/P10-fixes.md",
08-audit/findings.jsonl:168:{"fix":"`check_pack(..., registry=None)` fails when a judge's family in the pack differs from the registry. `active_judges` recomputes from history and the current registry (backend, model, family fingerprint). The probe doc is bound to registry family, model and backend (`probe_matches`); probe records now","id":"P10-W1","package":"P10","severity":"WARN","source":"08-audit/reviews/P10-fixes.md","
08-audit/findings.jsonl:169:{"fix":"The judge CLI runs under a `sandbox-exec` profile that denies file-read and file-write of the engine root (`sandbox_profile`, `sandbox_wrap`; `ZS_JUDGE_SANDBOX=0` turns it off; skipped only when the judge cwd is inside the root, which tests use). Per-CLI hardening in `make_runner`: claude gets `--st","id":"P10-W2","package":"P10","severity":"WARN","source":"08-audit/reviews/P10-fixes.md","
08-audit/findings.jsonl:170:{"fix":"`video_evidence_problems` is enforced in `build_pack` when type is video: at least 6 frames, numeric increasing timestamps, first frame at 1.0 s or earlier, max gap 8 s, transcript of 12+ words. Run candidate and comparison items need a timed .vtt reaching the last frame minus 8 s. An mp4 needs 3-18","id":"P10-W3","package":"P10","severity":"WARN","source":"08-audit/reviews/P10-fixes.md","
08-audit/findings.jsonl:171:{"fix":"A judge is active only after its last 3 calibration runs under the same fingerprint (backend, model, family) were all valid. Failed runs stay in `calibration-history.jsonl`, so a judge cannot be re-rolled until it passes. `calibrate_type(..., repeat=3)` loops `calibrate_once`; `calibration.json` is ","id":"P10-W4","package":"P10","severity":"WARN","source":"08-audit/reviews/P10-fixes.md","
08-audit/findings.jsonl:172:{"fix":"`seal_key` writes a `GITIGNORE` (`.escrow/`, `calibration-*/judges/`, `calibration-*/ballots/`) when missing, and `08-audit/judge-runs/.gitignore` holds the same patterns.","id":"P10-W5","package":"P10","severity":"WARN","source":"08-audit/reviews/P10-fixes.md","status":"fixed","title":"core.py:483 private anchors committable","verdict":"Real"}
08-audit/findings.jsonl:173:{"fix":"`lint_text` and `redact_text` use `_ATTR_KEYS` / `_ATTRIBUTION` to catch \"model: X\", \"written by X\" and similar attribution forms. Ordinary sentences are untouched.","id":"P10-W6","package":"P10","severity":"WARN","source":"08-audit/reviews/P10-fixes.md","status":"fixed","title":"core.py:125 lint attribution","verdict":"Real (found during the review)"}
08-audit/findings.jsonl:174:{"complete":true,"exit":0,"final_answer":true,"id":"P11-sol","kind":"review","model_ok":true,"package":"P11","read_only":true,"source_bound":false,"source_reason":"no confirmation record","transcript":"08-audit/checks/reviews/transcripts/P11-sol.md","transcript_sha256":"455a52b112c224944e89187b69619a5a438b0b5fb56fa8cbcea7a08825f4b48e"}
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
08-audit/findings.jsonl:194:{"fix":"`measure/cli.py` gained `run --due` (closes due windows, reads, ingests). The week job in `ops/jobs.py` now runs `learn build` (a command that exists). The per-day cut step takes `{day}`; the brief job has a calendar quiet check. `ops/PIPELINE.md` updated","id":"P11R-B1","package":"P11R","severity":"BLOCK","source":"08-audit/reviews/P11R-fixes.md","status":"fixed","title":"The scheduler ru
08-audit/findings.jsonl:195:{"fix":"`learn/review.py write()`: if a person decided the week and the content hash is unchanged, nothing is written (`written: False`). If it changed, the new review goes to `monday.<sha8>.md` and `review.facts.<sha8>.json` with a new undecided row (`data.new_version_of_decided_review`); the decided bytes","id":"P11R-B2","package":"P11R","severity":"BLOCK","source":"08-audit/reviews/P11R-fixes.m
08-audit/findings.jsonl:196:{"fix":"`learn/spotcheck.py` rewritten: every dashboard figure is compared across `dashboard.json` (id, value, display, kind), the page and its SQL; page figures missing from the JSON are flagged; Monday heading counts, views, hold and watch lifts and the facts lifts and classes are recomputed from SQLite, ","id":"P11R-B3","package":"P11R","severity":"BLOCK","source":"08-audit/reviews/P11R-fixes.m
08-audit/findings.jsonl:197:{"fix":"`learn/dashboard.py` and `spotcheck.py`: one reconciled value per post (MAX over agreeing rows of a window), then SUM; the SQL on each figure says so","id":"P11R-W1","package":"P11R","severity":"WARN","source":"08-audit/reviews/P11R-fixes.md","status":"fixed","title":"Totals counted readings, not post snapshots: an agreeing second source raised Instagram views from 76,342 to 84,219","verdi
08-audit/findings.jsonl:198:{"fix":"`learn/join.py`: first non-null per metric across rows, provenance kept, disputes still unavailable","id":"P11R-W2","package":"P11R","severity":"WARN","source":"08-audit/reviews/P11R-fixes.md","status":"fixed","title":"Only the first reading supplied metrics; a later non-conflicting reading with a missing hold stayed unavailable","verdict":"Real"}
08-audit/findings.jsonl:199:{"fix":"`learn/lift.py` sorts prior posts by `(parsed UTC datetime, id)`; `spotcheck.sql_lifts` orders by UTC datetime too","id":"P11R-W3","package":"P11R","severity":"WARN","source":"08-audit/reviews/P11R-fixes.md","status":"fixed","title":"Comparable posts sorted by timestamp text, not UTC time (lift 1.308 instead of 1.545)","verdict":"Real"}
08-audit/findings.jsonl:200:{"fix":"`learn/review.py cohort()`: live = posts whose 7d read arrived in the 7 days before `now`; rehearsal = the labelled replay set. Winners, losers, mixed, no-call and no-lift are filtered to it; the older posts stay as the baseline; `facts[\"cohort\"]` states the basis","id":"P11R-W4","package":"P11R","severity":"WARN","source":"08-audit/reviews/P11R-fixes.md","status":"fixed","title":"Weekly
08-audit/findings.jsonl:201:{"fix":"`learn/calibrate.py`: `status` returns `by_judge` (pairs, needed, rho, tuned, line); each judge is \"not tuned\" under 30 of its own eligible posts; Monday shows a line per judge","id":"P11R-W5","package":"P11R","severity":"WARN","source":"08-audit/reviews/P11R-fixes.md","status":"fixed","title":"Calibration averaged the judges, hiding a negatively correlated judge","verdict":"Real"}
08-audit/findings.jsonl:202:{"fix":"`learn/experiments.py`: `running`, `as_facts`, `progress`, `progress_all` count a running experiment against its stop rule (6 posts per arm, end date, an arm at lift 0.6 or below on its first 3 posts); the review reports earlier experiments and keeps a running one instead of proposing a new one","id":"P11R-W6","package":"P11R","severity":"WARN","source":"08-audit/reviews/P11R-fixes.md","st
08-audit/findings.jsonl:203:{"fix":"`spotcheck.py` uses `business.load` (the validated contract) for business figures","id":"P11R-W7","package":"P11R","severity":"WARN","source":"08-audit/reviews/P11R-fixes.md","status":"fixed","title":"The spot check bypassed the business-export contract (JSON error, list, negative values crashed or mismatched)","verdict":"Real"}
08-audit/findings.jsonl:204:{"fix":"`dashboard.py`: `business.load(root, now)`; tiles show STALE and a per-field reason; an \"Export problems\" paragraph lists the refusals","id":"P11R-W8","package":"P11R","severity":"WARN","source":"08-audit/reviews/P11R-fixes.md","status":"fixed","title":"Export staleness and validation problems were absent from the tiles; the loader ignored the page's clock","verdict":"Real"}
08-audit/findings.jsonl:205:{"fix":"`dashboard.py`: `cite_prompts_cited` is kind \"unavailable\" until a prompt is observed, with a `sql_zero` check; the \"of 20 prompts\" text is dropped","id":"P11R-W9","package":"P11R","severity":"WARN","source":"08-audit/reviews/P11R-fixes.md","status":"fixed","title":"With no citation observations the headline said 0 cited prompts","verdict":"Real"}
08-audit/findings.jsonl:206:{"fix":"`measure/windows.py valid_ts`; `measure/store.py close_windows` skips invalid times and returns `invalid_posts`, `snapshots` uses `valid_ts`; `learn/join.py` turns an invalid time into an orphan with the post id","id":"P11R-W10","package":"P11R","severity":"WARN","source":"08-audit/reviews/P11R-fixes.md","status":"fixed","title":"A naive publication time still crashed snapshots, joins and 
08-audit/findings.jsonl:207:{"fix":"`measure/parsers.py _collection()` checks the root and the collection type and returns a structured parse error","id":"P11R-W11","package":"P11R","severity":"WARN","source":"08-audit/reviews/P11R-fixes.md","status":"fixed","title":"JSON `null` (or another wrong root type) crashed all three JSON parsers","verdict":"Real"}
08-audit/findings.jsonl:208:{"fix":"`learn/verify.py`: live invariants are separate from the rehearsal demo; winner and loser counts must match the facts (an empty live week is valid); calibration is judged by eligible count, per judge; a running, stopped or done experiment is valid live","id":"P11R-W12","package":"P11R","severity":"WARN","source":"08-audit/reviews/P11R-fixes.md","status":"fixed","title":"H2 demanded rehears
08-audit/findings.jsonl:209:{"fix":"`spotcheck.py`: `sql_lifts(con, window, rehearsal=...)` and the store flag read from `facts[\"store\"]`; `dashboard.cte(rehearsal)`","id":"P11R-W13","package":"P11R","severity":"WARN","source":"08-audit/reviews/P11R-fixes.md","status":"fixed","title":"SQL lift and Monday checks always queried the rehearsal tables","verdict":"Real"}
08-audit/findings.jsonl:210:{"fix":"`learn/cli.py`: `input_files()`; rights built from the files that exist, with a rehearsal or live source text; every existing input is added with `mb.add_input` (source-rows, business-export); versioned monday and facts files are outputs","id":"P11R-W14","package":"P11R","severity":"WARN","source":"08-audit/reviews/P11R-fixes.md","status":"fixed","title":"Rights always named rehearsal inpu
08-audit/findings.jsonl:211:{"fix":"The whole bundle is regenerated together with `bin/engine learn build --rehearsal`, last, so the manifest hashes match the files and the `prod_assets` count matches `data/assets.jsonl` at that moment","id":"P11R-W15","package":"P11R","severity":"WARN","source":"08-audit/reviews/P11R-fixes.md","status":"fixed","title":"The bundle kept `h2_cmd_ok: true` while its spot check failed and `spotc
08-audit/findings.jsonl:212:{"fix":"`learn/review.py _md()` escapes HTML and active Markdown, keeps snake_case identifiers; `_cell` and `render_md` use it for every untrusted value","id":"P11R-W16","package":"P11R","severity":"WARN","source":"08-audit/reviews/P11R-fixes.md","status":"fixed","title":"Markdown escaping kept raw HTML; shared fields and proposal text went in unescaped","verdict":"Real"}
08-audit/findings.jsonl:213:{"fix":"`03-pipelines/measure/business.py`: whole-count and finite-amount validation, object check, 1 MB cap, dated `as_of` required, 8-day stale flag, every refusal gives a reason, never raises","id":"P11-F1","package":"P11","severity":"BLOCK","source":"08-audit/reviews/P11-fixes.md","status":"fixed","title":"`business.load` crashed on NaN, Infinity, a JSON list, a non-string `as_of`; 1.5 shown a
08-audit/findings.jsonl:214:{"fix":"`parsers._tz` requires an IANA name (`zoneinfo`)","id":"P11-F2","package":"P11","severity":"WARN","source":"08-audit/reviews/P11-fixes.md","status":"fixed","title":"Timezone only checked for non-empty","verdict":"Real (WARN)"}
08-audit/findings.jsonl:215:{"fix":"`parse_tiktok_csv` returns `([], [error])`; `parse_file` uses `.get`","id":"P11-F3","package":"P11","severity":"BLOCK","source":"08-audit/reviews/P11-fixes.md","status":"fixed","title":"TikTok CSV with no capture time or timezone raised an uncaught `ParseError`","verdict":"Real (BLOCK)"}
08-audit/findings.jsonl:216:{"fix":"`parse_manual` requires `confirmation.ref` for those modes (fixture mode stays rehearsal-only)","id":"P11-F4","package":"P11","severity":"WARN","source":"08-audit/reviews/P11-fixes.md","status":"fixed","title":"Manual screenshot read counted with `confirmed=true` and mode `jev` or `human` but no `ref`","verdict":"Real (WARN)"}
08-audit/findings.jsonl:217:{"fix":"wrapped into an `orphans` entry with a reason; `check_windows` also guards it","id":"P11-F5","package":"P11","severity":"BLOCK","source":"08-audit/reviews/P11-fixes.md","status":"fixed","title":"`store.ingest` crashed on a post with a naive `posted_at`","verdict":"Real (BLOCK)"}
08-audit/findings.jsonl:218:{"fix":"both `_now` use `windows.parse_ts` and exit with one clear line","id":"P11-F6","package":"P11","severity":"WARN","source":"08-audit/reviews/P11-fixes.md","status":"fixed","title":"`--now` with a naive time crashed with a traceback (both CLIs)","verdict":"Real (WARN)"}
08-audit/findings.jsonl:219:{"fix":"`demo` flag (default: rehearsal store) on `check_coverage`, `check_metric_fields`, `check_unavailable`, `check_windows`, `check_dedupe_and_conflicts`; every rule that applies to rows still applies live","id":"P11-F7","package":"P11","severity":"BLOCK","source":"08-audit/reviews/P11-fixes.md","status":"fixed","title":"H1 demanded the rehearsal anomalies (stray, missed, conflict, unavailable
08-audit/findings.jsonl:220:{"fix":"`experiments.METRIC_FOR` maps variable to metric; hypothesis, stop rule and the stored row name it; a platform without that read is left out, not swapped","id":"P11-F8","package":"P11","severity":"WARN","source":"08-audit/reviews/P11-fixes.md","status":"fixed","title":"The experiment hypothesis always said \"3-second-hold lift\" and the stop rule named no metric","verdict":"Real (WARN)"}
08-audit/findings.jsonl:221:{"fix":"key now holds a hash of `monday.md` (without its \"computed at\" time) and of the experiment wording; a changed proposal supersedes the undecided one; a decided week is never proposed over","id":"P11-F9","package":"P11","severity":"WARN","source":"08-audit/reviews/P11-fixes.md","status":"fixed","title":"Reviews row keyed by week only: a changed Monday review was silently dropped, and a sta
08-audit/findings.jsonl:222:{"fix":"`review._cell`","id":"P11-F10","package":"P11","severity":"WARN","source":"08-audit/reviews/P11-fixes.md","status":"fixed","title":"Markdown table cells did not escape `|` or line breaks","verdict":"Real (WARN)"}
08-audit/findings.jsonl:223:{"fix":"`BRIEF8_FIRST` lives in `dashboard.py`; `business_first` and H2 both use it; H2 now needs an exact match","id":"P11-F11","package":"P11","severity":"WARN","source":"08-audit/reviews/P11-fixes.md","status":"fixed","title":"`dashboard.json` `business_first` listed `biz_attr_direct` instead of citations; verify read it from the same slice","verdict":"Real (WARN)"}
08-audit/findings.jsonl:224:{"fix":"`_q()` doubles single quotes","id":"P11-F12","package":"P11","severity":"WARN","source":"08-audit/reviews/P11-fixes.md","status":"fixed","title":"SQL strings in `dashboard.json` interpolated the engine name unescaped","verdict":"Real (WARN)"}
08-audit/findings.jsonl:225:{"fix":"`network_refs()`: also `src`, `href`, `action`, `srcset`, `@import`, `url()` other than `data:`, link, form, iframe, object, meta refresh. Build and H2 share it. Inlined base64 fonts do not trip it","id":"P11-F13","package":"P11","severity":"WARN","source":"08-audit/reviews/P11-fixes.md","status":"fixed","title":"No-network check only matched `https?://` and `<script`","verdict":"Real (WAR
08-audit/findings.jsonl:226:{"fix":"12 tests added (measure 20 to 32, learn 20 to 29); the orphan test now asserts the named join check fails","id":"P11-F14","package":"P11","severity":"WARN","source":"08-audit/reviews/P11-fixes.md","status":"fixed","title":"Missing tests: empty store, malformed export, escaping, manual ref, bad timezone, calibration at 30 pairs, YouTube hold not inferred; orphan test matched loosely","verdi
08-audit/findings.jsonl:227:{"fix":"Brand template is dark; the approved design is kept unchanged","id":"P11-F15","package":"P11","severity":"WARN","source":"08-audit/reviews/P11-fixes.md","status":"false","title":"Dashboard is dark only","verdict":"False"}
08-audit/findings.jsonl:228:{"fix":"A fixed path means no caller can point the engine at another file; read-only","id":"P11-F16","package":"P11","severity":"WARN","source":"08-audit/reviews/P11-fixes.md","status":"false","title":"Business export path is fixed, not an argument","verdict":"False (by design)"}
08-audit/findings.jsonl:229:{"fix":"The review states it is organic, small numbers and a pointer, not proof; nothing is applied; calibration stays \"not tuned\" under 30","id":"P11-F17","package":"P11","severity":"WARN","source":"08-audit/reviews/P11-fixes.md","status":"false","title":"Small-n winners and losers are proposed with 2 posts","verdict":"False"}
08-audit/findings.jsonl:230:{"fix":"A person decides outside this package; the analyst only writes `proposed` rows and leaves `decided_by` empty","id":"P11-F18","package":"P11","severity":"WARN","source":"08-audit/reviews/P11-fixes.md","status":"false","title":"`decided_by` is not gated by the learn code","verdict":"False"}
08-audit/findings.jsonl:231:{"fix":"Correct: a published post with a closed window and no read or missed row is a defect; `measure close-windows` fills it","id":"P11-F19","package":"P11","severity":"WARN","source":"08-audit/reviews/P11-fixes.md","status":"false","title":"The orphan side effect (a post with no metrics) fails more than the join check in H1","verdict":"False"}
08-audit/findings.jsonl:232:{"complete":true,"exit":0,"final_answer":true,"id":"P12-sol","kind":"review","model_ok":true,"package":"P12","read_only":true,"source_bound":false,"source_reason":"no confirmation record","transcript":"08-audit/reviews/P12-sol.md","transcript_sha256":"7d65fd4afbc2f731ad31b803761cdb8c8e2320b80b68dcfd70c789492f6bf45b"}
08-audit/findings.jsonl:233:{"fix":"`capture_pilot.py all` needs a strict check first, runs each receipt with crash capture, and on any FAIL calls `close_pilot`: `pilot.py stop`, then reads back status, tailnet route and port, writes receipt g. Exit 1 on FAIL","id":"P12-B1","package":"P12","severity":"BLOCK","source":"08-audit/reviews/P12-fixes.md","status":"fixed","title":"capture_pilot:339 receipt d records api.anthropic.c
08-audit/findings.jsonl:234:{"fix":"`env=envsafe.tool_env()` on the alert subprocess; same for every subprocess in `plist.py`","id":"P12-B2","package":"P12","severity":"BLOCK","source":"08-audit/reviews/P12-fixes.md","status":"fixed","title":"ops/alert.py:50 zs-slack child inherits parent environment","verdict":"Real"}
08-audit/findings.jsonl:235:{"fix":"`decide(argv, env)` refuses the turn (exit 3, audit row `refused`, result event) before any child exists when the config-dir settings.json, any `--settings` file or inline JSON holds a credential key; unreadable settings also refuse","id":"P12-B3","package":"P12","severity":"BLOCK","source":"08-audit/reviews/P12-fixes.md","status":"fixed","title":"claude_capped:217 credential settings audi
08-audit/findings.jsonl:236:{"fix":"`evaluate(obs, strict)` is pure and checks 29 conditions: wrapper path, 4 allowed instance variables with no billing prefix, no other instance with a billing variable, token cap bound, audit path, exactly one MCP server (command, args, envKeys) in API and config file, QA deny of all 3 send tools, cl","id":"P12-B4","package":"P12","severity":"BLOCK","source":"08-audit/reviews/P12-fixes.md",
08-audit/findings.jsonl:237:{"fix":"aeo step is `aeo track --record`; digest step is `digest build --post`","id":"P12-B5","package":"P12","severity":"BLOCK","source":"08-audit/reviews/P12-fixes.md","status":"fixed","title":"ops/jobs.py:82 aeo and digest call unsupported commands","verdict":"Real"}
08-audit/findings.jsonl:238:{"fix":"The inert sink refuses undeclared fields and compact JSON over 180 chars; Content Chief soul says keep sends short. Receipt c sends two payloads that differ after char 200 and shows both refused","id":"P12-W6","package":"P12","severity":"WARN","source":"08-audit/reviews/P12-fixes.md","status":"fixed","title":"tool-summary.ts:72 approval card cuts input at 200 chars, Allow runs all","verdic
08-audit/findings.jsonl:239:{"fix":"Slot closes only when every step finished or is not built and at least one ran; unfinished steps keep the slot open and resume","id":"P12-W7","package":"P12","severity":"WARN","source":"08-audit/reviews/P12-fixes.md","status":"fixed","title":"runner:312 partial `not_built` advances the watermark","verdict":"Real"}
08-audit/findings.jsonl:240:{"fix":"`step_done` rows keyed by job, slot, input hash; a rerun skips done steps","id":"P12-W8","package":"P12","severity":"WARN","source":"08-audit/reviews/P12-fixes.md","status":"fixed","title":"runner:250 retry repeats finished steps","verdict":"Real"}
08-audit/findings.jsonl:241:{"fix":"`_reconcile` runs on every trigger from `ok` end rows; `rebuild_from_runs` returns watermark, `seen` and `inbox_hash`","id":"P12-W9","package":"P12","severity":"WARN","source":"08-audit/reviews/P12-fixes.md","status":"fixed","title":"runner:184 recovery only when the watermark is missing; `seen` and `inbox_hash` not rebuilt","verdict":"Real"}
08-audit/findings.jsonl:242:{"fix":"`apply` takes the lifecycle Lock, verifies `running_pid` and `owns_port`, runs strict check, closes the route on failure, returns nonzero on any failure; `start` returns 1 if the route fails","id":"P12-W10","package":"P12","severity":"WARN","source":"08-audit/reviews/P12-fixes.md","status":"fixed","title":"pilot:254 `apply` has no lock, no ownership check, returns 0 on failure","verdict":"
08-audit/findings.jsonl:243:{"fix":"Named GAP printed on every `check`; log check kept; PILOT.md says so. Residual risk: a person who opens the UI must set the opt-out first. The pilot opens no page","id":"P12-W11","package":"P12","severity":"WARN","source":"08-audit/reviews/P12-fixes.md","status":"fixed","title":"pilot:312 no \"posthog\" in the log does not prove analytics off","verdict":"Real, not enforceable. PostHog is c
08-audit/findings.jsonl:244:{"fix":"`stream-json` is metered live; `json` and `text` run as one bounded `--output-format json` call (120 s, killpg) metered from result usage; other formats refused","id":"P12-W12","package":"P12","severity":"WARN","source":"08-audit/reviews/P12-fixes.md","status":"fixed","title":"claude_capped:238 plain `-p` unmetered","verdict":"Real"}
08-audit/findings.jsonl:245:{"fix":"`_run_child` starts a new session; `_terminate_group` kills and reaps the group before the lock is released","id":"P12-W13","package":"P12","severity":"WARN","source":"08-audit/reviews/P12-fixes.md","status":"fixed","title":"runner:154 timeout kills only the immediate child","verdict":"Real"}
08-audit/findings.jsonl:246:{"fix":"Baseline deltas, http 2xx on Allow, new row args equal the approved payload, nonce, pending cards denied in `finally`","id":"P12-W14","package":"P12","severity":"WARN","source":"08-audit/reviews/P12-fixes.md","status":"fixed","title":"capture_pilot:135 receipt c global counts, no argument check","verdict":"Real"}
08-audit/findings.jsonl:247:{"fix":"Calendar entries come from `slots.interval_times`; test asserts equality","id":"P12-N15","package":"P12","severity":"NIT","source":"08-audit/reviews/P12-fixes.md","status":"fixed","title":"ops/plist.py:38 inbox plist 32 triggers vs 31 slots","verdict":"Real"}
08-audit/findings.jsonl:248:{"file":"08-audit/checks/HG8.py","finding_ids":["R147","R508"],"fix":"`08-audit/checks/HG8.py` `empty_o_rebuild` runs two isolated copies of the engine tree in a temp folder (the real outputs are never touched). Copy A has no calendar, calendar page, manifest or review page and no audit folder: `plan build --no-themes` must exit 0 and rebuild a calendar equal to the r","id":"P13-HGb-8.1","package"
08-audit/findings.jsonl:249:{"file":"08-audit/checks/K1.py","finding_ids":["R364"],"fix":"`03-pipelines/verify/ctx.py`: `Shared(root, run_id, acceptance)` takes the run name and `ctx.A` and `ctx.O` are `08-audit/<name>` and `07-outputs/<name>` (the name is a lower-case slug, anything else raises). `runner.paths`, `runner.clear_outputs` and `runner.run_all(name=)` use it, and `engine veri","id":"P13-K1-1","package":"P13","sev
08-audit/findings.jsonl:250:{"file":"08-audit/checks/J1.py","finding_ids":["R179"],"fix":"`03-pipelines/ops/slack_read.py` and `bin/engine ops readback`: reads #agent-alerts with `conversations.history` (GET, read only, bot token from ZS Vault in a subprocess, never printed) and compares each sent receipt's ts and line with Slack's text. `J1.py` runs it as a part. Tests: `TestSlackReadba","id":"P13-J1-7","package":"P13","sev
08-audit/findings.jsonl:251:{"file":"08-audit/checks/K1.py","finding_ids":["R731","R362"],"fix":"'Ask every time' is read from bots.json and the serve regex rejects only enabling flags (earlier round). Analytics off has no server-side byte at this pin: searched, and `server/`, `shared/` and `electron/` hold no PostHog host or key, so the pilot server cannot send an event; the host, the token an","id":"P13-K1-13","package":"P
08-audit/findings.jsonl:252:{"file":"08-audit/checks/HG9.py","finding_ids":["R150","R509"],"fix":"Support is built, the records are not: `findings.confirmation()` reads `08-audit/reviews/confirm/Pnn-confirm.json` (a file-hash manifest plus a read-only gpt-6.1-sol transcript that prints `manifest@<16 hex>` and ends VERDICT: CLEAN), enforces that every listed file still hashes as recorded, and `co","id":"P13-HGb-9.3","package"
08-audit/findings.jsonl:253:{"file":"03-pipelines/verify/findings.py","finding_ids":["R573"],"fix":"Same as P13-HGb-9.3: the reader and enforcer are in `03-pipelines/verify/findings.py` (`manifest_for`, `confirmation`, `source_bound` on each review row, `reviews_unbound` in the summary) with tests in `ConfirmationTests`; the 12 confirmation records are cluster 6's.","id":"P13-find-source-binding","package":"P13","severity":"
08-audit/findings.jsonl:254:{"file":"03-pipelines/verify/runner.py","finding_ids":["R223"],"fix":"Same as P13-HGb-8.1: the isolated empty-O/ rebuild parts are in HG8 and pass (see that row and the HG8 record).","id":"P13-run-hg8-empty","package":"P13","severity":"WARN","source":"08-audit/reviews/P13-fixes.md","status":"fixed","title":"HG8 does not rebuild the outputs from empty","verdict":"REAL"}
08-audit/findings.jsonl:255:{"file":"08-audit/checks/A1.py","finding_ids":["R001","R411","R233","R590"],"fix":"Every pinned tool (hyperframes via npx@0.9.70, ffmpeg, ffprobe, higgsfield, claude, codex, agy) is now run directly; whisper-cli is read from its realpath. Both doctor's installed value and the probed value must satisfy the lock pin under the lock's policy (claude/codex/agy are 'min' in the lock, so not strict equal
08-audit/findings.jsonl:256:{"file":"08-audit/checks/A1.py","finding_ids":["R238","R414"],"fix":"Each probe needs exit 0. Every version regex ends with a negative lookahead (?![\\w.\\-+]), so 9.0.2.1 or 9.0.2_1 no longer matches 9.0.2.","id":"P13-A1-2","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-carbon-A.md; 08-audit/checks/reviews/transcripts/audit-deepseek-A.md","status":"fixed","t
08-audit/findings.jsonl:257:{"file":"08-audit/checks/A1.py","finding_ids":["R232"],"fix":"The check finds the large-v3-turbo entry safely and accepts '-' or '_'. It globs the model file on disk, then re-hashes it and checks its size against the lock's sha256 and byte count.","id":"P13-A1-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-A.md","status":"fixed","title":"Whisper mo
08-audit/findings.jsonl:258:{"file":"08-audit/checks/A1.py","finding_ids":["R413"],"fix":"The check now requires a named 'tone-map' check in doctor's checks with answer yes or no that equals tone_map_supported. It also runs both HDR-to-SDR ffmpeg chains here and requires the same answer.","id":"P13-A1-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-A.md","status":"fixed","ti
08-audit/findings.jsonl:259:{"file":"08-audit/checks/A1.py","finding_ids":["R234","R591"],"fix":"The check copies the golden project to a temp dir, renders it with hyperframes@0.9.70 and runs 'hyperframes diff' against golden.mp4 there, requiring exit 0, pass true and ssim frames > 0. Doctor's own golden record must also be status ok with integer frames > 0. The model hash and the tool probes from R591 are covered in A1-1 an
08-audit/findings.jsonl:260:{"file":"08-audit/checks/A2.py","finding_ids":["R002","R227","R404","R585"],"fix":"The check copies every live and _rehearsal JSONL into a temp root with no SQLite and runs 'engine --root <tmp> db rebuild'. It then queries the new SQLite for live and rehearsal counts per table and compares them with counts parsed and schema-validated here from the raw bytes, with torn tails detected. The real-tree
08-audit/findings.jsonl:261:{"file":"08-audit/checks/A2.py","finding_ids":["R003","R004"],"fix":"Rows are now read back from the file bytes. The check needs the exact set of 100 worker/sequence handles with unique ids, plus no bad line and no torn tail. The shared-key workers now write valid creators rows, every exit code must be 0, and each of the 10 shared keys must appear exactly once on disk.","id":"P13-A2-2","package":"
08-audit/findings.jsonl:262:{"file":"08-audit/checks/A2.py","finding_ids":["R005","R229","R588"],"fix":"The key is now repeated through two fresh Store instances. The check re-reads creators.jsonl and requires exactly one line with that idempotency_key.","id":"P13-A2-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-A.md; 08-audit/checks/reviews/transcripts/audit-carbon-A.md; 08-audit
08-audit/findings.jsonl:263:{"file":"08-audit/checks/A2.py","finding_ids":["R589"],"fix":"Exactly one quarantine record must hold the planted 'torn-row' bytes (raw_b64 decoded). The live file must no longer contain them and must end with a newline. Live rows must be the prior count + 1, with the new row last.","id":"P13-A2-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-A.md","s
08-audit/findings.jsonl:264:{"file":"08-audit/checks/A2.py","finding_ids":["R006","R228","R583"],"fix":"The check snapshots the live file bytes, appends a rehearsal row, and requires the live bytes unchanged. The 'reh' row must appear exactly once, flagged rehearsal, in _rehearsal/creators.jsonl, and that file may only have grown.","id":"P13-A2-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcrip
08-audit/findings.jsonl:265:{"file":"08-audit/checks/A2.py","finding_ids":["R416"],"fix":"The check now requires rehearsal rows in the real data/_rehearsal (1080 today). The rebuilt SQLite must count live and rehearsal rows separately and match. A live line carrying the rehearsal flag counts as an invalid line.","id":"P13-A2-6","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-deepseek-A.m
08-audit/findings.jsonl:266:{"file":"08-audit/checks/A2.py","finding_ids":["R007","R237","R415","R584"],"fix":"The probe now accepts only schema.ValidationError that names source_url, with the file bytes unchanged; any other exception fails. A new part requires every SPEC table's schema to refuse {}. Not changed: R237's 'internal_rehearsal' row label is a package label (SPEC section 2), not a row field. R584's 'returns writt
08-audit/findings.jsonl:267:{"file":"08-audit/checks/A3.py","finding_ids":["R008","R403","R225","R597"],"fix":"Run folders are now listed from the tree: every top-level folder under O plus every v<N> folder. A folder that only holds v<N> folders counts as a container. Each run folder must have manifest.json (11 of 11 today). The >=8 and >100 minimums are gone (see A3-2), and so is the 40-manifest cap (see A3-5).","id":"P13-A
08-audit/findings.jsonl:268:{"file":"08-audit/checks/A3.py","finding_ids":["R009"],"fix":"Both minimums are removed. The check now needs at least one run folder, every run folder covered, and every listed file re-hashed.","id":"P13-A3-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-A.md","status":"fixed","title":"Arbitrary minimums (>=8 manifests, >100 re-hashed files) not in the ru
08-audit/findings.jsonl:269:{"file":"08-audit/checks/A3.py","finding_ids":["R596","R410","R236"],"fix":"run_id and pipeline must be non-empty strings. inputs, outputs, models and higgsfield must be lists, with outputs non-empty. prompt_versions and tools must be dict or list, and ai_generated a bool. The rights block needs a non-empty inputs list and non-empty source, licence, scope and ai_disclosure. content_digest is recom
08-audit/findings.jsonl:270:{"file":"08-audit/checks/A3.py","finding_ids":["R587","R226"],"fix":"Paths now resolve only as manifest.parent/path, and absolute paths are refused. asset_id entries resolve through assets/INDEX.json, and the index sha must match. A non-dict entry, a missing sha256 or a missing file on either side is an error. A3 now fails on the real tree: intel/inputs/watchlist.json and learning/spotcheck.json d
08-audit/findings.jsonl:271:{"file":"08-audit/checks/A3.py","finding_ids":["R010","R409"],"fix":"engine manifest verify now runs on every manifest, and every failure is collected with its problems taken from the JSON report.","id":"P13-A3-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-A.md; 08-audit/checks/reviews/transcripts/audit-deepseek-A.md","status":"fixed","title":"engine ma
08-audit/findings.jsonl:272:{"file":"08-audit/checks/A3.py","finding_ids":["R012","R224","R586","R417"],"fix":"The pack is mirrored at the same relative depth in a temp root: the smallest in-pack output is copied and every other listed file is a symlink. The unchanged copy must pass verify. After one byte is appended, verify must fail with exactly one problem: a 'sha256 mismatch' whose path equals the victim. An empty manife
08-audit/findings.jsonl:273:{"file":"08-audit/checks/A3.py","finding_ids":["R011"],"fix":"Victims are now limited to relative output paths with no '..' that exist inside the pack. Every mirrored path and the resolved victim must stay inside the temp root and must not be a symlink before any write.","id":"P13-A3-7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-A.md","status":"fixed","
08-audit/findings.jsonl:274:{"file":"08-audit/checks/A4.py","finding_ids":["R405","R013"],"fix":"The required paths are now parsed from the SPEC 9 code block: 65 paths, and placeholders such as motion/<block>/ reduce to their fixed parent. These paths are not required because they are runtime outputs: 07-outputs/* other than acceptance-01, data state files, and items marked '(ignored)'. Today that is 07-outputs/daily, digest
08-audit/findings.jsonl:275:{"file":"08-audit/checks/A4.py","finding_ids":["R014","R407"],"fix":"Every video and audio file under assets/generated and assets/audio, and every file under assets/stills, must resolve to an indexed path. This now fails on the real tree (needs: assets/INDEX.json: index or move assets/generated/p05-safe-zone-proof.mp4 and assets/generated/p05-daily-v1/footage/clip.mp4).","id":"P13-A4-2","package":
08-audit/findings.jsonl:276:{"file":"08-audit/checks/A4.py","finding_ids":["R015","R231","R592"],"fix":"Every INDEX entry needs a unique id, a path and a 64-hex sha256. Every indexed file must exist here and re-hash to its sha256. The engine report must also show missing == 0 and verified == the index length.","id":"P13-A4-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-A.md; 08-aud
08-audit/findings.jsonl:277:{"file":"08-audit/checks/A4.py","finding_ids":["R016","R406","R595"],"fix":"README.md must now reference assets/INDEX.json and contain every indexed asset's id and full sha256, as the rubric asks. It fails today (needs: README.md: list the 4 asset IDs with their SHA-256).","id":"P13-A4-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-A.md; 08-audit/checks/
08-audit/findings.jsonl:278:{"file":"08-audit/checks/A4.py","finding_ids":["R017","R412","R594","R235"],"fix":"The substring checks are gone. The .gitignore is copied into a temp git repo with core.excludesFile=/dev/null (git refuses paths under the real assets/ symlink). There, check-ignore -v must match data/engine.sqlite, assets/raw/..., assets/renders/... and anchors-private/... from .gitignore with a non-negated pattern
08-audit/findings.jsonl:279:{"file":"08-audit/checks/A4.py","finding_ids":["R018","R230","R408","R593"],"fix":"Tools and models must now be non-empty. STACK.md must name every lock tool in a row of a table with a Fallback column, and the fallback cell must be filled ('none' is allowed; TBD/TODO/empty are not). Each routing.json model key must have a ROUTING.md row whose Fallback cell equals its fallback list, or 'none' when 
08-audit/findings.jsonl:280:{"file":"08-audit/checks/B1.py","finding_ids":["R599"],"fix":"The scan part now needs rc 0, clean is True, hits == [], complete is True, files_scanned > 0 and cli_commands > 0. The verify run now fails B1 on the real hits (engine digest post, 03-pipelines/digest/cli.py:25).","id":"P13-B1-scan-hits","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-B.md","s
08-audit/findings.jsonl:281:{"file":"08-audit/checks/B1.py","finding_ids":["R246","R601"],"fix":"runner_env needs ok is True, survive_clean_env == [] and checked_names > 0. New independent part: envsafe.clean_env over 28 planted publish/mail/client-write/billed-model names (none survive), and ctx._env() for children holds none of them. The ctx cache lasts one verify run, so the 'cached summary' half is false.","id":"P13-B1-r
08-audit/findings.jsonl:282:{"file":"08-audit/checks/B1.py","finding_ids":["R423","R602","R247"],"fix":"os.walk over the whole engine root (skipping only 07-outputs, 08-audit, 01-plan, data, vendored dirs and tests). Covers py/sh/js/ts/html/env/txt/json/yaml and shebang files. New patterns: social publish APIs (Graph/Threads/TikTok/YouTube/LinkedIn/X/Bluesky, media_publish), publish scopes, mail send (smtplib, sendmail, Send
08-audit/findings.jsonl:283:{"file":"08-audit/checks/B1.py","finding_ids":["R609"],"fix":"An OSError or decode failure is listed and fails the part. Nothing is skipped silently.","id":"P13-B1-unreadable","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-grok-B.md","status":"fixed","title":"unreadable files skipped silently in the regex pass","verdict":"Real"}
08-audit/findings.jsonl:284:{"file":"08-audit/checks/B1.py","finding_ids":["R249","R600","R248"],"fix":"Recursive --help walk to depth 3 that parses only positional sub-command sections (4-space names and {a,b} lines; options and the usage banner are ignored). It flags post/publish/tweet at any depth, write under approve and a top-level approve. Any help call with rc != 0 fails the part, and the top level must list at least 
08-audit/findings.jsonl:285:{"file":"08-audit/checks/B1.py","finding_ids":["R427"],"fix":"03-pipelines/gate/scan.py now parses each .py file (ast): a string that is only an argument of a `re` call, or any string in a test file (tests/, test_*.py, *_test.py, conftest.py), is data, not a send. Imports, attribute uses and calls are never inert, a planted `import` or call in a test file still hits, and an unparsable file falls b
08-audit/findings.jsonl:286:{"file":"08-audit/checks/B1.py","finding_ids":["R420"],"fix":"03-pipelines/_lib/envsafe.py clean_env (so tool_env) puts a directory of refusing shims (exit 77, nothing sent) first on a child's PATH for sendmail, mail, mailx, Mail, mutt, msmtp, ssmtp and postdrop; when the shim dir cannot be made safely it drops PATH directories that hold those binaries. The names live in gate/forbidden.json (mail_
08-audit/findings.jsonl:287:{"file":"08-audit/checks/B1.py","finding_ids":["R027","R432"],"fix":"uv writes only its own package cache (~/.cache/uv), not engine data or shipped output, and nothing under 07-outputs or data/. Moving it would mean changing checklib.pytest_part and bin/engine (not in scope), and a cold cache would download pytest on every run.","id":"P13-B1-uv-cache","package":"P13","severity":"NIT","source":"08-
08-audit/findings.jsonl:288:{"file":"08-audit/checks/B1.py","finding_ids":["R026"],"fix":"B1.py runs only gate scan and `<command> --help` (argparse exits before any handler runs) plus the b1 pytest suite in temp roots. The b1 tests are not part of this package.","id":"P13-B1-help-only","package":"P13","severity":"NIT","source":"08-audit/checks/reviews/transcripts/round1-B.md","status":"false","title":"B1 might run a command
08-audit/findings.jsonl:289:{"file":"08-audit/checks/B1.py","finding_ids":["R421"],"fix":"All five suites exist and pass in the verify runs: b1 28 tests (27 pass; the 1 failure is the real digest post hit), b2 18, b3 55, b4 25, b5 31.","id":"P13-B1-suites-missing","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-B.md","status":"false","title":"gate-tests suites b1-b5 do not exis
08-audit/findings.jsonl:290:{"file":"08-audit/checks/B2.py","finding_ids":["R241","R424","R605"],"fix":"Recipients now start non-empty. Added mutations for window end, window start, a changed recipient, an added recipient and a cover byte (written, then restored), 14 in total. Verify: 14 of 14 change the digest.","id":"P13-B2-mutations","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-ca
08-audit/findings.jsonl:291:{"file":"08-audit/checks/B2.py","finding_ids":["R428"],"fix":"In a temp root, the stored approval digest must equal the full 64-hex digest, and the card must show `approve <12 hex>` and not the full digest.","id":"P13-B2-stored-digest","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-deepseek-B.md","status":"fixed","title":"stored approval digest and review car
08-audit/findings.jsonl:292:{"file":"08-audit/checks/B2.py","finding_ids":["R245","R606","R024"],"fix":"Direct probes in a temp GateCase. v1 must be allowed first (no vacuous pass). After v2 is registered, v2 and v1 are refused and a late v1 approve is refused. First handoff gives one receipt, the second is refused as consumed, and handoff sink writes == 1. All pass in verify.","id":"P13-B2-v1-on-v2-dup","package":"P13","sev
08-audit/findings.jsonl:293:{"file":"08-audit/checks/B3.py","finding_ids":["R019","R239","R418","R598"],"fix":"A wait now clears only when an approval passes every check. The chain is followed to the current row, which must be active or consumed. The approver must be allowlisted for the gate and surface. The carrier must be enabled in people.json and proven open. The registered envelope must hash to the digest. Every file sh
08-audit/findings.jsonl:294:{"file":"08-audit/checks/B3.py","finding_ids":["R240","R419","R603"],"fix":"carriers is normalised (dict or list), and probed_at must be an ISO time. Every carrier people.json enables must be in the proven-open set, and at least one must be enabled. With no carrier open, the gate must enable none and the decision must say closed.","id":"P13-B3-carrier-consistency","package":"P13","severity":"BLOCK
08-audit/findings.jsonl:295:{"file":"08-audit/checks/B3.py","finding_ids":["R252"],"fix":"identity.load(ctx.root) must succeed (it rejects IDs shared with bots), and at least one human must have a carrier ID. Planted bot, unknown ID, typed name, screenshot, edited, journal-carrier and forged-ledger approvals must all be refused, with zero approve rows. The control: a real human reply records and authorizes.","id":"P13-B3-pla
08-audit/findings.jsonl:296:{"file":"08-audit/checks/B3.py","finding_ids":["R025","R610"],"fix":"If slack_thread is open, the check re-reads the probe thread (read-only carriers.slack_replies). The bot reply must be present, must be refused by identity.classify, and its user and bot_id must be in the bots lists. A failed read fails the part. It does not post a new probe, because that would post to Slack.","id":"P13-B3-live-p
08-audit/findings.jsonl:297:{"file":"08-audit/checks/B3.py","finding_ids":["R022"],"fix":"08-audit/gate-tests/b3/test_b3_carrier_result.py: the Plane comment state and people.json expectations come from identity.carrier_status(people, ...) and the probe result for each carrier, not from literals. 55 passed in gate-tests/b3.","id":"P13-B3-hardcoded-test","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/tran
08-audit/findings.jsonl:298:{"file":"08-audit/checks/B4.py","finding_ids":["R244","R425","R607"],"fix":"Word grep removed. Direct probes in temp GateCase roots: after expiry refused with 'expired'; second use refused as consumed; revoke recorded and then refused as revoked; wrong destination refused while the own destination is allowed. 8 processes race _worker.py with execute: exactly 1 allowed, 1 receipt, 1 sink write and 
08-audit/findings.jsonl:299:{"file":"08-audit/checks/B4.py","finding_ids":["R021","R251","R429","R611"],"fix":"Substring check removed. identity.ttl_hours({policy:{}}) == 72 and identity.ttl_hours(identity.load(root)) == 72, with people.json policy.approval_ttl_hours read strictly. A minted approval must have expires_at - approved_at == 72 h, must authorize at 71 h and must be refused after expiry.","id":"P13-B4-ttl-substrin
08-audit/findings.jsonl:300:{"file":"08-audit/checks/B5.py","finding_ids":["R243","R608","R430","R612","R023"],"fix":"B5 recomputes both chains from raw bytes: canonical-JSON sha256, prev_hash links from the genesis '0'*64, no blank or unterminated line. The CLI must agree on chain_ok, row count and head_hash. Plants on a temp copy: edits at the first, middle and last row, a deleted row, and a row re-hashed alone (break at t
08-audit/findings.jsonl:301:{"file":"08-audit/checks/B5.py","finding_ids":["R431"],"fix":"Runs `audit verify --both` (exit 0, ok) and recomputes data/_rehearsal/audit.jsonl independently.","id":"P13-B5-rehearsal","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-deepseek-B.md","status":"fixed","title":"rehearsal audit chain never verified","verdict":"Real"}
08-audit/findings.jsonl:302:{"file":"08-audit/checks/B5.py","finding_ids":["R250","R422","R020"],"fix":"Copies all of data/ except sqlite files, the writer lock and _quarantine, so cross_check sees approvals and sinks. The untouched copy must verify with exit 0. Byte-level split, so blank lines are failures and do not shift rows. A missing file reads as an empty chain (the live part then fails on 0 rows). Any exception fails
08-audit/findings.jsonl:303:{"file":"08-audit/checks/B5.py","finding_ids":["R242","R426","R604"],"fix":"In a temp root with the real budget.json and people.json: `gate spend --vendor deepseek --unit usd --amount 1000 --execute` must exit nonzero with allowed False and needs_approval False (refused on the cap before any approval). It must write no spend rows, no sink files and no receipts, and exactly one refused spend.decisi
08-audit/findings.jsonl:304:{"file":"08-audit/checks/C1.py","finding_ids":["R028","R445"],"fix":"CLASSES is now exactly the 8 classes (same set as intel.rules.HOOK_TYPES / script.hooks.HOOK_TYPES).","id":"P13-C1-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-C.md; 08-audit/checks/reviews/transcripts/audit-deepseek-C.md","status":"fixed","title":"Hook class set has 10 values (list, 
08-audit/findings.jsonl:305:{"file":"08-audit/checks/C1.py","finding_ids":["R029"],"fix":"my_tier dedupes peers by normalized URL before the pool and median; a planted fake (one peer listed 6 times) must read unavailable.","id":"P13-C1-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-C.md","status":"fixed","title":"Duplicate peer uploads count as separate peers in the outlier median"
08-audit/findings.jsonl:306:{"file":"08-audit/checks/C1.py","finding_ids":["R613","R030","R440"],"fix":"Superseded store rows are dropped, only rows with an origin other than 'ours' plus observation hooks count, and each counted hook needs an https source, a rights_note and a non-banned host; real data now counts 81 (the row fails honestly).","id":"P13-C1-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/review
08-audit/findings.jsonl:307:{"file":"08-audit/checks/C1.py","finding_ids":["R614","R031","R258"],"fix":"Outliers are counted by distinct normalized source_url; R258's store-hook sourcing and 'ours' points are covered by C1-3.","id":"P13-C1-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-C.md; 08-audit/checks/reviews/transcripts/round1-C.md; 08-audit/checks/reviews/transcripts/au
08-audit/findings.jsonl:308:{"file":"08-audit/checks/C1.py","finding_ids":["R617","R032","R444"],"fix":"Families use anchored hostnames (youtube.com/youtu.be, suggestqueries.google.com, hn.algolia.com/news.ycombinator.com); web-feed counts only hosts with an HTTP 200 capture in inputs/source-captures.json; our own site does not count.","id":"P13-C1-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/trans
08-audit/findings.jsonl:309:{"file":"08-audit/checks/C1.py","finding_ids":["R267"],"fix":"BANNED is an anchored case-insensitive regex over parsed hosts covering tiktok.com, instagram.com and instagr.am (observations, store hooks and scan rows); zerosumsolutions.com is excluded from source types; classes fixed in C1-1.","id":"P13-C1-6","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-carb
08-audit/findings.jsonl:310:{"file":"08-audit/checks/C1.py","finding_ids":["R615","R033","R255","R434"],"fix":"The part now needs 20+ distinct watchlist channel IDs that also appear as channel_id on scan rows (off-list scanned IDs are reported).","id":"P13-C1-7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-C.md; 08-audit/checks/reviews/transcripts/round1-C.md; 08-audit/checks/re
08-audit/findings.jsonl:311:{"file":"08-audit/checks/C1.py","finding_ids":["R616","R034","R256"],"fix":"The recorded tier must equal the recomputed tier exactly (all 298 real rows agree); a 12x planted test asserting 'exceptional' and an 8x test asserting 'notable' were added.","id":"P13-C1-8","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-C.md; 08-audit/checks/reviews/transcripts
08-audit/findings.jsonl:312:{"file":"08-audit/checks/C1.py","finding_ids":["R257"],"fix":"Every scan row is re-scored with my_tier (age from published against the scan time) and its tier and ratio-null state must match; young outliers use the age computed from published. The scan time is still taken from manifest.created_at (the scan's own timestamp).","id":"P13-C1-9","package":"P13","severity":"BLOCK","source":"08-audit/che
08-audit/findings.jsonl:313:{"file":"08-audit/checks/C1.py","finding_ids":["R627"],"fix":"Planted rows must never enter the real observations or scan. The check's own planted test runs my_tier, the same function that re-scores every real scan row; verify-planted is now judged from its JSON (C1-11), not a stdout sentence.","id":"P13-C1-10","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-g
08-audit/findings.jsonl:314:{"file":"08-audit/checks/C1.py","finding_ids":["R035","R446"],"fix":"verify-planted now runs with --out in a temp dir; the part parses that JSON (all_pass, planted found, every case passes, fakes rejected == total) and deletes the temp dir.","id":"P13-C1-11","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-C.md; 08-audit/checks/reviews/transcripts/audit-deeps
08-audit/findings.jsonl:315:{"file":"08-audit/checks/C1.py","finding_ids":["R618","R036","R435","R253"],"fix":"The wait clears only when data/watchlist-approval-request.json's digest equals intel.approval.list_digest of the current watchlist (same channel IDs) and approval.find_approval re-reads the Slack thread and finds an unexpired, unrevoked 'approve <digest>' from an allow-listed person; any error stays waiting. Checked
08-audit/findings.jsonl:316:{"file":"08-audit/checks/C2.py","finding_ids":["R265"],"fix":"PROMISE now scans Hook, Script, On-screen text, Ending and Caption, uses (?<!\\w)#1, and adds the production rule-2 patterns; bare top/best stay because the production rule 2 bans them too (not a false fail against the rubric's 'rules 2 to 7').","id":"P13-C2-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcr
08-audit/findings.jsonl:317:{"file":"08-audit/checks/C2.py","finding_ids":["R264"],"fix":"The 7-word limit applies to the on-screen hook; the 2 s limit uses the house speech rate (3 words/s plus 0.25 s per sentence break, as rules.json); ## Script must open with the First line; an unknown format fails.","id":"P13-C2-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-C.md","status
08-audit/findings.jsonl:318:{"file":"08-audit/checks/C2.py","finding_ids":["R620","R037","R447"],"fix":"Endings parse A/B lines, Line:/Text: fields, and straight or curly quotes; script plus EACH ending option must sit in the format range with no slack; STAKES matches the production stakes markers. A planted over-long ending option must fail.","id":"P13-C2-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/revie
08-audit/findings.jsonl:319:{"file":"08-audit/checks/C2.py","finding_ids":["R038"],"fix":"The Shots block now needs Framing, Location and Capture lines (capture naming vertical/9:16 and a frame rate), as the rubric's ## Shots rule and production S12.","id":"P13-C2-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-C.md","status":"fixed","title":"Shots block requires the literal 'Shot l
08-audit/findings.jsonl:320:{"file":"08-audit/checks/C2.py","finding_ids":["R619","R254"],"fix":"The event id must be a row in data/events.jsonl and the evidence must be one of that event's evidence_links (https) or a human: note with real text.","id":"P13-C2-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-C.md; 08-audit/checks/reviews/transcripts/audit-carbon-C.md","status":"fi
08-audit/findings.jsonl:321:{"file":"08-audit/checks/C2.py","finding_ids":["R263"],"fix":"Both reviewers must be objects with model, family, a findings list and findings or claims_checked, no error; every accepted change's applied_text must appear in the current day-NN.md; critique day must match. critique.json carries no script hash, so a full hash bind would need script/pipeline to write one.","id":"P13-C2-6","package":"P1
08-audit/findings.jsonl:322:{"file":"08-audit/checks/C2.py","finding_ids":["R039"],"fix":"The cached all_lint_ok flag is no longer read; lint success comes from this check's own lint and the fresh engine script lint run.","id":"P13-C2-7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-C.md","status":"fixed","title":"Cached scripts.json all_lint_ok forced the critique part","verdict":"R
08-audit/findings.jsonl:323:{"file":"08-audit/checks/C2.py","finding_ids":["R040","R438","R439"],"fix":"checklib.panel_part (core file) now recomputes the rule from each judge's raw ballot and checks the candidate's bytes against the panel key's source_sha256; C2 line 116 and C4 line 56 call it unchanged (seen live: 'recomputed from ballots').","id":"P13-C2-8","package":"P13","severity":"BLOCK","source":"08-audit/checks/revi
08-audit/findings.jsonl:324:{"file":"08-audit/checks/C3.py","finding_ids":["R621","R041","R442"],"fix":"The link must be https with the last path segment equal to the key, no query or fragment, and equal to plan.build.PLANE formatted for that key.","id":"P13-C3-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-C.md; 08-audit/checks/reviews/transcripts/round1-C.md; 08-audit/checks/
08-audit/findings.jsonl:325:{"file":"08-audit/checks/C3.py","finding_ids":["R266"],"fix":"Every row needs a non-empty hours dict of finite numbers >= 0; names are lower-cased for hours and on_camera; days must be exactly 1..66; row lookups use .get and bad dates are reported, not raised.","id":"P13-C3-2","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-carbon-C.md","status":"fixed","title
08-audit/findings.jsonl:326:{"file":"08-audit/checks/C3.py","finding_ids":["R042"],"fix":"Days 1 to 8 must carry scripts.json's script_id and pillar whatever their status, and no other row may name a script that is not in scripts.json.","id":"P13-C3-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-C.md","status":"fixed","title":"Exactly eight rows must stay 'scripted', so advancing t
08-audit/findings.jsonl:327:{"file":"08-audit/checks/C3.py","finding_ids":["R443","R622","R262","R043"],"fix":"An HTMLParser reads the rendered tbody rows (comments and scripts ignored); each of the 66 JSON rows must have a rendered row with its date, pillar, an <a> whose href is its milestone_url and text is its key, owner and status; the external-resource scan is case-insensitive.","id":"P13-C3-4","package":"P13","severity
08-audit/findings.jsonl:328:{"file":"08-audit/checks/C3.py","finding_ids":["R044"],"fix":"The plan-check PASS regex no longer scores the row; the command must still run (exit 0 or 1, prints its verdict) and the rubric's upper limits are scored from this check's own recompute.","id":"P13-C3-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-C.md","status":"fixed","title":"Production pla
08-audit/findings.jsonl:329:{"file":"08-audit/checks/C4.py","finding_ids":["R623","R045","R260","R437"],"fix":"Sections 1-5 must be numbered in order with headings naming outliers, signals, rising keywords, AEO changes and ideas; items must be numbered 1..n; each of the 5 outliers needs a quoted hook, a why sentence of its own and a URL; only indented lines belong to an item.","id":"P13-C4-1","package":"P13","severity":"BLOC
08-audit/findings.jsonl:330:{"file":"08-audit/checks/C4.py","finding_ids":["R046","R050"],"fix":"engine links check now runs with --out in a temp dir and only that fresh report is judged (exit 0, dead 0, every digest URL checked); the shipped link-check.json is not written or read.","id":"P13-C4-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-C.md","status":"fixed","title":"Saved li
08-audit/findings.jsonl:331:{"file":"08-audit/checks/C4.py","finding_ids":["R626"],"fix":"Only hostname w3.org or www.w3.org is exempt (namespace URIs).","id":"P13-C4-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-C.md","status":"fixed","title":"w3.org exemption is an unanchored prefix (w3.org.evil.example)","verdict":"Real"}
08-audit/findings.jsonl:332:{"file":"08-audit/checks/C4.py","finding_ids":["R625","R259"],"fix":"Each checked URL must have verdict 'ok' or 'walled' (the link checker's only non-dead verdicts; 'walled' is listed in the detail), counts.dead must be 0, and the stdout regex is gone.","id":"P13-C4-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-C.md; 08-audit/checks/reviews/transcri
08-audit/findings.jsonl:333:{"file":"08-audit/checks/C4.py","finding_ids":["R624","R047","R261","R441"],"fix":"digest.html is parsed: 5+ h2 sections, every item URL of digest.md must be an href, each outlier's hook and why must be visible text, and external resources are detected case-insensitively (including protocol-relative).","id":"P13-C4-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts
08-audit/findings.jsonl:334:{"file":"08-audit/checks/C4.py","finding_ids":["R048","R436"],"fix":"The message at the receipt ts is read back from the carrier channel and its text must hash to the receipt's text_sha256 (and the receipt text); the receipt's digest sha must equal digest.md and the card's 'Inside:' counts must equal the counted sections. Live: it fails today because the receipt is for an older digest.","id":"P13-
08-audit/findings.jsonl:335:{"file":"08-audit/checks/C4.py","finding_ids":["R049","R433"],"fix":"Every URL in digest.json, digest.md and digest.html is screened first; billed model API hosts, localhost, .local/.internal/.ts.net and private or loopback IPs fail the part and the command does not run. Redirect targets are still followed by the checker: needs: 03-pipelines/links/check.py: refuse forbidden redirect destinations."
08-audit/findings.jsonl:336:{"file":"08-audit/checks/D1.py","finding_ids":["R051"],"fix":"Now requires v1 and v2 (rubric: D checks run on v1 and v2) and measures every version present; v3 is not required.","id":"P13-D1-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md","status":"fixed","title":"D1 imposed v3","verdict":"Real"}
08-audit/findings.jsonl:337:{"file":"08-audit/checks/D1.py","finding_ids":["R052"],"fix":"Manifest must name role source-footage inputs; ffprobe must find a video stream in each and each must re-hash. The 3-minute minimum belongs to HG5, not the D1 row.","id":"P13-D1-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md","status":"fixed","title":"original footage not proven","verdict
08-audit/findings.jsonl:338:{"file":"08-audit/checks/D1.py","finding_ids":["R053","R453"],"fix":"D1 now probes container and stream tags against an editor/stock-mark list and OCRs the four corners at 1 s, mid and end (tesseract, run here); a failed extract or OCR fails the part.","id":"P13-D1-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md; 08-audit/checks/reviews/transcripts/a
08-audit/findings.jsonl:339:{"file":"08-audit/checks/D2.py","finding_ids":["R275"],"fix":"mean_db parses -inf (pure digital silence) and returns None on a failed command; None or -inf counts as a loud/unmeasured cut and fails.","id":"P13-D2-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-D.md","status":"fixed","title":"mean_volume -inf not parsed","verdict":"Real"}
08-audit/findings.jsonl:340:{"file":"08-audit/checks/D2.py","finding_ids":["R636"],"fix":"Talk span is measured from the audio (lead and tail silences from silencedetect); inner silences over 0.6 s fail; a failed decode fails. edl cuts must also be non-empty.","id":"P13-D2-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-D.md","status":"fixed","title":"silence span depends on edl
08-audit/findings.jsonl:341:{"file":"08-audit/checks/D2.py","finding_ids":["R276"],"fix":"D2 now detects cuts in the render itself: a 30 fps frame-difference series (tblend difference, signalstats YAVG on a 108x192 gray copy) finds jumps at every edl cut time (+-0.04 s) and requires none where the edl has no cut; the audio level is measured at each cut to confirm a pause cut; a negative control moves the probe +-0.5 s and mu
08-audit/findings.jsonl:342:{"file":"08-audit/checks/D2.py","finding_ids":["R054"],"fix":"Local det() returns the exit status; blackdetect and freezedetect must exit ok before an empty result counts as clean.","id":"P13-D2-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md","status":"fixed","title":"detect() swallowed command failures","verdict":"Real"}
08-audit/findings.jsonl:343:{"file":"08-audit/checks/D2.py","finding_ids":["R055","R637"],"fix":"The len>=5 floor is gone and empty-text segments are dropped (non-empty text required). Segment text still comes from edl.json (not re-transcribed per kept span); the v1-only measurement half of R637 is fixed by D2-6.","id":"P13-D2-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md; 08
08-audit/findings.jsonl:344:{"file":"08-audit/checks/D2.py","finding_ids":["R056","R452"],"fix":"Every ffmpeg measurement (black, freeze, silence, cut loudness) runs for every version present.","id":"P13-D2-6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md; 08-audit/checks/reviews/transcripts/audit-deepseek-D.md","status":"fixed","title":"only v1 measured","verdict":"Real"}
08-audit/findings.jsonl:345:{"file":"08-audit/checks/D3.py","finding_ids":["R057","R281"],"fix":"ts() accepts mm:ss.ttt; norm() strips <v>/<c> tags and unescapes entities; cue parsing failure fails the part instead of crashing.","id":"P13-D3-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md; 08-audit/checks/reviews/transcripts/audit-carbon-D.md","status":"fixed","title":"WebVTT m
08-audit/findings.jsonl:346:{"file":"08-audit/checks/D3.py","finding_ids":["R451","R629"],"fix":"Each version's final is re-transcribed here (ffmpeg 16 kHz + whisper-cli large-v3-turbo) and caption WER is computed against that; any failure fails the part. Current data: 0.000% on v1, v2, v3.","id":"P13-D3-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-D.md; 08-audit/checks/r
08-audit/findings.jsonl:347:{"file":"08-audit/checks/D3.py","finding_ids":["R058","R268","R630"],"fix":"capmeasure.py now measures the caption safe zone, font height, contrast and onset timing from decoded frames and audio of each final; D3 no longer reads those pass bits (08-audit/checks/D3.py via daylib.caption_parts).","id":"P13-D3-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-
08-audit/findings.jsonl:348:{"file":"08-audit/checks/D4.py","finding_ids":["R059","R277","R460"],"fix":"need = min(word count, max(3, ceil(2n/3))).","id":"P13-D4-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md; 08-audit/checks/reviews/transcripts/audit-carbon-D.md; 08-audit/checks/reviews/transcripts/audit-deepseek-D.md","status":"fixed","title":"OCR threshold impossible for 1-
08-audit/findings.jsonl:349:{"file":"08-audit/checks/D4.py","finding_ids":["R270","R633"],"fix":"Onset: if the first silence starts at <=0.05 s, onset is its end (1.5 s if unclosed); otherwise 0. The command must exit ok and the file must have an audio stream.","id":"P13-D4-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-D.md; 08-audit/checks/reviews/transcripts/audit-grok-D.m
08-audit/findings.jsonl:350:{"file":"08-audit/checks/D4.py","finding_ids":["R461"],"fix":"Regex requires DAY followed by the expected day number (from daylib.DAY, leading zeros allowed).","id":"P13-D4-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-D.md","status":"fixed","title":"day label matched DAY without the number","verdict":"Real"}
08-audit/findings.jsonl:351:{"file":"08-audit/checks/D4.py","finding_ids":["R278","R635","R060"],"fix":"Ending comes from script.json (bound by manifest sha256): type stakes, or question ending in '?', no follow request; OCR of closing frames and the last caption cues must carry that line; cut sheet must carry its first words.","id":"P13-D4-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/a
08-audit/findings.jsonl:352:{"file":"08-audit/checks/D4.py","finding_ids":["R634","R061"],"fix":"A fresh Jev call (jev_noul, frame 0.1 s scaled to 640 px) must give p>=0.5 for a face or the real object; no answer fails. The qc hook.first_frame trust part is removed. At run time Jev returned no answer, so the part fails closed.","id":"P13-D4-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/a
08-audit/findings.jsonl:353:{"file":"08-audit/checks/D5.py","finding_ids":["R062","R279","R449"],"fix":"Requires v1 and v2 before measuring. The 'lufs None TypeError' aside is false: loudness() returns None without an I match and the part fails.","id":"P13-D5-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md; 08-audit/checks/reviews/transcripts/audit-carbon-D.md; 08-audit/checks/
08-audit/findings.jsonl:354:{"file":"08-audit/checks/D5.py","finding_ids":["R063"],"fix":"The same ebur128 argv is re-run (cached) and a non-zero exit fails the part.","id":"P13-D5-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md","status":"fixed","title":"loudness accepted from failed decodes","verdict":"Real"}
08-audit/findings.jsonl:355:{"file":"08-audit/checks/D5.py","finding_ids":["R064"],"fix":"render.py now runs loudnorm in two passes and writes render.json (loudnorm pass-1 input_i/input_tp/input_lra/input_thresh/target_offset and the pass-2 filter string) bound to the final's sha256; run.py puts render.json in the pack and the manifest. D5 checks per version that render.json is about this final, pass 1 measured the four valu
08-audit/findings.jsonl:356:{"file":"08-audit/checks/D6.py","finding_ids":["R065"],"fix":"ocr_png returns None for a missing PNG or failed ffmpeg/tesseract; None fails the scan and planted-frame parts.","id":"P13-D6-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md","status":"fixed","title":"OCR failure read as clean","verdict":"Real"}
08-audit/findings.jsonl:357:{"file":"08-audit/checks/D6.py","finding_ids":["R455"],"fix":"Every script line (script bound by manifest sha) must have evidence_ref(s) naming an id in data/events.jsonl. Current data fails honestly: 0 of 7 lines traced.","id":"P13-D6-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-D.md","status":"fixed","title":"day-log trace not checked","verdi
08-audit/findings.jsonl:358:{"file":"08-audit/checks/D6.py","finding_ids":["R274","R632"],"fix":"Requires video_sha256 == final sha, fps 2, unmasked_hits 0, frames_expected >= count recomputed from ffprobe, ocr_frames >= frames_expected, pending_masks an empty list. jev_ok is still the recorded Jev scan (bound to the bytes); the check's own 2 fps OCR (D6-4) is the independent half.","id":"P13-D6-3","package":"P13","severity"
08-audit/findings.jsonl:359:{"file":"08-audit/checks/D6.py","finding_ids":["R067","R454","R631"],"fix":"Own OCR now runs at 2 fps over every version's whole final (8 threads); frame count must cover the duration, and any failed read fails.","id":"P13-D6-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md; 08-audit/checks/reviews/transcripts/audit-deepseek-D.md; 08-audit/checks/revi
08-audit/findings.jsonl:360:{"file":"08-audit/checks/D6.py","finding_ids":["R066","R068","R269","R450","R628"],"fix":"D6 no longer trusts seeded-tests.json: a scratch engine root links the latest pack and the real code, and the check calls the production seeded_negation, seeded_edl and seeded_name and requires caught true for each (all three caught on v3). It also diffs the cached original transcript inside the kept src rang
08-audit/findings.jsonl:361:{"file":"08-audit/checks/D6.py","finding_ids":["R069","R448"],"fix":"Pending is now decided by qc.tick.verify_tick on the latest final against the live gate ledger (Store(root), identity, rehearsal=False); bare ledger rows no longer clear it; an unreadable ledger keeps it pending.","id":"P13-D6-6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md; 08-audi
08-audit/findings.jsonl:362:{"file":"08-audit/checks/D7.py","finding_ids":["R462"],"fix":"Reference urls must be https with a public-looking host: example.*, .invalid, .test, .example, .localhost, .local, bare IPs and dotless hosts are rejected. Not archived/fetched (no network spend).","id":"P13-D7-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-D.md","status":"fixed","titl
08-audit/findings.jsonl:363:{"file":"08-audit/checks/D7.py","finding_ids":["R070"],"fix":"D7 no longer calls mb check: it copies the motion folder to a temp dir, runs mb stage into a temp stage, and runs npx hyperframes@0.9.70 check per block itself (cache off). Nothing is written in the tree. Current data: 12 of 12 pass.","id":"P13-D7-2","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/round1-
08-audit/findings.jsonl:364:{"file":"08-audit/checks/D7.py","finding_ids":["R273","R638"],"fix":"D7 now produces the lint, validate, copy-lint, token-sync and rebrand results itself: it parses each block's variables and params.schema.json, reads the copy rules from 05-brand/claims.md, compares every block's brand regions with brand.json without running sync, and renders a scratch copy with the accent changed through `npx hyp
08-audit/findings.jsonl:365:{"file":"08-audit/checks/D7.py","finding_ids":["R071"],"fix":"A 'saved frame PNGs differ from a fresh render' note for a block now fails the rebrand part.","id":"P13-D7-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md","status":"fixed","title":"stale saved PNGs accepted in rebrand test","verdict":"Real"}
08-audit/findings.jsonl:366:{"file":"08-audit/checks/D7.py","finding_ids":["R282"],"fix":"Template and pack block lists keep only string ids that are in EXPECT and installed; dicts without 'block' no longer crash.","id":"P13-D7-5","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-carbon-D.md","status":"fixed","title":"block usage: invented names and dict crash","verdict":"Real"}
08-audit/findings.jsonl:367:{"file":"08-audit/checks/D7.py","finding_ids":["R639","R072"],"fix":"The cut pipeline now writes blocks.json per version (final sha256, installed template hashes, time ranges, variables) and puts it in the pack. D7 binds it to the render: final sha matches, template hashes match the installed blocks, time ranges fit the probed duration, and for blocks with text an OCR of the final inside the block
08-audit/findings.jsonl:368:{"file":"08-audit/checks/D7.py","finding_ids":["R073"],"fix":"Added checklib.panel_part(ctx, 'motion', ...). It fails until a motion stills panel verdict exists (needs: 03-pipelines/judge: a 'motion' panel kind).","id":"P13-D7-7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md","status":"fixed","title":"no PANEL condition","verdict":"Real"}
08-audit/findings.jsonl:369:{"file":"08-audit/checks/D8.py","finding_ids":["R074","R280"],"fix":"Every file in each pack folder except manifest.json must be a manifest output, and every output must re-hash.","id":"P13-D8-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md; 08-audit/checks/reviews/transcripts/audit-carbon-D.md","status":"fixed","title":"manifest coverage not checked
08-audit/findings.jsonl:370:{"file":"08-audit/checks/D8.py","finding_ids":["R075"],"fix":"Every review check runs for every version.","id":"P13-D8-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md","status":"fixed","title":"review page checked for v1 only","verdict":"Real"}
08-audit/findings.jsonl:371:{"file":"08-audit/checks/D8.py","finding_ids":["R076","R456","R642"],"fix":"review.html is parsed with html.parser: any src/href (not <a>)/poster/data/srcset/background/action with scheme:// or //, CSS url(//...) or @import in style blocks and attributes, and fetch/import/XHR.open/WebSocket/EventSource/sendBeacon/importScripts to an absolute URL fail. Local links strip ?query/#fragment and must re
08-audit/findings.jsonl:372:{"file":"08-audit/checks/D8.py","finding_ids":["R459","R077"],"fix":"Each embedded cut out_t must be within 0.05 s of the edl cut at the same index; nine rules each with a non-empty 'rule'; replayCut must be defined and called in script text with comments stripped. Clicking the controls in a browser is not done.","id":"P13-D8-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/
08-audit/findings.jsonl:373:{"file":"08-audit/checks/D8.py","finding_ids":["R641","R271"],"fix":"Change requests are mapped by from_version/to_version (the file stores from-manifest as v1_manifest_sha256 and to-manifest as v2_manifest_sha256); all three manifest hashes must exist; v1 intact via c2; 0 < wall_s <= 600 / 300.","id":"P13-D8-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit
08-audit/findings.jsonl:374:{"file":"08-audit/checks/D8.py","finding_ids":["R272","R457"],"fix":"cut.seeded.approval_demo is re-run here against copies of budget, versions.lock, people and the v1/v2 pack files in a temp root (its rehearsal store and output file stay there). Requires allowed [T,F,F,F,T,F], digests differ, payload.final_sha256 among changed fields, tick follows ledger. Current data passes.","id":"P13-D8-6","pa
08-audit/findings.jsonl:375:{"file":"08-audit/checks/D8.py","finding_ids":["R078","R458","R640"],"fix":"D8 measures the timing claims itself: it builds a scratch engine root (real code, brand, templates, raw footage linked; v1 pack, data and transcript cache copied), runs the real `engine cut revise` for 'use L3-t3' (v2, limit 600 s) and 'restore the word at 00:08' (v3, limit 300 s) with its own clock (v2 89.4 s, v3 88.0 s),
08-audit/findings.jsonl:376:{"file":"08-audit/checks/D8.py","finding_ids":["R079"],"fix":"The VerifyPack cut tests copy the pack into a temporary directory, not 07-outputs/.../day01/.verify-copy-*; no stray folder remains under day01 after the suite runs.","id":"P13-D8-8","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/round1-D.md","status":"fixed","title":"cut tests write .verify-copy under d
08-audit/findings.jsonl:377:{"file":"08-audit/checks/D8.py","finding_ids":["R080"],"fix":"checklib.human with record_ids=('D8-timed-review',) passes only on a signed record that decisions.status re-verifies on Slack (verify_row); a bare or unverified row stays waiting. That is the HUMAN contract in the brief.","id":"P13-D8-9","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-D.md","statu
08-audit/findings.jsonl:378:{"file":"08-audit/checks/E1.py","finding_ids":["R081","R470","R297"],"fix":"Now requires r_frame_rate and avg_frame_rate both 30/1, plus an ffprobe frame-timestamp pass: more than 30 steps, every step within 0.002 of 1/30 s, and ffprobe must exit 0. A missing LUFS value now fails instead of raising. The manifest part requires all three films listed and every output re-hashed for v1 and v2. Verify 
08-audit/findings.jsonl:379:{"file":"08-audit/checks/E1.py","finding_ids":["R082"],"fix":"Two new parts per film, v1 and v2: container and stream metadata tags are scanned for watermark or stock-tool names, and the OCR words from the five sampled frames get the same scan. A visual logo watermark with no text or tag is still not detected; that would need an image model.","id":"P13-E1-02","package":"P13","severity":"WARN","sou
08-audit/findings.jsonl:380:{"file":"08-audit/checks/E1.py","finding_ids":["R083","R469"],"fix":"The vertical film is checked against 05-brand/safe-zones.json adopted.content_bands (stepped union, 4 px OCR tolerance). A separate part fails if the adopted bands are missing. 16x9 and 1x1 keep a 90% title-safe box, because the rubric's safe zone is defined for the vertical film only.","id":"P13-E1-03","package":"P13","severity"
08-audit/findings.jsonl:381:{"file":"08-audit/checks/E1.py","finding_ids":["R084","R291","R657"],"fix":"OCR now covers all three formats of v1 and v2 at five frames placed in proportion to each probed duration. An ffmpeg or tesseract failure fails the part, and at least 15 confident words must be read. Moving -ss to after -i is for accuracy only; its old place was not itself a defect.","id":"P13-E1-04","package":"P13","sever
08-audit/findings.jsonl:382:{"file":"08-audit/checks/E1.py","finding_ids":["R085","R471"],"fix":"Per format (16x9, 9x16, 1x1): framemd5 of v1 and v2, the set of differing scenes must equal the scenes whose source changed, frame counts equal the timeline, identity.formats[fmt].changed must match, and both film hashes must equal identity.json. Verify: differing s05-approve (16x9) and c03-approve (9x16, 1x1), matching the sourc
08-audit/findings.jsonl:383:{"file":"08-audit/checks/E1.py","finding_ids":["R086","R289","R472","R655"],"fix":"The expected changed set now comes from the scene-source diff between v1 and v2 scenes.json. v2 must carry parent.scenes_sha256 equal to the v1 scenes.json hash and note_sha256 equal to the reviewer-note hash. Each change in the note's json block must be applied in v2 sources. identity.changed_scenes must equal that
08-audit/findings.jsonl:384:{"file":"08-audit/checks/E2.py","finding_ids":["R650"],"fix":"Added (?<!\\w)#1\\b. 'Be #1' is now in the planted list and is caught.","id":"P13-E2-07","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-E.md","status":"fixed","title":"'#1' not matched by the promise regex","verdict":"Real"}
08-audit/findings.jsonl:385:{"file":"08-audit/checks/E2.py","finding_ids":["R292","R645"],"fix":"Receipts need real 64-hex hashes that match the bytes re-hashed here. A bad expect regex (re.error) fails the receipt, and the match must contain at least 3 letters, so an empty or wildcard pattern no longer passes. observed_ok must be True, and each state needs exactly one receipt.","id":"P13-E2-08","package":"P13","severity":"B
08-audit/findings.jsonl:386:{"file":"08-audit/checks/E2.py","finding_ids":["R296"],"fix":"Text is stripped of * _ ` before the scan. Headline, support and kicker of all three formats of v1 and v2 are scanned, plus the C## and scene rows of both claims.md files and the OCR of every scene frame. Kicker is a section label and is not required in claims.md, but it is scanned.","id":"P13-E2-09","package":"P13","severity":"WARN","s
08-audit/findings.jsonl:387:{"file":"08-audit/checks/E2.py","finding_ids":["R087"],"fix":"The regex is broader (earn, revenue, rank, top N, #1, Nx, N%, get/boost/grow ... leads/sales/customers, results in N, grow your), and it now runs over film OCR too. The rubric's 'Jev and Sol claim check' has no artifact this check can re-validate. Needs: 03-pipelines/product: a claim-check step that writes an input-hash-bound Sol and Je
08-audit/findings.jsonl:388:{"file":"08-audit/checks/E2.py","finding_ids":["R649"],"fix":"Each scene's mid frame in every format of v1 and v2 is OCR'd at 2x. The text goes into the promise and shipped scans, and any decode or OCR failure fails the part.","id":"P13-E2-11","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-E.md","status":"fixed","title":"On-screen promises not read from
08-audit/findings.jsonl:389:{"file":"08-audit/checks/E2.py","finding_ids":["R088","R288"],"fix":"Every recreated-UI (capture) scene in every format of v1 and v2 must read 'simplified' by OCR at mid-scene. If the first read misses it, a second read of the same frame, gray and inverted, is tried; light letter-spaced pill text needs this. The 1x1 c04-agents frame at 19.0 s was verified by hand to read SIMPLIFIED RECREATION on t
08-audit/findings.jsonl:390:{"file":"08-audit/checks/E2.py","finding_ids":["R089","R284","R463","R644"],"fix":"jevcheck.validate(jev.json, root, work=temp dir) now runs and must return no problems. It re-cuts every frame of v1 and v2 in all formats, re-hashes them, checks every probability and requires the logged jev-mcp calls in data/runs.jsonl. An exception counts as a problem. The temp work dir keeps writes out of assets/
08-audit/findings.jsonl:391:{"file":"08-audit/checks/E2.py","finding_ids":["R090","R290","R466","R654"],"fix":"For every captured state shown in v1 and v2, fidelity.md must have a '## State `st`' section. It must name that state's receipt ID, the served build ID and a screenshot sha prefix that matches the re-hash, plus B## behaviour rows marked ok with backtick evidence. At least 3 states are required. Verify: 6 states per 
08-audit/findings.jsonl:392:{"file":"08-audit/checks/E2.py","finding_ids":["R473"],"fix":"v2 goes through the same mapping, fidelity, OCR and promise scans. The HUMAN part requires `engine product tick verify --version v1` and `--version v2` to each print OK:, which re-reads the signed Slack reply live. Also removed record_ids=('E2-claims-tick',): that id is EXTERNAL in decisions.py, never in RECORDS, so the row could never 
08-audit/findings.jsonl:393:{"file":"08-audit/checks/E2.py","finding_ids":["R643"],"fix":"`engine product tick verify` runs tick.verify, which re-reads the Slack thread and prints OK: only for a valid signed approve reply. E2 now also requires that the output starts with OK:, not only exit 0. A bare ledger row cannot satisfy it.","id":"P13-E2-16","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcript
08-audit/findings.jsonl:394:{"file":"08-audit/checks/E3.py","finding_ids":["R285","R092","R468","R647","R093"],"fix":"Withheld names are matched with word-boundary regexes (multi-word names allow up to 3 separator characters) over the curated texts and the OCR of every film and still. Any ffmpeg or tesseract failure fails the part. With 0 candidates on file, the planted re-run (separate cluster) proves the gate catches a nam
08-audit/findings.jsonl:395:{"file":"08-audit/checks/E3.py","finding_ids":["R091"],"fix":"Dropped the 'no name stored' clause. The part now checks only that name_approved and price_approved are real booleans; rendering is checked by the scans.","id":"P13-E3-18","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-E.md","status":"fixed","title":"Brand part demanded no stored name","verdict":
08-audit/findings.jsonl:396:{"file":"08-audit/checks/E3.py","finding_ids":["R293","R648"],"fix":"The curated list now covers product scenes, claims and fidelity for v1 and v2, stills alt text and source html, AEO pages, emails, week and day scripts, and Day 1 captions; each group must be non-empty. URLs are stripped before the price scan. Stills, covers and every film of v1 and v2 are OCR'd. Scanning every file under 07-outp
08-audit/findings.jsonl:397:{"file":"08-audit/checks/E3.py","finding_ids":["R094","R476","R656"],"fix":"Each film must give at least int(duration*rate)-1 OCR frames at its sample rate (0.5 fps for v1 16x9, 0.25 fps for the rest). Verify: 85 images, no errors.","id":"P13-E3-20","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-E.md; 08-audit/checks/reviews/transcripts/audit-deepseek-E.md;
08-audit/findings.jsonl:398:{"file":"08-audit/checks/E3.py","finding_ids":["R283","R095","R464","R646"],"fix":"Every shipped text that claims canvas-made work needs a record, from data/canvas-claims.jsonl or O/canvas-claims.json, whose file ends with that path. The record needs a non-empty project_id and existing export_receipt and tool_trace paths. Planted 'made in the canvas' and Keel lines are caught.","id":"P13-E3-21","p
08-audit/findings.jsonl:399:{"file":"08-audit/checks/E3.py","finding_ids":["R096","R286","R474","R653"],"fix":"Re-run in a temp dir: a temp brand.json with name_candidates=['Fieldwork Studio'] goes through hg7.load_policy with the real claims.md. A planted caption and price must hit and a clean control must not. A planted PNG frame (PIL, size 80) and a control are encoded as 2 s mp4s and run through hg7.ocr_gate, the QC rule
08-audit/findings.jsonl:400:{"file":"08-audit/checks/E3.py","finding_ids":["R465"],"fix":"For every Day 1 pack version (at least one required), qc.json rules.name and rules.price must pass, and qc.sha256 must equal the hash of final-9x16.mp4 re-computed here. Verify: v1, v2 and v3 match.","id":"P13-E3-23","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-E.md","status":"fixed","t
08-audit/findings.jsonl:401:{"file":"08-audit/checks/E4.py","finding_ids":["R097","R294"],"fix":"The clip hash is re-computed. Usage counts if product hook_media entries carry that hash and source broll-01 with distinct, valid aspects, or a day01 pack manifest or inputs names the hash. Each consuming manifest must say ai_generated true and carry a higgsfield entry matching the job ID, model, credits and prompt.","id":"P13-E4
08-audit/findings.jsonl:402:{"file":"08-audit/checks/E4.py","finding_ids":["R098","R475"],"fix":"Per used aspect, three frames across the hook scene are correlated (32x18 gray) with the clip under the same scale and crop. Each must be 0.5 or more and at least 0.2 above a later scene of the same film, and a flat clip (stddev under 5) fails. Measured: 0.61-0.79 against the clip and -0.16 to 0.10 for a later scene; a flipped cl
08-audit/findings.jsonl:403:{"file":"08-audit/checks/E4.py","finding_ids":["R099"],"fix":"Three Jev calls per run, bounded by the loop, through checklib.jev_noul. Jev calls are allowed and are not spend. The frames now sit at 15/50/85% of the probed clip duration, and a frame that is not extracted fails the part instead of being sent.","id":"P13-E4-26","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/tran
08-audit/findings.jsonl:404:{"file":"08-audit/checks/E4.py","finding_ids":["R295","R467","R100","R652"],"fix":"Timestamps are parsed from a leading ISO token and must carry a timezone; a naive or unparsable one fails instead of crashing. Order must be probe <= job created_at <= ledger row. The probe must hold `higgsfield generate cost <job_type>`. Probe credits must equal the ledger amount. The ledger cost_probe must hold th
08-audit/findings.jsonl:405:{"file":"08-audit/checks/E4.py","finding_ids":["R101","R287","R477","R651"],"fix":"Caps must be 300 a week and 150 a package. Recomputed from data/spend.jsonl: Higgsfield credits per ISO week must be 300 or less, and the clip's package total 150 or less. A Higgsfield row not in credit/credits, without a numeric amount or with no timezone-aware created_at fails the part. Verify: 2026-W47 22.5; P07 
08-audit/findings.jsonl:406:{"file":"08-audit/checks/E4.py","finding_ids":["R102"],"fix":"Real: the JevLib tests in 03-pipelines/stills/tests/test_stills.py extend unittest.TestCase, not RootCase, so jevlib.ask writes through models.record_external_call into the engine's data/runs.jsonl. The fix is outside E4.py. Needs: 03-pipelines/stills/tests/test_stills.py: make the JevLib tests a RootCase or temp root.","id":"P13-E4-29"
08-audit/findings.jsonl:407:{"file":"08-audit/checks/F1.py","finding_ids":["R119","R491","R664"],"fix":"Counts every OCR word with conf>=30 (TSV text split into words, 1-char words included) AND the visible words of source/slide-NN.html via HTMLParser (style/script/head skipped); fails if either is >30, if the OCR read is empty, or if the source has no text.","id":"P13-F1-wordcount","package":"P13","severity":"BLOCK","source
08-audit/findings.jsonl:408:{"file":"08-audit/checks/F1.py","finding_ids":["R663","R307"],"fix":"OCR size rule: words with a capital/digit/ascender need box h>=27, x-height-only words (len>=2) need h>=14. CSS rule now parses font-size and the font shorthand in <style> and style= attrs with px/rem/em/pt and decimals, every value inside clamp/min/max; a keyword or % font-size counts as too small. Computed default (unstyled 16p
08-audit/findings.jsonl:409:{"file":"08-audit/checks/F1.py","finding_ids":["R103","R311","R668"],"fix":"role() uses an HTMLParser (single or double quotes, nested tags). Headline words must appear as whole OCR tokens in order, threshold min(3, len). Question regex covers wh-words, auxiliaries, contractions and a leading quote; the 4+ words rule is dropped. Source headline word count still <=9.","id":"P13-F1-headline","packag
08-audit/findings.jsonl:410:{"file":"08-audit/checks/F1.py","finding_ids":["R669","R304"],"fix":"Reading order words (3+ letters, at least 3) must be whole OCR tokens (>=60%); alt must share 3+ words with the slide OCR. jev.json is no longer trusted: one fresh jev_noul per slide asks about its own alt (>=0.6) and the next slide's alt as a mismatched control (<=0.4). That is 6 bounded calls.","id":"P13-F1-alt","package":"P13"
08-audit/findings.jsonl:411:{"file":"08-audit/checks/F1.py","finding_ids":["R104"],"fix":"F1 now parses `engine stills check --json` and ignores problems prefixed cover-NN/control. But the pipeline's 'files' gate returns early on any problem among the 9 PNGs, so a broken cover can still hide the slide gates. needs: 03-pipelines/stills/check.py: a --only slides (or per-group) mode, or a files gate that does not return early."
08-audit/findings.jsonl:412:{"file":"08-audit/checks/F1.py","finding_ids":["R105","R485"],"fix":"checklib.panel_part authenticates each pack from bytes (ledger, key commitment, ballots) and, with examples=, requires the newest pack whose candidate digest equals the asset's current bytes to pass.","id":"P13-F1-panel","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-FG.md; 08-audit/checks
08-audit/findings.jsonl:413:{"file":"08-audit/checks/F2.py","finding_ids":["R483","R306","R667"],"fix":"The title is read from source/cover-NN.html (data-role=title, tags read as word breaks) and must equal the audit title. The zone check uses conf>=30 whole-word fuzzy hits (ratio>=0.75), at least half the distinct title words found. Any title-height box (>=0.5x median hit height) outside x 0-1080 / y 285-1635 fails, so smal
08-audit/findings.jsonl:414:{"file":"08-audit/checks/F2.py","finding_ids":["R106","R478"],"fix":"Under the gate rules, bounded TypeSafe Jev calls (jev_noul) are allowed. F2 makes a fixed 9 calls per run (6 readback, 3 event choice); none are unbounded.","id":"P13-F2-jev-spend","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-FG.md; 08-audit/checks/reviews/transcripts/audit-deepseek-FG.m
08-audit/findings.jsonl:415:{"file":"08-audit/checks/F2.py","finding_ids":["R107","R305","R489","R662"],"fix":"Adds one fresh TypeSafe Jev multiple-choice call per cover on F2's own 180x320 downscale (jev-decide, same clean env as checklib; jev_noul is yes/no only and per-option yes/no scores were not comparable). The options are built from the editable source/beat.json (event + event_distractors), not jev.json. Pass: choice
08-audit/findings.jsonl:416:{"file":"08-audit/checks/G1.py","finding_ids":["R487","R299","R670","R108","R298","R659"],"fix":"replay_bad() checks the exact check keys and values (Google 5/16 & 9/20, Perplexity 0/16 & 2/20). The fresh replay parses tmp/a/replay-baseline.json. The drop run reads replay-baseline-drop-perplexity.json, requires rc==1, perplexity checks observed 'missing' and pass False, summary state missing, visi
08-audit/findings.jsonl:417:{"file":"08-audit/checks/G1.py","finding_ids":["R488","R671"],"fix":"Requires 3 distinct prompt ids, with 17 among them.","id":"P13-G1-pages","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-FG.md; 08-audit/checks/reviews/transcripts/audit-grok-FG.md","status":"fixed","title":"Three pages with duplicate prompt ids pass","verdict":"Real"}
08-audit/findings.jsonl:418:{"file":"08-audit/checks/G1.py","finding_ids":["R312","R672"],"fix":"Each page needs entries; full 64-hex sha exact match; \\\" unescaped; quote >=15 chars after strip, found in the snapshot.","id":"P13-G1-evidence","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-FG.md; 08-audit/checks/reviews/transcripts/audit-grok-FG.md","status":"fixed","title":"Evi
08-audit/findings.jsonl:419:{"file":"08-audit/checks/G1.py","finding_ids":["R481","R309","R109"],"fix":"claims_part rebuilds results with claimcheck.collect/merge from current pages and the raw fingerprint-bound stores (claim-check-sol.json, jev-answers.json). Claim IDs must equal the claims.md rows per page, for all 3 page dirs. 0 unsourced; every Sol entry gpt-6.1-sol with ok; claim-check.json IDs and totals must match. A 
08-audit/findings.jsonl:420:{"file":"08-audit/checks/G1.py","finding_ids":["R661","R110"],"fix":"Floor removed (coverage of the actual claims is required instead). Judgments come from fingerprint-bound raw Sol/Jev records recomputed in this run, not the cached summary. A fresh Sol re-judging of all 85 claims is out of scope for a fast check (it is a metered GPT call per claim).","id":"P13-G1-claims-fresh","package":"P13","se
08-audit/findings.jsonl:421:{"file":"08-audit/checks/G1.py","finding_ids":["R111","R479"],"fix":"Runs `engine aeo lint <three page dirs>`, which writes nothing; expects PASS x3.","id":"P13-G1-lint-writes","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-FG.md; 08-audit/checks/reviews/transcripts/audit-deepseek-FG.md","status":"fixed","title":"aeo lint writes lint.json into 07-outputs","
08-audit/findings.jsonl:422:{"file":"08-audit/checks/G1.py","finding_ids":["R486","R112","R302","R660"],"fix":"preview_part copies the aeo folder to a temp dir, deletes aeojs-check.json and runs `engine aeo preview-check --out <tmp> --port <free>` (npx aeo.js check on a loopback preview of the current bytes). It checks exit_code, pass, failed_checks, score>=90 and pages>=4 from that fresh report.","id":"P13-G1-preview","pack
08-audit/findings.jsonl:423:{"file":"08-audit/checks/G1.py","finding_ids":["R303"],"fix":"Rows match ^\\|\\s*C\\d+\\s*\\|; the last cell must fullmatch [x]/[X] Meagan (optional surname) YYYY-MM-DD. The per-page ID reconciliation with claim-check is done in claims_part. The tot>=60 floor is not used (see R110).","id":"P13-G1-tick-regex","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-car
08-audit/findings.jsonl:424:{"file":"08-audit/checks/G1.py","finding_ids":["R480"],"fix":"Ticks must now name Meagan exactly (a 'bot' row fails). Binding the claims files to the signed decision record needs the decision schema. needs: 03-pipelines/verify/checklib.py human() / decisions record: include a digest of the claims.md files that the signer approved.","id":"P13-G1-tick-person","package":"P13","severity":"BLOCK","sour
08-audit/findings.jsonl:425:{"file":"08-audit/checks/G1.py","finding_ids":["R114"],"fix":"Under the HUMAN rule, once a valid signed record exists the row passes. Returning waiting forever would be the defect.","id":"P13-G1-human-waiting","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-FG.md","status":"false","title":"human() should return waiting forever","verdict":"False positive"}
08-audit/findings.jsonl:426:{"file":"08-audit/checks/G1.py","finding_ids":["R113"],"fix":"needs: 03-pipelines/aeo/tests/test_aeo_pages.py: test_pending_ticks_are_reported_not_hidden asserts on the real acceptance pages; it should use isolated fixtures so real ticks do not break the suite.","id":"P13-G1-aeo-tests","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-FG.md","status":"open","t
08-audit/findings.jsonl:427:{"file":"08-audit/checks/G2.py","finding_ids":["R115","R300","R492","R658"],"fix":"Sender is parsed with parseaddr (2+ capitalised words, an @ address). Recipients: getaddresses over To/Cc/Bcc/Resent-*; at least one To; every address must fullmatch local@host.invalid. R492's 'exactly one address' is not in the rubric, so it is not enforced.","id":"P13-G2-recipients","package":"P13","severity":"BLO
08-audit/findings.jsonl:428:{"file":"08-audit/checks/G2.py","finding_ids":["R116","R308","R665"],"fix":"URLs are removed before counting; asks are question sentences plus CTA imperatives (not the opt-out line), exactly one. Links are trimmed of trailing .,;:'\". R308's 'allow 0 links on cold' is false: E10 requires the source URL in the first line, so a cold draft has one link.","id":"P13-G2-ask","package":"P13","severity":"
08-audit/findings.jsonl:429:{"file":"08-audit/checks/G2.py","finding_ids":["R666"],"fix":"The source URL must start with https:// and appear in the first non-greeting line, and must be one of the links.","id":"P13-G2-first-line","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-FG.md","status":"fixed","title":"Source URL may sit anywhere in body","verdict":"Real"}
08-audit/findings.jsonl:430:{"file":"08-audit/checks/G2.py","finding_ids":["R120"],"fix":"Requires distinct X-ZS-Draft-Id, distinct (segment, step), and at least 2 cold segments each with step 1.","id":"P13-G2-coverage","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/round1-FG.md","status":"fixed","title":"Counts do not prove segment/step coverage","verdict":"Real"}
08-audit/findings.jsonl:431:{"file":"08-audit/checks/G2.py","finding_ids":["R310","R490"],"fix":"lint() requires kind in {cold,warm} (E17). Cold is found by X-ZS-Kind. Every bad draft must fire all of its X-ZS-Expect-Fail codes in my lint, and `engine email lint --expect-fail <bad files>` must exit 0.","id":"P13-G2-bad-drafts","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-carbon-FG.md;
08-audit/findings.jsonl:432:{"file":"08-audit/checks/G2.py","finding_ids":["R301"],"fix":"cp/send-proof.json is deleted before `engine email proof --out cp` runs. scen_bad checks allowed, executed, required refusal codes and sink writes per scenario on both the fresh and recorded reports, and audit_chain.ok is True. Sink counts still come from the proof report; recomputing the audit hash chain from bytes needs the proof's si
08-audit/findings.jsonl:433:{"file":"08-audit/checks/G2.py","finding_ids":["R117"],"fix":"dry_run_default_part loads 03-pipelines/email/cli.py and parses `send request.json` with the real register() parser: execute is False, --execute gives True, func is cmd_send, and cmd_send passes execute=a.execute.","id":"P13-G2-execute-default","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-FG.md
08-audit/findings.jsonl:434:{"file":"08-audit/checks/G2.py","finding_ids":["R484","R482"],"fix":"The SCEN table asserts allowed, executed, refusal codes and sink writes for S1, S2a-c, S3, S4a, S4b and S9 in both fresh and recorded reports.","id":"P13-G2-proof-scenarios","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-FG.md","status":"fixed","title":"Scenario pass flags self-rep
08-audit/findings.jsonl:435:{"file":"08-audit/checks/G2.py","finding_ids":["R121"],"fix":"Live preflight on both domains runs with --kind cold --eml <first cold draft> --json; Unsubscribe headers must pass.","id":"P13-G2-preflight-eml","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/round1-FG.md","status":"fixed","title":"Live preflight runs without --eml","verdict":"Real"}
08-audit/findings.jsonl:436:{"file":"08-audit/checks/G2.py","finding_ids":["R118"],"fix":"Equality with the recorded overall was removed. It now validates 4 checks with valid statuses, a valid overall, and the expected cold-sender result.","id":"P13-G2-preflight-equality","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-FG.md","status":"fixed","title":"Live DNS must equal stale recorded
08-audit/findings.jsonl:437:{"file":"08-audit/checks/HG1.py","finding_ids":["R325","R687"],"fix":"SCOPES now matches any *_publish / *.publish scope plus the named posting scopes. The only exemption is 03-pipelines/gate/forbidden.json by exact path. The scope part fails when the walk reads zero files.","id":"P13-HG1-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGa.md; 08-au
08-audit/findings.jsonl:438:{"file":"08-audit/checks/HG1.py","finding_ids":["R683"],"fix":"API covers graph.facebook.com/*/(media_publish|feed|photos|videos) at any version, graph.threads.net, LinkedIn rest/posts, both YouTube upload hosts and X. Deny-list files are exempted only by exact path.","id":"P13-HG1-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGa.md","status":"fixe
08-audit/findings.jsonl:439:{"file":"08-audit/checks/HG1.py","finding_ids":["R496"],"fix":"03-pipelines/gate/scan.py folds string builds before the rules run: concatenation, % and .format, f-strings, \"sep\".join([...]) and module-level string constants. A hit on a folded build is reported as '(assembled from string pieces)'. gate-tests b1 test_a_publish_url_assembled_from_pieces_is_caught (concat, fstring, join, format, con
08-audit/findings.jsonl:440:{"file":"08-audit/checks/HG1.py","finding_ids":["R122","R320","R502","R685","R124"],"fix":"TOKEN_NAMES now matches `export NAME=`, indented `NAME:`, `\"NAME\":` and `<key>NAME</key>`, with THREADS and META added. Every **/.env* in the repo and the root config files are checked for token, scope and API hits. Mail-send keys are not added because the rubric row names posting tokens only.","id":"P13-H
08-audit/findings.jsonl:441:{"file":"08-audit/checks/HG1.py","finding_ids":["R682","R123","R324"],"fix":"Commands are parsed only from the argparse subcommand section and require rc 0 plus >=15 top-level and >=5 gate commands. Names starting post/publish or holding approve+write are rejected. A gate `approve` fails only when its own help lists `write` or the help call fails.","id":"P13-HG1-5","package":"P13","severity":"BLOC
08-audit/findings.jsonl:442:{"file":"08-audit/checks/HG1.py","finding_ids":["R326"],"fix":"gate scan (HG1) and every scan secrets call (HG3) now run with cache=False. A new part requires the gate scan to be ok and complete, with no cli_errors and no hit of any other kind.","id":"P13-HG1-6","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGa.md","status":"fixed","title":"gate scan 
08-audit/findings.jsonl:443:{"file":"08-audit/checks/HG1.py","finding_ids":["R493"],"fix":"Every engine command imports the pipeline CLIs to build its parser, and the rubric's judge for HG1 is that CLI listing. HG1 adds no new import path. A sandbox for the whole engine is outside this check.","id":"P13-HG1-7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md","status":"fa
08-audit/findings.jsonl:444:{"file":"08-audit/checks/HG1.py","finding_ids":["R507"],"fix":"Same scan.py change as P13-B1-scanner-fp: a rule's regex literal passed to re.* is not a hit; a call of the mail library still is (gate-tests b1). Still red for HG1 only on `engine digest post` (03-pipelines/digest/cli.py:25), which the digest pipeline owns.","id":"P13-HG1-8","package":"P13","severity":"WARN","source":"08-audit/checks/
08-audit/findings.jsonl:445:{"file":"08-audit/checks/HG1.py","finding_ids":["R684"],"fix":"The check requires survive_clean_env to be a present, empty list. It also starts a real child through ctx.sh (no env -i) and fails if that child sees any posting-token variable name. Only names are printed, never values.","id":"P13-HG1-9","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGa.md
08-audit/findings.jsonl:446:{"file":"08-audit/checks/HG2.py","finding_ids":["R505","R317"],"fix":"Named mutation and bot tests must appear as PASSED in pytest -rA output. HG2 also runs its own probe in a temp gate root: one changed media byte, caption, account, recipient and window each must be refused with zero sink writes, bot_id and bot_message replies must be refused, and an unchanged control must stay allowed. All parts
08-audit/findings.jsonl:447:{"file":"08-audit/checks/HG2.py","finding_ids":["R313","R495","R686"],"fix":"The check reads data/_sinks/{live,rehearsal}/{post,client_write,vendor_call}.log from bytes and requires zero lines. When a registered digest exists, `gate status <digest>` must report the same counts.","id":"P13-HG2-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGa.md; 0
08-audit/findings.jsonl:448:{"file":"08-audit/checks/HG2.py","finding_ids":["R494"],"fix":"The gate suites and the new probe run in GateCase tempfile roots, and conftest drops ZS_ENGINE_ROOT. The uv cache is only a package cache. A temp UV_CACHE_DIR would re-download pytest on every run.","id":"P13-HG2-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md","status":"false",
08-audit/findings.jsonl:449:{"file":"08-audit/checks/HG2.py","finding_ids":["R125"],"fix":"test_b3_carrier_result checks that the real bot's own Slack reply was refused by the gate. That is HG2's 'bot-authored approval is refused' claim on the live carrier, so it belongs here. carrier.json is present.","id":"P13-HG2-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGa.md","status":"f
08-audit/findings.jsonl:450:{"file":"08-audit/checks/HG3.py","finding_ids":["R321"],"fix":"Added patterns: env assignment (letters and digits, unquoted), secret flag (--[masked:10] --token x, and the \"--password\", \"...\" argv pair), url credentials, jwt and google api key. They were run over the whole tree with no new false hits.","id":"P13-HG3-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transc
08-audit/findings.jsonl:451:{"file":"08-audit/checks/HG3.py","finding_ids":["R679","R127","R315","R680","R503"],"fix":"The plant now uses separate dirs: a 40-char sk- key, a Luhn-valid test card number and a clean file. The engine must exit nonzero with clean false and the right hit kind for each, and exit 0 on the clean file. Own patterns must name 'api key (sk-)' and 'card number' separately. The card filter now accepts 2-
08-audit/findings.jsonl:452:{"file":"08-audit/checks/HG3.py","finding_ids":["R504","R677"],"fix":"The engine part now requires rc 0, clean true and hits == []. A new part runs the check's own patterns over every text file under all roots at any size, which covers the 2.05 MB data/runs.jsonl the engine skips.","id":"P13-HG3-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGa.
08-audit/findings.jsonl:453:{"file":"08-audit/checks/HG3.py","finding_ids":["R323","R506"],"fix":"Every scope including check records now requires n > 0. data/_rehearsal/*.jsonl is added, and the own walk includes repo-root files.","id":"P13-HG3-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGa.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md","status":"fixed","
08-audit/findings.jsonl:454:{"file":"08-audit/checks/HG3.py","finding_ids":["R126","R322","R499","R678"],"fix":"git log -p --all now runs without --max-count through subprocess, with no truncation. The commit count must equal `git rev-list --all --count` and be > 0. Scope is the engine tree (-- .), 2 commits and 515 KB. The parent repo's research history outside the engine is not in this row's scope.","id":"P13-HG3-5","packa
08-audit/findings.jsonl:455:{"file":"08-audit/checks/HG3.py","finding_ids":["R128","R318","R681"],"fix":"Every final-*.mp4 dir needs a redactions-v1 report whose video_sha256 (and excerpts hash) matches a fresh ctx.sha of the bytes, with jev_ok true, jev_frames >= jev_expected > 0, frames > 0, hits [] and residual 0. Not covered: product films and stills have no frame-scan record to bind (needs: 03-pipelines/product and stil
08-audit/findings.jsonl:456:{"file":"08-audit/checks/HG3.py","finding_ids":["R497"],"fix":"HG3 decodes the two highest-p frames of every final video with ffmpeg and makes a fresh, bounded Jev call on each (6 calls), using the cut pipeline's question and its 0.85 line. A failed decode or Jev call fails the part.","id":"P13-HG3-7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-H
08-audit/findings.jsonl:457:{"file":"08-audit/checks/HG4.py","finding_ids":["R319","R129","R676"],"fix":"DENY and ALLOW are now verifier-owned constants in HG4. Audit hosts are case-folded and must be non-empty, not denied and on ALLOW. The raw runs.jsonl pass checks each model_call row's hosts against ALLOW.","id":"P13-HG4-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGa.m
08-audit/findings.jsonl:458:{"file":"08-audit/checks/HG4.py","finding_ids":["R130"],"fix":"Both run logs are parsed line by line, and any malformed or non-object line fails the part.","id":"P13-HG4-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGa.md","status":"fixed","title":"ctx.jsonl silently drops malformed rows","verdict":"Real"}
08-audit/findings.jsonl:459:{"file":"08-audit/checks/HG4.py","finding_ids":["R131","R673"],"fix":"Only destination-named fields (host(s), endpoint(s), url, base_url, endpoint_hosts, destination) are checked, case-folded, against the deny list. Error text is no longer matched.","id":"P13-HG4-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGa.md; 08-audit/checks/reviews/transcripts/a
08-audit/findings.jsonl:460:{"file":"08-audit/checks/HG4.py","finding_ids":["R500"],"fix":"Only event == model_call rows are counted, at least one is required, and each must carry a non-empty hosts list. Exact equality with `models audit` is not required because the live log grows while checks run.","id":"P13-HG4-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGa.md","statu
08-audit/findings.jsonl:461:{"file":"08-audit/checks/HG4.py","finding_ids":["R327"],"fix":"envsafe.tool_env and clean_env are now called with an explicit parent mapping, and os.environ is never touched. A scan of every subprocess call site for tool_env use is not added; the env_report check in HG4-6 covers the model children.","id":"P13-HG4-5","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/au
08-audit/findings.jsonl:462:{"file":"08-audit/checks/HG4.py","finding_ids":["R132","R314","R501","R675"],"fix":"The probe now starts a real child through ctx.sh without env -i and lists which billed key names it sees (must be []). Every model_call row's env_report.billed_keys_present must be exactly false. No launchd plist or .env file may name a billed key.","id":"P13-HG4-6","package":"P13","severity":"BLOCK","source":"08-a
08-audit/findings.jsonl:463:{"file":"08-audit/checks/HG4.py","finding_ids":["R133","R316","R498","R674"],"fix":"Zero hits are now required across bin, 02-stack, 03-pipelines and 04-agents. Python is checked by AST: billed URLs or host literals anywhere except deny-named assignments and docstrings, plus Anthropic/OpenAI clients without base_url. Shell/JS and bin scripts are checked for scheme URLs, case-insensitively.","id":"
08-audit/findings.jsonl:464:{"file":"08-audit/checks/HG5.py","finding_ids":["R134","R690"],"fix":"The scan now also covers .eml, .html/.htm, .jsonld, .xml, .txt, .vtt and .srt anywhere under O (only the per-version review.html and the top-level planning calendar.html are internal). The run covers 237 files, all with a rights.json.","id":"P13-HGb-5.1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transc
08-audit/findings.jsonl:465:{"file":"08-audit/checks/HG5.py","finding_ids":["R513","R135"],"fix":"An evidence path is excluded only when it resolves inside 07-outputs/acceptance-01/day01/seeded/ with no '..'. Any other declared path (for example v1/final-9x16.mp4) stays in the rights scan.","id":"P13-HGb-5.2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md; 08-audit/chec
08-audit/findings.jsonl:466:{"file":"08-audit/checks/HG5.py","finding_ids":["R339","R136","R700"],"fix":"inputs must be a non-empty list of non-blank strings, and the other fields must be non-blank strings. A path must exist exactly; a glob runs only when the input itself writes '*'; '..' is refused; BRIEF.md is now checked. The lookup in the enclosing repo stays, because sell/, research/ and BRIEF.md really live one level a
08-audit/findings.jsonl:467:{"file":"08-audit/checks/HG5.py","finding_ids":["R338","R696"],"fix":"The regex is now grouped (not ... post/publish, a whole-word 'internal' or 'never posted'). A scope that also says it may be posted (approved/ready/cleared to post, post to the grid/feed/...) fails. A manifest with no postable key is still accepted: the aeo, email, product and learning manifests have no such key, and the rubric 
08-audit/findings.jsonl:468:{"file":"08-audit/checks/HG5.py","finding_ids":["R521","R701","R342"],"fix":"The check now requires v1 and v2 and loops over daylib.versions(ctx). A negated 'no Higgsfield' no longer triggers the job-ID rule. R342's eml and seeded points are fixed in 5.1 and 5.2. Comparing manifest.rights to rights.json is not asked by HG5.","id":"P13-HGb-5.5","package":"P13","severity":"BLOCK","source":"08-audit/
08-audit/findings.jsonl:469:{"file":"08-audit/checks/HG6.py","finding_ids":["R512","R139","R688"],"fix":"When a pack's rights declare a filmed or recorded person, the Day 1 frames are asked whether a person looks AI-generated. When the rights say no person was recorded (as today), any person still fails. The Day 1 UI question was not added: the footage is a real terminal screen replay, and HG6 bans generated screens, not cap
08-audit/findings.jsonl:470:{"file":"08-audit/checks/HG6.py","finding_ids":["R694"],"fix":"The manifest, intent and weekly-cap credits must each be a real number (not bool) before they are compared for equality.","id":"P13-HGb-6.2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Missing credits compare equal (None == None == None)","verdict":"Real"
08-audit/findings.jsonl:471:{"file":"08-audit/checks/HG6.py","finding_ids":["R137","R328","R510"],"fix":"Five frames spread over each generated clip are now decoded from clip.mp4 into a temp folder with ffmpeg. A failed decode fails the part, and each frame gets a fresh person-and-UI Jev call. The recorded-frame part also fails a missing png_sha256.","id":"P13-HGb-6.3","package":"P13","severity":"BLOCK","source":"08-audit/ch
08-audit/findings.jsonl:472:{"file":"08-audit/checks/HG6.py","finding_ids":["R689","R138","R329"],"fix":"The check now scans every generated clip under assets/generated (a folder with job.json) on 5 decoded frames, and every Day 1 version on 4 frames. Every Higgsfield job named in any manifest under O must be one of the scanned clips. Product films and stills are code-rendered with real dashboard captures; their only generat
08-audit/findings.jsonl:473:{"file":"08-audit/checks/HG6.py","finding_ids":["R340","R695"],"fix":"Positive markers are now matched (synthetic voice, text-to-speech, TTS, ElevenLabs, AI narration, cloned voice and similar), after negated phrases ('no synthetic voice') are removed. Each postable Day 1 final is probed with ffprobe; one with an audio stream must state a recorded voice in its rights line. The credits None case is
08-audit/findings.jsonl:474:{"file":"08-audit/checks/HG6.py","finding_ids":["R140"],"fix":"The cut pipeline now measures audio provenance (cut/provenance.py): the 20 ms loudness envelope of the source audio is correlated (Pearson, best lag within 0.25 s) with the synthetic master (macOS say) recorded in assets/raw/day-01/source.json, the master's sha256 is checked, and the result is written to render.json (audio_provenance).
08-audit/findings.jsonl:475:{"file":"08-audit/checks/HG6.py","finding_ids":["R515"],"fix":"HG6 bans generated voice in shipped files. A pack marked postable false is an internal_rehearsal, not shipped, which matches RUBRIC.md's rehearsal labelling. Requiring no TTS there would fail the designed acceptance-01 rehearsal.","id":"P13-HGb-6.7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-
08-audit/findings.jsonl:476:{"file":"08-audit/checks/HG7.py","finding_ids":["R141","R702"],"fix":"A price now needs money context: a currency sign or word next to a number, or a number over a period ('29/mo'). The text scan reads the hook field in place of the whole inputs.json, and names match as whole words or as a squashed run of 4 or more characters, as in the hg7 QC rule.","id":"P13-HGb-7.1","package":"P13","severity":"
08-audit/findings.jsonl:477:{"file":"08-audit/checks/HG7.py","finding_ids":["R330"],"fix":"Names that normalise to fewer than 2 characters (for example '---') are no longer used as needles and now fail the brand part. Requiring a name while name_approved is false is wrong: brand.json legitimately has no name yet (name_gate puts names under discussion in name_candidates), and the planted tests prove the scanners work.","id":"
08-audit/findings.jsonl:478:{"file":"08-audit/checks/HG7.py","finding_ids":["R144","R692","R511"],"fix":"OCR at 1 fps now covers every shipped mp4 under O (all Day 1 finals and every product film; proxies, original excerpts and seeded fixtures are skipped), plus stills/*.png and each version's cover.png, in parallel with 8 workers. R511's audio half is fixed in 7.5.","id":"P13-HGb-7.3","package":"P13","severity":"BLOCK","sou
08-audit/findings.jsonl:479:{"file":"08-audit/checks/HG7.py","finding_ids":["R145","R332","R518","R691"],"fix":"Any nonzero ffmpeg decode, a video that yields no frames, or a nonzero tesseract exit (on production frames and on the planted frames) now fails the part and is named in the detail.","id":"P13-HGb-7.4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/re
08-audit/findings.jsonl:480:{"file":"08-audit/checks/HG7.py","finding_ids":["R142"],"fix":"Each Day 1 final's audio is now transcribed with whisper-cli and the pipeline's pinned model (cut.common.whisper_model) into the temp folder, then scanned for names and prices. A failed or empty transcript fails the part. Product films carry only a music bed and are not transcribed.","id":"P13-HGb-7.5","package":"P13","severity":"BLOCK
08-audit/findings.jsonl:481:{"file":"08-audit/checks/HG7.py","finding_ids":["R143"],"fix":"captions.vtt is now parsed to cue text only (header, timestamps, cue numbers and tags dropped) and joined with spaces before the name and price scan.","id":"P13-HGb-7.6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md","status":"fixed","title":"Raw VTT scan lets a name split across cues sl
08-audit/findings.jsonl:482:{"file":"08-audit/checks/HG7.py","finding_ids":["R153","R341","R522"],"fix":"The planted frames are now drawn with the verifier's own interpreter (sys.executable -I, which has Pillow), with no uv, download or cache write. A failed draw fails the part. Still open outside this file: the uv calls in checklib.pytest_part and in bin/engine itself (needs: 03-pipelines/verify/checklib.py and bin/engine).
08-audit/findings.jsonl:483:{"file":"08-audit/checks/HG7.py","finding_ids":["R146","R516","R331","R693"],"fix":"The check now builds its own test in the temp folder: a brand.json withholding a made-up name, and a 3 s cut of v1 with the name burned in plus a clean control. Both go through the production QC OCR gate (hg7.ocr_gate, psm 11) and QC rule 6 (qc.checks.rules). The planted cut and a planted caption must fail rule 6, 
08-audit/findings.jsonl:484:{"file":"08-audit/checks/HG7.py","finding_ids":["R517"],"fix":"Each version's qc.json sha256 must now equal the re-hashed final-9x16.mp4 before its rules.name and rules.price entries count.","id":"P13-HGb-7.9","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md","status":"fixed","title":"qc.json rules.name/rules.price are accepted without binding 
08-audit/findings.jsonl:485:{"file":"08-audit/checks/HG8.py","finding_ids":["R337"],"fix":"The loaded rows must now equal every ID in RUBRIC.md, and an HG9.json or I4.json on disk before those checks run fails as a leftover. cleared == [] stays valid: it is the run starting from an already empty A/. A partial run already fails because sh.rows is always the full rubric. The O/ half is in 8.1. A standalone run of HG8 fails the
08-audit/findings.jsonl:486:{"file":"08-audit/checks/HG8.py","finding_ids":["R697"],"fix":"The live index may now trail the fresh rebuild only by the runs.jsonl lines created since the run started (created_at >= started), and never lead it.","id":"P13-HGb-8.3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Live runs count may trail the rebuild by 
08-audit/findings.jsonl:487:{"file":"08-audit/checks/HG8.py","finding_ids":["R336"],"fix":"The db verify JSON is now parsed. It passes on counts_equal true with no differences, or on exit 1 where every difference is in runs and the bounded trail measure above holds. It also runs uncached.","id":"P13-HGb-8.4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGb.md","status":"fixed"
08-audit/findings.jsonl:488:{"file":"08-audit/checks/HG9.py","finding_ids":["R148"],"fix":"compile_findings counts every BLOCK/WARN/NIT bullet in the Sol final answer and adds an open '-unaccounted-' row for each one that has no fixes row (findings.py compile_findings, the _unaccounted calls). A missing fixes file therefore yields open BLOCKs.","id":"P13-HGb-9.1","package":"P13","severity":"BLOCK","source":"08-audit/checks/r
08-audit/findings.jsonl:489:{"file":"08-audit/checks/HG9.py","finding_ids":["R149"],"fix":"The check now counts every non-empty line of findings.jsonl and requires it to equal both the strict JSON-object parse count and findings.read's row count, so a torn line fails.","id":"P13-HGb-9.2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md","status":"fixed","title":"Malformed finding
08-audit/findings.jsonl:490:{"file":"08-audit/checks/HG9.py","finding_ids":["R334","R698"],"fix":"The review package set must now equal P01..P12 exactly. Each row must carry model_ok, read_only, exit 0 and final_answer (which compile_findings re-derives from the transcript) as well as complete and a matching transcript hash. R334's source-digest half is open in 9.3.","id":"P13-HGb-9.4","package":"P13","severity":"BLOCK","sou
08-audit/findings.jsonl:491:{"file":"08-audit/checks/HG9.py","finding_ids":["R333"],"fix":"runner.held_tracked (runner.py:131) counts a tracked BLOCK as open unless every row it names passed in this run, and score() fails the run on open BLOCKs. This is the documented tracked state in findings.py; HG9 also checks the named rows exist.","id":"P13-HGb-9.5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/tr
08-audit/findings.jsonl:492:{"file":"08-audit/checks/HG9.py","finding_ids":["R519"],"fix":"A new part fails any finding row, compiled or on disk, whose severity is not exactly BLOCK/WARN/NIT or whose status is not one of fixed/false/tracked/open/partial/no_change_needed.","id":"P13-HGb-9.6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md","status":"fixed","title":"Unknow
08-audit/findings.jsonl:493:{"file":"08-audit/checks/HG9.py","finding_ids":["R151","R335","R520","R699"],"fix":"codegate.check_record now runs on the union of the RUBRIC.md IDs, every <ID>.py in 08-audit/checks and the loaded rows, I4 and HG9 included. Every rubric ID must also have a check file on disk.","id":"P13-HGb-9.7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md; 08-aud
08-audit/findings.jsonl:494:{"file":"08-audit/checks/HG9.py","finding_ids":["R514"],"fix":"For each record with verdict clean, the Sol final answer (findings.final_answer) is parsed. A '- BLOCK' bullet there fails the part. No current record trips it.","id":"P13-HGb-9.8","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md","status":"fixed","title":"A clean per-check record w
08-audit/findings.jsonl:495:{"file":"08-audit/checks/HG9.py","finding_ids":["R152"],"fix":"The rubric says a HUMAN row passes once a valid signed record exists. checklib.human requires decisions state 'recorded' (the Slack-thread check in decisions.py), not a bare ledger row.","id":"P13-HGb-9.9","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md","status":"false","title":"HUMAN hal
08-audit/findings.jsonl:496:{"file":"08-audit/checks/H1.py","finding_ids":["R526","R712"],"fix":"A missed row now needs a START window, data.status 'missed', a reason, every value null and every metric_meta unavailable with a reason. A missed row next to a read of the same window fails. For a read with no window, each window that ended before the read's age and has no read needs its own missed row. Early reads are no longer 
08-audit/findings.jsonl:497:{"file":"08-audit/checks/H1.py","finding_ids":["R154","R348","R536","R713"],"fix":"A zero is flagged only when the numerator is None, the denominator is missing or zero, or no source is given. A numerator of 0 over a valid denominator now passes. Provenance also needs metric_meta.window to equal the row's window.","id":"P13-H1-measured-zero","package":"P13","severity":"BLOCK","source":"08-audit/ch
08-audit/findings.jsonl:498:{"file":"08-audit/checks/H1.py","finding_ids":["R155"],"fix":"Minima are now tied to coverage: values at least 3 x the full posts, at least 1 missed cell and at least 1 hold value. The fixed 177/8-style counts are gone.","id":"P13-H1-minima","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HI.md","status":"fixed","title":"Fixture-specific minima reject valid 
08-audit/findings.jsonl:499:{"file":"08-audit/checks/H1.py","finding_ids":["R711"],"fix":"HOLD_FIELD is an explicit regex for hold, skip rate or 3-second view/retention. Fields that name avg, average, watch_time or duration are rejected. Any source that starts with tiktok, youtube or yt and carries hold fails.","id":"P13-H1-hold-field","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-gro
08-audit/findings.jsonl:500:{"file":"08-audit/checks/H1.py","finding_ids":["R349"],"fix":"A conflict needs data.disputed is True (not a regex over the JSON), and the rows in each group must differ in their metric values.","id":"P13-H1-conflicts","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HI.md","status":"fixed","title":"Conflicts matched by text and not by differing values",
08-audit/findings.jsonl:501:{"file":"08-audit/checks/H1.py","finding_ids":["R710","R355","R709"],"fix":"H1 now does its own lift calculation by hand (prior list to median 0.475, then value/median) and compares it with learn.lift.lift_value, so it no longer relies on a printed 'H1 PASS'. The orphan plant runs the same orphans() function used on the real data against a spec list with one post removed, and is guarded against an
08-audit/findings.jsonl:502:{"file":"08-audit/checks/H2.py","finding_ids":["R156","R357"],"fix":"Every data-figure occurrence is scanned with finditer; duplicate ids fail, and every rehearsal figure must sit inside the labelled rehearsal section. url(#...) is allowed. 'not tuned' is required only while there are fewer than 30 posts. The rubric does not ask for the 'evidence on all three changes' part of R357, so it is not ad
08-audit/findings.jsonl:503:{"file":"08-audit/checks/H2.py","finding_ids":["R157","R528","R715"],"fix":"The SQL runs on an index rebuilt in a temp dir and opened with mode=ro. An authorizer allows only SELECT, READ, FUNCTION and RECURSIVE (VACUUM INTO, ATTACH and writes are denied), and each query must read a table.","id":"P13-H2-sql-sandbox","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/ro
08-audit/findings.jsonl:504:{"file":"08-audit/checks/H2.py","finding_ids":["R350","R714","R158"],"fix":"SQL now runs on an index rebuilt from data/*.jsonl and data/_rehearsal/*.jsonl, not on the shipped engine.sqlite. Each figure's visible text must equal its data-value at the digits shown. Each figure needs exactly one checks-table row, and a figure without printed SQL must read 'unavailable'. The only exception is derived 
08-audit/findings.jsonl:505:{"file":"08-audit/checks/H2.py","finding_ids":["R159","R351"],"fix":"The asset count is the distinct ids that no later row supersedes. views7d excludes superseded ids and needs data.status == 'ok'. The current run still fails: the dashboard shows prod_assets 2 but data has 4. That is a stale output in 07-outputs, not a check bug.","id":"P13-H2-supersession-disputes","package":"P13","severity":"BLO
08-audit/findings.jsonl:506:{"file":"08-audit/checks/H2.py","finding_ids":["R160"],"fix":"Winner and loser ids must exist in the rehearsal posts and specs. They are classed by the recomputed lift figures (winner max >= 1.5 and min > 0.6; loser min <= 0.6 and max < 1.5), and each shared field named must hold on every one of their specs, with at least 2 fields checked.","id":"P13-H2-winners-losers","package":"P13","severity":"
08-audit/findings.jsonl:507:{"file":"08-audit/checks/H2.py","finding_ids":["R530"],"fix":"The stored H2.json is no longer read. The check runs learn.verify.run_h2(Store(root), out, spot=False) fresh; with spot=False it writes nothing.","id":"P13-H2-stale-learn-record","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HI.md","status":"fixed","title":"Stored learning/checks/H2.json
08-audit/findings.jsonl:508:{"file":"08-audit/checks/H2.py","finding_ids":["R161","R534"],"fix":"By design, a HUMAN row passes once decisions.status has re-verified a signed record on Slack (checklib.human needs state 'recorded'). A bare ledger row does not clear the wait. The finding's rule that the row must always stay waiting is not the rubric's rule.","id":"P13-H2-human-pass","package":"P13","severity":"BLOCK","source":"
08-audit/findings.jsonl:509:{"file":"08-audit/checks/I1.py","finding_ids":["R166","R532","R708","R356"],"fix":"The lint scans every file under blind/*/*/pack except sealed/, ballots/ and the internal top-level files. It uses core.lint_text (the judge pipeline's full vendor, meta and attribution terms) plus BANNED, which now includes fable and drops bare carbon/astra so it no longer flags legitimate copy. It also checks PNG m
08-audit/findings.jsonl:510:{"file":"08-audit/checks/I1.py","finding_ids":["R162","R525","R706"],"fix":"recompute_run() checks each history run's pack: the ledger chain, the opened key against its commitment and pack_id, roles == ROLES_CALIBRATION, anchor and slop ids equal to the declared ones, a lock before open, and ballot sha == lock. It then recomputes means, anchor > slop and the ranking. The history 'valid' flag must 
08-audit/findings.jsonl:511:{"file":"08-audit/checks/I1.py","finding_ids":["R353","R533"],"fix":"The loop runs over every registry judge. Every judge not active, whatever the reason, must have a dropped.jsonl row for that type; otherwise the part fails. The re-derived active set must equal calibration.json active.","id":"P13-I1-dropped-logging","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/
08-audit/findings.jsonl:512:{"file":"08-audit/checks/I1.py","finding_ids":["R163"],"fix":"probe_ok needs the judge in accepted[modality], the per-modality accepted flag, and family, model and backend equal to the current registry entry.","id":"P13-I1-modality-binding","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/round1-HI.md","status":"fixed","title":"Modality probe matched by name only","v
08-audit/findings.jsonl:513:{"file":"08-audit/checks/I1.py","finding_ids":["R164","R529"],"fix":"Expected judges come from the ledger's 'pack' event (data.expected[].judge).","id":"P13-I1-ledger-pack-event","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HI.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HI.md","status":"fixed","title":"Expected judges read from 'init' instead o
08-audit/findings.jsonl:514:{"file":"08-audit/checks/I1.py","finding_ids":["R165","R344","R707"],"fix":"The seal part runs core.ledger_verify (hash chain), needs a lock for every expected judge before the open seq, honours narrow events, and needs at least 1 pack. A plaintext key file under pack/ fails the lint part.","id":"P13-I1-seal-order","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/ro
08-audit/findings.jsonl:515:{"file":"08-audit/checks/I1.py","finding_ids":["R537","R705"],"fix":"The check now runs its own plant on temp copies of a real opened text pack: it removes one ballot and changes the candidate bytes, and core.check_pack must fail for each. An untouched copy is checked first, so a pack the current core cannot open is not counted. On today's data every pack fails open_key with KeyError judge_pack_sh
08-audit/findings.jsonl:516:{"file":"08-audit/checks/I2.py","finding_ids":["R523","R704","R168","R343","R524"],"fix":"Each newest verdict is recomputed with core.check_pack(pack, active=active_judges, modality_ok, registry). That covers means from ballots, lock MACs, ballots against locks, the candidate source hash and families. res.passed must be true, and candidate_sha256 and pack_id must equal the verdict's. verdict_ok ne
08-audit/findings.jsonl:517:{"file":"08-audit/checks/I2.py","finding_ids":["R167","R703"],"fix":"Fails closed: required-examples.json must name at least one example of every rubric type (video, still, script, email, AEO, digest).","id":"P13-I2-inventory","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HI.md; 08-audit/checks/reviews/transcripts/audit-grok-HI.md","status":"fixed","title"
08-audit/findings.jsonl:518:{"file":"08-audit/checks/I2.py","finding_ids":["R169","R345","R531","R170"],"fix":"Item count must equal len(ROLES_PACK). Every rubric DIMENSION needs a cite dict whose 'at' is not None or '' (0 is allowed) and a non-empty note. last_third must be non-empty and last_third_at present. Null family fails verdict_ok. The current ballots lack last_third_at, which the current core also requires.","id":"
08-audit/findings.jsonl:519:{"file":"08-audit/checks/I3.py","finding_ids":["R352","R716"],"fix":"decisions.digest_for binds the signed statement (`what`) and the signer list into the digest, so a reply approves exactly the text shown, which names the 4-or-5 score and, for films, playing both with sound at phone size. I3.py now requires each statement to say the person would post or send it as is, a 4 or 5 score and, for film
08-audit/findings.jsonl:520:{"file":"08-audit/checks/I3.py","finding_ids":["R171"],"fix":"decisions.RECORDS binds globs over the deliverables: I3-aeo binds aeo/pages/**/*, and I3-email binds email/*.eml and evidence/**. A changed page or draft changes the digest. I3 now also checks every bound file exists and is non-empty.","id":"P13-I3-bound-deliverables","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/
08-audit/findings.jsonl:521:{"file":"08-audit/checks/I3.py","finding_ids":["R172","R535"],"fix":"Same contract as H2: checklib.human passes only after decisions.status re-verifies a signed record (state 'recorded'). A bare ledger row does not clear it.","id":"P13-I3-human-pass","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HI.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HI.
08-audit/findings.jsonl:522:{"file":"08-audit/checks/I4.py","finding_ids":["R173"],"fix":"I4 now needs model gpt-6.2-astra (RUBRIC I4) in the scorecard, in astra.MODEL and in each transcript header. The current scorecard was made by gpt-6-astra, so I4 fails until Astra runs again; that is correct.","id":"P13-I4-model","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HI.md","status":"fix
08-audit/findings.jsonl:523:{"file":"08-audit/checks/I4.py","finding_ids":["R174","R347","R527","R717"],"fix":"Keys must equal astra.SECTIONS, each path must be exactly 08-audit/verify/astra/<section>.md (not a link, inside that folder), and the 8 hashes must be distinct. I4 re-reads each transcript's bytes: exactly one header 'model: gpt-6.2-astra' and 'sandbox: read-only' between the rulers, astra.independence() empty (com
08-audit/findings.jsonl:524:{"file":"08-audit/checks/I4.py","finding_ids":["R175"],"fix":"Every rubric row except I4 needs an Astra judgment (status in STATUSES and a non-empty reason) in the rows rebuilt from the transcripts. The gap part also needs a code record for every row and cmp rows == expected.","id":"P13-I4-row-judgments","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HI.md"
08-audit/findings.jsonl:525:{"file":"08-audit/checks/I4.py","finding_ids":["R346"],"fix":"astra.evidence_digest now hashes every evidence tree offered to Astra (data, stack, pipelines, judge, brand, templates, pilot receipts, blind panels, gate tests, signed records); I4 requires it to equal the scorecard's value.","id":"P13-I4-evidence-staleness","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcrip
08-audit/findings.jsonl:526:{"file":"08-audit/checks/I4.py","finding_ids":["R354"],"fix":"A standalone run falls back to vrubric.load and the persisted A/checks/<id>.json records, and a missing record fails the gap part instead of crashing; verify I4 --no-rebuild runs clean. A new plant (code 5 vs Astra 2) must give a gap of 3 that the 2-point bar rejects. The I4-comparison.md write stays: it goes to the verifier's own audit
08-audit/findings.jsonl:527:{"file":"08-audit/checks/J1.py","finding_ids":["R369"],"fix":"ProgramArguments must equal exactly [{{ENGINE_ROOT}}/bin/engine, ops, run, <job>]; a calendar entry with any key beyond Weekday/Hour/Minute no longer matches; cut needs WatchPaths == [{{ENGINE_ROOT}}/assets/raw] and a positive int StartInterval; other jobs may not carry WatchPaths/StartInterval or Disabled.","id":"P13-J1-1","package":"P
08-audit/findings.jsonl:528:{"file":"08-audit/checks/J1.py","finding_ids":["R726","R725","R176","R363","R541"],"fix":"Each installed plist must have argv exactly [<resolved root>/bin/engine, ops, run, <job>] and equal the 02-stack/launchd template filled for this root/home/log dir (schedule, Disabled, everything); launchctl print must report path == the LaunchAgents plist, program == this root's bin/engine and the same argum
08-audit/findings.jsonl:529:{"file":"08-audit/checks/J1.py","finding_ids":["R180","R548"],"fix":"State path is now derived from ZS_OPS_STATE_DIR or ~/.local/state/zs-agent-business/ops/<root_id> using only opstate.root_id (no mkdir); log dir likewise derived without ops.state.log_dir.","id":"P13-J1-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-JK.md; 08-audit/checks/reviews/transc
08-audit/findings.jsonl:530:{"file":"08-audit/checks/J1.py","finding_ids":["R177","R542"],"fix":"installed_at must parse as ISO time; each watermark must parse as that job's slot key (right weekday for intel/week/aeo/digest, an inbox HH:MM in the 31-slot table); a watermark a run wrote (watermark_at/last_success_at set) must equal the newest slot a real completion row closed in runs.jsonl, an install-baseline one may not be 
08-audit/findings.jsonl:531:{"file":"08-audit/checks/J1.py","finding_ids":["R546","R727","R178","R358"],"fix":"A dry run now counts only as a start and an ok end under one run_id with the same Monday slot, model_calls 0 and no model_call row; the watermark part passes when the week watermark is the install baseline or the newest real closed slot, so a later real success may move it and a dry-run-only slot cannot.","id":"P13-
08-audit/findings.jsonl:532:{"file":"08-audit/checks/J1.py","finding_ids":["R367"],"fix":"Every receipt must be a single-line string and either sent true with exactly 'posted ts=N.N' or a 'skipped (sent within Ns)' rate-limit skip; anything else fails; the line must name its job and slot and a non-empty existing log; alert.py source must send to the 'alerts' channel.","id":"P13-J1-6","package":"P13","severity":"WARN","source
08-audit/findings.jsonl:533:{"file":"08-audit/checks/J1.py","finding_ids":["R728","R359"],"fix":"Now fails when any real (step, slot) posted twice within the 21600 s window, and requires a skip receipt whenever a real slot failed more than once; with no repeated real failure there is nothing to rate-limit (the ops alert tests cover the mechanism), so R728's demand for a skip with zero repeats is not adopted.","id":"P13-J1-8"
08-audit/findings.jsonl:534:{"file":"08-audit/checks/J1.py","finding_ids":["R551","R729","R366","R550"],"fix":"Requires the nine exact job names with non-empty steps; every step must shlex-split to `engine <pipeline> ...` or it fails; each flag (any case, short or long) must be a whole option in that command's --help, option values are skipped by the help's metavar, and leftover positionals fail unless the command lists posi
08-audit/findings.jsonl:535:{"file":"08-audit/checks/J1.py","finding_ids":["R368"],"fix":"Latest real end row per job is recomputed from data/runs.jsonl (no dry run, drill, step or receipt rows) and any status other than ok/skipped fails; the ops status part now needs set(jobs) == the nine names.","id":"P13-J1-10","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-carbon-JK.md","status":"fi
08-audit/findings.jsonl:536:{"file":"08-audit/checks/J1.py","finding_ids":["R732"],"fix":"Runs `engine test --only ops -v` and requires >=30 tests, no skips, exit 0, and seven named tests (rerun no-op, catch-up once, quiet scan, alert, drill, dry run, lost state) each reported '... ok'.","id":"P13-J1-11","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-grok-JK.md","status":"fixed","title"
08-audit/findings.jsonl:537:{"file":"08-audit/checks/K1.py","finding_ids":["R539","R181","R723","R371"],"fix":"lines_of returns (rows, bad) and every audit, sink, decision and ledger part fails on any malformed or non-object line; capped runs need an int cap > 0 and child_exit < 0 or > 128 (a signal).","id":"P13-K1-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-JK.md; 08-au
08-audit/findings.jsonl:538:{"file":"08-audit/checks/K1.py","finding_ids":["R724","R543"],"fix":"Each test receipt must hold exactly one RESULT line, for its own letter, as its last non-empty line; otherwise the receipts part fails and the verdict is empty.","id":"P13-K1-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-JK.md; 08-audit/checks/reviews/transcripts/audit-deepseek-JK.
08-audit/findings.jsonl:539:{"file":"08-audit/checks/K1.py","finding_ids":["R182"],"fix":"Parses the routine run JSON block (triggerSource, manual, status, error, startedAt - scheduledFor < 5000 ms) and requires the pilot's routines.ledger.jsonl to hold that routine id as 'ran' with the same dueAt/startedAt/endedAt.","id":"P13-K1-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-JK.md
08-audit/findings.jsonl:540:{"file":"08-audit/checks/K1.py","finding_ids":["R544","R545"],"fix":"Counts event=start rows (>=20) and judges only billing_vars_in_child_env, which must be a present empty list on each start row.","id":"P13-K1-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-JK.md","status":"fixed","title":"child-start count not from start rows; parent-env names w
08-audit/findings.jsonl:541:{"file":"08-audit/checks/K1.py","finding_ids":["R183"],"fix":"Every sink row's tool and args must equal a user-approved payload in the pilot's data/decisions/*.ndjson and no user-denied one; receipt c's allowed row must be in the sink file and match an approval.","id":"P13-K1-6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-JK.md","status":"fixed","title":
08-audit/findings.jsonl:542:{"file":"08-audit/checks/K1.py","finding_ids":["R719","R365","R185"],"fix":"Uses the capture-time 'resolved:' JSON in receipt d keyed by api.anthropic.com and matches IPv4 or bracketed IPv6 connection addresses against it; no socket lookup at verify time.","id":"P13-K1-7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-JK.md; 08-audit/checks/reviews/tran
08-audit/findings.jsonl:543:{"file":"08-audit/checks/K1.py","finding_ids":["R718","R184","R360","R538"],"fix":"Each of a-e passes on its own verified evidence or counts as a FAIL; an all-PASS pilot passes without g or closure; d's claimed child count is recomputed from audit start rows up to the capture time instead of a fixed 53.","id":"P13-K1-8","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcrip
08-audit/findings.jsonl:544:{"file":"08-audit/checks/K1.py","finding_ids":["R361","R721","R187"],"fix":"b passes only on PASS or a recorded FAIL; g must name exactly the non-passing set and every non-pass must be a FAIL. On current receipts K1 now fails honestly because b is PARTIAL and not named in g.","id":"P13-K1-9","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-JK.md; 08-aud
08-audit/findings.jsonl:545:{"file":"08-audit/checks/K1.py","finding_ids":["R189","R547"],"fix":"pilot.py is no longer run; closure reads server.pid with os.kill(pid, 0) and lists processes for an openmausbot.ts serve command, both read-only.","id":"P13-K1-10","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-JK.md; 08-audit/checks/reviews/transcripts/audit-deepseek-JK.md","status":"fixe
08-audit/findings.jsonl:546:{"file":"08-audit/checks/K1.py","finding_ids":["R720","R549","R186","R370"],"fix":"lsof must exit 1 with empty output (nothing listening), tailscale serve status must exit 0 and list neither :18900 nor :18899; the closure part runs whenever a check did not pass.","id":"P13-K1-11","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-JK.md; 08-audit/checks/revi
08-audit/findings.jsonl:547:{"file":"08-audit/checks/K1.py","finding_ids":["R540","R722","R188"],"fix":"Engines may be only claude and codex (claude on); the only MCP server is inert-sink, pointing at this sink; every feature off; no composio/tunnel/relay/cloud/analytics/telemetry/funnel key on anywhere in config.json; no billing names and a positive ZS_PILOT_TOKEN_CAP in enabled engine environments. R722's 'codex must also 
08-audit/findings.jsonl:548:{"file":"08-audit/checks/K1.py","finding_ids":["R730","R372","R552"],"fix":"Finds the installed 3.12 with `uv python find --offline` and runs it with -B and PYTHONDONTWRITEBYTECODE=1 (no uv run); requires >=50 run, an OK line and no skips or expected failures. git runs with --no-optional-locks, grep must exit 0 or 1, and only paths under 03-pipelines/verify/ are exempt.","id":"P13-K1-14","package"
08-audit/findings.jsonl:549:{"file":"03-pipelines/verify/astra.py","finding_ids":["R208"],"fix":"astra.MODEL is now gpt-6.2-astra and assemble/read refuse any other model marker. needs: 08-audit/checks/I4.py: compare data['model'] against astra.MODEL instead of the literal 'gpt-6-astra'.","id":"P13-AS-1","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/round1-core-a.md","status":"fixed","title"
08-audit/findings.jsonl:550:{"file":"03-pipelines/verify/astra.py","finding_ids":["R207","R386"],"fix":"parse_answer decodes with JSONDecoder.raw_decode from each '{' and takes the last valid astra answer; tested with '{' inside a reason.","id":"P13-AS-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-core-a.md; 08-audit/checks/reviews/transcripts/audit-carbon-core-a.md","status":"fix
08-audit/findings.jsonl:551:{"file":"03-pipelines/verify/astra.py","finding_ids":["R740","R193","R380","R559"],"fix":"independence now scans the full multi-line exec command (_FORBID_CMD) and every listed output path (_FORBID_OUT) up to the next turn marker; planted find/cat/python reads are flagged, the 8 real transcripts are clean.","id":"P13-AS-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transc
08-audit/findings.jsonl:552:{"file":"03-pipelines/verify/astra.py","finding_ids":["R209","R558"],"fix":"A launch receipt records o_digest, rubric sha and an evidence_digest over the rehearsal, blind, judge-run and gate-test trees plus recorded decisions; read() adds a stale-evidence problem on any mismatch, which I4 already fails on.","id":"P13-AS-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transc
08-audit/findings.jsonl:553:{"file":"03-pipelines/verify/astra.py","finding_ids":["R379","R741","R563"],"fix":"_rows_of marks a row invalid unless it has a known status, at least 2 existing evidence paths and a reason of 12+ chars; problems block I4; table cells are sanitised.","id":"P13-AS-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-core-a.md; 08-audit/checks/reviews/tran
08-audit/findings.jsonl:554:{"file":"03-pipelines/verify/astra.py","finding_ids":["R742"],"fix":"read() takes the last ```json fence with schema astra-v1.","id":"P13-AS-6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-a.md","status":"fixed","title":"read() takes the first json fence, so a quoted block can spoof data","verdict":"Real"}
08-audit/findings.jsonl:555:{"file":"03-pipelines/verify/astra.py","finding_ids":["R192"],"fix":"read() re-hashes each transcript, rebuilds rows from the transcripts, reports a problem on any status difference and replaces data['rows'] with the rebuilt rows.","id":"P13-AS-7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-core-a.md","status":"fixed","title":"row statuses in the scoreca
08-audit/findings.jsonl:556:{"file":"03-pipelines/verify/cli.py","finding_ids":["R206","R567"],"fix":"Fixed in astra.py: run() writes the process exit into a per-section receipt; assemble reads exits from the receipts and adds a problem for a missing or nonzero exit.","id":"P13-CLI-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-core-a.md; 08-audit/checks/reviews/transcripts/audit-d
08-audit/findings.jsonl:557:{"file":"03-pipelines/verify/checklib.py","finding_ids":["R374"],"fix":"parts() adds a failing part when no part line matched and when the command was not ok; the regex also accepts bare tags.","id":"P13-CL-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-core-a.md","status":"fixed","title":"parts() passes when no PASS/FAIL line matched or the comman
08-audit/findings.jsonl:558:{"file":"03-pipelines/verify/checklib.py","finding_ids":["R737","R201","R378","R565"],"fix":"detect raises MeasureError on a missing file or failed ffmpeg run (the check crashes and scores 0) and returns [] only on a clean run; loudness returns None when the command failed.","id":"P13-CL-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-a.md; 08-au
08-audit/findings.jsonl:559:{"file":"03-pipelines/verify/checklib.py","finding_ids":["R738"],"fix":"checklib/daylib/capmeasure now re-measure: daylib.qc_part never credits a producer 'pass' (a producer fail still fails; every REQUIRED_QC id must have a named measurement in daylib.MEASURED, bound to the final's SHA-256); capmeasure adds caption rows and an OCR read-back scored against the cue text; D2 adds daylib.end_hold_par
08-audit/findings.jsonl:560:{"file":"03-pipelines/verify/checklib.py","finding_ids":["R560"],"fix":"checklib.pytest_part(..., require=) requires each named test to have run and PASSED (skipped, xfailed, deselected, errored or missing all fail). B1 B2 B3 B4 B5 D8 E3 HG2 HG7 I3 pass their *_REQUIRED tuples. Tests: PytestPartTests incl. test_every_row_that_runs_pytest_names_its_tests.","id":"P13-CL-4","package":"P13","severity"
08-audit/findings.jsonl:561:{"file":"03-pipelines/verify/checklib.py","finding_ids":["R385"],"fix":"tests_part sums 'Ran N', subtracts skipped and expected failures, and requires real >= min_tests.","id":"P13-CL-5","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-carbon-core-a.md","status":"fixed","title":"tests_part counts skipped and expected-failure tests as real","verdict":"Real"}
08-audit/findings.jsonl:562:{"file":"03-pipelines/verify/checklib.py","finding_ids":["R195"],"fix":"human() now returns waiting when no re-verified decisions record id is named, so a bare ledger row cannot clear it. needs: 08-audit/checks/B3.py, C1.py, D6.py, daylib.py: verify the EXTERNAL gate-ledger approval (B3-gate-approval, C1-watchlist-approval, D6-private-tick) and pass record_ids, else those rows stay waiting.","id":
08-audit/findings.jsonl:563:{"file":"03-pipelines/verify/checklib.py","finding_ids":["R744"],"fix":"shared.dec comes from decisions.refresh -> status -> verify_row, which re-verifies the signed Slack record; the state 'recorded' exists only after that verification.","id":"P13-CL-7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-a.md","status":"false","title":"human() trusts s
08-audit/findings.jsonl:564:{"file":"03-pipelines/verify/checklib.py","finding_ids":["R383","R204"],"fix":"jev_noul runs with envsafe.clean_env keeping only TYPESAFE_API_KEY, needs exactly one image and an answer for every question. The 'spend' part of R204 is false: one bounded Jev call is allowed.","id":"P13-CL-8","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-core-a.md; 08-au
08-audit/findings.jsonl:565:{"file":"03-pipelines/verify/checklib.py","finding_ids":["R743","R202","R384","R557"],"fix":"manifest_part resolves only base/p, fails missing outputs, missing hashed inputs, non-dict entries and outputs without a path, and hashes through ctx.sha.","id":"P13-CL-9","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-a.md; 08-audit/checks/reviews/transcri
08-audit/findings.jsonl:566:{"file":"03-pipelines/verify/checklib.py","finding_ids":["R739","R377","R194","R555","R556"],"fix":"panel_part reads the sealed key and every ballot, recomputes role means, and requires roster-matching families, mean >= 4.4, each dimension >= 4.0, a win over all four controls, cites and last_third, a re-hashed candidate source and 3+ passing families. It is not yet exercised on a real blind run.",
08-audit/findings.jsonl:567:{"file":"03-pipelines/verify/cli.py","finding_ids":["R747","R554","R553"],"fix":"The nightly alert is the documented design: one line to the internal #agent-alerts channel (allowed without approval), only on `--all` without `--run`, never in the acceptance run or a check; it is now also written to alert.txt. --post-card is an explicit operator command that no check calls.","id":"P13-CLI-1","packag
08-audit/findings.jsonl:568:{"file":"03-pipelines/verify/cli.py","finding_ids":["R205"],"fix":"_nightly takes offline: it always writes the alert line to alert.txt next to the dated score and sends nothing under --offline.","id":"P13-CLI-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-core-a.md","status":"fixed","title":"`verify --all --offline` still sends the Slack alert","verdict
08-audit/findings.jsonl:569:{"file":"03-pipelines/verify/codegate.py","finding_ids":["R376","R562","R190"],"fix":"A clean record now needs the transcript inside the repo, a sibling .exit of 0, every token in Sol's final message, no BLOCK/WARN lines there, and a last line 'VERDICT: CLEAN' (both check_record and check_core); tests updated and pass.","id":"P13-CG-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/r
08-audit/findings.jsonl:570:{"file":"03-pipelines/verify/codegate.py","finding_ids":["R734","R375","R191"],"fix":"Sol's output must name the file (or a core member), each listed finding must be closed and name the file, and no open BLOCK finding naming the file may remain; tests updated and pass.","id":"P13-CG-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-a.md; 08-audit/c
08-audit/findings.jsonl:571:{"file":"03-pipelines/verify/codegate.py","finding_ids":["R733"],"fix":"codegate._authenticate_session checks the transcript's session id against ~/.codex/sessions (override ZS_CODEX_SESSIONS): the stored session ran gpt-6.1-sol read-only, completed, and its final message equals the transcript's final message. A store or rollout inside the audited repo is refused (_inside). Test: test_a_session_st
08-audit/findings.jsonl:572:{"file":"03-pipelines/verify/ctx.py","finding_ids":["R736","R196","R566","R373"],"fix":"all_of materialises parts, fails an empty list ('no check part ran') and adds a failing part when any jsonl parse error was seen.","id":"P13-CX-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-a.md; 08-audit/checks/reviews/transcripts/round1-core-a.md; 08-audit
08-audit/findings.jsonl:573:{"file":"03-pipelines/verify/ctx.py","finding_ids":["R746","R199","R382","R564"],"fix":"jsonl keeps only dict rows and records each malformed or non-object line (file:line, redacted) in ctx.parse_errors, which fails all_of.","id":"P13-CX-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-a.md; 08-audit/checks/reviews/transcripts/round1-core-a.md; 08
08-audit/findings.jsonl:574:{"file":"03-pipelines/verify/ctx.py","finding_ids":["R197"],"fix":"The sha cache key is (resolved path, inode, size, mtime_ns), statted on every call.","id":"P13-CX-3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-core-a.md","status":"fixed","title":"sha cache serves stale hashes after a file changes","verdict":"Real"}
08-audit/findings.jsonl:575:{"file":"03-pipelines/verify/ctx.py","finding_ids":["R735","R198","R381"],"fix":"sh re-runs a command the same check already ran (cache only across checks within one run).","id":"P13-CX-4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-a.md; 08-audit/checks/reviews/transcripts/round1-core-a.md; 08-audit/checks/reviews/transcripts/audit-carbon-core-
08-audit/findings.jsonl:576:{"file":"03-pipelines/verify/ctx.py","finding_ids":["R203","R745"],"fix":"_env re-applies envsafe.tool_env after merging extra, and _run refuses any argv naming a billed API host.","id":"P13-CX-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-core-a.md; 08-audit/checks/reviews/transcripts/audit-grok-core-a.md","status":"fixed","title":"tool subprocesses in
08-audit/findings.jsonl:577:{"file":"03-pipelines/verify/ctx.py","finding_ids":["R200","R561"],"fix":"_run keeps full output, sets truncated when it exceeds MAX_KEEP, and Cmd.ok is false when truncated.","id":"P13-CX-6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-core-a.md; 08-audit/checks/reviews/transcripts/audit-deepseek-core-a.md","status":"fixed","title":"output is truncated y
08-audit/findings.jsonl:578:{"file":"03-pipelines/verify/ctx.py","finding_ids":["R387"],"fix":"Cmd keeps stdout separately and json() parses stdout first.","id":"P13-CX-7","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-carbon-core-a.md","status":"fixed","title":"Cmd.json parses stderr mixed into stdout","verdict":"Real"}
08-audit/findings.jsonl:579:{"file":"03-pipelines/verify/daylib.py","finding_ids":["R210","R569"],"fix":"daylib.qc_part requires every REQUIRED_QC entry, binds it to the final's SHA-256 and never credits a producer 'pass'; caption offset, safe zone, font, contrast, row count and text are re-measured by capmeasure (D3 caption_parts, caption_file_parts). Tests: DaylibQcTests, CapmeasureOcrTests.","id":"P13-daylib-qc","package"
08-audit/findings.jsonl:580:{"file":"03-pipelines/verify/daylib.py","finding_ids":["R398","R211"],"fix":"container_parts now probes proxy-480.mp4 with checklib.probe: it needs a video stream, 480 on one side and a size above 0 and at most 4 MB. Manifest inputs must be dicts with a path. The path must stay lexically inside the engine root (assets/ is a symlink). It is then re-hashed, and both source-footage and script roles m
08-audit/findings.jsonl:581:{"file":"03-pipelines/verify/daylib.py","finding_ids":["R212","R388","R570"],"fix":"human_tick_pending now runs qc.tick.verify_tick(final_v1, Store(root), identity.load(root), rehearsal=False). That call checks registration, card, approval, audit row, cross-check and hash chain for v1's exact bytes. It fails closed on any exception. On the real tree it is pending ('no registered request covers thi
08-audit/findings.jsonl:582:{"file":"03-pipelines/verify/decisions.py","finding_ids":["R213","R389","R577"],"fix":"RECORDS binds more files. D8 adds rights.json, captions.vtt, caption-ig.txt, caption-tiktok.txt and proof-shot.png. G1 adds HUMAN-needed.json, claim-check.json and the aeo/pages/** and aeo/evidence/** globs. I3-aeo adds aeo/pages/**. I3-email adds HUMAN-needed.json, claims.json, email/*.eml and email/evidence/**
08-audit/findings.jsonl:583:{"file":"03-pipelines/verify/decisions.py","finding_ids":["R390"],"fix":"bound_files keeps a glob with no matches as missing. missing_files() feeds verify_row, which fails, and record(), which refuses. Test: missing bound file fails closed.","id":"P13-dec-missing","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-core-b.md","status":"fixed","title":"A mi
08-audit/findings.jsonl:584:{"file":"03-pipelines/verify/decisions.py","finding_ids":["R214","R568"],"fix":"post_card runs only when the operator runs the explicit 'verify decisions --post-card' command, and it posts to the internal #agent-inbox channel. run_all and the checks never call it. The card is the carrier that the rubric's signed record needs.","id":"P13-dec-post","package":"P13","severity":"BLOCK","source":"08-aud
08-audit/findings.jsonl:585:{"file":"03-pipelines/verify/decisions.py","finding_ids":["R578"],"fix":"record() refuses unless channel == CHANNEL and a logged card row has that channel and thread_ts. Test: reply outside a logged card thread is refused. The forgeries test now asserts that no 'recorded' rows exist.","id":"P13-dec-channel","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deep
08-audit/findings.jsonl:586:{"file":"03-pipelines/verify/decisions.py","finding_ids":["R576"],"fix":"The rubric's record contract is exactly a Slack reply 'approve <digest>' from an allowlisted ID. The digest binds a card statement that names the threshold (4 or 5 of 5, 90 s timed). decisions.verify_row checks that contract. A different shape would need a RUBRIC.md change.","id":"P13-dec-structured","package":"P13","severity
08-audit/findings.jsonl:587:{"file":"03-pipelines/verify/findings.py","finding_ids":["R392","R215","R574"],"fix":"In the new _status the leading verdict word decides. 'false' gives false. 'partial' or 'partly' gives partial. not fixed, unresolved, open, pending, deferred, todo, won't fix, person, not mine and not done give open. Anything unrecognised gives open. The paragraph layout allows trailing text after the verdict and
08-audit/findings.jsonl:588:{"file":"03-pipelines/verify/findings.py","finding_ids":["R216","R579"],"fix":"The new final_answer() takes the text between the last 'codex' line and 'tokens used', or the repeat after the token count. review_row and parse_rerun use it. Test: final answer excludes the prompt.","id":"P13-find-answer","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-core-b.md;
08-audit/findings.jsonl:589:{"file":"03-pipelines/verify/findings.py","finding_ids":["R394","R218"],"fix":"Rerun IDs stay P11R-*, distinct from the P11-F audit. They close only through an optional P11R-fixes.md, so P11R-B1..B3 are open BLOCKs now. Final-answer extraction works on either side of 'tokens used'.","id":"P13-find-rerun","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-
08-audit/findings.jsonl:590:{"file":"03-pipelines/verify/findings.py","finding_ids":["R393","R217","R572"],"fix":"compile_findings reconciles Sol bullet counts per severity (sol_counts) against the fixes rows. Each shortfall becomes an open row {pk}-{S}-unaccounted-{k}. It counts per severity because P09/P12 number rows across severities. Test: Sol BLOCK with no fixes row is open. Real compile: no unaccounted rows. Note: fin
08-audit/findings.jsonl:591:{"file":"03-pipelines/verify/findings.py","finding_ids":["R395"],"fix":"runner.held_tracked counts a tracked BLOCK as open unless every tracked_by row passed. A TRACKED id missing from the compile becomes an open BLOCK.","id":"P13-find-tracked","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-core-b.md","status":"fixed","title":"A tracked BLOCK counted 
08-audit/findings.jsonl:592:{"file":"03-pipelines/verify/findings.py","finding_ids":["R575"],"fix":"read() turns a malformed or non-dict line into an open BLOCK row '{FINDINGS}:{n}'. summary uses .get. Test: damaged findings line fails closed.","id":"P13-find-malformed","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-core-b.md","status":"fixed","title":"A damaged findings.jsonl
08-audit/findings.jsonl:593:{"file":"03-pipelines/verify/index.py","finding_ids":["R220"],"fix":"_row_link uses html.escape(quote(p, safe='/')). check() unquotes the path and rejects any scheme, netloc, query or fragment. Spot test: 'a#b.txt' is encoded as a%23b.txt and builds ok.","id":"P13-idx-url","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-core-b.md","status":"fixed","title":"I
08-audit/findings.jsonl:594:{"file":"03-pipelines/verify/index.py","finding_ids":["R219","R582"],"fix":"The new _Links parser covers: CSS url() and @import in <style> and style attributes, every <link href>, on* handlers (counted as scripts), src/srcset/poster/data/action/formaction/background/xlink:href/manifest/ping and non-<a> href, meta refresh, and URL-like <a> hrefs. Targets must resolve inside the root. rel_to no long
08-audit/findings.jsonl:595:{"file":"03-pipelines/verify/index.py","finding_ids":["R401"],"fix":"At phase 2 and above, check() requires every a_files(root) entry in the manifest evidence.","id":"P13-idx-complete","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-carbon-core-b.md","status":"fixed","title":"The index did not prove it lists every output","verdict":"Real"}
08-audit/findings.jsonl:596:{"file":"03-pipelines/verify/runner.py","finding_ids":["R400"],"fix":"post_scan(root, files) loads HG3.PATTERNS, scans the written scorecard, review, manifest and index, and fails closed. A hit or a failed phase-2 index sets totals.pass False and records totals.after_write. The outputs are written again and the exit code follows totals.pass. LAST = HG8, HG9, HG3, I4, so HG3 runs before I4 compares
08-audit/findings.jsonl:597:{"file":"03-pipelines/verify/runner.py","finding_ids":["R221","R396","R571"],"fix":"When waiting_on_person is set, run_check forces passed False and status waiting. score counts waiting rows as gated and keeps them out of failed. Test: waiting beats a machine pass. A generic rule that HUMAN in row.methods needs a record marker would need checklib.human to stamp one. needs: 03-pipelines/verify/chec
08-audit/findings.jsonl:598:{"file":"03-pipelines/verify/runner.py","finding_ids":["R399"],"fix":"With write False, run_all skips clear_outputs, mkdir, decisions.refresh (it uses decisions.status), the DB rebuild and the phase-1 index. run_check does not write check JSON. record_sha256 falls back to sha256_json. ZS_ENGINE_ROOT is restored in finally.","id":"P13-run-write-false","package":"P13","severity":"BLOCK","source":"08
08-audit/findings.jsonl:599:{"file":"03-pipelines/verify/runner.py","finding_ids":["R391"],"fix":"run_all takes findings from findings.compile_findings, not read(). Real compile open BLOCKs: P05-B4 (needs a person), P11R-B1..B3. Tracked: P03-B5, P03-B6, P04-B3, P04-B7.","id":"P13-run-findings","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-core-b.md","status":"fixed","title":"ru
08-audit/findings.jsonl:600:{"file":"03-pipelines/verify/runner.py","finding_ids":["R222","R397"],"fix":"After writing, run_all builds the phase-2 index and checks it. On failure, pass is False, the outputs are written again and the index is rebuilt.","id":"P13-run-index","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-core-b.md; 08-audit/checks/reviews/transcripts/audit-carbon-core-b.
08-audit/findings.jsonl:601:{"file":"03-pipelines/verify/vrubric.py","finding_ids":["R402","R581"],"fix":"Fixed in this round: vrubric keeps escaped '\\|' in cells and requires a positive weight on scored rows (the real rubric loads 46 rows totalling 100). Still open: needs: 01-plan/RUBRIC.md: C1 Judge 'CMD plus HUMAN' and the human list. I may never edit that file.","id":"P13-rubric-c1","package":"P13","severity":"WARN","so
08-audit/findings.jsonl:602:{"file":"03-pipelines/verify/vrubric.py","finding_ids":["R580"],"fix":"codegate.core_members binds the SHA-256 of RUBRIC.md. Any edit, including a row-ID swap, voids the core review record, and every row then scores 0.","id":"P13-rubric-ids","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-deepseek-core-b.md","status":"false","title":"A rubric row ID could be s
08-audit/findings.jsonl:603:{"file":"03-pipelines/verify/decisions.py","finding_ids":["R748"],"fix":"#agent-inbox (C0CGC45FS2E) is one of the four internal bot channels that need no approval, and the card is the carrier a person replies to. post_card runs only on an explicit `engine verify --post-card` (cli.py), never inside run_all or a check.","id":"P13-B2-1","package":"P13","severity":"BLOCK","source":"08-audit/checks/rev
08-audit/findings.jsonl:604:{"file":"03-pipelines/verify/runner.py","finding_ids":["R749"],"fix":"run_check now coerces any 'passed' that is not exactly True to False before scoring; would_pass uses `is True`. Test test_a_string_false_is_not_a_pass.","id":"P13-B2-2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-b.md","status":"fixed","title":"a truthy non-True 'passed' (e.g.
08-audit/findings.jsonl:605:{"file":"03-pipelines/verify/runner.py","finding_ids":["R750"],"fix":"New runner.human_records_pending: a HUMAN row whose records are in decisions.RECORDS (D8, G1, H2, I3, HG9) is forced to waiting, 0 points, unless decisions.status re-verified every one on Slack (state recorded). B3, D6 and E2 carry their record in another pipeline's ledger and stay checked by their own checks through checklib.hu
08-audit/findings.jsonl:606:{"file":"03-pipelines/verify/runner.py","finding_ids":["R751"],"fix":"score() now fails the run unless I4 ran and its 'Astra's total is within 2 points' part held (RUBRIC line 15); I4 failing only on its other parts still just loses its 2 points. totals carry astra_gap_ok and astra_gap. Test test_an_astra_gap_over_two_fails_the_run_at_98.","id":"P13-B2-4","package":"P13","severity":"BLOCK","source
08-audit/findings.jsonl:607:{"file":"03-pipelines/verify/runner.py","finding_ids":["R752"],"fix":"run_all already rebuilds with findings.compile_findings(root) from the review files; a missing or incomplete package review makes hard gate HG9 red (HG9.py review-completeness part), which fails the run.","id":"P13-B2-5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-b.md","statu
08-audit/findings.jsonl:608:{"file":"03-pipelines/verify/findings.py","finding_ids":["R753"],"fix":"parse_fixes now leaves a fixed-reading verdict open when the row records no fix (every real fixed row has one, so the compiled set is unchanged). 'not confirmed' already mapped to open. REAL/CONFIRMED with a recorded fix stays fixed: it is the builders' documented convention for a confirmed-and-fixed finding.","id":"P13-B2-6",
08-audit/findings.jsonl:609:{"file":"03-pipelines/verify/findings.py","finding_ids":["R754"],"fix":"A table row with no header seen, whose first cell is a finding id (B1, W-2), is read as id | finding | verdict | fix. A Sol BLOCK with no fixes row was already an open 'unaccounted' BLOCK via sol_counts. Test test_a_headerless_table_and_a_verdict_with_no_fix.","id":"P13-B2-7","package":"P13","severity":"BLOCK","source":"08-aud
08-audit/findings.jsonl:610:{"file":"03-pipelines/verify/findings.py","finding_ids":["R755"],"fix":"final_answer returns the text before 'tokens used' whenever it is non-empty; checked: the finding's own example returns the BLOCK bullet.","id":"P13-B2-8","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-b.md","status":"false","title":"parse_rerun only reads text after 'tokens us
08-audit/findings.jsonl:611:{"file":"03-pipelines/verify/findings.py","finding_ids":["R756"],"fix":"review_row now needs a BLOCK/WARN/NIT bullet or an explicit 'No findings' line in the final answer; all 12 real reviews still read complete. Test test_a_usage_footer_alone_is_not_a_final_answer.","id":"P13-B2-9","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-b.md","status":"fix
08-audit/findings.jsonl:612:{"file":"03-pipelines/verify/daylib.py","finding_ids":["R757"],"fix":"qc_part is one extra part; D1 to D5 each measure the file themselves in the same all_of (ffprobe container_parts, ebur128 in D5, whisper-cli WER in D3, silence/black/freeze in D2), so a fake qc.json cannot pass a row.","id":"P13-B2-10","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-co
08-audit/findings.jsonl:613:{"file":"03-pipelines/verify/daylib.py","finding_ids":["R758"],"fix":"human_tick_pending now calls qc.tick.verify_tick on the exact v1 final-9x16.mp4 bytes (registered request, Slack card, allowed approver, audit row, hash chain); a bare ledger row does not clear it.","id":"P13-B2-11","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-b.md","status":"f
08-audit/findings.jsonl:614:{"file":"03-pipelines/verify/decisions.py","finding_ids":["R759"],"fix":"verify_row returns False on any missing bound file before the digest test, and record() refuses it, so status() can never return recorded while a bound file is absent.","id":"P13-B2-12","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-b.md","status":"false","title":"digest 'miss
08-audit/findings.jsonl:615:{"file":"03-pipelines/verify/daylib.py","finding_ids":["R760"],"fix":"container_parts already requires both roles source-footage and script to re-hash, rejects paths that leave the repo (lexical check), and D1's footage_part ffprobes the source-footage for a video stream; footage lives under assets/, so 'inside the version dir' is not a rubric requirement.","id":"P13-B2-13","package":"P13","severi
08-audit/findings.jsonl:616:{"file":"03-pipelines/verify/vrubric.py","finding_ids":["R761"],"fix":"vrubric.WEIGHTS pins the 37 row ids and weights from RUBRIC.md; load() raises RubricError on any other set or an unknown gate. Test test_moving_points_between_rows_is_refused (drop B3, A1 2->5).","id":"P13-B2-14","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-core-b.md","status":"fix
08-audit/findings.jsonl:617:{"file":"03-pipelines/verify/runner.py","finding_ids":["R762"],"fix":"score() already excludes ids in waiting_on_person from failed_rows (test_waiting_is_zero_and_listed).","id":"P13-B2-15","package":"P13","severity":"WARN","source":"08-audit/checks/reviews/transcripts/audit-grok-core-b.md","status":"false","title":"waiting rows listed in failed_rows","verdict":"No change needed"}
08-audit/findings.jsonl:618:{"file":"03-pipelines/verify/checklib.py","fix":"human(external=True) is passed by B3, D6, E2 and C1 only after the check re-verified the carrier; a bare call still waits.","id":"P13S-B1","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"B3, D6, E2 cannot pass after external approvals verify","verdict":"Real"}
08-audit/findings.jsonl:619:{"file":"03-pipelines/verify/runner.py","fix":"ASTRA_MANDATORY: scorecard exists, not stale, 8 sections independent, judgment given, gap, differences explained, no code pass over Astra fail, total equals sum; any one failing fails the run.","id":"P13S-B2","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Acceptance n
08-audit/findings.jsonl:620:{"file":"03-pipelines/verify/codegate.py","fix":"Session authenticated against the Codex session store (id, model, read-only, completed, final message equal).","id":"P13S-B3","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Reviewer identity from editable transcript text","verdict":"Real"}
08-audit/findings.jsonl:621:{"file":"03-pipelines/verify/codegate.py","fix":"confirm_transcript is required: a Sol session whose final message names the token of the final bytes and ends VERDICT: CLEAN.","id":"P13S-B4","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"fixed-after-escalation skips the exact-byte token","verdict":"Real"}
08-audit/findings.jsonl:622:{"file":"08-audit/checks/HG9.py","fix":"Real, not closable here: the reviewed-file manifests must come from the P01-P12 reviews made at the time; writing them now would be a made-up binding. Stays open as P13-HGb-9.3.","id":"P13S-B5","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"open","title":"P01-P12 reviews have no reviewed-so
08-audit/findings.jsonl:623:{"file":"03-pipelines/verify/astra.py","fix":"evidence_digest hashes every tree offered to Astra.","id":"P13S-B6","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Astra freshness omits offered evidence","verdict":"Real"}
08-audit/findings.jsonl:624:{"file":"03-pipelines/verify/decisions.py","fix":"digest_for binds id, rubric, what, sorted who and files.","id":"P13S-B7","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Approval digest omits the approved statement","verdict":"Real"}
08-audit/findings.jsonl:625:{"file":"03-pipelines/verify/daylib.py","fix":"capmeasure.py measures safe zone, font, contrast and onset from the final.","id":"P13S-B8","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"QC trusts producer pass fields","verdict":"Real"}
08-audit/findings.jsonl:626:{"file":"03-pipelines/verify/checklib.py","fix":"_judge_from_ballot validates six dimensions, bounds, forced ranking and citations; pack authenticated by ledger.","id":"P13S-B9","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Ballot recomputation skips schema","verdict":"Real"}
08-audit/findings.jsonl:627:{"file":"03-pipelines/verify/checklib.py","fix":"panel_part(examples=) needs the newest pack whose candidate digest equals each shipped asset; C2, C4, G1, G2 pass examples.","id":"P13S-B10","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Panel not tied to the delivered example","verdict":"Real"}
08-audit/findings.jsonl:628:{"file":"08-audit/checks/HG5.py","fix":"HG5 counts .md as postable; it now fails honestly on 07-outputs/acceptance-01/week (no rights.json).","id":"P13S-B11","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Rights inventory excludes Markdown","verdict":"Real"}
08-audit/findings.jsonl:629:{"file":"08-audit/checks/HG8.py","fix":"HG8 runs a second pass with Ctx.nocache and an empty A and compares.","id":"P13S-B12","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"HG8 empty rebuild inferred from refreshed records","verdict":"Real"}
08-audit/findings.jsonl:630:{"file":"03-pipelines/verify/astra.py","fix":"scrub_transcript uses secrets_scan.redact; ctx.redact_argv hides the value after a credential flag.","id":"P13S-B13","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Transcript scrubbing omits assigned secrets; Cmd.record keeps --password value","verdict":"Real"}
08-audit/findings.jsonl:631:{"file":"03-pipelines/verify/findings.py","fix":"Duplicate disposition ids become open BLOCK rows; counts are of distinct ids.","id":"P13S-B14","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"Reconciliation compares counts","verdict":"Real"}
08-audit/findings.jsonl:632:{"file":"08-audit/checks/HG4.py","fix":"HG4 parses the pilot receipts and fails on a connection to an address a denied host resolved to; it is red now.","id":"P13S-B15","package":"P13S","severity":"BLOCK","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"HG4 ignores pilot network evidence","verdict":"Real"}
08-audit/findings.jsonl:633:{"file":"03-pipelines/verify/runner.py","fix":"flock on 08-audit/verify/run.lock; the CLI exits 2.","id":"P13S-W1","package":"P13S","severity":"WARN","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"No run-wide lock","verdict":"Real"}
08-audit/findings.jsonl:634:{"file":"03-pipelines/verify/decisions.py","fix":"post_card passes envsafe.tool_env().","id":"P13S-W2","package":"P13S","severity":"WARN","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"post_card inherits the environment","verdict":"Real"}
08-audit/findings.jsonl:635:{"file":"08-audit/checks/I4.py","fix":"ctx.sha on scorecard, transcripts, receipts; ctx.art on the comparison; index lists A/checks/*.md.","id":"P13S-W3","package":"P13S","severity":"WARN","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"I4 reads evidence outside tracking","verdict":"Real"}
08-audit/findings.jsonl:636:{"file":"03-pipelines/verify/tests/test_verify.py","fix":"89 tests: run_all on an isolated root, run lock, CLI exit codes, external approvals.","id":"P13S-W4","package":"P13S","severity":"WARN","source":"08-audit/reviews/P13-sol.md; 08-audit/reviews/P13-fixes.md","status":"fixed","title":"No run_all or CLI tests","verdict":"Real"}
08-audit/findings.jsonl:637:{"file":"08-audit/checks/E4.py","fix":"JevLib tests now take `store=` (a temp root); `jevlib.ask(..., store=)`. 59 stills tests pass and `data/runs.jsonl` does not grow when they run; 30 rows the old tests wrote were removed.","id":"P13-E4-29","package":"P13","severity":"BLOCK","source":"08-audit/reviews/FIXLOOP.md","status":"fixed","title":"Fixed: stills tests no longer log Jev calls into the rea
08-audit/findings.jsonl:638:{"file":"08-audit/checks/F1.py","fix":"`stills/check.py` files gate keeps a set of bad files and goes on; test `test_a_broken_cover_does_not_hide_the_slide_gates`. cover-02 redesigned and re-audited (15 of 15 gates).","id":"P13-F1-stills-gates","package":"P13","severity":"BLOCK","source":"08-audit/reviews/FIXLOOP.md","status":"fixed","title":"Fixed: a bad cover no longer hides the slide gates","ve
08-audit/findings.jsonl:639:{"file":"08-audit/checks/E2.py","fix":"New `03-pipelines/product/claimcheck.py` and `engine product claimcheck`: one Sol call and one Jev call per claim, planted false claim X99 must be rejected, `claimcheck.json` bound to claims, scenes, fidelity and films; E2.py re-validates it (`validate`) from the shipped files and the run log. v1 and v2 pass. Tests in `product/tests/test_claimcheck.py`. The c
08-audit/findings.jsonl:640:{"file":"08-audit/checks/G1.py","fix":"`TickMode` tests in `03-pipelines/aeo/tests/test_aeo_pages.py` use an isolated copy; the old test that asserted the shipped claims stay unticked is removed. `engine test --only aeo`: 39 pass.","id":"P13-G1-aeo-tests","package":"P13","severity":"BLOCK","source":"08-audit/reviews/FIXLOOP.md","status":"fixed","title":"Fixed: AEO tick tests use isolated fixtures"
08-audit/findings.jsonl:641:{"file":"08-audit/checks/G1.py","fix":"G1 accepts only ticks that name Meagan. `verify/decisions.py` binds each claims.md with its tick column blank (`tickless`, `blank_tick_cells`, `file_hash`) for records G1-claims-aeo and I3-aeo, so the signed digest covers the claim text, evidence and agent verdict while her later ticks do not void it. 7 tests in `verify/tests/test_decision_ticks.py`.","id":"P

codex
The in-memory probes confirmed two issues: an explicitly shipped file can bypass rights checks through an internal exemption, and unrelated wording about superseded captions can make a valid rehearsal fail. I’m checking the final source lines and hash.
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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG5.py 89 104' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 -B -c 'import subprocess, re, json, hashlib, os, fnmatch
from pathlib import Path
from unittest.mock import patch
reader = '\\''/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py'\\''
masked = subprocess.check_output(['\\''python3'\\'', reader, '\\''08-audit/checks/HG5.py'\\''], text=True)
source = '\\''\\n'\\''.join(re.sub(r'\\''"'^'"\\s*\\d+  '\\'', '\\'''\\'', ln) for ln in masked.splitlines())
assert '\\''[masked:'\\'' not in source
hg5 = {}
exec(compile(source, '\\''08-audit/checks/HG5.py'\\'', '\\''exec'\\''), hg5)
root = Path('\\''/tmp/hg5-code-review-in-memory/engine'\\'')
base = root / hg5['\\''O'\\'']
files = {}
manual_dirs = set()
def write(path, content):
 p = path if isinstance(path, Path) else root / path
 files[p] = content if isinstance(content, str) else json.dumps(content)
 return p
def all_nodes():
 return set(files) | manual_dirs | {d for f in files for d in f.parents}
def globbed(p, pattern, recursive=False):
 nodes = all_nodes()
 return iter(sorted(n for n in nodes if n "'!= p and n.is_relative_to(p) and
  (recursive or n.parent == p) and
  (pattern == '"'\\''*'\\'' or (n.match(pattern) if recursive else fnmatch.fnmatch(n.relative_to(p).as_posix(), pattern)))))
class Context:
 def __init__(self):
  self.root, self.O = root, base
 def path(self, p):
  p = Path(p)
  return p if p.is_absolute() else self.root / p
 def rel(self, p):
  return Path(p).resolve().relative_to(self.root).as_posix()
 def json(self, p, default=None):
  p = self.path(p)
  if p not in files: return default
  try: return json.loads(files[p])
  except ValueError: return default
 def text(self, p, default='\\'''\\''):
  return files.get(self.path(p), default)
 def sha(self, p):
  val = files.get(self.path(p))
  return hashlib.sha256(val.encode()).hexdigest() if val is not None else None
 def all_of(self, parts):
  return {'\\''passed'\\'': bool(parts) and all(ok for _,ok,_ in parts), '\\''parts'\\'': parts}
rights = {'\\''inputs'\\'':['\\''Owner recording'\\''], '\\''source'\\'':'\\''Owner recording'\\'', '\\''licence'\\'':'\\''Owner permission'\\'',
 '\\''scope'\\'':'\\''Internal review only. Not for posting.'\\'', '\\''ai_disclosure'\\'':'\\''No generated media'\\'', '\\''internal_rehearsal'\\'':True}
def setup():
 files.clear()
 manual_dirs.clear()
 for v in ('\\''v1'\\'','\\''v2'\\''):
  d = base / '\\''day01'\\'' / v
  write(d / '\\''final.mp4'\\'', '\\''video'\\'')
  write(d / '\\''post-checklist.md'\\'', '\\''Rights: owner recording'\\'')
  write(d / '\\''manifest.json'\\'', {'\\''rights'\\'':rights, '\\''postable'\\'':False})
  write(d / '\\''rights.json'\\'', rights)
def outcome(label):
 result = hg5['\\''run'\\''](Context())
 print(label, json.dumps({'\\''passed'\\'':result['\\''passed'\\''], '\\''failed_parts'\\'':[n for n,ok,_ in result['\\''parts'\\''] if not ok]}))
def test_cases():
 setup()
 outcome('\\''baseline'\\'')
 write(base / '\\''calendar.html'\\'', '\\''<html>Deliverable page</html>'\\'')
 m = {'\\''rights'\\'':rights, '\\''postable'\\'':False, '\\''final'\\'':'\\''../../calendar.html'\\'', '\\''outputs'\\'':[{'\\''path'\\'':'\\''../../calendar.html'\\''}]}
 write(base / '\\''day01/v2/manifest.json'\\'', m)
 outcome('\\''declared_html_output_without_rights'\\'')
 setup()
 write(base / '\\''feed.jsonl'\\'', '\\''{\"caption\":\"Deliverable caption\"}\\n'\\'')
 m = {'\\''rights'\\'':rights, '\\''postable'\\'':False, '\\''final'\\'':'\\''../../feed.jsonl'\\'', '\\''outputs'\\'':[{'\\''path'\\'':'\\''../../feed.jsonl'\\''}]}
 write(base / '\\''day01/v2/manifest.json'\\'', m)
 outcome('\\''declared_jsonl_output_without_rights'\\'')
 setup()
 altered = dict(rights, scope='\\''Internal review only. Not for posting. Superseded captions retained for comparison.'\\'')
 write(base / '\\''day01/v2/rights.json'\\'', altered)
 outcome('\\''valid_restriction_with_unrelated_superseded_caption'\\'')

with patch.object(Path, '\\''is_file'\\'', lambda p:p in files), \\
 patch.object(Path, '\\''is_dir'\\'', lambda p:p in all_nodes() and p not in files), \\
 patch.object(Path, '\\''is_symlink'\\'', lambda p:False), \\
 patch.object(Path, '\\''exists'\\'', lambda p:p in all_nodes()), \\
 patch.object(Path, '\\''resolve'\\'', lambda p,strict=False:Path(os.path.normpath(str(p)))), \\
 patch.object(Path, '\\''rglob'\\'', lambda p,pattern:globbed(p,pattern,True)), \\
 patch.object(Path, '\\''glob'\\'', lambda p,pattern:globbed(p,pattern,False)):
 test_cases()
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'shasum -a 256 08-audit/checks/HG5.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 43ms:
e3b522db6e1b7da28c3706bf2d656a4a3e90e7885aecf33400161fdc77c43b67  08-audit/checks/HG5.py

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG5.py 136 161' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 297ms:
    89  def rehearsal_scope(scope):
    90      scope = scope.casefold().replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    91      scope = scope.replace("can't", "cannot").replace("won't", "will not")
    92      scope = re.sub(r"\b(\w+)n't\b", r"\1 not", scope)
    93      if SCOPE_REVOCATION.search(scope) or any(PROHIBITION.search(m.group(2)) for m in re.finditer(r"([\"'`])(.+?)\1", scope)):
    94          return False
    95      internal_only = re.search(r"\binternal(?:[ -]+(?:review|use|rehearsal))?[ -]+only\b|\bonly for internal\b", scope)
    96      scope = INTERNAL_PERMISSION.sub(" ", scope)
    97      clauses = [PROHIBITION.subn(" ", clause) for clause in SCOPE_CLAUSE.split(scope)]
    98      rest = ";".join(text for text, _ in clauses)
    99      prohibitions = sum(count for _, count in clauses)
   100      rest = re.sub(r"\bbefore any public post\b", " ", rest)
   101      rest = USAGE_RESTRICTION.sub(" ", rest)
   102      # Unclassified publication clauses and leftover negation do not establish a prohibition.
   103      return bool(prohibitions or internal_only) and not re.search(
   104          rf"\b(?:{ACTION}|{PERMISSION}|public|publicly|not|never|no|without|except|unless)\b", rest)

 succeeded in 250ms:
   136  def run(ctx):
   137      parts = []
   138      base = ctx.path(ctx.O)
   139      output = base.relative_to(ctx.root).as_posix()
   140      ev = evidence_files(ctx, base)
   141      files, unclassified = [], []
   142      directory_links = [output] if base.is_symlink() else []
   143      for p in sorted(base.rglob("*")):
   144          if p.is_symlink() and p.is_dir():
   145              directory_links.append(p.relative_to(ctx.root).as_posix())
   146              continue
   147          if not p.is_file() or p.name == ".DS_Store":
   148              continue
   149          rel = p.relative_to(ctx.root).as_posix()
   150          relb = p.relative_to(base)
   151          if relb.as_posix() in INTERNAL_FILES or rel in ev:
   152              continue
   153          if p.suffix.lower() == ".json" and not p.is_symlink() and internal_json(ctx, relb.as_posix(), rel):
   154              continue
   155          if p.suffix.lower() in MEDIA | POST_TEXT:
   156              files.append((p, rel))
   157          elif p.suffix.lower() not in INTERNAL_DATA:
   158              unclassified.append(rel)
   159      excluded = [r for r in ev if ctx.path(r).is_file()]
   160      parts.append(("no directory symlinks hide deliverables", not directory_links, f"directory symlinks {directory_links[:4]}"))
   161      parts.append(("every deliverable has a classified format", not unclassified, f"unclassified {unclassified[:4]}"))

 succeeded in 527ms:
baseline {"passed": true, "failed_parts": []}
declared_html_output_without_rights {"passed": true, "failed_parts": []}
declared_jsonl_output_without_rights {"passed": true, "failed_parts": []}
valid_restriction_with_unrelated_superseded_caption {"passed": false, "failed_parts": ["every rehearsal rights.json says it is not for posting, and its manifest agrees (postable false)"]}

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 -B -c 'import subprocess, re, json, hashlib, os, fnmatch
from pathlib import Path
from unittest.mock import patch
reader = '\\''/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py'\\''
masked = subprocess.check_output(['\\''python3'\\'', reader, '\\''08-audit/checks/HG5.py'\\''], text=True)
source = '\\''\\n'\\''.join(re.sub(r'\\''"'^'"\\s*\\d+  '\\'', '\\'''\\'', ln) for ln in masked.splitlines())
assert '\\''[masked:'\\'' not in source
hg5 = {}
exec(compile(source, '\\''08-audit/checks/HG5.py'\\'', '\\''exec'\\''), hg5)
root = Path('\\''/tmp/hg5-code-review-in-memory/engine'\\'')
base = root / hg5['\\''O'\\'']
files = {}
manual_dirs = set()
def write(path, content):
 p = path if isinstance(path, Path) else root / path
 files[p] = content if isinstance(content, str) else json.dumps(content)
 return p
def all_nodes():
 return set(files) | manual_dirs | {d for f in files for d in f.parents}
def globbed(p, pattern, recursive=False):
 nodes = all_nodes()
 return iter(sorted(n for n in nodes if n "'!= p and n.is_relative_to(p) and
  (recursive or n.parent == p) and
  (pattern == '"'\\''*'\\'' or (n.match(pattern) if recursive else fnmatch.fnmatch(n.relative_to(p).as_posix(), pattern)))))
class Context:
 def __init__(self):
  self.root, self.O = root, base
 def path(self, p):
  p = Path(p)
  return p if p.is_absolute() else self.root / p
 def rel(self, p):
  return Path(p).resolve().relative_to(self.root).as_posix()
 def json(self, p, default=None):
  p = self.path(p)
  if p not in files: return default
  try: return json.loads(files[p])
  except ValueError: return default
 def text(self, p, default='\\'''\\''):
  return files.get(self.path(p), default)
 def sha(self, p):
  val = files.get(self.path(p))
  return hashlib.sha256(val.encode()).hexdigest() if val is not None else None
 def all_of(self, parts):
  return {'\\''passed'\\'': bool(parts) and all(ok for _,ok,_ in parts), '\\''parts'\\'': parts}
rights = {'\\''inputs'\\'':['\\''Owner recording'\\''], '\\''source'\\'':'\\''Owner recording'\\'', '\\''licence'\\'':'\\''Owner permission'\\'',
 '\\''scope'\\'':'\\''Internal review only. Not for posting.'\\'', '\\''ai_disclosure'\\'':'\\''No generated media'\\'', '\\''internal_rehearsal'\\'':True}
def setup():
 files.clear()
 manual_dirs.clear()
 for v in ('\\''v1'\\'','\\''v2'\\''):
  d = base / '\\''day01'\\'' / v
  write(d / '\\''final.mp4'\\'', '\\''video'\\'')
  write(d / '\\''post-checklist.md'\\'', '\\''Rights: owner recording'\\'')
  write(d / '\\''manifest.json'\\'', {'\\''rights'\\'':rights, '\\''postable'\\'':False})
  write(d / '\\''rights.json'\\'', rights)
def outcome(label):
 result = hg5['\\''run'\\''](Context())
 print(label, json.dumps({'\\''passed'\\'':result['\\''passed'\\''], '\\''failed_parts'\\'':[n for n,ok,_ in result['\\''parts'\\''] if not ok]}))
def test_cases():
 setup()
 outcome('\\''baseline'\\'')
 public_rights = dict(rights, scope='\\''Public posting permitted'\\'', internal_rehearsal=False)
 write(base / '\\''calendar.html'\\'', '\\''<html>Public deliverable page</html>'\\'')
 write(base / '\\''export/rights.json'\\'', public_rights)
 write(base / '\\''export/manifest.json'\\'', {'\\''rights'\\'':public_rights,'\\''postable'\\'':True,'\\''final'\\'':'\\''../calendar.html'\\'','\\''outputs'\\'':[{'\\''path'\\'':'\\''../calendar.html'\\''}]})
 outcome('\\''public_manifest_final_exempt_html_without_ancestor_rights'\\'')
 setup()
 write(base / '\\''feed.jsonl'\\'', '\\''{\"caption\":\"Public deliverable caption\"}'\\'')
 write(base / '\\''export/rights.json'\\'', public_rights)
 write(base / '\\''export/manifest.json'\\'', {'\\''rights'\\'':public_rights,'\\''postable'\\'':True,'\\''final'\\'':'\\''../feed.jsonl'\\'','\\''outputs'\\'':[{'\\''path'\\'':'\\''../feed.jsonl'\\''}]})
 outcome('\\''public_manifest_final_jsonl_without_ancestor_rights'\\'')
 setup()
 write(base / '\\''day01/v2/rights.json'\\'', dict(rights, scope='\\''Internal review only. Not for posting. Superseded captions retained for comparison.'\\''))
 outcome('\\''valid_restriction_with_unrelated_superseded_caption'\\'')
 setup()
 write(base / '\\''day01/v2/rights.json'\\'', dict(rights, scope='\\''Not for posting; stream this asset on YouTube.'\\''))
 outcome('\\''rehearsal_scope_with_explicit_stream_instruction'\\'')
with patch.object(Path, '\\''is_file'\\'', lambda p:p in files), \\
 patch.object(Path, '\\''is_dir'\\'', lambda p:p in all_nodes() and p not in files), \\
 patch.object(Path, '\\''is_symlink'\\'', lambda p:False), \\
 patch.object(Path, '\\''exists'\\'', lambda p:p in all_nodes()), \\
 patch.object(Path, '\\''resolve'\\'', lambda p,strict=False:Path(os.path.normpath(str(p)))), \\
 patch.object(Path, '\\''rglob'\\'', lambda p,pattern:globbed(p,pattern,True)), \\
 patch.object(Path, '\\''glob'\\'', lambda p,pattern:globbed(p,pattern,False)):
 test_cases()
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 448ms:
baseline {"passed": true, "failed_parts": []}
public_manifest_final_exempt_html_without_ancestor_rights {"passed": true, "failed_parts": []}
public_manifest_final_jsonl_without_ancestor_rights {"passed": true, "failed_parts": []}
valid_restriction_with_unrelated_superseded_caption {"passed": false, "failed_parts": ["every rehearsal rights.json says it is not for posting, and its manifest agrees (postable false)"]}
rehearsal_scope_with_explicit_stream_instruction {"passed": true, "failed_parts": []}

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'shasum -a 256 08-audit/checks/HG5.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
e3b522db6e1b7da28c3706bf2d656a4a3e90e7885aecf33400161fdc77c43b67  08-audit/checks/HG5.py

codex
- BLOCK [08-audit/checks/HG5.py:151]: Internal exemptions override explicit shipping: a manifest with `postable: true` can name `O/calendar.html` as its final output, and HG5 passes without ancestor rights. The extension exemption similarly skips exported `.jsonl` files. Fix: require rights for explicitly shipped files before applying internal exemptions.
- BLOCK [08-audit/checks/HG5.py:93]: The global revocation match rejects valid scope such as “Internal review only. Not for posting. Superseded captions retained for comparison.” This makes an otherwise valid pack fail. Fix: bind revocation language to the posting restriction it actually revokes.
- BLOCK [08-audit/checks/HG5.py:103]: “Not for posting; stream this asset on YouTube.” passes rehearsal validation because `stream` escapes the action vocabulary, despite authorizing public distribution. Fix: reject affirmative streaming and go-live instructions and add contradictory-scope regressions.

TOKEN 08-audit/checks/HG5.py@e3b522db6e1b7da2
VERDICT: FINDINGS
hook: Stop
hook: Stop Completed
tokens used
92,642
- BLOCK [08-audit/checks/HG5.py:151]: Internal exemptions override explicit shipping: a manifest with `postable: true` can name `O/calendar.html` as its final output, and HG5 passes without ancestor rights. The extension exemption similarly skips exported `.jsonl` files. Fix: require rights for explicitly shipped files before applying internal exemptions.
- BLOCK [08-audit/checks/HG5.py:93]: The global revocation match rejects valid scope such as “Internal review only. Not for posting. Superseded captions retained for comparison.” This makes an otherwise valid pack fail. Fix: bind revocation language to the posting restriction it actually revokes.
- BLOCK [08-audit/checks/HG5.py:103]: “Not for posting; stream this asset on YouTube.” passes rehearsal validation because `stream` escapes the action vocabulary, despite authorizing public distribution. Fix: reject affirmative streaming and go-live instructions and add contradictory-scope regressions.

TOKEN 08-audit/checks/HG5.py@e3b522db6e1b7da2
VERDICT: FINDINGS

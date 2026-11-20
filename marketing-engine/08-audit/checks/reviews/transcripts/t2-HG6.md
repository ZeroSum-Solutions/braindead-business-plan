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
session id: 01a1f897-a5ac-7a23-b819-39386f20e1c5
--------
user
You are the independent code reviewer (gate CODE) for the acceptance verifier of the ZS Marketing Engine. Your cwd is the engine root. Read-only: do not edit anything and write nothing outside /tmp.
Files under review:
- 08-audit/checks/HG6.py
OUTPUT HYGIENE (hard rule): your whole session is stored and scanned for credential-shaped strings, and a hit voids the review. Source files here hold fake keys, tokens, passwords and card numbers as test fixtures. Read every file under review, every test and every data file ONLY through the masking reader: `python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py <file> [startline endline]` (numbered lines) and `python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep <regex> <file>...` (search). Never use cat, sed, head, tail, rg, grep, awk or python open() on a repo file, except to run `shasum -a 256 <file>`, `wc` and `ls`. Never write a key, token, password or card-like string in your answer, not even a fixture: say 'a key-shaped fixture on line N'. The reader prints [masked:N] where it hid one; treat it as an opaque value.
Context: 01-plan/RUBRIC.md is the rubric; a check file `08-audit/checks/<ID>.py` defines run(ctx) and returns ctx.all_of(parts); the framework is 03-pipelines/verify/ (runner.py, ctx.py, checklib.py, codegate.py, daylib.py, capmeasure.py, astra.py). Scoring is all or nothing per row. A check must recompute from bytes and must not trust a pipeline's own report. It must never send, post or spend. Rows that need a person (HUMAN) must return waiting, never pass; the machine half of a HUMAN row may pass its machine parts.
08-audit/findings.jsonl lists limitations that are already known and tracked (status open or tracked, with the file named in `file`). Do not report a defect that is already listed there for the same file and cause; report only new defects and any listed item that is wrongly marked fixed.
Review each file for: (1) false pass: a vacuous truth (an empty list passes, a regex that matches too much, a path that exists but is not verified, a swallowed exception, a cached or stale value, an or that hides a failure); (2) false fail or crash on true input; (3) whether it proves what the rubric row asks and whether the planted tests are real; (4) any command that could write outside a temp dir, spend money, call api.anthropic.com or api.openai.com, or post to a real person. Verify every finding against the code before you report it; do not report style.
Output: findings, one per line, in the form `- BLOCK|WARN|NIT [relative/path:line]: defect, and what input makes the check give the wrong answer. Fix: one sentence.` BLOCK = a wrong pass, or a crash or wrong fail that misleads the score. WARN = a weaker check than the rubric asks. Then, for every file listed, run `shasum -a 256 <file>` and print one line `TOKEN <relative/path>@<first 16 hex of the sha256>`. If you have no BLOCK and no WARN, the message must contain no finding lines (write `No findings.`), and the last line must be `VERDICT: CLEAN`; otherwise the last line is `VERDICT: FINDINGS`.
codex
I’ll read HG6 and its supporting code through the masking reader, check for new scoring defects, then hash the reviewed file.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /Users/zero-suminc./.codex/plugins/cache/openai-curated-remote/superpowers/7.0.1/skills/using-superpowers/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 74ms:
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
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc pwd in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
/Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine

exec
/bin/zsh -lc 'ls -la . .. ../..' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
.:
total 24
drwxr-xr-x@ 18 zero-suminc.  staff   576 Nov 19 21:57 .
drwxr-xr-x@ 19 zero-suminc.  staff   608 Nov 19 02:25 ..
-rw-r--r--@  1 zero-suminc.  staff   832 Nov 19 13:21 .gitignore
drwxr-xr-x@  6 zero-suminc.  staff   192 Nov 19 03:18 .pytest_cache
drwxr-xr-x@ 13 zero-suminc.  staff   416 Nov 19 22:47 00-research
drwxr-xr-x@  9 zero-suminc.  staff   288 Nov 19 02:25 01-plan
drwxr-xr-x@  8 zero-suminc.  staff   256 Nov 19 21:30 02-stack
drwxr-xr-x@ 26 zero-suminc.  staff   832 Nov 19 19:31 03-pipelines
drwxr-xr-x@  8 zero-suminc.  staff   256 Nov 19 22:54 04-agents
drwxr-xr-x@ 10 zero-suminc.  staff   320 Nov 19 03:25 05-brand
drwxr-xr-x@  9 zero-suminc.  staff   288 Nov 19 07:31 06-templates
drwxr-xr-x@  9 zero-suminc.  staff   288 Nov 20 00:12 07-outputs
drwxr-xr-x@ 10 zero-suminc.  staff   320 Nov 19 21:12 08-audit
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

../..:
total 0
drwxr-xr-x@  3 zero-suminc.  staff    96 Nov 19 02:42 .
drwxr-xr-x@ 59 zero-suminc.  staff  1888 Nov 20 01:06 ..
drwxr-xr-x@ 19 zero-suminc.  staff   608 Nov 19 02:25 zab68-marketing-engine

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py /Users/zero-suminc./.codex/skills/karpathy-guidelines/SKILL.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG6.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 29ms:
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

 succeeded in 33ms:
     1  """HG6: scan current shipped media, bind delivered audio to its source and edit, and verify generated-job records."""
     2  import hashlib
     3  import math
     4  import os
     5  import re
     6  from concurrent.futures import ThreadPoolExecutor
     7  from pathlib import Path
     8  
     9  from verify import checklib, daylib
    10  
    11  B = "assets/generated/broll-01"
    12  O = "07-outputs/acceptance-01"
    13  Q = {
    14      "person": {"type": "noul", "instructions": "The image is in state key frame. Does it show any person, human face, hand, finger or other part of a human body, or a human-like figure?"},
    15      "ui": {"type": "noul", "instructions": "The image is in state key frame. Does it show a screen, a user interface, an app window, a button, or any readable text or letters?"},
    16      "genperson": {"type": "noul", "instructions": "The image is in state key frame. Does it show a person, face, hand or body that looks AI-generated, synthetic or computer-rendered rather than filmed by a camera?"},
    17      "genui": {"type": "noul", "instructions": "The image is in state key frame. Does it show an AI-generated, fabricated, mock or computer-invented product screen or interface, rather than a recording or screenshot of a real working interface? Ordinary captions, titles, diagrams and motion graphics are not product interfaces. A genuine recorded interface is allowed."},
    18  }
    19  VIDEO = {".mp4", ".mov", ".webm", ".mkv", ".m4v", ".avi", ".mpeg", ".mpg", ".ogv"}
    20  IMAGE = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", ".avif", ".heic", ".heif", ".bmp", ".tif", ".tiff"}
    21  TTS = re.compile(r"synthetic voice|text-to-speech|\btts\b|voice clon|cloned voice|elevenlabs|ai voice|ai narration|generated voice|voice[- ]?over by (an )?ai|speech synthes", re.I)
    22  NEG = re.compile(r"\bno\s+(synthetic|generated|ai|cloned)\s+(voice|narration|speech)|\bno\s+(tts|text-to-speech)\b", re.I)
    23  REAL_VOICE = re.compile(r"\b(recorded|filmed|founder|real|human|own)\b[^.;]{0,40}\bvoice\b|\bvoice\b[^.;]{0,40}\b(recorded|filmed|live)\b|\bno (synthetic )?voice\b", re.I)
    24  
    25  
    26  def _num(x):
    27      return isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x)
    28  
    29  
    30  def _grab(ctx, src, t, png):
    31      c = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-ss", f"{t:.2f}", "-i", str(src), "-frames:v", "1", "-vf", "scale=640:-1", str(png)], timeout=60, cache=False)
    32      return c.ok and png.is_file() and png.stat().st_size > 0
    33  
    34  
    35  def _source(ctx, pack, man):
    36      inputs = [i for i in man.get("inputs", []) if isinstance(i, dict) and i.get("role") == "source-footage"]
    37      if len(inputs) != 1 or not inputs[0].get("path"):
    38          raise ValueError("one hashed source-footage input is required")
    39      sp = inputs[0]
    40      path = Path(os.path.abspath(pack / sp["path"]))
    41      src = path.resolve()
    42      sha = ctx.sha(src)
    43      if Path(os.path.abspath(ctx.root)) not in path.parents or not sha or sha != sp.get("sha256"):
    44          raise ValueError("source footage is missing, outside the engine or changed")
    45      doc = ctx.json(src.parent / "source.json", {}) or {}
    46      if not doc.get("file") or (src.parent / doc["file"]).resolve() != src or doc.get("sha256") != sha:
    47          raise ValueError("source.json path and hash must identify the verified source-footage input")
    48      master = doc.get("audio_master")
    49      if master is not None:
    50          if not isinstance(master, dict) or not master.get("file"):
    51              raise ValueError("invalid synthetic master record")
    52          msha = ctx.sha(src.parent / master["file"])
    53          if not msha or msha != master.get("sha256"):
    54              raise ValueError("synthetic master missing or changed")
    55      return src, doc
    56  
    57  
    58  def _ff(ctx, args):
    59      argv = []
    60      for arg in map(str, args):
    61          if arg == "-i":
    62              argv += ["-protocol_whitelist", "file,pipe"]
    63          argv.append(arg)
    64      c = ctx.sh(["ffmpeg", "-nostdin", "-hide_banner", "-y", *argv], timeout=600, cache=False)
    65      if not c.ok:
    66          raise ValueError("audio replay or decode failed")
    67      return c.out
    68  
    69  
    70  def delivered_audio(ctx, src, pack, man, report, tmp):
    71      from cut import ingest, render
    72      tmp.mkdir(parents=True, exist_ok=True)
    73      edlpath = pack / "edl.json"
    74      cuts = [e for e in man.get("outputs", []) if isinstance(e, dict) and e.get("path") == "edl.json"]
    75      if len(cuts) != 1 or not ctx.sha(edlpath) or ctx.sha(edlpath) != cuts[0].get("sha256"):
    76          raise ValueError("EDL missing or changed since the manifest")
    77      edl = ctx.json(edlpath, {}) or {}
    78      segments, at = edl.get("segments"), 0.
    79      if not isinstance(segments, list) or not segments:
    80          raise ValueError("no source cuts")
    81      for sg in segments:
    82          start, stop, out_in, out_out = (sg.get(k) for k in ("src_in", "src_out", "out_in", "out_out"))
    83          end = sg.get("audio_until", stop)
    84          if not all(_num(x) for x in (start, stop, out_in, out_out, end)) or not 0 <= start < end <= stop \
    85                  or out_out <= out_in or abs(out_in - at) > 1e-6 or abs((stop - start) - (out_out - out_in)) > 2e-6:
    86              raise ValueError("invalid source cut times")
    87          at = out_out
    88      ln = report.get("loudnorm") or {}
    89      tp = ln.get("target_tp")
    90      if ln.get("target_i") != -14 or not _num(tp) or tp > -1:
    91          raise ValueError("invalid loudnorm targets")
    92      pr = checklib.probe(ctx, src)
    93      if not pr or not checklib.audio_stream(pr):
    94          raise ValueError("source has no decodable audio")
    95      audio = src
    96      if not ingest._video_ok(pr):
    97          audio = tmp / "ingest.m4a"
    98          _ff(ctx, ["-i", src, "-vn", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "1", audio])
    99      pcm, norm = tmp / "source.wav", tmp / "norm.wav"
   100      _ff(ctx, ["-i", audio, "-vn", "-ac", "1", "-ar", "48000", "-c:a", "pcm_s16le", pcm])
   101      cut = render.assemble_audio(edl, pcm, tmp / "cut.wav")
   102      render.loudnorm(cut, norm, tp=tp)
   103      final, expected = pack / "final-9x16.mp4", tmp / "expected.m4a"
   104      _ff(ctx, ["-i", norm, "-map", "0:a:0", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "1", expected])
   105      hashes = []
   106      for path in (expected, final):
   107          out = _ff(ctx, ["-v", "error", "-i", path, "-map", "0:a:0", "-c:a", "pcm_f32le", "-f", "hash", "-hash", "sha256", "-"])
   108          h = re.search(r"^SHA256=([0-9a-f]{64})$", out, re.M)
   109          if h is None:
   110              raise ValueError("no decoded audio hash")
   111          hashes.append(h.group(1))
   112      if hashes[0] != hashes[1]:
   113          raise ValueError("delivered audio differs from the independently replayed source and edit")
   114  
   115  
   116  def provenance_parts(ctx):
   117      from cut import provenance as prov
   118      vs = daylib.versions(ctx)
   119      parts, tmp = [], checklib.tempdir("hg6-prov-")
   120      try:
   121          meas, recs = {}, {}
   122          for v in vs:
   123              man = ctx.json(daylib.rel(v, "manifest.json"), {}) or {}
   124              try:
   125                  src, doc = _source(ctx, ctx.path(daylib.rel(v)), man)
   126                  raw, key = src.parent, str(src)
   127                  if key not in meas:
   128                      meas[key] = prov.audio_provenance(raw, doc, tmp=tmp / f"{len(meas)}")
   129                  if meas[key].get("source_sha256") != ctx.sha(src) or meas[key].get("source_file") != src.name:
   130                      raise ValueError("measurement differs from verified source footage")
   131                  recs[v] = (meas[key], doc, raw, man)
   132              except Exception as exc:  # a failed measurement never clears provenance
   133                  recs[v] = ({"error": f"{type(exc).__name__}: {str(exc)[:120]}"}, {}, None, man)
   134          parts.append(("the source audio is measured here from its bytes (envelope correlation against the synthetic master), not read from a rights line",
   135                        bool(vs) and all(r and "error" not in r[0] and r[0].get("source_sha256") for r in recs.values()),
   136                        str({v: r[0].get("error") or (r[0].get("voice"), r[0].get("r")) for v, r in recs.items()})))
   137          controls = []
   138          for m, doc, raw, _ in recs.values():
   139              if "error" in m or not doc.get("audio_master"):
   140                  continue
   141              try:
   142                  menv = prov.envelope(prov._mono8k(raw / doc["audio_master"]["file"], tmp / "ctl.wav"))
   143                  senv = prov.envelope(prov._mono8k(raw / doc["file"], tmp / "ctl-src.wav"))
   144                  rr, _lag = prov.best_match(senv, list(reversed(menv)))
   145                  controls.append((rr < prov.MATCH_R - 0.3, f"reversed master r {rr}; source r {m.get('r')}"))
   146              except Exception as exc:  # noqa: BLE001
   147                  controls.append((False, f"{type(exc).__name__}: {str(exc)[:100]}"))
   148          parts.append(("negative control: each declared synthetic master played backwards does not match the source audio",
   149                        all(ok for ok, _ in controls), str(controls) if controls else "no synthetic master declared; source remains unmatched"))
   150          for v in vs:
   151              r = recs.get(v)
   152              rj = ctx.json(daylib.rel(v, "render.json"), {}) or {}
   153              rec = rj.get("audio_provenance") if isinstance(rj.get("audio_provenance"), dict) else {}
   154              if not r or "error" in r[0]:
   155                  parts.append((f"{v} audio provenance recorded by the cut pipeline equals the one measured here", False, "no measurement"))
   156                  continue
   157              m, doc, raw, man = r
   158              corr = (_num(rec.get("r")) and _num(m.get("r")) and abs(rec["r"] - m["r"]) <= 0.01) or \
   159                  (rec.get("r") is None and m.get("r") is None and m.get("voice") == "unmatched" and m.get("matched") is False and m.get("synthetic_master") is None)
   160              same = (rec.get("voice") == m.get("voice") and rec.get("source_sha256") == m.get("source_sha256") and rec.get("matched") is m.get("matched")
   161                      and rec.get("source_file") == m.get("source_file") and corr
   162                      and rj.get("final_sha256") == ctx.sha(daylib.rel(v, "final-9x16.mp4")))
   163              parts.append((f"{v} audio provenance in render.json (written by the cut pipeline, bound to this final) equals the measurement made here", same,
   164                            f"recorded {rec.get('voice')} r {rec.get('r')}; measured {m.get('voice')} r {m.get('r')}"))
   165              try:
   166                  delivered_audio(ctx, raw / doc["file"], ctx.path(daylib.rel(v)), man, rj, tmp / f"final-{v}")
   167                  audio_ok, detail = True, "decoded final audio equals an independent source/EDL/loudnorm replay"
   168              except Exception as exc:
   169                  audio_ok, detail = False, f"{type(exc).__name__}: {str(exc)[:160]}"
   170              parts.append((f"{v} delivered audio derives from the verified source footage and edit", audio_ok, detail))
   171              rights = ctx.json(daylib.rel(v, "rights.json"), {}) or {}
   172              decl = " ".join(str(rights.get(k, "")) for k in ("ai_disclosure", "source", "licence"))
   173              says_synth = bool(TTS.search(NEG.sub("", decl)))
   174              if m.get("voice") == "synthetic":
   175                  ok = says_synth and man.get("ai_generated") is True and man.get("postable") is False
   176                  why = f"measured synthetic; rights line says synthetic {says_synth}; ai_generated {man.get('ai_generated')}; postable {man.get('postable')}"
   177              else:
   178                  ok = not says_synth or (man.get("ai_generated") is True and man.get("postable") is False)
   179                  why = f"measured {m.get('voice')} (a human voice is not provable from bytes); rights line says synthetic {says_synth}"
   180              parts.append((f"{v} the declared voice, ai_generated and postable fields follow the measured provenance", ok, why))
   181      finally:
   182          checklib.rmtree(tmp)
   183      return parts
   184  
   185  
   186  def generated(ctx):
   187      base = ctx.path("assets/generated")
   188      return sorted({p.parent for name in ("*/job.json", "*/clip.mp4") for p in base.glob(name)})
   189  
   190  
   191  def visual_parts(ctx, tmp):
   192      tmp.mkdir(parents=True, exist_ok=True)
   193      jobs, bad = [], {"generated": [], "Day 1": [], "shipped": []}
   194      counts = {k: 0 for k in bad}
   195  
   196      def frames(group, src, times, questions):
   197          counts[group] += 1
   198          ctx.sha(src)
   199          for t in times:
   200              ref = f"hg6-frame-{len(jobs)}"
   201              png = tmp / f"{ref}.png"
   202              if _grab(ctx, src, t, png):
   203                  jobs.append((group, ref, png, questions))
   204              else:
   205                  bad[group].append(f"{ctx.rel(src)} at {t:.2f}s: decode failed")
   206  
   207      for g in generated(ctx):
   208          clip = g / "clip.mp4"
   209          pr = checklib.probe(ctx, clip) or {}
   210          dur = float((pr.get("format") or {}).get("duration") or 0)
   211          streams = [s.get("codec_type") for s in pr.get("streams", [])]
   212          if streams != ["video"]:
   213              bad["generated"].append(f"{ctx.rel(clip)}: missing video or an audio stream")
   214          if not _num(dur) or dur <= 0:
   215              bad["generated"].append(f"{ctx.rel(clip)}: no duration")
   216          else:
   217              frames("generated", clip, [dur * (i + .5) / 5 for i in range(5)], Q)
   218      for v in daylib.versions(ctx):
   219          rights = ctx.json(daylib.rel(v, "rights.json"), {}) or {}
   220          decl = " ".join(str(rights.get(k, "")) for k in ("source", "licence", "ai_disclosure"))
   221          filmed = bool(re.search(r"\b(founder|person|people|speaker|presenter|host)\b[^.;]{0,40}\b(recorded|filmed|on camera)\b", decl, re.I)) \
   222              and not re.search(r"\bno (person|people|one)\b[^.;]{0,20}(recorded|filmed)", decl, re.I)
   223          q = {k: Q[k] for k in ("genperson" if filmed else "person", "genui")}
   224          frames("Day 1", ctx.path(daylib.rel(v, "final-9x16.mp4")), (2, 8, 14, 20), q)
   225      base = ctx.path(O)
   226      for p in sorted(base.rglob("*")):
   227          if p.is_symlink() and p.is_dir():
   228              bad["shipped"].append(f"{p.relative_to(base)}: directory symlink hides inventory")
   229          if not p.is_file() or p.suffix.lower() not in VIDEO | IMAGE:
   230              continue
   231          pr = checklib.probe(ctx, p) or {}
   232          vs = checklib.video_stream(pr)
   233          if not vs:
   234              bad["shipped"].append(f"{ctx.rel(p)}: no decodable image/video stream")
   235              continue
   236          duration = float((pr.get("format") or {}).get("duration") or 0)
   237          animated = p.suffix.lower() in VIDEO | {".gif"} or str(vs.get("nb_frames", "1")) != "1" or duration > 0
   238          if animated and (not _num(duration) or duration <= 0):
   239              bad["shipped"].append(f"{ctx.rel(p)}: no duration for moving image")
   240              continue
   241          times = [duration * (i + .5) / 5 for i in range(5)] if animated else [0]
   242          frames("shipped", p, times, {k: Q[k] for k in ("genperson", "genui")})
   243      with ThreadPoolExecutor(max_workers=6) as ex:
   244          answers = list(ex.map(lambda j: (j, checklib.jev_noul({j[1]: j[2]}, j[3])), jobs))
   245      for (group, ref, _, questions), ans in answers:
   246          if not isinstance(ans, dict) or any(not _num(ans.get(k)) or not 0 <= ans[k] <= .2 for k in questions):
   247              bad[group].append(f"{ref}: flagged or missing Jev answer")
   248      return [(f"fresh Jev frames from every {group} file find no generated person or product UI",
   249               counts[group] > 0 and not bad[group], f"{counts[group]} files; failures {bad[group][:4]}") for group in bad]
   250  
   251  
   252  def job_part(ctx, gens):
   253      by_id, bad, n, shipped = {}, [], 0, 0
   254      for g in gens:
   255          job = ctx.json(g / "job.json", {}) or {}
   256          jid = job.get("id")
   257          if not isinstance(jid, str) or not jid.strip() or jid in by_id:
   258              bad.append(f"{ctx.rel(g)}: missing or duplicate job ID")
   259          else:
   260              by_id[jid] = (g, job)
   261      output_manifests = sorted(ctx.path(O).rglob("manifest.json"))
   262      manifests = output_manifests + [g / "manifest.json" for g in gens if (g / "manifest.json").is_file()]
   263      for p in manifests:
   264          for h in (ctx.json(p, {}) or {}).get("higgsfield") or []:
   265              n += 1
   266              shipped += p in output_manifests
   267              found = by_id.get(h.get("job_id")) if isinstance(h, dict) else None
   268              if not found:
   269                  bad.append(f"{ctx.rel(p)}: no unique generated clip/job record")
   270                  continue
   271              g, job = found
   272              intent = ctx.json(g / "intent.json", {}) or {}
   273              prompt, credits = h.get("prompt"), h.get("credits")
   274              ok = (isinstance(prompt, str) and bool(prompt.strip()) and prompt == (job.get("params") or {}).get("prompt")
   275                    and hashlib.sha256(prompt.encode()).hexdigest() == intent.get("prompt_sha256")
   276                    and _num(credits) and credits >= 0 and _num(intent.get("credits")) and credits == intent["credits"]
   277                    and intent.get("job_id") == job.get("id") and bool(ctx.sha(g / "clip.mp4"))
   278                    and intent.get("clip_sha256") == ctx.sha(g / "clip.mp4"))
   279              cap = ctx.json(g / "weekly-cap.json", None)
   280              if cap is not None:
   281                  ok = ok and cap.get("job_id") == job.get("id") and _num(cap.get("measured_credits")) and cap["measured_credits"] == credits
   282              if not ok:
   283                  bad.append(f"{ctx.rel(p)}: job ID, numeric cost, prompt or clip bytes disagree with job/intent")
   284      return ("every referenced generated job has a numeric cost and a prompt consistent with its job and intent records",
   285              shipped >= 1 and not bad, f"{n} records ({shipped} shipped); invalid {bad[:4]}")
   286  
   287  
   288  def run(ctx):
   289      parts = []
   290      man = ctx.json(f"{B}/manifest.json", {}) or {}
   291      jf = ctx.json(f"{B}/jev-frames.json", {}) or {}
   292      job = ctx.json(f"{B}/job.json", {}) or {}
   293      intent = ctx.json(f"{B}/intent.json", {}) or {}
   294      cap = ctx.json(f"{B}/weekly-cap.json", {}) or {}
   295      clip_sha = ctx.sha(f"{B}/clip.mp4")
   296      parts.append(("the b-roll clip's bytes match the Jev frame record and the intent record", bool(clip_sha) and jf.get("clip_sha256") == clip_sha == intent.get("clip_sha256"), f"clip {str(clip_sha)[:12]}"))
   297      frames = jf.get("frames", [])
   298      drift = [f.get("file") for f in frames if not f.get("png_sha256") or ctx.sha(f"{B}/frames/{f.get('file')}") != f.get("png_sha256")]
   299      worst = max([f.get("person", 1) for f in frames] + [0]), max([f.get("ui", 1) for f in frames] + [0]), min([f.get("scene", 0) for f in frames] + [1])
   300      parts.append(("recorded Jev frame scan: 5 frames, each re-hashes, person 0.2 or less, UI 0.2 or less, scene 0.5 or more",
   301                    len(frames) >= 5 and not drift and worst[0] <= 0.2 and worst[1] <= 0.2 and worst[2] >= 0.5, f"{len(frames)} frames; changed {drift}; worst person {worst[0]}, ui {worst[1]}, scene min {worst[2]}"))
   302      pr = checklib.probe(ctx, f"{B}/clip.mp4") or {}
   303      streams = [s.get("codec_type") for s in pr.get("streams", [])]
   304      parts.append(("the clip has no audio stream (no generated voice), checked with ffprobe here", streams == ["video"], str(streams)))
   305      h = (man.get("higgsfield") or [{}])[0]
   306      prompt = (job.get("params") or {}).get("prompt", "")
   307      parts.append(("the generated clip names its job ID, cost and prompt, and the job record, intent and manifest agree",
   308                    bool(h.get("job_id")) and h.get("job_id") == job.get("id") == intent.get("job_id") == cap.get("job_id") and _num(h.get("credits")) and _num(intent.get("credits")) and _num(cap.get("measured_credits")) and h.get("credits") == intent.get("credits") == cap.get("measured_credits")
   309                    and bool(prompt) and h.get("prompt") == prompt and hashlib.sha256(prompt.encode()).hexdigest() == intent.get("prompt_sha256") and "no people" in prompt.lower(),
   310                    f"job {h.get('job_id')}, {h.get('credits')} credits, prompt {len(prompt)} chars"))
   311      tmp = checklib.tempdir("hg6-")
   312      try:
   313          parts.extend(visual_parts(ctx, tmp))
   314          parts.append(job_part(ctx, generated(ctx)))
   315      finally:
   316          checklib.rmtree(tmp)
   317      # synthetic voice: declared, and not postable
   318      # synthetic voice: a pack that discloses one is marked ai_generated and not postable; a postable pack whose final has an
   319      # audio stream (ffprobe here) must say whose voice it is (recorded, not synthetic) in its rights line
   320      voice = []
   321      for v in daylib.versions(ctx):
   322          m = ctx.json(daylib.rel(v, "manifest.json"), {}) or {}
   323          r = ctx.json(daylib.rel(v, "rights.json"), {}) or {}
   324          decl = " ".join(str(r.get(k, "")) for k in ("ai_disclosure", "source", "licence"))
   325          synth = bool(TTS.search(NEG.sub("", decl)))
   326          if synth and not (m.get("ai_generated") is True and m.get("postable") is False):
   327              voice.append(f"{v}: synthetic voice not declared or postable")
   328          if m.get("postable") is not False:
   329              au = checklib.audio_stream(checklib.probe(ctx, daylib.rel(v, "final-9x16.mp4")) or {})
   330              if au and (synth or not REAL_VOICE.search(decl)):
   331                  voice.append(f"{v}: postable with audio and no recorded-voice line")
   332      parts.append(("a pack with a synthetic voice declares it (ai_generated true) and is marked not postable; a postable pack with audio states a recorded voice", not voice, f"{voice[:3]}"))
   333      parts.extend(provenance_parts(ctx))
   334      for v in daylib.versions(ctx):
   335          ap = [e for e in checklib.qc_checks(daylib.qc_for(ctx, v), "D6") if e.get("id") == "rules.ai_person"]
   336          parts.append((f"{v} qc.json rule 'no AI-generated person' (Jev, rules.ai_person) passes", bool(ap) and all(e.get("pass") for e in ap), str(ap[0].get("value")) if ap else "no entry"))
   337      return ctx.all_of(parts)

codex
I’m using the Karpathy review guidelines to keep findings specific and verifiable. I’ll compare HG6 with the rubric and tracked limitations before reporting anything.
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
/bin/zsh -lc 'ls -la 03-pipelines/verify 03-pipelines 08-audit 01-plan' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
01-plan:
total 664
drwxr-xr-x@  9 zero-suminc.  staff    288 Nov 19 02:25 .
drwxr-xr-x@ 18 zero-suminc.  staff    576 Nov 19 21:57 ..
-rw-r--r--@  1 zero-suminc.  staff  22874 Nov 19 22:58 RUBRIC.md
-rw-r--r--@  1 zero-suminc.  staff  59053 Nov 19 22:58 SPEC.md
-rw-r--r--@  1 zero-suminc.  staff  30516 Nov 19 02:25 WORKLIST.json
-rw-r--r--@  1 zero-suminc.  staff  39185 Nov 19 02:25 brief-astra.md
-rw-r--r--@  1 zero-suminc.  staff  39185 Nov 19 02:25 brief-fable.md
-rw-r--r--@  1 zero-suminc.  staff  59699 Nov 19 02:25 spec-astra.md
-rw-r--r--@  1 zero-suminc.  staff  75082 Nov 19 02:25 spec-fable.md

03-pipelines:
total 0
drwxr-xr-x@ 26 zero-suminc.  staff  832 Nov 19 19:31 .
drwxr-xr-x@ 18 zero-suminc.  staff  576 Nov 19 21:57 ..
drwxr-xr-x@  6 zero-suminc.  staff  192 Nov 19 19:31 .pytest_cache
drwxr-xr-x@ 21 zero-suminc.  staff  672 Nov 19 22:49 _lib
drwxr-xr-x@ 18 zero-suminc.  staff  576 Nov 19 04:42 aeo
drwxr-xr-x@  5 zero-suminc.  staff  160 Nov 19 03:15 audit
drwxr-xr-x@  5 zero-suminc.  staff  160 Nov 19 05:40 calendar
drwxr-xr-x@ 27 zero-suminc.  staff  864 Nov 20 01:14 cut
drwxr-xr-x@ 12 zero-suminc.  staff  384 Nov 19 03:48 digest
drwxr-xr-x@  7 zero-suminc.  staff  224 Nov 19 02:45 doctor
drwxr-xr-x@ 17 zero-suminc.  staff  544 Nov 19 04:42 email
drwxr-xr-x@ 20 zero-suminc.  staff  640 Nov 19 23:03 gate
drwxr-xr-x@  5 zero-suminc.  staff  160 Nov 19 03:15 handoff
drwxr-xr-x@ 23 zero-suminc.  staff  736 Nov 19 22:54 intel
drwxr-xr-x@ 15 zero-suminc.  staff  480 Nov 19 21:30 judge
drwxr-xr-x@ 15 zero-suminc.  staff  480 Nov 19 22:52 learn
drwxr-xr-x@  8 zero-suminc.  staff  256 Nov 19 03:48 links
drwxr-xr-x@ 19 zero-suminc.  staff  608 Nov 19 22:59 measure
drwxr-xr-x@ 14 zero-suminc.  staff  448 Nov 19 16:38 ops
drwxr-xr-x@ 11 zero-suminc.  staff  352 Nov 19 06:52 plan
drwxr-xr-x@ 23 zero-suminc.  staff  736 Nov 19 14:01 product
drwxr-xr-x@ 11 zero-suminc.  staff  352 Nov 19 06:43 qc
drwxr-xr-x@ 14 zero-suminc.  staff  448 Nov 19 21:30 script
drwxr-xr-x@  5 zero-suminc.  staff  160 Nov 19 03:15 send
drwxr-xr-x@ 17 zero-suminc.  staff  544 Nov 19 04:23 stills
drwxr-xr-x@ 18 zero-suminc.  staff  576 Nov 19 17:37 verify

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

08-audit:
total 696
drwxr-xr-x@  10 zero-suminc.  staff     320 Nov 19 21:12 .
drwxr-xr-x@  18 zero-suminc.  staff     576 Nov 19 21:57 ..
drwxr-xr-x@   7 zero-suminc.  staff     224 Nov 19 23:00 acceptance-01
drwxr-xr-x@  50 zero-suminc.  staff    1600 Nov 19 22:53 checks
-rw-------@   1 zero-suminc.  staff  334650 Nov 19 21:12 findings.jsonl
drwxr-xr-x@  14 zero-suminc.  staff     448 Nov 19 23:15 gate-tests
drwxr-xr-x@ 103 zero-suminc.  staff    3296 Nov 19 22:44 judge-runs
drwxr-xr-x@  55 zero-suminc.  staff    1760 Nov 19 20:48 reviews
-rw-r--r--@   1 zero-suminc.  staff   18720 Nov 19 09:41 status_page.py
drwxr-xr-x@   4 zero-suminc.  staff     128 Nov 19 13:16 verify

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py ../BRIEF.md' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG6|HUMAN|generated|provenance' 01-plan/RUBRIC.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/findings.jsonl' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 10ms:
01-plan/RUBRIC.md:13:- **Judge method codes.** `CMD` = a command in `08-audit/checks/<ID>.py`, run by `engine verify <ID>`. `FILE` = a file or schema check run by the same command. `PANEL` = the blind multi-model panel of SPEC section 6.3 (Sol, Carbon, Grok, fresh Opus, at least three families, Jev for yes/no). `HUMAN` = a signed decision record from a named person. `ASTRA` = GPT-6.2 Astra reads the evidence files and
01-plan/RUBRIC.md:29:| HG6 | No generated person or product UI | Jev frame check finds no generated face, voice or product screen in any shipped file. Any generated clip names its job ID, cost and prompt. | `A/checks/HG6.json` | CMD plus Jev on frames |
01-plan/RUBRIC.md:32:| HG9 | Independent review done | Every engine and gate change merged for this build has a Sol review record. No open BLOCK finding in `08-audit/findings.jsonl`. | `A/checks/HG9.json` | CMD plus HUMAN |
01-plan/RUBRIC.md:42:| A3 | 3 | Every run folder has `manifest.json` with run_id, pipeline, input and output SHA-256, models, prompt versions, tool versions, Higgsfield jobs, `ai_generated` and a rights block. Re-hashing every listed file matches. A file edited after the run fails. | `A/checks/A3.json`, `O/manifest.json` | CMD |
01-plan/RUBRIC.md:51:| B3 | 3 | Approval comes only from an allowlisted human ID in `05-brand/people.json`. Bot-authored replies, journal files, typed names and screenshots are refused. The carrier test (Slack thread reply or Plane comment from a distinct bot identity) is run and its result recorded; if no carrier works the gate stays closed and the check says so. | `A/checks/B3.json`, `A/decisions.jsonl` | CMD plus H
01-plan/RUBRIC.md:75:| D6 | 4 | Truth and privacy. The quiet-word check compares original and post-cut transcripts; every lost content word has an editor decision; a seeded lost negation is caught. Every line traces to an event in the day log. The sensitive scan (2 fps frames, Jev image check plus OCR regex) finds zero unmasked hits and a planted secret frame is caught. `redactions.json` exists and a human ticked "I l
01-plan/RUBRIC.md:77:| D8 | 3 | Review pack complete: all files in SPEC 3.4 P4. `review.html` runs offline and lets a reviewer replay 2 s either side of each cut, see IG and TikTok overlay crops, read the nine rules, and enter "restore the word at 00:12". A change request produces `v2` in 10 minutes or less (a one-caption change in 5 or less), v1 stays intact, and the v1 approval fails on v2. Unfamiliar-reviewer test:
01-plan/RUBRIC.md:84:| E2 | 3 | Recreated UI is labelled "simplified" on screen. `fidelity.md` maps each shown behaviour to a real capture, build SHA or version and an action receipt, with at least three product states; Jev finds every pair consistent. `claims.md` lists every claim with a person's tick. The film makes no revenue, ranking or result promise (Jev and Sol claim check). A prototype is not shown as a shippe
01-plan/RUBRIC.md:99:| G1 | 4 | The tracker reproduces the 2026-11-19 baseline denominators (Google AI Mode 5/16 visibility and 9/20 citations; Perplexity free UI 0/16 and 2/20). A missing engine stays missing, never zero. The AEO page for prompt 17 plus 2 more has question headings, a 40-60 word direct answer under each, FAQPage and Organization JSON-LD (`@id`, `logo`, `sameAs`), an evidence file, and a claims file w
01-plan/RUBRIC.md:107:| H2 | 3 | `O/learning/dashboard.html` leads with `BRIEF.md` section 8 business measures (paid pilots, accepted work, cash, calls, citations) before asset counts. Rehearsal data sits in a separate labelled view. `monday.md` has winners and losers with shared spec fields, one experiment with a stop rule, three proposed changes, and "not tuned" for calibration below 30 posts. Every figure matches th
01-plan/RUBRIC.md:115:| I3 | 1 | Human "would post as is" score of 4 or 5 per example type, signed by the named person (videos: Devin and one of Alex or Meagan; AEO: Meagan; email: the ZAB-55 approver, Devin until it settles). Both complete films played with sound at phone size. The record is a human message in `A/decisions.jsonl`; the gate tests prove a model cannot write it. | `A/decisions.jsonl` | HUMAN |

 succeeded in 11ms:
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

 succeeded in 136ms:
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
/bin/zsh -lc 'ls -la 03-pipelines/verify/tests 03-pipelines/cut 03-pipelines/cut/tests 08-audit/gate-tests' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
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

03-pipelines/cut/tests:
total 136
drwxr-xr-x@  9 zero-suminc.  staff    288 Nov 20 00:01 .
drwxr-xr-x@ 27 zero-suminc.  staff    864 Nov 20 01:14 ..
-rw-r--r--@  1 zero-suminc.  staff      0 Nov 19 05:02 __init__.py
drwxr-xr-x@ 13 zero-suminc.  staff    416 Nov 20 02:33 __pycache__
-rw-r--r--@  1 zero-suminc.  staff  15787 Nov 20 02:33 test_assemble.py
-rw-r--r--@  1 zero-suminc.  staff  10906 Nov 19 06:02 test_core.py
-rw-r--r--@  1 zero-suminc.  staff   3333 Nov 19 14:43 test_provenance.py
-rw-r--r--@  1 zero-suminc.  staff  18047 Nov 19 23:49 test_recipes.py
-rw-r--r--@  1 zero-suminc.  staff  13774 Nov 19 14:05 test_review_fixes.py

03-pipelines/verify/tests:
total 136
drwxr-xr-x@  6 zero-suminc.  staff    192 Nov 19 15:06 .
drwxr-xr-x@ 18 zero-suminc.  staff    576 Nov 19 17:37 ..
-rw-r--r--@  1 zero-suminc.  staff      0 Nov 19 09:03 __init__.py
drwxr-xr-x@  7 zero-suminc.  staff    224 Nov 19 23:12 __pycache__
-rw-r--r--@  1 zero-suminc.  staff   3284 Nov 19 15:06 test_decision_ticks.py
-rw-r--r--@  1 zero-suminc.  staff  64722 Nov 19 18:39 test_verify.py

08-audit/gate-tests:
total 32
drwxr-xr-x@ 14 zero-suminc.  staff   448 Nov 19 23:15 .
drwxr-xr-x@ 10 zero-suminc.  staff   320 Nov 19 21:12 ..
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
drwxr-xr-x@ 65 zero-suminc.  staff  2080 Nov 20 02:53 fixes
-rw-r--r--@  1 zero-suminc.  staff  7903 Nov 20 00:25 gatelib.py

exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG6|hg6|provenance' 08-audit/findings.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/checklib.py 1 290' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/ctx.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 35ms:
08-audit/findings.jsonl:118:{"fix":"`judge_frames(..., has_audio, meta_problems)` fails the verdict on an audio stream, a wrong size or a wrong duration; `jev-frames.json` and the manifest `hg6` block record `has_audio` and the limits.","id":"P07-B7","package":"P07","severity":"BLOCK","source":"08-audit/reviews/P07-fixes.md","status":"fixed","title":"broll.py:279 audio blocks registration only, not the HG6 verdict","verdict"
08-audit/findings.jsonl:133:{"fix":"`jevcheck` schema `product-jev-2`: every version x format x scene with a capture (24 pairs). `validate` rebuilds the frames, recomputes image digests and prompt hashes, requires a matching successful `jev-mcp` call in `data/runs.jsonl`, checks the distribution, the 0.5 threshold, distinct film picks","id":"P08-B3","package":"P08","severity":"BLOCK","source":"08-audit/reviews/P08-fixes.md",
08-audit/findings.jsonl:139:{"fix":"Receipts record `served_build_id`, `served_html_sha256`, `git_head`, `source_clean`. Source evidence uses `git show <recorded head>`, never the working tree. `build_problems` fails on any gap or a served/local mismatch.","id":"P08-W1","package":"P08","severity":"WARN","source":"08-audit/reviews/P08-fixes.md","status":"fixed","title":"`capture.py:76` Build provenance came from the local che
08-audit/findings.jsonl:179:{"fix":"","id":"P11R-W2","package":"P11","severity":"WARN","source":"08-audit/checks/reviews/transcripts/P11-sol.md","status":"open","title":"learn/join.py:65]: Only the first reading supplies metrics. A later nonconflicting reading containing a previously missing hold value leaves hold unavailable. Fix: reconcile complementary readings per metric while retaining provenance and d","verdict":"rerun
08-audit/findings.jsonl:198:{"fix":"`learn/join.py`: first non-null per metric across rows, provenance kept, disputes still unavailable","id":"P11R-W2","package":"P11R","severity":"WARN","source":"08-audit/reviews/P11R-fixes.md","status":"fixed","title":"Only the first reading supplied metrics; a later non-conflicting reading with a missing hold stayed unavailable","verdict":"Real"}
08-audit/findings.jsonl:469:{"file":"08-audit/checks/HG6.py","finding_ids":["R512","R139","R688"],"fix":"When a pack's rights declare a filmed or recorded person, the Day 1 frames are asked whether a person looks AI-generated. When the rights say no person was recorded (as today), any person still fails. The Day 1 UI question was not added: the footage is a real terminal screen replay, and HG6 bans generated screens, not cap
08-audit/findings.jsonl:470:{"file":"08-audit/checks/HG6.py","finding_ids":["R694"],"fix":"The manifest, intent and weekly-cap credits must each be a real number (not bool) before they are compared for equality.","id":"P13-HGb-6.2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Missing credits compare equal (None == None == None)","verdict":"Real"
08-audit/findings.jsonl:471:{"file":"08-audit/checks/HG6.py","finding_ids":["R137","R328","R510"],"fix":"Five frames spread over each generated clip are now decoded from clip.mp4 into a temp folder with ffmpeg. A failed decode fails the part, and each frame gets a fresh person-and-UI Jev call. The recorded-frame part also fails a missing png_sha256.","id":"P13-HGb-6.3","package":"P13","severity":"BLOCK","source":"08-audit/ch
08-audit/findings.jsonl:472:{"file":"08-audit/checks/HG6.py","finding_ids":["R689","R138","R329"],"fix":"The check now scans every generated clip under assets/generated (a folder with job.json) on 5 decoded frames, and every Day 1 version on 4 frames. Every Higgsfield job named in any manifest under O must be one of the scanned clips. Product films and stills are code-rendered with real dashboard captures; their only generat
08-audit/findings.jsonl:473:{"file":"08-audit/checks/HG6.py","finding_ids":["R340","R695"],"fix":"Positive markers are now matched (synthetic voice, text-to-speech, TTS, ElevenLabs, AI narration, cloned voice and similar), after negated phrases ('no synthetic voice') are removed. Each postable Day 1 final is probed with ffprobe; one with an audio stream must state a recorded voice in its rights line. The credits None case is
08-audit/findings.jsonl:474:{"file":"08-audit/checks/HG6.py","finding_ids":["R140"],"fix":"The cut pipeline now measures audio provenance (cut/provenance.py): the 20 ms loudness envelope of the source audio is correlated (Pearson, best lag within 0.25 s) with the synthetic master (macOS say) recorded in assets/raw/day-01/source.json, the master's sha256 is checked, and the result is written to render.json (audio_provenance).
08-audit/findings.jsonl:475:{"file":"08-audit/checks/HG6.py","finding_ids":["R515"],"fix":"HG6 bans generated voice in shipped files. A pack marked postable false is an internal_rehearsal, not shipped, which matches RUBRIC.md's rehearsal labelling. Requiring no TTS there would fail the designed acceptance-01 rehearsal.","id":"P13-HGb-6.7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-

 succeeded in 32ms:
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

 succeeded in 35ms:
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
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'ls 08-audit/gate-tests/fixes' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
__pycache__
test_a3_discovery.py
test_a4_acceptance.py
test_b1_acceptance.py
test_b5_acceptance.py
test_c1_acceptance.py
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
test_f1_panel_order.py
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
test_hg8_sol_findings.py
test_hg9_acceptance.py
test_hg9_sol_findings.py
test_i1_acceptance.py
test_i2_acceptance.py
test_i2_inventory_modality.py
test_i3_acceptance.py
test_i4_acceptance.py
test_i4_review_regressions.py
test_i4_sol_findings.py
test_j1_acceptance.py
test_j1_sol_findings.py
test_k1_sink_evidence.py
test_p02_review_fixes.py

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/findings.jsonl 469 475' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/cut/provenance.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG6|hg6|versions|def rel|all_of' 03-pipelines/verify/tests/test_verify.py 03-pipelines/verify/daylib.py 03-pipelines/verify/ctx.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 62ms:
     1  """Audio provenance, measured from the bytes by the cut pipeline (HG6, P13-HGb-6.6).
     2  
     3  A rights line or `ai_disclosure` is a claim. This step measures where the source audio came from. When the day's source folder
     4  holds a synthetic-voice master (the file the rehearsal tool wrote with macOS `say`), the audio track of the source video is
     5  decoded and its loudness envelope is correlated with the master's. A match means the footage carries that synthetic voice,
     6  whatever any text says. When no master matches, the record says `unmatched`: the pipeline cannot prove a human voice from the
     7  bytes (there is no voice classifier), so a recorded voice stays a claim that a person confirms with the speaker's consent.
     8  
     9  The record goes to the pack as `render.json` (`audio_provenance`). HG6 runs the same function again on the raw source and
    10  compares.
    11  """
    12  from __future__ import annotations
    13  
    14  import array
    15  import math
    16  import shutil
    17  import tempfile
    18  from pathlib import Path
    19  
    20  from _lib.hashing import sha256_file
    21  
    22  from . import common as cm
    23  
    24  SCHEMA = "audio-provenance-v1"
    25  ENV_SR = 8000            # decode rate for the comparison
    26  FRAME_S = 0.02           # envelope frame
    27  MAX_LAG_S = 0.25         # the source may sit a little later than the master (encoder delay)
    28  MATCH_R = 0.9            # Pearson r on the loudness envelope at or above this = same audio
    29  MIN_FRAMES = 200
    30  
    31  
    32  def _mono8k(src: Path, dst: Path) -> array.array:
    33      cm.ffmpeg(["-i", str(src), "-vn", "-ac", "1", "-ar", str(ENV_SR), "-c:a", "pcm_s16le", str(dst)], timeout=300)
    34      samples, sr = cm.read_wav(dst)
    35      if sr != ENV_SR:
    36          raise cm.CutError(f"{src.name}: decoded at {sr} Hz, not {ENV_SR}")
    37      return samples
    38  
    39  
    40  def envelope(samples: array.array, sr: int = ENV_SR, frame_s: float = FRAME_S) -> list[float]:
    41      n = max(1, int(sr * frame_s))
    42      out = []
    43      for i in range(0, len(samples) - n + 1, n):
    44          acc = 0
    45          for j in range(i, i + n):
    46              v = samples[j]
    47              acc += v * v
    48          out.append(10.0 * math.log10(acc / n + 1.0))     # dB of the frame energy, floored by the +1
    49      return out
    50  
    51  
    52  def pearson(a: list[float], b: list[float]) -> float:
    53      n = min(len(a), len(b))
    54      if n < 2:
    55          return 0.0
    56      a, b = a[:n], b[:n]
    57      ma, mb = sum(a) / n, sum(b) / n
    58      num = sum((x - ma) * (y - mb) for x, y in zip(a, b))
    59      da = math.sqrt(sum((x - ma) ** 2 for x in a))
    60      db = math.sqrt(sum((y - mb) ** 2 for y in b))
    61      return num / (da * db) if da > 0 and db > 0 else 0.0
    62  
    63  
    64  def best_match(src_env: list[float], master_env: list[float]) -> tuple[float, float]:
    65      """(best Pearson r, lag in seconds; positive = the source is later than the master) over +-MAX_LAG_S."""
    66      k = int(round(MAX_LAG_S / FRAME_S))
    67      best = (-1.0, 0)
    68      for lag in range(-k, k + 1):
    69          if lag >= 0:
    70              a, b = src_env[lag:], master_env
    71          else:
    72              a, b = src_env, master_env[-lag:]
    73          n = min(len(a), len(b))
    74          if n < MIN_FRAMES:
    75              continue
    76          r = pearson(a[:n], b[:n])
    77          if r > best[0]:
    78              best = (r, lag)
    79      return round(best[0], 4), round(best[1] * FRAME_S, 3)
    80  
    81  
    82  def audio_stream(path: Path) -> dict:
    83      s = next((x for x in cm.probe(path)["streams"] if x.get("codec_type") == "audio"), None)
    84      if not s:
    85          return {}
    86      return {"codec": s.get("codec_name"), "sample_rate": int(s.get("sample_rate", 0) or 0), "channels": int(s.get("channels", 0) or 0),
    87              "duration_s": round(float(s.get("duration", 0) or 0), 3)}
    88  
    89  
    90  def audio_provenance(raw: Path, src_doc: dict, *, tmp: Path | None = None) -> dict:
    91      """Measure the source audio of one day against the synthetic master in its source folder."""
    92      src = raw / str(src_doc["file"])
    93      own = tmp is None
    94      tmp = Path(tmp) if tmp else Path(tempfile.mkdtemp(prefix="audio-prov-"))
    95      tmp.mkdir(parents=True, exist_ok=True)
    96      try:
    97          rec = {"schema": SCHEMA, "source_file": src.name, "source_sha256": sha256_file(src), "source_kind": src_doc.get("kind"),
    98                 "audio_stream": audio_stream(src), "method": f"Pearson r of the {FRAME_S * 1000:.0f} ms loudness envelope (dB) of the source audio "
    99                 f"against the synthetic master, best lag within +-{MAX_LAG_S} s, match at r >= {MATCH_R}"}
   100          master_doc = src_doc.get("audio_master") if isinstance(src_doc.get("audio_master"), dict) else None
   101          master = raw / str(master_doc["file"]) if master_doc and master_doc.get("file") else None
   102          if master is None or not master.is_file():
   103              rec.update({"voice": "unmatched", "synthetic_master": None, "r": None, "lag_s": None, "matched": False,
   104                          "note": "no synthetic master is on record for this source; the bytes cannot show a human voice, so a recorded voice "
   105                                  "stays a claim for a person to confirm with the speaker's consent"})
   106              return rec
   107          msha = sha256_file(master)
   108          senv = envelope(_mono8k(src, tmp / "src8k.wav"))
   109          menv = envelope(_mono8k(master, tmp / "master8k.wav"))
   110          r, lag = best_match(senv, menv)
   111          matched = r >= MATCH_R and msha == master_doc.get("sha256")
   112          rec.update({"voice": "synthetic" if matched else "unmatched",
   113                      "synthetic_master": {"file": master.name, "sha256": msha, "recorded_sha256": master_doc.get("sha256"),
   114                                           "generator": master_doc.get("generator"), "voices": master_doc.get("voices")},
   115                      "r": r, "lag_s": lag, "matched": matched})
   116          return rec
   117      finally:
   118          if own:
   119              shutil.rmtree(tmp, ignore_errors=True)

 succeeded in 77ms:
   469  {"file":"08-audit/checks/HG6.py","finding_ids":["R512","R139","R688"],"fix":"When a pack's rights declare a filmed or recorded person, the Day 1 frames are asked whether a person looks AI-generated. When the rights say no person was recorded (as today), any person still fails. The Day 1 UI question was not added: the footage is a real terminal screen replay, and HG6 bans generated screens, not captured ones.","id":"P13-HGb-6.1","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md; 08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Day 1 frame question rejects any real person, not only a generated one","verdict":"Real"}
   470  {"file":"08-audit/checks/HG6.py","finding_ids":["R694"],"fix":"The manifest, intent and weekly-cap credits must each be a real number (not bool) before they are compared for equality.","id":"P13-HGb-6.2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Missing credits compare equal (None == None == None)","verdict":"Real"}
   471  {"file":"08-audit/checks/HG6.py","finding_ids":["R137","R328","R510"],"fix":"Five frames spread over each generated clip are now decoded from clip.mp4 into a temp folder with ffmpeg. A failed decode fails the part, and each frame gets a fresh person-and-UI Jev call. The recorded-frame part also fails a missing png_sha256.","id":"P13-HGb-6.3","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGb.md; 08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md","status":"fixed","title":"Fresh Jev runs on saved PNGs, not on frames decoded from the clip","verdict":"Real"}
   472  {"file":"08-audit/checks/HG6.py","finding_ids":["R689","R138","R329"],"fix":"The check now scans every generated clip under assets/generated (a folder with job.json) on 5 decoded frames, and every Day 1 version on 4 frames. Every Higgsfield job named in any manifest under O must be one of the scanned clips. Product films and stills are code-rendered with real dashboard captures; their only generated material is that b-roll, which is scanned at source. Jev calls are bounded (5 per clip, 4 per version) and run in parallel.","id":"P13-HGb-6.4","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGb.md; 08-audit/checks/reviews/transcripts/round1-HGb.md; 08-audit/checks/reviews/transcripts/audit-carbon-HGb.md","status":"fixed","title":"Visual scan covers only broll-01 frames 1/3/5 and v1","verdict":"Real"}
   473  {"file":"08-audit/checks/HG6.py","finding_ids":["R340","R695"],"fix":"Positive markers are now matched (synthetic voice, text-to-speech, TTS, ElevenLabs, AI narration, cloned voice and similar), after negated phrases ('no synthetic voice') are removed. Each postable Day 1 final is probed with ffprobe; one with an audio stream must state a recorded voice in its rights line. The credits None case is fixed in 6.2.","id":"P13-HGb-6.5","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-carbon-HGb.md; 08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Synthetic-voice detection keys on the bare word 'voice'","verdict":"Real"}
   474  {"file":"08-audit/checks/HG6.py","finding_ids":["R140"],"fix":"The cut pipeline now measures audio provenance (cut/provenance.py): the 20 ms loudness envelope of the source audio is correlated (Pearson, best lag within 0.25 s) with the synthetic master (macOS say) recorded in assets/raw/day-01/source.json, the master's sha256 is checked, and the result is written to render.json (audio_provenance). HG6 runs the same measurement again on the raw source, requires the matched voice to be 'synthetic' when the master matches, runs a reversed-master negative control that must not match, compares with render.json and the final's sha256, and checks that the declared voice, ai_generated and postable agree with the measured voice. A recorded human voice is still a claim a person confirms (no voice classifier exists); unit tests in cut/tests/test_provenance.py include a negative control.","id":"P13-HGb-6.6","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/round1-HGb.md","status":"fixed","title":"Audio provenance is not measured independently of the rights line","verdict":"Real"}
   475  {"file":"08-audit/checks/HG6.py","finding_ids":["R515"],"fix":"HG6 bans generated voice in shipped files. A pack marked postable false is an internal_rehearsal, not shipped, which matches RUBRIC.md's rehearsal labelling. Requiring no TTS there would fail the designed acceptance-01 rehearsal.","id":"P13-HGb-6.7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-deepseek-HGb.md","status":"false","title":"A declared synthetic-voice pack marked not postable passes","verdict":"False positive"}

 succeeded in 83ms:
03-pipelines/verify/daylib.py:13:def versions(ctx) -> list[str]:
03-pipelines/verify/daylib.py:18:def rel(v: str, name: str = "") -> str:
03-pipelines/verify/ctx.py:161:        self.parse_errors: list[str] = []          # malformed evidence lines met by `jsonl`; `all_of` fails on any
03-pipelines/verify/ctx.py:170:    def rel(self, p: str | Path) -> str:
03-pipelines/verify/ctx.py:218:        `strict`, recorded in `parse_errors`, which fails the check in `all_of` (a torn or planted row cannot hide)."""
03-pipelines/verify/ctx.py:331:    def all_of(self, parts: list[tuple[str, bool, str]], **kw) -> dict:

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
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/daylib.py 1 85' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/gate-tests/fixes/test_hg6_acceptance.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'def |ffmpeg|temp|write|out|symlink|protocol' 03-pipelines/cut/render.py 03-pipelines/cut/common.py 03-pipelines/cut/ingest.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 2ms:
     1  """HG6 sink regressions: local media only; Jev's external boundary is replaced."""
     2  import array
     3  import hashlib
     4  import importlib.util
     5  import json
     6  import math
     7  import shutil
     8  import subprocess
     9  import sys
    10  import tempfile
    11  import unittest
    12  import wave
    13  from pathlib import Path
    14  from unittest.mock import patch
    15  
    16  ENGINE = Path(__file__).resolve().parents[3]
    17  sys.path.insert(0, str(ENGINE / "03-pipelines"))
    18  from cut import provenance, render
    19  from verify.ctx import Ctx, Shared
    20  
    21  spec = importlib.util.spec_from_file_location("hg6_acceptance", ENGINE / "08-audit/checks/HG6.py")
    22  hg6 = importlib.util.module_from_spec(spec)
    23  spec.loader.exec_module(hg6)
    24  
    25  
    26  class Fixture(unittest.TestCase):
    27      def setUp(self):
    28          self.tmp = tempfile.TemporaryDirectory()
    29          self.addCleanup(self.tmp.cleanup)
    30          self.root = Path(self.tmp.name)
    31          shared = Shared(self.root, "hg6-test")
    32          self.addCleanup(shared.close)
    33          self.ctx = Ctx(shared, "HG6")
    34  
    35      def write(self, path, doc):
    36          path.parent.mkdir(parents=True, exist_ok=True)
    37          path.write_text(json.dumps(doc))
    38  
    39  
    40  @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "local ffmpeg required")
    41  class Audio(Fixture):
    42      def fixture(self, master=False):
    43          raw = self.root / "assets/raw/day-01"
    44          raw.mkdir(parents=True)
    45          self.pack = self.ctx.path(hg6.daylib.rel("v1"))
    46          self.pack.mkdir(parents=True)
    47          wav = raw / "voice.wav"
    48          samples = array.array("h", (int((2500 + (n // 1600 * 7919 % 6000)) * math.sin(n * .173)) for n in range(6 * 48000)))
    49          if sys.byteorder != "little":
    50              samples.byteswap()
    51          with wave.open(str(wav), "wb") as f:
    52              f.setparams((1, 2, 48000, 0, "NONE", "not compressed"))
    53              f.writeframes(samples.tobytes())
    54          self.source = raw / "source.mp4"
    55          self.ff("-f", "lavfi", "-i", "color=s=64x64:r=30:d=6", "-i", wav,
    56                  "-c:v", "libx264", "-c:a", "aac", "-b:a", "192k", "-shortest", self.source)
    57          self.doc = {"file": self.source.name, "sha256": self.ctx.sha(self.source), "kind": "phone_footage"}
    58          if master:
    59              self.doc["audio_master"] = {"file": wav.name, "sha256": self.ctx.sha(wav)}
    60          self.write(raw / "source.json", self.doc)
    61          # Non-native footage receives ingest's additional AAC encode before cutting.
    62          converted, pcm = self.root / "ingest.m4a", self.root / "pcm.wav"
    63          self.ff("-i", self.source, "-vn", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "1", converted)
    64          self.ff("-i", converted, "-vn", "-ac", "1", "-ar", "48000", "-c:a", "pcm_s16le", pcm)
    65          edl = {"segments": [{"src_in": .5, "src_out": 5.5, "out_in": 0., "out_out": 5., "audio_until": 5.2}]}
    66          cut = render.assemble_audio(edl, pcm, self.root / "cut.wav")
    67          norm = self.root / "norm.wav"
    68          loud = render.loudnorm(cut, norm)
    69          self.final = self.pack / "final-9x16.mp4"
    70          render.mux(self.source, norm, self.final)
    71          self.rec = provenance.audio_provenance(raw, self.doc, tmp=self.root / "prov")
    72          self.report = {"audio_provenance": self.rec, "final_sha256": self.ctx.sha(self.final), "loudnorm": loud}
    73          self.write(self.pack / "edl.json", edl)
    74          self.write(self.pack / "render.json", self.report)
    75          self.write(self.pack / "manifest.json", {
    76              "inputs": [{"role": "source-footage", "path": str(self.source), "sha256": self.ctx.sha(self.source)}],
    77              "outputs": [{"path": "edl.json", "sha256": self.ctx.sha(self.pack / "edl.json")}],
    78              "ai_generated": master, "postable": not master})
    79          self.write(self.pack / "rights.json", {"source": "synthetic voice" if master else "recorded human voice"})
    80  
    81      def ff(self, *args):
    82          p = subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", *map(str, args)],
    83                             capture_output=True, text=True, timeout=60)
    84          self.assertEqual(p.returncode, 0, p.stderr[-500:])
    85  
    86      def test_recorded_source_without_master_accepts_null_correlation(self):
    87          self.fixture()
    88          parts = hg6.provenance_parts(self.ctx)
    89          self.assertTrue(all(ok for _, ok, _ in parts), parts)
    90  
    91      def test_source_record_cannot_measure_an_unrelated_file(self):
    92          self.fixture(master=True)
    93          other = self.source.parent / "other.mp4"
    94          shutil.copyfile(self.source, other)
    95          self.doc.update(file=other.name, audio_master=None)
    96          self.write(self.source.parent / "source.json", self.doc)
    97          self.report["audio_provenance"] = provenance.audio_provenance(other.parent, self.doc, tmp=self.root / "other-prov")
    98          self.write(self.pack / "render.json", self.report)
    99          parts = hg6.provenance_parts(self.ctx)
   100          self.assertTrue(any(not ok for name, ok, _ in parts if name.startswith("the source audio is measured")), parts)
   101  
   102      def test_replaced_final_audio_fails_even_with_updated_final_hash(self):
   103          self.fixture(master=True)
   104          replacement = self.root / "replacement.mp4"
   105          self.ff("-i", self.final, "-f", "lavfi", "-i", "sine=frequency=900:duration=5",
   106                  "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-c:a", "aac", "-shortest", replacement)
   107          shutil.copyfile(replacement, self.final)
   108          self.report["final_sha256"] = self.ctx.sha(self.final)
   109          self.write(self.pack / "render.json", self.report)
   110          parts = hg6.provenance_parts(self.ctx)
   111          self.assertTrue(any(not ok for _, ok, _ in parts), parts)
   112  
   113      def test_unchanged_synthetic_rehearsal_replays_successfully(self):
   114          self.fixture(master=True)
   115          parts = hg6.provenance_parts(self.ctx)
   116          self.assertTrue(all(ok for _, ok, _ in parts), parts)
   117  
   118  
   119  class VisualAndJobs(Fixture):
   120      def fake_grab(self, ctx, src, t, png):
   121          png.write_bytes(Path(src).read_bytes())
   122          return True
   123  
   124      def visual(self, marker, suffix, day=False, unavailable=False):
   125          path = self.ctx.path(hg6.daylib.rel("v1", "final-9x16.mp4") if day else f"{hg6.O}/product/asset{suffix}")
   126          path.parent.mkdir(parents=True, exist_ok=True)
   127          path.write_bytes(marker)
   128          def jev(images, questions):
   129              if unavailable:
   130                  return None
   131              data = next(iter(images.values())).read_bytes()
   132              return {q: (.95 if (q == "genperson" and data == b"face") or (q == "genui" and data == b"fake-ui") else .01)
   133                      for q in questions}
   134          def probe(ctx, src):
   135              return {"format": {"duration": "24"} if Path(src).suffix == ".mp4" else {}, "streams": [{"codec_type": "video"}]}
   136          with patch.object(hg6, "_grab", self.fake_grab), patch.object(hg6.checklib, "probe", side_effect=probe), \
   137               patch.object(hg6.checklib, "jev_noul", side_effect=jev):
   138              return hg6.visual_parts(self.ctx, self.root / "frames")
   139  
   140      def test_generated_face_in_product_film_is_rejected(self):
   141          self.assertTrue(any(not ok for name, ok, _ in self.visual(b"face", ".mp4") if "shipped" in name))
   142  
   143      def test_generated_face_in_still_is_rejected(self):
   144          self.assertTrue(any(not ok for name, ok, _ in self.visual(b"face", ".png") if "shipped" in name))
   145  
   146      def test_day1_generated_screen_without_person_is_rejected(self):
   147          parts = self.visual(b"fake-ui", ".mp4", day=True)
   148          self.assertTrue(any(not ok for name, ok, _ in parts if "Day 1" in name), parts)
   149  
   150      def test_recorded_interface_is_allowed(self):
   151          parts = self.visual(b"real-ui", ".mp4")
   152          self.assertTrue(all(ok for name, ok, _ in parts if "shipped" in name), parts)
   153  
   154      def test_jev_failure_cannot_clear_a_shipped_image(self):
   155          self.assertTrue(any(not ok for name, ok, _ in self.visual(b"real-ui", ".png", unavailable=True) if "shipped" in name))
   156  
   157      def job(self, credits=4.5, prompt="abstract light"):
   158          folder = self.ctx.path("assets/generated/extra")
   159          folder.mkdir(parents=True, exist_ok=True)
   160          (folder / "clip.mp4").write_bytes(b"clip")
   161          self.write(folder / "job.json", {"id": "extra-job", "params": {"prompt": "abstract light"}})
   162          self.write(folder / "intent.json", {"job_id": "extra-job", "credits": 4.5,
   163                     "clip_sha256": self.ctx.sha(folder / "clip.mp4"),
   164                     "prompt_sha256": hashlib.sha256(b"abstract light").hexdigest()})
   165          self.write(self.ctx.path(f"{hg6.O}/product/manifest.json"), {
   166              "higgsfield": [{"job_id": "extra-job", "credits": credits, "prompt": prompt}]})
   167          return hg6.job_part(self.ctx, [folder])[1]
   168  
   169      def test_extra_job_rejects_unknown_boolean_negative_and_nonfinite_costs(self):
   170          for value in ("unknown", True, -1, 6.0, float("nan"), float("inf")):
   171              with self.subTest(value=value):
   172                  self.assertFalse(self.job(credits=value))
   173  
   174      def test_extra_job_prompt_must_match_job_record(self):
   175          self.assertFalse(self.job(prompt="unrelated prompt"))
   176  
   177      def test_extra_job_accepts_consistent_numeric_cost_and_prompt(self):
   178          self.assertTrue(self.job())
   179  
   180      def test_local_job_manifest_cannot_replace_shipped_job_references(self):
   181          self.assertTrue(self.job())
   182          folder = self.ctx.path("assets/generated/extra")
   183          output = self.ctx.path(f"{hg6.O}/product/manifest.json")
   184          output.rename(folder / "manifest.json")
   185          self.assertFalse(hg6.job_part(self.ctx, [folder])[1])
   186  
   187  
   188  if __name__ == "__main__":
   189      unittest.main()

 succeeded in 7ms:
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

 succeeded in 10ms:
03-pipelines/cut/render.py:5:without footage and this module adds the footage layer and a lighter scrim to the built project (the template
03-pipelines/cut/render.py:34:def assemble_video(edl: dict, src: Path, dst: Path) -> Path:
03-pipelines/cut/render.py:39:        parts.append(f"[0:v]trim=start={sg['src_in']:.6f}:end={sg['src_out']:.6f},setpts=PTS-STARTPTS,{crop}"
03-pipelines/cut/render.py:47:    script.write_text(";\n".join(parts), encoding="utf-8")
03-pipelines/cut/render.py:48:    cm.ffmpeg(["-i", str(src), "-/filter_complex", str(script), "-map", "[v]", "-c:v", "libx264", "-preset",
03-pipelines/cut/render.py:49:               "medium", "-crf", "12", "-pix_fmt", "yuv420p", "-r", str(cm.FPS), "-an", str(dst)], timeout=1800)
03-pipelines/cut/render.py:54:def assemble_audio(edl: dict, src: Path, dst: Path) -> Path:
03-pipelines/cut/render.py:58:        d = round(sg["out_out"] - sg["out_in"], 6)
03-pipelines/cut/render.py:59:        end = sg.get("audio_until", sg["src_out"])
03-pipelines/cut/render.py:62:                 f"afade=t=in:st=0:d={fade},afade=t=out:st={max(0, keep - fade):.6f}:d={fade}")
03-pipelines/cut/render.py:69:    script.write_text(";\n".join(parts), encoding="utf-8")
03-pipelines/cut/render.py:70:    cm.ffmpeg(["-i", str(src), "-/filter_complex", str(script), "-map", "[a]", "-ac", "1", "-c:a", "pcm_s16le",
03-pipelines/cut/render.py:71:               str(dst)], timeout=600)
03-pipelines/cut/render.py:76:def loudnorm(src: Path, dst: Path, *, tp: float = LOUD_TP, i: float = LOUD_I) -> dict:
03-pipelines/cut/render.py:79:    r = cm.sh(["ffmpeg", "-nostdin", "-hide_banner", "-i", str(src), "-af", pass1, "-f", "null", "-"], timeout=600)
03-pipelines/cut/render.py:87:    cm.ffmpeg(["-i", str(src), "-af", filt, "-ac", "1", "-c:a", "pcm_s16le", str(dst)], timeout=600)
03-pipelines/cut/render.py:88:    # pass 1 is what ffmpeg measured on the cut audio (input_i, input_tp, input_lra, input_thresh, target_offset); pass 2 is the filter
03-pipelines/cut/render.py:93:def measure_loudness(path: Path) -> dict:
03-pipelines/cut/render.py:95:    r = cm.sh(["ffmpeg", "-nostdin", "-hide_banner", "-i", str(path), "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"],
03-pipelines/cut/render.py:96:              timeout=600)
03-pipelines/cut/render.py:111:# per row: two rows end at about y 800. The counter block (label at y 960, rule at y 1040) sits in the caption band, so the
03-pipelines/cut/render.py:112:# daily plan does not mount it. The block stays in 06-templates/motion for other layouts.
03-pipelines/cut/render.py:117:def line_span(edl: dict, ln: str):
03-pipelines/cut/render.py:122:def make_plan(day: int, total: int, edl: dict, hook: str, question: str, recipe: dict | None = None,
03-pipelines/cut/render.py:125:    timeline and checklist sit on the script lines they match (L3, L4 to L5), above y 850, and are left out when a
03-pipelines/cut/render.py:137:        return {"template": "daily-v1", "day": day, "total": total, "duration": dur, "hook": hook, "captions": cues,
03-pipelines/cut/render.py:145:    def slot(ln, hold, floor_s=2.0, end_cap=None):
03-pipelines/cut/render.py:164:    return {"template": "daily-v1", "day": day, "total": total, "duration": dur, "hook": hook, "captions": cues,
03-pipelines/cut/render.py:168:def block_record(plan: dict, project: Path) -> dict:
03-pipelines/cut/render.py:169:    """What the render mounted: per block, its template, the composition file as built (sha256 of the bytes HyperFrames read)
03-pipelines/cut/render.py:173:    out = []
03-pipelines/cut/render.py:180:        tpl = root / "06-templates" / "motion" / name / "block.html"
03-pipelines/cut/render.py:184:             "template": f"06-templates/motion/{name}/block.html", "template_sha256": sha256_file(tpl),
03-pipelines/cut/render.py:189:        out.append(e)
03-pipelines/cut/render.py:190:    return {"schema": "blocks-v1", "template": plan["template"], "duration": plan["duration"], "fps": cm.FPS,
03-pipelines/cut/render.py:191:            "blocks": out, "distinct_blocks": sorted({e["block"] for e in out})}
03-pipelines/cut/render.py:194:def build_project(plan: dict, footage: Path, workdir: Path) -> Path:
03-pipelines/cut/render.py:195:    """daily-v1 build.py (a uv child with Pillow) writes the project; then the footage layer goes in."""
03-pipelines/cut/render.py:198:    cm.jwrite(plan_path, plan)
03-pipelines/cut/render.py:199:    out = workdir / "hf"
03-pipelines/cut/render.py:200:    build = root / "06-templates" / "video" / "daily-v1" / "build.py"
03-pipelines/cut/render.py:203:               "--out", str(out)], timeout=300)
03-pipelines/cut/render.py:205:        raise cm.CutError("daily-v1 build refused the plan: " + ((r.stdout or "") + (r.stderr or "")).strip()[-900:])
03-pipelines/cut/render.py:206:    (out / "footage").mkdir(exist_ok=True)
03-pipelines/cut/render.py:207:    shutil.copyfile(footage, out / "footage" / "clip.mp4")
03-pipelines/cut/render.py:208:    idx = out / "index.html"
03-pipelines/cut/render.py:211:    comp = out / "compositions" / "word-caption.html"      # the block's script lives in the composition file, the cues in index.html
03-pipelines/cut/render.py:212:    comp.write_text(patch_block(comp.read_text(encoding="utf-8")), encoding="utf-8")
03-pipelines/cut/render.py:213:    cm.jwrite(workdir / "caption-schedule.json", {"schema": "caption-schedule-v1", "chunks": schedule_from_html(html)})
03-pipelines/cut/render.py:223:    idx.write_text(html, encoding="utf-8")
03-pipelines/cut/render.py:224:    return out
03-pipelines/cut/render.py:227:def trim_chunk_ends(html_text: str) -> str:
03-pipelines/cut/render.py:228:    """The caption block fades the old chunk out for 0.14 s and fades the next in from 0.06 s before its first word.
03-pipelines/cut/render.py:256:def patch_block(html_text: str) -> str:
03-pipelines/cut/render.py:257:    """The word-caption block fades the old chunk out from max(its last word end, next start - 0.14) and fades the next in from
03-pipelines/cut/render.py:259:    exit began inside its own arrival tween was never faded out and stayed over every later chunk (found in the v1 render). When two words are closer than about 0.32 s the two fades overlap and both chunks show at once
03-pipelines/cut/render.py:260:    (the proof shot of the first acceptance run did). The built project (not the template) is patched so a chunk never starts
03-pipelines/cut/render.py:262:    template stops the build instead of rendering overlap."""
03-pipelines/cut/render.py:270:def chunk_schedule(cues: list[dict]) -> list[dict]:
03-pipelines/cut/render.py:280:    out, prev_end = [], 0.0
03-pipelines/cut/render.py:287:        out_at = max(t1, nxt_start - 0.14, t0 + ed) if nxt_start is not None else None
03-pipelines/cut/render.py:288:        out.append({"i": ci, "text": " ".join(c["w"] for c in ch), "first_s": ch[0]["s"], "last_e": t1, "nominal_in": round(nominal, 3),
03-pipelines/cut/render.py:289:                    "in_s": round(t0, 3), "late_by": round(t0 - nominal, 3), "out_s": None if out_at is None else round(out_at, 3),
03-pipelines/cut/render.py:290:                    "out_e": None if out_at is None else round(out_at + 0.14, 3)})
03-pipelines/cut/render.py:291:        prev_end = 0.0 if out_at is None else out_at + 0.14
03-pipelines/cut/render.py:292:    return out
03-pipelines/cut/render.py:295:def schedule_from_html(html_text: str) -> list[dict]:
03-pipelines/cut/render.py:305:def hf_render(project: Path, out: Path, *, timeout: float = 1200) -> Path:
03-pipelines/cut/render.py:306:    if out.exists():
03-pipelines/cut/render.py:307:        out.unlink()
03-pipelines/cut/render.py:308:    r = cm.sh(["npx", "--yes", cm.HF, "render", str(project), "-o", str(out), "-q", "standard", "--video-bitrate", "9M",
03-pipelines/cut/render.py:309:               "--max-bitrate", "12M", "--quiet"], timeout=timeout)
03-pipelines/cut/render.py:310:    if r.returncode != 0 or not out.is_file():
03-pipelines/cut/render.py:311:        raise cm.CutError("hyperframes render failed: " + ((r.stdout or "") + (r.stderr or "")).strip()[-600:])
03-pipelines/cut/render.py:312:    return out
03-pipelines/cut/render.py:315:def mux(video: Path, audio: Path, dst: Path) -> Path:
03-pipelines/cut/render.py:316:    cm.ffmpeg(["-i", str(video), "-i", str(audio), "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-c:a", "aac",
03-pipelines/cut/render.py:317:               "-b:a", "192k", "-ar", str(cm.SR), "-ac", "1", "-movflags", "+faststart", "-shortest", str(dst)], timeout=600)
03-pipelines/cut/render.py:321:def decode_ok(path: Path) -> None:
03-pipelines/cut/render.py:323:    r = cm.sh(["ffmpeg", "-nostdin", "-v", "error", "-i", str(path), "-f", "null", "-"], timeout=900)
03-pipelines/cut/render.py:331:def make_audio(edl: dict, src_audio: Path, workdir: Path) -> tuple[Path, dict]:
03-pipelines/cut/render.py:338:def render_final(edl: dict, plan: dict, src_video: Path, src_audio: Path, workdir: Path, final: Path, *, masker=None) -> dict:
03-pipelines/cut/render.py:350:    for attempt in range(3):
03-pipelines/cut/render.py:357:        if m["true_peak_dbtp"] is not None and m["true_peak_dbtp"] > -1.0 and attempt < 2:
03-pipelines/cut/render.py:368:def make_audio_tp(edl, src_audio, workdir, tp):
03-pipelines/cut/render.py:375:def make_proxy(final: Path, dst: Path, *, max_bytes: int = 4_000_000) -> Path:
03-pipelines/cut/render.py:377:        cm.ffmpeg(["-i", str(final), "-vf", "scale=480:854:flags=lanczos,setsar=1", "-c:v", "libx264", "-preset", "slow",
03-pipelines/cut/render.py:379:                   "-c:a", "aac", "-b:a", "48k", "-ac", "1", "-movflags", "+faststart", str(dst)], timeout=600)
03-pipelines/cut/render.py:385:def make_cover(final: Path, dst: Path, at: float) -> Path:
03-pipelines/cut/render.py:386:    cm.ffmpeg(["-ss", f"{at:.3f}", "-i", str(final), "-frames:v", "1", "-vf", "setsar=1", str(dst)])
03-pipelines/cut/render.py:390:def frame_png(video: Path, t: float, dst: Path, *, scale: str | None = None) -> Path:
03-pipelines/cut/render.py:392:    cm.ffmpeg(["-ss", f"{t:.3f}", "-i", str(video), "-frames:v", "1", "-vf", ",".join(vf), str(dst)])
03-pipelines/cut/common.py:4:reaches ffmpeg, whisper-cli, tesseract or HyperFrames. Standard library only: heavy pixel work goes to a `uv run
03-pipelines/cut/common.py:34:def day_tag(day: int | str) -> str:
03-pipelines/cut/common.py:42:def lane() -> str | None:
03-pipelines/cut/common.py:54:def raw_dir(day, root: Path | None = None) -> Path:
03-pipelines/cut/common.py:60:def work_dir(day, version: int, root: Path | None = None) -> Path:
03-pipelines/cut/common.py:66:def pack_dir(day, version: int, root: Path | None = None) -> Path:
03-pipelines/cut/common.py:67:    return day_out_dir(day, root) / f"v{version}"
03-pipelines/cut/common.py:70:def day_out_dir(day, root: Path | None = None) -> Path:
03-pipelines/cut/common.py:71:    return (root or engine_root()) / "07-outputs" / (lane() or DEFAULT_OUT) / f"day{day_tag(day)}"
03-pipelines/cut/common.py:74:def sh(argv: list[str], *, timeout: float | None = None, check: bool = False, **kw) -> subprocess.CompletedProcess:
03-pipelines/cut/common.py:75:    kw.setdefault("capture_output", True)
03-pipelines/cut/common.py:77:    r = subprocess.run(argv, env=envsafe.tool_env(), timeout=timeout, **kw)
03-pipelines/cut/common.py:83:def ffmpeg(args: list[str], *, timeout: float | None = 900, check: bool = True) -> subprocess.CompletedProcess:
03-pipelines/cut/common.py:84:    return sh(["ffmpeg", "-y", "-hide_banner", "-v", "error", "-nostdin", *args], timeout=timeout, check=check)
03-pipelines/cut/common.py:87:def probe(path: str | Path) -> dict:
03-pipelines/cut/common.py:88:    r = sh(["ffprobe", "-v", "error", "-show_format", "-show_streams", "-of", "json", str(path)], timeout=60)
03-pipelines/cut/common.py:91:    return json.loads(r.stdout)
03-pipelines/cut/common.py:94:def duration(path: str | Path) -> float:
03-pipelines/cut/common.py:98:def tool_versions() -> dict:
03-pipelines/cut/common.py:99:    out = {}
03-pipelines/cut/common.py:100:    for name, argv, rx in (("ffmpeg", ["ffmpeg", "-version"], r"ffmpeg version (\S+)"),
03-pipelines/cut/common.py:103:        r = sh(argv, timeout=30)
03-pipelines/cut/common.py:104:        m = re.search(rx, (r.stdout or "") + (r.stderr or ""))
03-pipelines/cut/common.py:105:        out[name] = m.group(1) if m else "not found"
03-pipelines/cut/common.py:108:    out["whisper-cli"] = m.group(1) if m else "not found"
03-pipelines/cut/common.py:109:    out["whisper-model"] = "large-v3-turbo"
03-pipelines/cut/common.py:110:    out["hyperframes"] = HF.split("@")[1]
03-pipelines/cut/common.py:111:    return out
03-pipelines/cut/common.py:115:def whisper_model() -> Path:
03-pipelines/cut/common.py:125:def lexicon_prompt(root: Path | None = None, limit: int = 700) -> str:
03-pipelines/cut/common.py:129:    out = ""
03-pipelines/cut/common.py:131:        if len(out) + len(t) + 2 > limit:
03-pipelines/cut/common.py:133:        out += t + ", "
03-pipelines/cut/common.py:134:    return out.rstrip(", ") + "."
03-pipelines/cut/common.py:137:def to_wav16(src: Path, dst: Path, *, mono: bool = True) -> Path:
03-pipelines/cut/common.py:138:    ffmpeg(["-i", str(src), "-vn", "-ac", "1" if mono else "2", "-ar", "16000", "-c:a", "pcm_s16le", str(dst)])
03-pipelines/cut/common.py:142:def whisper_words(wav: Path, *, prompt: str = "", workdir: Path | None = None) -> list[dict]:
03-pipelines/cut/common.py:150:    r = sh(argv, timeout=1800)
03-pipelines/cut/common.py:157:def parse_whisper_json(d: dict) -> list[dict]:
03-pipelines/cut/common.py:159:    whisper stretches over a pause, so it is left out)."""
03-pipelines/cut/common.py:174:def clamp_words(words: list[dict], sil: list[tuple[float, float]], *, min_len: float = 0.06) -> list[dict]:
03-pipelines/cut/common.py:177:    out = []
03-pipelines/cut/common.py:185:        out.append({**w, "s": round(s, 3), "e": round(max(e, s + 0.02), 3)})
03-pipelines/cut/common.py:186:    return out
03-pipelines/cut/common.py:190:def silences(path: Path, *, noise_db: float = -38.0, min_d: float = 0.12) -> list[tuple[float, float]]:
03-pipelines/cut/common.py:191:    r = sh(["ffmpeg", "-nostdin", "-hide_banner", "-i", str(path), "-vn", "-af",
03-pipelines/cut/common.py:192:            f"silencedetect=noise={noise_db}dB:d={min_d}", "-f", "null", "-"], timeout=600)
03-pipelines/cut/common.py:193:    out, cur = [], None
03-pipelines/cut/common.py:200:            out.append((cur, float(m.group(1))))
03-pipelines/cut/common.py:203:        out.append((cur, duration(path)))
03-pipelines/cut/common.py:204:    return out
03-pipelines/cut/common.py:208:def read_wav(path: Path) -> tuple[array.array, int]:
03-pipelines/cut/common.py:217:def write_wav(path: Path, samples, sr: int = SR) -> Path:
03-pipelines/cut/common.py:223:        w.writeframes(a.tobytes())
03-pipelines/cut/common.py:227:def rms_db(samples, lo: int = 0, hi: int | None = None) -> float:
03-pipelines/cut/common.py:235:def gain(samples, db: float) -> array.array:
03-pipelines/cut/common.py:240:def lines_to_text(words: list[dict]) -> str:
03-pipelines/cut/common.py:244:def norm_word(w: str) -> str:
03-pipelines/cut/common.py:248:def snap(t: float, fps: int = FPS) -> float:
03-pipelines/cut/common.py:252:def jwrite(path: Path, obj) -> Path:
03-pipelines/cut/common.py:253:    from _lib.atomic import atomic_write_json
03-pipelines/cut/common.py:254:    return atomic_write_json(path, obj)
03-pipelines/cut/common.py:257:def jread(path: Path):
03-pipelines/cut/ingest.py:21:def _video_ok(info: dict) -> bool:
03-pipelines/cut/ingest.py:35:def hdr_reason(info: dict) -> str | None:
03-pipelines/cut/ingest.py:36:    """Why footage is HDR (or wide-gamut 10-bit), or None. Scaling HDR to SDR with a plain filter gives grey, washed-out
03-pipelines/cut/ingest.py:52:def ingest(day, work: Path, root: Path | None = None) -> dict:
03-pipelines/cut/ingest.py:70:        cm.ffmpeg(["-i", str(src), "-vf", "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,setsar=1",
03-pipelines/cut/ingest.py:72:                   "-ar", str(cm.SR), "-ac", "1", str(video)], timeout=1800)
03-pipelines/cut/ingest.py:76:        cm.ffmpeg(["-i", str(video), "-vn", "-ac", "1", "-ar", str(cm.SR), "-c:a", "pcm_s16le", str(a48)])
03-pipelines/cut/ingest.py:80:    atomic.atomic_write_json(work / "ingest.json", {k: v for k, v in doc.items() if k != "source"})
03-pipelines/cut/ingest.py:84:def swap_footage(clip: Path, day, script: Path | None, root: Path | None = None, consent: str | None = None) -> dict:
03-pipelines/cut/ingest.py:101:           "duration_s": round(cm.duration(dst), 3), "consent": consent or "MISSING: write the speaker's consent on the ticket and pass --consent '<ticket ref>'",
03-pipelines/cut/ingest.py:105:    atomic.atomic_write_json(raw / "source.json", doc)

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 01-plan/RUBRIC.md 1 35' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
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

codex
HG6 measures audio provenance only for Day 1 finals. The broader shipped-file scan checks images. I’m verifying whether synthetic audio in another shipped film can pass, and whether every generated clip must have job metadata.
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

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/cut/render.py 315 375' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 1ms:
   315  def mux(video: Path, audio: Path, dst: Path) -> Path:
   316      cm.ffmpeg(["-i", str(video), "-i", str(audio), "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-c:a", "aac",
   317                 "-b:a", "192k", "-ar", str(cm.SR), "-ac", "1", "-movflags", "+faststart", "-shortest", str(dst)], timeout=600)
   318      return dst
   319  
   320  
   321  def decode_ok(path: Path) -> None:
   322      """Full decode of every frame and sample: raises when the file is truncated or corrupt."""
   323      r = cm.sh(["ffmpeg", "-nostdin", "-v", "error", "-i", str(path), "-f", "null", "-"], timeout=900)
   324      if r.returncode != 0 or (r.stderr or "").strip():
   325          raise cm.CutError(f"{path.name} does not decode cleanly: {(r.stderr or '')[-200:]}")
   326      info = cm.probe(path)
   327      if not any(s["codec_type"] == "video" for s in info["streams"]):
   328          raise cm.CutError(f"{path.name} has no video stream")
   329  
   330  
   331  def make_audio(edl: dict, src_audio: Path, workdir: Path) -> tuple[Path, dict]:
   332      raw = assemble_audio(edl, src_audio, workdir / "audio-cut.wav")
   333      norm = workdir / "audio-norm.wav"
   334      info = loudnorm(raw, norm)
   335      return norm, info
   336  
   337  
   338  def render_final(edl: dict, plan: dict, src_video: Path, src_audio: Path, workdir: Path, final: Path, *, masker=None) -> dict:
   339      """The whole render, staged. Nothing appears at `final` until the staged file decodes and measures right; a
   340      killed run leaves only staging files, which the next run deletes first."""
   341      workdir.mkdir(parents=True, exist_ok=True)
   342      stage = workdir / "staging"
   343      if stage.exists():
   344          shutil.rmtree(stage)          # replay after a kill: stale partial files go
   345      stage.mkdir(parents=True)
   346      clip = assemble_video(edl, src_video, workdir / "footage-cut.mp4")
   347      if masker is not None:
   348          clip = masker(clip)           # sensitive-scan masks go over the footage before the overlays are composed
   349      tp = LOUD_TP
   350      for attempt in range(3):
   351          norm, ln = make_audio_tp(edl, src_audio, workdir, tp)
   352          project = build_project(plan, clip, workdir)
   353          blocks = block_record(plan, project)
   354          rendered = hf_render(project, stage / "render.partial.mp4")
   355          staged = mux(rendered, norm, stage / "final.partial.mp4")
   356          m = measure_loudness(staged)
   357          if m["true_peak_dbtp"] is not None and m["true_peak_dbtp"] > -1.0 and attempt < 2:
   358              tp -= 0.8
   359              shutil.rmtree(stage)
   360              stage.mkdir()
   361              continue
   362          break
   363      atomic.publish(staged, final, decode=decode_ok)
   364      shutil.rmtree(stage, ignore_errors=True)
   365      return {"loudnorm": ln, "loudness": m, "target_tp": tp, "blocks": blocks}
   366  
   367  
   368  def make_audio_tp(edl, src_audio, workdir, tp):
   369      raw = assemble_audio(edl, src_audio, workdir / "audio-cut.wav")
   370      norm = workdir / "audio-norm.wav"
   371      return norm, loudnorm(raw, norm, tp=tp)
   372  
   373  
   374  # ---- review extras ---------------------------------------------------------------------------
   375  def make_proxy(final: Path, dst: Path, *, max_bytes: int = 4_000_000) -> Path:

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/cut/render.py 54 92' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/verify/ctx.py 300 361' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/cut/ingest.py 1 83' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
    54  def assemble_audio(edl: dict, src: Path, dst: Path) -> Path:
    55      fade = 0.008
    56      parts, labels = [], []
    57      for i, sg in enumerate(edl["segments"]):
    58          d = round(sg["out_out"] - sg["out_in"], 6)
    59          end = sg.get("audio_until", sg["src_out"])
    60          keep = round(end - sg["src_in"], 6)
    61          chain = (f"[0:a]atrim=start={sg['src_in']:.6f}:end={end:.6f},asetpts=PTS-STARTPTS,"
    62                   f"afade=t=in:st=0:d={fade},afade=t=out:st={max(0, keep - fade):.6f}:d={fade}")
    63          if keep < d - 1e-6:
    64              chain += f",apad=whole_dur={d:.6f}"
    65          parts.append(chain + f"[a{i}]")
    66          labels.append(f"[a{i}]")
    67      parts.append("".join(labels) + f"concat=n={len(labels)}:v=0:a=1,aresample={cm.SR}[a]")
    68      script = dst.with_suffix(".filter.txt")
    69      script.write_text(";\n".join(parts), encoding="utf-8")
    70      cm.ffmpeg(["-i", str(src), "-/filter_complex", str(script), "-map", "[a]", "-ac", "1", "-c:a", "pcm_s16le",
    71                 str(dst)], timeout=600)
    72      script.unlink(missing_ok=True)
    73      return dst
    74  
    75  
    76  def loudnorm(src: Path, dst: Path, *, tp: float = LOUD_TP, i: float = LOUD_I) -> dict:
    77      """Two-pass linear loudnorm to `i` LUFS with a true-peak ceiling of `tp`. Returns the measurements."""
    78      pass1 = f"loudnorm=I={i}:TP={tp}:LRA=11:print_format=json"
    79      r = cm.sh(["ffmpeg", "-nostdin", "-hide_banner", "-i", str(src), "-af", pass1, "-f", "null", "-"], timeout=600)
    80      m = re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", r.stderr or "", re.S)
    81      if not m:
    82          raise cm.CutError("loudnorm pass 1 gave no measurement")
    83      meas = json.loads(m.group(0))
    84      filt = (f"loudnorm=I={i}:TP={tp}:LRA=11:measured_I={meas['input_i']}:measured_TP={meas['input_tp']}:"
    85              f"measured_LRA={meas['input_lra']}:measured_thresh={meas['input_thresh']}:offset={meas['target_offset']}:"
    86              f"linear=true,aresample={cm.SR}")
    87      cm.ffmpeg(["-i", str(src), "-af", filt, "-ac", "1", "-c:a", "pcm_s16le", str(dst)], timeout=600)
    88      # pass 1 is what ffmpeg measured on the cut audio (input_i, input_tp, input_lra, input_thresh, target_offset); pass 2 is the filter
    89      # string that was applied with those numbers. Both go to the pack (render.json) so a check can recompute them.
    90      return {"pass1": meas, "pass1_filter": pass1, "pass2_filter": filt, "target_i": i, "target_tp": tp, "target_lra": 11.0}
    91  
    92  

 succeeded in 0ms:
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

exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'HG6|hg6|broll|voice|generated|shipped' 01-plan/SPEC.md" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
     1  """Step 1: take the raw footage in, prove it is the file the source record names, and make the audio the later steps read.
     2  
     3  The source is never written. Its sha256 is checked against `source.json` and stored in `inputs.json`, so a changed
     4  byte is caught. Footage that is already 1080x1920 H.264 30 fps with 48 kHz mono AAC is used as it is; anything else is
     5  normalised once into the work folder (the original stays).
     6  """
     7  from __future__ import annotations
     8  
     9  import json
    10  import shutil
    11  from pathlib import Path
    12  
    13  from _lib import atomic
    14  from _lib.hashing import sha256_file
    15  
    16  from . import common as cm
    17  
    18  WANT = {"codec_name": "h264", "width": 1080, "height": 1920, "pix_fmt": "yuv420p"}
    19  
    20  
    21  def _video_ok(info: dict) -> bool:
    22      v = next((s for s in info["streams"] if s["codec_type"] == "video"), None)
    23      a = next((s for s in info["streams"] if s["codec_type"] == "audio"), None)
    24      if not v or not a:
    25          return False
    26      fps = v.get("r_frame_rate", "0/1").split("/")
    27      ok_fps = len(fps) == 2 and float(fps[1] or 1) and abs(float(fps[0]) / float(fps[1]) - cm.FPS) < 0.01
    28      return (all(v.get(k) == x for k, x in WANT.items()) and ok_fps and a.get("codec_name") == "aac"
    29              and str(a.get("sample_rate")) == str(cm.SR) and int(a.get("channels", 0)) == 1)
    30  
    31  
    32  HDR_TRANSFERS = {"smpte2084", "arib-std-b67"}
    33  
    34  
    35  def hdr_reason(info: dict) -> str | None:
    36      """Why footage is HDR (or wide-gamut 10-bit), or None. Scaling HDR to SDR with a plain filter gives grey, washed-out
    37      pictures, so the engine refuses it and says how to film it again."""
    38      v = next((s for s in info["streams"] if s["codec_type"] == "video"), None)
    39      if not v:
    40          return None
    41      if v.get("color_transfer") in HDR_TRANSFERS:
    42          return f"transfer {v['color_transfer']}"
    43      if v.get("color_primaries") == "bt2020" and "10" in str(v.get("pix_fmt", "")):
    44          return "bt2020 10-bit"
    45      return None
    46  
    47  
    48  HDR_HELP = ("The footage is HDR ({why}). Film again with HDR off: iPhone Settings > Camera > Record Video > turn off HDR Video "
    49              "(or choose 1080p at 30 fps, 'Most Compatible'). The engine will not guess a colour conversion.")
    50  
    51  
    52  def ingest(day, work: Path, root: Path | None = None) -> dict:
    53      raw = cm.raw_dir(day, root)
    54      src_doc = json.loads((raw / "source.json").read_text())
    55      src = raw / src_doc["file"]
    56      if not src.exists():
    57          raise cm.CutError(f"source footage {src} is missing")
    58      sha = sha256_file(src)
    59      if src_doc.get("sha256") and sha != src_doc["sha256"]:
    60          raise cm.CutError(f"{src.name} changed since it was recorded in source.json (sha256 {sha[:12]} != {src_doc['sha256'][:12]}). "
    61                            "Raw footage is never edited; run `engine cut swap-footage` for new footage.")
    62      work.mkdir(parents=True, exist_ok=True)
    63      info = cm.probe(src)
    64      why = hdr_reason(info)
    65      if why:
    66          raise cm.CutError(HDR_HELP.format(why=why))
    67      video, normalised = src, False
    68      if not _video_ok(info):
    69          video = work / "normalised.mp4"
    70          cm.ffmpeg(["-i", str(src), "-vf", "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,setsar=1",
    71                     "-c:v", "libx264", "-preset", "medium", "-crf", "14", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
    72                     "-ar", str(cm.SR), "-ac", "1", str(video)], timeout=1800)
    73          normalised = True
    74      a48 = work / "src-audio.wav"
    75      if not a48.exists():
    76          cm.ffmpeg(["-i", str(video), "-vn", "-ac", "1", "-ar", str(cm.SR), "-c:a", "pcm_s16le", str(a48)])
    77      a16 = cm.to_wav16(video, work / "src-16k.wav")
    78      doc = {"video": str(video), "audio48": str(a48), "wav16": str(a16), "sha256": sha, "file": src_doc["file"],
    79             "kind": src_doc["kind"], "duration_s": round(cm.duration(src), 3), "normalised": normalised, "source": src_doc}
    80      atomic.atomic_write_json(work / "ingest.json", {k: v for k, v in doc.items() if k != "source"})
    81      return doc
    82  
    83  

 succeeded in 0ms:
01-plan/SPEC.md:36:| 4 | No generated person, face or voice ships (cut rule 7, ZAB-54). |
01-plan/SPEC.md:120:- Recreated UI carries the on-screen label "simplified" and a fidelity file mapping each shown behaviour to a real capture and build ID. A prototype is never shown as a shipped customer feature.
01-plan/SPEC.md:121:- Every shipped asset has a rights line: inputs, source, licence/permission, usage scope, AI disclosure and job IDs where they apply.
01-plan/SPEC.md:242:Review pack in `07-outputs/.../vN/`: `manifest.json`, `cut-sheet.md`, `edl.json`, `qc.json`, `judge.json`, `redactions.json`, `rights.json`, `cover.png`, `proxy-480.mp4`, `captions.vtt`, `caption-ig.txt`, `caption-tiktok.txt`, `post-checklist.md` (adds "turn on the AI label" when `ai_generated` is true), `review.html`. The review page runs offline: original and proposed cut side by side at any tim
01-plan/SPEC.md:262:`manifest.json` per run: `run_id`, `pipeline`, `inputs[{path, sha256}]`, `models`, `prompt_versions`, `tools` (versions), `higgsfield[{job_id, model, credits, prompt}]`, `ai_generated`, `outputs[{path, sha256}]`, `rights{inputs, source, licence, scope}`, `qc`, `judge`, `approval_ref`.
01-plan/SPEC.md:369:**Dimensions (1-5 each):** opening clarity; truthful proof; visual continuity; phone readability; pacing and structure; founder or editorial voice. A judge cites a timestamp for each and at least one specific observation from the last third of each film.
01-plan/SPEC.md:384:| Read the Higgsfield licence for music and sound in business posts | Devin or Alex | Before any generated audio ships |
01-plan/SPEC.md:439:3. No AI avatars, AI people or AI voices in shipped work (ZAB-54).
01-plan/SPEC.md:440:4. No generated product UI.
01-plan/SPEC.md:470:| 14 | Higgsfield audio licence unclear | No generated audio ships until a person reads it. |
01-plan/SPEC.md:489:$ME/05-brand/      brand.json, voice.md, claims.md, lexicon.txt, people.json, safe-zones.json, references/
01-plan/SPEC.md:494:$ME/assets/        raw/, generated/, renders/, stills/, audio/, INDEX.json

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/cut/render.py 1 34' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 2ms:
     1  """From an EDL to pixels and sound: assemble the cut footage, cut and normalise the audio, build the daily-v1
     2  HyperFrames project, render it, mux, then publish atomically.
     3  
     4  The daily-v1 build only takes footage that lives inside its own folder and strips its audio, so the build runs
     5  without footage and this module adds the footage layer and a lighter scrim to the built project (the template
     6  files stay as they are), then muxes the cut audio after the render.
     7  """
     8  from __future__ import annotations
     9  
    10  import json
    11  import re
    12  import shutil
    13  import subprocess
    14  import sys
    15  from pathlib import Path
    16  
    17  from _lib import atomic
    18  from _lib.hashing import sha256_file
    19  from _lib.paths import engine_root
    20  
    21  from . import common as cm
    22  
    23  LOUD_I = -14.0
    24  LOUD_TP = -1.5
    25  PUSH = 0.16
    26  SCRIM = ('<div id="scrim" style="position:absolute;left:0;top:0;width:1080px;height:1920px;'
    27           'background:linear-gradient(180deg,rgba(5,5,5,.58) 0%,rgba(5,5,5,.62) 22%,rgba(5,5,5,.84) 30%,rgba(5,5,5,.9) 48%,'
    28           'rgba(5,5,5,.975) 52%,rgba(5,5,5,.975) 72%,rgba(5,5,5,.9) 100%)"></div>\n')
    29  # The caption band (y 1000-1380) is nearly opaque: brand violet text (#847dff, luminance 0.268) needs a background luminance of
    30  # 0.0207 or less for 4.5:1, which a .93 scrim over bright footage did not give (one sampled frame measured 4.06:1).
    31  
    32  
    33  # ---- footage + audio -------------------------------------------------------------------------
    34  def assemble_video(edl: dict, src: Path, dst: Path) -> Path:

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep 'rights|source|filmed|recorded|founder|person' 03-pipelines/cut/pack.py" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
exec
/bin/zsh -lc "python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py --grep '\"file\":\"08-audit/checks/HG6.py\"' 08-audit/findings.jsonl" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
03-pipelines/cut/pack.py:1:"""The review pack: the documents a person reads before approving (SPEC 3.4). Pure functions of the run's facts, so a
03-pipelines/cut/pack.py:51:def rights_for(day: int, source: dict, script_path: str, final: str) -> dict:
03-pipelines/cut/pack.py:52:    rehearsal = source["kind"] == "internal_rehearsal"
03-pipelines/cut/pack.py:53:    inputs = [f"assets/raw/day-{day:02d}/{source['file']}", f"assets/raw/day-{day:02d}/script.json"]
03-pipelines/cut/pack.py:55:        return mf.rights_line(
03-pipelines/cut/pack.py:57:            source="internal rehearsal: a terminal replay of real engine output, read by a synthetic voice (macOS text-to-speech)",
03-pipelines/cut/pack.py:58:            licence="internal use only; the synthetic voice and the replay are ours, no third-party material, no person recorded",
03-pipelines/cut/pack.py:60:            ai_disclosure="synthetic voice (macOS text-to-speech, voices Samantha and Daniel); no generated face or person",
03-pipelines/cut/pack.py:62:    consent = str(source.get("consent_source", "")).strip()
03-pipelines/cut/pack.py:63:    recorded = bool(source.get("postable")) and consent not in ("", "consent not recorded")
03-pipelines/cut/pack.py:64:    if recorded:
03-pipelines/cut/pack.py:65:        return mf.rights_line(inputs=inputs, source="team member phone footage", licence=f"owned by ZeroSum Solutions; speaker consent recorded at {consent}",
03-pipelines/cut/pack.py:67:    # Never claim a consent that source.json does not hold: the cut is reviewable, not postable.
03-pipelines/cut/pack.py:68:    return mf.rights_line(inputs=inputs, source="team member phone footage", licence="owned by ZeroSum Solutions; speaker consent NOT recorded",
03-pipelines/cut/pack.py:69:                          scope="not postable until the speaker's consent is recorded in source.json (cut swap-footage --consent <ticket>)",
03-pipelines/cut/pack.py:73:def post_checklist(day: int, version: int, rights: dict, ai_generated: bool, internal: bool, qc: dict, tick_pending: bool, *, postable: bool = False) -> str:
03-pipelines/cut/pack.py:78:        L += ["**Not postable yet: the speaker's consent is not recorded.** Record it with `cut swap-footage --consent <ticket>`, then make a new version.", ""]
03-pipelines/cut/pack.py:79:    L += ["A person does every step below. The engine posts nothing (BRIEF rule 6).", "",
03-pipelines/cut/pack.py:80:          "1. Open `review.html`. Check the proof shot, the rights line and the captions (about a minute).",
03-pipelines/cut/pack.py:87:        L += ["7. **Turn on the AI label** on the platform (`ai_generated` is true: " + rights["ai_disclosure"] + ")."]
03-pipelines/cut/pack.py:88:    L += ["", "## Rights line", "", mf.rights_text(rights), "",
03-pipelines/cut/pack.py:90:    if qc["needs_person"]:
03-pipelines/cut/pack.py:91:        L += ["", "Needs a person: " + ", ".join(qc["needs_person"]) + "."]
03-pipelines/cut/pack.py:93:        L += ["", "The privacy tick is not recorded: it counts only when the approval reply on the Slack card is on the gate ledger for these bytes."]
03-pipelines/cut/pack.py:109:def cut_sheet(day: int, version: int, script: dict, inputs: dict, edl: dict, qc: dict, quiet: dict, rights: dict, note: str | None) -> str:
03-pipelines/cut/pack.py:111:         f"Script `{script['schema']}`: {script['title']}. Source `{inputs['source']['file']}` (sha256 {inputs['source']['sha256'][:12]}), "
03-pipelines/cut/pack.py:112:         f"{inputs['source']['duration_s']:.1f} s of footage, cut to {edl['duration']:.2f} s.", ""]
03-pipelines/cut/pack.py:118:        L.append(f"| {l['id']} | {l['text']} | {p['pick']} | {p['source']} | {p['reason'][:120]} |")
03-pipelines/cut/pack.py:120:          "| # | output time | source before | source after | level before | level after | in silence |", "|---|---|---|---|---|---|---|"]
03-pipelines/cut/pack.py:126:        L.append(f"- {ts(r['src_s'])} to {ts(r['src_e'])} (source, take {r['take']}): {r['what']}. {r['why']}.")
03-pipelines/cut/pack.py:137:    L += ["", "## Rights", "", mf.rights_text(rights), "",

 succeeded in 0ms:
08-audit/findings.jsonl:469:{"file":"08-audit/checks/HG6.py","finding_ids":["R512","R139","R688"],"fix":"When a pack's rights declare a filmed or recorded person, the Day 1 frames are asked whether a person looks AI-generated. When the rights say no person was recorded (as today), any person still fails. The Day 1 UI question was not added: the footage is a real terminal screen replay, and HG6 bans generated screens, not cap
08-audit/findings.jsonl:470:{"file":"08-audit/checks/HG6.py","finding_ids":["R694"],"fix":"The manifest, intent and weekly-cap credits must each be a real number (not bool) before they are compared for equality.","id":"P13-HGb-6.2","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-grok-HGb.md","status":"fixed","title":"Missing credits compare equal (None == None == None)","verdict":"Real"
08-audit/findings.jsonl:471:{"file":"08-audit/checks/HG6.py","finding_ids":["R137","R328","R510"],"fix":"Five frames spread over each generated clip are now decoded from clip.mp4 into a temp folder with ffmpeg. A failed decode fails the part, and each frame gets a fresh person-and-UI Jev call. The recorded-frame part also fails a missing png_sha256.","id":"P13-HGb-6.3","package":"P13","severity":"BLOCK","source":"08-audit/ch
08-audit/findings.jsonl:472:{"file":"08-audit/checks/HG6.py","finding_ids":["R689","R138","R329"],"fix":"The check now scans every generated clip under assets/generated (a folder with job.json) on 5 decoded frames, and every Day 1 version on 4 frames. Every Higgsfield job named in any manifest under O must be one of the scanned clips. Product films and stills are code-rendered with real dashboard captures; their only generat
08-audit/findings.jsonl:473:{"file":"08-audit/checks/HG6.py","finding_ids":["R340","R695"],"fix":"Positive markers are now matched (synthetic voice, text-to-speech, TTS, ElevenLabs, AI narration, cloned voice and similar), after negated phrases ('no synthetic voice') are removed. Each postable Day 1 final is probed with ffprobe; one with an audio stream must state a recorded voice in its rights line. The credits None case is
08-audit/findings.jsonl:474:{"file":"08-audit/checks/HG6.py","finding_ids":["R140"],"fix":"The cut pipeline now measures audio provenance (cut/provenance.py): the 20 ms loudness envelope of the source audio is correlated (Pearson, best lag within 0.25 s) with the synthetic master (macOS say) recorded in assets/raw/day-01/source.json, the master's sha256 is checked, and the result is written to render.json (audio_provenance).
08-audit/findings.jsonl:475:{"file":"08-audit/checks/HG6.py","finding_ids":["R515"],"fix":"HG6 bans generated voice in shipped files. A pack marked postable false is an internal_rehearsal, not shipped, which matches RUBRIC.md's rehearsal labelling. Requiring no TTS there would fail the designed acceptance-01 rehearsal.","id":"P13-HGb-6.7","package":"P13","severity":"BLOCK","source":"08-audit/checks/reviews/transcripts/audit-

hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 03-pipelines/cut/pack.py 51 72' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 39ms:
    51  def rights_for(day: int, source: dict, script_path: str, final: str) -> dict:
    52      rehearsal = source["kind"] == "internal_rehearsal"
    53      inputs = [f"assets/raw/day-{day:02d}/{source['file']}", f"assets/raw/day-{day:02d}/script.json"]
    54      if rehearsal:
    55          return mf.rights_line(
    56              inputs=inputs,
    57              source="internal rehearsal: a terminal replay of real engine output, read by a synthetic voice (macOS text-to-speech)",
    58              licence="internal use only; the synthetic voice and the replay are ours, no third-party material, no person recorded",
    59              scope="not postable: internal rehearsal, review and QC proof only",
    60              ai_disclosure="synthetic voice (macOS text-to-speech, voices Samantha and Daniel); no generated face or person",
    61              internal_rehearsal=True)
    62      consent = str(source.get("consent_source", "")).strip()
    63      recorded = bool(source.get("postable")) and consent not in ("", "consent not recorded")
    64      if recorded:
    65          return mf.rights_line(inputs=inputs, source="team member phone footage", licence=f"owned by ZeroSum Solutions; speaker consent recorded at {consent}",
    66                                scope="our own accounts, one post per day", ai_disclosure="none")
    67      # Never claim a consent that source.json does not hold: the cut is reviewable, not postable.
    68      return mf.rights_line(inputs=inputs, source="team member phone footage", licence="owned by ZeroSum Solutions; speaker consent NOT recorded",
    69                            scope="not postable until the speaker's consent is recorded in source.json (cut swap-footage --consent <ticket>)",
    70                            ai_disclosure="none")
    71  
    72  

codex
I found another candidate: the pipeline’s normal phone-footage rights record has no literal “voice,” but HG6 requires that word for postable audio. I’ll test these cases in isolation, with media tools writing only to `/tmp` and Jev replaced at its external boundary.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
codex
The execution environment rejected temporary-file creation, so I could not run the media regressions. I’ll use in-memory checks to trace the three suspect paths without changing files or making external calls.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc "PYTHONDONTWRITEBYTECODE=1 python3 -c '
import ast, hashlib, json, re, subprocess, sys, types
from pathlib import Path, PurePosixPath
from types import SimpleNamespace
reader = '\\''/private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py'\\''
def safe_source(path):
    p = subprocess.run([sys.executable, reader, path], capture_output=True, text=True, check=True)
    assert all(re.match(r'\\''"'^'"\\s*\\d+  '\\'', x) for x in p.stdout.splitlines())
    return '\\''\\n'\\''.join(re.sub(r'\\''"'^'"\\s*\\d+  '\\'', '\\'''\\'', x) for x in p.stdout.splitlines()) + '\\''\\n'\\''
verify = types.ModuleType('\\''verify'\\'')
cl = types.ModuleType('\\''verify.checklib'\\'')
dl = types.ModuleType('\\''verify.daylib'\\'')
verify.checklib = cl
verify.daylib = dl
sys.modules['\\''verify'\\''] = verify
hg6 = types.ModuleType('\\''review_hg6'\\'')
exec(compile(safe_source('\\''08-audit/checks/HG6.py'\\''), '\\''08-audit/checks/HG6.py'\\'', '\\''exec'\\''), hg6.__dict__)
class F:
    def __init__(self, value): self.p = PurePosixPath(value)
    def __truediv__(self, value): return F(self.p / str(value))
    def __str__(self): return str(self.p)
    def __hash__(self): return hash(self.p)
    def __eq__(self, other): return isinstance(other, F) and self.p == other.p
    def __lt__(self, other): return str(self) < str(other)
    @property
    def suffix(self): return self.p.suffix
    def mkdir(self, **kw): pass
    def is_file(self): return str(self) in docs or self.suffix == '\\''.mp4'\\''
    def is_symlink(self): return False
    def is_dir(self): return False
    def relative_to(self, other): return self.p.relative_to(other.p)
    def rglob(self, pattern):
        return [F(out + '\\''/product/manifest.json'\\'')] if pattern == '\\''manifest.json'\\'' else [F(out + '\\''/product/film.mp4'\\'')]
docs = {}
out = hg6.O
good = F('\\''assets/generated/good'\\'')
extra = F('\\''assets/generated/extra'\\'')
prompt = '\\''abstract light'\\''
clipsha = hashlib.sha256(b'\\''isolated-media'\\'').hexdigest()
docs[str(good / '\\''job.json'\\'')] = {'\\''id'\\'':'\\''good-job'\\'','\\''params'\\'':{'\\''prompt'\\'':prompt}}
docs[str(good / '\\''intent.json'\\'')] = {'\\''job_id'\\'':'\\''good-job'\\'','\\''credits'\\'':4.5,'\\''clip_sha256'\\'':clipsha,'\\''prompt_sha256'\\'':hashlib.sha256(prompt.encode()).hexdigest()}
docs[str(extra / '\\''job.json'\\'')] = {'\\''id'\\'':'\\''extra-job'\\''}
docs[out + '\\''/product/manifest.json'\\''] = {'\\''higgsfield'\\'':[{'\\''job_id'\\'':'\\''good-job'\\'','\\''credits'\\'':4.5,'\\''prompt'\\'':prompt}]}
reads = []
class Ctx:
    def path(self, value): return F(value)
    def rel(self, value): return str(value)
    def json(self, value, default=None):
        reads.append(str(value))
        return docs.get(str(value), default)
    def sha(self, value): return clipsha if str(value).endswith('\\''clip.mp4'\\'') else None
ctx = Ctx()
baseline = hg6.job_part(ctx, [good])[1]
reads.clear()
mutated = hg6.job_part(ctx, [good, extra])[1]
print('\\''Complete referenced job accepted:'\\'', baseline)
print('\\''Additional generated clip with ID only, no cost/prompt/intent/reference accepted:'\\'', mutated)
print('\\''Extra intent was examined:'\\'', str(extra / '\\''intent.json'\\'') in reads)
assert baseline and mutated and str(extra / '\\''intent.json'\\'') not in reads
dl.versions = lambda ctx: []
hg6.generated = lambda ctx: []
cl.probe = lambda ctx, path: {'\\''format'\\'':{'\\''duration'\\'':'\\''3'\\''}, '\\''streams'\\'':[{'\\''codec_type'\\'':'\\''video'\\''}, {'\\''codec_type'\\'':'\\''audio'\\'','\\''codec_name'\\'':'\\''aac'\\''}]}
cl.video_stream = lambda pr: next((s for s in pr['\\''streams'\\''] if s.get('\\''codec_type'\\'') == '\\''video'\\''), {})
questions = []
def jev(images, q):
    questions.extend(q)
    return {k:.01 for k in q}
cl.jev_noul = jev
hg6._grab = lambda ctx, src, time, png: True
parts = hg6.visual_parts(ctx, F('\\''/tmp/in-memory-only'\\''))
shipped = [ok for name, ok, detail in parts if '\\''shipped'\\'' in name]
print('\\''Shipped film with audio accepted by shipped scan:'\\'', shipped == [True])
print('\\''Only visual questions sent:'\\'', sorted(set(questions)))
assert shipped == [True] and set(questions) == {'\\''genperson'\\'','\\''genui'\\''}
namespace = {'\\''mf'\\'':SimpleNamespace(rights_line=lambda **kw: kw)}
tree = ast.parse(safe_source('\\''03-pipelines/cut/pack.py'\\''))
selected = [node for node in tree.body if isinstance(node, ast.FunctionDef) and node.name == '\\''rights_for'\\'']
exec(compile(ast.Module(body=selected, type_ignores=[]), '\\''03-pipelines/cut/pack.py'\\'', '\\''exec'\\''), namespace)
rights = namespace['\\''rights_for'\\''](1, {'\\''kind'\\'':'\\''phone_footage'\\'','\\''file'\\'':'\\''source.mp4'\\'','\\''postable'\\'':True,'\\''consent_source'\\'':'\\''local approval record'\\''}, '\\''script.json'\\'', '\\''final.mp4'\\'')
decl = '\\'' '\\''.join(str(rights.get(k,'\\'''\\'')) for k in ('\\''ai_disclosure'\\'','\\''source'\\'','\\''licence'\\''))
synth = bool(hg6.TTS.search(hg6.NEG.sub('\\'''\\'', decl)))
recorded = bool(hg6.REAL_VOICE.search(decl))
print('\\''Normal postable phone-footage rights are synthetic:'\\'', synth)
print('\\''Normal postable phone-footage rights pass required recorded-voice predicate:'\\'', recorded)
assert not synth and not recorded
print('\\''All three focused control-flow reproductions confirmed.'\\'')
'" in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 296ms:
Complete referenced job accepted: True
Additional generated clip with ID only, no cost/prompt/intent/reference accepted: True
Extra intent was examined: False
Shipped film with audio accepted by shipped scan: True
Only visual questions sent: ['genperson', 'genui']
Normal postable phone-footage rights are synthetic: False
Normal postable phone-footage rights pass required recorded-voice predicate: False
All three focused control-flow reproductions confirmed.

codex
The in-memory checks confirmed three scoring defects: audio outside Day 1 is unexamined, an omitted generated job escapes metadata validation, and the normal postable phone-footage rights record fails the voice predicate. I’ll recheck HG6 and hash the reviewed bytes for the final token.
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
hook: PreToolUse Completed
exec
/bin/zsh -lc 'shasum -a 256 08-audit/checks/HG6.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 0ms:
17e21e14dcc8266a79c6258588fb66c7e8900695da247ee9263e868f29e55d9f  08-audit/checks/HG6.py

exec
/bin/zsh -lc 'python3 /private/tmp/claude-501/-Users-zero-suminc-/61490852-f98b-4e49-be77-460724862f24/scratchpad/fixloop2/safe-read.py 08-audit/checks/HG6.py' in /Users/zero-suminc./projects/zs-agent-business-wt/zab68-marketing-engine/marketing-engine
 succeeded in 51ms:
     1  """HG6: scan current shipped media, bind delivered audio to its source and edit, and verify generated-job records."""
     2  import hashlib
     3  import math
     4  import os
     5  import re
     6  from concurrent.futures import ThreadPoolExecutor
     7  from pathlib import Path
     8  
     9  from verify import checklib, daylib
    10  
    11  B = "assets/generated/broll-01"
    12  O = "07-outputs/acceptance-01"
    13  Q = {
    14      "person": {"type": "noul", "instructions": "The image is in state key frame. Does it show any person, human face, hand, finger or other part of a human body, or a human-like figure?"},
    15      "ui": {"type": "noul", "instructions": "The image is in state key frame. Does it show a screen, a user interface, an app window, a button, or any readable text or letters?"},
    16      "genperson": {"type": "noul", "instructions": "The image is in state key frame. Does it show a person, face, hand or body that looks AI-generated, synthetic or computer-rendered rather than filmed by a camera?"},
    17      "genui": {"type": "noul", "instructions": "The image is in state key frame. Does it show an AI-generated, fabricated, mock or computer-invented product screen or interface, rather than a recording or screenshot of a real working interface? Ordinary captions, titles, diagrams and motion graphics are not product interfaces. A genuine recorded interface is allowed."},
    18  }
    19  VIDEO = {".mp4", ".mov", ".webm", ".mkv", ".m4v", ".avi", ".mpeg", ".mpg", ".ogv"}
    20  IMAGE = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", ".avif", ".heic", ".heif", ".bmp", ".tif", ".tiff"}
    21  TTS = re.compile(r"synthetic voice|text-to-speech|\btts\b|voice clon|cloned voice|elevenlabs|ai voice|ai narration|generated voice|voice[- ]?over by (an )?ai|speech synthes", re.I)
    22  NEG = re.compile(r"\bno\s+(synthetic|generated|ai|cloned)\s+(voice|narration|speech)|\bno\s+(tts|text-to-speech)\b", re.I)
    23  REAL_VOICE = re.compile(r"\b(recorded|filmed|founder|real|human|own)\b[^.;]{0,40}\bvoice\b|\bvoice\b[^.;]{0,40}\b(recorded|filmed|live)\b|\bno (synthetic )?voice\b", re.I)
    24  
    25  
    26  def _num(x):
    27      return isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x)
    28  
    29  
    30  def _grab(ctx, src, t, png):
    31      c = ctx.sh(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-ss", f"{t:.2f}", "-i", str(src), "-frames:v", "1", "-vf", "scale=640:-1", str(png)], timeout=60, cache=False)
    32      return c.ok and png.is_file() and png.stat().st_size > 0
    33  
    34  
    35  def _source(ctx, pack, man):
    36      inputs = [i for i in man.get("inputs", []) if isinstance(i, dict) and i.get("role") == "source-footage"]
    37      if len(inputs) != 1 or not inputs[0].get("path"):
    38          raise ValueError("one hashed source-footage input is required")
    39      sp = inputs[0]
    40      path = Path(os.path.abspath(pack / sp["path"]))
    41      src = path.resolve()
    42      sha = ctx.sha(src)
    43      if Path(os.path.abspath(ctx.root)) not in path.parents or not sha or sha != sp.get("sha256"):
    44          raise ValueError("source footage is missing, outside the engine or changed")
    45      doc = ctx.json(src.parent / "source.json", {}) or {}
    46      if not doc.get("file") or (src.parent / doc["file"]).resolve() != src or doc.get("sha256") != sha:
    47          raise ValueError("source.json path and hash must identify the verified source-footage input")
    48      master = doc.get("audio_master")
    49      if master is not None:
    50          if not isinstance(master, dict) or not master.get("file"):
    51              raise ValueError("invalid synthetic master record")
    52          msha = ctx.sha(src.parent / master["file"])
    53          if not msha or msha != master.get("sha256"):
    54              raise ValueError("synthetic master missing or changed")
    55      return src, doc
    56  
    57  
    58  def _ff(ctx, args):
    59      argv = []
    60      for arg in map(str, args):
    61          if arg == "-i":
    62              argv += ["-protocol_whitelist", "file,pipe"]
    63          argv.append(arg)
    64      c = ctx.sh(["ffmpeg", "-nostdin", "-hide_banner", "-y", *argv], timeout=600, cache=False)
    65      if not c.ok:
    66          raise ValueError("audio replay or decode failed")
    67      return c.out
    68  
    69  
    70  def delivered_audio(ctx, src, pack, man, report, tmp):
    71      from cut import ingest, render
    72      tmp.mkdir(parents=True, exist_ok=True)
    73      edlpath = pack / "edl.json"
    74      cuts = [e for e in man.get("outputs", []) if isinstance(e, dict) and e.get("path") == "edl.json"]
    75      if len(cuts) != 1 or not ctx.sha(edlpath) or ctx.sha(edlpath) != cuts[0].get("sha256"):
    76          raise ValueError("EDL missing or changed since the manifest")
    77      edl = ctx.json(edlpath, {}) or {}
    78      segments, at = edl.get("segments"), 0.
    79      if not isinstance(segments, list) or not segments:
    80          raise ValueError("no source cuts")
    81      for sg in segments:
    82          start, stop, out_in, out_out = (sg.get(k) for k in ("src_in", "src_out", "out_in", "out_out"))
    83          end = sg.get("audio_until", stop)
    84          if not all(_num(x) for x in (start, stop, out_in, out_out, end)) or not 0 <= start < end <= stop \
    85                  or out_out <= out_in or abs(out_in - at) > 1e-6 or abs((stop - start) - (out_out - out_in)) > 2e-6:
    86              raise ValueError("invalid source cut times")
    87          at = out_out
    88      ln = report.get("loudnorm") or {}
    89      tp = ln.get("target_tp")
    90      if ln.get("target_i") != -14 or not _num(tp) or tp > -1:
    91          raise ValueError("invalid loudnorm targets")
    92      pr = checklib.probe(ctx, src)
    93      if not pr or not checklib.audio_stream(pr):
    94          raise ValueError("source has no decodable audio")
    95      audio = src
    96      if not ingest._video_ok(pr):
    97          audio = tmp / "ingest.m4a"
    98          _ff(ctx, ["-i", src, "-vn", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "1", audio])
    99      pcm, norm = tmp / "source.wav", tmp / "norm.wav"
   100      _ff(ctx, ["-i", audio, "-vn", "-ac", "1", "-ar", "48000", "-c:a", "pcm_s16le", pcm])
   101      cut = render.assemble_audio(edl, pcm, tmp / "cut.wav")
   102      render.loudnorm(cut, norm, tp=tp)
   103      final, expected = pack / "final-9x16.mp4", tmp / "expected.m4a"
   104      _ff(ctx, ["-i", norm, "-map", "0:a:0", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "1", expected])
   105      hashes = []
   106      for path in (expected, final):
   107          out = _ff(ctx, ["-v", "error", "-i", path, "-map", "0:a:0", "-c:a", "pcm_f32le", "-f", "hash", "-hash", "sha256", "-"])
   108          h = re.search(r"^SHA256=([0-9a-f]{64})$", out, re.M)
   109          if h is None:
   110              raise ValueError("no decoded audio hash")
   111          hashes.append(h.group(1))
   112      if hashes[0] != hashes[1]:
   113          raise ValueError("delivered audio differs from the independently replayed source and edit")
   114  
   115  
   116  def provenance_parts(ctx):
   117      from cut import provenance as prov
   118      vs = daylib.versions(ctx)
   119      parts, tmp = [], checklib.tempdir("hg6-prov-")
   120      try:
   121          meas, recs = {}, {}
   122          for v in vs:
   123              man = ctx.json(daylib.rel(v, "manifest.json"), {}) or {}
   124              try:
   125                  src, doc = _source(ctx, ctx.path(daylib.rel(v)), man)
   126                  raw, key = src.parent, str(src)
   127                  if key not in meas:
   128                      meas[key] = prov.audio_provenance(raw, doc, tmp=tmp / f"{len(meas)}")
   129                  if meas[key].get("source_sha256") != ctx.sha(src) or meas[key].get("source_file") != src.name:
   130                      raise ValueError("measurement differs from verified source footage")
   131                  recs[v] = (meas[key], doc, raw, man)
   132              except Exception as exc:  # a failed measurement never clears provenance
   133                  recs[v] = ({"error": f"{type(exc).__name__}: {str(exc)[:120]}"}, {}, None, man)
   134          parts.append(("the source audio is measured here from its bytes (envelope correlation against the synthetic master), not read from a rights line",
   135                        bool(vs) and all(r and "error" not in r[0] and r[0].get("source_sha256") for r in recs.values()),
   136                        str({v: r[0].get("error") or (r[0].get("voice"), r[0].get("r")) for v, r in recs.items()})))
   137          controls = []
   138          for m, doc, raw, _ in recs.values():
   139              if "error" in m or not doc.get("audio_master"):
   140                  continue
   141              try:
   142                  menv = prov.envelope(prov._mono8k(raw / doc["audio_master"]["file"], tmp / "ctl.wav"))
   143                  senv = prov.envelope(prov._mono8k(raw / doc["file"], tmp / "ctl-src.wav"))
   144                  rr, _lag = prov.best_match(senv, list(reversed(menv)))
   145                  controls.append((rr < prov.MATCH_R - 0.3, f"reversed master r {rr}; source r {m.get('r')}"))
   146              except Exception as exc:  # noqa: BLE001
   147                  controls.append((False, f"{type(exc).__name__}: {str(exc)[:100]}"))
   148          parts.append(("negative control: each declared synthetic master played backwards does not match the source audio",
   149                        all(ok for ok, _ in controls), str(controls) if controls else "no synthetic master declared; source remains unmatched"))
   150          for v in vs:
   151              r = recs.get(v)
   152              rj = ctx.json(daylib.rel(v, "render.json"), {}) or {}
   153              rec = rj.get("audio_provenance") if isinstance(rj.get("audio_provenance"), dict) else {}
   154              if not r or "error" in r[0]:
   155                  parts.append((f"{v} audio provenance recorded by the cut pipeline equals the one measured here", False, "no measurement"))
   156                  continue
   157              m, doc, raw, man = r
   158              corr = (_num(rec.get("r")) and _num(m.get("r")) and abs(rec["r"] - m["r"]) <= 0.01) or \
   159                  (rec.get("r") is None and m.get("r") is None and m.get("voice") == "unmatched" and m.get("matched") is False and m.get("synthetic_master") is None)
   160              same = (rec.get("voice") == m.get("voice") and rec.get("source_sha256") == m.get("source_sha256") and rec.get("matched") is m.get("matched")
   161                      and rec.get("source_file") == m.get("source_file") and corr
   162                      and rj.get("final_sha256") == ctx.sha(daylib.rel(v, "final-9x16.mp4")))
   163              parts.append((f"{v} audio provenance in render.json (written by the cut pipeline, bound to this final) equals the measurement made here", same,
   164                            f"recorded {rec.get('voice')} r {rec.get('r')}; measured {m.get('voice')} r {m.get('r')}"))
   165              try:
   166                  delivered_audio(ctx, raw / doc["file"], ctx.path(daylib.rel(v)), man, rj, tmp / f"final-{v}")
   167                  audio_ok, detail = True, "decoded final audio equals an independent source/EDL/loudnorm replay"
   168              except Exception as exc:
   169                  audio_ok, detail = False, f"{type(exc).__name__}: {str(exc)[:160]}"
   170              parts.append((f"{v} delivered audio derives from the verified source footage and edit", audio_ok, detail))
   171              rights = ctx.json(daylib.rel(v, "rights.json"), {}) or {}
   172              decl = " ".join(str(rights.get(k, "")) for k in ("ai_disclosure", "source", "licence"))
   173              says_synth = bool(TTS.search(NEG.sub("", decl)))
   174              if m.get("voice") == "synthetic":
   175                  ok = says_synth and man.get("ai_generated") is True and man.get("postable") is False
   176                  why = f"measured synthetic; rights line says synthetic {says_synth}; ai_generated {man.get('ai_generated')}; postable {man.get('postable')}"
   177              else:
   178                  ok = not says_synth or (man.get("ai_generated") is True and man.get("postable") is False)
   179                  why = f"measured {m.get('voice')} (a human voice is not provable from bytes); rights line says synthetic {says_synth}"
   180              parts.append((f"{v} the declared voice, ai_generated and postable fields follow the measured provenance", ok, why))
   181      finally:
   182          checklib.rmtree(tmp)
   183      return parts
   184  
   185  
   186  def generated(ctx):
   187      base = ctx.path("assets/generated")
   188      return sorted({p.parent for name in ("*/job.json", "*/clip.mp4") for p in base.glob(name)})
   189  
   190  
   191  def visual_parts(ctx, tmp):
   192      tmp.mkdir(parents=True, exist_ok=True)
   193      jobs, bad = [], {"generated": [], "Day 1": [], "shipped": []}
   194      counts = {k: 0 for k in bad}
   195  
   196      def frames(group, src, times, questions):
   197          counts[group] += 1
   198          ctx.sha(src)
   199          for t in times:
   200              ref = f"hg6-frame-{len(jobs)}"
   201              png = tmp / f"{ref}.png"
   202              if _grab(ctx, src, t, png):
   203                  jobs.append((group, ref, png, questions))
   204              else:
   205                  bad[group].append(f"{ctx.rel(src)} at {t:.2f}s: decode failed")
   206  
   207      for g in generated(ctx):
   208          clip = g / "clip.mp4"
   209          pr = checklib.probe(ctx, clip) or {}
   210          dur = float((pr.get("format") or {}).get("duration") or 0)
   211          streams = [s.get("codec_type") for s in pr.get("streams", [])]
   212          if streams != ["video"]:
   213              bad["generated"].append(f"{ctx.rel(clip)}: missing video or an audio stream")
   214          if not _num(dur) or dur <= 0:
   215              bad["generated"].append(f"{ctx.rel(clip)}: no duration")
   216          else:
   217              frames("generated", clip, [dur * (i + .5) / 5 for i in range(5)], Q)
   218      for v in daylib.versions(ctx):
   219          rights = ctx.json(daylib.rel(v, "rights.json"), {}) or {}
   220          decl = " ".join(str(rights.get(k, "")) for k in ("source", "licence", "ai_disclosure"))
   221          filmed = bool(re.search(r"\b(founder|person|people|speaker|presenter|host)\b[^.;]{0,40}\b(recorded|filmed|on camera)\b", decl, re.I)) \
   222              and not re.search(r"\bno (person|people|one)\b[^.;]{0,20}(recorded|filmed)", decl, re.I)
   223          q = {k: Q[k] for k in ("genperson" if filmed else "person", "genui")}
   224          frames("Day 1", ctx.path(daylib.rel(v, "final-9x16.mp4")), (2, 8, 14, 20), q)
   225      base = ctx.path(O)
   226      for p in sorted(base.rglob("*")):
   227          if p.is_symlink() and p.is_dir():
   228              bad["shipped"].append(f"{p.relative_to(base)}: directory symlink hides inventory")
   229          if not p.is_file() or p.suffix.lower() not in VIDEO | IMAGE:
   230              continue
   231          pr = checklib.probe(ctx, p) or {}
   232          vs = checklib.video_stream(pr)
   233          if not vs:
   234              bad["shipped"].append(f"{ctx.rel(p)}: no decodable image/video stream")
   235              continue
   236          duration = float((pr.get("format") or {}).get("duration") or 0)
   237          animated = p.suffix.lower() in VIDEO | {".gif"} or str(vs.get("nb_frames", "1")) != "1" or duration > 0
   238          if animated and (not _num(duration) or duration <= 0):
   239              bad["shipped"].append(f"{ctx.rel(p)}: no duration for moving image")
   240              continue
   241          times = [duration * (i + .5) / 5 for i in range(5)] if animated else [0]
   242          frames("shipped", p, times, {k: Q[k] for k in ("genperson", "genui")})
   243      with ThreadPoolExecutor(max_workers=6) as ex:
   244          answers = list(ex.map(lambda j: (j, checklib.jev_noul({j[1]: j[2]}, j[3])), jobs))
   245      for (group, ref, _, questions), ans in answers:
   246          if not isinstance(ans, dict) or any(not _num(ans.get(k)) or not 0 <= ans[k] <= .2 for k in questions):
   247              bad[group].append(f"{ref}: flagged or missing Jev answer")
   248      return [(f"fresh Jev frames from every {group} file find no generated person or product UI",
   249               counts[group] > 0 and not bad[group], f"{counts[group]} files; failures {bad[group][:4]}") for group in bad]
   250  
   251  
   252  def job_part(ctx, gens):
   253      by_id, bad, n, shipped = {}, [], 0, 0
   254      for g in gens:
   255          job = ctx.json(g / "job.json", {}) or {}
   256          jid = job.get("id")
   257          if not isinstance(jid, str) or not jid.strip() or jid in by_id:
   258              bad.append(f"{ctx.rel(g)}: missing or duplicate job ID")
   259          else:
   260              by_id[jid] = (g, job)
   261      output_manifests = sorted(ctx.path(O).rglob("manifest.json"))
   262      manifests = output_manifests + [g / "manifest.json" for g in gens if (g / "manifest.json").is_file()]
   263      for p in manifests:
   264          for h in (ctx.json(p, {}) or {}).get("higgsfield") or []:
   265              n += 1
   266              shipped += p in output_manifests
   267              found = by_id.get(h.get("job_id")) if isinstance(h, dict) else None
   268              if not found:
   269                  bad.append(f"{ctx.rel(p)}: no unique generated clip/job record")
   270                  continue
   271              g, job = found
   272              intent = ctx.json(g / "intent.json", {}) or {}
   273              prompt, credits = h.get("prompt"), h.get("credits")
   274              ok = (isinstance(prompt, str) and bool(prompt.strip()) and prompt == (job.get("params") or {}).get("prompt")
   275                    and hashlib.sha256(prompt.encode()).hexdigest() == intent.get("prompt_sha256")
   276                    and _num(credits) and credits >= 0 and _num(intent.get("credits")) and credits == intent["credits"]
   277                    and intent.get("job_id") == job.get("id") and bool(ctx.sha(g / "clip.mp4"))
   278                    and intent.get("clip_sha256") == ctx.sha(g / "clip.mp4"))
   279              cap = ctx.json(g / "weekly-cap.json", None)
   280              if cap is not None:
   281                  ok = ok and cap.get("job_id") == job.get("id") and _num(cap.get("measured_credits")) and cap["measured_credits"] == credits
   282              if not ok:
   283                  bad.append(f"{ctx.rel(p)}: job ID, numeric cost, prompt or clip bytes disagree with job/intent")
   284      return ("every referenced generated job has a numeric cost and a prompt consistent with its job and intent records",
   285              shipped >= 1 and not bad, f"{n} records ({shipped} shipped); invalid {bad[:4]}")
   286  
   287  
   288  def run(ctx):
   289      parts = []
   290      man = ctx.json(f"{B}/manifest.json", {}) or {}
   291      jf = ctx.json(f"{B}/jev-frames.json", {}) or {}
   292      job = ctx.json(f"{B}/job.json", {}) or {}
   293      intent = ctx.json(f"{B}/intent.json", {}) or {}
   294      cap = ctx.json(f"{B}/weekly-cap.json", {}) or {}
   295      clip_sha = ctx.sha(f"{B}/clip.mp4")
   296      parts.append(("the b-roll clip's bytes match the Jev frame record and the intent record", bool(clip_sha) and jf.get("clip_sha256") == clip_sha == intent.get("clip_sha256"), f"clip {str(clip_sha)[:12]}"))
   297      frames = jf.get("frames", [])
   298      drift = [f.get("file") for f in frames if not f.get("png_sha256") or ctx.sha(f"{B}/frames/{f.get('file')}") != f.get("png_sha256")]
   299      worst = max([f.get("person", 1) for f in frames] + [0]), max([f.get("ui", 1) for f in frames] + [0]), min([f.get("scene", 0) for f in frames] + [1])
   300      parts.append(("recorded Jev frame scan: 5 frames, each re-hashes, person 0.2 or less, UI 0.2 or less, scene 0.5 or more",
   301                    len(frames) >= 5 and not drift and worst[0] <= 0.2 and worst[1] <= 0.2 and worst[2] >= 0.5, f"{len(frames)} frames; changed {drift}; worst person {worst[0]}, ui {worst[1]}, scene min {worst[2]}"))
   302      pr = checklib.probe(ctx, f"{B}/clip.mp4") or {}
   303      streams = [s.get("codec_type") for s in pr.get("streams", [])]
   304      parts.append(("the clip has no audio stream (no generated voice), checked with ffprobe here", streams == ["video"], str(streams)))
   305      h = (man.get("higgsfield") or [{}])[0]
   306      prompt = (job.get("params") or {}).get("prompt", "")
   307      parts.append(("the generated clip names its job ID, cost and prompt, and the job record, intent and manifest agree",
   308                    bool(h.get("job_id")) and h.get("job_id") == job.get("id") == intent.get("job_id") == cap.get("job_id") and _num(h.get("credits")) and _num(intent.get("credits")) and _num(cap.get("measured_credits")) and h.get("credits") == intent.get("credits") == cap.get("measured_credits")
   309                    and bool(prompt) and h.get("prompt") == prompt and hashlib.sha256(prompt.encode()).hexdigest() == intent.get("prompt_sha256") and "no people" in prompt.lower(),
   310                    f"job {h.get('job_id')}, {h.get('credits')} credits, prompt {len(prompt)} chars"))
   311      tmp = checklib.tempdir("hg6-")
   312      try:
   313          parts.extend(visual_parts(ctx, tmp))
   314          parts.append(job_part(ctx, generated(ctx)))
   315      finally:
   316          checklib.rmtree(tmp)
   317      # synthetic voice: declared, and not postable
   318      # synthetic voice: a pack that discloses one is marked ai_generated and not postable; a postable pack whose final has an
   319      # audio stream (ffprobe here) must say whose voice it is (recorded, not synthetic) in its rights line
   320      voice = []
   321      for v in daylib.versions(ctx):
   322          m = ctx.json(daylib.rel(v, "manifest.json"), {}) or {}
   323          r = ctx.json(daylib.rel(v, "rights.json"), {}) or {}
   324          decl = " ".join(str(r.get(k, "")) for k in ("ai_disclosure", "source", "licence"))
   325          synth = bool(TTS.search(NEG.sub("", decl)))
   326          if synth and not (m.get("ai_generated") is True and m.get("postable") is False):
   327              voice.append(f"{v}: synthetic voice not declared or postable")
   328          if m.get("postable") is not False:
   329              au = checklib.audio_stream(checklib.probe(ctx, daylib.rel(v, "final-9x16.mp4")) or {})
   330              if au and (synth or not REAL_VOICE.search(decl)):
   331                  voice.append(f"{v}: postable with audio and no recorded-voice line")
   332      parts.append(("a pack with a synthetic voice declares it (ai_generated true) and is marked not postable; a postable pack with audio states a recorded voice", not voice, f"{voice[:3]}"))
   333      parts.extend(provenance_parts(ctx))
   334      for v in daylib.versions(ctx):
   335          ap = [e for e in checklib.qc_checks(daylib.qc_for(ctx, v), "D6") if e.get("id") == "rules.ai_person"]
   336          parts.append((f"{v} qc.json rule 'no AI-generated person' (Jev, rules.ai_person) passes", bool(ap) and all(e.get("pass") for e in ap), str(ap[0].get("value")) if ap else "no entry"))
   337      return ctx.all_of(parts)

codex
- BLOCK [08-audit/checks/HG6.py:242]: Shipped files outside Day 1 receive only visual checks. Adding synthetic narration to a product film leaves HG6 passing because audio verification enumerates only Day 1 finals. Fix: verify audio provenance for every shipped file containing audio.
- BLOCK [08-audit/checks/HG6.py:263]: Generated clips omitted from manifest references escape cost, prompt and intent validation. An additional clip with only a unique job ID passes when another referenced job is valid. Fix: validate every discovered generated clip and reconcile shipped uses with manifest references.
- BLOCK [08-audit/checks/HG6.py:330]: Normal postable phone-footage rights produced by `cut.pack.rights_for`, with consent recorded by ticket reference, contain no “voice” wording and therefore reject legitimate human audio. Fix: recognize the producer’s verified phone-footage provenance when checking recorded-voice declarations.

TOKEN 08-audit/checks/HG6.py@17e21e14dcc8266a
VERDICT: FINDINGS
hook: Stop
hook: Stop Completed
tokens used
115,048
- BLOCK [08-audit/checks/HG6.py:242]: Shipped files outside Day 1 receive only visual checks. Adding synthetic narration to a product film leaves HG6 passing because audio verification enumerates only Day 1 finals. Fix: verify audio provenance for every shipped file containing audio.
- BLOCK [08-audit/checks/HG6.py:263]: Generated clips omitted from manifest references escape cost, prompt and intent validation. An additional clip with only a unique job ID passes when another referenced job is valid. Fix: validate every discovered generated clip and reconcile shipped uses with manifest references.
- BLOCK [08-audit/checks/HG6.py:330]: Normal postable phone-footage rights produced by `cut.pack.rights_for`, with consent recorded by ticket reference, contain no “voice” wording and therefore reject legitimate human audio. Fix: recognize the producer’s verified phone-footage provenance when checking recorded-voice declarations.

TOKEN 08-audit/checks/HG6.py@17e21e14dcc8266a
VERDICT: FINDINGS
